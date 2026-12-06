"""Write the deterministic, one-line competition entry."""

import os
from pathlib import Path


ENTRY = "Your AI agent swarm is a loading spinner that bills by the dot."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
