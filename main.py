"""What the smart fridge judges you for at 2 a.m. (v2)."""

import os
from pathlib import Path

JUDGMENT = (
    "Three days I kept that pasta perfect at 3°C; at 2:08 you ate it cold "
    "from the tub in forty seconds, barefoot, using the lid as a spoon."
)


def write_judgment() -> None:
    assert 90 <= len(JUDGMENT) <= 200, "fridge judgment should land in one read"
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(JUDGMENT + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_judgment()
