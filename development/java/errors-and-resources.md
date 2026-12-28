# Java errors and resources

How to signal failures and release resources. Compare
[Python errors and resources](../python/errors-and-resources.md) for the same
topic in another language.

## Choose the exception type

- If a caller can reasonably be expected to recover, use a checked exception. If
  it cannot, use an unchecked exception. Source:
  [The Java Tutorials](../../references/java-tutorials.md), "Unchecked
  Exceptions — The Controversy".
- Do not throw `RuntimeException`, or subclass it, only to avoid declaring
  exceptions. Source: [The Java Tutorials](../../references/java-tutorials.md),
  same page.
- Reject an incorrect argument with an unchecked exception such as
  `NullPointerException`, as the tutorial describes. See
  [Nullness and contracts](nullness-and-contracts.md).

## Catch deliberately

These rules are conventions of this repository. They are not taken from an
external source.

- Catch a specific exception type that the code can handle at that point. Do not
  catch `Exception` or `Throwable` to continue as if nothing happened.
- Do not leave a `catch` block empty. Either handle the failure, rethrow, or
  record why ignoring it is safe in a comment next to the block.
- When wrapping an exception in another one, pass the original as the cause so
  the stack trace keeps the origin.
- Let an exception propagate when the current method cannot do anything useful
  with it. Handle it at the layer that can.
- Do not use exceptions for ordinary control flow that a simple condition can
  express.
- Log or report a failure once, at the layer that handles it, not at every layer
  it passes through. Do not put secrets or personal data in messages; see
  [OWASP Logging Cheat Sheet](../../references/owasp-logging-cheat-sheet.md).

## Close resources deterministically

- Open every `AutoCloseable` resource in a `try`-with-resources statement. The
  statement closes each resource at its end, normally or because of an
  exception. Source: [The Java Tutorials](../../references/java-tutorials.md),
  "The try-with-resources Statement".
- Do not close a resource in a `finally` block by hand. The tutorial shows that
  if `close` throws in `finally`, another resource can leak. Same source.
- Any `catch` or `finally` block attached to the statement runs after the
  resources are closed. Same source.
- Do not rely on the garbage collector to release files, streams, or other
  resources that have a `close` method. Same source states the program must
  release the resource, typically by calling `close`.

## Related

- Static analysis findings about exception or resource handling need review in
  context: [Static analysis and formatting](static-analysis.md).
