# Running Gradle on Java 8 (Forge 1.14)

Forge for Minecraft 1.14 runs on Java 8. See [build.gradle](../build-gradle.md)
for declaring the Java version. This page covers which JVM runs Gradle itself.

Source: observations from two projects on this version, read or run 2026-12-27.
The Gradle documentation was not read for this page.

## Observed facts

- One project uses ForgeGradle 3 with Gradle 4.10.3, and its docs say to run
  Gradle itself on a Java 8 JDK.
- That project's docs also say that setting `sourceCompatibility` and
  `targetCompatibility` controls the compiled bytecode and does not select
  Gradle's runtime JVM.
- Another project, on Gradle 7.3.3, failed to start Gradle under a default Java
  27 JDK. The same build passed its tests under a Temurin 8 JDK.
- Needs confirmation: whether other Gradle versions fail the same way under
  newer JDKs. Check the project's wrapper version before assuming it.

## Practices

- Put a Java 8 JDK in `JAVA_HOME` (or the variable the project's wrapper reads)
  before running Gradle.
- Confirm with `gradlew --version`. The `JVM` line shows the JVM that runs
  Gradle; for Java 8 it reports `1.8`.
- When a Gradle run fails at startup on a newer default JDK, check the JVM line
  before changing the build.
- A project can make this automatic, for example a wrapper script that searches
  for a Java 8 JDK. Document it in the project's own setup guide.
