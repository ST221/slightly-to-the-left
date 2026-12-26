"""What a houseplant says about the holiday it did not survive."""

import os
from pathlib import Path

EXCUSE = (
    "I died on day four, which you'd know if you had turned the camera slightly left "
    "during even one of your nightly video calls to the cat."
)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(EXCUSE, encoding="utf-8")
