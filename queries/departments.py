from db_util import use_db_cursor


@use_db_cursor
def get_all_departments_query(cursor):
    query = "SELECT * FROM Department;"
    cursor.execute(query)
    return cursor.fetchall()

@use_db_cursor
def get_all_departments_with_counts_query(cursor):
    query = """
    WITH EmployeeCounts as (
        SELECT department_name, COUNT(*) as num_employees
        FROM EmployeeDepartment
        WHERE end_date is NULL
        GROUP BY department_name
    ),
    ProjectCounts as (
        SELECT department_name, COUNT(*) as num_projects
        From Project
        WHERE status = 'in-progress' OR status ='new'
        GROUP BY department_name
    )
    SELECT Department.name, EmployeeCounts.num_employees, ProjectCounts.num_projects
    FROM Department
    LEFT JOIN EmployeeCounts ON Department.name = EmployeeCounts.department_name
    LEFT JOIN ProjectCounts ON Department.name = ProjectCounts.department_name;
    """
    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def add_employee_department(
    cursor, employee_ssn, department_name, start_date, end_date
):
    if end_date == "":
        end_date = None

    query = "INSERT INTO EmployeeDepartment (employee_ssn, department_name, start_date, end_date) VALUES (%s, %s, %s, %s);"
    cursor.execute(query, (employee_ssn, department_name, start_date, end_date))


@use_db_cursor
def add_department_query(cursor, department_name):
    query = "INSERT INTO Department (name) VALUES (%s);"
    cursor.execute(query, (department_name,))


@use_db_cursor
def update_department_query(cursor, department_name, new_department_name):
    query = "UPDATE Department SET name = %s WHERE name = %s;"
    cursor.execute(query, (new_department_name, department_name))


@use_db_cursor
def delete_department_query(cursor, department_name):
    query = "DELETE FROM Department WHERE name = %s;"
    cursor.execute(query, (department_name,))


@use_db_cursor
def get_employee_department_by_ssn_and_department_and_start_date_query(
    cursor, ssn, department_name, start_date
):
    query = """
    SELECT * 
    FROM EmployeeDepartment
    WHERE employee_ssn = %s AND department_name = %s AND start_date = %s;
    """
    cursor.execute(query, (ssn, department_name, start_date))
    return cursor.fetchone()


@use_db_cursor
def update_employee_department_query(
    cursor, ssn, department_name, start_date, end_date
):
    query = """
    UPDATE EmployeeDepartment
    SET end_date = %s
    WHERE employee_ssn = %s AND department_name = %s AND start_date = %s;
    """
    cursor.execute(query, (end_date, ssn, department_name, start_date))


@use_db_cursor
def delete_employee_department_query(cursor, ssn, department_name, start_date):
    query = """
    DELETE FROM EmployeeDepartment
    WHERE employee_ssn = %s AND department_name = %s AND start_date = %s;
    """
    cursor.execute(query, (ssn, department_name, start_date))
