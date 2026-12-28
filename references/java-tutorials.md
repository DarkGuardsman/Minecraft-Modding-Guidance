# The Java Tutorials

## Source

- Name: The Java Tutorials, official Oracle documentation.
- URL: <https://docs.oracle.com/javase/tutorial/>
- Version: written for JDK 8. Each page carries a notice that later releases may
  offer improvements the examples do not use.

## How it was referenced

Read online. Pages read: "The try-with-resources Statement", "Unchecked
Exceptions — The Controversy", "Immutable Objects", "Raw Types", "Synchronized
Methods", and "Intrinsic Locks and Synchronization". The synchronization pages
were read on 2026-12-28; the statements recorded below are limited to what was
visible in those pages.

## When it was referenced

- 2026-12-28
- 2026-12-28: Additional read of "Synchronized Methods" and "Intrinsic Locks and
  Synchronization".

## What it was used for

- [Java errors and resources](../development/java/errors-and-resources.md) —
  try-with-resources and the checked/unchecked guideline.
- [Java mutability and ownership](../development/java/mutability-and-ownership.md)
  — immutable objects.
- [Java collections, generics, and equality](../development/java/collections-generics-and-equality.md)
  — raw types.
- [Java concurrency](../development/java/concurrency.md) — immutable objects and
  intrinsic-lock synchronization.

## Facts recorded from the pages

- try-with-resources: a resource is an object that must be closed after the
  program is finished with it, and the statement closes each resource at its
  end. A `finally` block can leak a resource when `close` throws; the tutorial
  recommends try-with-resources instead. Any `catch` or `finally` block of a
  try-with-resources statement runs after the declared resources have been
  closed.
- Exceptions: if a client can reasonably be expected to recover from an
  exception, make it a checked exception; if it cannot, make it an unchecked
  exception. The tutorial says not to throw a `RuntimeException`, or subclass
  it, only to avoid declaring exceptions. Checking an argument for `null` and
  throwing `NullPointerException` is named as a common use of an unchecked
  exception.
- Immutable objects: an object is immutable if its state cannot change after
  construction. The tutorial states that maximum reliance on immutable objects
  is widely accepted as a sound strategy, and that immutable objects cannot be
  corrupted by thread interference or observed in an inconsistent state.
- Raw types: a raw type is a generic type used without type arguments. Raw types
  bypass generic type checks and defer the catch of unsafe code to runtime, so
  the tutorial says to avoid them.
- Synchronization: each object has an intrinsic lock; synchronized instance
  methods acquire the receiver's lock, and static synchronized methods acquire
  the associated `Class` object's lock. The lock is released when the method
  returns, including when it exits due to an uncaught exception. Synchronized
  statements name the object whose lock they acquire and can limit the
  synchronized region. The tutorial warns that calling other objects' methods
  while synchronized can create liveness problems.

## Corrections

- 2026-12-28: An earlier check reported that the synchronization tutorial pages
  returned HTTP 429. During this later review, "Synchronized Methods" and
  "Intrinsic Locks and Synchronization" were fetched and read. These pages are
  part of tutorials written for JDK 8; verify relevant details against the
  project's Java version when applying them.
