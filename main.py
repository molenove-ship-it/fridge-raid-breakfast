#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest - make.fun entry (program/v1).

Writes one complete recipe for a 10-minute, high-protein breakfast a student
can cook from a basic fridge to entry.txt (next to this file, the authoritative
copy) and to /output/entry.txt (the gate path). Deterministic: no input, no
network, no randomness.
"""
import os

ENTRY = """Golden Raid Skillet

A crispy one-pan breakfast built from whatever the fridge gives up \u2014 ready in 10 minutes, washed up in one pan.

Serves 1 \u00b7 10 minutes \u00b7 ~21 g protein

Ingredients
- 2 eggs
- 1 slice of bread, torn into bite-size pieces
- 1 handful (about 80 g) frozen mixed veg
- 2 tbsp Greek yogurt, plus a spoonful to serve
- 1 tbsp oil or a knob of butter
- Salt, pepper, and a pinch of chilli flakes or hot sauce

Steps
1. Heat the oil in a pan over a medium heat. Tip in the frozen veg and fry for 2 minutes, until thawed and sizzling.
2. Beat the eggs with the yogurt, salt, and pepper, then pour over the veg.
3. Scatter the bread over the top and press it gently into the egg. Cook for 2\u20133 minutes, until the egg is set underneath.
4. Flip in sections with a spatula and cook 1 minute more, until golden and crisp at the edges.
5. Slide onto a plate, top with the extra yogurt and hot sauce, and eat straight away."""


# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 1000
# characters, not whitespace-only. Fail loudly here instead of submitting
# a recipe the gate would reject.
if not 1 <= len(ENTRY) <= 1000:
    raise ValueError(f"entry must be 1-1000 characters, got {len(ENTRY)}")
if not ENTRY.strip():
    raise ValueError("entry must not be whitespace-only")
# The judge brief needs a complete recipe, not just a valid length: a catchy
# name, an ingredient list with amounts, numbered steps in order, and a
# rough protein figure per serving. Check the parts are all present.
if "Ingredients" not in ENTRY or "Steps" not in ENTRY:
    raise ValueError("entry must carry an Ingredients list and numbered Steps")
if not any(line.startswith(f"{n}. ") for n in (1, 2, 3) for line in ENTRY.splitlines()):
    raise ValueError("entry steps must be numbered in order")
if "protein" not in ENTRY.lower():
    raise ValueError("entry must state a protein figure per serving")


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    # /output FIRST: the gate reads /output/entry.txt. In the grader /bot
    # is read-only, so the local copy is best effort only — it must never
    # be able to fail the run.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    written = []
    try:
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
        written.append(os.path.join(here, "entry.txt"))
    except OSError:
        pass
    # Read back every copy we wrote and fail loudly if one differs: a
    # silent partial write would hand the gate a different recipe.
    for path in ["/output/entry.txt"] + written:
        with open(path, encoding="utf-8") as f:
            if f.read() != ENTRY:
                raise ValueError(f"read-back mismatch in {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
