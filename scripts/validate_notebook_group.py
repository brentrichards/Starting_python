"""Execute one clean-source notebook group from fresh kernels."""

from __future__ import annotations

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import nbformat
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parent.parent
ALLOWED = {
    "master",
    "expeditions",
    "engineering_bridge",
    "world_tour",
    "project_studio",
    "ai_universe",
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("group", choices=sorted(ALLOWED))
    parser.add_argument("--start", type=int, default=0)
    arguments = parser.parse_args()

    paths = sorted((ROOT / "notebooks" / arguments.group).glob("*.ipynb"))
    paths = [
        path
        for path in paths
        if int(path.stem.split("_", maxsplit=1)[0]) >= arguments.start
    ]
    for path in paths:
        print(f"Executing {path.relative_to(ROOT)}", flush=True)
        notebook = nbformat.read(path, as_version=4)
        with TemporaryDirectory(prefix="python-lab-") as working_directory:
            NotebookClient(
                notebook,
                timeout=120,
                kernel_name="python3",
                resources={"metadata": {"path": working_directory}},
            ).execute()
    print(f"Validated {len(paths)} notebook(s) in {arguments.group}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
