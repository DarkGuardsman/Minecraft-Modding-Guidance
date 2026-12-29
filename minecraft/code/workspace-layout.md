# Workspace folder layout

The folder layout the maintainer uses on disk for modding work. Agents use it to
find the Forge documentation and Forge source for a Minecraft version without
searching. The layout is a convention of this workspace, not a Forge or Gradle
requirement.

## Layout

```text
dev/
  minecraft/
    Minecraft-Modding-Guidance/        this repository
    {version}/                         one folder per Minecraft version
      MinecraftForge-Documentation/    clone of MinecraftForge/Documentation
      MinecraftForge/                  clone of MinecraftForge/MinecraftForge
      {mod-project}/                   a mod project that targets {version}
    {another_version}/
      MinecraftForge-Documentation/
      MinecraftForge/
      {mod-project}/
```

- `{version}` is the Minecraft version, for example the folder name of a
  `minecraft/code/forge/{version}` page in this repository.
- A version folder can hold more than one `{mod-project}`. Each project is its
  own Git repository.
- This repository sits in `dev/minecraft`, next to the version folders. Projects
  that rely on it name that location; see
  [Stop if the guidance repository is missing](../../development/agent-workflow/README.md#stop-if-the-guidance-repository-is-missing).

## What each folder holds

- `MinecraftForge-Documentation`: the official Forge documentation, on the
  branch for `{version}`. Named after the `MinecraftForge/Documentation`
  repository. Details, commit and refresh command:
  [Forge documentation 1.14.x](../../references/forge-documentation-1.14.md).
- `MinecraftForge`: the Forge source, on the branch for `{version}`. Named after
  the `MinecraftForge/MinecraftForge` repository. Details, commit and refresh
  command:
  [MinecraftForge source 1.14.x](../../references/minecraftforge-source-1.14.md).
- `{mod-project}`: a project that builds a mod for `{version}`. Its own docs
  hold the project-specific facts; see
  [Project setup](project-setup.md).

## Rules for the clones

- Treat the two Forge clones as read-only reference copies. Do not edit files in
  them. Refresh them with `git pull` and record the new commit in the matching
  reference document.
- Name each clone folder after its repository, so the folder name identifies the
  source.
- Each clone tracks the branch for its version, such as `1.14.x`. Check the
  branch with `git status -sb` before relying on it.
- Paths in reference documents are relative to the root of this repository, for
  example `../1.14/MinecraftForge`.

## Status

- Verified on 2026-12-28 for version `1.14`: `dev/minecraft/1.14` holds
  `MinecraftForge-Documentation`, `MinecraftForge` and mod project folders.
  Checked by listing the folder.
- Unverified: folders for other versions. They do not exist yet; create them
  with the same names when a second version is needed. Branch names for other
  versions exist in the Forge repositories (see the reference documents), but
  were not checked per version.
- Unknown: whether tools other than the maintainer's workspace expect this
  layout. Needs confirmation from a human.
