
from mcp.server import MCPServer

from src.eligibility_tool import check_employee_eligibility
from src.trip_validator import validate_trip
from src.reimbursement import calculate_reimbursement


# Create MCP server
mcp = MCPServer("AI Travel Policy Assistant")


@mcp.tool()
def employee_eligibility(employee_id: str) -> dict:
    """Check whether an employee is eligible for company travel."""

    return check_employee_eligibility(employee_id)


@mcp.tool()
def trip_validation(
    country: str,
    amount: float,
    purpose: str
) -> dict:
    """Validate a business trip against the standard travel limit."""

    return validate_trip(country, amount, purpose)


@mcp.tool()
def reimbursement_calculation(
    country: str,
    amount: float
) -> dict:
    """Calculate the standard reimbursement and excess amount."""

    return calculate_reimbursement(country, amount)


if __name__ == "__main__":
    mcp.run()
