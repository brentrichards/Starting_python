# Tutor notebook guide

This is the tutor's quick reference for Python Lab. It describes observable
success and gives representative answers where a concrete answer helps. The
examples are not marking templates: valid Python programs can look very
different.

For a quick review, ask:

1. Does the program run and do what the learner intended?
2. Does it demonstrate the notebook's principal idea?
3. Can the learner explain one prediction, choice, or repair?

Automated checks may test behaviour, types, lengths, ranges, shapes, or
invariants. Creative work should be reviewed using the **Look for** notes and a
short conversation.

## 00 — Before You Begin: Using JupyterLab

**Main ideas:** navigating the local JupyterLab interface, cells, kernels,
saving, interruption, restart, and clean shutdown.

**Look for:** the learner can open a notebook, run and edit a cell, save a copy
in `my_work`, explain that a kernel holds temporary memory, and finish by
saving, shutting down JupyterLab, and only then closing PowerShell.

The notebook contains a clearly separate **Google Colab** section. For Colab,
look for understanding of the browser-based notebook area, Runtime connection,
Files panel, saving a copy to Drive, temporary runtime memory, and
“Disconnect and delete runtime”. Do not tell the learner to close PowerShell
when they are using Colab.

**Useful prompt:** “Which things are saved in the notebook file, and which things
exist only in the current Python kernel or Colab runtime?”

## 00 — Start Here: Save and Choose Your Route

**Main ideas:** safe copies, running cells, choosing a route.  
**Look for:** a working copy outside `notebooks/master/` and confidence using
Shift+Enter. There is no model answer.  
**Ask:** "Where will your experiments be saved?"

## 01 — Welcome to the Python Laboratory

**Main ideas:** cells, output, variables, notebook state.  
**Look for:** three named values in one readable sentence; wording should vary.

```python
creature = "clockwork raven"
place = "the moon library"
object_found = "a glowing key"
print(f"The {creature} found {object_found} inside {place}.")
```

**Ask:** "Which parts change when one variable changes?"

## 02 — The Talking Calculator

**Main ideas:** variables, arithmetic, order of operations, `//`, `%`, f-strings.  
**Look for:** named inputs, suitable operators, and explained output.

```python
coins, explorers = 53, 6
print(f"Each gets {coins // explorers}; {coins % explorers} remain.")
```

**Ask:** "Why are `//` and `%` both useful here?"

## 03 — Words Are Data

**Main ideas:** strings, indexes, slices, methods, `len`.  
**Look for:** one chosen message transformed in all requested ways.

```python
message = "Meet at the observatory"
print(message.upper())
print(message[:5])
print(len(message))
```

**Ask:** "Does a space count as a character?"

## 04 — Choose Your Own Path

**Main ideas:** Boolean conditions, branches, colons, indentation.  
**Look for:** three reachable, correctly indented paths tested with several
inputs.

```python
dragon_mood = "sleepy"
if dragon_mood == "friendly":
    print("The dragon opens the door.")
elif dragon_mood == "sleepy":
    print("You tiptoe past.")
else:
    print("The dragon guards the door.")
```

**Ask:** "What input makes each branch run?"

## 05 — Bug Detective

**Main ideas:** tracebacks, syntax, spelling, indentation, one repair at a time.  
**Look for:** a two-path program tested both ways and an explanation that
indentation groups instructions. Do not require particular wording.  
**Ask:** "Could the cause be just before the line Python mentioned?"

## 06 — Loops and Impossible Patience

**Main ideas:** `for`, `range`, accumulation, conditions, safe `while` loops.  
**Look for:** genuine repetition; a `while` loop must move toward stopping.

```python
for number in range(1, 21):
    if number % 2 == 0:
        print(number)

total = 0
for number in range(1, 101):
    total += number
print(total)
```

**Ask:** "What are the first and last values in this `range`?"

## 07 — Invent Your Own Commands

