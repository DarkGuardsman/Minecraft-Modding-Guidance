# AGENTS.md

Instructions for AI agents and humans working on this repository. For an
overview of the repository, see [README.md](README.md).

This repository holds shared, project-independent guidance about Minecraft
gameplay and mod development.
It contains Markdown documentation, plus repo tooling under [tools](tools/README.md):
a Python tool with `unittest` tests in [tools/search](tools/search/README.md). There
is no build step; run that tool's tests as its page describes.

## Project layout

| Folder                               | Holds                                                                                      |
| ------------------------------------ | ------------------------------------------------------------------------------------------ |
| [development](development/README.md) | General tool and coding guidance, organized by language or tool                            |
| [minecraft](minecraft/README.md)     | Player-facing game knowledge and code-side modding guidance                                 |
| [references](references/README.md)   | One reference document per non-small source: what it is, when it was read, and corrections |
| [terms](terms/README.md)             | Names used on purpose, including informal ones such as MCP 2.0                             |
| [tools](tools/README.md)             | Scripts for working on this repository, not documentation                                  |

Layout rules:

- `tools/{name}` for scripts that help work on this repository. It is not
  documentation, and each tool folder has its own README and tests.
- `development/{language-or-tool}` for guidance that applies to any project, for
  example `development/java` or `development/junit5`.
- `minecraft/game/{topic}.md` for player-facing information about how the game
  is played and works, and `minecraft/code/{loader}/{version}` for code and
  modding knowledge that depends on the loader or Minecraft version, for example
  `minecraft/code/forge/1.14`.
- `terms/{context}` for names this repository uses on purpose, including
  informal ones. Each context folder has an `index.md` with a table of terms
  (term, summary, details link, source link, verification status) and one short
  page per term with a quote, source, author and date; longer explanations go
  in documentation pages. See [terms](terms/README.md) and the
  [writing rules](terms/writing-rules.md). Add terms for names, abbreviations,
  shorthand, or context-specific words that readers outside that context may
  not know or may misread. Context folders use `index.md` instead of
  `README.md`.
