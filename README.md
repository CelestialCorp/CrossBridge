# CrossBridge

**Java and Bedrock, connected.**

CrossBridge is an independent build and compatibility workspace for running
Geyser and Floodgate together on Paper servers, beginning with Minecraft 26.4.

> CrossBridge is not an official GeyserMC project and does not replace the
> upstream Geyser or Floodgate projects. It builds on their source code and
> preserves attribution and upstream licensing.

## Goals

- Keep Geyser and Floodgate source revisions pinned and reproducible.
- Maintain compatibility changes as reviewable patches.
- Build plugin JARs with GitHub Actions.
- Record build inputs, outputs, and test evidence.
- Avoid claiming compatibility beyond what has been tested.

## Current baseline: Paper 26.4

The initial working build was tested on Paper `26.4-64` with Java 25.

Pinned source revisions used by the tested build:

| Component | Source | Revision |
|---|---|---|
| Geyser integration | `DeGrinch/Geyser` | `4336630641fb72eac4f37b8093c10bb1240b7cbe` |
| Floodgate | `GeyserMC/Floodgate` | `ecd8c4a414bf552a35672f45d957c8f59c72d023` |
| MCProtocolLib submodule | upstream dependency | `16324ad22c8e4bdbd420400ff813d7ad485f51d2` |
| Mappings | upstream dependency | `2e7e7ac94e2ad4d202cc2f89f4a117347b3513ee` |
| Cloud-Minecraft | upstream dependency | `67120fc53605f57a6f0621a8a259497c8dd79dc3` |

Compatibility overlay applied during the tested build:
1. Add the `DISPENSE_BEHAVIOR` registry key.
2. Register that key with `JavaRegistryReader.UNIT`.
3. Set the BIOME palette capacity to `4096`.

The overlay was applied by the CI workflow in the original build workspace.
The exact full upstream source files should be checked out at the pinned
revisions before converting these edits into standalone source patches.

## Verified runtime checks

The December 12, 2026 test on Paper 26.4 confirmed:
- Paper, Geyser, and Floodgate started without plugin startup exceptions.
- A Java client joined.
- A Bedrock client joined through Geyser and Floodgate.
- Java-to-Bedrock teleport worked.
- Bedrock chest interaction, crafting, sleeping, and advancements were tested.

This is evidence of basic functionality, not a guarantee of complete
compatibility. Combat, block interactions, furnaces, dimensions, respawn,
performance, and broader protocol coverage still require testing.

## Repository layout

```text
CrossBridge/
├── .github/workflows/   # reproducible build and validation workflows
├── docs/                # compatibility notes and test records
├── patches/             # source patches against pinned upstream revisions
└── README.md
```

## Licensing

Geyser and Floodgate are separate upstream projects with their own licenses
and attribution requirements. CrossBridge must preserve their license files,
copyright notices, and source attribution when redistributing source or
compiled artifacts. Review each upstream license before publishing binaries.

## Status

Early development. The Paper 26.4 build described above is a tested baseline;
the repository is being organized to make future builds reproducible.
