"""One line about the real pain of deploying on a Friday."""

import hashlib
import os

EXPECTED_BYTES = 112
EXPECTED_SHA256 = "9fd4307e1cd0abf1d4e9cc9d4f3318e48833fbce62ad7d51d230ceb2dd2d1f5a"

LINE = (
    "Deployed Friday 4:59pm; Monday's standup is now a true-crime "
    "podcast where I'm both narrator and prime suspect."
)


def main() -> None:
    text = LINE + "\n"
    assert 1 <= len(LINE) <= 140, len(LINE)
    raw = text.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, len(raw)
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
