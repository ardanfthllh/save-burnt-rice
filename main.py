"""Save the Burnt Rice: A Three-Step Kitchen Rescue - a make.fun bounty entry.

Gate from the kit: /output/entry.txt is UTF-8 text of 1 to 280
characters. The brief adds: exactly three short steps in English to
rescue the edible top layer of freshly cooked rice whose bottom has
scorched, practical with a pot, lid, spoon, bowl, towel or stove
already at hand, keeping the rice fluffy rather than mushy, cutting
the burnt smell, and keeping charred bits out.

Why this order works in a real kitchen:
- Heat off first stops the crust from scorching further and sending
  more smoke up through the good rice.
- Never stirring or scraping is the whole trick: the burnt layer
  stays stuck to the pot instead of being folded through the top.
  Spooning only the pale rice and stopping 1 cm above the crust
  leaves a sacrificial buffer layer behind, so no char rides along.
- A clean damp towel under the lid gives the rising steam and burnt
  smell somewhere to go that is not the rice; five minutes is long
  enough to trap the smell, short enough that the rice stays hot.
  No added water, no re-steaming: either would turn the saved grains
  wet and mushy.
- Lifting the towel away (never wringing it over the bowl) and
  fluffing gently with a spoon separates grains without crushing.

Deterministic, standard library only, no network.
"""

import os

# Exactly three steps; each one earns its place against the brief.
STEPS = [
    "Off heat now; don't stir or scrape. Spoon only pale top rice "
    "into a bowl, stopping 1 cm above scorched crust.",
    "Cover bowl with clean damp towel, lid on top; rest 5 minutes "
    "so towel traps burnt smell.",
    "Lift towel away, fluff gently with spoon, serve fluffy and "
    "char-free.",
]


def render():
    lines = []
    for number, step in enumerate(STEPS, start=1):
        lines.append(f"{number}. {step}")
    return "\n".join(lines)


def validate(text):
    assert 1 <= len(text) <= 280, f"{len(text)} chars, gate is 1-280"
    assert len(STEPS) == 3, "exactly three steps"
    lines = text.split("\n")
    assert len(lines) == 3, "three lines, one step each"
    for number, line in enumerate(lines, start=1):
        assert line.startswith(f"{number}. "), f"step {number} missing"
    assert "don't stir or scrape" in text, "never mix in the crust"
    assert "1 cm above" in text, "buffer above the char"
    assert "5 minutes" in text, "timed towel rest"
    assert "http" not in text.lower(), "no links"
    assert all(ch.isprintable() or ch == "\n" for ch in text)
    return text


def main():
    # INPUT_DIR is accepted for harness compatibility; this entry
    # needs no input data and never deletes anything.
    _input_dir = os.environ.get("INPUT_DIR", "/input")
    text = validate(render())
    directory = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"Wrote {len(text)} chars, {len(text.split())} words to {path}")
    print(text)


if __name__ == "__main__":
    main()
