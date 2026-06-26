from flask import request, Blueprint, render_template, redirect, url_for, flash
from datetime import datetime
from queries.benefits import get_all_health_benefits, insert_employee_benefit_query
from queries.employees import (
    add_employee,
    update_employee_query,
    delete_employee_query,
    get_all_employees,
    get_employees_filtered_by_department,
    get_employees_filtered_by_project,
    get_employees_with_most_common,
    get_employees_with_salary_increase,
)
from queries.departments import get_all_departments_query
from queries.employee import get_employee_by_id
from queries.projects import (
    get_all_projects_query,
    get_projects_with_project_leaders_by_ssn_query,
)

employees_bp = Blueprint("employees", __name__, url_prefix="/employees")


@employees_bp.route("/", methods=["GET"])
def get_all_employees_route():
    employees = get_all_employees()
    return render_template(
        "employees/index.html",
        primary_tab="employees",
        secondary_tab="all",
        employees=employees,
    )


@employees_bp.route("/search_by_department", methods=["GET"])
def search_by_department():
    # Get the request parameter for q
    department = request.args.get("department")
    departments = get_all_departments_query()
    employees = get_employees_filtered_by_department(department)
    return render_template(
        "employees/search_by_department.html",
        primary_tab="employees",
        secondary_tab="search_by_department",
        departments=departments,
        employees=employees,
        selected_department=department,
    )


@employees_bp.route("/search_by_project", methods=["GET"])
def search_by_project():
    projects = get_all_projects_query()
    q = request.args.get("project_id")

    employees = get_employees_filtered_by_project(q)
    return render_template(
        "employees/search_by_project.html",
        primary_tab="employees",
        secondary_tab="search_by_project",
        employees=employees,
        selected_project=q,
        projects=projects,
    )


@employees_bp.route("/most_common", methods=["GET"])
def most_common():
    field = request.args.get("field")
    employees = get_employees_with_most_common(field)
    return render_template(
        "employees/most_common.html",
        primary_tab="employees",
        secondary_tab="most_common",
        employees=employees,
        selected_field=field,
    )


@employees_bp.route("/salary_increase", methods=["GET"])
def salary_increase():
    percentage_increase = request.args.get("q")

    # The percentage is provided as a string like 10
    # We need to convert it to a float like 1.10

    if percentage_increase:
        percentage_increase = float(percentage_increase) / 100 + 1
    else:
        percentage_increase = 1

    employees = get_employees_with_salary_increase(percentage_increase)
    return render_template(
        "employees/salary_increase.html",
        primary_tab="employees",
        secondary_tab="salary_increase",
        employees=employees,
    )


@employees_bp.route("/new", methods=["GET", "POST"])
def create_employee():
    if request.method == "GET":
        health_benefits = get_all_health_benefits()
        return render_template(
            "employees/new.html",
            primary_tab="employees",
            secondary_tab="new",
            health_benefits=health_benefits,
        )
    elif request.method == "POST":
        # Get the form data
        ssn = request.form.get("ssn")
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
        birth_date = request.form.get("dob")
        employee_number = request.form.get("employee_number")
        street_address = request.form.get("street_address")
        city = request.form.get("city")
        state = request.form.get("state")
        zip_code = request.form.get("zip_code")
        phone_number = request.form.get("phone_number")
        academic_degree = request.form.get("academic_degree")
        gender = request.form.get("gender")
        years_of_experience = request.form.get("years_of_experience")

        health_benefit = request.form.get("health_benefit")

        add_employee(
            {
                "ssn": ssn,
                "employee_number": employee_number,
                "first_name": first_name,
                "last_name": last_name,
                "dob": birth_date,
                "street_address": street_address,
                "city": city,
                "state": state,
                "zip_code": zip_code,
                "phone_number": phone_number,
                "academic_degree": academic_degree,
                "gender": gender,
                "years_of_experience": years_of_experience,
            }
        )

        # Get the current date i nthe format YYYY-MM-DD
        current_date = datetime.now().strftime("%Y-%m-%d")

        insert_employee_benefit_query(ssn, health_benefit, current_date, None)

        flash("Employee created successfully", "success")
    # redirect to the employees page
    return redirect(url_for("employees.get_all_employees_route"))


@employees_bp.route("/update", methods=["GET"])
def update_employee():
    employees = get_all_employees()
    ssn = request.args.get("employee_ssn")
    employee = get_employee_by_id(ssn)
    return render_template(
        "employees/update.html",
        primary_tab="employees",
        secondary_tab="update",
        employees=employees,
        selected_employee=employee,
    )


@employees_bp.route("/update", methods=["POST"])
def update_employee_post():
    ssn = request.form.get("ssn")
    first_name = request.form.get("first_name")
    last_name = request.form.get("last_name")
    birth_date = request.form.get("dob")
    street_address = request.form.get("street_address")
    city = request.form.get("city")
    state = request.form.get("state")
    zip_code = request.form.get("zip_code")
    phone_number = request.form.get("phone_number")
    academic_degree = request.form.get("academic_degree")
    employee_number = request.form.get("employee_number")
    gender = request.form.get("gender")
    years_of_experience = request.form.get("years_of_experience")

    update_employee_query(
        {
            "ssn": ssn,
            "employee_number": employee_number,
            "first_name": first_name,
            "last_name": last_name,
            "dob": birth_date,
            "street_address": street_address,
            "city": city,
            "state": state,
            "zip_code": zip_code,
            "phone_number": phone_number,
            "academic_degree": academic_degree,
            "gender": gender,
            "years_of_experience": years_of_experience,
        }
    )

    flash("Employee updated successfully", "success")
    return redirect(url_for("employees.get_all_employees_route"))


@employees_bp.route("/delete", methods=["POST"])
def delete_employee():
    ssn = request.form.get("ssn")

    # Need to make sure that the employee is not currently a project leader
    # If they are, they cannot be deleted
    projects_leads = get_projects_with_project_leaders_by_ssn_query(ssn)
    if projects_leads:
        flash("Cannot delete an employee that is an active project leader", "error")
        return redirect(url_for("employees.get_all_employees_route"))

    delete_employee_query(ssn)
    flash("Employee deleted successfully", "success")
    return redirect(url_for("employees.get_all_employees_route"))


# The code above is a snippet from employees.py. It is a blueprint that defines the route for the employees page.:w
