# Python Lab: Course and Notebook Specification

## 1. Purpose

Python Lab is a series of at least 20 standalone Jupyter notebooks that teach
Python through creative experiments and small projects.

The primary learner is a gifted, inquisitive eight-year-old who:

- enjoys discovering systems and following an interesting idea deeply;
- has previously become particularly interested in ciphers;
- has discovered Streamlit;
- has begun using `if`/`else` statements; and
- still needs explicit support with indentation and other syntax conventions.

The material must respect the learner's capacity for sophisticated ideas while
accounting for the practical difficulty of typing, punctuation, indentation,
and interpreting errors.

## 2. Goals

By completing and revisiting the notebooks, the learner should become able to:

1. Read and alter short Python programs confidently.
2. Use variables, expressions, strings, conditions, loops, functions, lists,
   and dictionaries.
3. Recognise indentation as part of Python's meaning.
4. Read common error messages and debug methodically.
5. Break a larger idea into smaller operations and functions.
6. Use Python to investigate text, images, sound, data, probability, and
   simulations.
7. Ask computational questions, design experiments, and interpret results.
8. Combine earlier ideas into original projects.
9. Develop accurate mental models rather than merely memorising syntax.
10. Experience programming as a creative medium.

The course is not intended to maximise the number of language features covered
or to prepare the learner for a formal examination.

## 3. Learning philosophy

### 3.1 Interesting first

Each notebook must produce an intriguing result near the beginning. Explanation
can follow experience. A learner should not have to complete a long sequence of
definitions before seeing why an idea matters.

### 3.2 High ceiling, low floor

The first activity in a notebook should be approachable with limited typing.
Optional investigations should permit substantially deeper reasoning. Advanced
ideas may be introduced when they can be made concrete; they do not need to be
withheld merely because they are normally taught later.

### 3.3 Cells are meaningful boundaries

Notebook cells are part of the teaching design, not just containers for a
linear document. A cell can hold one experiment, question, explanation, test,
or small construction. The learner may stop, branch, revisit, or change an
earlier experiment without treating the notebook as a page to be read straight
through.

### 3.4 Modification before construction

Early activities should favour changing short, working examples. Blank-page
construction should increase gradually. Large blocks of code must not be used
as copying exercises.

### 3.5 Prediction and evidence

The learner should regularly be asked to predict what code will do before
running it, and then compare the result with the prediction. Questions should
often accept more than one useful answer.

### 3.6 Errors are information

Errors should be deliberately encountered in safe, understandable examples.
The course must teach a repeatable debugging process:

1. Read the final line of the error.
2. Find the named line or cell.
3. Inspect nearby spelling, punctuation, values, and indentation.
4. Change one thing.
5. Run the cell again and observe the new evidence.

### 3.7 Intelligent, not childish

The learner-facing voice should be warm, concise, curious, and occasionally
playful. It must avoid baby talk, excessive exclamation marks, contrived praise,
and school-test language.

## 4. Delivery requirements

### 4.1 Standalone notebooks

Every notebook must:

- include its own imports and setup;
- explain any required prior Python ideas briefly or link them to an optional
  recap inside the notebook;
- include all small data needed for its central activities;
- be usable without completing earlier notebooks;
- avoid importing code from another course notebook;
- survive a fresh-kernel, top-to-bottom execution; and
- distinguish required activities from optional extensions.

Numbering provides a recommended progression, not a hard dependency chain.

### 4.2 Local and Colab operation

Every core notebook must run in:

- the repository's `uv`-managed Jupyter environment; and
- a normal Google Colab session.

The orientation notebook `00_before_you_begin_using_jupyterlab.ipynb` must
explain these as two distinct environments. It should teach local JupyterLab
controls and clean shutdown separately from Colab's browser controls, Drive
saving, temporary runtime, and disconnect workflow.

Core exercises must not depend on:

- a specific operating system;
- API keys or accounts;
- a live network service;
- GUI-only libraries such as Turtle or Pygame;
- absolute local paths; or
- fonts and system applications that may not exist in Colab.

If a third-party dependency might be absent in Colab, a quiet setup cell may
detect and install only the missing package. The cell must not reinstall
packages unnecessarily.

### 4.3 Offline-first content

