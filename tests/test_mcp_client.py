
import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters


PROJECT_ROOT = Path(__file__).resolve().parents[1]

server = StdioServerParameters(
    command=sys.executable,
    args=["-m", "mcp_server.server"],
    cwd=str(PROJECT_ROOT)
)


async def main():
    async with Client(server) as client:

        print("\nConnected to MCP server!")

        # Discover available tools
        result = await client.list_tools()

        print("\nAvailable MCP Tools:")

        for tool in result.tools:
            print(f"- {tool.name}: {tool.description}")

        # Test employee eligibility
        print("\nTesting employee eligibility:")

        response = await client.call_tool(
            "employee_eligibility",
            {"employee_id": "EMP002"}
        )

        print(response)

        # Test trip validation
        print("\nTesting trip validation:")

        response = await client.call_tool(
            "trip_validation",
            {
                "country": "India",
                "amount": 2500,
                "purpose": "business travel"
            }
        )

        print(response)

        # Test reimbursement calculation
        print("\nTesting reimbursement calculation:")

        response = await client.call_tool(
            "reimbursement_calculation",
            {
                "country": "India",
                "amount": 2500
            }
        )

        print(response)


if __name__ == "__main__":
    asyncio.run(main())
