# Python World Tour

This is the third Python Lab series: 30 substantial, standalone notebook stops that travel from a playful idea to evidence for a release candidate. The places provide flavour and memorable associations, not claims that one city “owns” a technology. You can visit in number order, follow one of the routes below, or leave a notebook halfway through and explore somewhere else.

Each stop includes a travel specification, acceptance criteria, several worked investigations, a **Red → Green → Improve** checkpoint, a build, a production checkpoint, and project forks. Every notebook has at least 50 cells, 1,700 learner-facing words, and 17 executable code cells. Substantial labs separate “prepare the tool” from “run and investigate” so there are frequent stopping points and values to remix. Every notebook is designed to run from a fresh kernel both in the local `uv` environment and in Google Colab.

## Protect your unfinished inventions

These files are the clean originals. Before changing one substantially:

- In JupyterLab, use **File → Save Notebook As…** and save a renamed copy in `notebooks/my_work/`.
- In Google Colab, use **File → Save a copy in Drive**.

A name such as `20_montreal_grid_game_my_maze.ipynb` makes it easy to find again. You do not need to finish a notebook before trying another one.

## Choose a route

The recommended child-facing order is the interleaved World Tour spiral in the
[Grand Journey](../../CURRICULUM_MAP.md). It brings games and AI forward between
engineering stops. The numbered order remains a coherent reference route, and
the specialist routes below are useful when a theme becomes irresistible.

- **Builder route:** 01 → 02 → 03 → 09 → 10 → 12 → 28 → 30
- **Testing route:** 01 → 03 → 04 → 12 → 17 → 27 → 29 → 30
- **Git and release route:** 05 → 06 → 07 → 08 → 28 → 29 → 30
- **Containers and cloud route:** 09 → 13 → 14 → 15 → 16 → 17 → 29 → 30
- **Game-maker route:** 02 → 03 → 19 → 20 → 24 → 27 → 30
- **Clearly labelled AI route:** 21 → 22 → 23 → 24 → 25 → 26 → 27 → 30
- **Trust and safety route:** 10 → 17 → 18 → 22 → 26 → 27 → 28 → 30

The numbered order is still a useful complete journey. Stops 01–08 establish specification-driven and test-driven habits; 09–18 make programs easier to package, observe, deploy, and operate; 19–20 develop games; 21–27 investigate several genuinely different meanings of AI; and 28–30 assemble release evidence.

## The 30 stops

| Stop | Place and notebook | Main expedition |
|---:|---|---|
| 01 | Lisbon — Specifications Before Code | Turn a treasure-machine idea into a small, testable contract |
| 02 | Madrid — Acceptance Criteria | Replace vague wishes with examples and boundaries |
| 03 | Paris — Red, Green, Improve | Use a failing check to guide the smallest useful change |
| 04 | Brussels — pytest and Fixtures | Organise repeatable tests and shared test data |
| 05 | Amsterdam — Git Snapshots | Build a safe temporary repository and inspect its history |
| 06 | Copenhagen — Branches and Review | Compare changes, review risk, and merge thoughtfully |
| 07 | Stockholm — GitHub Collaboration | Model issues, pull requests, review, and repository choices |
| 08 | Helsinki — GitHub Actions | Read and generate a small CI workflow without publishing it |
| 09 | Berlin — Packages and CLI | Separate reusable logic from a command-line boundary |
| 10 | Zürich — Configuration, Logging, Errors | Keep settings out of logic and leave useful evidence |
| 11 | Vienna — Data Models and Migrations | Evolve saved records without silently breaking old data |
| 12 | Prague — API Contracts | Validate a tiny web-service boundary and its responses |
| 13 | Rome — Docker Images and Dockerfiles | Treat a container recipe as inspectable production evidence |
| 14 | Athens — Compose and Health | Describe cooperating services and meaningful health checks |
| 15 | Dublin — Cloud Events | Write one small event handler with retries and duplicates in mind |
| 16 | London — Multi-cloud Architecture | Separate portable application logic from provider adapters |
| 17 | Reykjavík — Reliability Patterns | Explore timeouts, retries, backoff, idempotency, and failure budgets |
| 18 | Oslo — Security and Secrets | Validate inputs, minimise data, and avoid putting secrets in code |
| 19 | Toronto — Turn-based Game | Build deterministic state, actions, replay, and balance evidence |
| 20 | Montréal — Grid Game | Separate map, movement, update, render, opponent, and tests |
| 21 | New York — **AI LAB: Classification** | Train and evaluate a tiny classifier against a baseline |
| 22 | Boston — **AI LAB: Features and Fairness** | Measure threshold trade-offs and inspect group outcomes carefully |
| 23 | Chicago — **AI LAB: Recommendation** | Rank by similarity while explaining choices and preserving variety |
| 24 | Austin — **AI LAB: Search and Pathfinding** | Compare transparent graph-search strategies for a game hint |
| 25 | Seattle — **AI LAB: Generated Postcards** | Generate bounded text from an original tiny corpus and record provenance |
| 26 | Vancouver — **AI LAB: Production ML Pipeline** | Connect schema, features, training, evaluation, drift, and manifests |
| 27 | Sydney — **AI LAB: Tested Prediction Service** | Put a model behind a validated, observable, tested service contract |
| 28 | Melbourne — Release Candidates | Assemble versions, integration evidence, hashes, risks, and rollback |
| 29 | Wellington — CI/CD and Rollback | Model build, test, canary, promotion, and automatic stopping decisions |
| 30 | San Francisco — **AI LAB: Production Game Capstone** | Integrate a tested game, transparent AI hint, service, CI, Docker, risk, and release evidence |

## Important boundaries

The core route does not require accounts, credentials, paid services, a Docker daemon, or a cloud deployment. Git exercises use temporary local repositories. GitHub workflows, Dockerfiles, Compose files, and cloud-shaped handlers are generated or inspected locally; commands that would publish or deploy are shown as text only. An adult should review repository visibility, billing, credentials, and any real deployment before those steps happen.

AI stops are visibly labelled. Each one states the task, the knowledge or data encoded, the objective, evaluation evidence, likely failures or bias, human review, and claims the system must never make. “AI” is not used as a magic word: search, classification, recommendation, text generation, and machine-learning services have different mechanisms and different risks.

For the full quality rules and curriculum rationale, see [`WORLD_TOUR_SPEC.md`](../../WORLD_TOUR_SPEC.md).