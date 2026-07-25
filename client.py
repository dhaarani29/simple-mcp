import asyncio

# import ClientSession and stdio_client from the mcp module
from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters

# This is a simple example of how to use the mcp library to create a client that connects to a server and calls a tool.
async def main():

    # Define the server parameters for the stdio_client. The server is a Python script called "server.py" that will be run as a subprocess.
    server = StdioServerParameters(
        command="python",
        args=["server.py"]
    )

    # Use the stdio_client to connect to the server and create a ClientSession. The stdio_client will handle the communication between the client and the server.
    async with stdio_client(server) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            tools = await session.list_tools()

            print("Available Tools")

            for tool in tools.tools:
                print(tool.name)

            result = await session.call_tool(
                "divide",
                {
                    "a": 10,
                    "b": 20
                }
            )

            print(result.content)


asyncio.run(main())