The central lesson must work without internet access after the environment has
been installed. Any network-based exploration must be clearly optional and
must provide a local fallback.


### 4.5 Learner work-copy workflow

`notebooks/master/`, `notebooks/expeditions/`,
`notebooks/engineering_bridge/`, `notebooks/world_tour/`, and
`notebooks/project_studio/`, and `notebooks/ai_universe/` contain clean source notebooks. Before making
substantial changes, the learner should save a copy in `notebooks/my_work/` (or
save a copy in Google Drive when using Colab). Clean-source notebooks are the
validation target; work copies are intentionally excluded from source control
and automated validation.

The orientation notebook `00_before_you_begin_using_jupyterlab.ipynb` must
teach the two environments before the first core lesson. The companion
`00_start_here_save_and_choose_your_route.ipynb` teaches the work-copy workflow,
route choices, and returning to a notebook later. Every early notebook should make it clear that the learner may pause, branch into a different notebook, and return later. Each notebook should include at least one optional **side door**, such as a small playful experiment, a related notebook, or a choice of build direction.

### 4.4 Reproducibility

Random examples should use an explicit seed when a predictable result is
important to the explanation. Activities about randomness may allow changing
or removing the seed after the initial experiment.

## 5. Notebook structure

Most notebooks should use the following rhythm, adapted when the subject calls
for something different:

1. **Title and mission** — a concrete question, mystery, or creation.
2. **Make something happen** — a small runnable example.
3. **Notice and predict** — focused questions about its behaviour.
4. **New Python power** — a compact explanation of the main programming idea.
5. **Experiments** — several changes with visible consequences.
6. **Puzzle or bug** — code to predict, complete, or repair.
7. **Build** — a small personal creation combining the lesson's ideas.
8. **Extra example** — a second worked context that makes the concept transfer.
9. **Fast-track extensions** — several optional directions for a quick learner,
   explicitly presented as choices rather than a checklist.
10. **What you discovered** — a short conceptual recap.

Hints must be available close to the task without immediately revealing the
answer. Reference solutions may use collapsible sections where they render
reliably, or clearly separated cells placed after the challenge.

## 6. Authoring conventions

### 6.1 Scope and duration

- Target duration: 30–60 minutes for the core path.
- Extensions may support several additional sessions.
- Introduce one principal Python concept per notebook.
- Previously seen concepts may be combined and reinforced.
- Prefer many short cells to a few large cells.
- Keep learner-written code small enough to retype without undue frustration.
- Include at least two worked examples in meaningfully different contexts.
- Make advanced extensions optional, varied, and suitable for selective exploration.

### 6.2 Markdown

- Use short paragraphs and descriptive headings.
- Put instructions immediately before the relevant code cell.
- Explain unfamiliar mathematical notation in plain language.
- Use tables only when they clarify a real comparison.
- Do not require the learner to read long prose before acting.

### 6.3 Code

- Use clear variable and function names.
- Prefer readable code over clever compression.
- Avoid unexplained abstractions and premature object-oriented design.
- Keep line lengths reasonable for notebook display.
- Use comments to explain intent, not to narrate every token.
- Avoid hidden mutable state and dependence on execution order.
- Give placeholders explicit markers such as `# YOUR CODE HERE`.
- Do not leave the notebook in a deliberately broken state after normal
  top-to-bottom execution.

Intentional error demonstrations should catch and display the error, or place
the broken code in a non-executing example, unless the learner is explicitly
instructed to run and then repair a cell.

### 6.4 Indentation support

Indentation must be taught explicitly in the early course and reinforced
visually. Early indented examples should:

- keep nesting shallow;
- use short blocks;
- call attention to the colon and the matching indented lines;
- show how indentation changes program meaning; and
- include repair exercises with one error at a time.

### 6.5 Self-checks

Exercises should offer quick feedback where practical. Checks may use simple
assertions or friendly helper code, but must:

- report what kind of result was expected;
- avoid exposing an entire answer unnecessarily;
- allow legitimate creative variation; and
- never require a remote grading service.

## 7. Proposed curriculum

The working curriculum contains 27 core lesson notebooks, plus the JupyterLab
and Colab orientation and the Start Here route notebook. Titles may change during
writing,
but the conceptual coverage should remain recognisable.

