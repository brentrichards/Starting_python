"""Add topic-specific conceptual and transfer cells to the new series."""

from __future__ import annotations

from pathlib import Path

import nbformat


ROOT = Path(__file__).resolve().parent.parent

BRIDGE_DEPTH = {
    1: (
        "Programs live in contexts",
        """A file, a Python process, and a notebook cell are related but not the
        same thing. A file stores instructions. A process is one running instance
        of a program, with its own arguments, environment, current folder and exit
        result. A notebook kernel is a long-lived process that remembers values
        between cells. This explains why restarting a kernel loses variables but
        not saved files. It also explains why a script launched as a child cannot
        automatically see the notebook's variables. When a program behaves
        differently elsewhere, compare these contexts before blaming the code.""",
        """Design a message protocol between two tiny scripts. Decide what travels
        through arguments, standard input, a file, or standard output. Explain
        why you chose that channel and how the caller detects failure.""",
    ),
    2: (
        "State, control flow, and evidence",
        """A debugger helps answer two different questions. *Control flow* asks
        which line will run next and which function called this one. *State* asks
        what values exist at that moment. Many logic bugs are disagreements
        between those two: the program reached the expected line with an
        unexpected value, or held the expected value but took the wrong branch.
        Step slowly enough to find the first moment reality differs from your
        prediction. Later wrong values are often only echoes of that earlier
        divergence.""",
        """Choose a working function and predict three successive states before
        stepping or tracing it. If every prediction is correct, invent one
        boundary input likely to take a different route.""",
    ),
    3: (
        "Types describe a space of possible values",
        """A type hint is more than a label such as “number.” It narrows the
        possible values another programmer must consider. `int` still contains
        negatives and enormous values, so business rules such as urgency 1–5 need
        validation as well. `str | None` makes absence visible instead of hiding
        it behind an empty string. Good annotations reduce ambiguity at
        interfaces; good tests and validation then check the promises that types
        cannot express by themselves.""",
        """Annotate a function from an earlier notebook, then list one useful rule
        each of these could catch: an editor, a static type checker, a runtime
        validator, and a test.""",
    ),
    4: (
        "A database protects shared facts",
        """Python collections are excellent temporary working memory. A database
        adds a durable agreement about shape, identity and allowed changes.
        Constraints live beside the data, so they still apply when another
        script, notebook or future interface writes rows. SQL is declarative:
        you describe the result wanted rather than manually looping through every
        record. The database engine chooses an execution plan. This separation
        becomes valuable when the data grows or several parts of a program need
        the same facts.""",
        """Write one question in ordinary language, then express it as SELECT,
        FROM, WHERE, GROUP BY and ORDER BY pieces. Identify which pieces would
        still work if the table contained a million rows.""",
    ),
    5: (
        "Relationships are rules, not decorative arrows",
        """A foreign key says that one record is allowed to refer only to a real
        record in another table. This protects meaning during insert, update and
        delete operations. Joins then reconstruct a useful view without copying
        every explorer name into every assignment. Normalisation reduces
        contradictory copies, but too many tiny tables can make a design awkward.
        The useful question is which facts have their own identity and lifecycle,
        and which facts describe a relationship between them.""",
        """Invent a library, creature refuge, or game-tournament schema with one
        many-to-many relationship. Give each table a primary key and explain
        what a transaction must protect.""",
    ),
    6: (
        "Understanding precedes improvement",
        """Unfamiliar code contains decisions that may not be visible in its
        names. Inputs might be changed in place, callers may depend on odd output,
        or a strange branch may protect a forgotten edge case. Characterisation
        tests turn observations into a safety net while you investigate. A
        refactor changes structure without intentionally changing behaviour; a
        bug fix changes a specified behaviour. Mixing both in one large edit
        makes review and diagnosis much harder.""",
        """Take a function you wrote at least a week ago and pretend it belongs
        to a stranger. Write a map of inputs, outputs, mutation and exceptions
        before deciding whether any line should change.""",
    ),
    7: (
        "Accessibility is an engineering constraint",
        """Accessibility is not a final coat of paint. It affects information
        structure, wording, keyboard flow, timing, animation, colour, charts and
        error recovery. It also intersects with temporary situations: glare can
        make a screen hard to see, a broken mouse can require keyboard control,
        and a noisy room can make audio cues useless. Multiple ways to perceive
        and operate important actions make systems more resilient for everyone.""",
        """Choose one earlier widget, chart, CLI or game. Audit how a user learns
        the current state, performs the main action, notices failure and recovers.
        Redesign one weak point and state what evidence would test it.""",
    ),
}


