# Testing

Framework-independent test-writing practices for human contributors and coding
agents. It draws on Martin Fowler's
[The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html).
For JUnit 5 specifics (naming, grouping, tags) see
[JUnit 5](../junit5/README.md).

The conventions apply to new and changed tests. Do not rename or rewrite
existing tests only to make them uniform.

## Choose the right level of test

Use the test pyramid as a guide to fast feedback and confidence, not as a strict
rule about test labels:

- Prefer many fast, focused unit tests for individual classes and behaviors.
  Keep tests isolated from framework services when those services are not part
  of the behavior being tested.
- Add integration tests where confidence depends on real boundaries working
  together, such as registries, recipe loading, inventories, or world behavior.
  Keep the scope as small as practical while exercising the real integration.
- Use a smaller number of higher-level UI or end-to-end tests for important user
  workflows. They are valuable for coverage across layers, but tend to be slower
  and more costly to diagnose; do not use them in place of focused tests for
  individual rules.
- Choose the least costly test level that can prove the behavior in question.
  Some framework or game behavior specifically requires an integration test,
  even if a unit test would be faster.

## Test-driven workflow

All code changes, both bug fixes and new features, follow test-driven
development (TDD):

1. Write or update a failing test first that reproduces the bug or specifies the
   new behavior.
2. Run the test and confirm it fails for the expected reason. A test that fails
   because its setup is broken, or because of a compile error, is not a useful
   reproduction.
3. Implement the minimal change required to make the test pass.
4. Run the test suite again and confirm it passes.
5. Refactor if needed, keeping the tests green.

Only skip writing a test when it is genuinely impractical, for example a trivial
typo fix or a change that touches no executable code. State the reason
explicitly in the work log or final report when you skip it.

### When it applies

TDD applies when a change alters executable behavior: production source,
scripts, build logic, and generators. It does not apply to changes that cannot
be covered by a test, such as Markdown documentation, comments, or text-only
resources. Do not write tests for those, and do not load this page just to edit
them. The [rules index](../agent-workflow/README.md#which-pages-apply) lists
which pages apply to which kind of file.

## Keep each test focused

- A test should establish one assertable fact or one closely related fact set
  about a single behavior. Avoid combining unrelated behaviors in one test;
  split them so a failure identifies the behavior that broke.
- When the same behavior needs checking with several inputs or boundary values,
  use a parameterized test instead of repeating nearly identical test methods.
  Give each case meaningful input and expected output so a failing case is easy
  to understand.
- Keep assertions tied to the behavior named by the test. Do not make a test
  pass merely by deriving its expected result from the same implementation or
  data being tested.
- Keep test classes and test methods focused: each class should have one core
  testing objective, and each method should verify one behavior or closely
  related fact set. Avoid turning a helper or fixture into a broad test
  framework.

## Structure tests with Arrange-Act-Assert

Organize each test into three clearly identifiable parts:

- **Arrange**: create the fixtures and state needed for the behavior.
- **Act**: perform the one operation being tested.
- **Assert**: verify the expected outcome.

Use short comments to mark the sections when they make the test easier to scan.
Name the specific purpose of each section rather than using labels alone; for
example:

```java
// Arrange - set up the world and block
...

// Act - right-click the block
...

// Assert - the UI should open
...
```

Keep setup in Arrange, the behavior under test in Act, and outcome checks in
Assert. A test may have several related assertions in its Assert section when
they establish the same behavior.

## Fixtures and test data

- Keep fixtures small and built for the test. Prefer constructing the object
  under test with the values it needs over sharing a large, mutable fixture
  between tests.
- Keep test helpers and fixtures simple and focused on one setup or reusable
  test concern. Share them when multiple focused test classes genuinely need
  them, but keep expectations and behavior-specific assertions in the test class
  so the test remains understandable. See [Java](../java/README.md) for the
  K.I.S.S. and single-responsibility guidance that also applies to test code.
- Do not use reflection to replace static fields; this creates order-dependent
  tests. Prefer a package-private constructor or other small seam that accepts
  the dependency, and keep the normal constructor for production use (see
  [Java](../java/README.md#decouple-from-hard-dependencies)).
- Avoid a broad inherited test base class that collects unrelated utilities.
  Prefer narrowly named helpers, and avoid shared global mutable state or
  private-framework access.
- Keep representative serialized data (for example saved NBT) under
  `src/test/resources`, collected from real use with minimal changes. Record the
  source, version, and purpose of each fixture, and do not modify a fixture file
  from inside a test.
- For migration and save/load tests, load the old fixture, run the migration,
  and compare the result with an independently prepared expected fixture.
- Compare results with an independently prepared expectation. When some fields
  must be ignored in a comparison, exclude only those fields and say why.
