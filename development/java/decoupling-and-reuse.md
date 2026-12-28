# Java decoupling and reuse

How to keep classes independent, and when to share code. The constructor-seam
rules for global state are in
[Decouple from hard dependencies](README.md#decouple-from-hard-dependencies);
this page covers the wider practice.

## Reduce coupling

- Coupling is how much one class must know about another to work. The Couplers
  smell group describes excessive coupling between classes, and what happens
  when it is replaced by excessive delegation. Source:
  [Refactoring Guru: code smells](../../references/refactoring-guru-code-smells.md).
- Depend on the smallest thing you need: pass a value, an interface, or a
  `Supplier`, not a whole service object or a global holder. This is a
  convention of this repository.
- Keep the code that talks to the framework, the file system, or the network in
  a thin layer, and keep the rules and calculations in plain classes that do not
  need that layer. A plain class can be tested without the framework; see
  [Testing](../testing/README.md#choose-the-right-level-of-test).
- Pass dependencies in through constructors rather than looking them up from
  static state. See
  [Decouple from hard dependencies](README.md#decouple-from-hard-dependencies).
- Keep a change local. The Change Preventers group describes smells where one
  change forces many changes elsewhere; if a change touches many classes, the
  responsibility is probably spread too widely. Source:
  [Refactoring Guru: code smells](../../references/refactoring-guru-code-smells.md).

## Use an interface where it earns its place

These are conventions of this repository. Unverified against an external source.

- Introduce an interface when there are, or are about to be, two real
  implementations, or when a boundary (I/O, framework, time) must be replaced in
  tests.
- Do not add an interface for a class that has one implementation and no
  boundary to replace. The existing K.I.S.S. rule in [Java](README.md) applies.

## Prefer composition to inheritance

Unverified: this repository has not read a source that states this rule. It is a
common practice, recorded here as a convention. Confirm it against a source
before treating it as established.

- Use inheritance only when the subclass is a true specialization of the parent
  and can honor everything the parent promises.
- When a class needs only part of another class's behavior, hold that class as a
  field and call it, instead of extending it.
- Prefer small collaborators with a clear responsibility to a deep class
  hierarchy; see
  [Focus classes and methods](README.md#focus-classes-and-methods).

## Reuse deliberately

- Remove duplicated code once it is clear the fragments perform the same job.
  The Duplicate Code treatments are: Extract Method when the duplicates are in
  one class; Extract Superclass, or Extract Class with the new component used by
  the other class, when they are in different classes. Source:
  [Refactoring Guru: code smells](../../references/refactoring-guru-code-smells.md),
  "Duplicate Code".
- The same page notes that in very rare cases merging identical fragments makes
  the code less intuitive. Do not merge when the result is harder to read.
- Do not create a shared abstraction only because code could be generalized; see
  [Focus classes and methods](README.md#focus-classes-and-methods). Share code
  that has one reason to change.
- Put shared code in a small, narrowly named class, not a broad `Utils` or base
  class. The same idea for test helpers is in
  [Testing](../testing/README.md#fixtures-and-test-data).
- Name a shared constant once when several places depend on the same fact; see
  [Named constants](README.md#named-constants).

## Related

- [Patterns and anti-patterns](patterns-and-anti-patterns.md)
