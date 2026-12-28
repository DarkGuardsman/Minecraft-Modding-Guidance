# References

One reference document per non-small source (a documentation site, a source repository, a specification, a long article). Pages elsewhere in this repository link to the reference document, not to the source directly. For the rules, see [Reference documents for sources](../AGENTS.md#reference-documents-for-sources).

## Index

Add one row per document when you create it.

| Reference document                                  | Source                                                                  |
|-----------------------------------------------------|-------------------------------------------------------------------------|
| [git-hooks-manual.md](git-hooks-manual.md)          | Git manual page "Hooks used by Git" (`githooks`)                        |
| [intellij-idea-2026.3.md](intellij-idea-2026.3.md) | IntelliJ IDEA 2026.3 Help: inspections, Problems, commit checks, and MCP |
| [testkit-forge-docs.md](testkit-forge-docs.md)      | The `docs` folder of the BuiltBroken mod testkit (`testkit-forge`)       |

## Reference document format

Name the file after the source, in lowercase with hyphens, for example `{source-name}.md`. Each document has these sections:

- **Source**: the name and the URL of the source, and the version, tag, or commit it was read at. If the source has no version, say so.
- **How it was referenced**: how the information was obtained, for example read online, cloned and read at a commit, or confirmed with a build or test in a project.
- **When it was referenced**: the date the source was read (`YYYY-MM-DD`). Add a new dated entry each time the source is read again; do not overwrite earlier dates.
- **What it was used for**: the pages in this repository that rely on it, linked with relative links.
- **Corrections**: each known error, gap, or disagreement in the source, with the date it was found, how it was verified, and the correct statement. Write `None known` if there are none.

Keep unconfirmed statements marked as `Unknown`, `Needs confirmation`, or `Unverified`, as described in [Writing style: facts with sources](../AGENTS.md#writing-style-facts-with-sources).
