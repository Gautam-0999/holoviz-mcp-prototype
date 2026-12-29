import asyncio
from fastmcp import Client
from mcp_demo import mcp


async def main():
    async with Client(mcp) as client:
        tools = await client.list_tools()
        print([t.name for t in tools])
        result = await client.call_tool("add", {"a": 2, "b": 3})
        print(result.data)


asyncio.run(main())