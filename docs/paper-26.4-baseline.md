# Paper 26.4 compatibility baseline

## Pinned source provenance

CrossBridge vendors the following source revisions directly under `vendor/`:

- Geyser integration: `DeGrinch/Geyser` at
  `4336630641fb72eac4f37b8093c10bb1240b7cbe`
- Floodgate: `GeyserMC/Floodgate` at
  `ecd8c4a414bf552a35672f45d957c8f59c72d023`
- MCProtocolLib: `16324ad22c8e4bdbd420400ff813d7ad485f51d2`
- Mappings: `2e7e7ac94e2ad4d202cc2f89f4a117347b3513ee`
- Cloud-Minecraft: `67120fc53605f57a6f0621a8a259497c8dd79dc3`

The complete source trees, including the Git submodule contents required by
Geyser and Floodgate, are committed as regular files. See
`vendor/UPSTREAM-REVISIONS.txt`.

## Compatibility overlay

The build applies three targeted source edits before compilation:

1. Add `DISPENSE_BEHAVIOR` to `JavaRegistries`.
2. Register it with `JavaRegistryReader.UNIT` in `JavaRegistryReaders`.
3. Change the BIOME palette capacity from `64` to `4096` in MCProtocolLib's
   `PaletteType`.

The overlay script requires each expected source line to occur exactly once.
It aborts if the pinned source layout does not match.

## Build process

The GitHub Actions workflow builds from `vendor/geyser` and
`vendor/floodgate` in the CrossBridge checkout. It does not fetch either main
source tree from the upstream repositories during the build.

Geyser is built with Java 25. Floodgate is built with Java 17 and a Java 8
toolchain. The first repository-local build completed successfully on
2026-12-12 in [GitHub Actions run 49005159253](https://github.com/CelestialCorp/CrossBridge/actions/runs/49005159253).
Both Spigot JARs and build metadata were uploaded in the
`crossbridge-paper-26.4` artifact (about 57 MiB). The ZIP and both JAR
archives were checked for integrity, and both plugin descriptors were present.

This verifies compilation and packaging. It does not replace installing these
newly generated JARs on a live Paper 26.4 server and repeating the runtime tests.

## Runtime evidence (2026-12-12)

On Paper `26.4-64-main@fa1a15d`, Java 25:

- Paper, Geyser, and Floodgate started successfully.
- Java and Bedrock clients joined the same world.
- A Java-to-Bedrock teleport was performed.
- The Bedrock client opened a chest, crafted, slept, and received advancements.

This confirms a useful basic cross-play baseline. It does not establish full
protocol compatibility. Further tests remain: block placement and breaking,
combat, furnaces, inventory edge cases, Nether/End transitions, death/respawn,
and sustained multi-player sessions.

## Important

- CrossBridge is an independent community project, not an official GeyserMC
  release.
- Keep upstream license notices and attribution intact.
- Do not treat development snapshots as production-stable without further
  testing.
- The original runtime test used a Paper offline-mode setup. Any server using
  offline mode must apply appropriate access controls; usernames are not
  authenticated by Paper in that mode.
