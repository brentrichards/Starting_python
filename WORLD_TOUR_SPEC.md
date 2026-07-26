# Python World Tour: Series Specification

## 1. Purpose

Python World Tour is the third Python Lab series. It contains 30 substantial,
standalone Jupyter notebooks that move from exploratory programming toward
repeatable, reviewable, production-minded software.

The learner remains a gifted, creative young programmer. The material therefore
uses real engineering ideas without assuming professional typing speed,
command-line confidence, paid accounts, or the patience to complete one long
linear route.

The tour uses cities and countries across Europe, North America, Australia, and
New Zealand as imaginative settings. Locations provide project atmosphere and
memorable associations; they must not be reduced to stereotypes or presented as
complete cultural lessons.

## 2. Non-negotiable design rules

Every World Tour notebook must:

- work from a fresh kernel in the local `uv` environment;
- remain usable as a standalone notebook in Google Colab;
- contain at least 50 cells, 1,700 learner-facing markdown words, and 17
  runnable code cells;
- define a small specification before implementation;
- include acceptance criteria or other observable success conditions;
- include a test-first checkpoint showing red, green, and improve/refactor;
- contain at least one safely runnable debugging investigation;
- include a production checkpoint covering at least two non-functional
  concerns;
- include multiple optional project forks;
- avoid requiring a GitHub account, Docker daemon, cloud account, API key, or
  payment method for its core path;
- clearly separate commands that are displayed from commands that are actually
  executed; and
- finish with evidence, limitations, and a useful next connection.

The sequence is recommended rather than compulsory. A learner may visit one
city, stop halfway, save a copy, and fly to another theme.

## 3. Specification-driven development

Specification-driven development is a recurring workflow, not a single
definition lesson.

Every notebook begins with a compact **Travel specification** containing:

1. the user or system need;
2. observable acceptance criteria;
3. explicit non-goals;
4. important constraints; and
5. at least one production quality.

Specifications describe behaviour rather than preferred implementation.
Examples, tests, interfaces, Dockerfiles, workflows, and deployment plans must
be traceable back to those requirements.

When a specification changes, the notebook should identify which tests and
implementation decisions must change. Ambiguity should be exposed through
examples rather than hidden by confident code.

## 4. Test-driven development

Test-driven development uses the repeated loop:

1. **Red** — write a focused test or executable check for one missing behaviour.
2. **Green** — write the smallest clear implementation that passes it.
3. **Improve** — simplify names or structure while keeping the test green.

Notebook demonstrations must remain executable top-to-bottom. A red test should
therefore be demonstrated by catching and displaying its expected
`AssertionError`, or by representing the failing test as non-executed source
text. No notebook may finish in a deliberately broken state.

Tests should include examples, boundaries, invalid inputs, and properties where
appropriate. Dedicated notebooks also cover pytest, fixtures, integration
testing, contract testing, and CI execution.

## 5. Production direction

“Production” does not mean pretending a notebook is already an Internet-scale
service. It means asking what a dependable user-facing system requires beyond a
working happy-path demo.

Recurring production concerns include:

- clear requirements and ownership;
- automated tests and static checks;
- packaging and reproducible dependencies;
- configuration and secret separation;
- structured logging and useful error handling;
- input validation and data contracts;
- health, readiness, metrics, and observability;
- security, privacy, fairness, and misuse analysis;
- versioning, release notes, rollback, and change review;
- performance, scalability, reliability, cost, and sustainability; and
- documentation for users and future maintainers.

Each notebook chooses a small, relevant subset. The final capstone combines the
concerns into a release candidate rather than claiming universal completeness.

## 6. Git, GitHub, Docker, and clouds

### Git and GitHub

Git notebooks may create temporary local repositories when Git is available.
They must configure identity only inside that temporary repository and never
alter the learner’s global Git configuration.

GitHub notebooks generate issues, pull-request descriptions, review checklists,
and GitHub Actions workflow files locally. Publishing, pushing, opening a real
pull request, or creating secrets is optional and requires the learner or adult
to choose and perform the account action.

### Docker

Docker notebooks explain images, containers, layers, build context, ports,
environment variables, non-root users, health checks, and Compose. They generate
and inspect Docker artefacts without requiring a daemon. Actual `docker build`
and `docker run` commands are displayed as optional local steps and are never
run automatically.

### Clouds

Cloud notebooks teach vendor-neutral concepts first: events, stateless
functions, managed services, regions, identity, configuration, observability,
retries, idempotency, budgets, and shared responsibility.

AWS, Azure, and Google Cloud are compared through official architecture
guidance. Core exercises invoke cloud-shaped Python handlers locally and do not
create resources. Any real deployment is optional, adult-supervised, and must
begin with budget limits and a cleanup plan.

## 7. AI labelling and responsible use

Every notebook that uses machine learning, search, recommendation, generated
text, or another AI technique must display a prominent heading beginning
**AI LAB —**.

