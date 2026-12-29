# Versioning

The Forge 1.14 Conventions page proposes a multi-part mod version format to
distinguish Minecraft, mod, API, feature, and patch changes. This is the
documentation's recommendation, not a Forge requirement. Source:
[Forge documentation 1.14.x](../../../../references/forge-documentation-1.14.md),
page Conventions, Versioning (read 2026-12-29).

The proposed format is:

`MCVERSION-MAJORMOD.MAJORAPI.MINOR.PATCH`

The page associates removal or world-breaking changes with `MAJORMOD`, public
API breaks with `MAJORAPI`, new features with `MINOR`, and bug fixes with
`PATCH`. It also describes `-betaX` and `-rcX` suffixes. Choose a scheme for the
project and document its meaning; this page does not establish that the scheme
is required by Forge or accepted by every update checker.