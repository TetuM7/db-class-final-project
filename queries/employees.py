from db_util import use_db_cursor


@use_db_cursor
def get_all_employees(cursor):
    cursor.execute("SELECT * FROM Employee ORDER BY first_name ASC")
    return cursor.fetchall()


@use_db_cursor
def get_employees_filtered_by_department(cursor, department_name):
    query = """
    SELECT Employee.*
    FROM Employee
    JOIN EmployeeDepartment ON Employee.ssn = EmployeeDepartment.employee_ssn
    WHERE EmployeeDepartment.department_name LIKE %s AND EmployeeDepartment.end_date IS NULL
    """
    cursor.execute(query, (f"%{department_name}%",))
    return cursor.fetchall()


@use_db_cursor
def get_employees_filtered_by_project(cursor, project_id):
    query = """
    SELECT Employee.*
    FROM Employee
    JOIN EmployeeProject ON Employee.ssn = EmployeeProject.employee_ssn
    WHERE EmployeeProject.project_id = %s AND EmployeeProject.end_date IS NULL
    
    """
    cursor.execute(query, (project_id,))
    return cursor.fetchall()


@use_db_cursor
def get_employees_with_most_common(cursor, field):

    # Uses a subquery to get the most common value of the field, then selects all employees with that value
    query = f"""
    WITH FieldCounts AS (
        SELECT {field}, COUNT(*) AS field_count
        FROM Employee
        GROUP BY {field}
    ),
    MaxCount AS (
        SELECT MAX(field_count) AS max_count
        FROM FieldCounts
    )
    SELECT Employee.*
    FROM Employee
    JOIN FieldCounts ON Employee.{field} = FieldCounts.{field}
    JOIN MaxCount ON FieldCounts.field_count = MaxCount.max_count;
    """

    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def get_employees_with_salary_increase(cursor, percentage_increase):

    # Given a percentage increase, selects all employees whose salary has increased by at least that percentage
    # Need to find the lowest salary for each employee, then compare it to the current salary
    # All Employee salaries are in the EmployeeJobPosition relatoin
    query = f"""
    SELECT Employee.*, emp_salaries.min_salary, emp_salaries.max_salary FROM Employee
    JOIN (
        SELECT employee_ssn, MIN(salary) AS min_salary, MAX(salary) AS max_salary
        FROM EmployeeJobPosition
        GROUP BY employee_ssn

    ) as emp_salaries ON Employee.ssn = emp_salaries.employee_ssn
    WHERE max_salary/min_salary >= {percentage_increase}
    """

    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def add_employee(cursor, employee):
    query = """
    INSERT INTO Employee (
        ssn, employee_number, first_name, last_name, dob, street_address, city, state, zip_code, phone_number,
        academic_degree, gender, years_of_experience
    ) VALUES (
        %(ssn)s, %(employee_number)s, %(first_name)s, %(last_name)s, %(dob)s, %(street_address)s, %(city)s, 
        %(state)s, %(zip_code)s, %(phone_number)s, %(academic_degree)s, %(gender)s, %(years_of_experience)s
    )
    """
    cursor.execute(query, employee)


@use_db_cursor
def update_employee_query(cursor, employee):
    query = """
    UPDATE Employee
    SET 
        first_name = %(first_name)s,
        last_name = %(last_name)s,
        dob = %(dob)s,
        street_address = %(street_address)s,
        city = %(city)s,
        state = %(state)s,
        zip_code = %(zip_code)s,
        phone_number = %(phone_number)s,
        academic_degree = %(academic_degree)s,
        gender = %(gender)s,
        years_of_experience = %(years_of_experience)s
    WHERE ssn = %(ssn)s
    """
    cursor.execute(query, employee)


@use_db_cursor
def delete_employee_query(cursor, employee_id):
    query = "DELETE FROM Employee WHERE ssn = %s"
    cursor.execute(query, (employee_id,))