Each AI lab must identify:

- the task and why it is considered AI here;
- training data or encoded knowledge;
- features, objective, or search rule;
- evaluation evidence;
- at least one likely failure or bias;
- whether a human should review the output; and
- what the system must never claim.

Rule-based automation must not be casually relabelled as AI. AI notebooks may
compare a learned model with a transparent baseline. They must avoid external
generative-AI APIs, accounts, private prompts, and unsupported claims of
understanding.

## 8. Basic game-development strand

The game-development stops use text, notebook display, widgets, and ordinary
Python so they remain Colab-compatible. They teach:

- game state;
- input, update, and render separation;
- deterministic rules and seeded randomness;
- turns and game loops;
- grid movement and collision;
- simple enemy or hint behaviour;
- saving and loading;
- balance simulations;
- tests for rules; and
- a path from notebook prototype to packaged release.

The notebooks avoid Pygame or other desktop-window dependencies in their core
paths.

## 9. Curriculum and tour route

| Stop | Location | Main engineering idea | Main creation |
|---:|---|---|---|
| 01 | Lisbon, Portugal | Specifications, goals, non-goals | Tram-route fare engine |
| 02 | Madrid, Spain | User stories, examples, acceptance criteria | Museum quest planner |
| 03 | Paris, France | TDD: red, green, improve | Café order calculator |
| 04 | Brussels, Belgium | pytest thinking, boundaries, fixtures | Chocolate parcel rules |
| 05 | Amsterdam, Netherlands | Git snapshots, diffs, history | Temporary travel-log repository |
| 06 | Copenhagen, Denmark | Branches, merge conflicts, review | Bicycle-route feature branches |
| 07 | Stockholm, Sweden | GitHub issues and pull requests | Collaboration pack |
| 08 | Helsinki, Finland | GitHub Actions and quality gates | CI workflow generator |
| 09 | Berlin, Germany | Packages, modules, CLI design | Transit command toolkit |
| 10 | Zürich, Switzerland | Configuration, logging, errors | Reliable clock service |
| 11 | Vienna, Austria | Data models, persistence, migrations | Concert booking store |
| 12 | Prague, Czechia | API and schema contracts | City clue service |
| 13 | Rome, Italy | Docker images and Dockerfiles | Container-ready clue API |
| 14 | Athens, Greece | Compose, health, configuration | Two-service local architecture |
| 15 | Dublin, Ireland | Cloud fundamentals and events | Vendor-neutral serverless handler |
| 16 | London, United Kingdom | AWS, Azure, Google Cloud comparison | Architecture decision record |
| 17 | Reykjavík, Iceland | Reliability, retries, idempotency | Weather-event processor |
| 18 | Oslo, Norway | Security, secrets, threat modelling | Safe configuration gate |
| 19 | Toronto, Canada | Game loops and state machines | Turn-based city explorer |
| 20 | Montréal, Canada | Grid games, collisions, balance | Notebook maze-chase game |
| 21 | New York, United States | **AI LAB:** classification | Landmark-category classifier |
| 22 | Boston, United States | **AI LAB:** features and evaluation | Message-priority model |
| 23 | Chicago, United States | **AI LAB:** recommendation | Transparent attraction recommender |
| 24 | Austin, United States | **AI LAB:** search and pathfinding | Route-search game agent |
| 25 | Seattle, United States | **AI LAB:** generated text | Markov postcard generator |
| 26 | Vancouver, Canada | Production data and model pipelines | Versioned inference bundle |
| 27 | Sydney, Australia | Service tests and observability | Tested prediction service |
| 28 | Melbourne, Australia | Integration tests and release candidates | Release evidence pack |
| 29 | Wellington, New Zealand | CI/CD, deployment, rollback | Multi-cloud release plan |
| 30 | San Francisco, United States | Capstone integration | Production-minded AI travel game |

## 10. Official documentation anchors

The notebooks should link near relevant activities to:

- GitHub issues, pull requests, and Actions workflow documentation;
- Docker’s Dockerfile and Compose documentation;
- AWS, Azure, and Google Cloud Well-Architected guidance;
- official Python serverless-function guidance where used; and
- a primary responsible-machine-learning learning resource.

Links provide optional current detail. The core notebook explanation and
exercises remain complete without Internet access.

## 11. Quality gates

The repository audit must verify:

- exactly 30 World Tour notebooks;
- series metadata and numbered filenames;
- minimum cell, word, and code-cell counts;
- Travel specification, acceptance criteria, TDD checkpoint, production
  checkpoint, and project forks in every notebook;
- explicit **AI LAB** labels in AI-focused stops 21–27 and 30, with no unlabelled AI claims;
- no absolute machine paths, required credentials, automatic cloud mutations,
  or automatically executed Docker commands; and
- clean-source notebooks contain no large saved outputs.

Every notebook must execute successfully from a fresh kernel. The final
validator covers all six clean-source regions and intentionally excludes
learner work copies.

