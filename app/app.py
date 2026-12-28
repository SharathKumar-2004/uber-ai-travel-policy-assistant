
from flask import Flask, request, jsonify, render_template
from pathlib import Path

from src.assistance import travel_assistant
from src.eligibility_tool import check_employee_eligibility
from src.trip_validator import validate_trip
from src.reimbursement import calculate_reimbursement
from src.database import (
    init_db,
    create_travel_request,
    get_all_travel_requests
)


# ---------------------------------
# Demo Overview Data
# ---------------------------------

DEMO_OVERVIEW = {
    "total_employees": 120,
    "total_requests": 36,
    "pending_approvals": 8,
    "total_reimbursements": 24,

    "request_status": {
        "Approved": 20,
        "Pending": 8,
        "Rejected": 5,
        "Cancelled": 3
    },

    "recent_requests": [
        {
            "employee": "Aarav Sharma",
            "destination": "Bangalore",
            "purpose": "Client Meeting",
            "date": "2026-12-27",
            "status": "Pending"
        },
        {
            "employee": "Priya Nair",
            "destination": "Mumbai",
            "purpose": "Business Conference",
            "date": "2026-12-26",
            "status": "Approved"
        },
        {
            "employee": "Rahul Verma",
            "destination": "Delhi",
            "purpose": "Project Discussion",
            "date": "2026-12-25",
            "status": "Approved"
        },
        {
            "employee": "Sneha Reddy",
            "destination": "Hyderabad",
            "purpose": "Training",
            "date": "2026-12-24",
            "status": "Rejected"
        },
        {
            "employee": "Karthik Rao",
            "destination": "Chennai",
            "purpose": "Team Meeting",
            "date": "2026-12-23",
            "status": "Pending"
        }
    ]
}


# ---------------------------------
# Flask Configuration
# ---------------------------------

app = Flask(__name__)

app.secret_key = "change-this-secret-before-production"

init_db()

BASE_DIR = Path(__file__).resolve().parent.parent
POLICY_DIR = BASE_DIR / "data" / "company_policy"


# ---------------------------------
# Dashboard Pages
# ---------------------------------

@app.route("/")
def overview():
    return render_template(
        "dashboard.html",
        active_page="overview",
        overview=DEMO_OVERVIEW
    )


@app.route("/<page>")
def dashboard_pages(page):

    allowed_pages = [
        "employees",
        "travel",
        "reimbursements",
        "policies",
        "assistant",
        "analytics",
        "settings"
    ]

    if page not in allowed_pages:
        return render_template(
            "dashboard.html",
            active_page="overview",
            overview=DEMO_OVERVIEW
        ), 404

    return render_template(
        "dashboard.html",
        active_page=page,
        overview=DEMO_OVERVIEW
    )


# ---------------------------------
# AI Assistant API
# ---------------------------------

@app.route("/api/ask", methods=["POST"])
def ask():

    data = request.get_json(silent=True) or {}
    question = data.get("question", "").strip()

    if not question:
        return jsonify({
            "error": "Please enter a question."
        }), 400

    try:
        answer = travel_assistant(question)

        return jsonify({
            "success": True,
            "question": question,
            "answer": answer
        })

    except Exception:
        app.logger.exception("AI Assistant error")

        return jsonify({
            "success": False,
            "error": "Unable to process your question."
        }), 500


# ---------------------------------
# Employee Eligibility API
# ---------------------------------

@app.route("/api/eligibility", methods=["POST"])
def eligibility():

    try:
        data = request.get_json(silent=True) or {}

        employee_id = str(
            data.get("employee_id", "")
        ).strip()

        if not employee_id:
            return jsonify({
                "error": "Employee ID is required."
            }), 400

        result = check_employee_eligibility(employee_id)

        return jsonify({
            "success": True,
            "result": result
        })

    except Exception:
        app.logger.exception("Eligibility error")

        return jsonify({
            "error": "Eligibility check failed."
        }), 500


# ---------------------------------
# Travel Validation API
# ---------------------------------

