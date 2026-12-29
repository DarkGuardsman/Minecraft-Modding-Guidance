"""Search and read the Markdown files of a folder, with optional embeddings.

Documents are split into heading-based chunks. Search combines keyword (BM25)
ranking with embedding similarity from an Ollama model, and falls back to
keyword ranking alone when no embedder is configured or it cannot be reached.
Only the Python standard library is used.
"""

from __future__ import annotations

import hashlib
import json
import logging
import math
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional, Protocol, Sequence

import ollama_models

LOG = logging.getLogger(__name__)

MARKDOWN_SUFFIX = ".md"
EXCLUDED_DIRS = frozenset(
    {".git", "node_modules", ".scratch", "__pycache__", ".venv", "build", "target"}
)
MAX_CHUNK_CHARS = 2000
DEFAULT_LIMIT = 5
MAX_LIMIT = 20
HEADING_SEPARATOR = " > "
EMBED_BATCH_SIZE = 16
SEMANTIC_CANDIDATES = 50
RRF_K = 60
BM25_K1 = 1.5
BM25_B = 0.75
ROUNDED_DIGITS = 6
PREFIXES = {"nomic-embed-text": ("search_document: ", "search_query: ")}

HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE = re.compile(r"^\s{0,3}(```|~~~)")
WORD = re.compile(r"[a-z0-9]+")


class DocumentError(Exception):
    """Raised when a document path is invalid, unsafe or cannot be read."""


class Embedder(Protocol):
    """Turns texts into vectors; ``name`` identifies the model for caching."""

    name: str

    def embed(self, texts: list[str], is_query: bool) -> list[list[float]]:
        """Return one vector per text."""


@dataclass(frozen=True)
class Chunk:
    path: str
    heading: str
    text: str


@dataclass(frozen=True)
class Hit:
    chunk: Chunk
    score: float


@dataclass(frozen=True)
class SearchResult:
    mode: str
    hits: list[Hit]


def _excluded(parts: Sequence[str]) -> bool:
    return any(part in EXCLUDED_DIRS for part in parts)


def list_documents(root: Path) -> list[str]:
    """Relative POSIX paths of the Markdown files under ``root``, sorted."""
    found = []
    for folder, dirs, files in os.walk(root):
        dirs[:] = [name for name in dirs if name not in EXCLUDED_DIRS]
        for name in files:
            if name.lower().endswith(MARKDOWN_SUFFIX):
                full = Path(folder) / name
                found.append(full.relative_to(root).as_posix())
    return sorted(found)


def resolve_document(root: Path, path: object) -> Path:
    """Map a relative document path to a file, refusing anything unsafe."""
    if not isinstance(path, str) or not path.strip():
        raise DocumentError("path must be a non-empty string")
    base = root.resolve()
    try:
        candidate = (base / path).resolve()
    except (OSError, ValueError) as error:
        raise DocumentError(f"invalid path: {path}") from error
    if not candidate.is_relative_to(base):
        raise DocumentError(f"path is outside the document folder: {path}")
    if candidate.suffix.lower() != MARKDOWN_SUFFIX:
        raise DocumentError(f"only Markdown files can be read: {path}")
    if _excluded(candidate.relative_to(base).parts) or not candidate.is_file():
        raise DocumentError(f"document not found: {path}")
    return candidate


def read_document(root: Path, path: str) -> str:
    """Return the full text of one document."""
    file = resolve_document(root, path)
    try:
        return file.read_text(encoding="utf-8", errors="replace")
    except OSError as error:
        raise DocumentError(f"cannot read {path}: {error}") from error


def read_section(root: Path, path: str, heading: str) -> str:
    """Return the sections of a document whose heading path contains ``heading``."""
    wanted = heading.strip().lower()
    relative = resolve_document(root, path).relative_to(root.resolve()).as_posix()
    chunks = split_markdown(relative, read_document(root, path))
    matches = [c.text for c in chunks if wanted in c.heading.lower()]
    if not wanted or not matches:
        raise DocumentError(f"no heading matching {heading!r} in {path}")
    return "\n\n".join(matches)


def _sections(text: str) -> list[tuple[str, list[str]]]:
    """Split text into (heading path, lines) sections; headings start a section."""
    sections: list[tuple[str, list[str]]] = [("", [])]
    titles: list[tuple[int, str]] = []
    fence: Optional[str] = None
    for line in text.splitlines():
        marker = FENCE.match(line)
        if fence is None and marker:
            fence = marker.group(1)
        elif fence is not None and line.strip().startswith(fence):
            fence = None
        heading = HEADING.match(line) if fence is None and not marker else None
        if heading:
            level = len(heading.group(1))
            while titles and titles[-1][0] >= level:
                titles.pop()
            titles.append((level, heading.group(2)))
            sections.append((HEADING_SEPARATOR.join(t for _, t in titles), [line]))
        else:
            sections[-1][1].append(line)
    return sections


