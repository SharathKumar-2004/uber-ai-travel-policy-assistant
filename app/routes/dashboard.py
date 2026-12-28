
from flask import Blueprint, render_template

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
def overview():
    return render_template(
        "dashboard.html",
        active_page="overview"
    )


@dashboard_bp.route("/employees")
def employees():
    return render_template(
        "dashboard.html",
        active_page="employees"
    )


@dashboard_bp.route("/travel")
def travel():
    return render_template(
        "dashboard.html",
        active_page="travel"
    )


@dashboard_bp.route("/reimbursements")
def reimbursements():
    return render_template(
        "dashboard.html",
        active_page="reimbursements"
    )


@dashboard_bp.route("/policies")
def policies():
    return render_template(
        "dashboard.html",
        active_page="policies"
    )


@dashboard_bp.route("/assistant")
def assistant():
    return render_template(
        "dashboard.html",
        active_page="assistant"
    )


@dashboard_bp.route("/analytics")
def analytics():
    return render_template(
        "dashboard.html",
        active_page="analytics"
    )


@dashboard_bp.route("/settings")
def settings():
    return render_template(
        "dashboard.html",
        active_page="settings"
    )
