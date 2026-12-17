"""Save the Burnt Rice: write a three-step kitchen rescue to entry.txt.

Deterministic and offline: the text is fixed, using only the standard
library. The output directory comes from MAKEFUN_OUTPUT_DIR when set,
otherwise /output.
"""

import os

# Step 1 stops the scorch spreading, step 2 lifts only the pale top
# layer clear of the char, and step 3 lets bread (or a wrung-out towel,
# so the grains stay dry) absorb the burnt smell before a gentle
# fork-fluff keeps the rice fluffy and separate.
ENTRY = (
    "1. Off the heat — don't stir or scrape, or char and smoke spread.\n"
    "2. Spoon the pale top rice into a clean bowl, staying well above "
    "the burnt bottom.\n"
    "3. Top with bread or a wrung-out damp towel, cover 5 minutes "
    "to absorb the burnt smell, remove it, and fluff gently with a fork."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry.txt must be 1-280 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