@app.route("/api/validate-trip", methods=["POST"])
def validate_trip_api():

    try:
        data = request.get_json(silent=True) or {}

        country = str(data.get("country", "")).strip()
        amount = data.get("amount")
        purpose = str(data.get("purpose", "")).strip()

        if not country or amount is None or not purpose:
            return jsonify({
                "error": "Country, amount and purpose are required."
            }), 400

        try:
            amount = float(amount)
        except (ValueError, TypeError):
            return jsonify({
                "error": "Amount must be numeric."
            }), 400

        result = validate_trip(country, amount, purpose)

        return jsonify({
            "success": True,
            "result": result
        })

    except Exception:
        app.logger.exception("Trip validation error")

        return jsonify({
            "error": "Trip validation failed."
        }), 500


# ---------------------------------
# Reimbursement API
# ---------------------------------

@app.route("/api/reimbursement", methods=["POST"])
def reimbursement():

    try:
        data = request.get_json(silent=True) or {}

        result = calculate_reimbursement(**data)

        return jsonify({
            "success": True,
            "result": result
        })

    except Exception:
        app.logger.exception("Reimbursement error")

        return jsonify({
            "error": "Reimbursement calculation failed. Check the input fields."
        }), 500


# ---------------------------------
# Travel Requests API
# ---------------------------------

@app.route("/api/travel-requests", methods=["POST"])
def save_travel_request():

    data = request.get_json(silent=True) or {}

    employee_id = str(data.get("employee_id", "")).strip()
    destination = str(data.get("destination", "")).strip()
    country = str(data.get("country", "")).strip()
    purpose = str(data.get("purpose", "")).strip()
    travel_date = data.get("travel_date")
    amount = data.get("amount")

    if not all([
        employee_id,
        destination,
        country,
        purpose
    ]) or amount is None:

        return jsonify({
            "success": False,
            "error": "Please provide all required travel details."
        }), 400

    try:
        amount = float(amount)

        if amount <= 0:
            raise ValueError

    except (ValueError, TypeError):

        return jsonify({
            "success": False,
            "error": "Amount must be a positive number."
        }), 400

    try:
        request_id = create_travel_request(
            employee_id=employee_id,
            destination=destination,
            country=country,
            amount=amount,
            purpose=purpose,
            travel_date=travel_date
        )

        return jsonify({
            "success": True,
            "message": "Travel request submitted successfully.",
            "request_id": request_id,
            "status": "Pending"
        }), 201

    except Exception:
        app.logger.exception("Travel request creation error")

        return jsonify({
            "success": False,
            "error": "Unable to save travel request."
        }), 500


@app.route("/api/travel-requests", methods=["GET"])
def list_travel_requests():

    try:
        records = get_all_travel_requests()

        return jsonify({
            "success": True,
            "requests": records
        })

    except Exception:
        app.logger.exception("Travel request listing error")

        return jsonify({
            "success": False,
            "error": "Unable to load travel requests."
        }), 500


# ---------------------------------
# Policy Document API
# ---------------------------------

@app.route("/api/policies", methods=["GET"])
def policies_api():

    try:
        files = sorted(POLICY_DIR.glob("*.txt"))

        return jsonify({
            "success": True,
            "policies": [
                {
                    "filename": file.name,
                    "name": file.stem.replace("_", " ").title()
                }
                for file in files
            ]
        })

    except Exception:
        app.logger.exception("Policy listing error")

        return jsonify({
            "error": "Unable to load policies."
        }), 500


@app.route("/api/policies/<filename>", methods=["GET"])
def policy_detail(filename):

    if not filename.endswith(".txt") or Path(filename).name != filename:
        return jsonify({
            "error": "Invalid policy filename."
        }), 400

    file_path = POLICY_DIR / filename

    if not file_path.is_file():
        return jsonify({
            "error": "Policy not found."
        }), 404

    try:
        return jsonify({
            "success": True,
            "filename": filename,
            "content": file_path.read_text(encoding="utf-8")
        })

    except Exception:
        app.logger.exception("Policy reading error")

        return jsonify({
            "error": "Unable to read policy."
        }), 500


# ---------------------------------
# Health Check
# ---------------------------------

@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({
        "status": "running",
        "application": "Travel Intelligence"
    })


# ---------------------------------
# Run Application
# ---------------------------------

if __name__ == "__main__":
    app.run(debug=True, port=5000)
