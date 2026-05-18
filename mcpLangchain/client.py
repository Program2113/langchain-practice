import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()


async def main():
    client =  MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mcpLangchain/math_server.py"],
                "transport": "stdio",
            },
            "weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable_http",
            }
        }
    )



    import os

    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    tools = await client.get_tools()
    model = ChatGroq(model="qwen/qwen3-32b")
    agent = create_agent(
        tools=tools,
        model=model
    )

    response = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "What is (3+5)*12/(28-12-16)?"
                }
            ]
        }
    )
    print(f"Agent response: {response['messages'][-1].content}")

if __name__ == "__main__":
    asyncio.run(main())