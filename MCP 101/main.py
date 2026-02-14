import os
import asyncio
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.mcp import MCPServerStdio

# --- 1. CONFIGURATION ---
# We point to the local vLLM server instead of OpenAI's cloud
BASE_URL = "http://localhost:8000/v1"
os.environ["BASE_URL"] = BASE_URL
os.environ["OPENAI_API_KEY"] = "abc-123" # Must match the --api-key in vllm serve

# --- 2. MODEL & PROVIDER SETUP ---
# Create a provider to manage the connection settings
provider = OpenAIProvider(
    base_url=os.environ["BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

# Initialize the specific model we loaded in vLLM
agent_model = OpenAIModel("Qwen3-30B-A3B", provider=provider)

# --- 3. MCP SERVER DEFINITIONS ---
# Define the Python-based Time Server
time_server = MCPServerStdio(
    "python",
    args=["-m", "mcp_server_time", "--local-timezone=America/New_York"],
)

# Define the Node-based Airbnb Server
# 'npx' downloads and runs the package automatically
airbnb_server = MCPServerStdio(
    "npx", 
    args=["-y", "@openbnb/mcp-server-airbnb", "--ignore-robots-txt"]
)

# --- 4. AGENT INITIALIZATION ---
# We combine the model, multiple tools (MCP servers), and instructions
agent = Agent(
    model=agent_model,
    mcp_servers=[time_server, airbnb_server],
    system_prompt=(
        "You are a helpful travel and time assistant.\n"
        "1. For time/date queries, use the 'get_current_time' tool.\n"
        "2. For finding stays, use the Airbnb search tools.\n"
        "Always use these tools instead of guessing."
    )
)

# --- 5. EXECUTION LOGIC ---
async def run_agent(prompt: str):
    """
    Runs the agent within the MCP server context.
    The 'async with' handles starting and stopping the tool subprocesses.
    """
    async with agent.run_mcp_servers():
        result = await agent.run(prompt)
        print(f"\nUser: {prompt}")
        print(f"Agent: {result.output}")

if __name__ == "__main__":
    # Example usage: Replace with any query you want to test
    user_query = "What time is it in New York, and find me a cool stay there?"
    asyncio.run(run_agent(user_query))