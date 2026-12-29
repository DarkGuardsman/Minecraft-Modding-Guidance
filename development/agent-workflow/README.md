# Agent workflow

How coding agents and contributors decide which guidance to follow, and how they
record their work. Nothing here depends on a language, Minecraft version, or mod
loader.

| Page                                   | Covers                                                                                        |
| -------------------------------------- | --------------------------------------------------------------------------------------------- |
| [agents-md.md](agents-md.md)           | Creating `AGENTS.md` for a new project, and keeping it and other agent files from going stale |
| [work-log.md](work-log.md)             | The local work log, local-only notes, and what to record in them                              |
| [context-budget.md](context-budget.md) | File size limits in tokens, and using sub-agents to search and summarize                      |

## Stop if the guidance repository is missing

The rules in this repository are required, not optional. Before an agent edits a
file, runs a build, or creates a commit, it must confirm the guidance repository
is available at the location the project's `AGENTS.md` names. The check is to
open this page (`development/agent-workflow/README.md`) from that location.

If the repository is missing, or the page cannot be opened:

1. **Stop.** Do not edit files, run builds or tests, or create commits. Do not
   guess the rules from memory, from other projects, or from older copies of the
   guidance.
2. **Tell the user.** Say that the shared guidance repository was not found,
   give the path that was checked, and give the clone command for the repository
   URL in the project's `AGENTS.md`.
3. **Wait.** Continue only after the user confirms the repository is cloned, or
   gives a different location to use. Do not clone it unless the user asks,
   because a clone changes the user's machine outside the project.

If the agent can only read, such as answering a question about the code, it may
answer, but it must say that the shared rules were not checked.

The work log lives inside the project and can still be used to note that a task
was stopped for this reason, but only if the project's local-only folder already
exists. Do not create files elsewhere to record it.

## Which pages apply

Load only the pages that match the files you are about to change. Reading every
page for every task wastes context, and some rules are pointless for some files.
For example, the test-driven workflow applies to code but not to Markdown.

Find the row for each kind of file you will edit, read those pages first, and
read more than one row when a change spans several kinds of file.

| You are editing                                          | Read                                                                                                                                                                                                                                  |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Any task                                                 | [Work log](work-log.md), and [Conventional Commits](../conventional-commits/README.md) when you create a commit                                                                                                                       |
| Production Java source                                   | [Java](../java/README.md) and the [test-driven workflow](../testing/README.md#test-driven-workflow)                                                                                                                                   |
| Test source                                              | [Testing](../testing/README.md) and [JUnit 5](../junit5/README.md)                                                                                                                                                                    |
| Mod code (registries, items, blocks, recipes, menus)     | [Minecraft project setup](../../minecraft/code/project-setup.md) and the page for the loader and version in `minecraft/code/`                                                                                                          |
| Container menus, slots, or inventory screens             | The containers page for the loader and version under `minecraft/code/`                                                                                                                                                                 |
| Custom recipes in code                                   | The recipes page for the loader under `minecraft/code/`                                                                                                                                                                                |
| Build scripts and dependency setup                       | The build-script page for the loader under `minecraft/code/`                                                                                                                                                                           |
| Markdown, comments, or other text-only files             | No code rules. Skip the test-driven workflow. Read [Markdown](../markdown/README.md), which links the writing rules (facts with sources, small files, reference documents), and follow the project's own documentation and lint rules |
| Git hooks or hook scripts                                | [Git hooks](../git-hooks/README.md), plus [Conventional Commits](../conventional-commits/README.md) for a `commit-msg` hook                                                                                                           |
| Formatter or static analysis configuration, suppressions | [Static analysis and formatting](../java/static-analysis.md)                                                                                                                                                                          |
| Manual test playbooks or in-game UI testing              | [Test playbooks](../testing/playbooks.md) and [Minecraft Mod MCP UI testing](../../minecraft/code/mcp-ui-testing.md)                                                                                                                   |

Apply the [test-driven workflow](../testing/README.md#test-driven-workflow)
whenever the row says production source, test source, build scripts, or
generators. Do not apply it to text-only changes.

A project's own guide wins over a page here when the two disagree.

## How a project should reference this

A project's `AGENTS.md` (or equivalent entry file that its agents always read)
should:

- Say where the guidance repository is expected to be cloned, and that it is
  read-only for agents.
- Tell agents to stop, and report it to the user, when the repository is
  missing. See
  [Stop if the guidance repository is missing](#stop-if-the-guidance-repository-is-missing).
  Include the clone URL and command so the user can fix it quickly.
- Link to this page so agents can look up which pages apply, rather than copying
  the table above, so it cannot go stale.
- Map the project's own folders onto the rows above when that helps, for example
  which source folder is production code and which is tests.
- Keep the project's local facts, such as where its local-only folder is, in the
  project itself.

If the guidance repository is not available, the agent stops and tells the user.
It does not continue by guessing the rules.

See [Creating and maintaining AGENTS.md](agents-md.md) for a template, a setup
checklist for new projects, and the steps that keep agent files current.
