# Worked examples: Foundations and Expeditions

This directory deliberately stops after the first two learning regions:

- `master/` contains one aligned worked companion for each Foundations notebook;
- `expeditions/` contains one aligned worked companion for each Expedition.

World Tour, Project Studio and AI Universe do not have worked-example copies.
By those stages the learner is expected to use specifications, tests, evidence,
documentation and code-reading skills rather than look for a model notebook.

Each companion is a copy of the current clean source with a final **Worked
pathway — one possible solution** section. It is a reference to predict, run,
alter and question—not an answer key. Different variable names, decompositions,
data and creative choices can be equally good.

Before using one, save the clean source or your own work copy. When a source
notebook changes, rebuild these companions with:

```powershell
uv run python scripts/build_worked_examples.py
```

The companions are fresh-kernel runnable and retain the source notebook's
Colab-safe design. They are excluded from the clean-source course count and are
there to provide a temporary handrail, not a route the learner must complete.
