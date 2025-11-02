# Azure AI Agents with Python — Quickstart & How‑To (Docs Digest)
*Last updated:* November 02, 2025 (Europe/Berlin)


This file curates the **latest Microsoft docs** and shows **working Python snippets** for creating Azure AI Agents and attaching tools (function calling, Code Interpreter, Azure AI Search, etc.). Where possible, each section links back to the canonical doc.

---

## 1) Prerequisites

- **Azure subscription** and an **Azure AI Foundry Project** (a.k.a. “project-based” setup). citeturn1search4  
- **Python 3.9+**, `azure-identity` for auth, and the **Azure AI Foundry SDK** packages:  
  `azure-ai-projects` (Project client) and `azure-ai-agents` (Agents/Tools). citeturn1search9turn0search16
- A **model deployment** (for example, `gpt-4o-mini` or similar) in your project. citeturn1search4

> Conceptual background: threads, runs, and messages (the core objects behind an agent conversation). citeturn1search16

---

## 2) Install & Authenticate

```bash
pip install azure-ai-projects azure-ai-agents azure-identity
```

```python
import os
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient  # Project-scoped client that exposes .agents

# REQUIRED environment variables
#   AZURE_AI_PROJECT_ENDPOINT = "https://<your-ai-services>.services.ai.azure.com/api/projects/<your-project>"
endpoint = os.environ["AZURE_AI_PROJECT_ENDPOINT"]

credential = DefaultAzureCredential()
project_client = AIProjectClient(endpoint=endpoint, credential=credential)
```
*The Projects client gives you an authenticated `.agents` surface for agent operations.* citeturn1search9

---

## 3) Create a Minimal Agent

```python
from azure.ai.agents.models import Agent

agent = project_client.agents.create_agent(
    model="gpt-4o-mini",               # your deployed model name
    name="docs-demo-agent",
    instructions=(
        "You are a helpful coding assistant. "
        "Prefer concise answers and cite sources when available."
    ),
)
print("Agent ID:", agent.id)
```
*Quickstarts show creating and running agents via the SDK or portal.* citeturn1search0turn1search4

---

## 4) Send a Message (Thread → Run)

```python
# Create a new thread, post a user message, then run the agent on the thread.
thread = project_client.agents.create_thread()
project_client.agents.create_message(
    thread_id=thread.id,
    role="user",
    content="Summarize how Azure AI Agents do function calling."
)

run = project_client.agents.create_run(agent_id=agent.id, thread_id=thread.id)

# Poll until the run completes, then read the assistant's reply messages.
from time import sleep
while True:
    r = project_client.agents.get_run(thread_id=thread.id, run_id=run.id)
    if r.status in ("succeeded", "failed", "expired", "cancelled"):
        break
    sleep(1)

messages = project_client.agents.list_messages(thread_id=thread.id)
for m in messages:
    if m.role == "assistant":
        print(m.content)
```
*Threads/runs/messages lifecycle is documented here.* citeturn1search16

---

## 5) Add **Function Calling** (Custom Python functions)

Function calling lets the agent decide **when** to call your functions and with **what arguments**. Runs expire after ~10 minutes; submit tool outputs before then. citeturn2search11

```python
from typing import Any, Dict
from azure.ai.agents.models import FunctionTool, ToolSet

# 1) Define your Python functions
def get_weather(city: str) -> Dict[str, Any]:
    # ... call an API, or stub a response ...
    return {"city": city, "tempC": 18, "conditions": "partly cloudy"}

def search_docs(query: str) -> str:
    # ... perform an internal search ...
    return f"Top hit for '{query}': Azure AI Agents function calling docs"

# 2) Register them with a FunctionTool + ToolSet
functions = FunctionTool({get_weather, search_docs})
toolset = ToolSet()
toolset.add(functions)

# 3) Attach tools to an existing agent
agent = project_client.agents.update_agent(agent_id=agent.id, toolset=toolset)

# 4) Kick off a run that may trigger tool calls
thread = project_client.agents.create_thread()
project_client.agents.create_message(thread_id=thread.id, role="user",
    content="What's the weather in Berlin, and link the official function-calling docs?")

run = project_client.agents.create_run(agent_id=agent.id, thread_id=thread.id)

# 5) When the model returns tool calls, execute them and submit outputs
tool_calls = project_client.agents.list_tool_calls(thread_id=thread.id, run_id=run.id)
for call in tool_calls:
    output = toolset.execute_tool_calls([call])
    project_client.agents.submit_tool_outputs(
        thread_id=thread.id, run_id=run.id,
        tool_outputs=[{"tool_call_id": call.id, "output": output}]
    )
```
*Function calling overview and Python samples.* citeturn1search1turn1search3  
*FunctionTool/ToolSet reference docs.* citeturn2search2turn2search0

