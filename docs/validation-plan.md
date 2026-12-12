# CrossBridge validation plan

## Automated build checks

- [ ] Checkout exact pinned Geyser commit and recursive submodules.
- [ ] Apply compatibility overlay; fail if source anchors do not match exactly once.
- [ ] Build Geyser-Spigot shadow JAR.
- [ ] Checkout exact pinned Floodgate commit and submodules.
- [ ] Build Floodgate-Spigot shadow JAR.
- [ ] Upload both JARs and build metadata as one artifact.
- [ ] Record all resolved source revisions.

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

A passed basic test is not a claim of full Minecraft protocol compatibility.
