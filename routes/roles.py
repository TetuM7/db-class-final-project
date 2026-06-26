from flask import Blueprint, render_template, redirect, url_for, request, flash
from queries.roles import (
    get_all_project_roles_query,
    insert_project_role_query,
    update_project_role_query,
    delete_project_role_query,
)

roles_bp = Blueprint("roles", __name__, url_prefix="/roles")


@roles_bp.route("/", methods=["GET"])
def get_all_roles():
    roles = get_all_project_roles_query()
    return render_template(
        "roles/index.html", primary_tab="roles", secondary_tab="all", roles=roles
    )


@roles_bp.route("/create", methods=["GET", "POST"])
def create_role():
    if request.method == "GET":
        return render_template(
            "roles/create.html", primary_tab="roles", secondary_tab="create"
        )
    elif request.method == "POST":
        role_name = request.form.get("role_name")
        insert_project_role_query(role_name)
        flash("Role created successfully", "success")
        return redirect(url_for("roles.get_all_roles"))


@roles_bp.route("/delete", methods=["POST"])
def delete_role():
    name = request.form.get("role_name")
    if name == "Leader":
        flash("Cannot delete the Leader role", "danger")
        return redirect(url_for("roles.get_all_roles"))
    delete_project_role_query(name)
    flash("Role deleted successfully", "success")
    return redirect(url_for("roles.get_all_roles"))


@roles_bp.route("/update", methods=["GET", "POST"])
def update_role():
    if request.method == "GET":
        roles = get_all_project_roles_query()
        return render_template(
            "roles/update.html",
            primary_tab="roles",
            secondary_tab="update",
            roles=roles,
        )
    elif request.method == "POST":
        old_role_name = request.form.get("old_role_name")
        new_role_name = request.form.get("new_role_name")
        if old_role_name == "Leader":
            flash("Cannot update the Leader role", "danger")
            return redirect(url_for("roles.get_all_roles"))
        update_project_role_query(old_role_name, new_role_name)
        flash("Role updated successfully", "success")
        return redirect(url_for("roles.get_all_roles"))
