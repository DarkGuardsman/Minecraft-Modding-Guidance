# JUnit 5

JUnit 5 (Jupiter) conventions for naming, organizing, grouping, and classifying
tests. For framework-independent practices (test levels, test-first,
Arrange-Act-Assert, fixtures) see [Testing](../testing/README.md).

## Name and organize tests clearly

- Put tests under `src/test/java` in the same package as the production class
  they primarily test. This mirrors `src/main/java` and keeps tests easy to find
  and navigate in the IDE.
- Name a test class after its target with the `Test` suffix:
  `EntityFurnace.java` has `EntityFurnaceTest.java`. JUnit Jupiter does not
  require a particular test class name; this is a convention that aligns with
  common build-tool discovery patterns. See JUnit's
  [build support documentation](https://docs.junit.org/5.12.0/user-guide/#running-tests-build-support).
- If a target needs multiple focused test classes, keep the target name and add
  a behavior or feature qualifier before the `Test` suffix, such as
  `EntityFurnaceFuelTest`.
- Keep each test class focused on one production class or one cohesive feature.
  Keep different targets in different files rather than collecting unrelated
  tests in a broad suite.
- Name Java test methods to show the behavior and relevant condition or outcome,
  for example `smeltsOreIntoExpectedIngot`. Keep the Java identifiers
  descriptive so both source and test reports are easy to read.

## Display names

Use
[`@DisplayName`](https://docs.junit.org/6.1.3/writing-tests/display-names.html)
on every test class, test method, and nested test group. The name should
communicate the target or group context and the specific behavior or outcome;
this applies whether or not the tests use `@Nested`.

## Group related tests

Use JUnit's
[`@Nested` tests](https://docs.junit.org/6.1.3/writing-tests/nested-tests.html)
to group related cases by method, class behavior, or feature when that hierarchy
makes the test class easier to navigate. Keep each nested group focused; do not
add nesting that obscures the behavior or combines unrelated tests.

## Classify tests with tags

Use JUnit
[`@Tag`](https://docs.junit.org/6.1.3/writing-tests/tagging-and-filtering.html)
to classify test sets by level, using consistent labels such as `unit`,
`integration`, and `e2e`. Apply a tag to a whole class when its tests share a
level, or to individual methods when a class contains different levels. Classify
tests by what they exercise: isolated behavior, integration across real
boundaries, or an end-to-end user workflow. Tags can be used by IDEs and
configured JUnit/build filters to select a test set.

## Parameterized tests

Use `@ParameterizedTest` when one behavior needs checking with several inputs.
Give each case meaningful input and expected output, and keep a readable name
for each case so a failing case is easy to identify.

## Example

A test class can use a nested group and display names while tagging the suite:

```java
@Tag("unit")
@DisplayName("ContainerBase player inventory")
class ContainerBaseTest {
    @Nested
    @DisplayName("when adding player inventory")
    class AddPlayerInventory {
        @Test
        @DisplayName("adds player slots after machine slots")
        void addsPlayerSlotsAfterMachineSlots() {
            // Arrange - set up the container
            // Act - add the player inventory
            // Assert - player slots follow the machine slots
        }
    }
}
```
