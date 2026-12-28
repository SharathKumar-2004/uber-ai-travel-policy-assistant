
# Trip policy validation tool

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

INELIGIBLE_PURPOSES = [
    "personal leisure",
    "personal shopping",
    "family travel",
    "personal commute"
]


def validate_trip(country, amount, purpose):

    country = country.strip().lower()
    purpose = purpose.strip().lower()

    # Validate country
    if country not in COUNTRY_LIMITS:
        return {
            "status": "Invalid",
            "message": "Country is not supported by the available policies."
        }

    # Validate amount
    try:
        amount = float(amount)
    except (ValueError, TypeError):
        return {
            "status": "Invalid",
            "message": "Trip amount must be a valid number."
        }

    if amount <= 0:
        return {
            "status": "Invalid",
            "message": "Trip amount must be greater than zero."
        }

    # Validate business purpose
    if not purpose:
        return {
            "status": "Needs Clarification",
            "message": "Please provide the trip purpose."
        }

    if any(item in purpose for item in INELIGIBLE_PURPOSES):
        return {
            "status": "Not Eligible",
            "message": "This trip purpose is not eligible under the standard policy."
        }

    policy = COUNTRY_LIMITS[country]

    limit = policy["limit"]
    currency = policy["currency"]

    # Compare amount against policy limit
    if amount <= limit:
        return {
            "status": "Within Standard Limit",
            "country": country.title(),
            "amount": amount,
            "currency": currency,
            "limit": limit,
            "message": (
                f"Trip is within the standard limit of "
                f"{currency} {limit}."
            )
        }

    return {
        "status": "Approval Required",
        "country": country.title(),
        "amount": amount,
        "currency": currency,
        "limit": limit,
        "message": (
            f"Trip exceeds the standard limit of "
            f"{currency} {limit}. Additional approval is required."
        )
    }


if __name__ == "__main__":

    test_cases = [
        ("India", 1500, "Business meeting"),
        ("India", 2500, "Business meeting"),
        ("USA", 50, "Client meeting"),
        ("USA", 100, "Business travel"),
        ("India", 1000, "Personal leisure"),
        ("France", 1000, "Business meeting"),
        ("India", -500, "Business meeting")
    ]

    for country, amount, purpose in test_cases:

        result = validate_trip(country, amount, purpose)

        print("\nTrip Validation")
        print(result)
        print("-" * 60)
