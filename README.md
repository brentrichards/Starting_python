# Python Lab

Python Lab is a collection of creative, self-contained Jupyter notebooks for a
gifted and inquisitive young learner.

The notebooks teach Python by investigating puzzles, making things, breaking
things safely, and asking interesting questions. They are designed to work both
locally and in Google Colab, so a learner can move between computers without
losing the structure of a lesson.

The intended learner has already encountered Streamlit and simple `if`/`else`
statements. No mastery of those ideas is assumed. In particular, indentation,
debugging, and reading error messages are taught explicitly rather than treated
as prerequisites.

## What makes this course different?

- Something interesting happens near the beginning of every notebook.
- Lessons are divided into small cells and do not need to feel like worksheets.
- The learner is frequently invited to predict, alter, investigate, and invent.
- Difficult ideas are explained concretely without being made artificially
  childish.
- Typing is kept manageable: learners modify useful code more often than they
  copy large programs.
- Mistakes and error messages are treated as evidence.
- Every notebook stands on its own, while the numbered sequence provides a
  recommended route.
- Optional challenges allow a short session to grow into a much larger project.
- Every notebook includes a second worked example and fast-track options that can
  be chosen selectively rather than completed as a list.

## One journey through six regions

The [Grand Journey map](CURRICULUM_MAP.md) provides the primary spiral route,
Passport Gates, trail colours, session sizes, prerequisites and portfolio
milestones. It deliberately alternates making, data, engineering, games and AI
so a learner does not have to grind one subject for many notebooks.

The **Foundations** series in `notebooks/master/` begins with notebooks,
variables, text, decisions, indentation,
loops, functions, and collections. It then uses those tools for subjects such
as:

- secret messages and classical ciphers;
- randomness, games, and probability;
- pixel art, images, sound, and data visualisation;
- binary data and how computers represent information;
- simulations, fractals, mazes, and Conway's Game of Life;
- a gentle first encounter with machine learning;
- an open-ended final project; and
- importing libraries, building a reusable `.py` module, and calling another script.

The **Python Expeditions** series in `notebooks/expeditions/` contains 30
longer investigations. It reconnects the foundations while adding:

- deeper functions, defensive programming, files, classes, testing, and algorithms;
- CSV, JSON, cleaning, joins, grouping, time series, distributions, and correlation;
- public Internet data from weather, statistics, creature, and earthquake APIs;
- embedded offline fallbacks for every live-data lesson;
- inline controls with `ipywidgets`; and
- a data-dashboard capstone.

Each Expedition now has two substantial halves. After the initial examples and
build, a **Second base camp** adds two further investigations, a safe debugging
case, a transfer checkpoint in a different context, and several larger project
forks. The 30 notebooks contain at least 30 cells, 1,000 learner-facing words,
and eight runnable code cells each.

The **Python World Tour** series in `notebooks/world_tour/` adds 30 substantial
stops connecting playful projects with professional engineering habits. Its
route includes specification-driven development, Red → Green → Improve test-driven
development, Git and GitHub collaboration, packages and APIs, Docker and cloud
architecture, reliability and security, two game projects, eight clearly labelled
AI labs, and a production-minded game capstone. Each stop now has 50+ cells,
1,700+ learner-facing words, and at least 17 executable code cells, with setup
and execution deliberately separated into short stopping points. Account,
credential, container, and cloud-deployment actions remain optional and
adult-reviewed; the core lessons run safely inside the notebook.

The **Engineering Bridge** in `notebooks/engineering_bridge/` adds seven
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
order.

See [SPEC.md](SPEC.md) for the complete course specification and
[WORLD_TOUR_SPEC.md](WORLD_TOUR_SPEC.md) for the third-series contract.

## Project status

The specifications, reproducible local `uv` environment, orientation material,
29 Foundations notebooks, 30 Python Expeditions, seven Engineering Bridge
notebooks, 30 Python World Tour notebooks, six Project Studio sessions and 30
Travelling the AI Universe labs are in place: 132 clean-source notebooks in total.

## Local setup

The repository uses [`uv`](https://docs.astral.sh/uv/) to provide a
reproducible Python environment. The usual workflow is:

```powershell
uv sync
uv run jupyter lab
```

`uv.lock` is the dependency source of truth. A fully pinned `requirements.txt`
is exported from that lock file for pip-based environments:

```powershell
python -m pip install -r requirements.txt
python -m jupyter lab
```

After changing dependencies in `pyproject.toml`, refresh the pip export with:

```powershell
uv export --locked --format requirements-txt --no-hashes --output-file requirements.txt
```

On Windows, double-click `OPEN_PYTHON_LAB.bat` in the project root for the same
one-click launch. Begin with `00_before_you_begin_using_jupyterlab.ipynb`: it
explains the local JupyterLab interface and, in a separate section, the Google
Colab interface and shutdown steps.

Individual notebooks are also usable in Google Colab. Notebook exercises do
not require API keys, private services, or a particular operating system.
Internet-data expeditions catch connection failures and continue with embedded
sample data.

## Keep your experiments safe

The notebooks in `notebooks/master/`, `notebooks/expeditions/`,
`notebooks/engineering_bridge/`, `notebooks/world_tour/`, and
`notebooks/project_studio/`, and `notebooks/ai_universe/` are the clean originals. Before changing a lesson
substantially, use **File → Save Notebook As…** in JupyterLab and save your copy
in `notebooks/my_work/`. In Google Colab, use **File → Save a copy in Drive**.

This is deliberately not a linear course: it is fine to leave a notebook half-finished, start a side quest in another one, and return later. The **00 Before You Begin Using JupyterLab** notebook explains the environment
first. The **00 Start Here** notebook then explains the course workflow and
suggests several routes. Both local JupyterLab and Google Colab are covered.

## Repository layout

The intended layout is:

```text
teach_python/
├── README.md
├── OPEN_PYTHON_LAB.bat  # one-click Windows JupyterLab launcher
├── SPEC.md
├── pyproject.toml
├── uv.lock             # reproducible uv lock
├── requirements.txt    # pinned pip export from uv.lock
├── .python-version
├── notebooks/
│   ├── master/       # clean Foundations originals
│   ├── expeditions/  # 30 longer clean-source investigations
│   ├── engineering_bridge/ # 7 missing engineering fundamentals
│   ├── world_tour/   # 30 engineering, games, AI, and production stops
│   ├── project_studio/ # 6 sessions growing one multi-file project
│   ├── ai_universe/  # 30 offline-first AI mechanism and engineering labs
│   ├── my_work/      # learner copies and experiments
│   └── worked_examples/ # aligned Foundations and Expeditions references
├── assets/
│   ├── data/
│   └── images/
├── scripts/
│   └── validate_notebooks.py
└── teacher_notes/
    ├── notebook_guide.md
    └── grand_journey_guide.md
```

## Audience notes

The learner-facing material should feel curious, direct, and intelligent. It
should avoid both classroom formality and exaggerated childlike language. An
adult may help when needed, but the notebooks should normally address the
learner and contain enough hints to recover from getting stuck.

