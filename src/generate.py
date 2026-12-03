"""Generate single-turn model responses and save the ungraded pool."""

import argparse
import json
from functools import partial
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from src.pipeline_io import (
    DEFAULT_CONFIG, DEFAULT_DATA_DIR, atomic_text, configure_cli_output, load_config, write_row,
)


def generate_response(prompt, config):
    payload = {
        "model": config["model"],
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": config["temperature"],
            "num_predict": config["max_tokens"],
        },
    }
    request = Request(
        config["ollama_url"].rstrip("/") + "/api/generate",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=config["timeout_seconds"]) as result:
            body = json.load(result)
    except HTTPError as exc:
        detail = exc.read(1024).decode("utf-8", errors="replace")
        raise ValueError(f"Ollama HTTP {exc.code}: {detail}") from exc
    except (URLError, TimeoutError) as exc:
        raise ValueError(f"Không kết nối được với Ollama: {exc}") from exc
    if not isinstance(body, dict) or body.get("done") is not True:
        raise ValueError("Ollama không trả về kết quả hoàn chỉnh.")
    if not isinstance(body.get("response"), str):
        raise ValueError("Kết quả Ollama thiếu chuỗi response.")
    return body["response"], body.get("model") or config["model"]


def generate(config, raw_path, reset):
    total = config["N"] * config["k"]
    backend = config.get("backend", "ollama")
    sampler = None
    if backend == "transformers":
        from src.hf_generate import load_sampler

        sampler = load_sampler(config)
    batch_size = config.get("batch_size", 1) if sampler is not None else 1
    with atomic_text(raw_path) as stream:
        for offset in range(0, config["N"], batch_size):
            start = config["seed_start"] + offset
            count = min(batch_size, config["N"] - offset)
            tasks, prompts = [], []
            for seed in range(start, start + count):
                task, prompt = reset(seed)
                if not isinstance(task, dict) or not isinstance(prompt, str):
                    raise ValueError(f"reset({seed}) phải trả về (dict, str).")
                tasks.append(task)
                prompts.append(prompt)
            if sampler is None:
                responses = [generate_response(prompts[0], config) for _ in range(config["k"])]
                metadata = {"backend": backend}
            else:
                sampling_seed = config.get("generation_seed", 0) + start
                responses = sampler(tasks, prompts, sampling_seed)
                metadata = {
                    "backend": backend,
                    "model_revision": config["model_revision"],
                    "generation_seed": sampling_seed,
                    "batch_start_seed": start,
                    "constrain_answer_format": config.get("constrain_answer_format", False),
                    "answer_prefix": config.get("answer_prefix", ""),
                }
            if len(responses) != count * config["k"]:
                raise ValueError("Model không trả đủ số lượt trong batch.")
            for index, (response, model) in enumerate(responses):
                task_index, sample_idx = divmod(index, config["k"])
                seed = start + task_index
                task = tasks[task_index]
                task_snapshot = {key: value for key, value in task.items() if key != "hidden_solution"}
                write_row(stream, {
                    "task_id": task.get("task_id", f"seat-{seed}"),
                    "seed": seed,
                    "n": len(task["people"]),
                    "m": len(task["constraints"]),
                    "sample_idx": sample_idx,
                    "task": task_snapshot,
                    "prompt": prompts[task_index],
                    "model": model,
                    "temperature": config["temperature"],
                    "max_tokens": config["max_tokens"],
                    "response": response,
                    "verdict": None,
                    "reason": None,
                    "verifier_version": None,
                    **metadata,
                })
            print(f"Đến seed {seed}: {(offset + count) * config['k']}/{total} lượt.", flush=True)
    print(f"Đã ghi dữ liệu thô vào {raw_path}")


def main():
    configure_cli_output()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    args = parser.parse_args()
    try:
        from src.env import reset

        config = load_config(args.config)
        reset_task = partial(reset, n=config.get("n", 5), m=config.get("m", 5))
        generate(config, args.data_dir / "raw.jsonl", reset_task)
    except (ImportError, ValueError, OSError) as exc:
        parser.exit(1, f"Lỗi sinh dữ liệu: {exc}\n")


if __name__ == "__main__":
    main()