**Main ideas:** functions, parameters, arguments, return values.  
**Look for:** a function called more than once with different arguments.

```python
def describe_planet(name, moons):
    return f"{name} has {moons} mysterious moons."

print(describe_planet("Bloop", 3))
print(describe_planet("Echo", 8))
```

**Ask:** "What is the recipe, and what are its ingredients?"

## 08 — The Explorer's Backpack

**Main ideas:** lists, indexing, mutation, iteration, random choice.  
**Look for:** five items printed by a loop with numbering. Zero- or one-based
numbering is acceptable if explained.

```python
supplies = ["rope", "moon map", "snacks", "torch", "translator"]
for number, item in enumerate(supplies, start=1):
    print(f"{number}. {item}")
```

## 09 — Decoder Rings and Dictionaries

**Main ideas:** keys, values, lookup, fallbacks, character transformation.  
**Look for:** four or more pairs and deliberate handling of unmapped characters.

```python
ring = {"a": "n", "n": "a", "b": "o", "o": "b"}
message = "a boat!"
print("".join(ring.get(character, character) for character in message))
```

**Ask:** "Why is `.get(character, character)` useful?"

## 10 — Randomness, Dice, and Unfair Games

**Main ideas:** random choice, seeds, trials, counts, evidence.  
**Look for:** 100 two-dice rolls counted and a comparison of 2, 7, and 12.
Usually 7 occurs more: six ordered combinations make 7, versus one each for 2
and 12.  
**Ask:** "What would a larger experiment improve?"

## 11 — Caesar's Secret Messages

**Main ideas:** positions, modular arithmetic, wrapping, inverse operations.  
**Look for:** punctuation preserved and decoding that restores the message.

```python
assert caesar_decode(caesar_encode("MEET AT 8!", 5), 5) == "MEET AT 8!"
```

Shifts 26, 27, and -1 behave like 0, 1, and 25 respectively.

## 12 — Crack the Cipher

**Main ideas:** brute force, scoring, evidence, ambiguity.  
**Look for:** all shifts tried, candidates displayed or ranked, and human
checking. Short messages may be ambiguous. Do not require one scoring formula.  
**Ask:** "What evidence makes one candidate look like ordinary language?"

## 13 — The Vigenère Machine

**Main ideas:** repeating keys, modular arithmetic, reversible transformations.  
**Look for:** the key applied to letters and successful round-trip decoding.

```python
message = "MEET AT THE LIBRARY!"
secret = vigenere_encode(message, "MOON")
assert vigenere_decode(secret, "MOON") == message
```

Function names may differ; the invariant matters.

## 14 — How Computers Store Secrets

**Main ideas:** Unicode, binary, `ord`, `chr`.  
**Look for:** text converted to numbers and reconstructed.

```python
word = "Moon"
numbers = [ord(character) for character in word]
assert "".join(chr(number) for number in numbers) == word
```

**Ask:** "Is numeric representation the same as secrecy?"

## 15 — Build a Codebreaker Game

**Main ideas:** functions, strings, loops, conditions, state, feedback.  
**Look for:** consistent feedback, repeated attempts, and a stopping rule.
Different lengths, scores, and themes are valid extensions.  
**Check:** identical guesses get full-match feedback; unrelated guesses get
no-match feedback; feedback format remains consistent.

## 16 — Pixel Art with Numbers

**Main ideas:** grids, coordinates, numeric colours, array display.  
**Look for:** an 8×8 grid, several deliberate values, and an explainable design.
Artistic appearance is not correctness.  
**Ask:** "Which pair of numbers identifies one square?"

## 17 — Inside a Digital Image

**Main ideas:** RGB triples, channels, coordinates, simple filters.  
**Look for:** dark background, bright moon, stars, values from 0–255.  
**Check:** intended dimensions and three channels; editing one channel changes
only that component.

## 18 — Make Some Noise

