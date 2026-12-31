# Project setup

Setup practices that apply to a mod on any loader or Minecraft version.
Loader-specific setup lives under `minecraft/code/{loader}`, for example
[Forge build setup](forge/build-gradle.md).

## Loader choice for Minecraft 1.20.2 and newer

For new projects in this repository targeting Minecraft 1.20.2 or newer, use
NeoForge by default unless the project has a requirement for another loader.
NeoForged recommends Forge for Minecraft 1.20.1 and NeoForge for 1.20.2 and
newer; see its [user guide](../../references/neoforge-documentation-1.20.4.md).
Start from the [NeoForge guidance](neoforge/README.md), and use the
[Forge 1.20.1 to NeoForge 1.20.2 migration route](../../development/migration/1.20.1_to_1.20.2/README.md)
when porting an existing project.

## One registration class per content category

Give each category of content its own class that owns its registration, for
example one class for blocks, one for items, one for entities, one for tile
entities (block entities), one for containers (menus), and one for recipes.

- Add new content to the class for its category. Do not register content from
  unrelated classes, because then there is no single place to see what the mod
  adds.
- Keep the registration class limited to declaring and registering. Put behavior
  in the content classes themselves.
- Name the classes consistently so they are easy to find, for example
  `BlockReg`, `ItemReg`, or `EntityReg`, and use the same scheme for every
  category in the project.
- Hold registry entries as lazy references and resolve them at the point of use,
  not in static initializers. See the loader's registry page, for example
  [Forge 1.14 registries](forge/1.14/registries.md).

## Name the registration classes in the project docs

Where the registration classes live is project-specific. Each project should
list its registration classes in its own developer docs so contributors and
agents add new content to the right place.

## Public API

Any code under an `/api` folder or package should be assumed to be public
facing, because other mods compile against it. Do not mutate it (rename, remove,
or change signatures or behavior) unless specifically asked. If a task seems to
require such a change, say so and call out what could break for dependents
instead of making the change silently.

Projects should say in their own developer docs where their API code lives if it
is not obvious.

## Persisted data

Config keys, saved NBT layout, and registry names are stored in existing worlds
and config files, so changing them can break players' saves. Treat them as
compatibility surface:

- Avoid renaming or removing them unless the task requires it, and say so when
  it does.
- When a change affects stored data, add a data fixer where the loader supports
  one.
- Add a fixture test that loads representative old data and checks the migrated
  result. See the [testing guidance](../../development/testing/README.md) for how
  to keep serialized fixtures.

## Versions and branches

Class and method names differ between Minecraft versions, mapping sets, and the
branches of a project that target them. Before using a name, confirm it exists
in the sources of the version the project builds against, and do not copy code
from another version's branch unchecked.

Projects should say in their own developer docs where their Java, Minecraft,
loader, and mapping versions are set. Do not copy the version numbers into docs;
point to the files that define them.