> **Tip:** Although function calling currently isn’t supported in the **portal** UI, your SDK-created agents do appear there; runs started in-portal won’t perform function calls. citeturn2search11

---

## 6) Add the **Code Interpreter** Tool

Enable sandboxed Python execution for data analysis, math, file ops, and charting. citeturn1search11

```python
from azure.ai.agents.models import CodeInterpreterTool

toolset = ToolSet()
toolset.add(CodeInterpreterTool())

agent = project_client.agents.update_agent(agent_id=agent.id, toolset=toolset)

thread = project_client.agents.create_thread()
project_client.agents.create_message(thread_id=thread.id, role="user",
    content="Create a CSV with 5 rows of demo sales data and compute total revenue.")
run = project_client.agents.create_run(agent_id=agent.id, thread_id=thread.id)
```

---

## 7) Add **Azure AI Search** (Grounding / RAG)

Use an existing Azure AI Search index to ground answers on your content. Docs list it as a built‑in tool for agents. Typically you’ll reference an index resource in `tool_resources`. citeturn0search2turn2search14

> See end‑to‑end sample that combines **Agent Service + Azure AI Search** in a containerized chat app. citeturn1search6

---

## 8) Attach **Multiple Tools** to One Agent

The SDK supports composing a `ToolSet` containing multiple tools (e.g., `FunctionTool`, `CodeInterpreterTool`, Search tool). You can inspect your toolset definitions/resources before updating the agent. citeturn2search0

> Community threads discuss combining several tools (e.g., file search, code interpreter, Bing grounding). citeturn0search7

---

## 9) Azure Functions (Queue‑backed) for Tool Execution

Microsoft provides samples showing the **Agent Service** posting tool calls to **Azure Storage Queues** that are processed by **Azure Functions**—useful for long‑running or event‑driven work. citeturn1search3turn1search7

---

## 10) Voice Live (Real‑time) with Agents

You can pair **Azure AI Speech (Voice Live)** with **Agent Service** for real‑time voice agents, via the Voice Live SDK for Python or the portal playground. citeturn1search14

---

## 11) Keep Exploring

- **What’s new** in Agent Service (portal support, tooling updates). citeturn1search8  
- Full SDK quickstarts and sample: **Create & run an agent**, upload files, etc. citeturn1search4  
- External tutorials: **RAG Agent with File Search**, **Data‑driven agent**, **Tool calling** guides. citeturn2search13turn1search17turn1search19

---

## Appendix: Minimal End‑to‑End (Function Calling)

Below is a compact sample that wires up a single function and executes a run:

```python
import os, time
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.agents.models import FunctionTool, ToolSet

endpoint = os.environ["AZURE_AI_PROJECT_ENDPOINT"]
project_client = AIProjectClient(endpoint, DefaultAzureCredential())

# Define and register a function
def now_utc() -> str:
    import datetime as _dt
    return _dt.datetime.utcnow().isoformat()

toolset = ToolSet()
toolset.add(FunctionTool({now_utc}))

agent = project_client.agents.create_agent(
    model="gpt-4o-mini",
    name="fn-demo",
    instructions="When asked for the time, call now_utc()."
)
project_client.agents.update_agent(agent_id=agent.id, toolset=toolset)

# Ask the agent
thread = project_client.agents.create_thread()
project_client.agents.create_message(thread_id=thread.id, role="user", content="What's the current UTC time?")
run = project_client.agents.create_run(agent_id=agent.id, thread_id=thread.id)

# Handle tool calls (simplified loop)
while True:
    r = project_client.agents.get_run(thread_id=thread.id, run_id=run.id)
    if r.status == "requires_action":
        tool_calls = project_client.agents.list_tool_calls(thread_id=thread.id, run_id=run.id)
        outputs = []
        for call in tool_calls:
            outputs.append({"tool_call_id": call.id, "output": toolset.execute_tool_calls([call])})
        project_client.agents.submit_tool_outputs(thread_id=thread.id, run_id=run.id, tool_outputs=outputs)
    elif r.status in ("succeeded", "failed", "expired", "cancelled"):
        break
    time.sleep(1)

# Read reply
for m in project_client.agents.list_messages(thread_id=thread.id):
    if m.role == "assistant":
        print(m.content)
```

**Docs:** Function calling overview and Python sample. citeturn1search1

---

### References (curated)
- Quickstart: *Create a new Azure AI Foundry Agent Service* citeturn1search0  
- Function calling how‑to (Python sample + caveats) citeturn1search1  
- Code Interpreter tool samples citeturn1search11  
- SDK quickstart: *Build your first AI app* (agents + files) citeturn1search4  
- Projects client SDK (Python) overview (exposes `.agents`) citeturn1search9  
- Agents SDK Python overview (tools & examples) citeturn1search2  
- Concepts: Threads, runs, messages citeturn1search16  
- Sample apps: containerized chat + Azure AI Search grounding citeturn1search6
