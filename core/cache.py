import json
import time
from pathlib import Path
from typing import Any, Optional

from .utils import ensure_dir


class DiskCache:
    def __init__(self, base_dir: str = ".cache", ttl_hours: int = 24):
        self.base = Path(base_dir)
        self.ttl = ttl_hours * 3600
        ensure_dir(self.base)

    def _path_for(self, key: str) -> Path:
        return self.base / f"{key}.json"

    def get(self, key: str) -> Optional[Any]:
        p = self._path_for(key)
        if not p.exists():
            return None
        try:
            content = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            return None
        ts = content.get("_ts")
        if ts is None or (time.time() - ts) > self.ttl:
            return None
        return content.get("data")

    def set(self, key: str, value: Any) -> None:
        p = self._path_for(key)
        ensure_dir(p.parent)
        payload = {"_ts": time.time(), "data": value}
        p.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

