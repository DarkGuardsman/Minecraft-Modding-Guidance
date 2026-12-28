# Git hooks

How a project stores and enables Git hooks. The Git behavior below comes from
the [Git hooks manual](../../references/git-hooks-manual.md). For commit message
rules, see [Conventional Commits](../conventional-commits/README.md).

## What Git does

Facts from the Git hooks manual (the "DESCRIPTION", "pre-commit", and
"commit-msg" sections):

- Git looks for hooks in `$GIT_DIR/hooks`. The `core.hooksPath` configuration
  variable changes that directory.
- A hook without the executable bit is ignored.
- Git runs a hook from the root of the working tree in a non-bare repository.
- `pre-commit` takes no parameters. A non-zero exit aborts `git commit` before
  the commit is created.
- `commit-msg` takes one parameter: the name of the file that holds the proposed
  commit message. A non-zero exit aborts the command.
- Both hooks can be bypassed with `--no-verify`, so a hook is a convenience
  check and not a guarantee. Run the same checks in CI when they must hold.

## Practices

These are conventions used by projects that follow this guidance. They are not
Git requirements.

- Keep hook scripts in the repository, so every contributor gets the same checks
  and changes are reviewed.
- Enable them once per clone with a documented command, for example
  `git config core.hooksPath <folder>`, or with a build task. Record the exact
  command in the project's own docs.
- Check only what the commit contains. A `pre-commit` hook that formats or lints
  should look at staged files only, so it stays fast.
- Refuse the commit when a staged file also has unstaged edits, and tell the
  user to stage them. A check run on the working copy would otherwise judge
  content that is not in the commit.
- Print the file, the rule, and the command that fixes it. For a formatter,
  include the exact fix command.
- Keep a `commit-msg` hook in step with the shared
  [Conventional Commits](../conventional-commits/README.md) rules: same types,
  same scope rule, and a failure message with a valid example.
- On platforms that need the executable bit, say how to set it in the project
  docs, because Git ignores hooks without it.

## Project-specific facts

Install commands, hook folder names, the tools a hook calls, and required
runtime versions differ per project. Record them in the project's developer
docs, not here.