| No. | Working title | Principal ideas | Creation or investigation |
|---:|---|---|---|
| 01 | Welcome to the Python Laboratory | Cells, output, editing, state | First experiments and safe breakage |
| 02 | The Talking Calculator | Numbers, variables, expressions, f-strings | A personalised calculator |
| 03 | Words Are Data | Strings, indexes, slices, methods | Text transformations |
| 04 | Choose Your Own Path | Booleans, `if`/`elif`/`else` | A tiny branching adventure |
| 05 | Bug Detective | Indentation, syntax errors, tracebacks | Diagnose and repair broken code |
| 06 | Loops and Impossible Patience | `for`, `range`, accumulation, nesting | Repeated patterns and experiments |
| 07 | Invent Your Own Commands | Functions, parameters, return values | A reusable command toolkit |
| 08 | The Explorer's Backpack | Lists, indexing, mutation, iteration | An inventory system |
| 09 | Decoder Rings and Dictionaries | Dictionaries, mappings, lookup | A substitution decoder ring |
| 10 | Randomness, Dice, and Unfair Games | `random`, trials, counts | Test a game for fairness |
| 11 | Caesar's Secret Messages | Character mapping, modular arithmetic | Caesar encoder and decoder |
| 12 | Crack the Cipher | Frequency analysis, scoring, brute force | Recover an unknown shift |
| 13 | The Vigenere Machine | Repeating keys, composition, functions | A polyalphabetic cipher machine |
| 14 | How Computers Store Secrets | Binary, Unicode, bytes, XOR | Encode and inspect digital messages |
| 15 | Build a Codebreaker Game | Integration of strings, loops, conditions | A playable codebreaking game |
| 16 | Pixel Art with Numbers | Grids, nested lists, coordinates | Original pixel art |
| 17 | Inside a Digital Image | Pillow, RGB values, pixel operations | Filters or hidden-image messages |
| 18 | Make Some Noise | NumPy arrays, waves, frequency | Generate a playable sound |
| 19 | Data Detective | pandas, filtering, sorting, questions | Investigate a small local dataset |
| 20 | Pictures That Explain Numbers | Matplotlib, visual encodings | Build and critique charts |
| 21 | The Probability Laboratory | Simulation, repeated trials, estimation | Monte Carlo investigations |
| 22 | Fractals and Recursive Thinking | Self-similarity, careful recursion | Draw or generate a fractal |
| 23 | Build a Maze Explorer | Grids, state, legal moves, search | Navigate or solve a maze |
| 24 | Conway's Game of Life | Neighbours, rules, simulation, emergence | Run and alter a cellular automaton |
| 25 | Teach a Computer to Guess | Features, labels, train/test thinking | A small classifier experiment |
| 26 | Invent Your Own Python Project | Planning, decomposition, iteration | An open-ended capstone |
| 27 | Python Toolboxes and Scripts | Imports, modules, packages, libraries, script execution | Build and call a reusable `.py` toolbox |

### 7.1 Progression

Notebooks 01–09 form the foundations. Notebooks 10–15 consolidate those ideas
through randomness and cryptography. Notebooks 16–21 broaden the kinds of media
and evidence Python can manipulate. Notebooks 22–25 introduce deeper
computational ideas. Notebook 26 supports independent creation, while notebook
27 bridges notebooks to reusable Python modules and separate scripts.

Cipher material is deliberately spread across several notebooks rather than
confined to one lesson. This provides an early motivating thread and later
opportunities to revisit strings, dictionaries, modular arithmetic, functions,
search, and data analysis.

### 7.2 Python Expeditions: second series

The second clean-source series lives in `notebooks/expeditions/`. Its 30
notebooks are approximately twice the instructional size of the Foundations
lessons. Every Expedition contains at least 30 cells, 1,000 learner-facing
markdown words, eight runnable code cells, three initial worked examples, a
substantial build, and a **Second base camp**. The second camp adds two further
investigations, a safely runnable debugging demonstration, a transfer checkpoint
in a different context, larger project forks, optional fast-track extensions,
a recap, and explicit bridges back to earlier knowledge. The sequence is a map,
not a prerequisite chain; the additional depth is a menu rather than required
linear work.

