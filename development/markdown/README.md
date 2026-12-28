# Markdown

Rules for writing, formatting, and linting Markdown documentation. Config file
locations and the list of lint exceptions belong in each project's own docs.

## Writing

Documentation must be objective, small, and checkable. The writing rules are
owned by this repository's [AGENTS.md](../../AGENTS.md):

- [Writing style: facts with sources](../../AGENTS.md#writing-style-facts-with-sources):
  state verifiable facts, give a source for each, and mark anything unverified.
- [Keep files small and focused](../../AGENTS.md#keep-files-small-and-focused):
  one point per page, summaries in root files, detail in linked sub-files.
- [Reference documents for sources](../../AGENTS.md#reference-documents-for-sources):
  link large sources through a reference document instead of the source URL.
- [Writing for people and AI agents](writing-for-humans-and-ai.md): organize
  content around the reader's goal, make pages navigable, and keep agent
  guidance complementary to human-facing documentation.

A project that uses these pages follows the same rules for its own docs, unless
its docs say otherwise.

## Formatting

This repository uses [`Prettier`](../../references/prettier.md) `v3.10.3`. Run
`npm run format:md` to format Markdown files. Run `npm run check:md-format` to
check formatting without changing files; CI runs this check on pushes and pull
requests.

- The configuration is in [`.prettierrc.json`](../../.prettierrc.json). It sets
  `printWidth` to 80 and `proseWrap` to `preserve`. Prettier does not reflow
  prose to fit the print width or change its existing line wrapping.
- `.prettierignore` excludes build output and local-only folders from formatting.

## Linting

This repository uses
[`markdownlint-cli2`](../../references/markdownlint-cli2.md) `v0.25.0`. Run
`npm ci` to install it, then run `npm run lint:md`. The same command runs in CI
on pushes and pull requests.

- The configuration is in
  [`.markdownlint-cli2.jsonc`](../../.markdownlint-cli2.jsonc). It checks
  Markdown files recursively and excludes build output and local-only folders.
- It keeps the standard rules enabled. For the listed index/reference files,
  `MD013` ignores table rows because Markdown table cells cannot wrap onto
  separate lines.
- Run `npm run lint:md` after editing any Markdown file, and fix what it
  reports.
- Write Markdown that passes the standard rule set even when a project relaxes
  some rules: one top-level heading per file, blank lines around headings,
  lists, and fenced code blocks, a language or `text` on every fenced code
  block, a trailing newline, and consistently formatted tables.
- Add an exception only for a file whose existing format cannot reasonably
  change. Make it a narrowly filtered, file-specific override, not a global rule
  change.
- Do not rely on inline suppression comments. A project may disable them, in
  which case they have no effect.
- Exclude local-only folders (notes, scratch work, build output) from linting so
  private notes do not fail the check.

## Suspicious characters

- A project can lint for control characters and invisible or directional Unicode
  characters. Such characters can come from pasted text.
- When the check flags a file, remove the character. Do not add an exception.
- Paste text from other tools carefully, and treat the check as a focused
  character test, not a guarantee against every rendering problem.
