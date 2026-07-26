"""Update two specification references that predate the new regions."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
replacements = {
    ROOT / "SPEC.md": {
        "- all three clean-source series: 29 Foundations notebooks, 30 Python Expeditions, and 30 Python World Tour stops;":
        "- all five clean-source regions: 29 Foundations, 30 Expeditions, seven Engineering Bridge, 30 World Tour, and six Project Studio notebooks;",
    },
    ROOT / "WORLD_TOUR_SPEC.md": {
        "validator covers all three clean-source series and intentionally excludes":
        "validator covers all five clean-source regions and intentionally excludes",
    },
}

for path, changes in replacements.items():
    text = path.read_text(encoding="utf-8")
    for old, new in changes.items():
        if old in text:
            text = text.replace(old, new)
        elif new not in text:
            raise ValueError(f"Expected reference missing in {path.name}")
    path.write_text(text, encoding="utf-8")

print("Updated stale specification references.")
