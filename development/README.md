# Development guidance

General guidance for any project, grouped by language or tool. Nothing here depends on a Minecraft version or mod loader.

| Folder                                                 | Covers                                                                                      |
|--------------------------------------------------------|---------------------------------------------------------------------------------------------|
| [java](java/README.md)                                 | K.I.S.S., focused classes and methods, Lombok, one top-level type per file, language level, dependency seams, named constants (no magic numbers), comments, compatibility; errors and resources, nullness, mutability, collections and equality, concurrency, decoupling and reuse, [patterns and anti-patterns](java/patterns-and-anti-patterns.md); [static analysis and formatting](java/static-analysis.md) |
| [python](python/README.md)                             | Style, docstrings, type hints, dependency isolation and packaging, scripts and tools, testing, exception handling, and resource cleanup |
| [testing](testing/README.md)                           | Test levels, the test-driven workflow, focus, Arrange-Act-Assert, fixtures and test data; [test playbooks](testing/playbooks.md) for manual procedures |
| [junit5](junit5/README.md)                             | JUnit 5 naming, organization, `@Nested`, `@DisplayName`, `@Tag`, parameterized tests        |
| [conventional-commits](conventional-commits/README.md) | Commit message format, types, scopes, and breaking-change markers                           |
| [git-hooks](git-hooks/README.md)                       | Storing and enabling Git hooks, staged-only checks, and what Git does with a hook           |
| [intellij](intellij/README.md)                         | Working with IntelliJ IDEA inspection findings through IDE integrations                     |
| [markdown](markdown/README.md)                         | Writing rules for documentation (facts with sources, small files, reference documents) and Markdown linting |
| [agent-workflow](agent-workflow/README.md)             | Which pages apply to which files, creating and maintaining `AGENTS.md`, work logs, and local-only notes; [context budget](agent-workflow/context-budget.md) for file size limits and sub-agents |

Loader-specific guidance lives under [minecraft](../minecraft/README.md).
