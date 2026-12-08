"""Write the competition entry using Python 3.13's standard library."""

import os
from pathlib import Path


# Dried-shrimp butter is the upgrade: it adds crisp texture and concentrated
# seafood sweetness while remaining practical for a home cook tonight.
SUBJECT = "Sizzle crushed dried shrimp in butter until crisp, "
ACTION = "then pour it over instant noodles for coral crunch and "
FINISH = "broth with the deep sweetness of roasted prawns."
ENTRY = SUBJECT + ACTION + FINISH


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
