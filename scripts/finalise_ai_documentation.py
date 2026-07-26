"""Finish documentation references after AI Universe generation."""

from pathlib import Path

import nbformat


ROOT = Path(__file__).resolve().parent.parent


def change(relative, old, new):
    path = ROOT / relative
    text = path.read_text(encoding="utf-8")
    if old in text:
        path.write_text(text.replace(old, new), encoding="utf-8")
    elif new not in text:
        raise ValueError(f"Missing text in {relative}")


change(
    "README.md",
    """29 Foundations notebooks, 30 Python Expeditions, seven Engineering Bridge
notebooks, 30 Python World Tour notebooks and six Project Studio notebooks are
plus 30 Travelling the AI Universe labs are in place: 132 clean-source notebooks in total.""",
    """29 Foundations notebooks, 30 Python Expeditions, seven Engineering Bridge
notebooks, 30 Python World Tour notebooks, six Project Studio sessions and 30
Travelling the AI Universe labs are in place: 132 clean-source notebooks in total.""",
)
change(
    "SPEC.md",
    "`notebooks/project_studio/` contain clean source notebooks.",
    "`notebooks/project_studio/`, and `notebooks/ai_universe/` contain clean source notebooks.",
)
change(
    "SPEC.md",
    "- all five clean-source regions: 29 Foundations, 30 Expeditions, seven Engineering Bridge, 30 World Tour, and six Project Studio notebooks;",
    "- all six clean-source regions: 29 Foundations, 30 Expeditions, seven Engineering Bridge, 30 World Tour, six Project Studio, and 30 AI Universe notebooks;",
)
change(
    "WORLD_TOUR_SPEC.md",
    "validator covers all five clean-source regions",
    "validator covers all six clean-source regions",
)
change(
    "notebooks/my_work/README.md",
    "`world_tour`, and `project_studio`.",
    "`world_tour`, `project_studio`, and `ai_universe`.",
)
change(
    "teacher_notes/grand_journey_guide.md",
    "## Preparing for a future AI Universe",
    "## Entering the AI Universe",
)
change(
    "teacher_notes/grand_journey_guide.md",
    "Before beginning a fourth AI-focused series,",
    "Before beginning the AI Universe route,",
)

orientation = (
    ROOT / "notebooks" / "master" / "00_start_here_save_and_choose_your_route.ipynb"
)
notebook = nbformat.read(orientation, as_version=4)
for cell in notebook.cells:
    if cell.cell_type == "markdown" and "There are now five usable regions:" in cell.source:
        cell.source = cell.source.replace(
            "There are now five usable regions:",
            "There are now six usable regions:",
        ).replace(
            "- **Project Studio** for growing one program across several sessions.",
            "- **Project Studio** for growing one program across several sessions;\n"
            "- **AI Universe** for representations, learning, generation, retrieval and responsible AI engineering.",
        )
nbformat.write(notebook, orientation)

print("Finalised AI Universe documentation.")
