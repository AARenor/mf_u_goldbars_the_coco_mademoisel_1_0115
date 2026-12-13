"""Write the make.fun entry text to the configured output directory."""

import os
import sys
from pathlib import Path

TEXT = "The hot-sauce bottle, rinsed twice, holds 10 ml. Orange 6, bergamot 4, rose 6, jasmine 3, lychee 3, patchouli 5, vetiver 3, vanilla 2, musk 2 drops, in that order. Top up with perfumer's alcohol. Wait two days in a drawer, next to the batteries."

assert 1 <= len(TEXT) <= 280, "entry text length is out of range"

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if output_dir is None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
target_dir = Path(output_dir)
target_dir.mkdir(parents=True, exist_ok=True)
(target_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
print(len(TEXT), file=sys.stderr)
