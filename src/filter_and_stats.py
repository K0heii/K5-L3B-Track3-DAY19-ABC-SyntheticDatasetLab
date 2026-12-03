"""Regrade raw responses, remove duplicates, and write reproducible statistics."""

import argparse
import math
from collections import Counter
from importlib import import_module
from pathlib import Path

from src.pipeline_io import DEFAULT_DATA_DIR, atomic_text, configure_cli_output, read_rows, write_row


FAIL_CODES = (
    "EMPTY", "PARSE_ERROR", "MULTIPLE_ANSWERS", "INVALID_NAMES", "CONSTRAINT_VIOLATED",
)


def grade(verifier, task, response):
    result = verifier.verify(task, response)
    if not isinstance(result, dict) or not isinstance(result.get("reason"), str):
        raise ValueError("verify() phải trả về dict với verdict và reason.")
    verdict, reason = result.get("verdict"), result["reason"]
    code = reason.partition(":")[0].strip()
    if (verdict, code) != ("PASS", "OK") and (
        verdict != "FAIL" or code not in FAIL_CODES
    ):
        raise ValueError(f"Verifier trả kết quả ngoài contract: {verdict!r}, {reason!r}")
    return verdict, reason, code


def verifier_version(verifier):
    version = getattr(verifier, "VERSION", None)
    if type(version) not in (int, str) or not str(version).strip():
        raise ValueError(f"{verifier.__name__} cần khai báo VERSION.")
    return str(version)


def load_verifier(module_name):
    verifier = import_module(module_name)
    verifier_version(verifier)
    if not callable(getattr(verifier, "verify", None)):
        raise ValueError(f"{module_name} cần cung cấp verify(task, response).")
    return verifier


def task_for(row, reset):
    if "task" in row:
        task = row["task"]
        if not isinstance(task, dict):
            raise ValueError("task phải là dict.")
        return task
    if reset is None:
        from src.env import reset
    dimensions = {key: row[key] for key in ("n", "m") if key in row}
    task, prompt = reset(row["seed"], **dimensions)
    if prompt != row["prompt"]:
        raise ValueError("Prompt dựng lại từ seed khác prompt trong raw.jsonl.")
    return task


def render_stats(task_verdicts, removed, kept_count, runs, transitions, current, baseline,
                 guess_rates=()):
    total = sum(runs.values())
    passed = sum(count for (_, verdict), count in transitions.items() if verdict == "PASS")
    groups = Counter(frozenset(verdicts) for verdicts in task_verdicts.values())
    lines = [
        "# Thống kê dataset xếp chỗ", "",
        f"- Verifier hiện tại: `{current}`",
        f"- Tổng số task: {len(task_verdicts)}",
        f"- Tổng lượt: {total}",
        f"- PASS trước dedupe: {passed}/{total} ({passed / total:.1%})",
    ]
    if guess_rates:
        # num_solutions / n! = chance that a uniformly random seating passes the task
        lines.append(f"- Mốc đoán ngẫu nhiên (trung bình số nghiệm / n!): "
                     f"{sum(guess_rates) / len(guess_rates):.1%}")
    lines += [
        f"- Giữ sau dedupe: {kept_count}",
        f"- Tổng số bị loại: {total - kept_count}",
        f"- Task toàn PASS: {groups[frozenset({'PASS'})]}",
        f"- Task toàn FAIL: {groups[frozenset({'FAIL'})]}",
        f"- Task có cả PASS lẫn FAIL: {groups[frozenset({'PASS', 'FAIL'})]}",
        "", "## Cấu hình ghi trong dữ liệu thô", "",
        "| Model | Temperature | Max tokens | Số lượt |",
        "| --- | --- | --- | ---: |",
    ]
    for (model, temperature, max_tokens), count in sorted(runs.items()):
        safe_model = model.replace("|", "&#124;").replace("\n", " ")
        lines.append(f"| {safe_model} | {temperature} | {max_tokens} | {count} |")
    lines += ["", "## Lý do loại", "", "| Mã | Số lượt |", "| --- | ---: |"]
    for code in (*FAIL_CODES, "DUPLICATE"):
        lines.append(f"| {code} | {removed[code]} |")
    lines += ["", "## So sánh verifier trên cùng dữ liệu thô", ""]
    if baseline is None:
        lines.append("Chưa so sánh vì lần chạy này chưa có verifier v1.")
    else:
        previous_passed = sum(
            count for (old, _), count in transitions.items() if old == "PASS"
        )
        lines += [
            f"- Verifier đối chiếu `{baseline}`: {previous_passed}/{total} PASS.",
            f"- Verifier hiện tại `{current}`: {passed}/{total} PASS.",
            f"- PASS → FAIL: {transitions['PASS', 'FAIL']}",
            f"- FAIL → PASS: {transitions['FAIL', 'PASS']}",
        ]
    return "\n".join(lines) + "\n"


