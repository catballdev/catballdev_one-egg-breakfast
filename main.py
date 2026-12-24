"""Deterministic runner that publishes the competition entry to entry.txt."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set and non-empty, otherwise /output."""
    configured_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured_dir) if configured_dir else Path("/output")


def main() -> None:
    """Copy line.txt verbatim to entry.txt with world-readable permissions."""
    # Read relative to this file so running from another working directory still works.
    source_path = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    target_path = output_dir / "entry.txt"
    # Copy raw bytes verbatim to preserve UTF-8 encoding and trailing newline.
    target_path.write_bytes(source_path.read_bytes())
    # Set explicit 0644 permissions so any grading process can read entry.txt regardless of umask.
    target_path.chmod(0o644)


if __name__ == "__main__":
    main()