| No. | Working title | Principal ideas |
|---:|---|---|
| 01 | Remix the Basics | Reconnect variables, rules, functions, and collections |
| 02 | Functions Under the Microscope | Scope, defaults, return values, decomposition |
| 03 | Shortcuts with Comprehensions | Transforming and filtering collections |
| 04 | Tuples, Sets, and Unique Things | Immutable records, membership, uniqueness |
| 05 | Pattern Hunting with Regular Expressions | Text patterns and captures |
| 06 | Files, Folders, and Paths | Portable and temporary file workflows |
| 07 | CSV Data Lab | CSV, pandas, filtering, summaries |
| 08 | JSON and Nested Data | Nested records and normalisation |
| 09 | Defensive Programming | Validation and exceptions |
| 10 | Widget Control Room | Sliders, buttons, output, events |
| 11 | Interactive Cipher Console | Cipher functions and widget interfaces |
| 12 | Interactive Plot Lab | Reactive charts and honest axes |
| 13 | Internet Data: Your First Request | HTTP, JSON, timeout, fallback |
| 14 | Weather Data from the Internet | Parallel lists, dates, derived measures |
| 15 | World Bank Data Explorer | Public statistics and comparisons |
| 16 | Earthquake Data Investigator | GeoJSON, time, spatial fields |
| 17 | Clean Messy Data | Profiling, conversion, duplicates, quality flags |
| 18 | GroupBy, Pivot, and Better Questions | Aggregation and pivot tables |
| 19 | Joining Data Tables | Keys, joins, unmatched records |
| 20 | Time Series and Rolling Averages | Differences, smoothing, interactive windows |
| 21 | Distributions, Outliers, and Boxplots | Shape, spread, centre, outlier rules |
| 22 | Correlation Is Not Causation | Linear association, noise, confounding |
| 23 | Simulation and Uncertainty | Repeated trials and sampling variation |
| 24 | Search, Sort, and Efficiency | Algorithm tracing and work growth |
| 25 | Recursion, Memoization, and Dynamic Thinking | Base cases and cached subproblems |
| 26 | Objects, Creatures, and Classes | State, methods, inheritance, composition |
| 27 | Testing and Trustworthy Code | Boundaries, errors, reusable checks |
| 28 | From Notebook to Small App | Widget prototype and Streamlit source |
| 29 | Machine Learning: Train, Test, Check | Baselines, held-out data, mistakes |
| 30 | Internet Data Dashboard Capstone | Acquisition, validation, analytics, widgets |

Internet notebooks must use public, keyless sources; set short timeouts; catch
connection, HTTP, and decoding failures; include meaningful embedded fallback
data; identify whether output is live or fallback; and link to official source
documentation. They must not assert exact live values.

Widget notebooks must keep the computational logic in ordinary functions, use
`ipywidgets`, enable Colab's custom widget manager when Colab is detected, and
remain useful if the learner reads or reruns non-widget cells independently.

Data work must progress beyond chart-making to include data quality, tidy
structures, aggregation, joins, time series, distributions, uncertainty, and
careful interpretation. Charts require titles, units, and a statement of what
they do not prove when that limitation matters.
### 7.3 Python World Tour: third series

The third clean-source series lives in `notebooks/world_tour/`. Its 30 stops
connect creative Python projects to specification-driven development,
test-driven development, Git and GitHub, packaging, APIs, Docker and cloud
architecture, reliability, security, game development, clearly labelled AI,
and release evidence. Every stop contains at least 50 cells, 1,700
learner-facing markdown words, 17 runnable code cells, explicit acceptance
criteria, a Red → Green → Improve checkpoint, a production checkpoint, and
project forks. The notebooks remain standalone and non-linear.

The core path performs no remote repository mutation, container build, cloud
deployment, or credential use. Git work occurs in temporary local repositories;
GitHub, Docker, Compose, CI/CD, and cloud artefacts are inspected or generated
locally. AI labs must identify their task, encoded knowledge or training data,
objective, evaluation, likely failures or bias, human review, and prohibited
claims. The complete route and quality contract are in `WORLD_TOUR_SPEC.md`.

## 8. Environment specification

The local project will be managed by `uv`. The initial environment should
include:

