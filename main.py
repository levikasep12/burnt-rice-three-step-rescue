"""Write exactly three steps to rescue the top layer of scorched rice.

Deterministic, standard library only. Writes the fixed steps to
/output/entry.txt (the harness path), creating the directory first so
nothing depends on the current working directory.
"""

from pathlib import Path

TEXT = (
    "1. Do not stir: spoon only the pale top rice into a clean bowl, "
    "leaving dark grains and crust behind. "
    "2. Lay white bread on the rice, cover, and rest 10 minutes to "
    "absorb the smoke. "
    "3. Remove the bread, fluff with a fork, add butter "
    "and lemon zest, and serve at once."
)


def check(text: str) -> str:
    """Fail loudly rather than emit text outside the 1-280 gate."""
    if not 1 <= len(text) <= 280 or not text.strip():
        raise ValueError("text must be 1-280 characters")
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(TEXT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
