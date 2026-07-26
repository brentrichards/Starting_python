"""Execute course notebooks from a fresh kernel.

Usage:
    uv run python scripts/validate_notebooks.py

The script discovers clean-source notebooks and executes each one without
saving the generated output back to disk. It exits successfully when no
notebooks exist yet, so it can be added before the first lesson is written.
"""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

import nbformat
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK_DIRECTORIES = (
    ROOT / "notebooks" / "master",
    ROOT / "notebooks" / "expeditions",
    ROOT / "notebooks" / "engineering_bridge",
    ROOT / "notebooks" / "world_tour",
    ROOT / "notebooks" / "project_studio",
    ROOT / "notebooks" / "ai_universe",
)


def main() -> int:
    paths = sorted(
        path
        for directory in NOTEBOOK_DIRECTORIES
        for path in directory.glob("*.ipynb")
    )
    if not paths:
        print("No notebooks found yet.")
        return 0

    for path in paths:
        print(f"Executing {path.relative_to(ROOT)}")
        notebook = nbformat.read(path, as_version=4)
        with TemporaryDirectory(prefix="python-lab-") as working_directory:
            client = NotebookClient(
                notebook,
                timeout=120,
                kernel_name="python3",
                resources={"metadata": {"path": working_directory}},
            )
            client.execute()

    print(f"Validated {len(paths)} notebook(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())