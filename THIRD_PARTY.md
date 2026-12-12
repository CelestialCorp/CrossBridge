# Third-party components and attribution

CrossBridge vendors upstream open-source source trees for use in its own
compatibility and build workflow. It is not the official distribution of any
upstream project.

## Geyser

- Project: https://github.com/GeyserMC/Geyser
- Vendored integration source: `vendor/geyser/`
- Source repository: `DeGrinch/Geyser`
- Pinned revision: `4336630641fb72eac4f37b8093c10bb1240b7cbe`
- License: see `vendor/geyser/LICENSE`.

## Floodgate

- Project: https://github.com/GeyserMC/Floodgate
- Vendored source: `vendor/floodgate/`
- Pinned revision: `ecd8c4a414bf552a35672f45d957c8f59c72d023`
- License: see `vendor/floodgate/LICENSE`.

## Dependencies

The Geyser source tree includes vendored dependency source trees, including
MCProtocolLib, Mappings, and Cloud-Minecraft. Floodgate also includes its
required language source data. Keep the corresponding copyright, license,
notice, and attribution files when modifying or redistributing these sources
or build artifacts.

The exact pinned revisions are recorded in
`vendor/UPSTREAM-REVISIONS.txt` and `config/upstream-versions.env`.

CrossBridge-specific workflows, documentation, and compatibility overlay
scripts are maintained in this repository. Do not remove upstream copyright,
license, or attribution notices.