- JupyterLab and `ipykernel`;
- NumPy;
- pandas;
- Matplotlib;
- Pillow;
- ipywidgets;
- Plotly;
- Streamlit;
- SymPy;
- scikit-learn;
- Requests;
- FastAPI and HTTPX for local service-contract exercises;
- PyYAML for inspecting generated CI and Compose files;
- `nbformat` and `nbclient` for validation; and
- Ruff and pytest for project maintenance.

The supported Python range should favour current releases while remaining
compatible with the versions normally available in Colab. The exact range will
be fixed when `pyproject.toml` is created and tested.

The standard local commands will be:

```powershell
uv sync
uv run jupyter lab
```

Dependencies should remain purposeful. A library should not be added merely to
make the environment appear comprehensive. `uv.lock` is authoritative;
`requirements.txt` is a pinned pip-compatible export generated with
`uv export --locked --format requirements-txt --no-hashes --output-file
requirements.txt`. The export includes the development group because course
notebooks and repository checks use pytest and Ruff.

## 9. Repository specification

```text
teach_python/
├── README.md
├── SPEC.md
├── pyproject.toml
├── uv.lock
├── requirements.txt  # generated pinned pip export from uv.lock
├── .python-version
├── notebooks/
│   ├── master/
│   │   ├── 00_before_you_begin_using_jupyterlab.ipynb
│   │   ├── 00_start_here_save_and_choose_your_route.ipynb
│   │   └── 01_… through 27_…
│   ├── expeditions/
│   │   └── 01_… through 30_…
│   ├── world_tour/
│   │   └── 01_… through 30_…
│   ├── my_work/
│   └── worked_examples/
├── assets/
│   ├── data/
│   └── images/
├── scripts/
│   └── validate_notebooks.py
└── teacher_notes/
    └── notebook_guide.md
```

Notebook filenames must begin with a two-digit recommended sequence number and
use lowercase snake case. Assets must have clear licences or be created for the
project. Their origin and licence should be recorded when applicable.

## 10. Teacher notes

A separate guide should eventually provide, for each notebook:

- the main programming and wider conceptual ideas;
- likely sticking points;
- useful questions an adult can ask without giving away the answer;
- approximate core duration;
- preparation or asset notes;
- optional connections to other notebooks; and
- solutions or explanation of less obvious challenges.

The learner must not need the teacher guide for ordinary progress.

## 11. Validation and quality assurance

Before a notebook is considered complete, it must:

1. Parse as a valid `.ipynb` file.
2. Execute from a fresh kernel from first cell to last without unintended
   errors.
3. Work in the locked local environment.
4. Be checked for Colab-compatible paths and dependencies.
5. Avoid reliance on outputs or variables left by a previous run.
6. Have all exercises, hints, and reference answers reviewed for consistency.
7. Have code formatted and linted where notebook tooling permits.
8. Keep embedded output small enough for practical source control.
9. Be manually reviewed for learner-facing tone and typing load.
10. Be tried by a human learner or adult proxy when practical.

The validation script should use `nbformat` and `nbclient` to execute notebooks
in a clean context. Expensive visual or interactive cells may receive explicit,
documented handling, but broad skipping of notebook execution is not acceptable.

## 12. Definition of done

The first complete release requires:

- a reproducible `uv` environment and lock file;
- all six clean-source regions: 29 Foundations, 30 Expeditions, seven Engineering Bridge, 30 World Tour, six Project Studio, and 30 AI Universe notebooks;
- successful automated clean-kernel execution of every core notebook;
- verified Colab operation for representative notebooks from each course phase;
- all required local assets included and documented;
- a concise teacher guide;
- clear local and Colab launch instructions; and
- no required network services, accounts, or API keys.

## 13. Initial implementation sequence

The next development stage should be:

1. Create and lock the `uv` environment.
2. Add the directory structure and notebook validation script.
3. Develop a polished reusable notebook pattern.
4. Write notebooks 01–06 as the first module.
5. Execute, inspect, and revise that module for pacing, voice, and difficulty.
6. Use the revised pattern to build the remaining notebooks in phases.

This staged approach allows the real learner experience to influence the rest
of the series before all notebooks are committed to the same pattern.

