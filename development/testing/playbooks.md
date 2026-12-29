# Test playbooks

A test playbook is a reusable, step-by-step procedure for preparing or operating
a manual test environment. Playbooks complement automated tests. They do not
replace assertions that can be tested reliably in code. For game UI playbooks,
also read
[Minecraft Mod MCP UI testing](../../minecraft/code/mcp-ui-testing.md).

## Scope and location

- Keep one focused procedure in each Markdown file in a single playbook folder,
  and record that folder in the project's docs.
- Give each playbook one task, a clear starting state, and a verifiable
  completion state. Split unrelated setup and test actions into separate
  playbooks that link to each other.
- Keep suite-wide names, safety rules, and pass/fail cases in one suite
  overview. Keep reusable operational steps in the playbooks.
- Use short, action-oriented, lowercase kebab-case file names, such as
  `prepare-and-confirm-suite-world.md`.

## Contents

Include these sections when they apply:

1. **Purpose**: what the procedure accomplishes and when to use it.
2. **Prerequisites**: the required app, screen, world, configuration, or earlier
   playbooks.
3. **Steps**: concrete actions in order, with exact commands or UI labels where
   consistency matters, and any readiness check.
4. **Completion checks**: observable conditions that prove it succeeded.
5. **Failure and safety**: when to stop, what state must not change, and how to
   leave the environment safely.
6. **Related playbooks**: relative links to prerequisites and follow-up
   procedures.

Do not leave prerequisites, success conditions, or safety behavior implicit.

## Repeatability and safety

- Make steps repeatable and non-destructive by default. Scope any permitted
  change to a dedicated test resource and state that scope.
- Preserve unrelated user data. Never make deletion, overwriting, or cleanup a
  default setup step. When an existing resource conflicts with the expected test
  state, say how to stop safely.
- Prefer observable readiness checks over fixed delays. When a wait is needed,
  say what to wait to see.
- Make a missing prerequisite actionable: name the playbook that creates it
  instead of only saying stop.
- Do not repeat a shared procedure. Put it in one playbook and link to it, so
  copies cannot drift. Do the same for suite names and suite-wide constraints.
- When a playbook makes an exception to a general safety rule, name the
  exception in both places and link them, so a literal reader never meets two
  conflicting instructions.
- Keep procedures usable by a human or an approved control tool. Do not assume a
  tool is connected; say how to confirm its live state first.

## Add or update a playbook

1. Check whether an existing playbook owns the procedure. Extend it if the work
   stays one focused task; otherwise add a new file.
2. Document prerequisites, ordered steps, completion checks, and safe failure
   handling.
3. Add it to the suite overview and link it from the playbooks that depend on
   it.
4. Check every relative link, and confirm the procedure still matches the
   application.
5. Run the project's [Markdown lint](../markdown/README.md).