def _blocks(lines: list[str]) -> list[str]:
    """Group lines into blocks separated by blank lines outside code fences."""
    blocks: list[str] = []
    current: list[str] = []
    fence: Optional[str] = None
    for line in lines:
        marker = FENCE.match(line)
        if fence is None and marker:
            fence = marker.group(1)
        elif fence is not None and line.strip().startswith(fence):
            fence = None
        if fence is None and not marker and not line.strip():
            if current:
                blocks.append("\n".join(current))
                current = []
        else:
            current.append(line)
    if current:
        blocks.append("\n".join(current))
    return blocks


def _pack(blocks: list[str]) -> list[str]:
    """Join blocks into texts of at most MAX_CHUNK_CHARS where blocks allow."""
    texts: list[str] = []
    current: list[str] = []
    size = 0
    for block in blocks:
        if current and size + len(block) + 2 > MAX_CHUNK_CHARS:
            texts.append("\n\n".join(current))
            current, size = [], 0
        current.append(block)
        size += len(block) + 2
    if current:
        texts.append("\n\n".join(current))
    return texts


def split_markdown(path: str, text: str) -> list[Chunk]:
    """Split Markdown into chunks that each belong to one heading path."""
    chunks = []
    for heading, lines in _sections(text):
        body = lines[1:] if heading else lines
        if not any(line.strip() for line in body):
            continue
        for chunk_text in _pack(_blocks(lines)):
            chunks.append(Chunk(path, heading, chunk_text))
    return chunks


def _tokens(text: str) -> list[str]:
    return WORD.findall(text.lower())


def _indexed_text(chunk: Chunk) -> str:
    return f"{chunk.path} {chunk.heading} {chunk.text}"


def _embedded_text(chunk: Chunk) -> str:
    return f"{chunk.path} > {chunk.heading}\n{chunk.text}"


class Bm25:
    """Okapi BM25 ranking over a fixed list of texts."""

    def __init__(self, texts: Sequence[str]) -> None:
        self._counts = []
        document_frequency: dict[str, int] = {}
        for text in texts:
            counts: dict[str, int] = {}
            for token in _tokens(text):
                counts[token] = counts.get(token, 0) + 1
            self._counts.append(counts)
            for token in counts:
                document_frequency[token] = document_frequency.get(token, 0) + 1
        self._lengths = [sum(c.values()) for c in self._counts]
        total = len(texts)
        self._average = (sum(self._lengths) / total) if total else 0.0
        self._idf = {
            token: math.log(1 + (total - df + 0.5) / (df + 0.5))
            for token, df in document_frequency.items()
        }

    def rank(self, query: str) -> list[int]:
        """Indices of texts that match the query, best first."""
        terms = set(_tokens(query))
        scored = []
        for index, counts in enumerate(self._counts):
            norm = 1 - BM25_B + BM25_B * self._lengths[index] / (self._average or 1)
            score = sum(
                self._idf[t] * counts[t] * (BM25_K1 + 1) / (counts[t] + BM25_K1 * norm)
                for t in terms
                if t in counts
            )
            if score > 0:
                scored.append((score, index))
        scored.sort(key=lambda pair: (-pair[0], pair[1]))
        return [index for _, index in scored]


def _cosine(left: Sequence[float], right: Sequence[float]) -> float:
    dot = sum(a * b for a, b in zip(left, right))
    norm = math.sqrt(sum(a * a for a in left)) * math.sqrt(sum(b * b for b in right))
    return dot / norm if norm else 0.0


def _fuse(rankings: list[list[int]]) -> list[tuple[int, float]]:
    """Reciprocal rank fusion of several best-first index rankings."""
    scores: dict[int, float] = {}
    for ranking in rankings:
        for rank, index in enumerate(ranking):
            scores[index] = scores.get(index, 0.0) + 1 / (RRF_K + rank + 1)
    return sorted(scores.items(), key=lambda pair: (-pair[1], pair[0]))


