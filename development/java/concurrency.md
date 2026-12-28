# Java concurrency

General rules for shared state across threads. Loader and game threading rules
(which thread may touch which object) belong in the loader pages under
[minecraft](../../minecraft/README.md) or in the project's docs, not here.

## Source-backed facts

- Immutable objects cannot be corrupted by thread interference or observed in an
  inconsistent state, which makes them particularly useful in concurrent
  applications. Source:
  [The Java Tutorials](../../references/java-tutorials.md), "Immutable Objects".
  See [Mutability and ownership](mutability-and-ownership.md).
- An object's intrinsic lock (monitor) provides the synchronization mechanism
  for exclusive access. An instance synchronized method acquires the receiver's
  lock; a static synchronized method acquires the associated `Class` object's
  lock. The method releases the lock when it returns, including when it exits
  because of an uncaught exception. A synchronized block specifies its lock
  object. Source: [The Java Tutorials](../../references/java-tutorials.md),
  "Synchronized Methods" and "Intrinsic Locks and Synchronization".
- The tutorial describes using synchronized methods for all reads and writes to
  an object's variables as a simple strategy against thread interference and
  memory-consistency errors, while noting that this strategy can have liveness
  problems. Source: same reference, "Synchronized Methods".
- A monitor unlock happens-before a later lock of the same monitor. A write to a
  `volatile` field happens-before subsequent reads of that field; this
  visibility relationship does not provide mutual exclusion. Source:
  [Java SE API documentation](../../references/java-se-api-documentation.md),
  `java.util.concurrent` package summary, "Memory Consistency Properties".
- `java.util.concurrent` includes executor frameworks, concurrent collections,
  and synchronization utilities, with documented memory-consistency effects.
  Choose an API whose specific contract fits the required coordination; do not
  infer safety from a class name alone. Source: same package summary.

## Conventions of this repository

- Prefer immutable data and confinement to one thread over locking shared
  mutable state.
- When using intrinsic locks to guard mutable state, protect every access to the
  guarded state with the same lock.
- State in the Javadoc or class comment whether a class is thread-safe, and
  which thread may call it.
- Keep the amount of shared mutable state small, and keep it in one owner class.
- Keep synchronized regions limited to the state and operations that need the
  lock; avoid calling unrelated code while holding a lock, because it can create
  liveness problems. Source:
  [The Java Tutorials](../../references/java-tutorials.md), "Intrinsic Locks and
  Synchronization".
- Do not start threads from a class whose purpose is not threading. Use the
  executor or scheduler the project or loader provides; `java.util.concurrent`
  documents executor interfaces and implementations, but project and loader
  threading rules take precedence.
