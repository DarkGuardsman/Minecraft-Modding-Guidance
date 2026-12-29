# Localization

Forge's 1.14 documentation describes Minecraft's translation-key system and
language files. Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Internationalization and Localization (read 2026-12-29).

- A translation key identifies displayed text independently of a language.
- Language JSON files live at `assets/<namespace>/lang/<locale>.json`; the
  documentation uses lowercase locale names such as `en_us` and UTF-8 encoding.
- Blocks and items derive their default translation keys from registry names.
  Use the registry name for program logic, not the translated text.
- A server cannot know each connected client's selected language. Preserve
  translation keys in server-sent text so each client can localize it.
- Client-only localization helpers must not be called from common or dedicated
  server code; see [Sides](sides.md).