from flask import Blueprint, render_template, request, redirect, url_for, flash
from datetime import datetime
from queries.departments import get_all_departments_query
from queries.employeeproject import insert_employee_project_query
from queries.projects import (
    get_all_active_projects,
    get_all_projects_query,
    get_all_project_statuses_query,
    add_project_query,
    delete_project_query,
    get_projects_by_department,
    get_projects_filtered_by_status_query,
    get_projects_with_project_leaders_query,
    update_project_query,
)
from queries.project import (
    get_project_by_project_id,
    get_project_info_by_name_and_status_and_department_query,
)
from queries.employees import get_all_employees

projects_bp = Blueprint("projects", __name__, url_prefix="/projects")


@projects_bp.route("/", methods=["GET"])
def get_all_projects():

    projects = get_all_projects_query()

    return render_template(
        "projects/index.html",
        primary_tab="projects",
        secondary_tab="all",
        projects=projects,
    )


@projects_bp.route("/create", methods=["GET", "POST"])
def create_project():
    if request.method == "GET":
        employees = get_all_employees()
        departments = get_all_departments_query()
        project_statuses = get_all_project_statuses_query()
        return render_template(
            "projects/create.html",
            primary_tab="projects",
            secondary_tab="create",
            departments=departments,
            employees=employees,
            project_statuses=project_statuses,
        )
    elif request.method == "POST":
        project_name = request.form.get("project_name")
        department_name = request.form.get("department_name")
        project_status = request.form.get("project_status")
        project_leader_ssn = request.form.get("project_leader_ssn")

        # insert into employee_project
        add_project_query(project_name, department_name, project_status)
        current_date = datetime.now().strftime("%Y-%m-%d")

        inserted_project = get_project_info_by_name_and_status_and_department_query(
            project_name, project_status, department_name
        )
        project_id = inserted_project["project_id"]

        insert_employee_project_query(
            project_leader_ssn, project_id, "Leader", current_date, None
        )

        flash("Project created successfully", "success")
        return redirect(url_for("projects.get_all_projects"))


@projects_bp.route("/delete", methods=["POST"])
def delete_project():
    project_id = request.form.get("project_id")
    delete_project_query(project_id)
    flash("Project deleted successfully", "success")
    return redirect(url_for("projects.get_all_projects"))


@projects_bp.route("/update", methods=["GET", "POST"])
def update_project():
    if request.method == "GET":
        project_id = request.args.get("project_id")
        project = get_project_by_project_id(project_id)
        projects = get_all_projects_query()
        departments = get_all_departments_query()
        project_statuses = get_all_project_statuses_query()
        return render_template(
            "projects/update.html",
            primary_tab="projects",
            secondary_tab="update",
            selected_project=project,
            projects=projects,
            departments=departments,
            project_statuses=project_statuses,
        )
    elif request.method == "POST":
        project_id = request.form.get("project_id")
        project_name = request.form.get("project_name")
        department_name = request.form.get("department_name")
        project_status = request.form.get("project_status")

        update_project_query(project_id, project_name, department_name, project_status)
        flash("Project updated successfully", "success")

        return redirect(url_for("projects.get_all_projects"))


@projects_bp.route("/search_by_status", methods=["GET"])
def search_by_status():
    project_status = request.args.get("status")
    if project_status == 'active':
        projects = get_all_active_projects()
    else:
        projects = get_projects_filtered_by_status_query(project_status)
    all_statuses = get_all_project_statuses_query()
    return render_template(
        "projects/by_status.html",
        primary_tab="projects",
        secondary_tab="search_by_status",
        projects=projects,
        project_statuses=all_statuses,
    )

@projects_bp.route("/search_by_department", methods=["GET"])
def search_by_department():
    department = request.args.get("department")
    all_departments = get_all_departments_query()
    projects = get_projects_by_department(department)
    return render_template(
            "projects/by_department.html",
            primary_tab="projects",
            secondary_tab="search_by_department",
            projects=projects,
            departments=all_departments
            )


@projects_bp.route("/leaders", methods=["GET"])
def get_project_leaders():
    projects_and_leaders = get_projects_with_project_leaders_query()
    return render_template(
        "projects/leaders.html",
        primary_tab="projects",
        secondary_tab="leaders",
        projects=projects_and_leaders,
    )