def deepen_bridge(path: Path) -> None:
    notebook = nbformat.read(path, as_version=4)
    if any("## Deeper map" in cell.source for cell in notebook.cells):
        return
    number = int(path.stem[:2])
    heading, explanation, challenge = BRIDGE_DEPTH[number]
    insertion = [
        nbformat.v4.new_markdown_cell(
            f"""## Deeper map — {heading}

{explanation}

Before continuing, draw or describe one connection between this idea and a
notebook you already know. A cipher, chart, game, widget or data investigation
is a valid connection."""
        ),
        nbformat.v4.new_markdown_cell(
            f"""## Fast-learner transfer laboratory

{challenge}

This is deliberately open. A strong result states a prediction, produces
evidence, and names one limitation. It does not need to be large."""
        ),
    ]
    notebook.cells[-2:-2] = insertion
    nbformat.write(notebook, path)


STUDIO_CONTEXT = {
    1: ("Product thinking", "who the system helps, the decision it supports, and what harm a false claim could cause"),
    2: ("Domain thinking", "which rules remain true no matter whether the caller is a notebook, command line, web page or test"),
    3: ("Persistence thinking", "which facts require identity, constraints, transactions and a migration story"),
    4: ("Interaction thinking", "how a person discovers actions, understands state, repairs mistakes and operates without relying on colour"),
    5: ("Service thinking", "which contract is public, what evidence can be logged safely, and how automation stops a bad change"),
    6: ("Operational thinking", "what exactly is being released, which unknowns remain, and how people recover when evidence turns bad"),
}


def deepen_studio(path: Path) -> None:
    notebook = nbformat.read(path, as_version=4)
    if any("## Engineering lens" in cell.source for cell in notebook.cells):
        return
    number = int(path.stem[:2])
    lens, focus = STUDIO_CONTEXT[number]
    insertion = [
        nbformat.v4.new_markdown_cell(
            f"""## Engineering lens — {lens}

This session is not only about making a code cell run. Ask {focus}. Write the
answer before changing several files at once.

A sustained project creates a new kind of difficulty: yesterday's code becomes
today's existing system. Preserve working behaviour with tests, make one
coherent change, and leave the folder understandable for the next session.
When an example in this notebook writes a starter file only if it is missing,
that is deliberate protection for your previous work. When it updates a file,
read the generated text first and keep a copy of any personal version.

The Starship Rescue story is replaceable. You may turn it into a creature
refuge, interplanetary post office, puzzle tournament or underwater research
station. Keep the engineering promises visible even when the fiction changes."""
        ),
        nbformat.v4.new_markdown_cell(
            """## Before-and-after checkpoint

At this landing, capture a tiny snapshot:

- **Before:** which files and behaviours already exist?
- **Change:** what is the one promise being added or clarified?
- **Evidence:** which command, test, query or observation supports the claim?
- **After:** what could a future programmer safely rely on?
- **Unknown:** what has not been tested or made production-ready?

These five lines prevent a busy session from becoming an unexplained pile of
files. They are also excellent material for a Git commit message or portfolio
demonstration."""
        ),
    ]
    notebook.cells[4:4] = insertion
    nbformat.write(notebook, path)


def deepen_world_28() -> None:
    path = ROOT / "notebooks" / "world_tour" / "28_melbourne_release_candidates.ipynb"
    notebook = nbformat.read(path, as_version=4)
    if any("## Release reasoning pause" in cell.source for cell in notebook.cells):
        return
    notebook.cells.insert(
        5,
        nbformat.v4.new_markdown_cell(
            """## Release reasoning pause

A release candidate is a claim supported by a chain of evidence, not a promise
that no bug exists. Separate three questions: *identity* asks which exact files
and versions are included; *readiness* asks which agreed checks passed; *risk*
asks what remains uncertain and how recovery would work. A hash can support
identity but cannot prove correctness. A green test can support one behaviour
but cannot prove every possible use. Honest release notes connect each claim to
the strongest available evidence and name important gaps."""
        ),
    )
    nbformat.write(notebook, path)


def main() -> None:
    for path in sorted((ROOT / "notebooks" / "engineering_bridge").glob("*.ipynb")):
        deepen_bridge(path)
    for path in sorted((ROOT / "notebooks" / "project_studio").glob("*.ipynb")):
        deepen_studio(path)
    deepen_world_28()
    print("Deepened new series and restored useful release reasoning.")


if __name__ == "__main__":
    main()
