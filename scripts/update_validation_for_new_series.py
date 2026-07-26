"""Extend notebook audits and execution validation to the new clean sources."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def replace(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    if new in text:
        return
    if old not in text:
        raise ValueError(f"Expected block missing in {path.name}")
    path.write_text(text.replace(old, new), encoding="utf-8")


for name in ("audit_notebooks.py", "validate_notebooks.py"):
    replace(
        ROOT / "scripts" / name,
        '''    ROOT / "notebooks" / "expeditions",
    ROOT / "notebooks" / "world_tour",''',
        '''    ROOT / "notebooks" / "expeditions",
    ROOT / "notebooks" / "engineering_bridge",
    ROOT / "notebooks" / "world_tour",
    ROOT / "notebooks" / "project_studio",''',
    )

replace(
    ROOT / "scripts" / "audit_notebooks.py",
    '''    expected_counts = {"master": 29, "expeditions": 30, "world_tour": 30}''',
    '''    expected_counts = {
        "master": 29,
        "expeditions": 30,
        "engineering_bridge": 7,
        "world_tour": 30,
        "project_studio": 6,
    }''',
)

audit = ROOT / "scripts" / "audit_notebooks.py"
text = audit.read_text(encoding="utf-8")
marker = '''        orientation_notebooks = {
'''
addition = '''        if path.parent.name == "engineering_bridge":
            if notebook.metadata.get("python_lab_series") != "engineering_bridge":
                failures.append(f"{path.name}: missing Engineering Bridge metadata")
            for required in ("## Landing zone A", "## Landing zone B", "## Landing zone C"):
                if required not in markdown:
                    failures.append(f"{path.name}: missing {required!r}")
            if sum(cell.cell_type == "code" for cell in notebook.cells) < 7:
                failures.append(f"{path.name}: needs at least seven code cells")
            if len(markdown.split()) < 650:
                failures.append(f"{path.name}: needs at least 650 markdown words")

        if path.parent.name == "project_studio":
            if notebook.metadata.get("python_lab_series") != "project_studio":
                failures.append(f"{path.name}: missing Project Studio metadata")
            for required in ("## Studio contract", "## Studio journal", "## Choose your exit"):
                if required not in markdown:
                    failures.append(f"{path.name}: missing {required!r}")
            if sum(cell.cell_type == "code" for cell in notebook.cells) < 7:
                failures.append(f"{path.name}: needs at least seven code cells")
            if len(markdown.split()) < 500:
                failures.append(f"{path.name}: needs at least 500 markdown words")

'''
if addition not in text:
    if marker not in text:
        raise ValueError("Orientation marker missing from audit")
    audit.write_text(text.replace(marker, addition + marker), encoding="utf-8")

print("Extended audit and execution validation to all five regions.")
