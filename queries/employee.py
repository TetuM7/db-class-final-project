from db_util import use_db_cursor


@use_db_cursor
def get_employee_by_id(cursor, employee_id):
    cursor.execute("SELECT * FROM Employee WHERE ssn = %s", (employee_id,))
    return cursor.fetchone()


@use_db_cursor
def get_departments_by_employee(cursor, employee_ssn):
    query = """
    SELECT EmployeeDepartment.*
    FROM EmployeeDepartment
    WHERE EmployeeDepartment.employee_ssn = %s
    ORDER BY EmployeeDepartment.start_date DESC;
    """

    cursor.execute(query, (employee_ssn,))

    return cursor.fetchall()


@use_db_cursor
def get_all_positions_of_employee(cursor, employee_id):
    query = """
    SELECT *
    FROM EmployeeJobPosition
    WHERE EmployeeJobPosition.employee_ssn = %s
    ORDER BY EmployeeJobPosition.salary DESC;
    """
    cursor.execute(query, (employee_id,))
    return cursor.fetchall()


