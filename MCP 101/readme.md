# 🛠️ Project: AI Agent Architecture with vLLM & MCP

This document outlines the sequential process of building a high-performance, local AI agent capable of using real-world tools.

---

## 1. The Inference Engine: vLLM
The foundation is a **vLLM** server. Unlike standard libraries, vLLM is optimized for high-throughput inference using **PagedAttention**.

**Why this matters:** It allows a large model (like Qwen3-30B) to run locally with low latency, serving as a private, high-speed "brain" for our agent.



## 2. Environment Configuration
We configure the Python environment to treat our local vLLM server as an OpenAI-compatible endpoint.

* **Base URL:** Pointed to `localhost:8000`.
* **API Key:** A security handshake that ensures only authorized local code can talk to the model.
* **Benefit:** We can use the standard OpenAI Python SDK, making the code portable.

## 3. The Framework: Pydantic-AI
We use **Pydantic-AI** to enforce "type safety" on the model's outputs.

* **Validation:** It ensures the AI doesn't just "talk" but actually produces data that matches our Python code exactly.
* **Separation of Concerns:** The **Provider** handles the connection, and the **Model** handles the reasoning.

## 4. Expanding Capabilities: MCP Servers
We use the **Model Context Protocol (MCP)** to give the agent "hands."

* **Standardization:** MCP is a universal protocol that lets the agent talk to external tools (Time, Airbnb, Files, etc.).
* **MCPServerStdio:** A transport layer that launches tool-servers as background processes and talks to them via "Standard Input/Output" (the simplest way for two programs to chat).



## 5. Multi-Language Tooling
Thanks to MCP, our Python agent can use tools written in other languages:
* **Python-based:** A local Time Server for date/time precision.
* **Node.js-based:** An Airbnb scraper (run via `npx`) for real-world travel data.

## 6. The Agent Logic
The final assembly creates an **Agent Object** that combines:
1. **The Brain:** Qwen3-30B.
2. **The Manual:** A System Prompt explaining when to use specific tools.
3. **The Tools:** A list of MCP servers the agent can "call" upon.

## 7. Asynchronous Execution
The agent runs using `asyncio`. 
* **The "Wait" Logic:** While the AI is thinking or the tool is fetching data, the program doesn't freeze. It "yields" control, making the system responsive and efficient.

---

### Project File Structure
* `main.py` - The core execution script.
* `PROCESS.md` - (This file) The architectural guide.
* `mcp_server_time.py` - The Python-based time tool.