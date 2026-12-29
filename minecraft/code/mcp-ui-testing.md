# Minecraft Mod MCP UI testing

Rules for letting an agent drive a Minecraft development client through a
Minecraft Mod MCP bridge. They do not depend on a loader or Minecraft version.
Pin the bridge version, record install steps, and keep the MCP configuration
file in each project.

Source: the procedures of two projects that use the bridge, read 2026-12-27.
Behavior of the bridge itself was not read from its source repository;
statements about it are marked.

## What it is for

- Use it as a guided manual cross-check against real client behavior, or to
  inspect UI and rendering that mocked tests cannot cover.
- Do not treat it as an automated test or as a replacement for the mocked test
  suite. Keep in-game observations separate from automated test results in
  reports.
- Enable remote control only for the run that needs it, not as a permanent
  setting. How to enable it is project-specific.

## Safety

- Use a dedicated test world. Do not alter an existing save.
- Reuse a single client. Check for a running client before launching, and do not
  start duplicates.
- Stop, rather than change a world, when the expected state is unavailable after
  the documented setup has been tried.
- Report manual setup and interaction blockers instead of working around them
  silently.

## Before sending input

1. Confirm the bridge responds.
2. Enable control mode.
3. Confirm the visible screen belongs to the intended client. When the bridge
   status and the visible UI disagree, resolve which client is controlled before
   touching a world.

## Verify every action

- After each action, inspect a screenshot or the screen and widget state. A
  successful tool response or an echoed argument does not prove Minecraft
  accepted the input.
- Base readiness on screenshots and screen state. Status fields can be stale;
  one project observed a process-alive flag reporting false while the client was
  running. Unverified for other bridge versions.
- For text entry, use an ordered, bounded procedure: confirm focus from a
  screenshot (a click callback does not prove focus), send the first key, check
  it appeared, then continue. Record the exact tools, key names, and arguments
  used. When every documented method fails, stop and report.

## Playbooks

Write procedures for this tool as
[test playbooks](../../development/testing/playbooks.md). Two additions apply to UI
playbooks:

- Treat a missing client or world as a normal starting state to fix, not a
  reason to stop. Reserve stopping for an action that was tried, retried once,
  and failed, or for a stated safety rule.
- Put the full start-client, connect, create-world, and enter-world sequence in
  one playbook, and have world-dependent playbooks link to it.
