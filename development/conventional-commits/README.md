# Conventional Commits

Use Conventional Commit messages so the intent of each change is clear and the commit history can support user-facing changelogs and release notes.

For the official standard, see the [Conventional Commits 1.0.0 specification](https://www.conventionalcommits.org/en/v1.0.0/), including its [summary](https://www.conventionalcommits.org/en/v1.0.0/#summary), [specification](https://www.conventionalcommits.org/en/v1.0.0/#specification), and [examples](https://www.conventionalcommits.org/en/v1.0.0/#examples).

## Format

Use a type, an optional lowercase scope, a colon and space, and a short description:

```text
<type>(<scope>): <description>
```

- The scope is optional and names the area of the project that changed, such as `missiles` or `config`. Use lowercase letters, spaces, or hyphens.
- Write the description in the imperative mood and keep it short, for example `add health to missiles`, not `added health to missiles`.
- Place `!` before the colon to mark a breaking change, for example `feat(api)!: remove the legacy launch method`.
- Add an optional body or footer after a blank line when more context is needed. Use a `BREAKING CHANGE:` footer to describe what breaks and how to migrate.

```text
feat(missiles): add health to missiles
```

## Types

| Type          | Use it for                                                              |
|---------------|-------------------------------------------------------------------------|
| `feat`        | A new user-facing feature intended for release                          |
| `fix`         | A defect that affects users in a released version                       |
| `migration`   | Work that migrates or updates dependencies such as Minecraft or Forge   |
| `docs`        | Documentation-only changes                                              |
| `style`       | Formatting changes that do not affect behavior                          |
| `refactor`    | Internal restructuring that changes neither behavior nor fixes a defect |
| `perf`        | A change whose purpose is better performance                            |
| `test`        | Adding or changing tests                                                |
| `build`       | Build system or dependency changes                                      |
| `ci`          | Continuous-integration configuration changes                            |
| `chore`       | Maintenance that does not change user-facing behavior                   |
| `revert`      | Reverting an earlier commit                                             |

Choose the type by the change's impact and release status, not by how large it is:

- Use `feat` only for features users will see in a release. Use `refactor` or `chore` for internal rework.
- Use `fix` only for defects in a released version. For a problem that was never released, use `refactor` or `chore` as appropriate.
- Use `migration` for refactor-style work that moves the project to a new Minecraft, loader, or other dependency version. It keeps migration work distinct from a released feature or fix. Use `refactor` for internal restructuring that is not migration work.
- Keep one logical change per commit so its type and description stay accurate.

## Examples

```text
feat(missiles): add health to missiles
fix(config): preserve released configuration behavior
refactor(registry): simplify internal registration flow
migration(forge): update to the next Forge version
docs: describe how to run the tests
chore: clean up development-only files
```

## Project-specific additions

All projects are assumed to support every type listed above, including `migration`. A project that does not support a type should list it as unsupported in its own docs.

A project may also add types or tighten the rules, for example by enforcing the format with a `commit-msg` hook. A hook that enforces this guide should accept exactly the types listed above, with an optional `!` breaking-change marker and a scope of lowercase letters, spaces, or hyphens. If the hook disagrees with this page, the hook decides what is accepted in that project. Document any additions in the project's own docs and link back to this page for the shared rules. If a project's guide disagrees with this page, the project guide wins for that project.
