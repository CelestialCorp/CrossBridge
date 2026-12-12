#!/usr/bin/env python3
"""Apply the narrowly scoped Paper 26.4 compatibility overlay to vendored Geyser.

The script intentionally fails if an expected upstream line is missing or appears
more than once. This prevents silently applying a patch to an unexpected revision.
"""
from pathlib import Path


def replace_once(path: Path, old: str, new: str) -> None:
    if not path.is_file():
        raise SystemExit(f"Required source file not found: {path}")
    source = path.read_text(encoding="utf-8")
    matches = source.count(old)
    if matches != 1:
        raise SystemExit(
            f"Expected exactly one match in {path}, found {matches}. "
            "The pinned upstream source may have changed."
        )
    path.write_text(source.replace(old, new, 1), encoding="utf-8")


def main() -> None:
    root = Path("vendor/geyser")
    replace_once(
        root / "core/src/main/java/org/geysermc/geyser/registry/java/JavaRegistries.java",
        '    public static final JavaRegistryKey<RegistryUnit> BLOCK_TRANSFORMER = create("block_transformer");',
        '    public static final JavaRegistryKey<RegistryUnit> BLOCK_TRANSFORMER = create("block_transformer");\n'
        '    public static final JavaRegistryKey<RegistryUnit> DISPENSE_BEHAVIOR = create("dispense_behavior");',
    )
    replace_once(
        root / "core/src/main/java/org/geysermc/geyser/registry/java/reader/JavaRegistryReaders.java",
        "        register(JavaRegistries.BLOCK_TRANSFORMER, JavaRegistryReader.UNIT);",
        "        register(JavaRegistries.BLOCK_TRANSFORMER, JavaRegistryReader.UNIT);\n"
        "        register(JavaRegistries.DISPENSE_BEHAVIOR, JavaRegistryReader.UNIT);",
    )
    replace_once(
        root / "dependencies/MCProtocolLib/protocol/src/main/java/org/geysermc/mcprotocollib/protocol/data/game/chunk/palette/PaletteType.java",
        "    BIOME(1, 3, 64),",
        "    BIOME(1, 3, 4096),",
    )
    print("CrossBridge Paper 26.4 compatibility overlay applied successfully.")


if __name__ == "__main__":
    main()
