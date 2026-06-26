from flask import Blueprint, render_template, redirect, url_for, request, flash
from queries.departments import (
    get_all_departments_query,
    get_all_departments_with_counts_query,
    add_employee_department,
    add_department_query,
    get_employee_department_by_ssn_and_department_and_start_date_query,
    update_department_query,
    delete_department_query,
    update_employee_department_query,
    delete_employee_department_query,
)
from queries.employees import get_all_employees

departments_bp = Blueprint("departments", __name__, url_prefix="/departments")


@departments_bp.route("/", methods=["GET"])
def get_all_departments():
    departments = get_all_departments_with_counts_query()
    return render_template(
        "departments/index.html",
        primary_tab="departments",
        secondary_tab="overview",
        departments=departments,
    )


@departments_bp.route("/assign", methods=["GET", "POST"])
def assign_department():
    if request.method == "GET":
        employees = get_all_employees()
        departments = get_all_departments_query()
        return render_template(
            "departments/assign.html",
            primary_tab="departments",
            secondary_tab="assign",
            employees=employees,
            departments=departments,
        )
    elif request.method == "POST":
        ssn = request.form.get("ssn")
        department_name = request.form.get("department_name")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")

        add_employee_department(ssn, department_name, start_date, end_date)
        flash("Employee assigned to department successfully", "success")
        return redirect(url_for("departments.get_all_departments"))


@departments_bp.route("/create", methods=["GET", "POST"])
def create_department():
    if request.method == "GET":
        return render_template(
            "departments/new.html",
            primary_tab="departments",
            secondary_tab="create",
        )
    elif request.method == "POST":
        department_name = request.form.get("name")
        add_department_query(department_name)
        flash("Department created successfully", "success")
        return redirect(url_for("departments.get_all_departments"))


@departments_bp.route("/edit", methods=["GET", "POST"])
def update_department():
    if request.method == "GET":
        departments = get_all_departments_query()
        return render_template(
            "departments/update.html",
            primary_tab="departments",
            secondary_tab="update",
            departments=departments,
        )
    elif request.method == "POST":
        department_name = request.form.get("department_name")
        new_department_name = request.form.get("new_name")
        update_department_query(department_name, new_department_name)
        flash("Department updated successfully", "success")
        return redirect(url_for("departments.get_all_departments"))


@departments_bp.route("/delete", methods=["POST"])
def delete_department():
    department_name = request.form.get("department_name")
    delete_department_query(department_name)
    return redirect(url_for("departments.get_all_departments"))


@departments_bp.route("/update_employee", methods=["GET", "POST"])
def update_employee_department():
    if request.method == "GET":
        employees = get_all_employees()
        departments = get_all_departments_query()
        return render_template(
            "departments/update_employee.html",
            primary_tab="departments",
            secondary_tab="update_employee",
            employees=employees,
            departments=departments,
        )
    elif request.method == "POST":
        ssn = request.form.get("ssn")
        department_name = request.form.get("department_name")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")

        # See if this primary key already exists
        found = get_employee_department_by_ssn_and_department_and_start_date_query(
            ssn, department_name, start_date
        )
        if not found:
            flash("Employee department not found", "error")
            return redirect(request.headers.get("Referer"))

        # Otherwise, update the department with the end date
        update_employee_department_query(ssn, department_name, start_date, end_date)
        return redirect(url_for("employee.get_employee_departments", ssn=ssn))


@departments_bp.route("/delete_employee_department", methods=["POST"])
def delete_employee_department():
    ssn = request.form.get("ssn")
    department_name = request.form.get("department_name")
    start_date = request.form.get("start_date")
    delete_employee_department_query(ssn, department_name, start_date)
    flash("Employee department deleted successfully", "success")
    return redirect(request.headers.get("Referer"))
