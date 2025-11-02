from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from core.llm_client import LLMClient
from core.utils import read_text, read_yaml


def build_instructions() -> str:
    system = read_text("prompts/system/code_analyzer.txt")
    standards = Path("context/company_standards.md").read_text(encoding="utf-8")
    skills = Path("skills/java_modernization_analysis.md").read_text(encoding="utf-8")
    return (
        f"{system}\n\nCOMPANY STANDARDS:\n{standards}\n\n"
        f"PLAYBOOK:\n{skills}\n\n"
        f"Remember: Produce plans/tasks only; no code generation."
    )


def build_user_message(repo_path: str | None = None) -> str:
    tmpl = read_text("prompts/user/task_template.txt")
    tech = read_yaml("context/tech_stack.yaml")
    repo_path = repo_path or "<path/to/java/app>"
    current = tech.get("current_stack", {})
    target = tech.get("target_stack", {})
    java_v = current.get("backend", {}).get("version", "")
    sb_v = current.get("backend", {}).get("spring_boot_version", "")
    frontend = current.get("web", {}).get("embedded_frontend", "React.js")
    template_engine = current.get("web", {}).get("template_engine", "Thymeleaf")
    target_stack = (
        f"Java {target.get('backend', {}).get('version', '17+')} + "
        f"Spring Boot {target.get('backend', {}).get('spring_boot_version', '3.x')}"
    )
    return tmpl.format(
        repo_path=repo_path,
        java_version=java_v,
        spring_version=sb_v,
        frontend=frontend,
        template_engine=template_engine,
        target_stack=target_stack,
        maybe_frontend=" and bundled frontend" if frontend else "",
        migration_goals="- Modernize to Java 17+ and Spring Boot 3.x\n- Maintain API contracts where possible",
        areas_of_concern="- Security adapter removal\n- javax→jakarta migration\n- Swagger migration",
        constraints="- Zero or minimal downtime\n- Limited refactoring budget",
    )


def run(use_mock: bool = False, repo_path: str | None = None) -> Dict[str, Any]:
    if use_mock:
        import json

        return json.loads(Path(__file__).with_name("mock_output.json").read_text(encoding="utf-8"))

    client = LLMClient()
    instructions = build_instructions()
    user_content = build_user_message(repo_path)
    text = client.chat(instructions=instructions, user_content=user_content)
    return {"analysis": text}

