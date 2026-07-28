"""Build worked-example companions for Foundations and Expeditions only."""

from __future__ import annotations

from pathlib import Path

import nbformat


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "notebooks" / "worked_examples"


def md(text: str):
    return nbformat.v4.new_markdown_cell(text.strip())


def code(text: str):
    return nbformat.v4.new_code_cell(text.strip())


def worked_code(series: str, n: int) -> str:
    if series == "master":
        if n in {1, 2, 3, 4, 5, 6, 7, 8}:
            return '''name = "Nova"
numbers = [2, 4, 6, 8]
if len(name) > 3:
    print(f"{name} has {sum(numbers)} signal points")
for number in numbers:
    print(number, number * number)'''
        if n in {9, 11, 12, 13, 14, 15}:
            return '''def caesar(text, shift):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return "".join(
        alphabet[(alphabet.index(char) + shift) % 26]
        if char in alphabet else char
        for char in text.upper()
    )

secret = caesar("MEET AT NOON!", 5)
print(secret, caesar(secret, -5))'''
        if n in {16, 17, 18}:
            return '''import numpy as np
grid = np.zeros((8, 8), dtype=int)
for row in range(8):
    grid[row, row] = 1
print(grid)
print("shape:", grid.shape, "bright cells:", int(grid.sum()))'''
        if n in {19, 20, 21}:
            return '''import pandas as pd
data = pd.DataFrame({"place": ["Mars", "Europa", "Mars"], "score": [3, 9, 7]})
print(data.groupby("place")["score"].mean())'''
        if n in {22, 23, 24}:
            return '''def countdown(n):
    if n == 0:
        return [0]
    return [n] + countdown(n - 1)

print(countdown(5))'''
        if n == 25:
            return '''from sklearn.neighbors import KNeighborsClassifier
model = KNeighborsClassifier(n_neighbors=1)
model.fit([[0], [10]], ["cold", "hot"])
print(model.predict([[2], [8]]))'''
        if n == 26:
            return '''project = {"name": "Creature Almanac", "first_feature": "list creatures"}
print(project)'''
        return '''def make_codename(first, number):
    return f"{first.upper()}-{number:02d}"

print(make_codename("nova", 7))'''

    if n in {1, 2, 3, 4, 5, 6}:
        return '''from pathlib import Path
import re
text = "  Signal A7 arrived at the moon library.  "
words = re.findall(r"[A-Za-z]+", text.lower())
path = Path("worked_signal.txt")
path.write_text("\\n".join(words), encoding="utf-8")
print(path.read_text(encoding="utf-8").splitlines())'''
    if n in {7, 8, 9, 17, 18, 19, 20, 21, 22, 23, 30}:
        return '''import pandas as pd
data = pd.DataFrame({"planet": ["Mars", "Mars", "Europa"], "score": [3, 7, 9]})
data["score"] = pd.to_numeric(data["score"])
print(data.groupby("planet")["score"].mean())
print(data.sort_values("score", ascending=False))'''
    if n in {10, 11, 12}:
        return '''import ipywidgets as widgets
slider = widgets.IntSlider(description="signal", min=0, max=10, value=4)
print(slider.description, slider.value)'''
    if n in {13, 14, 15, 16}:
        return '''import requests
fallback = {"status": "offline sample", "value": 7}
try:
    response = requests.get("https://example.invalid", timeout=0.2)
    result = response.json()
except requests.RequestException:
    result = fallback
print(result)'''
    if n in {24, 25}:
        return '''from functools import lru_cache
@lru_cache
def ways(n):
    return 1 if n < 2 else ways(n - 1) + ways(n - 2)
print(ways(10))'''
    if n == 26:
        return '''from dataclasses import dataclass
@dataclass
class Creature:
    name: str
    energy: int
print(Creature("moth", 7))'''
    if n == 27:
        return '''def is_valid_age(age):
    return isinstance(age, int) and 0 <= age <= 120
assert is_valid_age(8) and not is_valid_age(-1)
print("boundary tests passed")'''
    if n == 28:
        return '''app_source = """import streamlit as st
st.title('Mission board')
st.write('A small interface can call reusable functions.')
"""
print(app_source)'''
    return '''from sklearn.tree import DecisionTreeClassifier
model = DecisionTreeClassifier(max_depth=1, random_state=0)
model.fit([[0], [1], [2], [3]], ["low", "low", "high", "high"])
print(model.predict([[1.5], [2.5]]))'''


def main() -> None:
    for series, expected in (("master", 29), ("expeditions", 30)):
        source_dir = ROOT / "notebooks" / series
        target_dir = OUT / series
        target_dir.mkdir(parents=True, exist_ok=True)
        paths = sorted(source_dir.glob("*.ipynb"))
        if len(paths) != expected:
            raise ValueError(f"{series}: expected {expected}, found {len(paths)}")
        for source in paths:
            n = int(source.stem.split("_", 1)[0])
            notebook = nbformat.read(source, as_version=4)
            notebook.cells.extend([
                md(f"""## Worked pathway — one possible solution

This companion is aligned with `{source.name}`. It shows one reasonable route,
not a marking template. Different names, data, decomposition and style can be
equally good."""),
                code(worked_code(series, n)),
                md("""### How to use this reference

Predict first, then compare the pathway with your own work. Change one value so
the example belongs to your story. Copy only the smallest useful idea into a
work copy; do not replace your experiment just because this reference looks
different."""),
            ])
            notebook.metadata["python_lab_worked_example"] = True
            notebook.metadata["worked_example_source"] = f"notebooks/{series}/{source.name}"
            notebook.metadata["worked_example_scope"] = "Foundations and Expeditions only"
            nbformat.write(notebook, target_dir / source.name)
    print("Built 29 Foundations and 30 Expeditions worked examples.")


if __name__ == "__main__":
    main()
