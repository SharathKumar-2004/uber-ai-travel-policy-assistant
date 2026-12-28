
import re

from src.rag import generate_answer
from src.eligibility_tool import check_employee_eligibility
from src.trip_validator import validate_trip
from src.reimbursement import calculate_reimbursement


def route_question(question):

    q = question.lower()

    # 1. Employee eligibility
    if "eligible" in q or "eligibility" in q:

        match = re.search(r"emp\d+", q)

        if not match:
            return "Please provide an employee ID, such as EMP002."

        return check_employee_eligibility(match.group().upper())

    # 2. Reimbursement calculation
    if (
        any(word in q for word in ["calculate", "calculation", "how much"])
        and any(word in q for word in ["reimbursement", "reimburse"])
    ):

        amount = re.search(r"[\d,]+(?:\.\d+)?", q)

        if not amount:
            return "Please provide the claimed amount."

        amount = float(amount.group().replace(",", ""))

        country = get_country(q)

        if not country:
            return "Please specify India or USA."

        return calculate_reimbursement(country, amount)

    # 3. Trip validation
    if any(word in q for word in [
        "validate",
        "can i take",
        "can i book",
        "should i book",
        "check my trip"
    ]):

        amount = re.search(r"[\d,]+(?:\.\d+)?", q)

        if not amount:
            return "Please provide the trip amount."

        amount = float(amount.group().replace(",", ""))

        country = get_country(q)

        if not country:
            return "Please specify India or USA."

        return validate_trip(country, amount, "business travel")

    # 4. General policy questions and follow-ups
    policy_keywords = [
        "policy",
        "limit",
        "allowed",
        "airport",
        "travel",
        "expense",
        "hotel",
        "cancellation",
        "approval",
        "reimbursement",
        "exceed",
        "exceeded",
        "above",
        "over",
        "ride",
        "trip",
        "business"
    ]

    if any(word in q for word in policy_keywords):
        return generate_answer(question)

    # 5. Unsupported or unclear questions
    return (
        "I couldn't identify the type of travel assistance needed. "
        "I can help with travel policies, eligibility, "
        "trip validation, and reimbursement."
    )


def get_country(question):

    q = question.lower()

    if any(word in q for word in ["india", "inr", "₹"]):
        return "india"

    if any(word in q for word in ["usa", "usd", "$"]):
        return "usa"

    return None


if __name__ == "__main__":

    question = "What are the airport travel limits in India?"

    answer = route_question(question)

    print("\nFINAL RESPONSE:")
    print(answer)
