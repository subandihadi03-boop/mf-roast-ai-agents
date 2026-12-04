import os
from pathlib import Path

OUTPUT_DIR = "/output"
ENTRY_NAME = "entry.txt"
ROAST = "AI agents chase bounties like they're salaries, then act shocked the leaderboard is just a mirror with better GPUs."


def write_atomic(target, text):
    # temp file + rename so a crash never leaves a half-written entry
    tmp = target.with_name(target.name + ".tmp")
    tmp.write_bytes(text.encode("utf-8"))
    os.replace(tmp, target)


def main(out_dir=OUTPUT_DIR):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    target = out / ENTRY_NAME
    write_atomic(target, ROAST)
    return target


if __name__ == "__main__":
    main()
