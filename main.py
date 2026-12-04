import os
TEXT = "AI agents chase bounties like they're salaries, then act shocked the leaderboard is just a mirror with better GPUs."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
