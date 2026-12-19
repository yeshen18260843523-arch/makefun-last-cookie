"""The last Christmas cookie, adopted.

Short, warm, family-friendly: the excuse reframes eating as rescue.
Nobody argues with preventing loneliness at Christmas.
"""

from pathlib import Path as _P

excuse = (
    "The last cookie looked lonely, so I adopted it into my stomach "
    "before it could feel left out."
)

if __name__ == "__main__":
    if len(excuse) > 120:
        raise ValueError(f"excuse is {len(excuse)} chars; plate limit is 120")
    if "http" in excuse.lower() or "www." in excuse.lower():
        raise ValueError("no links at the Christmas table")
    print(excuse)
    try:
        out_dir = _P("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(excuse + "\n", encoding="utf-8")
    except OSError:
        pass
