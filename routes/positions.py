from flask import Blueprint, render_template, request, redirect, url_for, flash
from queries.positions import (
    delete_employee_position_query,
    get_all_job_positions,
    add_employeejob_position,
    get_current_position_by_ssn_query,
    get_job_position_by_name,
    get_position_by_ssn_and_position_and_start_date_query,
    add_job_position_query,
    update_employee_position_query,
    update_position_query,
    delete_position_query,
)
from queries.employees import get_all_employees

positions_bp = Blueprint("positions", __name__, url_prefix="/positions")


@positions_bp.route("/", methods=["GET"])
def get_all_positions():
    positions = get_all_job_positions()
    return render_template(
        "positions/index.html",
        primary_tab="positions",
        secondary_tab="all",
        positions=positions,
    )


@positions_bp.route("/assign", methods=["GET", "POST"])
def assign_position():
    if request.method == "GET":

        employees = get_all_employees()
        positions = get_all_job_positions()

        return render_template(
            "positions/assign.html",
            primary_tab="positions",
            secondary_tab="assign",
            employees=employees,
            positions=positions,
        )
    elif request.method == "POST":
        ssn = request.form.get("ssn")
        position_name = request.form.get("position_name")
        salary = request.form.get("salary")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")

        # Perform validation to see if the salary is between the min and max salary of the position
        position = get_job_position_by_name(position_name)
        if int(salary) < int(position["min_salary"]) or int(salary) > int(
            position["max_salary"]
        ):
            flash(
                f"Salary must be between {position['min_salary']} and {position['max_salary']}",
                "danger",
            )
            return redirect(request.headers.get("Referer"))
        if end_date == "":
            end_date = None
            current_position = get_current_position_by_ssn_query(ssn)
            if current_position:
                # Update the end date of the current position
                update_employee_position_query(
                    ssn,
                    current_position["job_position_name"],
                    current_position["start_date"],
                    start_date,
                )

        add_employeejob_position(ssn, position_name, salary, start_date, end_date)
        flash(f"{ssn} assigned to {position_name} successfully", "success")
        return redirect(url_for("employee.get_employee_positions", ssn=ssn))


@positions_bp.route("/create", methods=["GET", "POST"])
def create_position():
    if request.method == "GET":
        return render_template(
            "positions/create.html",
            primary_tab="positions",
            secondary_tab="create",
        )
    elif request.method == "POST":
        position_name = request.form.get("position_name")
        minimum_salary = request.form.get("minimum_salary")
        maximum_salary = request.form.get("maximum_salary")
        add_job_position_query(position_name, minimum_salary, maximum_salary)
        flash("Position created successfully", "success")
        return redirect(url_for("positions.get_all_positions"))


@positions_bp.route("/update", methods=["GET", "POST"])
def update_position():
    if request.method == "GET":
        positions = get_all_job_positions()
        position_name = request.args.get("position_name")
        position = get_job_position_by_name(position_name)
        return render_template(
            "positions/update.html",
            primary_tab="positions",
            secondary_tab="update",
            positions=positions,
            selected_position=position,
        )
    elif request.method == "POST":
        position_name = request.form.get("position_name")
        new_position_name = request.form.get("new_position_name")
        new_minimum_salary = request.form.get("new_minimum_salary")
        new_maximum_salary = request.form.get("new_maximum_salary")
        update_position_query(
            position_name, new_position_name, new_minimum_salary, new_maximum_salary
        )
        flash("Position updated successfully", "success")
        return redirect(url_for("positions.get_all_positions"))


@positions_bp.route("/delete", methods=["POST"])
def delete_position():
    position_name = request.form.get("position_name")
    delete_position_query(position_name)
    flash("Position deleted successfully", "success")
    return redirect(url_for("positions.get_all_positions"))


@positions_bp.route("/update_employee", methods=["GET", "POST"])
def update_employee_position():
    if request.method == "GET":
        employee_ssn = request.args.get("ssn")
        employees = get_all_employees()
        position = get_current_position_by_ssn_query(employee_ssn)
        return render_template(
            "positions/update_employee.html",
            primary_tab="positions",
            secondary_tab="update_employee",
            employees=employees,
            selected_position=position,
        )
    elif request.method == "POST":
        ssn = request.form.get("ssn")
        position_name = request.form.get("position_name")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")
        update_employee_position_query(ssn, position_name, start_date, end_date)
        flash("Employee position updated successfully", "success")
        return redirect(url_for("positions.get_all_positions"))


@positions_bp.route("/delete_employee_position", methods=["POST"])
def delete_employee_position():
    ssn = request.form.get("employee_ssn")
    position_name = request.form.get("job_position_name")
    start_date = request.form.get("start_date")
    delete_employee_position_query(ssn, position_name, start_date)
    flash("Employee position deleted successfully", "success")
    return redirect(request.headers.get("Referer"))
