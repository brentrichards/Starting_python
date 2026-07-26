"""Apply the curriculum-wide pacing and de-templating revision.

This is intentionally deterministic. Re-running it does not add duplicate cells
or repeatedly alter prose.
"""

from __future__ import annotations

from pathlib import Path
import re

import nbformat


ROOT = Path(__file__).resolve().parent.parent
NOTEBOOKS = ROOT / "notebooks"


def number(path: Path) -> int:
    return int(path.stem.split("_", maxsplit=1)[0])


def first_heading(source: str, fallback: str) -> str:
    for line in source.splitlines():
        if line.startswith("## "):
            return line.removeprefix("## ").strip()
    return fallback


def revise_expedition(path: Path) -> None:
    notebook = nbformat.read(path, as_version=4)
    n = number(path)
    changed = False
    notebook.metadata["journey_level"] = (
        "green" if n <= 4 else "blue" if n <= 23 else "blue-black"
    )
    notebook.metadata["estimated_core_minutes"] = 60 if n <= 12 else 75

    openings = [
        "Treat this as a workshop bench: try one mechanism, pocket the useful result, and wander elsewhere when a new question wins.",
        "This expedition has several doors. One convincing experiment is progress; the rest can wait for another visit.",
        "Choose the investigation with the strongest pull. The notebook is a map, not a queue of compulsory jobs.",
        "You may stop after a useful discovery and switch themes. Save the evidence so the trail is easy to find again.",
        "A short detour into a cipher, plot, game, or earlier notebook is part of the route rather than falling behind.",
    ]
    model_prompts = [
        "Tell the story of one value as it enters, changes, and leaves the program.",
        "Replace the input with the smallest example that still reveals the rule, then narrate the result.",
        "Point to the line that creates evidence and the line that merely prepares it.",
        "Invent a boundary input and predict which branch, row, or object will handle it.",
        "Sketch boxes for data, transformation, and result; draw an arrow only when information really moves.",
    ]

    for cell in notebook.cells:
        if cell.cell_type != "markdown":
            continue
        source = cell.source
        source = source.replace(
            "You can complete one experiment, jump to another expedition, and return later.\n"
            "The examples are independent investigations, not a grind list.",
            openings[(n - 1) % len(openings)],
        )
        source = re.sub(
            r"\*\*Check your mental model:\*\* explain one line to an imaginary "
            r"robot that obeys words literally\. If the explanation becomes fuzzy, "
            r"change the input to a tiny value and run just that experiment again\.",
            f"**Transfer check:** {model_prompts[(n - 1) % len(model_prompts)]}",
            source,
        )
        if source != cell.source:
            cell.source = source
            changed = True

    marker = "## Expedition landing zones"
    if not any(marker in cell.source for cell in notebook.cells):
        insert_at = min(4, len(notebook.cells))
        topic = notebook.metadata.get("title", path.stem.replace("_", " ").title())
        landing = nbformat.v4.new_markdown_cell(
            f"""## Expedition landing zones

**Camp A — reconnect:** use the first examples to recover the main idea in
**{topic}**.  
**Camp B — investigate:** complete the build or one later investigation and
explain the evidence.  
**Camp C — transfer:** choose the checkpoint, debugging camp, or a project fork.

The camps are separate sessions if you want them to be. A saved prediction,
chart, test, or explanation is enough evidence for one visit."""
        )
        notebook.cells.insert(insert_at, landing)
        changed = True

    if changed:
        nbformat.write(notebook, path)


