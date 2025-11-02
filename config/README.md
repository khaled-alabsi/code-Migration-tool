# Configuration Files

This folder contains all configuration files for the agent system.

## Files

### azure.yaml
Azure AI Agents connection and defaults.

- `endpoint`: From environment `AZURE_AI_PROJECT_ENDPOINT`
- `model`: Deployed model name in the project (e.g., `gpt-4o-mini`)
- Default parameters: temperature, max_tokens, request timeout

### pipeline.yaml
Defines the execution order and behavior of migration steps.

- Enable/disable steps
- Configure dependencies between steps
- Configure caching behavior and TTL

## Getting Azure Configuration Values

1. In Azure AI Foundry, create or use an existing Project.
2. Copy the Project endpoint URL and set `AZURE_AI_PROJECT_ENDPOINT` in `.env`.
3. Ensure your authentication works with `DefaultAzureCredential` (e.g., `az login`).
4. Provide a deployed model name in `AZURE_AI_MODEL` or directly in `config/azure.yaml`.

## Tips

- Keep sensitive data in environment variables.
- Use lower temperature for analytical outputs.
- Use mock mode (`--use-mock`) for development to avoid token use.

