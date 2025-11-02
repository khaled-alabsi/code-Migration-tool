from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from core.llm_client import LLMClient
from core.utils import read_text


def build_instructions() -> str:
    system = read_text("prompts/system/doc_generator.txt")
    return f"{system}\n\nReminder: generate documentation and Jira tasks only; no code."


def build_user_message(plan_text: str | None) -> str:
    user = [
        "Create:\n- Executive summary\n- Runbook (phase-by-phase)\n- Jira epics/stories/tasks with acceptance criteria\n- Rollback and validation checklists",
        "Base the content on this plan:",
        plan_text or "<no prior plan; produce generic modernization documentation>",
    ]
    return "\n\n".join(user)


def run(use_mock: bool = False, previous_output: Dict[str, Any] | None = None) -> Dict[str, Any]:
    if use_mock:
        import json

        return json.loads(Path(__file__).with_name("mock_output.json").read_text(encoding="utf-8"))

    client = LLMClient()
    plan_text = None
    if previous_output and isinstance(previous_output.get("plan"), str):
        plan_text = previous_output["plan"]
    instructions = build_instructions()
    user_content = build_user_message(plan_text)
    text = client.chat(instructions=instructions, user_content=user_content)
    return {"docs": text}

