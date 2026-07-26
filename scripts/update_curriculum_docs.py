"""Apply documentation updates for the five-region Grand Journey."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def replace(relative: str, old: str, new: str) -> None:
    path = ROOT / relative
    text = path.read_text(encoding="utf-8")
    if new in text:
        return
    if old not in text:
        raise ValueError(f"Expected text not found in {relative}: {old[:60]!r}")
    path.write_text(text.replace(old, new), encoding="utf-8")


def insert_before(relative: str, marker: str, addition: str) -> None:
    path = ROOT / relative
    text = path.read_text(encoding="utf-8")
    if addition.strip() in text:
        return
    if marker not in text:
        raise ValueError(f"Marker not found in {relative}: {marker!r}")
    path.write_text(text.replace(marker, addition + "\n\n" + marker), encoding="utf-8")


replace(
    "README.md",
    "## Three pick-and-mix series",
    """## One journey through five regions

The [Grand Journey map](CURRICULUM_MAP.md) provides the primary spiral route,
Passport Gates, trail colours, session sizes, prerequisites and portfolio
milestones. It deliberately alternates making, data, engineering, games and AI
so a learner does not have to grind one subject for many notebooks.""",
)

replace(
    "README.md",
    """All three series are deliberately non-linear. See
[the Expeditions route map](notebooks/expeditions/README.md) and
[the World Tour route map](notebooks/world_tour/README.md) for themed paths.""",
    """The **Engineering Bridge** in `notebooks/engineering_bridge/` adds seven
standalone stops on terminal and process literacy, real debugging, type hints,
SQLite, relational design, reading and refactoring unfamiliar code, and
accessible user interfaces.

The **Starship Rescue Network Project Studio** in
`notebooks/project_studio/` is a six-session sustained project. One multi-file
program grows through a charter, typed domain rules, automated tests, SQLite,
an accessible CLI, a service contract, observability, CI and a release
retrospective. Each notebook can bootstrap alone in Colab, while completing
them in sequence teaches continuity.

The exploratory regions are deliberately non-linear. See
[the Expeditions route map](notebooks/expeditions/README.md) and
[the World Tour route map](notebooks/world_tour/README.md) for themed paths.
Project Studio is the exception: its six-session route is best followed in
order.""",
)

replace(
    "README.md",
    """The specifications, reproducible local `uv` environment, orientation material,
29 Foundations notebooks, 30 Python Expeditions, and 30 Python World Tour
notebooks are in place: 89 clean-source notebooks in total.""",
    """The specifications, reproducible local `uv` environment, orientation material,
29 Foundations notebooks, 30 Python Expeditions, seven Engineering Bridge
notebooks, 30 Python World Tour notebooks and six Project Studio notebooks are
in place: 102 clean-source notebooks in total.""",
)

replace(
    "README.md",
    """The notebooks in `notebooks/master/`, `notebooks/expeditions/`, and `notebooks/world_tour/` are the clean originals. Before changing a lesson substantially, use **File → Save Notebook As…** in JupyterLab and save your copy in `notebooks/my_work/`. In Google Colab, use **File → Save a copy in Drive**.""",
    """The notebooks in `notebooks/master/`, `notebooks/expeditions/`,
`notebooks/engineering_bridge/`, `notebooks/world_tour/`, and
`notebooks/project_studio/` are the clean originals. Before changing a lesson
substantially, use **File → Save Notebook As…** in JupyterLab and save your copy
in `notebooks/my_work/`. In Google Colab, use **File → Save a copy in Drive**.""",
)

replace(
    "README.md",
    """│   ├── master/       # clean Foundations originals
│   ├── expeditions/  # 30 longer clean-source investigations
│   ├── world_tour/   # 30 engineering, games, AI, and production stops
│   ├── my_work/      # learner copies and experiments""",
    """│   ├── master/       # clean Foundations originals
│   ├── expeditions/  # 30 longer clean-source investigations
│   ├── engineering_bridge/ # 7 missing engineering fundamentals
│   ├── world_tour/   # 30 engineering, games, AI, and production stops
│   ├── project_studio/ # 6 sessions growing one multi-file project
│   ├── my_work/      # learner copies and experiments""",
)

replace(
    "README.md",
    """└── teacher_notes/
    └── notebook_guide.md""",
    """└── teacher_notes/
    ├── notebook_guide.md
    └── grand_journey_guide.md""",
)

(ROOT / "notebooks" / "my_work" / "README.md").write_text(
    """# My work

Save renamed copies of any clean-source notebook here before changing it. These
are your experiments: unfinished ideas, altered challenges, wild inventions,
and versions you want to revisit later.

The clean originals live in `master`, `expeditions`, `engineering_bridge`,
`world_tour`, and `project_studio`. Keep those folders clean so you can always
start over.

Useful names describe the branch, for example:

- `11_cipher_my_symbol_alphabet.ipynb`
- `20_grid_game_ice_maze.ipynb`
- `studio_03_rescue_database_attempt_2.ipynb`

It is normal to keep several versions or leave one half-finished. In Colab use
**File → Save a copy in Drive**; download a generated multi-file project before
the temporary runtime ends.
""",
    encoding="utf-8",
)

insert_before(
    "notebooks/expeditions/README.md",
    "- **Maker route:**",
    """For the main cross-series route, use the
[Grand Journey](../../CURRICULUM_MAP.md). It interrupts the long data sequence
with widgets, algorithms, testing and creative builds. The routes below remain
useful when one theme has captured the learner's attention.""",
)

insert_before(
    "notebooks/world_tour/README.md",
    "- **Builder route:**",
    """The recommended child-facing order is the interleaved World Tour spiral in the
[Grand Journey](../../CURRICULUM_MAP.md). It brings games and AI forward between
engineering stops. The numbered order remains a coherent reference route, and
the specialist routes below are useful when a theme becomes irresistible.""",
)

insert_before(
    "teacher_notes/notebook_guide.md",
    "## Marking and automated feedback policy",
    """## 27 — Python Toolboxes and Scripts

**Main ideas:** standard-library and third-party imports, modules, reload,
separate scripts, arguments and subprocess output.  
**Look for:** a learner-created module with at least one function, imported and
called from another cell or script. The important idea is the boundary between
reusable code and code that launches a particular task.

**Check:** the module can be imported from a fresh process; a changed module is
reloaded deliberately; the separate script's exit code and output are inspected.

**Ask:** “Which code is the toolbox, and which code chooses what job to do?”

## Later regions

Use [the Grand Journey adult guide](grand_journey_guide.md) for Passport Gates,
session pacing, the Engineering Bridge, World Tour and Project Studio. Those
regions are assessed through behaviour, evidence and explanation rather than
source-text matching.""",
)

replace(
    "SPEC.md",
    """`notebooks/master/` contains the clean source notebooks. Before making substantial changes, the learner should save a copy in `notebooks/my_work/` (or save a copy in Google Drive when using Colab). The master notebooks are the validation target; work copies are intentionally excluded from source control and automated validation.""",
    """`notebooks/master/`, `notebooks/expeditions/`,
`notebooks/engineering_bridge/`, `notebooks/world_tour/`, and
`notebooks/project_studio/` contain clean source notebooks. Before making
substantial changes, the learner should save a copy in `notebooks/my_work/` (or
save a copy in Google Drive when using Colab). Clean-source notebooks are the
validation target; work copies are intentionally excluded from source control
and automated validation.""",
)

print("Updated curriculum documentation.")
