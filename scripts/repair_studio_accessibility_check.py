"""Repair the Studio 04 accessibility evidence to use positive assertions."""

from pathlib import Path

import nbformat


ROOT = Path(__file__).resolve().parent.parent
OLD = '''    "colour_only_meaning": False,
}
assert all(interface_evidence.values())'''
NEW = '''    "meaning_works_without_colour": True,
}
assert all(interface_evidence.values())'''

notebook_path = (
    ROOT / "notebooks" / "project_studio" / "04_cli_accessibility_and_user_test.ipynb"
)
notebook = nbformat.read(notebook_path, as_version=4)
repaired = False
for cell in notebook.cells:
    if cell.cell_type == "code" and OLD in cell.source:
        cell.source = cell.source.replace(OLD, NEW)
        repaired = True
if not repaired and not any(NEW in cell.source for cell in notebook.cells):
    raise ValueError("Studio accessibility assertion was not found")
nbformat.write(notebook, notebook_path)

builder = ROOT / "scripts" / "build_curriculum_additions.py"
text = builder.read_text(encoding="utf-8")
if OLD in text:
    builder.write_text(text.replace(OLD, NEW), encoding="utf-8")
elif NEW not in text:
    raise ValueError("Builder accessibility assertion was not found")

print("Repaired positive accessibility evidence.")
