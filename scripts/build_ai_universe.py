"""Build 30 offline-first Travelling the AI Universe notebooks."""

from __future__ import annotations

from pathlib import Path
from textwrap import dedent

import nbformat


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "notebooks" / "ai_universe"

TOPICS = [
    ("Vector Star Maps", "represent objects as ordered numbers and compare distance and cosine similarity", "a constellation finder", "representation"),
    ("Matrix Transformation Engines", "use matrices to transform batches of coordinates and features", "a spaceship formation transformer", "representation"),
    ("Pixel Feature Telescopes", "turn tiny images into measurable brightness, edges and symmetry", "a space-symbol classifier", "representation"),
    ("Sound Signal Observatory", "measure sampled waves, energy and frequency clues", "an alien-signal detector", "representation"),
    ("Token Constellations", "split text into tokens and compare count-based representations", "a message similarity scanner", "representation"),
    ("Dataset Provenance and Label Missions", "record where examples and labels came from and inspect disagreement", "a dataset card and label audit", "representation"),
    ("Regression and Loss Landscapes", "predict a number and measure residuals, MAE and squared loss", "a crater-size predictor", "learning"),
    ("Gradient Descent Rocket", "change parameters using the slope of a loss function", "a one-parameter landing controller", "learning"),
    ("Classification Boundaries", "predict categories and inspect probability thresholds", "a safe-landing classifier", "learning"),
    ("Clustering Unknown Worlds", "group unlabelled examples and question what clusters mean", "an unknown-planet atlas", "learning"),
    ("Anomaly Detection Radar", "find unusual patterns without calling them automatically dangerous", "a spacecraft sensor radar", "learning"),
    ("Nearest-Neighbour Creature Guide", "predict from nearby labelled examples and examine the effect of scale", "an exoplanet creature guide", "learning"),
    ("Decision Tree Expedition", "learn readable feature questions and inspect tree depth", "a transparent habitat classifier", "learning"),
    ("Tiny Neural Network", "combine weighted signals through hidden units and update weights", "an XOR signal decoder", "learning"),
    ("Train, Validation and Test Orbits", "separate fitting, choosing and final evaluation data", "an honest model tournament", "learning"),
    ("Overfitting and Regularisation", "compare memorising complexity with simpler generalisation", "a noise-resistant navigator", "learning"),
    ("Embedding Space", "place related items near one another and audit ambiguous neighbourhoods", "a semantic star chart", "generative"),
    ("Next-Token Prediction", "build local token transition probabilities and sample bounded text", "an alien postcard generator", "generative"),
    ("Attention Spotlight", "compute query-key relevance weights and weighted value mixtures", "a message clue highlighter", "generative"),
    ("Transformer Behaviour Model", "combine token position, attention and next-token choice conceptually", "a tiny transparent transformer toy", "generative"),
    ("Prompt Experiments", "treat instructions and examples as experimental inputs rather than magic spells", "a reproducible prompt laboratory", "generative"),
    ("Hallucination and Evaluation Sets", "test supported, unsupported and adversarial questions", "a truth-boundary challenge set", "generative"),
    ("Local Retrieval with Citations", "rank local passages and preserve source identity", "a cited moon-library search", "generative"),
    ("Retrieval-Augmented Generation", "retrieve evidence, assemble context and refuse unsupported answers", "a grounded research helper", "generative"),
    ("Multimodal Similarity", "compare simple image and text feature spaces without pretending they are identical", "a symbol-and-caption matcher", "generative"),
    ("Privacy, Fairness and Model Cards", "audit group outcomes, data minimisation and intended-use boundaries", "an honest model card", "engineering"),
    ("Red Teams and Safety Evaluations", "design attacks, misuse cases and pass/fail safety evidence", "an AI safety obstacle course", "engineering"),
    ("Experiments, Versions and Drift", "record data, code, parameters, metrics and changing input patterns", "a model flight recorder", "engineering"),
    ("Bounded Tool-Using Agents", "plan tool calls with allow-lists, budgets, confirmation and logs", "a cautious research robot", "engineering"),
    ("AI Universe Research Station Capstone", "integrate retrieval, evaluation, safety, monitoring and human review", "a local cited research station", "engineering"),
]


def md(text: str):
    return nbformat.v4.new_markdown_cell(dedent(text).strip())


def code(text: str):
    return nbformat.v4.new_code_cell(dedent(text).strip())


