"""Write the competition entry using Python 3.13's standard library."""

import os
from pathlib import Path


ENTRY = (
    "Sizzle crushed dried shrimp in butter until crisp, then pour it over "
    "instant noodles for coral crunch and broth with the deep sweetness of "
    "roasted prawns."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
