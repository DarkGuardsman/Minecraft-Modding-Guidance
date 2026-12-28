# Java collections, generics, and equality

## Generics: avoid raw types

- A raw type is a generic type used without type arguments, such as `Box` for `Box<T>`. Raw types bypass generic type checks and defer the catch of unsafe code to runtime, so avoid them. Source: [The Java Tutorials](../../references/java-tutorials.md), "Raw Types".
- Treat an "unchecked" compiler warning as a finding to fix, not noise. The tutorial says it means the compiler lacks the type information for all type checks. Same source.
- Suppress an unchecked warning only at the smallest scope and with a reason, per [Static analysis and formatting](static-analysis.md#static-analysis-findings).

## Collections

These are conventions of this repository. Unverified: they were not checked against the Java Collections Framework documentation.

- Declare variables, fields, parameters, and return types with the interface (`List`, `Set`, `Map`) rather than the implementation class, unless the implementation's behavior is part of the contract.
- Choose the interface for what the code needs, such as ordering or uniqueness, then pick an implementation.
- Return an empty collection instead of `null`; see [Nullness and contracts](nullness-and-contracts.md).
- Do not expose a mutable internal collection; see [Mutability and ownership](mutability-and-ownership.md).

## `equals` and `hashCode`

Needs confirmation: the contract below is the commonly quoted `Object` Javadoc contract. The `Object` page was not read directly; see the correction in [Java SE API documentation](../../references/java-se-api-documentation.md). Confirm it for the project's Java version.

- `equals` is reflexive, symmetric, transitive, and consistent, and `x.equals(null)` is `false`.
- Objects that are equal must have equal hash codes. Override `hashCode` whenever `equals` is overridden.
- Use the same fields in both methods.
- Do not use fields that change after the object is stored in a hash-based collection; the object can then no longer be found.
- Define value equality only for value types. Do not override `equals` on a class with identity semantics, such as a block entity or a registry entry. This is a convention of this repository.
