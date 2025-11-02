from __future__ import annotations

import importlib
import json
from pathlib import Path
from typing import Any, Dict, Optional

import typer
import yaml
from rich import print

from core.cache import DiskCache
from core.llm_client import LLMClient
from core.utils import get_logger, read_yaml, write_json


app = typer.Typer(add_completion=False)


def _load_pipeline() -> Dict[str, Any]:
    return read_yaml("config/pipeline.yaml")


def _step_module(step_name: str):
    return importlib.import_module(f"steps.{step_name}.agent")


def _run_step(step_name: str, use_mock: bool, context: Dict[str, Any]) -> Dict[str, Any]:
    mod = _step_module(step_name)
    # Each step.run signature can accept previous_output and extra args as needed.
    if step_name == "step_1_code_analysis":
        return mod.run(use_mock=use_mock, repo_path=context.get("repo_path"))
    elif step_name == "step_2_migration_plan":
        return mod.run(use_mock=use_mock, previous_output=context.get("previous"))
    elif step_name == "step_3_doc_generation":
        return mod.run(use_mock=use_mock, previous_output=context.get("previous"))
    else:
        return mod.run(use_mock=use_mock)


@app.command()
def main(
    step: Optional[str] = typer.Option(None, help="Run a single step (e.g., step_2_migration_plan)"),
    use_mock: bool = typer.Option(False, help="Use mock outputs instead of calling the LLM"),
    repo_path: Optional[str] = typer.Option(None, help="Path to the source repository (for context)"),
):
    """Run the migration assistant pipeline."""

    log = get_logger("main")
    pipeline = _load_pipeline()
    steps = [s for s in pipeline.get("pipeline", []) if s.get("enabled", True)]

    if step:
        steps = [s for s in steps if s.get("step") == step]
        if not steps:
            typer.echo(f"[red]Unknown or disabled step: {step}[/red]")
            raise typer.Exit(code=2)

    # Initialize Azure client to validate availability (used by steps if not mock)
    client = LLMClient()
    if not use_mock and not client.available:
        log.warning("LLM client not available. Falling back to mock mode.")
        use_mock = True

    # Cache configuration
    dev_cfg = pipeline.get("development", {})
    cache = DiskCache(
        base_dir=dev_cfg.get("cache_directory", ".cache"),
        ttl_hours=int(dev_cfg.get("cache_ttl_hours", 24)),
    )

    previous_output: Optional[Dict[str, Any]] = None

    for s in steps:
        name = s["step"]
        log.info("Running %s (mock=%s)", name, use_mock)

        context = {"repo_path": repo_path, "previous": previous_output}

        # Very light caching at step level using the name + prior output hash
        cache_key = name
        if previous_output:
            try:
                cache_key = name + ":" + json.dumps(previous_output, sort_keys=True)
            except Exception:
                pass
        cached = cache.get(cache_key)
        if cached is not None and dev_cfg.get("use_cache", True) and not use_mock:
            log.info("Using cached result for %s", name)
            result = cached
        else:
            result = _run_step(name, use_mock=use_mock, context=context)
            if dev_cfg.get("use_cache", True) and not use_mock:
                cache.set(cache_key, result)

        # Persist output
        out_path = Path("outputs") / f"{name}_output.json"
        write_json(out_path, result)
        print(f"[green]Saved[/green] {out_path}
")

        previous_output = result


if __name__ == "__main__":
    app()

