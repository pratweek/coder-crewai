# **Coder Crew**

A CrewAI-based coding agent project that takes any Python programming assignment, writes a solution into an isolated sandbox directory, executes it inside an ephemeral Docker container, and verifies the output.

---

## **Architecture & Key Components**

* **Crew & Entrypoint (`crew.py`, `main.py`):** Uses `@CrewBase` to define a sequential `Coder` crew powered by `gemini/gemini-3.1-flash-lite` with explicit per-agent LLM binding and runtime `GEMINI_API_KEY` validation. `main.py` interpolates the `{assignment}` input and kicks off execution while preserving exception context.
* **Agent Configuration (`agents.yaml`):** Defines the `coder` agent with a Python developer persona, tool-driven instructions to write, execute, and verify code in the sandbox, and model configuration.
* **Sandbox Tools (`tools/sandbox_tools.py`):** Exposes four custom CrewAI tools with caching disabled (`cache_function` always returns `False`) so stateful filesystem and execution actions are never skipped:
  * **List Sandbox Files:** Lists relative file paths inside the sandbox directory.
  * **Read Sandbox File:** Reads UTF-8 file contents with path-traversal protection.
  * **Write Sandbox File:** Writes UTF-8 code files safely within the resolved `SANDBOX_DIR`.
  * **Run Sandbox Python File:** Executes the target script inside an ephemeral `python:3.13-slim` Docker container (`docker run --rm`) with `/workspace` mounted, `--network none`, CPU/memory/PID limits, a 60-second timeout, and full `returncode`/`stdout`/`stderr` reporting.

---

## **Project Structure**

```text
.
├── sandbox/                     # Isolated directory for agent-generated scripts
└── src/
    └── coder/
        ├── config/
        │   ├── agents.yaml      # Agent persona, goal, backstory, and LLM
        │   └── tasks.yaml       # Task instructions and {assignment} input
        ├── tools/
        │   └── sandbox_tools.py # Sandboxed file and Docker execution tools
        ├── crew.py              # CrewAI @CrewBase orchestration
        └── main.py              # Local entrypoint and assignment input
```

---

## **Prerequisites**

* **Python 3.10+**
* **Docker** installed and running (with the `python:3.13-slim` image available)
* **Gemini API Key** (`GEMINI_API_KEY`)

---

## **Setup & Usage**

1. **Install dependencies:**
   ```bash
   pip install crewai
   ```
2. **Pull the sandbox Docker image:**
   ```bash
   docker pull python:3.13-slim
   ```
3. **Set your API key:**
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```
4. **Configure your assignment:**
   Update the `assignment` variable in `main.py` with the Python task you want the agent to solve.
5. **Run the crew:**
   ```bash
   python main.py
   ```
   The agent will generate the script inside `sandbox/`, execute it inside Docker, and inspect the output.
