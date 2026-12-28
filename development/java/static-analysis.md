# Static analysis and formatting

How to treat a project's configured formatter and static analysis tools. Tool
names, task names, and rule file paths belong in each project's own docs.

## Formatting

- Run the project's formatter before committing Java changes. Use its check task
  to verify the whole source tree and its apply task to fix files.
- Do not hand-format around the formatter. If its output looks wrong, change the
  configuration deliberately in a separate change.
- A commit hook can check staged files; see [Git hooks](../git-hooks/README.md).

## Static analysis findings

- Run the configured analysis tasks while validating a change, and again before
  finishing.
- Do not introduce new findings. When you touch code that already has a finding,
  fix it or record a narrowly scoped, justified suppression.
- Review each finding in context instead of applying a mechanical fix. Examples
  where the obvious fix is wrong:
  - a framework override that must keep an otherwise unused parameter;
  - a test fixture that repeats values on purpose;
  - resource, reflection, or exception handling whose lifecycle and behavior
    must be preserved.
- When a finding is intentional, suppress only that finding at the smallest
  scope that works, and state the reason next to the suppression. Do not disable
  a rule for a whole file or project to clear a single finding.
- Project-specific rules, such as custom rules for Lombok usage, are owned by
  the project and listed in its docs. Follow them in addition to these rules.

## Related

- [Java](README.md) for the coding rules the analysis enforces, including
  [Lombok](README.md#lombok).
