# Sounds

Forge 1.14 uses `sounds.json` to associate sound events with sound files,
categories, and subtitles. Source: [Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Sounds (read 2026-12-29).

- Put `sounds.json` at the root of the relevant resource namespace.
- A sound event can list one or more sound files; the documentation says the
  game chooses among multiple listed files randomly.
- Register a `SoundEvent` for a sound event that code will play. Use the same
  resource identity as the entry in `sounds.json`.
- The documentation describes different playback behavior on logical client
  and server. Decide which players must hear a sound before choosing a playback
  call; do not copy the page's older player class names without checking the
  target mappings.
- Long music files can be marked for streaming rather than loading the whole
  file into memory.