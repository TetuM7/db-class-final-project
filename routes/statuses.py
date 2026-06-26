from flask import Blueprint, render_template, request, flash, redirect, url_for

from queries.projects import (
    get_all_project_statuses_query,
    get_all_project_statuses_with_count_query,
    update_project_status_name_query,
    add_project_status_query,
    delete_project_status_query,
)

statuses_bp = Blueprint("statuses", __name__, url_prefix="/statuses")


@statuses_bp.route("/", methods=["GET"])
def get_all_statuses():
    statuses = get_all_project_statuses_with_count_query()
    return render_template(
        "statuses/index.html",
        primary_tab="statuses",
        secondary_tab="all",
        statuses=statuses,
    )


@statuses_bp.route("/update", methods=["GET", "POST"])
def update_status():
    if request.method == "GET":
        statuses = get_all_project_statuses_query()
        return render_template(
            "statuses/update.html",
            primary_tab="statuses",
            secondary_tab="update",
            statuses=statuses,
        )
    elif request.method == "POST":
        status = request.form.get("status")
        new_status = request.form.get("new_status")
        update_project_status_name_query(status, new_status)
        flash("Status updated successfully", "success")
        return redirect(url_for("statuses.get_all_statuses"))


@statuses_bp.route("/create", methods=["GET", "POST"])
def create_status():
    if request.method == "GET":
        return render_template(
            "statuses/new.html",
            primary_tab="statuses",
            secondary_tab="create",
        )
    elif request.method == "POST":
        status = request.form.get("status")
        add_project_status_query(status)
        flash("Status created successfully", "success")
        return redirect(url_for("statuses.get_all_statuses"))


@statuses_bp.route("/delete", methods=["POST"])
def delete_status():
    status = request.form.get("status")
    delete_project_status_query(status)
    flash("Status deleted successfully", "success")
    return redirect(url_for("statuses.get_all_statuses"))
