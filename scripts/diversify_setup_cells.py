"""Make repeated setup prose identify the notebook it belongs to."""

from pathlib import Path

import nbformat


ROOT = Path(__file__).resolve().parent.parent


def revise(directory: str, heading: str, sentence) -> None:
    for path in sorted((ROOT / "notebooks" / directory).glob("*.ipynb")):
        notebook = nbformat.read(path, as_version=4)
        title = notebook.metadata.get("title", path.stem.replace("_", " ").title())
        changed = False
        for cell in notebook.cells:
            if cell.cell_type == "markdown" and cell.source.startswith(heading):
                unique = sentence(notebook, title)
                if unique not in cell.source:
                    cell.source = cell.source.rstrip() + "\n\n" + unique
                    changed = True
        if changed:
            nbformat.write(notebook, path)


revise(
    "expeditions",
    "## Setup check",
    lambda notebook, title: (
        f"For **{title}**, the setup is only a toolbox check; the investigation "
        "begins when the next cell uses those tools on evidence."
    ),
)
revise(
    "world_tour",
    "## Passport check: tools for this stop",
    lambda notebook, title: (
        f"This passport check belongs to **{notebook.metadata.get('world_tour_location', title)}**. "
        "No account, publishing action, cloud bill, or credential is part of the core route."
    ),
)

print("Contextualised repeated setup cells.")