def revise_world_stop(path: Path) -> None:
    notebook = nbformat.read(path, as_version=4)
    n = number(path)
    changed = False
    notebook.metadata["journey_level"] = (
        "blue" if n <= 8 else "blue-black" if n <= 20 else "black"
    )
    notebook.metadata["estimated_core_minutes"] = 90
    title = notebook.metadata.get("title", path.stem.replace("_", " ").title())
    location = notebook.metadata.get("world_tour_location", "this stop")

    last_lab = "the next experiment"
    bridge_index = 0
    for cell in notebook.cells:
        if cell.cell_type != "markdown":
            continue
        heading = first_heading(cell.source, "")
        if heading.startswith(("Lab ", "Build:", "Production checkpoint:")):
            last_lab = heading
        old = (
            "The previous cell prepared one part of the tool. This next cell "
            "**uses it and produces evidence**. Keeping those moments separate "
            "gives you a safe stopping point: once the preparation cell has run, "
            "change a value below and rerun just this experiment as many times as you like."
        )
        variants = [
            f"`{last_lab}` is prepared above; the cell below turns it into visible evidence. Pause here if useful, then alter one input and rerun only the observation.",
            f"The tool for `{last_lab}` now exists. Use the next cell as a small proving ground: predict, run, and change one value without rebuilding everything.",
            f"Setup and evidence are separate for `{last_lab}`. That boundary is a landing place and a safe point for repeated experiments.",
            f"Now interrogate `{last_lab}`. The next cell should reveal behaviour rather than add more hidden preparation, so one rerun answers one question.",
            f"Treat the next cell as the instrument panel for `{last_lab}`. The machinery is ready; choose an input and inspect what it reports.",
            f"`{last_lab}` has reached a runnable state. Stop, save, or use the following cell to gather one focused piece of evidence.",
        ]
        source = cell.source.replace(old, variants[(n + bridge_index) % len(variants)])
        if old in cell.source:
            bridge_index += 1
        source = source.replace(
            "This is not required before another stop: it is a launch pad for a quick detour.",
            f"This optional experiment belongs to {location}; take it when its question is more interesting than the main road.",
        )
        common_extra = (
            "The earlier short cells improve pacing; these two activities add "
            "**new evidence and new inputs**. They are optional and independent. "
            "Choose either one, predict something, run it, and alter one value."
        )
        source = source.replace(
            common_extra,
            f"{title} ends with two independent field missions. Choose one to "
            "test transfer in a fresh context, or save both for a return journey.",
        )
        if source != cell.source:
            cell.source = source
            changed = True

    marker = "## Landing itinerary"
    if not any(marker in cell.source for cell in notebook.cells):
        route_index = next(
            (
                index + 1
                for index, cell in enumerate(notebook.cells)
                if cell.cell_type == "markdown" and "## Route map" in cell.source
            ),
            4,
        )
        theme = (
            "specification and evidence"
            if n <= 4
            else "collaboration and delivery"
            if n <= 8
            else "a working system boundary"
            if n <= 18
            else "playable behaviour"
            if n <= 20
            else "responsible AI evidence"
            if n <= 27
            else "release and recovery"
        )
        landing = nbformat.v4.new_markdown_cell(
            f"""## Landing itinerary

This stop is a small journey through **{theme}**:

- **Landing A — encounter:** Labs 1–2; about 25 minutes.
- **Landing B — connect:** Labs 3–5 and the TDD checkpoint; about 35 minutes.
- **Landing C — ship evidence:** the build and production checkpoint; about 30 minutes.
- **Free-roam:** choose one extra experiment or project fork on another day.

Write one line in the World Tour journal at each landing. You do not need to
finish all four parts in one sitting."""
        )
        notebook.cells.insert(route_index, landing)
        changed = True

    if changed:
        nbformat.write(notebook, path)


def revise_orientation() -> None:
    path = NOTEBOOKS / "master" / "00_start_here_save_and_choose_your_route.ipynb"
    notebook = nbformat.read(path, as_version=4)
    marker = "## The Grand Journey"
    if any(marker in cell.source for cell in notebook.cells):
        return
    cell = nbformat.v4.new_markdown_cell(
        """## The Grand Journey

There are now five usable regions:

- **Foundations** for playful Python powers;
- **Expeditions** for data, widgets and dependable programs;
- **Engineering Bridge** when tools such as SQL, debuggers or type hints become useful;
- **World Tour** for software-engineering, games and clearly labelled AI labs;
- **Project Studio** for growing one program across several sessions.

The recommended spiral route is in `CURRICULUM_MAP.md`. You can jump between
regions. Before changing any clean original, save your own copy in
`notebooks/my_work/` or use **Save a copy in Drive** in Colab."""
    )
    notebook.cells.insert(min(4, len(notebook.cells)), cell)
    notebook.metadata["journey_level"] = "green"
    notebook.metadata["estimated_core_minutes"] = 20
    nbformat.write(notebook, path)


def main() -> None:
    for path in sorted((NOTEBOOKS / "expeditions").glob("*.ipynb")):
        revise_expedition(path)
    for path in sorted((NOTEBOOKS / "world_tour").glob("*.ipynb")):
        revise_world_stop(path)
    revise_orientation()
    print("Revised 30 Expeditions, 30 World Tour stops, and Start Here.")


if __name__ == "__main__":
    main()
