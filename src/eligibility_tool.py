
# Employee eligibility tool

EMPLOYEE_RECORDS = {
    "EMP002": "Approval Required",
    "EMP004": "Not Eligible"
}


def check_employee_eligibility(employee_id):

    employee_id = employee_id.strip().upper()

    if employee_id not in EMPLOYEE_RECORDS:
        return {
            "employee_id": employee_id,
            "status": "Unknown",
            "message": "Employee record not found."
        }

    status = EMPLOYEE_RECORDS[employee_id]

    if status == "Eligible":
        message = "Employee is eligible for company travel."

    elif status == "Approval Required":
        message = (
            "Additional approval is required before "
            "using the company travel program."
        )

    elif status == "Not Eligible":
        message = "Employee is not eligible for company travel."

    else:
        message = "Eligibility status requires verification."

    return {
        "employee_id": employee_id,
        "status": status,
        "message": message
    }


if __name__ == "__main__":

    test_ids = ["EMP002", "EMP004", "EMP999"]

    for employee_id in test_ids:
        result = check_employee_eligibility(employee_id)

        print("\nEligibility Result")
        print(result)
