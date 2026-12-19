from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio
import sys

async def main():
    client = MultiServerMCPClient(
       {
        "math" : {
            "command" : sys.executable,
            "args" : ["mathserver.py"], ## Ensure correct absolute path
            "transport" : "stdio"
        }, 
        "weather" : {
            "url" : "http://localhost:8000/mcp",
            "transport" : "streamable_http"
        }
       }
    )
    import os
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    tools=await client.get_tools()
    model = ChatGroq(model="openai/gpt-oss-20b")
    agent = create_react_agent(
        model,tools
    )

    result = await agent.ainvoke({"messages":[{"role":"user", "content": "what is (3+4) * 5"}]})

    print("Math response", result["messages"][-1].content)

    weather_result = await agent.ainvoke({"messages":[{"role":"user", "content": "what is the weather in California?"}]})

    print("Weather response", weather_result["messages"][-1].content)

asyncio.run(main())