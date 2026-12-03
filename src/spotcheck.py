"""Blind hand check of the verifier.

    python -m src.spotcheck make      # write data/spotcheck_human.md (no verdicts shown)
    python -m src.spotcheck compare   # after a person fills the "Người chấm" column

Rows: the same 25 lines as data/spotcheck_claude.md, random.Random(19).sample(range(200), 25).
"""
import json
import random
import re
import sys
from pathlib import Path

from src.env import describe
from src.verifier import verify

RAW = Path("data/raw.jsonl")
SHEET = Path("data/spotcheck_human.md")


def sample_rows():
    rows = [json.loads(line) for line in RAW.read_text(encoding="utf-8").splitlines() if line.strip()]
    return [(i + 1, rows[i]) for i in sorted(random.Random(19).sample(range(len(rows)), 25))]


def make():
    lines = [
        "# Chấm tay đối chiếu verifier (người chấm)", "",
        "Cùng 25 dòng với `data/spotcheck_claude.md`. **Không mở bảng đó và không chạy verifier trước khi chấm xong.**",
        "Với mỗi dòng: đọc luật, xem ai ngồi ghế nào, ghi `P` nếu thoả **tất cả** luật, `F` nếu vi phạm ít nhất một luật.",
        "Chấm xong chạy `python -m src.spotcheck compare` để so với verifier.", "",
        "- Người chấm: `[Họ tên]`",
        "- Thời gian chấm: `[...]`", "",
        "| # | Raw line | Task / sample | Luật | Câu trả lời (ghế 1→5) | Người chấm (P/F) | Ghi chú |",
        "| --: | --: | --- | --- | --- | :-: | --- |",
    ]
    for k, (line, row) in enumerate(sample_rows(), 1):
        rules = "<br>".join(describe(c) for c in row["task"]["constraints"])
        order = row["response"].split(":", 1)[1].strip()
        seats = " · ".join(f"{s}:{p.strip()}" for s, p in enumerate(order.split(","), 1))
        lines.append(f"| {k} | {line} | {row['task_id']} / {row['sample_idx']} | {rules} | {seats} |  |  |")
    SHEET.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {SHEET}")


def compare():
    marks = re.findall(r"^\| (\d+) \| (\d+) \|.*\| ([PFpf ]*) \|[^|]*\|$", SHEET.read_text(encoding="utf-8"), re.M)
    rows = dict(sample_rows())
    blank = [k for k, _, m in marks if not m.strip()]
    if len(marks) != 25 or blank:
        sys.exit(f"Sheet not finished: {len(marks)} rows read, blank: {', '.join(blank) or '-'}")
    agree, diff = 0, []
    for k, line, mark in marks:
        row = rows[int(line)]
        v = verify(row["task"], row["response"])["verdict"][0]
        if mark.strip().upper() == v:
            agree += 1
        else:
            diff.append(f"#{k} (raw line {line}): person {mark.strip().upper()}, verifier {v}")
    print(f"Agreement: {agree}/25")
    print("\n".join(diff) or "No disagreements.")


if __name__ == "__main__":
    {"make": make, "compare": compare}[sys.argv[1] if len(sys.argv) > 1 else "make"]()
