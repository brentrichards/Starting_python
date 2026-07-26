"""Keep the generated Studio 04 source aligned with its repaired notebook."""

from pathlib import Path


path = Path(__file__).resolve().parent / "build_curriculum_additions.py"
text = path.read_text(encoding="utf-8")
old = '"colour_only_meaning": False,'
new = '"meaning_works_without_colour": True,'
if old in text:
    path.write_text(text.replace(old, new), encoding="utf-8")
elif new not in text:
    raise ValueError("Accessibility evidence was not found in builder")
print("Builder now generates the positive accessibility check.")