- `references` for reference documents about sources, see
  [Reference documents for sources](#reference-documents-for-sources).
- Each folder has a `README.md` that indexes its pages. Keep pages as plain
  Markdown with relative links so they can later be published as a static site.

## Working on this repository

- Project-specific facts (versions, class names, package paths, Gradle tasks,
  helper classes) belong in each project's own docs, which link back here. Do
  not add them to these pages.
- Do not copy project-specific names or version numbers into these pages. Say
  "read the build file" rather than naming a version.
- Keep player-facing game knowledge under `minecraft/game/` and code-side,
  version-specific Forge or Minecraft details under `minecraft/code/`, because
  APIs differ between Minecraft versions.
- When adding a page, link it from the `README.md` index of its folder. When
  adding a folder, add a `README.md` to it and link it from the parent index.
- When adding or revising documentation, review it for terms that readers
  outside the subject may not know or may misread, including readers who have
  never played Minecraft or written code. Add relevant terms under `terms/`;
  follow its [writing rules](terms/writing-rules.md).

### Writing style: facts with sources

Documentation here must be objective and fact driven. Every claim should be
something a reader can check.

- State facts, not opinions or impressions. Avoid vague wording such as
  "usually", "probably", "should work", or "I think" unless the page also says
  what is uncertain.
- Give a source for each fact: a link to the official documentation, the
  relevant source code (name the version, tag, or commit), or a note on how it
  was verified, such as a build or test result in the project.
- Do not guess. If something is not known or has not been verified, write it
  down as such, for example `Unknown`, `Needs confirmation`, or `Unverified`,
  and say what would confirm it.
- Keep unconfirmed statements clearly separate from confirmed facts, so a reader
  never mistakes a guess for a fact. Do not present assumptions, recalled
  behavior, or inferences from earlier versions as established.
- When a fact is confirmed later, replace the marker with the confirmed
  statement and its source. When a statement turns out to be wrong, correct it
  and keep the source for the correction.
- If sources disagree, follow [Conflicting guidance](#conflicting-guidance)
  instead of choosing silently.

### Keep files small and focused

Keep each file focused so readers can find the relevant guidance without
scanning unrelated detail. Shape pages around the reader's task; see
[Writing for people and AI agents](development/markdown/writing-for-humans-and-ai.md).
The size limits below are maintainer-set starting points, not universal
thresholds; see [Context budget](development/agent-workflow/context-budget.md).

- One point per file. A page covers a single topic and gives the quick
  information a reader needs for it.
- Move detail out. When a topic needs more depth, put the detail in sub-files
  grouped in a folder named for the topic, and link to them from the page where
  a reader needs them.
- Root files are summaries. A `README.md` or other root file of a folder gives
  short bullet points, each linking to the page that holds the detail. It does
  not repeat that detail.
- Split a file when it covers more than one point or when a reader has to scroll
  past material they do not need. Add the new pages to the `README.md` index of
  their folder.
- Link instead of copying. Refer to the page that owns a fact rather than
  restating it, so there is one place to correct it.
- Size limits: 2,000 tokens for an index file (`README.md`, `AGENTS.md`, or a
  root file such as `INDEX.md`) and 10,000 tokens for any other page. These are
  a maintainer-set starting point. See
  [Context budget](development/agent-workflow/context-budget.md).
- Use sub-agents to search and summarize instead of reading many pages in one
  context. See
  [Use sub-agents to protect context](development/agent-workflow/context-budget.md#use-sub-agents-to-protect-context).

### Reference documents for sources

A small source is a single short page or a single section that a reader can open
and check in a minute. Link to it directly. A non-small source is anything
larger, such as a documentation site, a source repository, a specification, or a
long article. Each non-small source gets a reference document under
[references](references/README.md), and other pages link to that document
instead of the source URL.

A reference document records:

- The source: its name, URL, and the version, tag, or commit that was read.
- How it was referenced: for example read online, read from a clone at a commit,
  or confirmed by a build or test.
- When it was referenced: the date, with a new dated entry each time the source
  is read again.
- Corrections to the source: each error, gap, or disagreement found, with the
  date, how it was verified, and the correct statement.

Rules:

- Before citing a non-small source, check [references](references/README.md) for
  an existing document. If there is none, create one and add it to the index
  before linking to it.
- In other pages, link to the reference document and name the part of the source
  you rely on, such as a section, file path, or class. The reference document
  holds the source URL.
- When a source is found to be wrong, record the correction in its reference
  document, not only in the page that found it. Pages that rely on the source
  link to the same document, so the correction is visible to all of them.
- Do not use the source URL directly in other pages, except in the reference
  document itself and in the index of its folder.

## How projects use this repository

- Read the relevant pages before changing code or tests. If a project's own
  guide disagrees with a page here, the project guide wins for that project.
- Agents working in other projects must treat this repository as read-only.
  Propose changes to a human instead of pushing them.
- A project that relies on these pages must not be worked on without them. If
  this repository is missing from the location the project names, agents stop
  and tell the user instead of guessing the rules. See
  [Stop if the guidance repository is missing](development/agent-workflow/README.md#stop-if-the-guidance-repository-is-missing).

### Conflicting guidance

For Forge, the official documentation (<https://docs.minecraftforge.net>) and
source code (<https://github.com/minecraftforge/minecraftforge>) are primary
sources, listed in
[minecraft/code/forge/README.md](minecraft/code/forge/README.md). They
contain errors and gaps, so they can disagree with the pages in this repository,
and the pages here can be wrong too. When guidance conflicts:

- Do not silently pick one. Note the conflict, quoting or linking both sides,
  and ask a human to decide which is correct.
- Check the project's code and build for the version in use, and include what
  you found when you ask.
- Once a human decides, update the documentation in this repository so the
  correction is recorded. If you are not allowed to edit this repository,
  propose the correction to a human instead.

### Gaps between Minecraft versions

Documentation under `minecraft/code/{loader}/{version}` is not always complete
for every version. When a page is missing for the version you are working on, do
not assume no documentation exists:

- Look at the nearest earlier version folder for the same loader (for example,
  check `1.14` when working on `1.15` and `1.15` has a gap), then keep going
  back through earlier versions until you find a relevant page.
- Treat what you find as a starting point. What worked in an earlier version
  usually keeps working unless a newer page says otherwise, but verify it
  against the project's code and build.
- If a newer version's page contradicts an earlier one, the newer page wins for
  that version.
- Say in your notes or answer that the guidance came from an earlier version.
- When you are allowed to propose documentation changes, suggest recording the
  confirmed behavior under the newer version, or noting that it is unchanged.
