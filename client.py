import asyncio

from fastmcp import Client


async def main():
    client = Client("http://127.0.0.1:8000/mcp")

    async with client:

        print("\nAvailable Tools:\n")

        tools = await client.list_tools()

        for tool in tools:
            print("-", tool.name)

        print("\nProject Files:\n")

        result = await client.call_tool(
            "project_files",
            {}
        )

        print(result)


asyncio.run(main())