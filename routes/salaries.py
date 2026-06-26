from flask import Blueprint, render_template, request

from queries.positions import (
    find_underpaid_female_employees_and_if_improved,
    get_gender_pay_gap_by_experience_and_salary,
    get_salary_stats_by_job_position_query,
)


salaries_bp = Blueprint("salaries", __name__, url_prefix="/salaries")


@salaries_bp.route("/", methods=["GET"])
def get_salaries_by_position():
    stats = get_salary_stats_by_job_position_query()
    return render_template(
        "salaries/index.html",
        primary_tab="salaries",
        secondary_tab="by_position",
        rows=stats,
    )


@salaries_bp.route("/audit", methods=["GET"])
def get_gender_salary_audit():
    stats = get_gender_pay_gap_by_experience_and_salary()
    return render_template(
        "salaries/audit.html",
        primary_tab="salaries",
        secondary_tab="audit",
        rows=stats,
    )

@salaries_bp.route("/underpaid", methods=["GET"])
def get_underpaid_female_employees():
    threshold = request.args.get("threshold")
    if threshold is None:
        threshold = 10000
    rows = find_underpaid_female_employees_and_if_improved(int(threshold))
    return render_template(
        "salaries/underpaid.html",
        primary_tab="salaries",
        secondary_tab="underpaid",
        rows=rows,
    )
