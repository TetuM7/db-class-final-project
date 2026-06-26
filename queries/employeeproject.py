from db_util import use_db_cursor


@use_db_cursor
def get_all_employee_projects_query(cursor):
    query = """
    SELECT Project.*, EmployeeProject.*, Employee.*
    FROM Project
    JOIN EmployeeProject ON Project.project_id = EmployeeProject.project_id
    JOIN Employee ON Employee.ssn = EmployeeProject.employee_ssn
    ORDER BY EmployeeProject.start_date DESC;
    """
    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def get_projects_by_employee_ssn_query(cursor, employee_ssn):
    query = """
    SELECT Project.*, EmployeeProject.*, Employee.*
    FROM Project
    JOIN EmployeeProject ON Project.project_id = EmployeeProject.project_id
    JOIN Employee ON Employee.ssn = EmployeeProject.employee_ssn
    WHERE EmployeeProject.employee_ssn = %s
    ORDER BY EmployeeProject.start_date DESC;
    """
    cursor.execute(query, (employee_ssn,))
    return cursor.fetchall()


@use_db_cursor
def get_projects_by_project_id_query(cursor, project_id):
    query = """
    SELECT Project.*, EmployeeProject.*, Employee.*
    FROM Project
    JOIN EmployeeProject ON Project.project_id = EmployeeProject.project_id
    JOIN Employee ON Employee.ssn = EmployeeProject.employee_ssn
    WHERE Project.project_id = %s
    ORDER BY EmployeeProject.start_date DESC;
    """
    cursor.execute(query, (project_id,))
    return cursor.fetchall()


@use_db_cursor
def get_projects_by_project_id_and_role(cursor, project_id, role):
    query = """
    SELECT Project.*, EmployeeProject.*, Employee.*
    FROM Project
    JOIN EmployeeProject ON Project.project_id = EmployeeProject.project_id
    JOIN Employee ON Employee.ssn = EmployeeProject.employee_ssn
    WHERE Project.project_id = %s
    AND EmployeeProject.project_role = %s
    ORDER BY EmployeeProject.start_date DESC;
    """
    cursor.execute(query, (project_id, role))
    return cursor.fetchall()

@use_db_cursor
def get_projects_by_project_id__and_date_query(cursor, project_id, date):
    query = """
    SELECT Project.*, EmployeeProject.*, Employee.*
    FROM Project
    JOIN EmployeeProject ON Project.project_id = EmployeeProject.project_id
    JOIN Employee ON Employee.ssn = EmployeeProject.employee_ssn
    WHERE Project.project_id = %s
    AND EmployeeProject.start_date <= %s
    AND (EmployeeProject.end_date IS NULL OR EmployeeProject.end_date >= %s)
    ORDER BY EmployeeProject.start_date DESC;
    """
    cursor.execute(query, (project_id, date, date))
    return cursor.fetchall()

@use_db_cursor
def get_projects_by_project_id_and_date_and_role_query(cursor, project_id, date, role):
    query = """
    SELECT Project.*, EmployeeProject.*, Employee.*
    FROM Project
    JOIN EmployeeProject ON Project.project_id = EmployeeProject.project_id
    JOIN Employee ON Employee.ssn = EmployeeProject.employee_ssn
    WHERE Project.project_id = %s
    AND EmployeeProject.start_date <= %s
    AND (EmployeeProject.end_date IS NULL OR EmployeeProject.end_date >= %s)
    AND EmployeeProject.project_role = %s
    ORDER BY EmployeeProject.start_date DESC;
    """
    cursor.execute(query, (project_id, date, date, role))
    return cursor.fetchall()


@use_db_cursor
def get_project_by_employeeproject_id_query(cursor, employeeproject_id):
    query = """
    SELECT Project.*, EmployeeProject.*, Employee.*
    FROM Project
    JOIN EmployeeProject ON Project.project_id = EmployeeProject.project_id
    JOIN Employee ON Employee.ssn = EmployeeProject.employee_ssn
    WHERE EmployeeProject.employeeproject_id = %s;
    """
    cursor.execute(query, (employeeproject_id,))
    return cursor.fetchone()


@use_db_cursor
def insert_employee_project_query(
    cursor, employee_ssn, project_id, project_role, start_date, end_date
):
    query = """
    INSERT INTO EmployeeProject (employee_ssn, project_id, project_role, start_date, end_date)
    VALUES (%s, %s, %s, %s, %s);
    """
    cursor.execute(
        query, (employee_ssn, project_id, project_role, start_date, end_date)
    )


@use_db_cursor
def update_employee_project_query(cursor, employeeproject_id, start_date, end_date):
    query = """
    UPDATE EmployeeProject
    SET start_date = %s, end_date = %s
    WHERE employeeproject_id = %s;
    """
    cursor.execute(query, (start_date, end_date, employeeproject_id))


@use_db_cursor
def delete_employee_project_query(cursor, employeeproject_id):
    query = "DELETE FROM EmployeeProject WHERE employeeproject_id = %s;"
    cursor.execute(query, (employeeproject_id,))


@use_db_cursor
def get_current_project_leader_by_project_id_query(cursor, project_id):
    query = """
    SELECT EmployeeProject.employeeproject_id, Employee.ssn, Employee.first_name, Employee.last_name, EmployeeProject.start_date
    FROM EmployeeProject
    JOIN Employee ON EmployeeProject.employee_ssn = Employee.ssn
    WHERE EmployeeProject.project_id = %s AND EmployeeProject.project_role = 'Leader'
    AND EmployeeProject.end_date IS NULL;
    """
    cursor.execute(query, (project_id,))
    return cursor.fetchone()


