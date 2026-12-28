# Java patterns and anti-patterns

A checklist of practices to apply and smells to avoid. Each item links to the
page that holds the detail.

## Practices to apply

| Practice                                                                                                       | Where                                                                        |
| -------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Take a dependency through a constructor parameter or `Supplier`, with a production constructor for the default | [Decouple from hard dependencies](README.md#decouple-from-hard-dependencies) |
| Name constants for positions, sizes, counts, and limits, and derive related ones                               | [Named constants](README.md#named-constants)                                 |
| Validate arguments at the boundary                                                                             | [Nullness and contracts](nullness-and-contracts.md)                          |
| Return `Optional` for "no result"                                                                              | [Nullness and contracts](nullness-and-contracts.md)                          |
| Open resources with try-with-resources                                                                         | [Errors and resources](errors-and-resources.md)                              |
| Prefer immutable objects                                                                                       | [Mutability and ownership](mutability-and-ownership.md)                      |
| Extract duplicated code once it is the same job                                                                | [Decoupling and reuse](decoupling-and-reuse.md)                              |

## Anti-patterns confirmed by a source

- Raw types: they bypass generic type checks. Source:
  [The Java Tutorials](../../references/java-tutorials.md), "Raw Types". See
  [Collections, generics, and equality](collections-generics-and-equality.md).
- Closing resources by hand in `finally`: a failing `close` can leak another
  resource. Source: [The Java Tutorials](../../references/java-tutorials.md).
  See [Errors and resources](errors-and-resources.md).
- Throwing `RuntimeException` only to avoid declaring exceptions. Source:
  [The Java Tutorials](../../references/java-tutorials.md).
- A `null` `Optional`. Source:
  [Java SE API documentation](../../references/java-se-api-documentation.md).
  See [Nullness and contracts](nullness-and-contracts.md).
- Duplicate code that performs the same job. Source:
  [Refactoring Guru: code smells](../../references/refactoring-guru-code-smells.md).
- Speculative Generality: unused classes, methods, fields, or parameters added
  for anticipated features that were never implemented. The source lists removal
  or inlining refactorings and exceptions for framework functionality needed by
  users and test-only access. Source:
  [Refactoring Guru: code smells](../../references/refactoring-guru-code-smells.md).

## Anti-patterns from this repository's conventions

These are recorded in other pages of this repository, not from an external
source.

- Reaching into static state, such as a registry holder, singleton, or global
  configuration, from a class that could take the value as a parameter. See
  [Decouple from hard dependencies](README.md#decouple-from-hard-dependencies).
- Resolving global dependencies in static initializers, or replacing static
  fields by reflection in tests. Same page.
- Magic numbers. See [Named constants](README.md#named-constants).
- A broad inherited test base class that collects unrelated utilities. See
  [Testing](../testing/README.md#fixtures-and-test-data).
- Adding unrelated behavior to a class because it is nearby. See
  [Focus classes and methods](README.md#focus-classes-and-methods).
- Returning an internal mutable collection from a getter, and empty `catch`
  blocks. See [Mutability and ownership](mutability-and-ownership.md) and
  [Errors and resources](errors-and-resources.md).

## Code smell catalog

[Refactoring Guru: code smells](../../references/refactoring-guru-code-smells.md)
groups smells as below. Duplicate Code and Speculative Generality were read in
detail; other individual definitions remain unchecked, so consult the source
reference before relying on them in a review.

| Group                      | Smells                                                                                             |
| -------------------------- | -------------------------------------------------------------------------------------------------- |
| Bloaters                   | Long Method, Large Class, Primitive Obsession, Long Parameter List, Data Clumps                    |
| Object-Orientation Abusers | Alternative Classes with Different Interfaces, Refused Bequest, Switch Statements, Temporary Field |
| Change Preventers          | Divergent Change, Parallel Inheritance Hierarchies, Shotgun Surgery                                |
| Dispensables               | Comments, Duplicate Code, Data Class, Dead Code, Lazy Class, Speculative Generality                |
| Couplers                   | Feature Envy, Inappropriate Intimacy, Incomplete Library Class, Message Chains, Middle Man         |

## Design patterns

Unverified: this repository has not read a source on named design patterns (such
as Factory, Strategy, or Builder), so it records no rules for them. Add a
reference document for the source first, then record what it states. The
dependency seam above is the one pattern this repository documents.

## Related

- [Decoupling and reuse](decoupling-and-reuse.md)
