"""Check structural and portability conventions for clean-source notebooks."""

from __future__ import annotations

from pathlib import Path
import re

import nbformat


ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK_DIRECTORIES = (
    ROOT / "notebooks" / "master",
    ROOT / "notebooks" / "expeditions",
    ROOT / "notebooks" / "engineering_bridge",
    ROOT / "notebooks" / "world_tour",
    ROOT / "notebooks" / "project_studio",
    ROOT / "notebooks" / "ai_universe",
)
FORBIDDEN_PATTERNS = {
    "absolute Windows path": re.compile(r"(?:^|[\"'])[A-Za-z]:\\"),
    "Google Drive mount": re.compile(r"drive\.mount\("),
    "shell download": re.compile(r"(?:!wget|!curl|%pip)", re.IGNORECASE),
}
WORLD_TOUR_AI_STOPS = {21, 22, 23, 24, 25, 26, 27, 30}


def notebook_number(path: Path) -> int:
    """Return the two-digit route number at the start of a notebook name."""
    return int(path.stem.split("_", maxsplit=1)[0])


def main() -> int:
    paths = sorted(
        path
        for directory in NOTEBOOK_DIRECTORIES
        for path in directory.glob("*.ipynb")
    )
    failures: list[str] = []

    expected_counts = {
        "master": 29,
        "expeditions": 30,
        "engineering_bridge": 7,
        "world_tour": 30,
        "project_studio": 6,
        "ai_universe": 30,
    }
    for directory in NOTEBOOK_DIRECTORIES:
        actual = len(list(directory.glob("*.ipynb")))
        expected = expected_counts[directory.name]
        if actual != expected:
            failures.append(
                f"{directory.name}: expected {expected} notebooks, found {actual}"
            )

    for path in paths:
        notebook = nbformat.read(path, as_version=4)
        saved_outputs = sum(
            len(cell.get("outputs", []))
            for cell in notebook.cells
            if cell.cell_type == "code"
        )
        if saved_outputs and path.parent.name == "world_tour":
            failures.append(f"{path.name}: contains {saved_outputs} saved output(s)")
        markdown = "\n".join(
            cell.source for cell in notebook.cells if cell.cell_type == "markdown"
        )
        code = "\n".join(
            cell.source for cell in notebook.cells if cell.cell_type == "code"
        )

        for required in ("# ", "Mission"):
            if required not in markdown:
                failures.append(f"{path.name}: missing {required!r}")

        if path.parent.name in {"master", "expeditions"}:
            for required in ("## Extra example", "## Fast-track extensions"):
                if required not in markdown:
                    failures.append(
                        f"{path.name}: missing expansion section {required!r}"
                    )

        if path.parent.name == "expeditions":
            if notebook.metadata.get("python_lab_series") != "expeditions":
                failures.append(f"{path.name}: missing expeditions series metadata")
            if markdown.count("## Extra example") < 3:
                failures.append(f"{path.name}: needs at least three worked examples")
            if len(notebook.cells) < 30:
                failures.append(f"{path.name}: needs at least 30 cells")
            markdown_words = len(markdown.split())
            if markdown_words < 1000:
                failures.append(
                    f"{path.name}: needs at least 1000 markdown words, "
                    f"found {markdown_words}"
                )
            code_cell_count = sum(
                cell.cell_type == "code" for cell in notebook.cells
            )
            if code_cell_count < 8:
                failures.append(f"{path.name}: needs at least eight code cells")
            for required in (
                "## Second base camp",
                "## Investigation 4:",
                "## Investigation 5:",
                "## Debugging camp",
                "## Checkpoint:",
            ):
                if required not in markdown:
                    failures.append(f"{path.name}: missing depth section {required!r}")

        if path.parent.name == "world_tour":
            if notebook.metadata.get("python_lab_series") != "world_tour":
                failures.append(f"{path.name}: missing World Tour series metadata")
            if len(notebook.cells) < 50:
                failures.append(f"{path.name}: needs at least 50 cells")
            markdown_words = len(markdown.split())
            if markdown_words < 1700:
                failures.append(
                    f"{path.name}: needs at least 1700 markdown words, "
                    f"found {markdown_words}"
                )
            code_cell_count = sum(
                cell.cell_type == "code" for cell in notebook.cells
            )
            if code_cell_count < 17:
                failures.append(f"{path.name}: needs at least 17 code cells")
            if notebook.metadata.get("world_tour_split_version") != 1:
                failures.append(f"{path.name}: missing chunked-cell version metadata")
            if markdown.count("#### Run and investigate") < 6:
                failures.append(
                    f"{path.name}: needs at least six run-and-investigate bridges"
                )
            if notebook.metadata.get("world_tour_extra_experiments") != 2:
                failures.append(f"{path.name}: missing two extra experiments metadata")
            for required in (
                "## Travel specification",
                "**Acceptance criteria**",
                "## Test-driven checkpoint:",
                "Red → Green → Improve",
                "## Production checkpoint:",
                "## Two more experiments — genuinely new practice",
                "## Project forks",
                "## What you can now carry onward",
            ):
                if required not in markdown:
                    failures.append(
                        f"{path.name}: missing World Tour section {required!r}"
                    )
            if notebook_number(path) in WORLD_TOUR_AI_STOPS:
                if "# AI LAB — clearly labelled" not in markdown:
                    failures.append(f"{path.name}: AI lab is not clearly labelled")
                for required in (
                    "**Task:**",
                    "**Objective:**",
                    "**Evaluation:**",
                    "**Likely failures or bias:**",
                    "**Human review:**",
                    "**Never claim:**",
                ):
                    if required not in markdown:
                        failures.append(
                            f"{path.name}: AI card missing {required!r}"
                        )

        if path.parent.name == "engineering_bridge":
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

        if path.parent.name == "ai_universe":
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

        orientation_notebooks = {
            "00_before_you_begin_using_jupyterlab.ipynb",
            "00_start_here_save_and_choose_your_route.ipynb",
        }
        if path.parent.name in {"master", "expeditions"}:
            if path.name not in orientation_notebooks:
                for required in ("side", "What you discovered"):
                    if required.lower() not in markdown.lower():
                        failures.append(f"{path.name}: missing {required!r}")
            elif path.name == "00_before_you_begin_using_jupyterlab.ipynb":
                for required in ("JupyterLab", "Google Colab", "Shut Down"):
                    if required.lower() not in markdown.lower():
                        failures.append(
                            f"{path.name}: missing orientation topic {required!r}"
                        )

        for label, pattern in FORBIDDEN_PATTERNS.items():
            if pattern.search(code):
                failures.append(f"{path.name}: contains {label}")

    if failures:
        print("Notebook audit failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(f"Audited {len(paths)} clean-source notebook(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())