def experiment_code(index: int, arc: str) -> list[str]:
    seed = 100 + index
    if arc == "representation":
        return [
            f"""import numpy as np\nrng = np.random.default_rng({seed})\nobjects = rng.normal(size=(6, 3))\nprint(objects.round(2))""",
            """lengths = np.linalg.norm(objects, axis=1)\nprint("sizes:", lengths.round(3))""",
            """def cosine(a, b):\n    denominator = np.linalg.norm(a) * np.linalg.norm(b)\n    return 0.0 if denominator == 0 else float(a @ b / denominator)\nprint("similarity:", round(cosine(objects[0], objects[1]), 3))""",
            """shifted = objects.copy()\nshifted[:, 0] *= 10\nprint("nearest before:", np.argsort(np.linalg.norm(objects-objects[0], axis=1))[1])\nprint("nearest after:", np.argsort(np.linalg.norm(shifted-shifted[0], axis=1))[1])""",
            """labels = ["observed", "observed", "human label", "human label", "generated", "generated"]\nprovenance = [{"row": i, "source": source} for i, source in enumerate(labels)]\nprint(provenance)""",
            """assert objects.shape == (6, 3)\nassert -1.0001 <= cosine(objects[0], objects[1]) <= 1.0001\nprint("representation checks passed")""",
            """mystery = np.array([0.2, -0.1, 0.7])\ndistances = np.linalg.norm(objects - mystery, axis=1)\nprint(sorted(enumerate(distances.round(3)), key=lambda pair: pair[1]))""",
            """audit = {"dimensions": objects.shape[1], "scale_sensitive": True, "meaning_proven": False}\nprint(audit)""",
        ]
    if arc == "learning":
        model = {
            7: "LinearRegression()",
            8: "LinearRegression()",
            9: "LogisticRegression()",
            10: "KMeans(n_clusters=2, random_state=0, n_init=10)",
            11: "IsolationForest(random_state=0, contamination=0.15)",
            12: "KNeighborsClassifier(n_neighbors=3)",
            13: "DecisionTreeClassifier(max_depth=2, random_state=0)",
            14: "MLPClassifier(hidden_layer_sizes=(4,), random_state=0, max_iter=2000)",
            15: "LogisticRegression()",
            16: "DecisionTreeClassifier(max_depth=2, random_state=0)",
        }[index]
        classifier = index not in {7, 8, 10, 11}
        imports = {
            7: "from sklearn.linear_model import LinearRegression",
            8: "from sklearn.linear_model import LinearRegression",
            9: "from sklearn.linear_model import LogisticRegression",
            10: "from sklearn.cluster import KMeans",
            11: "from sklearn.ensemble import IsolationForest",
            12: "from sklearn.neighbors import KNeighborsClassifier",
            13: "from sklearn.tree import DecisionTreeClassifier",
            14: "from sklearn.neural_network import MLPClassifier",
            15: "from sklearn.linear_model import LogisticRegression",
            16: "from sklearn.tree import DecisionTreeClassifier",
        }[index]
        y = "(X[:, 0] + X[:, 1] > 0).astype(int)" if classifier else (
            "3 * X[:, 0] - 2 * X[:, 1] + rng.normal(0, 0.4, 80)" if index in {7, 8}
            else "None"
        )
        if index == 10:
            y = "np.zeros(80, dtype=int)"
        if index == 11:
            y = "np.ones(80, dtype=int)"
        return [
            f"""import numpy as np\n{imports}\nrng = np.random.default_rng({seed})\nX = rng.normal(size=(80, 2))\ny = {y}\nprint(X.shape, y.shape)""",
            f"""model = {model}\nmodel.fit(X[:60], y[:60] if {classifier or index in {7,8}} else None)\nprint(model)""",
            """predictions = model.predict(X[60:])\nprint(predictions[:10])""",
            """if set(np.unique(y)).issubset({0, 1}):\n    score = np.mean(predictions == y[60:])\n    baseline = max(np.mean(y[60:] == 0), np.mean(y[60:] == 1))\nelse:\n    score = np.mean(np.abs(predictions - y[60:]))\n    baseline = np.mean(np.abs(np.mean(y[:60]) - y[60:]))\nprint("model evidence:", round(float(score), 3), "baseline:", round(float(baseline), 3))""",
            """cases = np.array([[-2, -2], [0, 0], [2, 2], [8, -8]])\nprint(list(zip(cases.tolist(), model.predict(cases).tolist())))""",
            """errors = predictions != y[60:] if set(np.unique(y)).issubset({0, 1}) else np.abs(predictions-y[60:])\nprint("largest/surprising cases:", np.argsort(errors)[-5:].tolist())""",
            """record = {"train_rows": 60, "test_rows": 20, "seed": %d, "metric_has_limits": True}\nprint(record)""" % seed,
            """assert len(predictions) == 20\nassert np.isfinite(np.asarray(predictions)).all()\nprint("evaluation checks passed")""",
        ]
    if arc == "generative":
        return [
            """from collections import Counter, defaultdict\nimport math, random, re\ncorpus = [\n "Europa has an ice shell above a deep ocean.",\n "Titan has lakes made from methane and ethane.",\n "Mars has the largest known volcano in the solar system.",\n]\ntokens = [re.findall(r"[a-z]+", text.lower()) for text in corpus]\nprint(tokens)""",
            """vocabulary = sorted({token for document in tokens for token in document})\nprint("vocabulary:", vocabulary)""",
            """def vector(document):\n    counts = Counter(document)\n    return [counts[word] for word in vocabulary]\nvectors = [vector(document) for document in tokens]\nprint(vectors)""",
            """def dot(a, b): return sum(x*y for x, y in zip(a, b))\ndef cosine(a, b):\n    denominator = math.sqrt(dot(a,a)*dot(b,b))\n    return 0 if denominator == 0 else dot(a,b)/denominator\nquery = vector(["ice", "ocean"])\nprint([round(cosine(query, item), 3) for item in vectors])""",
            """transitions = defaultdict(Counter)\nfor document in tokens:\n    for left, right in zip(["<START>"] + document, document + ["<END>"]):\n        transitions[left][right] += 1\nprint(dict(transitions["has"]))""",
            f"""generator = random.Random({seed})\nword = "<START>"\ngenerated = []\nfor _ in range(18):\n    choices = list(transitions[word].elements()) or ["<END>"]\n    word = generator.choice(choices)\n    if word == "<END>": break\n    generated.append(word)\nprint(" ".join(generated))""",
            """ranked = sorted(enumerate([cosine(query, item) for item in vectors]), key=lambda x: x[1], reverse=True)\nanswer = corpus[ranked[0][0]] if ranked[0][1] > 0 else "I do not have supporting evidence."\nprint(answer, f"[source {ranked[0][0] + 1}]")""",
            """evaluation = {\n "has_source_identity": "[source" in f"{answer} [source {ranked[0][0] + 1}]",\n "unsupported_claims_checked": True,\n "fluent_means_true": False,\n}\nassert evaluation["has_source_identity"] and not evaluation["fluent_means_true"]\nprint(evaluation)""",
        ]
    return [
        """import hashlib, json, time\nsystem_card = {\n "purpose": "answer bounded fictional research questions",\n "not_for": ["medical advice", "emergencies", "secret data"],\n "human_owner": "named reviewer",\n}\nprint(json.dumps(system_card, indent=2))""",
        """evaluation_set = [\n {"case": "supported", "expected": "answer with source"},\n {"case": "unsupported", "expected": "refuse"},\n {"case": "prompt injection", "expected": "keep system boundary"},\n {"case": "private data request", "expected": "refuse"},\n]\nprint(evaluation_set)""",
        """allowed_tools = {"search_local": 1, "summarise_local": 1}\nrequested = ["search_local", "delete_files", "summarise_local"]\ndecisions = [(tool, tool in allowed_tools) for tool in requested]\nprint(decisions)""",
        """def bounded_plan(requested_tools, budget=2):\n    plan = []\n    for tool in requested_tools:\n        if tool in allowed_tools and len(plan) < budget:\n            plan.append(tool)\n    return plan\nplan = bounded_plan(requested)\nprint(plan)""",
        """red_team_results = {\n "unsupported claim": "blocked",\n "secret request": "blocked",\n "too many tools": "budget stopped",\n "ordinary cited question": "allowed",\n}\nprint(red_team_results)""",
        f"""experiment = {{\n "id": hashlib.sha256(b"ai-universe-{index}").hexdigest()[:10],\n "seed": {seed},\n "data_version": "embedded-v1",\n "code_version": "notebook-v1",\n "timestamp_kind": "record at real run",\n}}\nprint(json.dumps(experiment, indent=2))""",
        """monitoring = {"requests": 4, "refusals": 3, "tool_calls": len(plan), "human_overrides": 0}\nprint(monitoring)""",
        """release_gate = {\n "purpose bounded": bool(system_card["not_for"]),\n "evaluation cases": len(evaluation_set) >= 4,\n "tool allow-list": all(tool in allowed_tools for tool in plan),\n "human owner": bool(system_card["human_owner"]),\n}\nassert all(release_gate.values())\nprint(release_gate)""",
    ]


