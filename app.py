from flask import Flask, redirect, url_for, flash, request
import os
import pymysql
from dotenv import load_dotenv
from flask import Blueprint

from routes.employee import employee_bp
from routes.employees import employees_bp
from routes.projects import projects_bp
from routes.salaries import salaries_bp
from routes.departments import departments_bp
from routes.project import project_bp
from routes.benefits import benefits_bp
from routes.positions import positions_bp
from routes.statuses import statuses_bp
from routes.roles import roles_bp
from db_util import get_db, close_db

app = Flask(__name__)

load_dotenv(".vars.env")
app.secret_key = os.getenv("SECRET_KEY")
app.teardown_appcontext(close_db)

# Register the blueprints to use subrouting
app.register_blueprint(employee_bp)
app.register_blueprint(employees_bp)
app.register_blueprint(projects_bp)
app.register_blueprint(salaries_bp)
app.register_blueprint(departments_bp)
app.register_blueprint(project_bp)
app.register_blueprint(benefits_bp)
app.register_blueprint(positions_bp)
app.register_blueprint(roles_bp)
app.register_blueprint(statuses_bp)


@app.errorhandler(pymysql.Error)
def handle_mysql_error(e):
    # Get just the error message
    error_message = str(e.args[1])
    flash(error_message, "danger")
    # Get the previous URL from the Referer header
    previous_url = request.headers.get("Referer")

    # Redirect to the previous URL if available, otherwise a default route
    return redirect(previous_url or url_for("employees.get_all_employees_route"))


@app.route("/", methods=["GET"])
def index():
    return redirect(url_for("employees.get_all_employees_route"))


if __name__ == "__main__":
    app.run(debug=True)