class OllamaEmbedder:
    """Embeds text through an Ollama server's ``/api/embed`` endpoint."""

    def __init__(
        self,
        host: str,
        tag: str,
        prepare: Optional[Callable[[], None]] = None,
    ) -> None:
        self.host = host
        self.name = tag
        self._prepare = prepare

    def embed(self, texts: list[str], is_query: bool) -> list[list[float]]:
        """Return one vector per text, adding the model's task prefix if any."""
        if self._prepare is not None:
            prepare, self._prepare = self._prepare, None
            prepare()
        document_prefix, query_prefix = PREFIXES.get(self.name, ("", ""))
        prefix = query_prefix if is_query else document_prefix
        reply = ollama_models.request_json(
            self.host,
            "/api/embed",
            {"model": self.name, "input": [prefix + text for text in texts]},
            timeout=ollama_models.LOAD_TIMEOUT_SECONDS,
        )
        vectors = reply.get("embeddings")
        if not isinstance(vectors, list) or len(vectors) != len(texts):
            raise ollama_models.OllamaError("unexpected reply from /api/embed")
        return vectors


class SearchIndex:
    """Keeps an up-to-date chunk index of a folder and answers queries."""

    def __init__(
        self,
        root: Path,
        embedder: Optional[Embedder] = None,
        cache_path: Optional[Path] = None,
    ) -> None:
        self.root = root
        self.embedder = embedder
        self.cache_path = cache_path
        self._files: dict[str, tuple[tuple[int, int], list[Chunk]]] = {}
        self._chunks: list[Chunk] = []
        self._bm25 = Bm25([])
        self._vectors = self._load_cache()

    def search(self, query: str, limit: int = DEFAULT_LIMIT) -> SearchResult:
        """Return the best chunks for ``query``, using embeddings when possible."""
        self._refresh()
        if not self._chunks:
            return SearchResult("keyword", [])
        rankings = [self._bm25.rank(query)]
        mode = "keyword"
        if self.embedder is not None:
            try:
                rankings.append(self._semantic_rank(query))
                mode = "hybrid"
            except ollama_models.OllamaError as error:
                LOG.warning("embedding search unavailable, using keywords: %s", error)
        fused = _fuse(rankings)[:limit]
        return SearchResult(mode, [Hit(self._chunks[i], score) for i, score in fused])

    def _refresh(self) -> None:
        current = list_documents(self.root)
        changed = False
        for path in current:
            file = self.root / path
            try:
                stat = file.stat()
                signature = (stat.st_mtime_ns, stat.st_size)
                known = self._files.get(path)
                if known is not None and known[0] == signature:
                    continue
                text = file.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            self._files[path] = (signature, split_markdown(path, text))
            changed = True
        for gone in set(self._files) - set(current):
            del self._files[gone]
            changed = True
        if changed:
            self._chunks = [
                chunk for path in sorted(self._files) for chunk in self._files[path][1]
            ]
            self._bm25 = Bm25([_indexed_text(c) for c in self._chunks])

    def _semantic_rank(self, query: str) -> list[int]:
        self._ensure_vectors()
        query_vector = self.embedder.embed([query], True)[0]
        scored = []
        for index, chunk in enumerate(self._chunks):
            similarity = _cosine(query_vector, self._vectors[_key(chunk)])
            if similarity > 0:
                scored.append((similarity, index))
        scored.sort(key=lambda pair: (-pair[0], pair[1]))
        return [index for _, index in scored[:SEMANTIC_CANDIDATES]]

    def _ensure_vectors(self) -> None:
        pending = {_key(c): c for c in self._chunks if _key(c) not in self._vectors}
        if not pending:
            return
        keys = list(pending)
        for start in range(0, len(keys), EMBED_BATCH_SIZE):
            batch = keys[start : start + EMBED_BATCH_SIZE]
            texts = [_embedded_text(pending[key]) for key in batch]
            for key, vector in zip(batch, self.embedder.embed(texts, False)):
                self._vectors[key] = [round(v, ROUNDED_DIGITS) for v in vector]
        self._save_cache()

    def _load_cache(self) -> dict[str, list[float]]:
        if self.cache_path is None or self.embedder is None:
            return {}
        try:
            data = json.loads(self.cache_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}
        if not isinstance(data, dict) or data.get("model") != self.embedder.name:
            return {}
        vectors = data.get("vectors")
        return vectors if isinstance(vectors, dict) else {}

    def _save_cache(self) -> None:
        if self.cache_path is None:
            return
        live = {_key(c) for c in self._chunks}
        self._vectors = {k: v for k, v in self._vectors.items() if k in live}
        payload = {"model": self.embedder.name, "vectors": self._vectors}
        try:
            self.cache_path.parent.mkdir(parents=True, exist_ok=True)
            temporary = self.cache_path.with_name(self.cache_path.name + ".tmp")
            temporary.write_text(json.dumps(payload), encoding="utf-8")
            temporary.replace(self.cache_path)
        except OSError as error:
            LOG.warning("cannot write embedding cache: %s", error)


def _key(chunk: Chunk) -> str:
    return hashlib.sha256(_embedded_text(chunk).encode("utf-8")).hexdigest()
