"""Tests for docsearch: Markdown chunking, document access and search."""

from __future__ import annotations

import json
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import docsearch
import ollama_models


def write(root: Path, name: str, text: str) -> Path:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


class TempRootTestCase(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)


class SplitMarkdownTest(unittest.TestCase):
    def test_sections_carry_their_heading_path(self) -> None:
        text = "# Top\nintro\n## Child\nchild body\n## Other\nother body\n"
        chunks = docsearch.split_markdown("a.md", text)
        self.assertEqual(
            ["Top", "Top > Child", "Top > Other"], [c.heading for c in chunks]
        )
        self.assertIn("child body", chunks[1].text)
        self.assertEqual({"a.md"}, {c.path for c in chunks})

    def test_text_before_first_heading_has_empty_heading(self) -> None:
        chunks = docsearch.split_markdown("a.md", "preamble\n# Title\nbody\n")
        self.assertEqual(["", "Title"], [c.heading for c in chunks])

    def test_hash_lines_inside_code_fences_are_not_headings(self) -> None:
        text = "# Real\n```bash\n# just a comment\n```\nafter\n"
        chunks = docsearch.split_markdown("a.md", text)
        self.assertEqual(["Real"], [c.heading for c in chunks])
        self.assertIn("# just a comment", chunks[0].text)

    def test_heading_without_body_is_skipped(self) -> None:
        chunks = docsearch.split_markdown("a.md", "# Parent\n## Child\nbody\n")
        self.assertEqual(["Parent > Child"], [c.heading for c in chunks])

    def test_long_section_is_split_at_blank_lines(self) -> None:
        paragraphs = [f"paragraph {n} " + "x" * 400 for n in range(10)]
        text = "# Long\n" + "\n\n".join(paragraphs) + "\n"
        chunks = docsearch.split_markdown("a.md", text)
        self.assertGreater(len(chunks), 1)
        self.assertEqual({"Long"}, {c.heading for c in chunks})
        for chunk in chunks:
            self.assertLessEqual(len(chunk.text), docsearch.MAX_CHUNK_CHARS)

    def test_code_block_is_not_split_at_its_blank_lines(self) -> None:
        code = "```\n" + "line\n\nline\n" * 3 + "```\n"
        text = "# Code\n" + "y" * 1950 + "\n\n" + code
        chunks = docsearch.split_markdown("a.md", text)
        joined = [c.text for c in chunks if "```" in c.text]
        self.assertEqual(1, len(joined))
        self.assertEqual(2, joined[0].count("```"))


class DocumentAccessTest(TempRootTestCase):
    def test_lists_markdown_files_sorted_and_relative(self) -> None:
        write(self.root, "b.md", "b")
        write(self.root, "docs/a.md", "a")
        write(self.root, "notes.txt", "x")
        self.assertEqual(["b.md", "docs/a.md"], docsearch.list_documents(self.root))

    def test_excluded_folders_are_not_listed(self) -> None:
        write(self.root, "node_modules/pkg/readme.md", "x")
        write(self.root, ".git/notes.md", "x")
        write(self.root, "keep.md", "x")
        self.assertEqual(["keep.md"], docsearch.list_documents(self.root))

    def test_read_document_returns_text(self) -> None:
        write(self.root, "docs/a.md", "héllo")
        self.assertEqual("héllo", docsearch.read_document(self.root, "docs/a.md"))

    def test_read_document_rejects_parent_traversal(self) -> None:
        write(self.root.parent, "outside.md", "secret")
        self.addCleanup((self.root.parent / "outside.md").unlink)
        with self.assertRaises(docsearch.DocumentError):
            docsearch.read_document(self.root, "../outside.md")

    def test_read_document_rejects_absolute_path(self) -> None:
        outside = write(self.root.parent, "outside2.md", "secret")
        self.addCleanup(outside.unlink)
        with self.assertRaises(docsearch.DocumentError):
            docsearch.read_document(self.root, str(outside))

    def test_read_document_rejects_non_markdown(self) -> None:
        write(self.root, "a.txt", "x")
        with self.assertRaises(docsearch.DocumentError):
            docsearch.read_document(self.root, "a.txt")

    def test_read_document_rejects_missing_file(self) -> None:
        with self.assertRaises(docsearch.DocumentError):
            docsearch.read_document(self.root, "missing.md")

    def test_read_document_rejects_excluded_folder(self) -> None:
        write(self.root, "node_modules/a.md", "x")
        with self.assertRaises(docsearch.DocumentError):
            docsearch.read_document(self.root, "node_modules/a.md")

    def test_read_section_returns_matching_sections_only(self) -> None:
        write(self.root, "a.md", "# A\nalpha\n## Build\nrun gradle\n## Test\nrun tests\n")
        text = docsearch.read_section(self.root, "a.md", "build")
        self.assertIn("run gradle", text)
        self.assertNotIn("run tests", text)

    def test_read_section_without_match_fails(self) -> None:
        write(self.root, "a.md", "# A\nalpha\n")
        with self.assertRaises(docsearch.DocumentError):
            docsearch.read_section(self.root, "a.md", "nothing")


