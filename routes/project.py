from flask import Blueprint, render_template, request, redirect, url_for, flash
from queries.employeeproject import (
    delete_employee_project_query,
    get_all_employee_projects_query,
    get_current_project_leader_by_project_id_query,
    get_project_by_employeeproject_id_query,
    get_projects_by_project_id__and_date_query,
    get_projects_by_project_id_and_date_and_role_query,
    get_projects_by_project_id_and_role,
    get_projects_by_project_id_query,
    insert_employee_project_query,
    update_employee_project_query,
)
from queries.employees import get_all_employees
from queries.projects import get_all_projects_query
from queries.project import get_project_by_project_id
from queries.roles import get_all_project_roles_query

project_bp = Blueprint("project", __name__, url_prefix="/project")


@project_bp.route("/", methods=["GET"])
def get_project_details():
    project = None
    project_id = request.args.get("project_id")
    if project_id:
        project = get_project_by_project_id(project_id)
    projects = get_all_projects_query()
    return render_template(
        "project/index.html",
        primary_tab="project",
        secondary_tab="overview",
        projects=projects,
        project=project,
    )


@project_bp.route("/roles", methods=["GET"])
def get_project_roles():
    project_id = request.args.get("project_id")
    given_date = request.args.get("given_date")
    selected_role = request.args.get("role")
    roles = get_all_project_roles_query()
    if given_date == '':
        given_date = None
    if selected_role == '' or selected_role == 'all':
        selected_role = None
    employeeprojects = []
    if selected_role is not None and given_date is not None:
        print("1")
        employeeprojects = get_projects_by_project_id_and_date_and_role_query(project_id, given_date, selected_role)
    elif selected_role is not None:
        print("2")
        employeeprojects = get_projects_by_project_id_and_role(project_id, selected_role)
    elif given_date is not None:
        print("3")
        employeeprojects = get_projects_by_project_id__and_date_query(project_id, given_date)
    else:
        print("4")
        employeeprojects = get_projects_by_project_id_query(project_id)
    projects = get_all_projects_query()
    return render_template(
        "project/roles.html",
        primary_tab="project",
        secondary_tab="roles",
        projects=projects,
        roles=roles,
        employee_projects=employeeprojects,
    )


@project_bp.route("/assign", methods=["GET", "POST"])
def assign_project_role():
    if request.method == "GET":
        projects = get_all_projects_query()
        roles = get_all_project_roles_query()
        employees = get_all_employees()
        return render_template(
            "project/assign.html",
            primary_tab="project",
            secondary_tab="assign",
            projects=projects,
            roles=roles,
            employees=employees,
        )
    elif request.method == "POST":
        project_id = request.form.get("project_id")
        employee_ssn = request.form.get("ssn")
        role_name = request.form.get("role_name")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")
        if end_date == "":
            end_date = None

        # If the role is leader, we need to end the current leader role
        if end_date is None and role_name == "Leader":
            current_leader = get_current_project_leader_by_project_id_query(project_id)
            if current_leader:
                update_employee_project_query(
                    current_leader["employeeproject_id"], current_leader["start_date"], start_date
                )
                flash("Current project leader role switched", "success")

        insert_employee_project_query(
            employee_ssn, project_id, role_name, start_date, end_date
        )
        flash("Project role assigned successfully", "success")
        return redirect(url_for("project.get_project_roles", project_id=project_id))


@project_bp.route("/update", methods=["GET", "POST"])
def update_project_role():
    if request.method == "GET":
        employeeproject_id = request.args.get("employeeproject_id")
        employee_project = get_project_by_employeeproject_id_query(employeeproject_id)
        employee_projects = get_all_employee_projects_query()
        return render_template(
            "project/update.html",
            primary_tab="project",
            secondary_tab="update",
            employee_projects=employee_projects,
            employee_project=employee_project,
        )
    elif request.method == "POST":
        employeeproject_id = request.form.get("employeeproject_id")
        role_name = request.form.get("role_name")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")
        employee_project = get_project_by_employeeproject_id_query(employeeproject_id)
        if end_date == "":
            end_date = None

        # If the role is leader and the end date is not null, then the role cannot be updated
        if role_name == "Leader":
            flash("Cannot update the dates of the project leader role", "error")
        else:
            update_employee_project_query(employeeproject_id, start_date, end_date)
            flash("Project role updated successfully", "success")
        return redirect(
            url_for(
                "project.get_project_roles", project_id=employee_project["project_id"]
            )
        )


@project_bp.route("/delete", methods=["POST"])
def delete_project_role():
    employeeproject_id = request.form.get("employeeproject_id")
    # TODO: Implement delete_project_role_query with validation
    employee_project = get_project_by_employeeproject_id_query(employeeproject_id)

    if (
        employee_project["project_role"] == "Leader"
        and employee_project["end_date"] is None
    ):
        flash("Cannot delete a project leader that is currently active", "error")
    else:
        delete_employee_project_query(employeeproject_id)
        flash("Project role deleted successfully", "success")
    return redirect(
        url_for("employee.get_employee_projects", ssn=employee_project["employee_ssn"])
    )

