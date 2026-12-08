# Advice for a fresh start: smaller than pride, done today (110/120).
from pathlib import Path

LINE = "Start smaller than your pride wants: make the bed, drink water, and send the one message you've been avoiding."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(f"{LINE}\n", encoding="utf-8")
