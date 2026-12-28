
COUNTRY_LIMITS = {
    "india": {
        "limit": 2000,
        "currency": "INR"
    },
    "usa": {
        "limit": 75,
        "currency": "USD"
    }
}


def calculate_reimbursement(country, amount):

    country = country.strip().lower()

    if country not in COUNTRY_LIMITS:
        return {
            "status": "Invalid",
            "message": "Country policy not available."
        }

    try:
        amount = float(amount)
    except (ValueError, TypeError):
        return {
            "status": "Invalid",
            "message": "Enter a valid amount."
        }

    if amount <= 0:
        return {
            "status": "Invalid",
            "message": "Amount must be greater than zero."
        }

    policy = COUNTRY_LIMITS[country]

    limit = policy["limit"]
    currency = policy["currency"]

    reimbursable_amount = min(amount, limit)
    excess_amount = max(amount - limit, 0)

    if excess_amount > 0:
        status = "Approval Required"
    else:
        status = "Within Standard Limit"

    return {
        "status": status,
        "currency": currency,
        "claimed_amount": amount,
        "standard_limit": limit,
        "standard_reimbursable_amount": reimbursable_amount,
        "amount_exceeding_limit": excess_amount,
        "message": (
            "Additional approval is required for the amount "
            "exceeding the standard limit."
            if excess_amount > 0
            else "Claim is within the standard limit."
        )
    }


if __name__ == "__main__":

    test_cases = [
        ("India", 1500),
        ("India", 2500),
        ("USA", 50),
        ("USA", 100)
    ]

    for country, amount in test_cases:

        result = calculate_reimbursement(country, amount)

        print("\nReimbursement Result")
        print(result)
        print("-" * 60)
