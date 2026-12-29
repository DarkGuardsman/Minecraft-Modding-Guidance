# Forge build.gradle

Guidance for the Gradle build of a Forge mod. It applies to every Minecraft
version; the Java version to choose depends on the version, so check the version
folder, for example [Forge 1.14](1.14/README.md).

## Always define the Java version

A Forge build must state which Java version it compiles with. Do not rely on
whichever JDK happens to run Gradle, because the result then differs between
machines and CI.

Define it with a Java toolchain in `build.gradle`:

```groovy
java {
    toolchain {
        languageVersion = JavaLanguageVersion.of(<version>)
    }
}
```

- Use the Java version that the project's Minecraft and Forge versions require.
  Read it from the version folder in this repository, or from the Forge
  documentation for that version.
- Keep the value in this one place. Other files, scripts, and docs should say
  "see `build.gradle`" instead of repeating the number, so it cannot go stale.
- Use only language features and library APIs available at that level.

## When it is missing

If a project's `build.gradle` does not specify the Java version:

- Recommend adding the toolchain block above and tell the user which version you
  propose and why.
- Do not guess silently. Confirm the version the project targets, then add the
  block only if the task allows build changes.
- Note that a toolchain only works when the Gradle version in use supports it,
  so check the wrapper version before suggesting it.

## Other build notes

- Pin Minecraft, Forge, and mapping versions in the build files, and say in
  project docs where to read them rather than copying the numbers.
- Mapping names change between mapping sets and Minecraft versions, so check
  which mappings the build configures before assuming a class or method name.
  See [Versions and branches](../project-setup.md#versions-and-branches).
- If the project uses Lombok, declare it in the build as described in
  [Java](../../development/java/README.md#lombok).
