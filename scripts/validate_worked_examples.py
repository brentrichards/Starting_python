"""Execute all aligned worked examples from fresh kernels."""

from pathlib import Path
from tempfile import TemporaryDirectory

import nbformat
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parent.parent
paths = sorted(
    path
    for series in ("master", "expeditions")
    for path in (ROOT / "notebooks" / "worked_examples" / series).glob("*.ipynb")
)
for path in paths:
    print(f"Executing {path.relative_to(ROOT)}", flush=True)
    notebook = nbformat.read(path, as_version=4)
    with TemporaryDirectory(prefix="python-lab-worked-") as working_directory:
        NotebookClient(
            notebook,
            timeout=120,
            kernel_name="python3",
            resources={"metadata": {"path": working_directory}},
        ).execute()
print(f"Validated {len(paths)} worked examples.")
