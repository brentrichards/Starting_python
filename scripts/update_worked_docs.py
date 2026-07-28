"""Document the aligned worked-example companions."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
worked = ROOT / "notebooks" / "worked_examples" / "README.md"
worked.write_text("""# Worked examples: Foundations and Expeditions

This directory deliberately stops after the first two learning regions:

- `master/` contains one aligned worked companion for each Foundations notebook;
- `expeditions/` contains one aligned worked companion for each Expedition.

World Tour, Project Studio and AI Universe do not have worked-example copies.
By those stages the learner is expected to use specifications, tests, evidence,
documentation and code-reading skills rather than look for a model notebook.

Each companion is a copy of the current clean source with a final **Worked
pathway — one possible solution** section. It is a reference to predict, run,
alter and question—not an answer key. Different variable names, decompositions,
data and creative choices can be equally good.

Before using one, save the clean source or your own work copy. When a source
notebook changes, rebuild these companions with:

```powershell
uv run python scripts/build_worked_examples.py
```

The companions are fresh-kernel runnable and retain the source notebook's
Colab-safe design. They are excluded from the clean-source course count and are
there to provide a temporary handrail, not a route the learner must complete.
""", encoding="utf-8")

readme = ROOT / "README.md"
text = readme.read_text(encoding="utf-8")
old = "│   ├── worked_examples/ # selected runnable tutor references"
new = "│   ├── worked_examples/ # aligned Foundations and Expeditions references"
if old in text:
    text = text.replace(old, new)
readme.write_text(text, encoding="utf-8")
print("Updated worked-example documentation.")
