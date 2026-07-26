"""Build the Engineering Bridge and Project Studio clean-source notebooks.

The source lives here so the generated notebooks can be reviewed and rebuilt
without hand-editing notebook JSON.
"""

from __future__ import annotations

from pathlib import Path
from textwrap import dedent

import nbformat


ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK_ROOT = ROOT / "notebooks"
KERNEL = {
    "display_name": "Python 3",
    "language": "python",
    "name": "python3",
}


def md(source: str):
    return nbformat.v4.new_markdown_cell(dedent(source).strip())


def code(source: str):
    return nbformat.v4.new_code_cell(dedent(source).strip())


def write_notebook(path: Path, title: str, series: str, cells: list) -> None:
    notebook = nbformat.v4.new_notebook(
        cells=cells,
        metadata={
            "kernelspec": KERNEL,
            "language_info": {"name": "python", "version": "3.11"},
            "python_lab_series": series,
            "title": title,
        },
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(notebook, path)


def bridge_shell(
    number: int,
    title: str,
    mission: str,
    why: str,
    prerequisites: str,
    cells: list,
    carry: list[str],
) -> list:
    colour = ["green", "green", "blue", "blue", "blue", "black", "blue"][number - 1]
    opening = [
        md(
            f"""
            # Engineering Bridge {number:02}: {title}

            **Mission:** {mission}

            This is a bridge, not a toll gate. You can visit this notebook when
            its question becomes useful, leave at any landing zone, and return
            with a saved copy. The clean original remains unchanged.
            """
        ),
        md(
            f"""
            ## Journey card

            - **Trail colour:** {colour.title()} — this rates abstraction, not intelligence.
            - **Core time:** about 45–70 minutes, split into three landing zones.
            - **Useful first:** {prerequisites}
            - **Why engineers care:** {why}
            - **Portfolio evidence:** a small artefact plus a written explanation.

            In JupyterLab use **File → Save Notebook As…** and place your copy in
            `notebooks/my_work/`. In Colab use **File → Save a copy in Drive**.
            """
        ),
        md(
            """
            ## Flight plan

            **Landing zone A — See it:** run and alter small examples.  
            **Landing zone B — Explain it:** predict, inspect, and repair.  
            **Landing zone C — Build it:** create evidence you can keep.

            The side quests are alternatives, not chores. Pick the one that
            makes you curious.
            """
        ),
    ]
    closing = [
        md(
            """
            ## Explain your evidence

            Write two or three sentences in your own words:

            1. What did the computer know before your code ran?
            2. What new evidence did the program produce?
            3. What mistake would your checks catch?

            Being able to explain a decision is part of programming. It is fine
            to use a diagram, example, or invented character instead of formal prose.
            """
        ),
        md(
            "## Carry onward\n\n"
            + "\n".join(f"- {item}" for item in carry)
            + "\n\n"
            "Choose one next move: continue to the next bridge, return to a "
            "creative notebook, or use this idea in Project Studio."
        ),
    ]
    return opening + cells + closing


def build_bridge() -> None:
    out = NOTEBOOK_ROOT / "engineering_bridge"

    cells = [
        md(
            """
            ## Landing zone A — Ask the computer where you are

            A terminal and a notebook both run programs *somewhere*. The current
            working directory is the folder used for relative paths. Predict
            whether the next cell names the course folder, a Colab folder, or
            something else, then ask for evidence.
            """
        ),
        code(
            """
            from pathlib import Path
            import os
            import sys

            current_folder = Path.cwd()
            print("Current folder:", current_folder)
            print("Python program:", sys.executable)
            print("Operating system family:", os.name)
            """
        ),
        md(
            """
            A **path** is an address. A relative address starts from the current
            folder; an absolute address includes the full route. `Path` joins
            pieces using the correct separator for the current operating system.
            That is why portable programs avoid typing Windows-only or Linux-only
            path separators.
            """
        ),
        code(
            """
            mission_folder = Path("bridge_lab") / "messages"
            mission_folder.mkdir(parents=True, exist_ok=True)
            log_path = mission_folder / "signal.txt"
            log_path.write_text("ORBIT: stable\\nCREW: curious\\n", encoding="utf-8")
            print(log_path, "exists:", log_path.exists())
            print(log_path.read_text(encoding="utf-8"))
            """
        ),
        md(
            """
            ### Experiment: resolve the address

            Run the next cell, then change the filename. Notice that `resolve()`
            describes an address even when the file does not exist. Existence is
            a separate question.
            """
        ),
        code(
            """
            candidate = mission_folder / "unknown.txt"
            print("Absolute candidate:", candidate.resolve())
            print("Does it exist?", candidate.exists())
            print("Pieces of the path:", candidate.parts)
            """
        ),
        md(
            """
            ## Landing zone B — Programs can launch programs

            A **process** is a running program. A notebook kernel is one process.
            We can safely launch a short second Python process and capture its
            standard output, standard error, and exit code. Those three channels
            help programs cooperate.
            """
        ),
        code(
            """
            import subprocess

            result = subprocess.run(
                [sys.executable, "-c", "print(6 * 7)"],
                capture_output=True,
                text=True,
                check=False,
            )
            print("stdout:", result.stdout.strip())
            print("stderr:", result.stderr.strip() or "(empty)")
            print("exit code:", result.returncode)
            """
        ),
        md(
            """
            An exit code of `0` normally means success. Other numbers report
            failure without forcing a human to read every word. Observe a safe
            failure below: the outer notebook keeps running because `check=False`.
            """
        ),
        code(
            """
            failed = subprocess.run(
                [sys.executable, "-c", "import sys; print('bad map', file=sys.stderr); sys.exit(3)"],
                capture_output=True,
                text=True,
                check=False,
            )
            print({"stdout": failed.stdout, "stderr": failed.stderr.strip(), "code": failed.returncode})
            """
        ),
        md(
            """
            ### Environment variables

            Environment variables are labelled notes supplied to a process.
            They are useful for configuration, but secrets should never be
            printed or committed. This example creates a harmless value only
            for the launched child process.
            """
        ),
        code(
            """
            safe_environment = os.environ.copy()
            safe_environment["MISSION_COLOUR"] = "ultraviolet"
            child = subprocess.run(
                [sys.executable, "-c", "import os; print(os.getenv('MISSION_COLOUR'))"],
                env=safe_environment,
                capture_output=True,
                text=True,
                check=True,
            )
            print(child.stdout.strip())
            """
        ),
        md(
            """
            ## Landing zone C — Build a tiny command-line tool

            Command-line tools receive words in `sys.argv`. Create a script that
            reports its input and uses exit codes as a machine-readable signal.
            We write it into the temporary lab folder, so the notebook remains
            standalone.
            """
        ),
        code(
            '''
            scanner_path = mission_folder / "scanner.py"
            scanner_path.write_text(
                """import sys

            signals = sys.argv[1:]
            if not signals:
                print("usage: scanner.py SIGNAL ...", file=sys.stderr)
                raise SystemExit(2)
            print("|".join(signal.upper() for signal in signals))
            """,
                encoding="utf-8",
            )
            scan = subprocess.run(
                [sys.executable, str(scanner_path), "moon", "comet"],
                capture_output=True,
                text=True,
                check=False,
            )
            print(scan.stdout.strip(), "exit:", scan.returncode)
            '''
        ),
        md(
            """
            ### Side quests — choose one

            - Add `--reverse` so the scanner reverses each signal.
            - Make a directory map using `Path.iterdir()`.
            - Invent exit code `4` for an input that contains digits.

            **Fast flight:** explain why `sys.executable` is safer here than
            assuming the command is always called `python`.
            """
        ),
        code(
            """
            assert scan.returncode == 0
            assert scan.stdout.strip() == "MOON|COMET"
            assert scanner_path.exists()
            print("Navigation evidence passed.")
            """
        ),
    ]
    write_notebook(
        out / "01_terminal_paths_and_processes.ipynb",
        "Terminal, Paths, and Processes",
        "engineering_bridge",
        bridge_shell(
            1,
            "Terminal, Paths, and Processes",
            "discover where programs run and how one program can launch another safely.",
            "files, command-line tools, test runners, Git and deployment all depend on these ideas.",
            "Foundations 27 or any experience saving a file",
            cells,
            [
                "I can distinguish a current folder, a relative path, and an absolute path.",
                "I can interpret standard output, standard error, and an exit code.",
                "I can launch a small child process without assuming one operating system.",
            ],
        ),
    )

    cells = [
        md(
            """
            ## Landing zone A — A bug with clues

            The function below should calculate fuel left after several burns.
            It contains a logic bug rather than a syntax error. Predict the
            intended answer before running it.
            """
        ),
        code(
            """
            def fuel_left(start, burns):
                fuel = start
                for burn in burns:
                    fuel = burn  # suspicious: this replaces rather than subtracts
                return fuel

            observed = fuel_left(100, [12, 7, 5])
            print("Observed:", observed, "Expected:", 76)
            """
        ),
        md(
            """
            A debugger pauses a running program so you can inspect its state.
            Its main actions are **continue**, **step over**, **step into**, and
            **step out**. A breakpoint is a chosen pause point. Notebook
            interfaces differ, so first we will build the same mental model with
            an explicit trace table.
            """
        ),
        code(
            """
            def trace_fuel(start, burns):
                fuel = start
                trace = []
                for burn in burns:
                    before = fuel
                    fuel = burn
                    trace.append({"burn": burn, "before": before, "after": fuel})
                return fuel, trace

            answer, trace = trace_fuel(100, [12, 7, 5])
            for frame in trace:
                print(frame)
            """
        ),
        md(
            """
            Each row acts like a paused loop iteration. The bug becomes visible:
            after the first iteration, fuel becomes `12`. The correct state
            transition is `fuel -= burn`.
            """
        ),
        code(
            """
            def fuel_left_fixed(start, burns):
                fuel = start
                for burn in burns:
                    fuel -= burn
                return fuel

            assert fuel_left_fixed(100, [12, 7, 5]) == 76
            print("Repair confirmed.")
            """
        ),
        md(
            """
            ## Landing zone B — Read the call stack

            The **call stack** records active function calls. When one function
            calls another, Python adds a frame. A traceback prints those frames
            from the outer journey to the point of failure.
            """
        ),
        code(
            """
            import traceback

            def decode_coordinate(text):
                return int(text)

            def load_beacon(record):
                return decode_coordinate(record["x"])

            try:
                load_beacon({"x": "east"})
            except ValueError:
                traceback.print_exc(limit=5)
            """
        ),
        md(
            """
            Read a traceback from the bottom: exception type and message first,
            then move upward through the frames. The last frame is where Python
            noticed the failure; the design mistake may be in an earlier caller.
            """
        ),
        code(
            """
            def inspect_stack(text):
                try:
                    return int(text)
                except ValueError as error:
                    print("Type:", type(error).__name__)
                    print("Input at failure:", repr(text))
                    return None

            print(inspect_stack("42"))
            print(inspect_stack("east"))
            """
        ),
        md(
            """
            ### Try an actual breakpoint when you choose

            In JupyterLab, click beside a code line if the debugger is enabled,
            then use the bug icon. In a terminal or some notebooks,
            `breakpoint()` opens an interactive debugger. It can pause awkwardly
            in automated runs, so this course does not execute one automatically.
            Put it inside a function only in your saved work copy.
            """
        ),
        code(
            """
            debugger_recipe = {
                "continue": "run until the next breakpoint",
                "step over": "run this line without entering its function call",
                "step into": "enter the called function",
                "step out": "finish this function and return to its caller",
                "watch": "inspect an expression while paused",
            }
            for action, meaning in debugger_recipe.items():
                print(f"{action:10} -> {meaning}")
            """
        ),
        md(
            """
            ## Landing zone C — Debug a boundary case

            This function works for ordinary input but fails when the readings
            list is empty. Diagnose before repairing: reproduce, reduce the
            example, inspect state, then change one thing.
            """
        ),
        code(
            """
            def average_signal(readings):
                return sum(readings) / len(readings)

            cases = [[4, 8, 12], [5], []]
            for readings in cases:
                try:
                    print(readings, average_signal(readings))
                except ZeroDivisionError as error:
                    print(readings, "revealed", type(error).__name__)
            """
        ),
        code(
            """
            def average_signal_safe(readings):
                if not readings:
                    return None
                return sum(readings) / len(readings)

            assert average_signal_safe([4, 8, 12]) == 8
            assert average_signal_safe([]) is None
            print("Boundary behaviour is now deliberate.")
            """
        ),
        md(
            """
            ### Side quests — choose one

            - Add trace rows to a cipher loop and find where a character changes.
            - Sketch a call-stack diagram for three functions.
            - Introduce and repair a one-character logic bug in a saved copy.

            **Fast flight:** explain why a debugger is evidence, not an oracle.
            It shows state accurately; the programmer still decides what the
            state ought to mean.
            """
        ),
    ]
    write_notebook(
        out / "02_debuggers_and_call_stacks.ipynb",
        "Debuggers and Call Stacks",
        "engineering_bridge",
        bridge_shell(
            2,
            "Debuggers and Call Stacks",
            "pause a program mentally and with tools, inspect state, and follow a traceback through function calls.",
            "guessing becomes slow in larger programs; systematic inspection scales much better.",
            "functions and the Bug Detective notebook",
            cells,
            [
                "I can describe breakpoint, step over, step into, and call stack.",
                "I read the final traceback line before inspecting its frames.",
                "I can reproduce, reduce, inspect, and repair a boundary failure.",
            ],
        ),
    )

    cells = [
        md(
            """
            ## Landing zone A — Give readers a map

            Type hints describe the kinds of values a function expects and
            returns. Python usually does not enforce them at runtime; they help
            humans, editors, and checking tools reason before the program runs.
            """
        ),
        code(
            """
            def make_callsign(name: str, number: int) -> str:
                return f"{name.upper()}-{number:03d}"

            print(make_callsign("nova", 7))
            print(make_callsign.__annotations__)
            """
        ),
        md(
            """
            The colon after a parameter introduces its expected type. The arrow
            introduces the return type. These are promises about design, not
            conversions: annotating `number: int` does not turn text into an integer.
            """
        ),
        code(
            """
            from typing import get_type_hints

            hints = get_type_hints(make_callsign)
            for name, hint in hints.items():
                print(name, "->", hint)
            """
        ),
        md(
            """
            Collections can describe their contents. `list[str]` means a list
            whose members are strings. `dict[str, int]` maps text keys to integer
            values. `str | None` means either text or the special value `None`.
            """
        ),
        code(
            """
            def strongest_signal(readings: dict[str, int]) -> str | None:
                if not readings:
                    return None
                return max(readings, key=readings.get)

            assert strongest_signal({"moon": 4, "comet": 9}) == "comet"
            assert strongest_signal({}) is None
            """
        ),
        md(
            """
            ## Landing zone B — Runtime checks and static checks differ

            A runtime check observes one execution. A static checker studies
            possible paths without running them. Both are useful; neither
            replaces tests or clear design.
            """
        ),
        code(
            """
            def runtime_type_report(value, expected_type):
                return {
                    "value": repr(value),
                    "actual": type(value).__name__,
                    "matches": isinstance(value, expected_type),
                }

            print(runtime_type_report(7, int))
            print(runtime_type_report("7", int))
            """
        ),
        md(
            """
            Inspect the deliberately questionable source below without executing
            it. A static checker can warn that `str` is being supplied where
            `int` was promised. The program might still run until formatting
            tries to treat the string as a number.
            """
        ),
        code(
            '''
            questionable_source = """
            def triple(number: int) -> int:
                return number * 3

            answer = triple("seven")
            """
            print(questionable_source)
            '''
        ),
        md(
            """
            ### A tiny structural checker

            Professional projects use tools such as mypy or Pyright. To keep
            this notebook account-free and portable, we can still inspect
            annotations ourselves and understand the idea.
            """
        ),
        code(
            """
            import inspect

            signature = inspect.signature(strongest_signal)
            print("Signature:", signature)
            for parameter in signature.parameters.values():
                print(parameter.name, "expects", parameter.annotation)
            print("Returns", signature.return_annotation)
            """
        ),
        md(
            """
            ## Landing zone C — Model a record

            A dataclass groups named fields and type hints. It can replace
            mysterious tuple positions or dictionaries whose keys are easy to
            misspell.
            """
        ),
        code(
            """
            from dataclasses import dataclass

            @dataclass
            class Beacon:
                name: str
                strength: int
                active: bool = True

            beacons: list[Beacon] = [
                Beacon("Echo", 8),
                Beacon("Dust", 2, active=False),
            ]
            print(beacons)
            """
        ),
        code(
            """
            def active_names(items: list[Beacon]) -> list[str]:
                return [item.name for item in items if item.active]

            assert active_names(beacons) == ["Echo"]
            print(active_names(beacons))
            """
        ),
        md(
            """
            ### Side quests — choose one

            - Annotate a cipher function, including its return value.
            - Add `frequency: float | None` to a new dataclass.
            - Create a wrong call as text and explain what a static checker would report.

            **Fast flight:** investigate `Protocol` later. It can describe
            behaviour—what an object can do—without requiring one particular class.
            """
        ),
    ]
    write_notebook(
        out / "03_type_hints_and_program_promises.ipynb",
        "Type Hints and Program Promises",
        "engineering_bridge",
        bridge_shell(
            3,
            "Type Hints and Program Promises",
            "make function and data contracts visible before a program runs.",
            "types help editors catch mismatches and help teammates understand interfaces.",
            "functions, lists, dictionaries, and classes",
            cells,
            [
                "I can annotate parameters, returns, collections, and optional values.",
                "I know that hints do not automatically enforce or convert values.",
                "I can explain the difference between a test and a static check.",
            ],
        ),
    )

    cells = [
        md(
            """
            ## Landing zone A — A database in memory

            SQLite is a relational database included with Python. `:memory:`
            creates a temporary database, ideal for a standalone notebook.
            A table has named columns; each row is one record.
            """
        ),
        code(
            """
            import sqlite3

            connection = sqlite3.connect(":memory:")
            connection.row_factory = sqlite3.Row
            connection.execute(
                '''
                CREATE TABLE missions (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    planet TEXT NOT NULL,
                    score INTEGER NOT NULL CHECK(score BETWEEN 0 AND 100)
                )
                '''
            )
            print("Database ready.")
            """
        ),
        md(
            """
            `PRIMARY KEY` gives each row a unique identity. `NOT NULL` rejects a
            missing required value. `CHECK` protects a rule even when data enters
            from a different program.
            """
        ),
        code(
            """
            mission_rows = [
                ("Ice Echo", "Europa", 82),
                ("Red Dust", "Mars", 67),
                ("Cloud Kite", "Venus", 91),
                ("Second Echo", "Europa", 75),
            ]
            connection.executemany(
                "INSERT INTO missions(name, planet, score) VALUES (?, ?, ?)",
                mission_rows,
            )
            connection.commit()
            """
        ),
        md(
            """
            Question marks are **parameters**. They keep data separate from SQL
            instructions, handle quoting correctly, and prevent injection bugs.
            Never assemble untrusted values into SQL with f-strings.
            """
        ),
        code(
            """
            planet = "Europa"
            rows = connection.execute(
                "SELECT name, score FROM missions WHERE planet = ? ORDER BY score DESC",
                (planet,),
            ).fetchall()
            print([dict(row) for row in rows])
            """
        ),
        md(
            """
            ## Landing zone B — Ask aggregate questions

            SQL can filter, sort, count, sum, and average without loading every
            row into Python. `GROUP BY` creates one result group per distinct value.
            """
        ),
        code(
            """
            summary = connection.execute(
                '''
                SELECT planet, COUNT(*) AS missions, ROUND(AVG(score), 1) AS average_score
                FROM missions
                GROUP BY planet
                ORDER BY average_score DESC
                '''
            ).fetchall()
            for row in summary:
                print(dict(row))
            """
        ),
        md(
            """
            Updates and deletes should be precise. First run a `SELECT` with the
            same condition so you know which rows you are targeting. A
            transaction groups changes into one all-or-nothing unit.
            """
        ),
        code(
            """
            before = connection.execute(
                "SELECT id, name, score FROM missions WHERE name = ?", ("Red Dust",)
            ).fetchone()
            print("Before:", dict(before))
            with connection:
                connection.execute(
                    "UPDATE missions SET score = ? WHERE id = ?", (72, before["id"])
                )
            after = connection.execute(
                "SELECT id, name, score FROM missions WHERE id = ?", (before["id"],)
            ).fetchone()
            print("After:", dict(after))
            """
        ),
        md(
            """
            ## Landing zone C — Persist a portfolio database

            An in-memory database disappears with the kernel. A file database
            survives. The following creates a small independent file in a lab
            folder. In Colab it lasts only for the runtime unless downloaded or
            saved to Drive.
            """
        ),
        code(
            """
            from pathlib import Path

            database_path = Path("bridge_lab") / "mission_log.sqlite"
            database_path.parent.mkdir(exist_ok=True)
            file_connection = sqlite3.connect(database_path)
            file_connection.execute(
                "CREATE TABLE IF NOT EXISTS notes(id INTEGER PRIMARY KEY, note TEXT NOT NULL)"
            )
            file_connection.execute("INSERT INTO notes(note) VALUES (?)", ("First signal found",))
            file_connection.commit()
            print(database_path.resolve())
            """
        ),
        code(
            """
            saved_notes = file_connection.execute(
                "SELECT id, note FROM notes ORDER BY id"
            ).fetchall()
            print(saved_notes)
            assert saved_notes
            file_connection.close()
            """
        ),
        md(
            """
            ### Safe constraint experiment

            The database should reject an impossible score. Catch the exception
            so the notebook continues, then confirm that no bad row appeared.
            """
        ),
        code(
            """
            try:
                with connection:
                    connection.execute(
                        "INSERT INTO missions(name, planet, score) VALUES (?, ?, ?)",
                        ("Impossible", "Nowhere", 900),
                    )
            except sqlite3.IntegrityError as error:
                print("Constraint protected the table:", error)

            assert connection.execute(
                "SELECT COUNT(*) FROM missions WHERE score > 100"
            ).fetchone()[0] == 0
            """
        ),
        md(
            """
            ### Side quests — choose one

            - Add a `completed` column with values 0 and 1.
            - Write a parameterised query for scores above a chosen threshold.
            - Export query results to a pandas DataFrame.

            **Fast flight:** use `EXPLAIN QUERY PLAN` to see how SQLite plans a query.
            """
        ),
    ]
    write_notebook(
        out / "04_sqlite_first_database.ipynb",
        "SQLite: Your First Database",
        "engineering_bridge",
        bridge_shell(
            4,
            "SQLite: Your First Database",
            "store structured information and ask precise questions with SQL.",
            "most production applications need reliable persistent data, not only Python variables.",
            "lists, dictionaries, tables, and files",
            cells,
            [
                "I can create a table with a primary key and constraints.",
                "I use SQL parameters instead of inserting values with f-strings.",
                "I can select, filter, sort, aggregate, update, and commit data.",
            ],
        ),
    )

    cells = [
        md(
            """
            ## Landing zone A — Separate things from relationships

            Repeating astronaut names inside every mission row creates mistakes.
            Relational design stores each kind of thing once, then connects rows
            using keys. We will model explorers, missions, and assignments.
            """
        ),
        code(
            """
            import sqlite3

            db = sqlite3.connect(":memory:")
            db.row_factory = sqlite3.Row
            db.executescript(
                '''
                PRAGMA foreign_keys = ON;
                CREATE TABLE explorers (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL UNIQUE
                );
                CREATE TABLE missions (
                    id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    difficulty INTEGER NOT NULL CHECK(difficulty BETWEEN 1 AND 5)
                );
                CREATE TABLE assignments (
                    explorer_id INTEGER REFERENCES explorers(id),
                    mission_id INTEGER REFERENCES missions(id),
                    role TEXT NOT NULL,
                    PRIMARY KEY (explorer_id, mission_id)
                );
                '''
            )
            """
        ),
        md(
            """
            The assignments table is a bridge: one explorer may join many
            missions, and one mission may have many explorers. Its two foreign
            keys must point to existing rows.
            """
        ),
        code(
            """
            with db:
                db.executemany("INSERT INTO explorers(name) VALUES (?)", [("Ada",), ("Lin",), ("Sam",)])
                db.executemany(
                    "INSERT INTO missions(title, difficulty) VALUES (?, ?)",
                    [("Moon Library", 2), ("Comet Rescue", 5), ("Quiet Satellite", 3)],
                )
                db.executemany(
                    "INSERT INTO assignments VALUES (?, ?, ?)",
                    [(1, 1, "decoder"), (1, 2, "navigator"), (2, 2, "engineer"), (3, 3, "observer")],
                )
            """
        ),
        md(
            """
            ## Landing zone B — Join the clues

            A join follows matching keys. Aliases such as `e` and `m` shorten
            table names but should remain understandable.
            """
        ),
        code(
            """
            joined = db.execute(
                '''
                SELECT e.name, m.title, a.role, m.difficulty
                FROM assignments AS a
                JOIN explorers AS e ON e.id = a.explorer_id
                JOIN missions AS m ON m.id = a.mission_id
                ORDER BY m.difficulty DESC, e.name
                '''
            ).fetchall()
            for row in joined:
                print(dict(row))
            """
        ),
        md(
            """
            An inner join returns matching rows. A left join also retains rows
            from the left table when no match exists. That lets us find explorers
            with no assignment.
            """
        ),
        code(
            """
            db.execute("INSERT INTO explorers(name) VALUES (?)", ("Noor",))
            unassigned = db.execute(
                '''
                SELECT e.name
                FROM explorers AS e
                LEFT JOIN assignments AS a ON a.explorer_id = e.id
                WHERE a.mission_id IS NULL
                '''
            ).fetchall()
            print("Unassigned:", [row["name"] for row in unassigned])
            """
        ),
        md(
            """
            ### Transaction: all or nothing

            If one statement in a transaction fails, the whole planned change
            can roll back. This prevents half-finished operations.
            """
        ),
        code(
            """
            before_count = db.execute("SELECT COUNT(*) FROM assignments").fetchone()[0]
            try:
                with db:
                    db.execute("INSERT INTO assignments VALUES (?, ?, ?)", (4, 1, "pilot"))
                    db.execute("INSERT INTO assignments VALUES (?, ?, ?)", (999, 1, "ghost"))
            except sqlite3.IntegrityError as error:
                print("Rolled back:", error)
            after_count = db.execute("SELECT COUNT(*) FROM assignments").fetchone()[0]
            print(before_count, after_count)
            assert before_count == after_count
            """
        ),
        md(
            """
            ## Landing zone C — Indexes and migrations

            An index is an extra lookup structure. It can speed frequent searches
            but costs space and update work. A migration is a versioned change to
            the database shape.
            """
        ),
        code(
            """
            db.execute("CREATE INDEX idx_missions_difficulty ON missions(difficulty)")
            plan = db.execute(
                "EXPLAIN QUERY PLAN SELECT * FROM missions WHERE difficulty = ?", (5,)
            ).fetchall()
            for step in plan:
                print(tuple(step))
            """
        ),
        code(
            """
            current_columns = {
                row["name"] for row in db.execute("PRAGMA table_info(missions)")
            }
            if "status" not in current_columns:
                db.execute(
                    "ALTER TABLE missions ADD COLUMN status TEXT NOT NULL DEFAULT 'planned'"
                )
            print([dict(row) for row in db.execute("PRAGMA table_info(missions)")])
            """
        ),
        md(
            """
            ### Query challenge

            Find every mission and its crew count, including missions with no
            crew. Start from `missions`, use a left join, group by mission id, and
            count a column from `assignments`.
            """
        ),
        code(
            """
            crew_counts = db.execute(
                '''
                SELECT m.title, COUNT(a.explorer_id) AS crew
                FROM missions AS m
                LEFT JOIN assignments AS a ON a.mission_id = m.id
                GROUP BY m.id, m.title
                ORDER BY m.title
                '''
            ).fetchall()
            print([dict(row) for row in crew_counts])
            assert len(crew_counts) == 3
            """
        ),
        md(
            """
            ### Side quests — choose one

            - Add a supplies table and another relationship.
            - Draw the three-table design as boxes and arrows.
            - Compare a query plan before and after adding a useful index.

            **Fast flight:** investigate why database migrations need both a
            forward plan and a recovery plan.
            """
        ),
    ]
    write_notebook(
        out / "05_relations_joins_and_transactions.ipynb",
        "Relations, Joins, and Transactions",
        "engineering_bridge",
        bridge_shell(
            5,
            "Relations, Joins, and Transactions",
            "model relationships, combine tables, and protect multi-step changes.",
            "well-designed data stays consistent while applications grow and change.",
            "Engineering Bridge 04 or basic DataFrame joins",
            cells,
            [
                "I can explain primary keys, foreign keys, and a many-to-many table.",
                "I can choose an inner or left join for a question.",
                "I know why transactions, migrations, and indexes exist.",
            ],
        ),
    )

    cells = [
        md(
            """
            ## Landing zone A — Enter somebody else's program

            Real programmers often begin with code they did not write. First
            make a map: inputs, outputs, state, branches, collaborators, and
            tests. Do not refactor until you can describe current behaviour.
            """
        ),
        code(
            """
            legacy_source = '''
            def f(x, y=[]):
                if x not in y:
                    y.append(x)
                return "-".join(str(z).upper() for z in y)
            '''
            print(legacy_source)
            """
        ),
        md(
            """
            The short names hide intent, and the default list is reused across
            calls. Before changing anything, capture observations. Some may be
            surprising, but they are still part of the existing behaviour.
            """
        ),
        code(
            """
            namespace = {}
            exec(legacy_source, namespace)
            legacy_add = namespace["f"]
            observations = [
                legacy_add("moon"),
                legacy_add("comet"),
                legacy_add("moon"),
            ]
            print(observations)
            """
        ),
        md(
            """
            ## Landing zone B — Characterisation tests

            A characterisation test records what unfamiliar code currently does.
            It is not claiming the behaviour is ideal. It creates an alarm that
            rings if a refactor changes behaviour accidentally.
            """
        ),
        code(
            """
            def fresh_legacy():
                local = {}
                exec(legacy_source, local)
                return local["f"]

            original = fresh_legacy()
            assert original("moon") == "MOON"
            assert original("comet") == "MOON-COMET"
            assert original("moon") == "MOON-COMET"
            print("Current behaviour captured.")
            """
        ),
        md(
            """
            The safest refactoring changes structure in small steps while tests
            remain green. We can improve names first, then decide separately
            whether the shared state is a feature or a bug.
            """
        ),
        code(
            """
            def add_unique_signal(signal, collected=[]):
                if signal not in collected:
                    collected.append(signal)
                return "-".join(str(item).upper() for item in collected)

            assert add_unique_signal("moon") == "MOON"
            assert add_unique_signal("comet") == "MOON-COMET"
            """
        ),
        md(
            """
            Now make an intentional behaviour change: remove hidden shared state.
            That requires a new specification and new tests, not merely calling
            it “cleanup.”
            """
        ),
        code(
            """
            def add_unique_signal_fixed(signal: str, collected: list[str] | None = None) -> str:
                items = [] if collected is None else list(collected)
                if signal not in items:
                    items.append(signal)
                return "-".join(str(item).upper() for item in items)

            assert add_unique_signal_fixed("moon") == "MOON"
            assert add_unique_signal_fixed("comet") == "COMET"
            assert add_unique_signal_fixed("comet", ["moon"]) == "MOON-COMET"
            """
        ),
        md(
            """
            ## Landing zone C — Follow a bug report

            A useful report contains the expected result, observed result,
            smallest reproducing input, and environment. Turn the following
            report into a failing example before repairing it.

            > “Priority 10 appears before priority 2 in the mission list.”
            """
        ),
        code(
            """
            records = [
                {"name": "Dust", "priority": "2"},
                {"name": "Echo", "priority": "10"},
                {"name": "Rain", "priority": "1"},
            ]
            observed_order = [r["name"] for r in sorted(records, key=lambda r: r["priority"])]
            expected_order = ["Rain", "Dust", "Echo"]
            print("Observed:", observed_order)
            print("Expected:", expected_order)
            """
        ),
        code(
            """
            repaired_order = [
                record["name"]
                for record in sorted(records, key=lambda record: int(record["priority"]))
            ]
            assert repaired_order == expected_order
            print("Repair evidence:", repaired_order)
            """
        ),
        md(
            """
            ### Code review checklist

            - Can I state the behaviour before discussing style?
            - Is the change smaller than the explanation needed to verify it?
            - Do names expose purpose?
            - Are side effects and mutable state visible?
            - Did tests protect the old promise or document a deliberate new one?
            """
        ),
        code(
            """
            review = {
                "behaviour captured": True,
                "small reproduction": records[:2],
                "root cause": "text sorting was used for numeric data",
                "repair": "convert priority to int in the sort key",
            }
            for question, evidence in review.items():
                print(question, "=>", evidence)
            """
        ),
        md(
            """
            ### Side quests — choose one

            - Rename and characterise a function from an earlier notebook.
            - Write a bug report another person could reproduce without asking you.
            - Refactor a long function into two named steps while keeping tests green.

            **Fast flight:** review a diff rather than a whole file and explain
            what behaviour each changed line could affect.
            """
        ),
    ]
    write_notebook(
        out / "06_reading_refactoring_and_bug_reports.ipynb",
        "Reading, Refactoring, and Bug Reports",
        "engineering_bridge",
        bridge_shell(
            6,
            "Reading, Refactoring, and Bug Reports",
            "understand unfamiliar code, preserve behaviour, and make one justified change.",
            "software engineers spend much of their time reading and changing existing systems.",
            "functions, tests, and basic type hints",
            cells,
            [
                "I map inputs, outputs, state, branches, and tests before editing.",
                "I can use characterisation tests to protect unfamiliar behaviour.",
                "I can write a reproducible bug report and separate refactoring from feature change.",
            ],
        ),
    )

    cells = [
        md(
            """
            ## Landing zone A — A program is used by a person

            Correct calculation is not enough if someone cannot understand or
            operate the result. Accessibility means designing for different
            vision, movement, attention, language, devices, and situations.
            It often improves the program for everyone.
            """
        ),
        code(
            """
            confusing_status = {"ok": "green", "warning": "orange", "danger": "red"}
            clearer_status = {
                "ok": {"symbol": "✓", "label": "Ready"},
                "warning": {"symbol": "!", "label": "Check required"},
                "danger": {"symbol": "×", "label": "Cannot continue"},
            }
            for status, display in clearer_status.items():
                print(status, display["symbol"], display["label"])
            """
        ),
        md(
            """
            Colour alone can be invisible to colour-blind users, screen readers,
            monochrome printing, or a bright room. Pair it with words and
            symbols. The exact symbol is less important than redundant meaning.
            """
        ),
        code(
            """
            def validate_callsign(text: str) -> list[str]:
                problems = []
                if not text.strip():
                    problems.append("Enter a callsign.")
                if len(text) > 12:
                    problems.append("Use 12 characters or fewer.")
                if text and not text.replace("-", "").isalnum():
                    problems.append("Use letters, numbers, and hyphens only.")
                return problems

            for sample in ["", "NOVA-7", "a very long callsign", "MOON!"]:
                print(repr(sample), validate_callsign(sample))
            """
        ),
        md(
            """
            Good error messages say what happened and what the user can do next.
            They should not blame the user or expose an internal traceback as the
            only explanation.
            """
        ),
        md(
            """
            ## Landing zone B — Test an interface without seeing it

            An accessible interface has a sensible reading order, descriptive
            labels, keyboard operation, and clear focus. We can test some of this
            from a data model before building a visual screen.
            """
        ),
        code(
            """
            interface = [
                {"kind": "heading", "text": "Create mission"},
                {"kind": "input", "label": "Mission name", "shortcut": "n"},
                {"kind": "input", "label": "Destination", "shortcut": "d"},
                {"kind": "button", "label": "Save mission", "shortcut": "s"},
            ]
            for position, control in enumerate(interface, start=1):
                print(position, control.get("label", control.get("text")))
            """
        ),
        code(
            """
            labels = [control.get("label") for control in interface if control["kind"] in {"input", "button"}]
            shortcuts = [control.get("shortcut") for control in interface]
            assert all(labels)
            assert len(shortcuts) == len(set(shortcuts))
            print("Basic interface checks passed.")
            """
        ),
        md(
            """
            Automated checks catch missing labels and duplicated shortcuts. They
            cannot tell whether the instructions make sense to a real person.
            User observation supplies different evidence.
            """
        ),
        code(
            """
            observation_notes = [
                {"moment": "finding Save", "observed": "paused for 6 seconds", "interpretation": "button may be hard to find"},
                {"moment": "invalid name", "observed": "repaired without help", "interpretation": "error guidance worked"},
            ]
            for note in observation_notes:
                print(note)
            """
        ),
        md(
            """
            Separate observation from interpretation. “Paused for 6 seconds” is
            evidence; “did not understand” is a guess unless you ask. One person
            is not every user, but one real observation can reveal a false assumption.
            """
        ),
        md(
            """
            ## Landing zone C — Write an accessible text interaction

            This renderer uses headings, consistent order, text status, and a
            recovery instruction. It returns text so it is easy to test.
            """
        ),
        code(
            """
            def mission_summary(name: str, destination: str, ready: bool) -> str:
                status = "READY" if ready else "NOT READY"
                next_step = "Launch is available." if ready else "Check the mission details."
                return (
                    f"MISSION: {name}\\n"
                    f"DESTINATION: {destination}\\n"
                    f"STATUS: {status}\\n"
                    f"NEXT: {next_step}"
                )

            print(mission_summary("Ice Echo", "Europa", False))
            """
        ),
        code(
            """
            rendered = mission_summary("Ice Echo", "Europa", False)
            assert "STATUS: NOT READY" in rendered
            assert "NEXT:" in rendered
            assert "Europa" in rendered
            print("Meaning does not depend on colour or position.")
            """
        ),
        md(
            """
            ### Side quests — choose one

            - Navigate one of your programs using only the keyboard.
            - Rewrite three vague errors into specific recovery instructions.
            - Ask someone to use a tiny program while you silently record actions.

            **Fast flight:** investigate alternative text for charts. Describe
            the conclusion and important values, not every decorative detail.
            """
        ),
    ]
    write_notebook(
        out / "07_accessible_interfaces_and_user_evidence.ipynb",
        "Accessible Interfaces and User Evidence",
        "engineering_bridge",
        bridge_shell(
            7,
            "Accessible Interfaces and User Evidence",
            "design an interaction that communicates through more than colour and collect evidence from a user.",
            "production quality includes whether people can understand, recover, and participate.",
            "conditions, functions, and any interface experience",
            cells,
            [
                "I pair colour or position with text and other cues.",
                "I write errors that explain a recovery action.",
                "I distinguish automated accessibility checks from user observation.",
            ],
        ),
    )


STUDIO_PREAMBLE = """
from pathlib import Path
import json
import subprocess
import sys

STUDIO = Path("starship_rescue_studio")
PACKAGE = STUDIO / "rescue_network"
TESTS = STUDIO / "tests"
PACKAGE.mkdir(parents=True, exist_ok=True)
TESTS.mkdir(parents=True, exist_ok=True)
print("Studio:", STUDIO.resolve())
"""


def studio_shell(
    number: int,
    title: str,
    mission: str,
    artefact: str,
    cells: list,
) -> list:
    return [
        md(
            f"""
            # Project Studio {number:02}: {title}

            **Mission:** {mission}

            Over six sessions you will grow one real multi-file project:
            **Starship Rescue Network**, a dispatcher for playful rescue missions.
            The interesting engineering problem is keeping promises consistent
            while requirements and files change.
            """
        ),
        md(
            f"""
            ## Studio contract

            - **Portfolio artefact for this session:** {artefact}
            - **Suggested time:** 60–90 minutes in three landing zones.
            - **Trail:** Blue at the start, with optional Black routes.
            - Save this notebook under another name before experimenting.

            This notebook is standalone: its setup creates missing starter files.
            If you worked on earlier sessions in the same runtime, it preserves
            existing files unless a cell clearly says it updates one. In Colab,
            download the project folder before the runtime ends.
            """
        ),
        md(
            """
            ## The engineering loop

            ```text
            understand → specify → make a small change → test
            → inspect evidence → commit or explain → choose the next change
            ```

            Stop after any landing zone. A small working project is more valuable
            than a large mysterious one.
            """
        ),
        code(STUDIO_PREAMBLE),
    ] + cells + [
        md(
            """
            ## Studio journal

            Record:

            - the promise you changed;
            - the strongest evidence that it works;
            - one risk or unfinished question;
            - the next smallest useful change.

            This journal becomes part of the portfolio. Engineering is not only
            the final code; it is the chain of decisions and evidence.
            """
        ),
        code(
            f"""
            studio_status = {{
                "session": {number},
                "title": {title!r},
                "artefact": {artefact!r},
                "next_question": "Write your own next question here",
            }}
            print(json.dumps(studio_status, indent=2))
            """
        ),
        md(
            """
            ## Choose your exit

            - **Park safely:** download or keep the project folder and stop.
            - **Creative detour:** change the story, destinations, or display.
            - **Engineering detour:** add an edge case and a test.
            - **Continue:** open the next Project Studio notebook.
            """
        ),
    ]


def build_studio() -> None:
    out = NOTEBOOK_ROOT / "project_studio"

    cells = [
        md(
            """
            ## Landing zone A — Turn an idea into promises

            The dispatcher stores rescue requests with a name, destination and
            urgency from 1 to 5. It must reject invalid requests and list the most
            urgent first. Those sentences are requirements; examples make them testable.
            """
        ),
        code(
            """
            charter = {
                "purpose": "Help a dispatcher organise fictional starship rescues.",
                "users": ["dispatcher", "mission reviewer"],
                "must": [
                    "accept a named destination and urgency 1..5",
                    "reject invalid input with a useful message",
                    "list higher urgency before lower urgency",
                ],
                "not_yet": ["real emergency use", "accounts", "live cloud deployment"],
            }
            print(json.dumps(charter, indent=2))
            """
        ),
        md(
            """
            Acceptance examples include boundaries and failure cases. A request
            at urgency 1 and urgency 5 should work; urgency 0 and a blank
            destination should not.
            """
        ),
        code(
            """
            acceptance_examples = [
                {"destination": "Europa", "urgency": 1, "accepted": True},
                {"destination": "Titan", "urgency": 5, "accepted": True},
                {"destination": "", "urgency": 3, "accepted": False},
                {"destination": "Mars", "urgency": 0, "accepted": False},
            ]
            for example in acceptance_examples:
                print(example)
            """
        ),
        md(
            """
            ## Landing zone B — Create a real package shape

            A package directory contains reusable Python code. Tests live
            separately. The README explains the project to a future human.
            """
        ),
        code(
            '''
            readme = """# Starship Rescue Network

            A learning project that organises fictional rescue requests.

            ## Safety boundary

            This is a toy system, not for real emergency decisions.

            ## Current promise

            Requests have a destination and urgency from 1 to 5.
            """
            readme_path = STUDIO / "README.md"
            if not readme_path.exists():
                readme_path.write_text(readme, encoding="utf-8")
            (PACKAGE / "__init__.py").touch(exist_ok=True)
            print(readme_path.read_text(encoding="utf-8"))
            '''
        ),
        code(
            """
            expected_paths = [
                STUDIO / "README.md",
                PACKAGE / "__init__.py",
                TESTS,
            ]
            for path in expected_paths:
                print(path, "✓" if path.exists() else "MISSING")
            assert all(path.exists() for path in expected_paths)
            """
        ),
        md(
            """
            ## Landing zone C — Write a decision record

            A decision record explains why a choice was made. This prevents
            future developers—including future you—from repeating the same debate.
            """
        ),
        code(
            '''
            decisions = STUDIO / "docs"
            decisions.mkdir(exist_ok=True)
            decision_path = decisions / "0001-use-sqlite-later.md"
            if not decision_path.exists():
                decision_path.write_text(
                    """# Decision 0001: use SQLite for persistence

            Status: accepted

            We need storage that works locally and in Colab without an account.
            SQLite is built into Python and supports real relational constraints.
            We will begin in memory and add a file database in Studio 03.
            """,
                    encoding="utf-8",
                )
            print(decision_path.read_text(encoding="utf-8"))
            '''
        ),
        md(
            """
            ### Product side quest

            Sketch a dispatcher screen on paper. Where does the user see errors?
            How can urgency be communicated without colour alone? Add one
            acceptance example based on your sketch.
            """
        ),
        code(
            """
            charter_path = STUDIO / "charter.json"
            charter_path.write_text(json.dumps(charter, indent=2), encoding="utf-8")
            assert json.loads(charter_path.read_text(encoding="utf-8"))["must"]
            print("Charter saved:", charter_path)
            """
        ),
    ]
    write_notebook(
        out / "01_charter_specification_and_project_shape.ipynb",
        "Charter, Specification, and Project Shape",
        "project_studio",
        studio_shell(
            1,
            "Charter, Specification, and Project Shape",
            "turn a playful idea into boundaries, acceptance examples, folders and a decision record.",
            "README, charter, acceptance examples, package skeleton and decision record",
            cells,
        ),
    )

    cells = [
        md(
            """
            ## Landing zone A — Establish the domain vocabulary

            A rescue request is a value with rules. We will use a dataclass and
            a dedicated validation error. The setup only creates the module if it
            is missing, so earlier experiments are preserved.
            """
        ),
        code(
            '''
            domain_path = PACKAGE / "domain.py"
            starter_domain = """from dataclasses import dataclass


            class ValidationError(ValueError):
                pass


            @dataclass(frozen=True)
            class RescueRequest:
                destination: str
                urgency: int

                def __post_init__(self):
                    if not self.destination.strip():
                        raise ValidationError("Destination is required.")
                    if not 1 <= self.urgency <= 5:
                        raise ValidationError("Urgency must be from 1 to 5.")


            def prioritise(requests):
                return sorted(requests, key=lambda item: (-item.urgency, item.destination))
            """
            if not domain_path.exists():
                domain_path.write_text(starter_domain, encoding="utf-8")
            print(domain_path.read_text(encoding="utf-8"))
            '''
        ),
        md(
            """
            Add the studio folder to Python's import path for this notebook
            process, then import the package normally. In an installed package,
            packaging tools handle this path.
            """
        ),
        code(
            """
            if str(STUDIO.resolve()) not in sys.path:
                sys.path.insert(0, str(STUDIO.resolve()))
            from rescue_network.domain import RescueRequest, ValidationError, prioritise

            sample = RescueRequest("Europa", 4)
            print(sample)
            """
        ),
        md(
            """
            ## Landing zone B — Tests are executable promises

            These tests use `unittest`, which ships with Python. They cover
            boundary values, invalid input and ordering. The test file is a real
            separate Python script.
            """
        ),
        code(
            '''
            test_domain_path = TESTS / "test_domain.py"
            test_domain_path.write_text(
                """import unittest

            from rescue_network.domain import RescueRequest, ValidationError, prioritise


            class DomainTests(unittest.TestCase):
                def test_accepts_boundary_urgencies(self):
                    self.assertEqual(RescueRequest("Europa", 1).urgency, 1)
                    self.assertEqual(RescueRequest("Titan", 5).urgency, 5)

                def test_rejects_blank_destination(self):
                    with self.assertRaisesRegex(ValidationError, "Destination"):
                        RescueRequest("   ", 3)

                def test_rejects_out_of_range_urgency(self):
                    with self.assertRaisesRegex(ValidationError, "1 to 5"):
                        RescueRequest("Mars", 0)

                def test_prioritises_urgency_then_destination(self):
                    requests = [
                        RescueRequest("Titan", 2),
                        RescueRequest("Europa", 5),
                        RescueRequest("Callisto", 5),
                    ]
                    self.assertEqual(
                        [item.destination for item in prioritise(requests)],
                        ["Callisto", "Europa", "Titan"],
                    )


            if __name__ == "__main__":
                unittest.main()
            """,
                encoding="utf-8",
            )
            print(test_domain_path)
            '''
        ),
        code(
            """
            test_run = subprocess.run(
                [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
                cwd=STUDIO,
                capture_output=True,
                text=True,
                check=False,
            )
            print(test_run.stdout)
            print(test_run.stderr)
            assert test_run.returncode == 0
            """
        ),
        md(
            """
            ## Landing zone C — Change one promise

            Product asks for an optional short `call_sign`. Before changing the
            domain, write acceptance examples: omitted is valid; more than 12
            characters is invalid. In your saved copy, add the field and tests.

            The supplied project deliberately leaves this as your change. The
            current tests remain green, giving you a safe starting point.
            """
        ),
        code(
            """
            change_request = {
                "new_field": "call_sign",
                "valid": [None, "NOVA-7", "A"],
                "invalid": ["THIS-CALLSIGN-IS-TOO-LONG"],
                "error_message": "Call sign must use 12 characters or fewer.",
            }
            print(json.dumps(change_request, indent=2))
            """
        ),
        md(
            """
            ### Review another programmer's change

            Ask: Did the diff change only the promised behaviour? Are old
            callers still valid? Do tests include both boundaries? Is the error
            actionable?
            """
        ),
        code(
            """
            evidence = {
                "test_exit_code": test_run.returncode,
                "tests_found": test_run.stderr.count(" ... ok"),
                "domain_module": str(domain_path),
                "change_request_ready": True,
            }
            print(evidence)
            """
        ),
    ]
    write_notebook(
        out / "02_domain_module_and_characterisation_tests.ipynb",
        "Domain Module and Characterisation Tests",
        "project_studio",
        studio_shell(
            2,
            "Domain Module and Characterisation Tests",
            "build reusable domain code, run real tests in another process, and prepare a small change.",
            "typed domain module, validation rules and automated test suite",
            cells,
        ),
    )

    cells = [
        md(
            """
            ## Landing zone A — Bootstrap the known domain when needed

            This fallback keeps the notebook standalone. It writes the same
            small domain only when Studio 02 has not already created one.
            """
        ),
        code(
            '''
            domain_path = PACKAGE / "domain.py"
            if not domain_path.exists():
                domain_path.write_text(
                    """from dataclasses import dataclass
            @dataclass(frozen=True)
            class RescueRequest:
                destination: str
                urgency: int
                def __post_init__(self):
                    if not self.destination.strip() or not 1 <= self.urgency <= 5:
                        raise ValueError("Invalid rescue request")
            def prioritise(requests):
                return sorted(requests, key=lambda item: (-item.urgency, item.destination))
            """,
                    encoding="utf-8",
                )
            '''
        ),
        md(
            """
            ## Landing zone B — Put SQL behind a repository

            A repository gives the rest of the program Python methods instead of
            scattering SQL everywhere. The database still enforces its own constraints.
            """
        ),
        code(
            '''
            repository_path = PACKAGE / "repository.py"
            repository_path.write_text(
                """import sqlite3
            from .domain import RescueRequest


            class RescueRepository:
                def __init__(self, path):
                    self.connection = sqlite3.connect(path)
                    self.connection.row_factory = sqlite3.Row
                    self.connection.execute(
                        "CREATE TABLE IF NOT EXISTS rescues("
                        "id INTEGER PRIMARY KEY, "
                        "destination TEXT NOT NULL, "
                        "urgency INTEGER NOT NULL CHECK(urgency BETWEEN 1 AND 5), "
                        "status TEXT NOT NULL DEFAULT 'open'"
                        ")"
                    )

                def add(self, request):
                    with self.connection:
                        cursor = self.connection.execute(
                            "INSERT INTO rescues(destination, urgency) VALUES (?, ?)",
                            (request.destination, request.urgency),
                        )
                    return cursor.lastrowid

                def open_requests(self):
                    rows = self.connection.execute(
                        "SELECT destination, urgency FROM rescues "
                        "WHERE status = ? ORDER BY urgency DESC, destination",
                        ("open",),
                    )
                    return [RescueRequest(row["destination"], row["urgency"]) for row in rows]

                def close(self, rescue_id):
                    with self.connection:
                        self.connection.execute(
                            "UPDATE rescues SET status = ? WHERE id = ?",
                            ("closed", rescue_id),
                        )
            """,
                encoding="utf-8",
            )
            print(repository_path)
            '''
        ),
        code(
            """
            if str(STUDIO.resolve()) not in sys.path:
                sys.path.insert(0, str(STUDIO.resolve()))
            from rescue_network.domain import RescueRequest
            from rescue_network.repository import RescueRepository

            repository = RescueRepository(":memory:")
            first_id = repository.add(RescueRequest("Europa", 3))
            repository.add(RescueRequest("Titan", 5))
            print(repository.open_requests())
            """
        ),
        md(
            """
            Parameterised SQL protects values from being interpreted as
            instructions. Try punctuation in a destination; it should remain data.
            """
        ),
        code(
            """
            odd_destination = "Moon'); DROP TABLE rescues; --"
            repository.add(RescueRequest(odd_destination, 2))
            destinations = [item.destination for item in repository.open_requests()]
            assert odd_destination in destinations
            print("Punctuation remained harmless data.")
            """
        ),
        md(
            """
            ## Landing zone C — Test persistence and state change

            Use a temporary database file, close one repository, then open
            another. This proves the data outlives one object.
            """
        ),
        code(
            """
            from tempfile import TemporaryDirectory

            with TemporaryDirectory() as temp_folder:
                path = Path(temp_folder) / "rescues.sqlite"
                writer = RescueRepository(path)
                saved_id = writer.add(RescueRequest("Callisto", 4))
                writer.connection.close()

                reader = RescueRepository(path)
                assert reader.open_requests()[0].destination == "Callisto"
                reader.close(saved_id)
                assert reader.open_requests() == []
                reader.connection.close()
                print("Persistence and closing behaviour confirmed.")
            """
        ),
        md(
            """
            ### Migration decision

            Imagine adding `created_at`. Write down: default for old rows,
            meaning and timezone, forward migration, and rollback or recovery.
            Schema changes are product decisions as well as SQL.
            """
        ),
        code(
            """
            migration_plan = {
                "field": "created_at",
                "format": "UTC ISO 8601 text",
                "old_rows": "use migration time and mark provenance",
                "rollback": "retain a backup before rebuilding the table",
                "test": "old and new rows both load",
            }
            print(json.dumps(migration_plan, indent=2))
            """
        ),
    ]
    write_notebook(
        out / "03_sqlite_repository_and_persistence.ipynb",
        "SQLite Repository and Persistence",
        "project_studio",
        studio_shell(
            3,
            "SQLite Repository and Persistence",
            "add real storage behind a small interface and prove it survives reconnection.",
            "SQLite repository, parameterised queries and persistence tests",
            cells,
        ),
    )

    cells = [
        md(
            """
            ## Landing zone A — Separate interaction from rules

            A command-line interface translates user words into domain calls.
            It should not contain the core rescue rules. For standalone use we
            create a compact CLI module that stores JSON; Studio 03's repository
            can replace this adapter later without changing the command contract.
            """
        ),
        code(
            '''
            cli_path = PACKAGE / "cli.py"
            cli_path.write_text(
                """import argparse


            def build_parser():
                parser = argparse.ArgumentParser(
                    prog="rescue",
                    description="Organise fictional rescue requests.",
                )
                subparsers = parser.add_subparsers(dest="command", required=True)
                add = subparsers.add_parser("add", help="add a rescue request")
                add.add_argument("destination", help="name of the destination")
                add.add_argument("--urgency", type=int, choices=range(1, 6), required=True)
                subparsers.add_parser("list", help="list open requests")
                return parser


            def describe(args):
                if args.command == "add":
                    return f"ADD {args.destination} at urgency {args.urgency}"
                return "LIST open requests"


            if __name__ == "__main__":
                print(describe(build_parser().parse_args()))
            """,
                encoding="utf-8",
            )
            '''
        ),
        code(
            """
            add_run = subprocess.run(
                [sys.executable, "-m", "rescue_network.cli", "add", "Europa", "--urgency", "4"],
                cwd=STUDIO,
                capture_output=True,
                text=True,
                check=False,
            )
            print(add_run.stdout, add_run.stderr)
            assert add_run.returncode == 0
            """
        ),
        md(
            """
            ## Landing zone B — Failure should be understandable

            `argparse` supplies keyboard-friendly help and a non-zero exit code
            for invalid input. It names the problem and valid choices.
            """
        ),
        code(
            """
            bad_run = subprocess.run(
                [sys.executable, "-m", "rescue_network.cli", "add", "Europa", "--urgency", "9"],
                cwd=STUDIO,
                capture_output=True,
                text=True,
                check=False,
            )
            print("exit:", bad_run.returncode)
            print(bad_run.stderr)
            assert bad_run.returncode != 0
            assert "invalid choice" in bad_run.stderr.lower()
            """
        ),
        md(
            """
            A useful interface does not rely on colour. Its commands have names,
            help is available before action, and errors offer the next move.
            Test the help as a product feature.
            """
        ),
        code(
            """
            help_run = subprocess.run(
                [sys.executable, "-m", "rescue_network.cli", "--help"],
                cwd=STUDIO,
                capture_output=True,
                text=True,
                check=False,
            )
            print(help_run.stdout)
            assert "add" in help_run.stdout and "list" in help_run.stdout
            """
        ),
        md(
            """
            ## Landing zone C — Observe a person, not your imagination

            Give the help text to another person and ask them to form a command.
            Stay silent for one minute. Record actions separately from your
            interpretation, then make one small improvement.
            """
        ),
        code(
            """
            user_test_template = {
                "task": "Add Europa with urgency 4",
                "observed_actions": [],
                "spoken_questions": [],
                "success_without_help": None,
                "one_possible_change": "",
            }
            print(json.dumps(user_test_template, indent=2))
            """
        ),
        md(
            """
            ### Interface side quest

            Build an `ipywidgets` form that calls the same domain function.
            Keep the CLI tests: two interfaces sharing one rule is evidence that
            the separation works.
            """
        ),
        code(
            """
            interface_evidence = {
                "keyboard_operable": True,
                "help_command": help_run.returncode == 0,
                "invalid_input_rejected": bad_run.returncode != 0,
                "meaning_works_without_colour": True,
            }
            assert all(interface_evidence.values())
            print(interface_evidence)
            """
        ),
    ]
    write_notebook(
        out / "04_cli_accessibility_and_user_test.ipynb",
        "CLI, Accessibility, and a User Test",
        "project_studio",
        studio_shell(
            4,
            "CLI, Accessibility, and a User Test",
            "add a keyboard-friendly interface, test its error behaviour, and observe a real user.",
            "command-line interface, interface tests and user-observation record",
            cells,
        ),
    )

    cells = [
        md(
            """
            ## Landing zone A — Define an API contract as data

            An API boundary translates an event into a response. The core lab
            uses a plain Python handler, so no server or port is required. The
            contract can later be wrapped by FastAPI or a cloud function.
            """
        ),
        code(
            '''
            api_path = PACKAGE / "api.py"
            api_path.write_text(
                """def handle_create(event):
                destination = str(event.get("destination", "")).strip()
                urgency = event.get("urgency")
                errors = []
                if not destination:
                    errors.append("destination is required")
                if not isinstance(urgency, int) or not 1 <= urgency <= 5:
                    errors.append("urgency must be an integer from 1 to 5")
                if errors:
                    return {"status": 400, "errors": errors}
                return {
                    "status": 201,
                    "rescue": {"destination": destination, "urgency": urgency},
                }
            """,
                encoding="utf-8",
            )
            '''
        ),
        code(
            """
            if str(STUDIO.resolve()) not in sys.path:
                sys.path.insert(0, str(STUDIO.resolve()))
            from rescue_network.api import handle_create

            print(handle_create({"destination": "Europa", "urgency": 4}))
            print(handle_create({"destination": "", "urgency": 9}))
            """
        ),
        md(
            """
            ## Landing zone B — Contract tests and privacy-safe logs

            Tests care about stable meaning rather than internal functions.
            Logs should identify events and outcomes without copying unnecessary
            user data.
            """
        ),
        code(
            """
            valid = handle_create({"destination": "Europa", "urgency": 4})
            invalid = handle_create({"destination": "", "urgency": 9})
            assert valid["status"] == 201
            assert valid["rescue"]["urgency"] == 4
            assert invalid["status"] == 400
            assert len(invalid["errors"]) == 2
            print("API contract evidence passed.")
            """
        ),
        code(
            """
            import hashlib
            import time

            def observed_handle(event):
                started = time.perf_counter()
                response = handle_create(event)
                log = {
                    "event_id": hashlib.sha256(repr(sorted(event)).encode()).hexdigest()[:8],
                    "status": response["status"],
                    "duration_ms": round((time.perf_counter() - started) * 1000, 3),
                }
                return response, log

            response, safe_log = observed_handle({"destination": "Europa", "urgency": 4})
            print(response)
            print(safe_log)
            assert "destination" not in safe_log
            """
        ),
        md(
            """
            ## Landing zone C — CI is a repeatable question

            Continuous integration runs checks in a clean machine after changes.
            We can create a GitHub Actions workflow without contacting GitHub.
            The account action of publishing remains optional and adult-reviewed.
            """
        ),
        code(
            '''
            workflow_folder = STUDIO / ".github" / "workflows"
            workflow_folder.mkdir(parents=True, exist_ok=True)
            workflow_path = workflow_folder / "tests.yml"
            workflow_path.write_text(
                """name: tests
            on: [push, pull_request]
            jobs:
              test:
                runs-on: ubuntu-latest
                steps:
                  - uses: actions/checkout@v4
                  - uses: actions/setup-python@v5
                    with:
                      python-version: "3.12"
                  - run: python -m unittest discover -s tests -v
            """,
                encoding="utf-8",
            )
            print(workflow_path.read_text(encoding="utf-8"))
            '''
        ),
        md(
            """
            A local release gate asks the same questions before a remote system
            does. Some earlier files may not exist when this notebook is opened
            alone, so this gate checks the artefacts created in this session.
            """
        ),
        code(
            """
            release_gate = {
                "API module exists": api_path.exists(),
                "valid contract works": valid["status"] == 201,
                "invalid contract works": invalid["status"] == 400,
                "workflow exists": workflow_path.exists(),
                "logs avoid destination": "destination" not in safe_log,
            }
            for check, passed in release_gate.items():
                print("PASS" if passed else "FAIL", check)
            assert all(release_gate.values())
            """
        ),
        md(
            """
            ### Cloud side quest

            Draw three boxes: client, handler, database. Mark trust boundaries,
            failures, retries and secrets. Do not create a cloud account or
            deploy from this notebook. Architecture reasoning comes before billing.
            """
        ),
    ]
    write_notebook(
        out / "05_api_contract_observability_and_ci.ipynb",
        "API Contract, Observability, and CI",
        "project_studio",
        studio_shell(
            5,
            "API Contract, Observability, and CI",
            "create a testable service boundary, privacy-conscious evidence and an automated workflow.",
            "API handler, contract tests, safe log record and CI workflow",
            cells,
        ),
    )

    cells = [
        md(
            """
            ## Landing zone A — Inventory the release candidate

            A release is a named, reproducible set of artefacts and promises.
            It is not merely “the code seems finished.” First inspect what this
            standalone or continued studio contains.
            """
        ),
        code(
            """
            artefacts = sorted(
                str(path.relative_to(STUDIO))
                for path in STUDIO.rglob("*")
                if path.is_file()
            )
            print("\\n".join(artefacts) or "(no files yet)")
            """
        ),
        md(
            """
            Create missing minimum artefacts so this final session remains
            runnable alone. Existing work is preserved.
            """
        ),
        code(
            '''
            minimum_readme = """# Starship Rescue Network

            A fictional rescue-dispatch learning project.
            Not for real emergency or safety decisions.
            """
            readme_path = STUDIO / "README.md"
            if not readme_path.exists():
                readme_path.write_text(minimum_readme, encoding="utf-8")
            package_init = PACKAGE / "__init__.py"
            package_init.touch(exist_ok=True)
            '''
        ),
        md(
            """
            ## Landing zone B — Build a release manifest

            Hashes act like fingerprints. If a file changes, its hash changes.
            A manifest records the exact candidate without claiming it is safe.
            """
        ),
        code(
            """
            import hashlib
            from datetime import datetime, timezone

            def file_hash(path):
                return hashlib.sha256(path.read_bytes()).hexdigest()

            release_files = sorted(path for path in STUDIO.rglob("*") if path.is_file())
            manifest = {
                "version": "0.1.0",
                "created_at": datetime.now(timezone.utc).isoformat(),
                "files": {
                    str(path.relative_to(STUDIO)): file_hash(path)
                    for path in release_files
                },
            }
            manifest_path = STUDIO / "release-manifest.json"
            manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
            print(json.dumps(manifest, indent=2)[:1200])
            """
        ),
        md(
            """
            A rollback plan describes how to return to the previous known-good
            version and what happens to data created by the new version. Backups
            must be tested; a sentence saying “restore backup” is not evidence.
            """
        ),
        code(
            """
            rollback = {
                "trigger": "contract tests fail or error rate crosses agreed limit",
                "code": "redeploy previous signed manifest",
                "data": "stop writes; restore tested snapshot only if schema is incompatible",
                "communication": "record incident, impact, owner and next update",
                "verification": "run smoke tests and inspect metrics",
            }
            print(json.dumps(rollback, indent=2))
            """
        ),
        md(
            """
            ## Landing zone C — A production-readiness conversation

            A toy project can practise production thinking without pretending to
            be production-ready. Rate each claim with evidence, unknown, or not applicable.
            """
        ),
        code(
            """
            readiness = {
                "purpose and safety boundary documented": readme_path.exists(),
                "repeatable tests": (STUDIO / "tests").exists(),
                "persistent data constraints": (PACKAGE / "repository.py").exists(),
                "accessible recovery messages": (PACKAGE / "cli.py").exists(),
                "service contract": (PACKAGE / "api.py").exists(),
                "automated workflow": (STUDIO / ".github/workflows/tests.yml").exists(),
                "real load and security testing": False,
            }
            for claim, evidence in readiness.items():
                print(("EVIDENCE" if evidence else "UNKNOWN ").ljust(9), claim)
            """
        ),
        md(
            """
            Unknown is an honest result, not a failed lesson. The system is a
            learning portfolio and should never claim suitability for real
            emergencies. Production requirements depend on real users, risks,
            scale, ownership and operations.
            """
        ),
        code(
            """
            required_for_learning_release = [
                readme_path.exists(),
                package_init.exists(),
                manifest_path.exists(),
                bool(manifest["files"]),
            ]
            assert all(required_for_learning_release)
            print("Learning release candidate assembled.")
            """
        ),
        md(
            """
            ### Final demo choices

            - Show a request travelling through interface, domain and storage.
            - Deliberately supply bad input and show the recovery evidence.
            - Explain one decision record and one trade-off.
            - Demonstrate a test, then make a safe change.

            A good demo is a story about promises and evidence, not a tour of every file.
            """
        ),
        code(
            """
            portfolio_card = {
                "project": "Starship Rescue Network",
                "claim": "I can grow and explain a tested multi-file Python project.",
                "best_evidence": [
                    "package structure",
                    "automated checks",
                    "database and interface decisions",
                    "release manifest and honest unknowns",
                ],
                "next_universe": "AI may suggest priorities, but a human must remain responsible.",
            }
            print(json.dumps(portfolio_card, indent=2))
            """
        ),
    ]
    write_notebook(
        out / "06_release_portfolio_and_retrospective.ipynb",
        "Release, Portfolio, and Retrospective",
        "project_studio",
        studio_shell(
            6,
            "Release, Portfolio, and Retrospective",
            "assemble a reproducible learning release and explain its evidence, limits and next step.",
            "release manifest, rollback plan, readiness review and portfolio story",
            cells,
        ),
    )


def main() -> None:
    build_bridge()
    build_studio()
    print("Built 7 Engineering Bridge and 6 Project Studio notebooks.")


if __name__ == "__main__":
    main()
