from flask import Blueprint, render_template, request
from queries.employee import (
    get_employee_by_id,
    get_all_positions_of_employee,
    get_departments_by_employee,
)
from queries.employees import get_all_employees
from queries.benefits import get_benefits_by_employee_ssn_query
from queries.employeeproject import get_projects_by_employee_ssn_query

employee_bp = Blueprint("employee", __name__, url_prefix="/employee")


@employee_bp.route("/", methods=["GET"])
def get_employee_details():
    employee_ssn = request.args.get("ssn")
    employee = None
    if employee_ssn:
        employee = get_employee_by_id(employee_ssn)
    employees = get_all_employees()
    return render_template(
        "employee/index.html",
        primary_tab="employee_details",
        secondary_tab="overview",
        employees=employees,
        employee=employee,
    )


@employee_bp.route("/departments", methods=["GET"])
def get_employee_departments():
    employee_ssn = request.args.get("ssn")
    departments = []
    if employee_ssn:
        departments = get_departments_by_employee(employee_ssn)
    employees = get_all_employees()
    return render_template(
        "employee/departments.html",
        primary_tab="employee_details",
        secondary_tab="departments",
        employees=employees,
        departments=departments,
        employee_ssn=employee_ssn,
    )


@employee_bp.route("/positions", methods=["GET"])
def get_employee_positions():
    employee_ssn = request.args.get("ssn")
    positions = []
    if employee_ssn:
        positions = get_all_positions_of_employee(employee_ssn)
    employees = get_all_employees()
    return render_template(
        "employee/positions.html",
        primary_tab="employee_details",
        secondary_tab="positions",
        employees=employees,
        positions=positions,
        employee_ssn=employee_ssn,
    )


@employee_bp.route("/projects", methods=["GET"])
def get_employee_projects():
    employee_projects = get_projects_by_employee_ssn_query(request.args.get("ssn"))
    employees = get_all_employees()
    return render_template(
        "employee/projects.html",
        primary_tab="employee_details",
        secondary_tab="projects",
        employee_projects=employee_projects,
        employees=employees,
    )


@employee_bp.route("/benefits", methods=["GET"])
def get_employee_benefits():
    employee_benefits = get_benefits_by_employee_ssn_query(request.args.get("ssn"))
    employees = get_all_employees()
    return render_template(
        "employee/benefits.html",
        primary_tab="employee_details",
        secondary_tab="benefits",
        employee_benefits=employee_benefits,
        employees=employees,
    )
