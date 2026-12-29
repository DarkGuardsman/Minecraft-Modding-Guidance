# Access transformers

Forge 1.14 access transformers change class, method, or field visibility and can
add or remove the `final` modifier. Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Access Transformers (read 2026-12-29).

## Configure and package

- Configure the file in the `minecraft` block of `build.gradle`.
- During development, the configured file can be at the path passed to Gradle.
- In a built mod jar, Forge looks for `META-INF/accesstransformer.cfg`.
- Refresh the Gradle project after adding or changing the transformer.

## Directives

- A directive targets a class, field, or method. A method target includes its
  JVM descriptor when parameters or a return type need to be specified.
- Use SRG names for Minecraft fields and methods, as stated by the 1.14
  documentation.
- A transformation applies only to the member it names; it does not transform
  overriding methods. A visibility mismatch in an override can cause a JVM
  error.

Use access transformers only when the target member cannot be accessed through
the public API. Verify the target name and descriptor against the project's
mapping configuration.