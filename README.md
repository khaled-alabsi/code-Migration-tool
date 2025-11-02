# Code Migration Agent System

A Python-based multi‑agent system that analyzes Java/Spring Boot applications and produces migration plans, tasks, and documentation. The target platform is configurable. By default, it focuses on Spring Boot modernization (e.g., Java 17+, Spring Boot 3.x, Spring Security 6).

Important: This project prepares migration tasks and guidelines only. It does not generate or rewrite application code.

## Quick Start

1) Python 3.9+
2) Install dependencies:
```
pip install -r requirements.txt
```
3) Configure Azure AI Agents:
```
cp .env.example .env
# Edit AZURE_AI_PROJECT_ENDPOINT (see below) and ensure your local auth works (DefaultAzureCredential)
```
4) Run end‑to‑end pipeline:
```
python main.py
```
5) Development mode (use mock outputs):
```
python main.py --use-mock
```
6) Run a single step with mock from previous:
```
python main.py --step step_2_migration_plan --use-mock
```

## Azure Setup (Azure AI Agents)

This project uses Azure AI Foundry’s Agents via the Python SDKs `azure-ai-projects` and `azure-ai-agents` with `DefaultAzureCredential`.

Environment variables:
- `AZURE_AI_PROJECT_ENDPOINT` — e.g. `https://<your-ai-services>.services.ai.azure.com/api/projects/<your-project>`
- Optionally configure credentials supported by `DefaultAzureCredential` (managed identity, environment, Visual Studio Code login, Azure CLI login, etc.).

See `core/llm_client.py` for the isolated Azure integration logic.

## Configuration

- `config/azure.yaml` — endpoint, model, request defaults
- `config/pipeline.yaml` — steps, dependencies, caching

## Structure

See `prompt.md` for the full specification and rationale. This repository mirrors that spec with a default target of Spring Boot modernization.

## Outputs

Artifacts are written under `outputs/` per step, e.g. `outputs/step_1_code_analysis_output.json`.

## Notes

- If Azure SDKs are not available or credentials are missing, the system can run in `--use-mock` mode.
- All Azure‑specific code is contained in `core/llm_client.py`.

