from db_util import use_db_cursor

# Projects
@use_db_cursor
def get_all_projects_query(cursor):
    query = "SELECT * FROM Project;"
    cursor.execute(query)
    return cursor.fetchall()




@use_db_cursor
def get_projects_by_department(cursor, department):
    query = """
    SELECT *
    FROM Project
    WHERE department_name = %s;
    """
    cursor.execute(query, (department,))
    return cursor.fetchall()


@use_db_cursor
def get_projects_filtered_by_status_query(cursor, status):
    query = """
    SELECT *
    FROM Project
    WHERE status = %s;
    """
    cursor.execute(query, (status,))
    return cursor.fetchall()


@use_db_cursor
def get_all_active_projects(cursor):
    query = """
    SELECT *
    FROM Project
    WHERE status = 'in-progress'
    OR status = 'new';
    """
    cursor.execute(query)
    return cursor.fetchall()

@use_db_cursor
def add_project_query(cursor, project_name, department_name, project_status):
    query = "INSERT INTO Project (project_name, department_name, status) VALUES (%s, %s, %s);"
    cursor.execute(query, (project_name, department_name, project_status))


@use_db_cursor
def delete_project_query(cursor, project_id):
    query = "DELETE FROM Project WHERE project_id = %s;"
    cursor.execute(query, (project_id,))


@use_db_cursor
def update_project_query(
    cursor, project_id, new_project_name, new_department_name, new_status
):
    query = "UPDATE Project SET project_name = %s, department_name = %s, status = %s WHERE project_id = %s;"
    cursor.execute(
        query, (new_project_name, new_department_name, new_status, project_id)
    )

# Project Statuses

@use_db_cursor
def get_all_project_statuses_query(cursor):
    query = "SELECT * FROM ProjectStatus;"
    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def get_all_project_statuses_with_count_query(cursor):
    query = """
    SELECT ProjectStatus.status, COUNT(Project.project_id) as num_projects
    FROM ProjectStatus
    LEFT JOIN Project ON ProjectStatus.status = Project.status
    GROUP BY ProjectStatus.status;
    """
    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def add_project_status_query(cursor, status):
    query = "INSERT INTO ProjectStatus (status) VALUES (%s);"
    cursor.execute(query, (status,))


@use_db_cursor
def update_project_status_name_query(cursor, old_status, new_status):
    query = "UPDATE ProjectStatus SET status = %s WHERE status = %s;"
    cursor.execute(query, (new_status, old_status))


@use_db_cursor
def delete_project_status_query(cursor, status):
    query = "DELETE FROM ProjectStatus WHERE status = %s;"
    cursor.execute(query, (status,))


@use_db_cursor
def get_projects_with_project_leaders_query(cursor):
    query = """
    SELECT Project.project_id, Project.project_name, Project.status, Employee.ssn, Employee.first_name, Employee.last_name, EmployeeProject.start_date
    FROM EmployeeProject
    JOIN Employee ON EmployeeProject.employee_ssn = Employee.ssn
    JOIN Project ON EmployeeProject.project_id = Project.project_id
    WHERE EmployeeProject.project_role = 'Leader'
    AND EmployeeProject.end_date IS NULL;
    """
    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def get_projects_with_project_leaders_by_ssn_query(cursor, ssn):
    query = """
    SELECT Project.project_id, Project.project_name, Project.status, Employee.ssn, Employee.first_name, Employee.last_name, EmployeeProject.start_date
    FROM EmployeeProject
    JOIN Employee ON EmployeeProject.employee_ssn = Employee.ssn
    JOIN Project ON EmployeeProject.project_id = Project.project_id
    WHERE EmployeeProject.project_role = 'Leader'
    AND EmployeeProject.end_date IS NULL
    AND Employee.ssn = %s;
    """
    cursor.execute(query, (ssn,))
    return cursor.fetchall()
