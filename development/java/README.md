# Java

General Java coding practices. Follow the K.I.S.S. principle: prefer the
simplest design that clearly meets the requirement, and avoid unnecessary
abstraction, indirection, or general-purpose frameworks.

## Topic pages

- [Errors and resources](errors-and-resources.md): exception types, catching,
  try-with-resources.
- [Nullness and contracts](nullness-and-contracts.md): input validation,
  `Optional`.
- [Mutability and ownership](mutability-and-ownership.md): immutable objects,
  defensive copies.
- [Collections, generics, and equality](collections-generics-and-equality.md):
  raw types, `equals`, `hashCode`.
- [Concurrency](concurrency.md): shared state, thread-safety documentation.
- [Decoupling and reuse](decoupling-and-reuse.md): coupling, interfaces,
  composition, reuse.
- [Patterns and anti-patterns](patterns-and-anti-patterns.md): practices
  checklist, anti-patterns, code smells.

## Focus classes and methods

- Give each class one clear core responsibility. Keep its fields and behavior
  cohesive around that objective rather than combining unrelated concerns in one
  class.
- Keep each method focused on one operation or decision. Split a method when it
  has distinct responsibilities or becomes difficult to understand; do not split
  it mechanically when that only adds indirection.
- Keep objects and helpers small in purpose as well as implementation. Create a
  reusable abstraction when it clarifies a real shared responsibility, not
  merely because code could be generalized.
- When a class or method changes, preserve these boundaries: avoid adding
  unrelated behavior to an existing class just because it is nearby, and prefer
  a clear collaborator when the responsibility belongs elsewhere.

These practices apply to production and test code. For test-specific guidance,
see [Testing](../testing/README.md).

## Decouple from hard dependencies

A class that reaches directly into another class's static state, such as a
registry holder, a singleton, or a global configuration, is hard-wired to it. It
cannot be created or exercised unless that other class is fully set up, which
makes it hard to test and hard to reuse. Avoid these hard dependencies where
they are not needed.

When a class needs something from global or hard-to-construct state, take it
through a constructor parameter or supplier, and keep a production constructor
that supplies the default. The production constructor is what the framework or
the application calls; a package-private constructor lets a test pass its own
fixtures.

- Prefer a `Supplier` over a captured value, so resolution stays lazy and does
  not run before the dependency is ready.
- Use the dependency only through the field the constructor set. Do not have a
  helper in the same class reach back into the global source.
- Do not resolve global dependencies in static initializers.
- Test with the seam rather than by replacing static fields through reflection,
  which makes tests depend on shared mutable state.
- Apply the seam narrowly where a real dependency is hard to set up. Do not
  introduce a general dependency-injection framework.

For the Forge version of this pattern, see
[Custom recipes](../../minecraft/code/forge/recipes.md).

## Lombok

When Lombok is declared as a dependency in the build, use it by default for
boilerplate instead of writing it by hand, unless the project's docs say
otherwise. Typical uses are getters and setters and constructors. Do not add
Lombok to a project that does not already declare it unless asked.

- Prefer Lombok constructor annotations over manually written empty no-argument
  constructors.
- For a static utility class, use
  `@NoArgsConstructor(access = AccessLevel.PRIVATE)`. Do not add an explicit
  empty private constructor.

Source: a convention recorded in two projects' local notes (read 2026-12-27),
not a Lombok requirement. See the
[Lombok constructor documentation](https://projectlombok.org/features/constructor)
for the annotation.

## One top-level type per file

Do not declare named enums, classes, interfaces, or records inside another type.
Put each type in its own top-level source file, and keep package visibility
unless broader visibility is required.

Source: a convention recorded in a project's local notes (read 2026-12-27).

When extracting an existing nested type:

- Update every reference, including tests.
- Account for source and binary compatibility when the nested type is public,
  because moving it changes its name for other code. See
  [Public API and persisted data](#public-api-and-persisted-data).

## Language level

The build file defines the Java version. Use only language features and library
APIs available at that level, and do not repeat the version number in other
files. When a build does not define it, recommend specifying it (for Forge, see
[build.gradle](../../minecraft/code/forge/build-gradle.md)).

## Named constants

Avoid magic numbers: bare numeric literals whose meaning is not clear from the
code around them. Use a constant whenever one is possible.

- Replace literals that describe positions, sizes, counts, indexes, or limits
  with `private static final` constants that state their purpose.
- Derive related constants from each other instead of repeating literals. When a
  boundary is "the one after the previous slot" or "start plus count", write it
  that way, so changing one value updates the others.
- Name the intent, not the value. `MAX_RETRY_COUNT` explains itself; `THREE`
  does not.
- Share a constant when several places depend on the same fact. Keep it private
  and local when only one class uses it.
- A literal is fine when its meaning is obvious and universal, such as `0` as
  the first index or `1` as an increment.

Example of an unclear literal compared with named, derived constants:

```java
// Unclear: what are 2 and 38?
if (index < 2) {
    mergeInto(2, 38);
}

// Clear: each boundary says what it is and follows from the one before it
private static final int INPUT_INDEX = 0;
private static final int OUTPUT_INDEX = INPUT_INDEX + 1;
private static final int EXTRA_START_INDEX = OUTPUT_INDEX + 1;
private static final int EXTRA_COUNT = 36;
private static final int EXTRA_END_INDEX_EXCLUSIVE = EXTRA_START_INDEX + EXTRA_COUNT;

if (index <= OUTPUT_INDEX) {
    mergeInto(EXTRA_START_INDEX, EXTRA_END_INDEX_EXCLUSIVE);
}
```

For a Minecraft-specific application of this rule, see
[Containers](../../minecraft/code/forge/1.14/containers.md).

## Formatting and static analysis

Follow the project's configured formatter and analysis tools. See
[Static analysis and formatting](static-analysis.md).

## Comments

Add a comment when the reason for code is not obvious, such as a framework quirk
or a compatibility workaround. Do not restate what the code already says.

## Style

Match the surrounding file's formatting and naming. Do not reformat lines you
are not changing, because that obscures the real change in review.

## Public API and persisted data

- Code that other projects consume is public API. Avoid changing its signatures
  or behavior unless the task requires it, and call out any change that could
  break dependents.
- Changing config keys, serialized data layout, or other persisted names affects
  existing users. Keep such changes deliberate, and add or update tests,
  including fixtures for migrations where relevant (see
  [Testing](../testing/README.md)).
