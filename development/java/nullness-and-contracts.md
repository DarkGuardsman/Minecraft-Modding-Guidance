# Java nullness and contracts

How to state and enforce what a method accepts and returns.

## Validate inputs at the boundary

- Check parameters of public methods and constructors when `null` or an
  out-of-range value would cause a confusing failure later.
  `Objects.requireNonNull` is designed primarily for parameter validation in
  methods and constructors. Source:
  [Java SE API documentation](../../references/java-se-api-documentation.md),
  `java.util.Objects`.
- Fail at the point where the bad value enters, not where it is later used. This
  is a convention of this repository, not an external source.
- Document the contract: say in the Javadoc or the method name what a parameter
  may be, and what the method throws when the contract is broken.

## Represent "no result"

- `Optional` is primarily intended as a method return type where there is a
  clear need to represent "no result" and where using `null` is likely to cause
  errors. A variable whose type is `Optional` should never itself be `null`.
  Source:
  [Java SE API documentation](../../references/java-se-api-documentation.md),
  `java.util.Optional` API note (Java SE 11, 17, and 21).
- Never return `null` from a method whose return type is `Optional`. This
  follows from the API note above.
- The API note names return types as the intended use. Using `Optional` for
  fields, parameters, or collection elements is outside that stated purpose;
  this repository does not recommend it.
- For a collection result, return an empty collection rather than `null`. This
  is a convention of this repository.

## Nullness annotations

Whether to use nullness annotations, and which ones, depends on the project's
toolchain. Unknown: this repository has not verified any annotation library.
Follow the project's docs. When a project uses them, apply them consistently on
its public API.

## Related

- [Errors and resources](errors-and-resources.md) for the exception types used
  to reject bad input.
- [Mutability and ownership](mutability-and-ownership.md) for `List.copyOf`,
  which rejects nulls.