class ConceptEmbedder:
    """Fake embedder that maps synonym groups onto one vector dimension."""

    name = "fake"
    GROUPS = (("car", "automobile", "vehicle"), ("fruit", "apple", "banana"))

    def __init__(self) -> None:
        self.calls: list[list[str]] = []

    def embed(self, texts: list[str], is_query: bool) -> list[list[float]]:
        self.calls.append(list(texts))
        vectors = []
        for text in texts:
            words = text.lower().split()
            vectors.append(
                [float(sum(w in group for w in words)) for group in self.GROUPS]
            )
        return vectors


class FailingEmbedder:
    name = "failing"

    def embed(self, texts: list[str], is_query: bool) -> list[list[float]]:
        raise ollama_models.OllamaError("down")


class KeywordSearchTest(TempRootTestCase):
    def test_finds_chunk_by_identifier(self) -> None:
        write(self.root, "a.md", "# Build\nRun spotlessApply before committing\n")
        write(self.root, "b.md", "# Other\nNothing relevant here\n")
        result = docsearch.SearchIndex(self.root).search("spotlessApply")
        self.assertEqual("keyword", result.mode)
        self.assertEqual(["a.md"], [h.chunk.path for h in result.hits])

    def test_matches_on_file_name_and_heading(self) -> None:
        write(self.root, "testing.md", "# Mocks\nbody text\n")
        by_file = docsearch.SearchIndex(self.root).search("testing")
        by_heading = docsearch.SearchIndex(self.root).search("mocks")
        self.assertEqual(1, len(by_file.hits))
        self.assertEqual(1, len(by_heading.hits))

    def test_best_match_ranks_first_and_limit_applies(self) -> None:
        write(self.root, "a.md", "# One\nforge forge forge\n")
        write(self.root, "b.md", "# Two\nforge\n")
        write(self.root, "c.md", "# Three\nforge\n")
        result = docsearch.SearchIndex(self.root).search("forge", limit=2)
        self.assertEqual(2, len(result.hits))
        self.assertEqual("a.md", result.hits[0].chunk.path)

    def test_no_match_returns_no_hits(self) -> None:
        write(self.root, "a.md", "# One\nhello\n")
        self.assertEqual([], docsearch.SearchIndex(self.root).search("zzz").hits)

    def test_empty_corpus_returns_no_hits(self) -> None:
        self.assertEqual([], docsearch.SearchIndex(self.root).search("a").hits)

    def test_index_follows_added_edited_and_deleted_files(self) -> None:
        index = docsearch.SearchIndex(self.root)
        first = write(self.root, "a.md", "# One\nalpha\n")
        self.assertEqual(1, len(index.search("alpha").hits))
        first.write_text("# One\nbeta changed length\n", encoding="utf-8")
        self.assertEqual([], index.search("alpha").hits)
        self.assertEqual(1, len(index.search("beta").hits))
        write(self.root, "b.md", "# Two\nbeta\n")
        self.assertEqual(2, len(index.search("beta").hits))
        first.unlink()
        self.assertEqual(["b.md"], [h.chunk.path for h in index.search("beta").hits])


