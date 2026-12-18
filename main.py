"""An excuse for the empty cookie plate, suitable for all ages.

The speaker casts themselves as the cookie's bodyguard, which is
the only defence available when the crumbs are still on your chin.
"""

from pathlib import Path as _Path

LIMIT = 120

excuse = (
    "I ate the last cookie to protect it from Santa's reindeer, "
    "who have no self-control and eight tiny alibis."
)


def bake_check(candidate: str) -> str:
    if len(candidate) > LIMIT:
        raise ValueError(f"{len(candidate)} chars overflows the {LIMIT} limit")
    lowered = candidate.lower()
    for forbidden in ("http", "www.", ".com"):
        assert forbidden not in lowered, "no links at the cookie table"
    # The alibi arithmetic has to balance: eight reindeer, eight
    # alibis. Lose either number and the closer stops clicking shut.
    if "eight tiny alibis" not in candidate or "reindeer" not in lowered:
        raise ValueError("the reindeer must keep their eight alibis")
    return candidate


def serve() -> None:
    line = bake_check(excuse)
    folder = _Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    _Path(folder, "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    serve()
