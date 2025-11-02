from __future__ import annotations

import os
import time
from dataclasses import dataclass
from typing import Optional

from .utils import get_logger, read_yaml


@dataclass
class LLMConfig:
    endpoint: str
    model: str
    temperature: float = 0.5
    max_tokens: int = 2000
    request_timeout: int = 60


class LLMClient:
    """Thin wrapper around Azure AI Agents (Project client).

    If SDK or credentials are unavailable, callers should use mock mode.
    """

    def __init__(self, config_path: str = "config/azure.yaml") -> None:
        self.log = get_logger("llm")
        cfg = read_yaml(config_path).get("azure", {})
        endpoint = os.getenv("AZURE_AI_PROJECT_ENDPOINT", cfg.get("endpoint"))
        model = os.getenv("AZURE_AI_MODEL", cfg.get("model"))
        if not endpoint or not model:
            self.log.warning("Azure AI endpoint/model not configured; LLM calls will fail if used.")
        self.cfg = LLMConfig(
            endpoint=endpoint or "",
            model=model or "",
            temperature=float(cfg.get("default_temperature", 0.5)),
            max_tokens=int(cfg.get("default_max_tokens", 2000)),
            request_timeout=int(cfg.get("request_timeout", 60)),
        )
        self._project_client = None
        self._sdk_ok = False
        try:
            from azure.identity import DefaultAzureCredential
            from azure.ai.projects import AIProjectClient  # type: ignore

            cred = DefaultAzureCredential()
            self._project_client = AIProjectClient(self.cfg.endpoint, cred)
            self._sdk_ok = True
            self.log.info("Initialized Azure AI Project client.")
        except Exception as e:  # noqa: BLE001
            self.log.warning("Azure AI SDK not available or init failed: %s", e)
            self._sdk_ok = False

    @property
    def available(self) -> bool:
        return self._sdk_ok and bool(self.cfg.endpoint and self.cfg.model)

    def chat(self, instructions: str, user_content: str) -> str:
        """Run an ad-hoc agent with combined instructions and a single user message.

        Returns assistant text content. Callers should ensure mock mode if not available.
        """
        if not self.available:
            raise RuntimeError("LLM client not available (missing SDK or configuration). Use --use-mock.")

        from azure.ai.agents.models import ToolSet  # type: ignore

        pc = self._project_client
        assert pc is not None

        # Create a transient agent for this request
        agent = pc.agents.create_agent(
            model=self.cfg.model,
            name="migration-agent",
            instructions=instructions,
        )

        # We attach an empty ToolSet by default (extensible later)
        toolset = ToolSet()
        pc.agents.update_agent(agent_id=agent.id, toolset=toolset)

        thread = pc.agents.create_thread()
        pc.agents.create_message(thread_id=thread.id, role="user", content=user_content)
        run = pc.agents.create_run(agent_id=agent.id, thread_id=thread.id)

        # Poll until termination
        terminal = {"succeeded", "failed", "expired", "cancelled"}
        start = time.time()
        while True:
            r = pc.agents.get_run(thread_id=thread.id, run_id=run.id)
            if r.status in terminal:
                break
            if time.time() - start > self.cfg.request_timeout:
                self.log.warning("LLM run timed out; returning partial results if any.")
                break
            time.sleep(1)

        # Collect assistant messages
        texts: list[str] = []
        for m in pc.agents.list_messages(thread_id=thread.id):
            if getattr(m, "role", None) == "assistant":
                content = getattr(m, "content", None)
                if content:
                    texts.append(str(content))
        return "\n".join(texts).strip()

