import asyncio

from fastmcp import Client

from mcp_demo import mcp


async def main():
    async with Client(mcp) as client:
        tools = await client.list_tools()
        print([t.name for t in tools])

        total = await client.call_tool("add", {"a": 2, "b": 3})
        print(total.data)

        chart = await client.call_tool(
            "make_chart", {"values": [1, 3, 2, 5, 4], "title": "Demo"}
        )
        print(chart.data)

        dash = await client.call_tool(
            "make_dashboard", {"values": [1, 3, 2, 5, 4], "title": "Demo"}
        )
        print(dash.data)

        resources = await client.list_resources()
        print([str(r.uri) for r in resources])
        html = await client.read_resource("chart://latest")
        print(html[0].text[:60])


asyncio.run(main())
