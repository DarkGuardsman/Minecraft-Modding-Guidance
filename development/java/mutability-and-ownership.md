# Java mutability and ownership

Who may change an object, and who is responsible for it.

## Prefer immutable objects

- An object is immutable when its state cannot change after construction.
  Maximum reliance on immutable objects is widely accepted as a sound strategy
  for simple, reliable code. Source:
  [The Java Tutorials](../../references/java-tutorials.md), "Immutable Objects".
- Immutable objects cannot be corrupted by thread interference or observed in an
  inconsistent state. Same source. See [Concurrency](concurrency.md).
- Make a value type's fields `private final` and set them in the constructor.
  This is a convention of this repository.
- Check the build file's language level before using newer features.
  `List.copyOf` exists since Java 10. Source:
  [Java SE API documentation](../../references/java-se-api-documentation.md),
  `java.util.List`.
- A record is shallowly immutable: its component fields are final, but a
  component can refer to a mutable object. The `Record` Javadoc identifies
  defensive copies of mutable components as a reason to provide an explicit
  canonical constructor. Source:
  [Java SE API documentation](../../references/java-se-api-documentation.md),
  `java.lang.Record`.

## Do not leak internal state

These are conventions of this repository.

- Do not return a mutable internal collection or array from a getter. Return an
  unmodifiable view or a copy, so callers cannot change the object's state
  behind its back.
- Copy a mutable argument that the object stores, so later changes by the caller
  do not alter the object.
- `List.copyOf` returns a list containing the elements of the given collection
  and throws `NullPointerException` if the collection is null or contains nulls.
  Source:
  [Java SE API documentation](../../references/java-se-api-documentation.md),
  `java.util.List`.
- Whether a returned list is a copy or a view of the original is a different
  contract. Unverified: the behavior of `Collections.unmodifiableList` was not
  read; check its Javadoc before relying on it.

## Decide who owns an object

- State in the Javadoc whether a method stores the passed object, copies it, or
  only reads it.
- Keep mutation in the class that owns the state. Do not let several classes
  change the same object without a clear owner. See
  [Focus classes and methods](README.md#focus-classes-and-methods).
