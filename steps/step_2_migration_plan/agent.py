from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from core.llm_client import LLMClient
from core.utils import read_text


def build_instructions() -> str:
    system = read_text("prompts/system/migration_planner.txt")
    return f"{system}\n\nRemember: Tasks and guidelines only; no code generation."


def build_user_message(analysis_text: str | None) -> str:
    user = [
        "Create a phased modernization plan with dependencies, risks, acceptance criteria, and rollback.",
        "Base the plan on the following analysis:",
        analysis_text or "<no prior analysis, produce generic plan>",
    ]
    return "\n\n".join(user)


def run(use_mock: bool = False, previous_output: Dict[str, Any] | None = None) -> Dict[str, Any]:
    if use_mock:
        import json

        return json.loads(Path(__file__).with_name("mock_output.json").read_text(encoding="utf-8"))

    client = LLMClient()
    analysis_text = None
    if previous_output and isinstance(previous_output.get("analysis"), str):
        analysis_text = previous_output["analysis"]
    instructions = build_instructions()
    user_content = build_user_message(analysis_text)
    text = client.chat(instructions=instructions, user_content=user_content)
    return {"plan": text}

