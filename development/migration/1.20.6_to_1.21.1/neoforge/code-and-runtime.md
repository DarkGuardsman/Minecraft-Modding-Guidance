# Code and runtime

- Migrate against the source mappings selected by the target MDK. Do not treat
  an import rename as proof that the API's behavior or signature is unchanged.
- Find uses of `ResourceLocation` constructors and removed helper methods,
  then update each call to the factory method appropriate for its input.
- Review code that reads, creates, or compares enchantments. The 1.21 vanilla
  migration changes the registry model and many APIs to use holders and
  resource keys.
- Update NeoForge lifecycle, configuration, client-side, and helper API uses
  called out in [API changes](api-changes.md). Check registration and event
  listener behavior against the exact NeoForge 21.1 build.
- Check the version and loader support for every integration, including
  libraries, mixins, access transformers, and optional mods. A compatible
  Minecraft version range does not by itself prove NeoForge compatibility.
- Launch a development client and dedicated server. Inspect logs for class
  loading, registration, data reload, and missing dependency errors.
