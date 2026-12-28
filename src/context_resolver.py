import re


TRAVEL_KEYWORDS = [
    "travel",
    "trip",
    "ride",
    "airport",
    "expense",
    "reimbursement",
    "reimburse",
    "business ride",
    "fare",
    "cost",
    "costs",
    "limit",
    "hotel",
    "booking"
]


def resolve_context(question, memory):

    q = question.lower()

    context = memory.get_context()

    # Check whether the question is travel-related
    is_travel_related = any(
        keyword in q for keyword in TRAVEL_KEYWORDS
    )

    if not is_travel_related:
        return {}

    # Extract country
    if "india" in q or "inr" in q or "₹" in q:
        context["country"] = "India"

    elif "usa" in q or "usd" in q or "$" in q:
        context["country"] = "USA"

    # Extract amount
    amount = re.search(r"[\d,]+", q)

    if amount:
        context["amount"] = float(
            amount.group().replace(",", "")
        )

    return context

def classify_context(question):

    q = question.lower()

    # Unrelated topics
    unrelated_keywords = [
        "python",
        "decorator",
        "javascript",
        "machine learning",
        "weather",
        "football",
        "cricket"
    ]

    if any(word in q for word in unrelated_keywords):
        return "out_of_scope"

    # Travel-related topics
    travel_keywords = [
        "travel",
        "trip",
        "ride",
        "airport",
        "expense",
        "reimbursement",
        "hotel",
        "booking",
        "cancellation",
        "approval",
        "limit"
    ]

    if any(word in q for word in travel_keywords):
        return "travel_related"

    # Short follow-up questions
    follow_up_keywords = [
        "what about",
        "what if",
        "how about",
        "and then",
        "what happens"
    ]

    if any(word in q for word in follow_up_keywords):
        return "possible_follow_up"

    return "unclear"