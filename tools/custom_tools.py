"""Custom function tools for future use (optional).

If you want to expose internal capabilities (e.g., repository stats),
define Python functions here and register them with azure-ai-agents FunctionTool.
"""

from typing import Any, Dict


def repo_stats_stub(path: str) -> Dict[str, Any]:
    """Return a trivial repo summary. Replace with real logic if needed."""
    return {"path": path, "java_files": 0, "lines": 0}