def filter_dataset(data_dir, verifier, baseline=None, reset=None):
    current_version = verifier_version(verifier)
    baseline_version = verifier_version(baseline) if baseline is not None else None
    runs, removed, transitions = Counter(), Counter(), Counter()
    task_verdicts, guess_rates = {}, {}
    samples = set()
    kept, rejected = [], []
    seen = set()
    raw_path = data_dir / "raw.jsonl"

    for line, row in read_rows(raw_path):
        try:
            task_id, seed, sample_idx, response = (
                row[key] for key in ("task_id", "seed", "sample_idx", "response")
            )
            if not isinstance(task_id, str) or not task_id or type(seed) is not int:
                raise ValueError("task_id hoặc seed không hợp lệ.")
            if type(sample_idx) is not int or sample_idx < 0 or not isinstance(response, str):
                raise ValueError("sample_idx hoặc response không hợp lệ.")
            sample_key = (task_id, sample_idx)
            if sample_key in samples:
                raise ValueError(f"Lượt bị trùng: {sample_key!r}")
            samples.add(sample_key)
            task = task_for(row, reset)
            if "num_solutions" in task and task_id not in guess_rates:
                guess_rates[task_id] = task["num_solutions"] / math.factorial(len(task["people"]))
            verdict, reason, code = grade(verifier, task, response)
            old = grade(baseline, task, response)[0] if baseline is not None else None
            transitions[old, verdict] += 1
            runs[tuple(str(row.get(key, "—")) for key in (
                "model", "temperature", "max_tokens"
            ))] += 1
            task_verdicts.setdefault(task_id, set()).add(verdict)
            output = {**row, "task": task, "verdict": verdict, "reason": reason,
                      "verifier_version": current_version}
            if verdict == "PASS":
                key = (task_id, " ".join(response.split()).lower())
                if key not in seen:
                    seen.add(key)
                    kept.append(output)
                    continue
                code = "DUPLICATE"
                output["reason"] = code
            removed[code] += 1
            if removed[code] <= 3:
                rejected.append(output)
        except (KeyError, ValueError) as exc:
            raise ValueError(f"{raw_path}:{line}: {exc}") from exc

    if not samples:
        raise ValueError(f"{raw_path} không có lượt nào để chấm.")
    stats = render_stats(
        task_verdicts, removed, len(kept), runs, transitions, current_version, baseline_version,
        list(guess_rates.values()),
    )
    for name, rows in (
        ("dataset_kept.jsonl", kept),
        ("dataset_rejected_samples.jsonl", rejected),
    ):
        with atomic_text(data_dir / name) as stream:
            for row in rows:
                write_row(stream, row)
    with atomic_text(data_dir / "stats.md") as stream:
        stream.write(stats)
    print(stats)


def main():
    configure_cli_output()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--baseline-module", help="Module Python chứa verifier v1.")
    args = parser.parse_args()
    try:
        verifier = load_verifier("src.verifier")
        baseline = load_verifier(args.baseline_module) if args.baseline_module else None
        filter_dataset(args.data_dir, verifier, baseline)
    except (ImportError, OSError, ValueError) as exc:
        parser.exit(1, f"Lỗi chấm dữ liệu: {exc}\n")


if __name__ == "__main__":
    main()