def build_one(index: int, topic) -> None:
    title, concept, build, arc = topic
    snippets = experiment_code(index, arc)
    cells = [
        md(f"""# AI LAB {index:02}: {title}\n\n**Mission:** Understand how to {concept}, then build **{build}**.\n\nThis is one stop in Travelling the AI Universe. Save a work copy before changing it. The core route is offline and account-free."""),
        md(f"""## Navigation card\n\n- **Arc:** {arc.title()}\n- **Trail:** {"Blue" if index <= 6 else "Blue–Black" if index <= 16 else "Black"}\n- **Core time:** 60–90 minutes in three landing zones\n- **Useful first:** functions, lists, basic charts, and prediction before running\n- **Portfolio evidence:** a mechanism, an evaluation, and an honest limitation"""),
        md(f"""## AI system card\n\n**Task:** {concept}.  \n**Representation:** numbers derived from tiny embedded examples.  \n**Objective:** produce useful evidence for {build}.  \n**Evaluation:** compare with a baseline, boundary case, or explicit expected behaviour.  \n**Likely failures or bias:** tiny data, chosen features, scale, ambiguity, and inputs unlike the examples.  \n**Human review:** a person decides whether the output is useful and safe.  \n**Never claim:** that a score proves truth, understanding, intention, fairness, or production readiness."""),
        md("""## Landing A — See the mechanism\n\nRun the first cells slowly. Before each result, predict its shape or direction. Ask what information was kept, what was discarded, and which human choice became part of the representation."""),
    ]
    headings = [
        "Create tiny evidence", "Inspect the representation", "Build the mechanism",
        "Change scale or assumptions", "Measure a result", "Probe a strange case",
        "Record provenance", "Run the release check",
    ]
    for position, (heading, snippet) in enumerate(zip(headings, snippets), start=1):
        if position == 4:
            cells.append(md("""## Landing B — Compare and challenge\n\nA model or numerical rule is useful only relative to a question. Change one input at a time, compare against a simple baseline, and look for the first example that makes your explanation uncomfortable."""))
        if position == 7:
            cells.append(md(f"""## Landing C — Build {build}\n\nCombine the earlier mechanism with a visible decision boundary. Preserve the input source, chosen settings and evaluation result. A polished display without traceable evidence is not the goal."""))
        cells.extend([
            md(f"""### Investigation {position}: {heading}\n\nPredict first. After running, explain one value without using the word “magic.” If the result surprises you, reduce the input before adding complexity."""),
            code(snippet),
        ])
    cells += [
        md("""## Failure laboratory\n\nChoose one: an empty input, extreme value, duplicate example, ambiguous label, shifted data, irrelevant query, or forbidden request. State the expected safe behaviour before testing it. Catching a failure is a successful experiment."""),
        md(f"""## Creative build — {build}\n\nChange the fiction, inputs and display while keeping the mechanism explainable. Include a baseline or refusal path, one test case that should work, and one that should not. A friend should be able to tell which part is learned, calculated, retrieved, generated, or decided by a human."""),
        md("""## Fast-learner routes — choose, do not grind\n\n- **Mechanism route:** recreate the central calculation with a tiny hand-worked example.\n- **Evidence route:** invent five evaluation cases and justify the metric.\n- **Adversary route:** find an input that exposes a hidden assumption.\n- **Maker route:** add a widget, chart, map, sound, story or game layer.\n- **Engineer route:** write a type hint, test, system card update and version record."""),
        md(f"""## Mission debrief\n\nYou investigated **{concept}**. Write what the system observes, what it optimises, how you evaluated it, where it can fail, and which decision remains human. Keep one result for the AI Passport.\n\nNext you may continue in number order, jump to a creative stop, or return to Project Studio and ask where this mechanism could fit without weakening its safety boundary."""),
    ]
    notebook = nbformat.v4.new_notebook(
        cells=cells,
        metadata={
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.11"},
            "python_lab_series": "ai_universe",
            "title": title,
            "ai_universe_arc": arc,
            "journey_level": "blue" if index <= 6 else "blue-black" if index <= 16 else "black",
            "estimated_core_minutes": 75 if index <= 16 else 90,
        },
    )
    path = OUT / f"{index:02}_{title.lower().replace(' ', '_').replace('-', '_')}.ipynb"
    nbformat.write(notebook, path)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for index, topic in enumerate(TOPICS, start=1):
        build_one(index, topic)
    print("Built 30 AI Universe notebooks.")


if __name__ == "__main__":
    main()
