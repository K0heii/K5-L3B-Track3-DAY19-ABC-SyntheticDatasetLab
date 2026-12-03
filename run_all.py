"""Check reference answers, generate the raw pool, and filter it."""

import argparse
from functools import partial
from pathlib import Path

from src.filter_and_stats import filter_dataset, grade, load_verifier
from src.generate import generate
from src.pipeline_io import DEFAULT_CONFIG, DEFAULT_DATA_DIR, configure_cli_output, load_config


def check_environment(config, reset, reference_solution, verifier):
    for seed in range(config["seed_start"], config["seed_start"] + config["N"]):
        task, prompt = reset(seed)
        if not isinstance(task, dict) or not isinstance(prompt, str):
            raise ValueError(f"reset({seed}) phải trả về (dict, str).")
        solution = reference_solution(task)
        if isinstance(solution, (tuple, list)) and all(isinstance(name, str) for name in solution):
            solution = "Answer: " + ", ".join(solution)
        elif not isinstance(solution, str):
            raise ValueError(f"Seed {seed}: lời giải tham chiếu thiếu hoặc sai định dạng.")
        verdict, reason, _ = grade(verifier, task, solution)
        if verdict != "PASS":
            raise ValueError(f"Seed {seed}: lời giải tham chiếu bị chấm FAIL ({reason}).")
    print(f"Đã kiểm tra {config['N']} lời giải tham chiếu.", flush=True)


def main():
    configure_cli_output()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--skip-generate", action="store_true", help="Chấm lại raw.jsonl.")
    parser.add_argument("--baseline-module", help="Module Python chứa verifier v1.")
    args = parser.parse_args()
    raw_path = args.data_dir / "raw.jsonl"
    try:
        if args.skip_generate and not raw_path.is_file():
            raise FileNotFoundError(f"Chưa có dữ liệu thô để chấm lại: {raw_path}")
        verifier = load_verifier("src.verifier")
        baseline = load_verifier(args.baseline_module) if args.baseline_module else None
        if not args.skip_generate:
            from src.env import reference_solution, reset

            config = load_config(args.config)
            reset_task = partial(reset, n=config.get("n", 5), m=config.get("m", 5))
            check_environment(config, reset_task, reference_solution, verifier)
            generate(config, raw_path, reset_task)
        filter_dataset(args.data_dir, verifier, baseline)
    except (ImportError, OSError, ValueError) as exc:
        parser.exit(1, f"Pipeline dừng: {exc}\n")


if __name__ == "__main__":
    main()
