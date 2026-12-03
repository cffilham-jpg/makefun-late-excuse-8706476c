"""Write and validate a single meeting-lateness excuse as UTF-8 text.
The goose's bread-only negotiation gives a concrete, absurd final punchline.
"""

import hashlib
import os
import tempfile
from pathlib import Path

TEXT = 'A goose held my street hostage for twenty minutes and it only negotiated in bread.'
CHAR_LIMIT = 199


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    for candidate in (Path("/output"), Path("out")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return Path(tempfile.mkdtemp(prefix="makefun-late-excuse-8706476c-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != TEXT:
        raise ValueError("Content check failed: entry.txt differs from TEXT")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("Length check failed: expected 1 to 199 characters")
    if text.endswith("\n"):
        raise ValueError("Newline check failed: entry.txt ends with a newline")
    if text != text.strip():
        raise ValueError("Whitespace check failed: entry.txt has edge whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(TEXT.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
