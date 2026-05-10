import asyncio
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from mcp_use import MCPAgent, MCPClient

async def main():
    # Load .env variables
    load_dotenv()

    # Get API key
    api_key = os.getenv("OPENAI_API_KEY1")

    if not api_key:
        raise ValueError("OPENAI_API_KEY not found in .env file")

    # MCP Configuration
    client = MCPClient.from_config_file("browser_mcp.json")

    # Create LLM
    llm = ChatOpenAI(
        model="gpt-4o",
        api_key=api_key
    )

    # Create Agent
    agent = MCPAgent(
        llm=llm,
        client=client,
        max_steps=30
    )

    # Run Query
    result = await agent.run(
        "open the brower"
    )

    print("\nResult:")
    print(result)

if __name__ == "__main__":
    asyncio.run(main())