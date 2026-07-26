"""Add arc-specific beginner explanations to every AI Universe notebook."""

from pathlib import Path

import nbformat


ROOT = Path(__file__).resolve().parent.parent
ARC = {
    "representation": """A representation is a deliberate translation, not the
    object itself. A pixel array is not a picture to the computer; token counts
    are not a sentence; a feature vector is not a creature or planet. The
    translation keeps selected distinctions and discards others. That makes
    calculation possible, but it also places a boundary around what the system
    can notice. Ask who chose the features, units, scale, token rules or labels.
    Two inputs being close under one representation means only that the chosen
    calculation finds them close. It does not prove they share meaning.""",
    "learning": """Learning here means adjusting a rule from examples. The
    training set supplies evidence; the objective tells the algorithm which
    errors count; the model family limits which patterns can be expressed.
    Evaluation must use examples not used to fit the rule. A score without a
    baseline, data description and error inspection is difficult to interpret.
    High average performance can also hide a dangerous boundary case or poor
    outcome for a small group. The model produces a prediction, not a reason to
    surrender the human decision.""",
    "generative": """A generative system continues patterns in a representation.
    Fluency is evidence that the continuation resembles its data and mechanism;
    it is not evidence of truth, experience or intention. Retrieval is a
    different operation: it selects stored passages and can preserve source
    identity. Combining retrieval with generation can improve grounding, but a
    retrieved passage may still be irrelevant, outdated or misunderstood.
    Evaluation therefore needs supported questions, unsupported questions,
    adversarial wording and checks that citations really support each claim.""",
    "engineering": """AI engineering surrounds a model with boundaries and
    evidence. Data versions, code versions, parameters and metrics make an
    experiment reproducible. Input validation, permissions and budgets limit
    what the system can do. Evaluation sets and red-team cases test promised and
    forbidden behaviour. Monitoring looks for drift, failures and unexpected
    use after release. A named human remains responsible for deployment,
    overrides, incident response and claims. None of these controls makes a
    system automatically safe; together they make risks more visible and
    recoverable.""",
}


for path in sorted((ROOT / "notebooks" / "ai_universe").glob("*.ipynb")):
    notebook = nbformat.read(path, as_version=4)
    if any("## Deep-space mental model" in cell.source for cell in notebook.cells):
        continue
    title = notebook.metadata["title"]
    arc = notebook.metadata["ai_universe_arc"]
    cells = [
        nbformat.v4.new_markdown_cell(
            f"""## Deep-space mental model

{ARC[arc]}

For **{title}**, point to the exact line where a human choice enters the system.
Then point to the line that produces evidence. If those are the same line, slow
down and separate configuration from observation."""
        ),
        nbformat.v4.new_markdown_cell(
            """## Misconception detector

Complete these sentences before the larger build:

- “The system can observe …”
- “It cannot observe …”
- “Its output changes when …”
- “A good-looking result would still fail if …”
- “A human must decide …”

Avoid saying the system *knows*, *wants* or *understands* unless you have defined
an observable test for that word. In this lab, describe the mechanism in
ordinary verbs such as counts, compares, fits, ranks, retrieves, samples,
validates or refuses."""
        ),
        nbformat.v4.new_markdown_cell(
            f"""## Design the evidence before admiring the output

For **{title}**, create a tiny evaluation table with at least four rows:

1. an ordinary case expected to work;
2. a boundary value;
3. an input unlike the examples;
4. a case the system should refuse or mark uncertain.

Write the expected behaviour before running. Compare with the simplest sensible
baseline, not with perfection. Inspect individual mistakes as well as an
average. Record the seed, data source, transformation choices and metric so a
future experiment can explain why its result differs. If you change several
things together, start a new named experiment rather than silently replacing
the evidence."""
        ),
    ]
    notebook.cells[4:4] = cells
    nbformat.write(notebook, path)

print("Deepened all AI Universe notebooks.")
