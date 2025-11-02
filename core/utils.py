import hashlib
import json
import logging
import os
from pathlib import Path
from typing import Any, Dict

import yaml


def get_logger(name: str = "migration") -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        level = os.getenv("LOG_LEVEL", "INFO").upper()
        logger.setLevel(level)
        handler = logging.StreamHandler()
        fmt = logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
        handler.setFormatter(fmt)
        logger.addHandler(handler)
    return logger


def ensure_dir(path: str | Path) -> None:
    Path(path).mkdir(parents=True, exist_ok=True)


def read_text(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8")


def write_text(path: str | Path, content: str) -> None:
    ensure_dir(Path(path).parent)
    Path(path).write_text(content, encoding="utf-8")


def write_json(path: str | Path, data: Any) -> None:
    ensure_dir(Path(path).parent)
    Path(path).write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def read_yaml(path: str | Path) -> Dict[str, Any]:
    return yaml.safe_load(read_text(path))


def sha1_of(obj: Any) -> str:
    if isinstance(obj, (dict, list)):
        data = json.dumps(obj, sort_keys=True, ensure_ascii=False).encode("utf-8")
    else:
        data = str(obj).encode("utf-8")
    return hashlib.sha1(data).hexdigest()