class HybridSearchTest(TempRootTestCase):
    def test_embeddings_find_synonyms_that_keywords_miss(self) -> None:
        write(self.root, "cars.md", "# Garage\nthe automobile is parked\n")
        write(self.root, "food.md", "# Kitchen\nthe banana is ripe\n")
        index = docsearch.SearchIndex(self.root, embedder=ConceptEmbedder())
        result = index.search("car")
        self.assertEqual("hybrid", result.mode)
        self.assertEqual("cars.md", result.hits[0].chunk.path)

    def test_failed_embedding_falls_back_to_keywords(self) -> None:
        write(self.root, "a.md", "# One\nalpha\n")
        index = docsearch.SearchIndex(self.root, embedder=FailingEmbedder())
        result = index.search("alpha")
        self.assertEqual("keyword", result.mode)
        self.assertEqual(1, len(result.hits))

    def test_unchanged_chunks_are_embedded_only_once(self) -> None:
        write(self.root, "a.md", "# One\nalpha\n")
        embedder = ConceptEmbedder()
        index = docsearch.SearchIndex(self.root, embedder=embedder)
        index.search("car")
        index.search("fruit")
        document_calls = [c for c in embedder.calls if "alpha" in " ".join(c)]
        self.assertEqual(1, len(document_calls))

    def test_cache_file_is_reused_by_a_new_index(self) -> None:
        write(self.root, "a.md", "# One\nalpha\n")
        cache = self.root.parent / "embeddings-cache-test.json"
        self.addCleanup(lambda: cache.unlink(missing_ok=True))
        docsearch.SearchIndex(
            self.root, embedder=ConceptEmbedder(), cache_path=cache
        ).search("car")
        self.assertTrue(cache.is_file())
        embedder = ConceptEmbedder()
        docsearch.SearchIndex(self.root, embedder=embedder, cache_path=cache).search(
            "car"
        )
        self.assertFalse(any("alpha" in " ".join(c) for c in embedder.calls))

    def test_cache_for_a_different_model_is_ignored(self) -> None:
        write(self.root, "a.md", "# One\nalpha\n")
        cache = self.root.parent / "embeddings-cache-other.json"
        self.addCleanup(lambda: cache.unlink(missing_ok=True))
        docsearch.SearchIndex(
            self.root, embedder=ConceptEmbedder(), cache_path=cache
        ).search("car")
        other = ConceptEmbedder()
        other.name = "other-model"
        docsearch.SearchIndex(self.root, embedder=other, cache_path=cache).search("car")
        self.assertTrue(any("alpha" in " ".join(c) for c in other.calls))


class FakeEmbedHandler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length))
        self.server.requests.append((self.path, body))
        count = len(body["input"]) if isinstance(body["input"], list) else 1
        data = json.dumps({"embeddings": [[1.0, 0.0]] * count}).encode()
        self.send_response(200)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args: object) -> None:
        """Silence request logging."""


class OllamaEmbedderTest(unittest.TestCase):
    def setUp(self) -> None:
        self.server = HTTPServer(("127.0.0.1", 0), FakeEmbedHandler)
        self.server.requests = []
        self.host = f"http://127.0.0.1:{self.server.server_port}"
        thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def test_nomic_gets_document_and_query_prefixes(self) -> None:
        embedder = docsearch.OllamaEmbedder(self.host, "nomic-embed-text")
        embedder.embed(["a", "b"], is_query=False)
        embedder.embed(["q"], is_query=True)
        path, body = self.server.requests[0]
        self.assertEqual("/api/embed", path)
        self.assertEqual("nomic-embed-text", body["model"])
        self.assertEqual(["search_document: a", "search_document: b"], body["input"])
        self.assertEqual(["search_query: q"], self.server.requests[1][1]["input"])

    def test_model_without_prefixes_sends_text_unchanged(self) -> None:
        embedder = docsearch.OllamaEmbedder(self.host, "bge-m3")
        embedder.embed(["a"], is_query=True)
        self.assertEqual(["a"], self.server.requests[0][1]["input"])

    def test_prepare_runs_once_before_first_request(self) -> None:
        calls = []
        embedder = docsearch.OllamaEmbedder(
            self.host, "bge-m3", prepare=lambda: calls.append(len(self.server.requests))
        )
        embedder.embed(["a"], is_query=False)
        embedder.embed(["b"], is_query=False)
        self.assertEqual([0], calls)

    def test_unreachable_server_raises_ollama_error(self) -> None:
        embedder = docsearch.OllamaEmbedder("http://127.0.0.1:1", "bge-m3")
        with self.assertRaises(ollama_models.OllamaError):
            embedder.embed(["a"], is_query=False)


if __name__ == "__main__":
    unittest.main()
