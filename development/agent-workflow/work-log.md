# Work log and local notes

Agents should keep two kinds of local-only files. Neither is committed to the
project's history. The project's `AGENTS.md` states where its local-only folder
is and confirms it is ignored by version control; this page covers how to use
it.

## Local-only notes

Check for a project-local notes file at the start of a session. It holds
user-specific, local-only instructions that should not be committed. Do not put
credentials or secrets in it.

## Work log

The work log is a folder inside the local-only working directory that preserves
agent work history across sessions and tools. The local-only directory can also
hold other ad-hoc outputs, such as developer notes, helper scripts, downloaded
references, or test run output. The work log is only the agent history part of
it.

Rules:

- Every discrete work task gets its own Markdown file in the work-log folder.
- Name files `YYYY-MM-DD-HHMM_short-title.md`, for example
  `2026-10-18-2318_recipe_data_gen.md`.
  - The date and time prefix uses 24-hour local time, with no seconds.
  - The title is a short, lowercase, underscore- or hyphen-separated summary of
    the task, 60 characters or fewer.
- Files are append-only. Never rewrite or delete existing entries. Add new
  information below the existing content, for example in a new
  `## Update <timestamp>` section.
- Record the task or issue being worked on, investigation notes, decisions made,
  commands run, test results, and the final outcome, so a later session can pick
  up the context quickly.
- When you skip a test that the
  [test-driven workflow](../testing/README.md#test-driven-workflow) would
  normally require, record the reason here.
