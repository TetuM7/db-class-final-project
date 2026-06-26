from flask import Blueprint, render_template, request, redirect, url_for, flash

from queries.benefits import (
    delete_employee_benefit_query,
    get_active_health_benefit_by_employee_ssn,
    get_all_benefits_query,
    get_all_employeebenefits_query,
    get_employee_counts_by_benefits_query,
    get_employeebenefit_by_benefit_id_query,
    insert_benefit_query,
    insert_employee_benefit_query,
    update_benefit_query,
    delete_benefit_query,
    update_employee_benefit_query,
)
from queries.employees import get_all_employees


benefits_bp = Blueprint("benefits", __name__, url_prefix="/benefits")


@benefits_bp.route("/", methods=["GET"])
def benefits_overview():
    benefits = get_all_benefits_query()
    return render_template(
        "benefits/index.html",
        primary_tab="benefits",
        secondary_tab="overview",
        benefits=benefits,
    )


@benefits_bp.route("/counts", methods=["GET"])
def benefit_counts():
    counts = get_employee_counts_by_benefits_query()
    return render_template(
        "benefits/counts.html",
        primary_tab="benefits",
        secondary_tab="counts",
        benefits=counts,
    )


@benefits_bp.route("/create", methods=["GET", "POST"])
def create_benefit():
    if request.method == "GET":
        return render_template(
            "benefits/new.html",
            primary_tab="benefits",
            secondary_tab="create",
        )
    elif request.method == "POST":
        benefit_name = request.form.get("name")
        insert_benefit_query(benefit_name)
        flash("Benefit created successfully", "success")
        return redirect(url_for("benefits.benefits_overview"))


@benefits_bp.route("/update", methods=["GET", "POST"])
def update_benefit():
    if request.method == "GET":
        benefits = get_all_benefits_query()
        return render_template(
            "benefits/update.html",
            primary_tab="benefits",
            secondary_tab="update",
            benefits=benefits,
        )
    elif request.method == "POST":
        old_benefit_name = request.form.get("old_benefit_name")
        new_benefit_name = request.form.get("new_name")
        update_benefit_query(old_benefit_name, new_benefit_name)
        flash("Benefit updated successfully", "success")
        return redirect(url_for("benefits.benefits_overview"))


@benefits_bp.route("/delete", methods=["POST"])
def delete_benefit():
    benefit_name = request.form.get("benefit_name")
    delete_benefit_query(benefit_name)
    flash("Benefit deleted successfully", "success")
    return redirect(url_for("benefits.benefits_overview"))


@benefits_bp.route("/assign", methods=["GET", "POST"])
def assign_benefit():
    if request.method == "GET":
        employees = get_all_employees()
        benefits = get_all_benefits_query()
        return render_template(
            "benefits/assign.html",
            primary_tab="benefits",
            secondary_tab="assign",
            employees=employees,
            benefits=benefits,
        )
    elif request.method == "POST":
        ssn = request.form.get("ssn")
        benefit_name = request.form.get("benefit_name")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")
        if end_date == "":
            end_date = None

        # Validate that an employee always has a health benefit
        if end_date is None and benefit_name.startswith("Health"):
            print("Employee must always have a health benefit")
            # The employee is updating their health benefit
            print(ssn)
            current_health_benefit = get_active_health_benefit_by_employee_ssn(ssn)
            if current_health_benefit:
                update_employee_benefit_query(
                    current_health_benefit["benefit_id"],
                    ssn,
                    current_health_benefit["benefit_name"],
                    current_health_benefit["start_date"],
                    start_date,
                )
                flash("Employee health benefit updated", "success")
            else:
                print("No current health benefit")
        insert_employee_benefit_query(ssn, benefit_name, start_date, end_date)
        flash("Benefit assigned successfully", "success")
        return redirect(url_for("benefits.benefits_overview"))


@benefits_bp.route("/update_employee", methods=["GET", "POST"])
def update_employee_benefit():
    if request.method == "GET":
        benefit_id = request.args.get("benefit_id")
        employees = get_all_employees()
        benefits = get_all_employeebenefits_query()
        benefit = get_employeebenefit_by_benefit_id_query(benefit_id)
        return render_template(
            "benefits/update_employee.html",
            primary_tab="benefits",
            secondary_tab="update_employee",
            employees=employees,
            benefits=benefits,
            selected_benefit=benefit,
        )
    elif request.method == "POST":
        benefit_id = request.form.get("benefit_id")
        ssn = request.form.get("ssn")
        benefit_name = request.form.get("benefit_name")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")
        if end_date == "":
            end_date = None

        # Validate that an employee always has a health benefit
        if end_date is not None and benefit_name.startswith("Health"):
            flash("Employee must always have a health benefit", "danger")
        else:
            update_employee_benefit_query(
                benefit_id, ssn, benefit_name, start_date, end_date
            )
            flash("Benefit updated successfully", "success")
        return redirect(url_for("benefits.benefits_overview"))


@benefits_bp.route("/delete_employee_benefit", methods=["POST"])
def delete_employee_benefit():
    benefit_id = request.form.get("benefit_id")
    benefit_id = int(benefit_id)

    benefit = get_employeebenefit_by_benefit_id_query(benefit_id)
    if benefit["benefit_name"].startswith("Health") and benefit["end_date"] is None:
        flash("Employee must always have a health benefit", "danger")
    else:
        delete_employee_benefit_query(benefit_id)
        flash("Benefit deleted successfully", "success")
    return redirect(
        url_for("employee.get_employee_benefits", ssn=benefit["employee_ssn"])
    )