**Main ideas:** sampled waves, arrays, frequency, concatenation, playback.  
**Look for:** at least two distinguishable notes combined.  
**Check:** finite samples, safe amplitude, expected duration.  
**Ask:** "What changes in the plotted wave when frequency increases?"

## 19 — Data Detective

**Main ideas:** DataFrames, filtering, sorting, summaries, categories.  
**Look for:** a valid added row and one question answered from the table.  
**Check:** row count increases by one; filtered rows meet the condition;
summaries use the intended column.

## 20 — Pictures That Explain Numbers

**Main ideas:** chart choice, axes, labels, scales, honest communication.  
**Look for:** five matching categories and values, title, labels, and a justified
chart type. Do not require visual similarity.  
**Ask:** "Does order represent time? If not, why might bars be clearer?"

## 21 — The Probability Laboratory

**Main ideas:** simulation, trials, counts, estimation, sample size.  
**Look for:** a clear question, repeated trials, counts, and an evidence-based
conclusion.  
**Check:** counts sum to the trial count and every outcome is allowed.

## 22 — Fractals and Recursive Thinking

**Main ideas:** recursion, base cases, self-similarity, computational growth.  
**Look for:** a stopping case, smaller recursive calls, and an observation about
depth.  
**Check:** depth zero stops; moderate depths finish; greater depth makes more
elements.

## 23 — Build a Maze Explorer

**Main ideas:** grids, state, positions, legal moves, boundaries.  
**Look for:** equal-length rows, valid start, uncrossable walls, and a route.  
**Check:** illegal moves preserve position; legal moves change it once; the
explorer remains inside the grid.

## 24 — Conway's Game of Life

**Main ideas:** neighbours, local rules, generations, emergence.  
**Look for:** updates calculated from the previous generation, not in place.  
**Check:** dimensions and binary cells are preserved; a 2×2 block is stable; a
known oscillator returns after its period.

## 25 — Teach a Computer to Guess

**Main ideas:** features, labels, fitting, prediction, limited data.  
**Look for:** a new example that challenges predictions and an explanation that
the model learns only from supplied examples. Do not require a particular
prediction after the data changes.

## 26 — Invent Your Own Python Project

**Main ideas:** project choice, decomposition, iteration, testing.  
**Look for:** a name, one-sentence purpose, and a small first step.

- **Works:** one interesting piece runs or yields useful evidence.
- **Uses ideas:** the learner identifies a Python idea they used.
- **Tests and changes:** they tried it and made or proposed a change.
- **Explains:** they describe one choice or difficulty.

There is deliberately no model answer for the capstone.

## 27 — Python Toolboxes and Scripts

**Main ideas:** standard-library and third-party imports, modules, reload,
separate scripts, arguments and subprocess output.  
**Look for:** a learner-created module with at least one function, imported and
called from another cell or script. The important idea is the boundary between
reusable code and code that launches a particular task.

**Check:** the module can be imported from a fresh process; a changed module is
reloaded deliberately; the separate script's exit code and output are inspected.

**Ask:** “Which code is the toolbox, and which code chooses what job to do?”

## Later regions

Use [the Grand Journey adult guide](grand_journey_guide.md) for Passport Gates,
session pacing, the Engineering Bridge, World Tour and Project Studio. Those
regions are assessed through behaviour, evidence and explanation rather than
source-text matching.

## Marking and automated feedback policy

Reference material is not a source-text answer key. Appropriate checks include:

- results for examples and edge cases;
- type, shape, length, and allowed range;
- invariants such as decode(encode(message)) equalling `message`;
- simulation counts summing to the number of trials; and
- deterministic checks using a local random generator or fixed seed.

Avoid requiring identical variable names, loop style, decomposition, formatting,
creative prose, uncontrolled random results, visual or audio similarity, or one
specific solution to an investigation. Failure messages should describe the
expected behaviour without revealing a complete solution.
