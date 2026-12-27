# AGENTS.md

Instructions for AI agents and humans working on this repository. For an overview of the repository, see [README.md](README.md).

This repository holds shared, project-independent guidance for developing mods. It contains Markdown documentation only; there is no build or test step.

## Project layout

| Folder                                         | Holds                                                                       |
|------------------------------------------------|-----------------------------------------------------------------------------|
| [development](development/README.md)           | General tool and coding guidance, organized by language or tool             |
| [minecraft](minecraft/README.md)               | Modding knowledge that is not universal, organized by loader and version    |

Layout rules:

- `development/{language-or-tool}` for guidance that applies to any project, for example `development/java` or `development/junit5`.
- `minecraft/{loader}/{version}` for modding knowledge that depends on the loader or Minecraft version, for example `minecraft/forge/1.14`.
- Each folder has a `README.md` that indexes its pages. Keep pages as plain Markdown with relative links so they can later be published as a static site.

## Working on this repository

- Project-specific facts (versions, class names, package paths, Gradle tasks, helper classes) belong in each project's own docs, which link back here. Do not add them to these pages.
- Do not copy project-specific names or version numbers into these pages. Say "read the build file" rather than naming a version.
- Keep version-specific Forge or Minecraft details under `minecraft/`, because APIs differ between Minecraft versions.
- When adding a page, link it from the `README.md` index of its folder. When adding a folder, add a `README.md` to it and link it from the parent index.

## How projects use this repository

- Read the relevant pages before changing code or tests. If a project's own guide disagrees with a page here, the project guide wins for that project.
- Agents working in other projects must treat this repository as read-only. Propose changes to a human instead of pushing them.
- A project that relies on these pages must not be worked on without them. If this repository is missing from the location the project names, agents stop and tell the user instead of guessing the rules. See [Stop if the guidance repository is missing](development/agent-workflow/README.md#stop-if-the-guidance-repository-is-missing).

### Conflicting guidance

For Forge, the official documentation (<https://docs.minecraftforge.net>) and source code (<https://github.com/minecraftforge/minecraftforge>) are primary sources, listed in [minecraft/forge/README.md](minecraft/forge/README.md). They contain errors and gaps, so they can disagree with the pages in this repository, and the pages here can be wrong too. When guidance conflicts:

- Do not silently pick one. Note the conflict, quoting or linking both sides, and ask a human to decide which is correct.
- Check the project's code and build for the version in use, and include what you found when you ask.
- Once a human decides, update the documentation in this repository so the correction is recorded. If you are not allowed to edit this repository, propose the correction to a human instead.

### Gaps between Minecraft versions

Documentation under `minecraft/{loader}/{version}` is not always complete for every version. When a page is missing for the version you are working on, do not assume no documentation exists:

- Look at the nearest earlier version folder for the same loader (for example, check `1.14` when working on `1.15` and `1.15` has a gap), then keep going back through earlier versions until you find a relevant page.
- Treat what you find as a starting point. What worked in an earlier version usually keeps working unless a newer page says otherwise, but verify it against the project's code and build.
- If a newer version's page contradicts an earlier one, the newer page wins for that version.
- Say in your notes or answer that the guidance came from an earlier version.
- When you are allowed to propose documentation changes, suggest recording the confirmed behavior under the newer version, or noting that it is unchanged.
