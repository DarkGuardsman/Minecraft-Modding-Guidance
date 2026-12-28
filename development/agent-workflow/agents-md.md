# Creating and maintaining AGENTS.md

How to write the entry file that coding agents read first in a project, and how
to keep it and the project's other agent files correct over time. Nothing here
depends on a language, Minecraft version, or mod loader.

`AGENTS.md` is the file agents always load. It should be short, factual, and
mostly made of pointers. Detailed rules live in the shared guidance repository
and in the project's own docs. A short file that points to the right place goes
stale far more slowly than a long file that copies it.

## Principles

- **Point, do not copy.** Name the file that holds a fact (version, command,
  policy, layout) instead of repeating its value. A copied value is wrong the
  day the source changes.
- **Keep it short.** Agents load the whole file for every task. Put only what is
  needed for every task here, and link to the rest.
- **Narrow by task.** Map the project's folders to the guidance pages that
  apply, so an agent editing Markdown does not load code rules, and an agent
  editing code does not skip the test-driven workflow. See
  [Which pages apply](README.md#which-pages-apply).
- **Write for the reader's task.** Use descriptive headings and task-oriented
  procedures where appropriate. See
  [Writing for people and AI agents](../markdown/writing-for-humans-and-ai.md).
- **One source per fact.** If a rule belongs to every project, it lives in the
  shared repository. If it is only true for this project, it lives in the
  project's docs. `AGENTS.md` links to either.
- **Stop when the shared rules are missing.** `AGENTS.md` must tell agents to
  stop and report to the user if the shared guidance repository is not found,
  instead of continuing without it. See
  [Stop if the guidance repository is missing](README.md#stop-if-the-guidance-repository-is-missing).
- **Write for verification.** Every command, path, and link in the file must be
  something an agent can run or open and check.
- **Do not store secrets.** Credentials, tokens, and personal paths belong in
  the local-only notes, never in a committed file.

## What a new project's AGENTS.md should contain

Include the sections below, in roughly this order. Drop a section only when it
truly does not apply.

| Section                   | What it holds                                                                                                                                                                                     |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Project info              | What the project is, and the files that define its identity and versions (build file, properties file, mod metadata). File names, not values.                                                     |
| Common commands           | Build, test, lint, and run commands, copied from a command that was actually run. State the working directory and any required tool version source.                                               |
| Shared guidance rules     | Where the guidance repository is cloned, its URL and clone command, that it is read-only, an instruction to stop and tell the user when it is missing, and a folder-to-page map for this project. |
| Project docs              | Links to the project's own developer docs, such as a layout page, testing practices, and setup guide.                                                                                             |
| Policies                  | Links to contribution, pull request, and AI usage policies. Link only; never paraphrase a policy, so it cannot drift from the original.                                                           |
| Local notes and work log  | Where the local-only folder is, that version control ignores it, the notes file to check at session start, and the work-log folder.                                                               |
| Task tracking             | Where the roadmap or issue board is, if the project has one.                                                                                                                                      |
| Tooling-specific pointers | Skills, MCP servers, or scripts that agents should use for this project, each with a link to its own instructions.                                                                                |

### Folder-to-page map

The most useful part of the file for narrowing context. For each kind of file in
the project, list the guidance pages to read before editing it. Start from the
rows in [Which pages apply](README.md#which-pages-apply), then replace the
generic row names with the project's real folders. Typical rows:

- Production source folders: language rules, project setup, the loader and
  version page, and the test-driven workflow.
- Test source folders: testing and test-framework rules, and any
  version-specific testing page.
- Build files: the build-script page for the loader.
- Markdown-only changes: no code rules and no test-driven workflow, but the
  project's lint command.
- Creating a commit: the conventional commits page.

### Template

Copy this into a new project and fill in the placeholders. Replace each
bracketed item with a real file, command, or link, and delete any section that
does not apply.

```markdown
# AGENTS.md

Guidance for AI coding agents and contributors working in this repository.

## Project Info

- **Project**: [name and one-line description]
- **Versions**: see [file that defines the game, loader, and Java versions]. Do
  not copy the values into other docs.
- **Build tool**: [tool and wrapper script]

## Common Commands

- Build: `[command]`
- Run tests: `[command]` ([working directory or notes])
- Lint docs: `[command]`

## Shared Guidance Rules

Project-independent rules live in the shared guidance repository ([URL]),
expected as a sibling clone at `[path]` (clone with `git clone [URL] [path]`).
Treat it as read-only.

**Before doing anything else, confirm the repository exists by opening
`[path]/development/agent-workflow/README.md`. If it is missing, stop. Do not
edit files, run builds, or create commits, and do not guess the rules. Tell the
user the repository was not found, give the path you checked and the clone
command above, and wait for them to confirm.**

Read only the pages that match the files you will edit, using the rules index
(`development/agent-workflow/README.md`). In this project:

- [Production source folders]: read [pages].
- [Test source folders]: read [pages].
- [Build files]: read [pages].
- Markdown only: no code rules and no test-driven workflow. Run [lint command].
- Creating a commit: read `development/conventional-commits`.

## Project Docs

- [Project layout](docs/dev/project-layout.md)
- [Test practices](docs/dev/testing.md)

## Policies

- [AI usage policy](docs/policies/ai-usage-policy.md)

## Local Notes and Work Log

Check `[local folder]/USER_NOTES.md` (if present) at the start of a session. Log
each task in `[local folder]/ai-work-log/`, following
`development/agent-workflow/work-log.md` in the guidance repository. The local
folder is ignored by version control.
```

## Setting up a new project

1. Read an existing project's `AGENTS.md` that uses this guidance, and use the
   template above as the starting point.
2. List the files that define the project's versions and identity. Name them in
   the file instead of writing the values.
3. Run each command you plan to list, from a clean checkout, and record the
   working directory and any prerequisite (such as a required Java version). Do
   not list a command you have not run.
4. Map the project's real folders onto the guidance pages, and open every page
   you link to confirm it exists. Add the clone URL, the clone command, and the
   stop-if-missing instruction from the template to the shared guidance section.
5. Confirm the local-only folder is listed in the ignore file, and that the
   work-log and notes conventions match [Work log and local notes](work-log.md).
6. Add the project's own developer docs (layout, testing, setup) and link them.
   Keep project facts there, not in the shared repository.
7. Link policies instead of restating them.
8. Create any tool-specific entry files the project's agents need (see below),
   each pointing to `AGENTS.md`.
9. Add the lint or link check the project uses for Markdown, and run it on the
   new files.
10. Record the work in the work log.

## Other agent files

Some tools look for their own file instead of, or in addition to, `AGENTS.md`.
Do not duplicate content into them.

- Keep `AGENTS.md` as the single source of truth for project instructions.
- Make each tool-specific file a thin pointer: a one-line instruction to read
  `AGENTS.md`, plus only the settings that tool alone needs. Use the tool's
  import or include syntax when it has one.
- Skills, MCP configuration, and scripts for a specific tool each get their own
  page. `AGENTS.md` links to them, and the page holds the details.
- Treat path-scoped rule files as a copy of the folder-to-page map. When the map
  changes, update them in the same change.
- Remove tool-specific files that no one uses. An empty or outdated rules folder
  misleads agents.

## Keeping agent files from going stale

Agent files go wrong silently, because nothing fails when a command is renamed
or a link breaks. Build checks into the normal workflow instead of relying on
memory.

### Update when these change

Change `AGENTS.md` and the related agent files in the same change that causes
them to be wrong. Typical triggers:

- A build, test, lint, or run command is added, renamed, or removed.
- A source, test, or documentation folder is added, moved, or removed, or a new
  kind of file needs its own guidance pages.
- A project doc that the file links to is renamed, split, or deleted.
- The loader, Minecraft version, or Java version policy changes. Update the page
  map to the pages for the new version.
- The shared guidance repository adds, moves, or removes a page that the map
  references.
- A policy, such as the AI usage or pull request policy, is added or moved.
- A skill, script, or tool that agents are told to use is added, changed, or
  removed.
- A task shows that agents repeatedly guessed wrong or missed a rule. Add the
  missing pointer, not a copy of the rule.

### Check at the end of each task

Before finishing a task, take a moment to check whether the work made an agent
file wrong:

1. Did the change move, rename, or delete a file or folder that `AGENTS.md` or a
   linked doc names?
2. Did it change a command that the file lists?
3. Did it add a kind of file that no row of the folder-to-page map covers?

If the answer to any is yes, update the file in the same change, or say in the
final report that it needs an update. When a project's policy restricts AI edits
to documentation, propose the edit to a human instead.

### Review periodically

On a regular schedule, such as before each release or when the shared guidance
changes:

1. Run every command in `Common Commands` from a clean checkout and confirm it
   works as written.
2. Open every link and path in `AGENTS.md` and the files it links. A Markdown
   link checker or the project's lint step can automate this.
3. Compare the folder-to-page map with the actual folders, and with the pages
   that exist in the shared repository.
4. Search the agent files for copied values, such as version numbers, that
   should be pointers instead, and replace them.
5. Delete sections that no longer apply, and shorten any section that has grown.
   A file that keeps growing stops being read.
6. Check that the tool-specific files still point to `AGENTS.md` and contain no
   duplicated rules.
7. Log the review in the work log with the date and anything that was changed.

### Make drift visible

- Add `AGENTS.md` and the agent files to the same Markdown lint and link checks
  as the rest of the documentation.
- Add an item to the pull request template: "Updated `AGENTS.md` and linked
  agent docs if commands, folders, or tools changed."
- Name an owner for the agent files, or say in the contributing docs that every
  contributor who changes a listed command or folder owns the update.
- When an agent finds an inaccurate instruction, it should report the
  discrepancy and the correct fact in its final report or work log, even if it
  was not allowed to edit the file.

## Quick checklist

- [ ] The file is short, and every fact is a pointer to a file, command, or
      link.
- [ ] No version numbers, secrets, or copied policy text.
- [ ] Every command was run and works from the stated directory.
- [ ] Every link and path opens.
- [ ] The folder-to-page map covers every kind of file in the project, including
      Markdown-only changes.
- [ ] The shared guidance section tells agents to stop and report to the user
      when the guidance repository is missing, and gives the clone command.
- [ ] The local-only folder is ignored by version control.
- [ ] Tool-specific files only point back to `AGENTS.md`.
- [ ] A trigger list, end-of-task check, and periodic review are in place.
