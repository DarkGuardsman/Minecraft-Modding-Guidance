# Coverage gaps

Topics the Forge 1.14 guidance in this repository does not yet summarize. Each
item names where the official documentation has a page, taken from its navigation
(read 2026-12-29, see
[Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md)).
See the linked pages in the version index for topics now summarized from the
local documentation clone.

## Official pages not yet summarized here

The following pages have not been summarized in this repository:

- Animation API: Animation. Not read.
- Porting from 1.12 to 1.13/1.14: Legacy. Not read.

## Topics with no page found in the official 1.14 navigation

These have no entry in the navigation list that was read. That does not show
that Forge 1.14 lacks the feature; it shows only that the official navigation
has no page for it.

- Mod configuration (config files are mentioned only as a task for
  `FMLCommonSetupEvent` on the Loading Stages page).
- Commands (mentioned only as a task for `FMLServerStartingEvent`).
- Entities (beyond the networking page and `EntityType` registration).
- Fluids and world generation.
- Gradle dependency setup for other mods.

Needs confirmation from the Forge source at the project's version, or from
project experience recorded with a build or test result.

## Repository-side gaps

- Testing: [Testing](testing.md) covers an in-process test library for menus,
  recipes and registries. Nothing here yet covers testing against a real client
  or dedicated server, or testing networking and capabilities. Unknown which
  approaches work on 1.14.
- Pages [Containers](containers.md) and [Registries](registries.md) are
  repository-specific design guidance, not summaries of a Forge API page.
- The statement in [Forge 1.14](README.md) that Forge for this version runs on
  Java 8 has no cited source. [Java 8 and Gradle](java-gradle.md) records
  observations from two projects only.

## How to close a gap

The official documentation has a Git repository with a `1.14.x` branch, so the
"not read" pages above can be read as Markdown files from a clone instead of
the website. See
[Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md)
for the repository, commit and file paths.

Read the page or source, record the read in the reference document, write a
sourced page, and link it from [Forge 1.14](README.md). Follow
[Writing style: facts with sources](../../../../AGENTS.md#writing-style-facts-with-sources).
