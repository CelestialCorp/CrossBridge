# CrossBridge validation plan

## Source import

- [x] Import the pinned Geyser source tree into `vendor/geyser/`.
- [x] Import the pinned Floodgate source tree into `vendor/floodgate/`.
- [x] Materialize the required recursive Git submodule contents as tracked
      source files.
- [x] Verify upstream README and license files are present.
- [x] Record source revisions in `vendor/UPSTREAM-REVISIONS.txt`.

## Automated build checks

- [x] Build workflow checks out the CrossBridge repository itself.
- [x] Compatibility overlay uses local vendored source paths and validates
      each expected source anchor.
- [x] Build Geyser-Spigot shadow JAR from `vendor/geyser/` (2026-12-12).
- [x] Build Floodgate-Spigot shadow JAR from `vendor/floodgate/` (2026-12-12).
- [x] Upload both JARs and build metadata as one artifact (run 49005159253).
- [x] Download and inspect the resulting JARs; ZIP/JAR integrity and plugin descriptors verified.

## Runtime test matrix

| Area | Test | Status |
|---|---|---|
| Startup | Paper, Geyser and Floodgate start | Passed on 2026-12-12 |
| Java client | Java client joins | Passed on 2026-12-12 |
| Bedrock client | Bedrock client joins through Geyser | Passed on 2026-12-12 |
| Cross-play | Teleport Java/Bedrock players | Passed on 2026-12-12 |
| Containers | Open a chest | Passed on 2026-12-12 |
| Crafting | Craft an item | Passed on 2026-12-12 |
| Sleeping | Bedrock player sleeps | Passed on 2026-12-12 |
| Advancements | Trigger advancement | Passed on 2026-12-12 |
| Block interaction | Place and break varied blocks | Not yet tested |
| Combat | PvE/PvP and hit registration | Not yet tested |
| Inventory | Move/swap/drop edge cases | Not yet tested |
| Dimensions | Nether and End transitions | Not yet tested |
| Lifecycle | Death, respawn and reconnect | Not yet tested |
| Load | Sustained multi-player session | Not yet tested |

The newly compiled JARs have passed build and archive checks but have not yet been reinstalled for a fresh live-server test. A passed basic test is not a claim of full Minecraft protocol compatibility.
