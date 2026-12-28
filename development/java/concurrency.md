# Java concurrency

General rules for shared state across threads. Loader and game threading rules (which thread may touch which object) belong in the loader pages under [minecraft](../../minecraft/README.md) or in the project's docs, not here.

## Confirmed

- Immutable objects cannot be corrupted by thread interference or observed in an inconsistent state, which makes them particularly useful in concurrent applications. Source: [The Java Tutorials](../../references/java-tutorials.md), "Immutable Objects". See [Mutability and ownership](mutability-and-ownership.md).

## Conventions of this repository

- Prefer immutable data and confinement to one thread over locking shared mutable state.
- State in the Javadoc or class comment whether a class is thread-safe, and which thread may call it.
- Keep the amount of shared mutable state small, and keep it in one owner class.
- Do not start threads from a class whose purpose is not threading. Use the executor or scheduler the project or loader provides.

## Needs confirmation

- Rules for `synchronized`, `volatile`, and the `java.util.concurrent` classes. The Java Tutorials page on synchronization could not be read (HTTP 429, see [The Java Tutorials](../../references/java-tutorials.md)). Read it, or the `java.util.concurrent` package Javadoc, before adding rules here.
