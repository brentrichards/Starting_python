"""Integrate AI Universe into documentation and validation."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def replace(path, old, new):
    text = path.read_text(encoding="utf-8")
    if new in text:
        return
    if old not in text:
        raise ValueError(f"Missing integration marker in {path}")
    path.write_text(text.replace(old, new), encoding="utf-8")


for name in ("audit_notebooks.py", "validate_notebooks.py"):
    path = ROOT / "scripts" / name
    replace(
        path,
        '    ROOT / "notebooks" / "project_studio",',
        '    ROOT / "notebooks" / "project_studio",\n'
        '    ROOT / "notebooks" / "ai_universe",',
    )

audit = ROOT / "scripts" / "audit_notebooks.py"
replace(
    audit,
    '        "project_studio": 6,',
    '        "project_studio": 6,\n        "ai_universe": 30,',
)
text = audit.read_text(encoding="utf-8")
marker = '        orientation_notebooks = {\n'
addition = '''        if path.parent.name == "ai_universe":
            if notebook.metadata.get("python_lab_series") != "ai_universe":
                failures.append(f"{path.name}: missing AI Universe metadata")
            for required in (
                "# AI LAB",
                "## AI system card",
                "**Task:**",
                "**Evaluation:**",
                "**Human review:**",
                "**Never claim:**",
                "## Landing A",
                "## Landing B",
                "## Landing C",
                "## Failure laboratory",
                "## Creative build",
            ):
                if required not in markdown:
                    failures.append(f"{path.name}: missing AI Universe section {required!r}")
            if sum(cell.cell_type == "code" for cell in notebook.cells) < 8:
                failures.append(f"{path.name}: needs at least eight code cells")
            if len(markdown.split()) < 850:
                failures.append(f"{path.name}: needs at least 850 markdown words")

'''
if addition not in text:
    audit.write_text(text.replace(marker, addition + marker), encoding="utf-8")

group = ROOT / "scripts" / "validate_notebook_group.py"
replace(
    group,
    '    "project_studio",\n}',
    '    "project_studio",\n    "ai_universe",\n}',
)

readme = ROOT / "README.md"
replace(
    readme,
    "## One journey through five regions",
    "## One journey through six regions",
)
replace(
    readme,
    "in place: 102 clean-source notebooks in total.",
    "plus 30 Travelling the AI Universe labs are in place: 132 clean-source notebooks in total.",
)
replace(
    readme,
    "`notebooks/project_studio/` are the clean originals.",
    "`notebooks/project_studio/`, and `notebooks/ai_universe/` are the clean originals.",
)
replace(
    readme,
    "│   ├── project_studio/ # 6 sessions growing one multi-file project",
    "│   ├── project_studio/ # 6 sessions growing one multi-file project\n"
    "│   ├── ai_universe/  # 30 offline-first AI mechanism and engineering labs",
)

curriculum = ROOT / "CURRICULUM_MAP.md"
replace(
    curriculum,
    "| Future AI Universe | not built yet |",
    "| AI Universe | `notebooks/ai_universe/` |",
)
replace(
    curriculum,
    "## Effort progression",
    """## Orbit 7 — Travel the AI Universe

Move through representations (01–06), learning (07–16), generative and
retrieval systems (17–25), then AI engineering (26–30). The creative sampler
and truth-and-safety routes in `notebooks/ai_universe/README.md` are equally valid.

**Passport Gate G:** explain a representation, beat or diagnose a baseline,
refuse an unsupported answer with source evidence, and present an AI system
card with evaluation, safety, monitoring and human responsibility.

## Effort progression""",
)

print("Integrated AI Universe into course documentation and validation.")
