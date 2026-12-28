
from src.eligibility_tool import check_employee_eligibility
from src.trip_validator import validate_trip
from src.reimbursement import calculate_reimbursement
from src.assistance import travel_assistant


def run_test(name, function, expected):
    print("\nTEST:", name)

    try:
        result = function()

        print("RESULT:", result)

        if expected(result):
            print("STATUS: PASS")
        else:
            print("STATUS: CHECK")

    except Exception as error:
        print("STATUS: ERROR")
        print("ERROR:", error)


# 1. Employee eligibility
run_test(
    "EMP002 eligibility",
    lambda: check_employee_eligibility("EMP002"),
    lambda x: x["status"] == "Approval Required"
)

run_test(
    "EMP004 eligibility",
    lambda: check_employee_eligibility("EMP004"),
    lambda x: x["status"] == "Not Eligible"
)

run_test(
    "Unknown employee",
    lambda: check_employee_eligibility("EMP999"),
    lambda x: x["status"] == "Unknown"
)


# 2. Trip validation
run_test(
    "India trip within limit",
    lambda: validate_trip("India", 1500, "business travel"),
    lambda x: x["status"] == "Within Limit"
)

run_test(
    "India trip exceeding limit",
    lambda: validate_trip("India", 2500, "business travel"),
    lambda x: x["status"] == "Approval Required"
)

run_test(
    "Unsupported country",
    lambda: validate_trip("France", 1000, "business travel"),
    lambda x: "error" in str(x).lower()
)


# 3. Reimbursement
run_test(
    "India reimbursement",
    lambda: calculate_reimbursement("India", 2500),
    lambda x: x["standard_reimbursable_amount"] == 2000
)

run_test(
    "USA reimbursement",
    lambda: calculate_reimbursement("USA", 100),
    lambda x: x["standard_reimbursable_amount"] == 75
)

run_test(
    "Negative reimbursement amount",
    lambda: calculate_reimbursement("India", -100),
    lambda x: "error" in str(x).lower()
)


# 4. Assistant integration
run_test(
    "India policy question",
    lambda: travel_assistant("What is the standard ride limit in India?"),
    lambda x: x is not None
)

run_test(
    "Employee eligibility question",
    lambda: travel_assistant("Is EMP002 eligible for travel?"),
    lambda x: x is not None
)

run_test(
    "Hotel policy question",
    lambda: travel_assistant("What is the hotel reimbursement limit?"),
    lambda x: x is not None
)


print("\nINTEGRATION TESTING COMPLETED")
