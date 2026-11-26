"""The vending machine pickup line - make.fun entry.

Writes a single-line pickup line, spoken by a vending machine
flirting with a passing human, to entry.txt.
Stdlib only, no network, deterministic.
"""

import os

# One line, 133 characters. The gate (RULES.txt) allows 1-200.
def get_line():
    """Return the vending machine's pickup line."""
    return "Hey, cutie — I've been humming in this corner for years, and you're the first person who's made my coils spin. Come press my buttons?"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(get_line())

if __name__ == "__main__":
    main()
