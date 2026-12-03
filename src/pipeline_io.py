"""Paths, configuration, and file IO shared by the dataset commands."""

import json
import math
import os
import sys
from contextlib import contextmanager
from pathlib import Path
from tempfile import NamedTemporaryFile


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = ROOT / "config.json"
DEFAULT_DATA_DIR = ROOT / "data"


def configure_cli_output():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")


def load_config(path):
    config = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(config, dict):
        raise ValueError("Cấu hình phải là một JSON object.")
    for key in ("N", "k", "max_tokens", "timeout_seconds", "seed_start"):
        value = config.get(key)
        if type(value) is not int or (key != "seed_start" and value <= 0):
            raise ValueError(f"Giá trị cấu hình không hợp lệ: {key}")
    backend = config.get("backend", "ollama")
    if backend not in ("ollama", "transformers"):
        raise ValueError("backend phải là ollama hoặc transformers.")
    keys = ("model", "ollama_url") if backend == "ollama" else ("model", "model_revision")
    for key in keys:
        if not isinstance(config.get(key), str) or not config[key].strip():
            raise ValueError(f"Cấu hình thiếu {key}.")
    temp = config.get("temperature")
    if type(temp) not in (int, float) or not math.isfinite(temp) or temp < 0:
        raise ValueError("temperature phải là số hữu hạn không âm.")
    if backend == "transformers" and temp == 0:
        raise ValueError("Backend transformers cần temperature > 0 để lấy nhiều mẫu.")
    if type(config.get("generation_seed", 0)) is not int:
        raise ValueError("generation_seed phải là số nguyên.")
    batch_size = config.get("batch_size", 1)
    if type(batch_size) is not int or batch_size < 1:
        raise ValueError("batch_size phải là số nguyên dương.")
    if type(config.get("constrain_answer_format", False)) is not bool:
        raise ValueError("constrain_answer_format phải là boolean.")
    return config


@contextmanager
def atomic_text(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(
        mode="w", encoding="utf-8", newline="\n", dir=path.parent, delete=False
    ) as stream:
        temporary = Path(stream.name)
        try:
            yield stream
            stream.close()
            os.replace(temporary, path)
        finally:
            stream.close()
            temporary.unlink(missing_ok=True)


def write_row(stream, row):
    stream.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n")


def read_rows(path):
    with path.open(encoding="utf-8-sig") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_number}: JSON không hợp lệ.") from exc
            if not isinstance(row, dict):
                raise ValueError(f"{path}:{line_number}: cần một JSON object.")
            yield line_number, row
