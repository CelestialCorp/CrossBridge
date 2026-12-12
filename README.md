# CrossBridge

**Java and Bedrock, connected.**

CrossBridge is an independent build and compatibility workspace for Geyser and
Floodgate on Paper servers, starting with Minecraft 26.4.

> CrossBridge is not an official GeyserMC project or release. It redistributes
> upstream source code with attribution and the applicable license files.

## Project goals

- Keep the complete Geyser and Floodgate source trees inside this repository.
- Pin upstream revisions so builds are reproducible.
- Maintain Paper 26.4 compatibility changes as a small, reviewable overlay.
- Build both Spigot plugin JARs through GitHub Actions.
- Record build inputs and runtime validation without overstating compatibility.

## Source code included

The complete source trees are committed directly to this repository:

| Component | Directory | Pinned source |
|---|---|---|
| Geyser | `vendor/geyser/` | `DeGrinch/Geyser` |
| Floodgate | `vendor/floodgate/` | `GeyserMC/Floodgate` |

The Git submodule contents needed by these builds have also been materialized
inside the corresponding `vendor/` trees as ordinary tracked files. A clean
clone or fork of CrossBridge therefore contains the source code without needing
to clone those upstream repositories again.

Exact revisions are recorded in `vendor/UPSTREAM-REVISIONS.txt` and
`config/upstream-versions.env`. Upstream license files and source notices are
retained alongside the code.

## Paper 26.4 compatibility overlay

The build applies three narrowly scoped edits to the vendored Geyser source
before compilation:

1. Add the `DISPENSE_BEHAVIOR` registry key.
2. Register it with `JavaRegistryReader.UNIT`.
3. Increase the BIOME palette capacity from `64` to `4096` in the vendored
   MCProtocolLib source.

The script `scripts/apply-paper-26.4-compat.py` checks that each source anchor
matches exactly once. It fails instead of silently patching an unexpected
source revision. The CI runner applies the overlay to its temporary checkout;
the committed upstream source remains unchanged.

## Build your own JARs

The workflow **Build Geyser 26.4 + Floodgate** compiles both plugins from the
local `vendor/` directories and uploads them together as the
`crossbridge-paper-26.4` artifact.

To build from a fork:

1. Fork `CelestialCorp/CrossBridge`.
2. Open the **Actions** tab in your fork.
3. Select **Build Geyser 26.4 + Floodgate**.
4. Choose **Run workflow**.
5. When it finishes, download the `crossbridge-paper-26.4` artifact.

The workflow also runs on pushes to `main` that change the vendored sources,
build scripts, configuration, or the workflow itself. The build uses Java 25
for Geyser and Java 17 plus a Java 8 toolchain for Floodgate.

## Runtime validation baseline

On December 12, 2026, the initial Paper 26.4 runtime test confirmed:

- Paper, Geyser, and Floodgate started without plugin startup exceptions.
- Java and Bedrock clients joined the same world.
- A Java-to-Bedrock teleport worked.
- The Bedrock client opened a chest, crafted, slept, and received advancements.

These tests demonstrate basic cross-play functionality, not complete protocol
compatibility. Additional validation is listed in
[`docs/validation-plan.md`](docs/validation-plan.md).

## Repository layout

```text
CrossBridge/
├── .github/workflows/       # vendor import and JAR build workflows
├── config/                  # pinned upstream versions
├── docs/                    # compatibility notes and validation plan
├── scripts/                 # compatibility overlay
├── vendor/
│   ├── geyser/              # complete Geyser source and dependency sources
│   ├── floodgate/           # complete Floodgate source
│   └── UPSTREAM-REVISIONS.txt
├── README.md
└── THIRD_PARTY.md
```

## Licensing and attribution

Geyser, Floodgate, and their dependencies remain separate upstream projects.
CrossBridge retains the upstream license files and notices in the vendored
source trees. Review the corresponding licenses before redistributing source
or compiled artifacts, and do not remove upstream copyright or attribution
notices. See [`THIRD_PARTY.md`](THIRD_PARTY.md).

## Status

The full source import into CrossBridge has completed successfully. The first
repository-local build completed successfully: both Spigot JARs were generated,
uploaded together, downloaded, and checked for archive integrity and plugin
metadata. The newly generated JARs still need a fresh runtime installation test;
the runtime evidence above refers to the earlier tested baseline. Broader
Minecraft protocol and gameplay coverage remains ongoing.
