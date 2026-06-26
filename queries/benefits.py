from db_util import use_db_cursor


@use_db_cursor
def get_all_benefits_query(cursor):
    query = "SELECT * FROM Benefit;"
    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def get_all_employeebenefits_query(cursor):
    query = "SELECT EmployeeBenefit.*, Employee.* FROM EmployeeBenefit JOIN Employee ON Employee.ssn = EmployeeBenefit.employee_ssn;"
    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def get_all_health_benefits(cursor):
    query = "SELECT * FROM Benefit WHERE name LIKE 'Health%';"
    cursor.execute(query)
    return cursor.fetchall()



@use_db_cursor
def get_employee_counts_by_benefits_query(cursor):
    query = "SELECT benefit_name, COUNT(*) AS employee_count FROM EmployeeBenefit WHERE end_date > CURDATE() OR end_date IS NULL GROUP BY benefit_name;"
    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def get_benefits_by_employee_ssn_query(cursor, employee_ssn):
    query = """
    SELECT benefit_id, benefit_name, start_date, end_date
    FROM EmployeeBenefit
    WHERE employee_ssn = %s;
    """
    cursor.execute(query, (employee_ssn,))
    return cursor.fetchall()



@use_db_cursor
def insert_benefit_query(cursor, benefit_name):
    query = "INSERT INTO Benefit (name) VALUES (%s);"
    cursor.execute(query, (benefit_name,))


@use_db_cursor
def update_benefit_query(cursor, old_name, new_name):
    query = "UPDATE Benefit SET name = %s WHERE name = %s;"
    cursor.execute(query, (new_name, old_name))


@use_db_cursor
def delete_benefit_query(cursor, benefit_name):
    query = "DELETE FROM Benefit WHERE name = %s;"
    cursor.execute(query, (benefit_name,))


@use_db_cursor
def insert_employee_benefit_query(
    cursor, employee_ssn, benefit_name, start_date, end_date
):
    query = "INSERT INTO EmployeeBenefit (employee_ssn, benefit_name, start_date, end_date) VALUES (%s, %s, %s, %s);"
    cursor.execute(query, (employee_ssn, benefit_name, start_date, end_date))


@use_db_cursor
def update_employee_benefit_query(
    cursor, benefit_id, employee_ssn, benefit_name, start_date, end_date
):
    query = "UPDATE EmployeeBenefit SET employee_ssn = %s, benefit_name = %s, start_date = %s, end_date = %s WHERE benefit_id = %s;"
    cursor.execute(
        query, (employee_ssn, benefit_name, start_date, end_date, benefit_id)
    )


@use_db_cursor
def delete_employee_benefit_query(cursor, benefit_id):
    query = "DELETE FROM EmployeeBenefit WHERE benefit_id = %s;"
    cursor.execute(query, (benefit_id,))


@use_db_cursor
def get_employeebenefit_by_benefit_id_query(cursor, benefit_id):
    query = "SELECT * FROM EmployeeBenefit WHERE benefit_id = %s;"
    cursor.execute(query, (benefit_id,))
    return cursor.fetchone()


@use_db_cursor
def get_active_health_benefit_by_employee_ssn(cursor, employee_ssn):
    query = f"SELECT * FROM EmployeeBenefit WHERE employee_ssn = '{employee_ssn}' AND benefit_name LIKE 'Health%' AND end_date IS NULL;"
    cursor.execute(query)

    return cursor.fetchone()
