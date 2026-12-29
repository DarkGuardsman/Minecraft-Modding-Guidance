# Forge update checker

Forge 1.14 has an opt-in update checker that reports newer versions and
changelogs; it does not download updates. Source: [Forge documentation
1.14.x](../../../../references/forge-documentation-1.14.md), page Forge Update
Checker (read 2026-12-29).

- Set `updateJSONURL` in `mods.toml` to the URL of the mod's update metadata.
- The JSON associates Minecraft versions with mod versions and changelog text,
  and can mark latest and recommended versions.
- The documentation describes `VersionChecker.getResult` for reading a check's
  status and result. A result can still be pending while the request runs.
- Treat the URL as public mod metadata; it is not an update installer.