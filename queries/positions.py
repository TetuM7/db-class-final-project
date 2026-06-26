from db_util import use_db_cursor


@use_db_cursor
def get_all_job_positions(cursor):
    query = "SELECT * FROM JobPosition;"
    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def get_job_position_by_name(cursor, position_name):
    query = "SELECT * FROM JobPosition WHERE name = %s;"
    cursor.execute(query, (position_name,))
    return cursor.fetchone()


@use_db_cursor
def get_salary_stats_by_job_position_query(cursor):
    query = """
    SELECT job_position_name, MIN(salary) as min_salary, 
    MAX(salary) as max_salary, 
    AVG(salary) AS avg_salary,
    COUNT(salary) AS employee_count
    FROM EmployeeJobPosition
    WHERE end_date IS NULL
    GROUP BY job_position_name
    ORDER BY avg_salary DESC;

    """
    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def get_gender_pay_gap_by_experience_and_salary(cursor):

    # Get the current salaries of all employees, then group by gender, experience, and job position
    query = """
    WITH CurrentSalaries AS (
        SELECT * FROM EmployeeJobPosition WHERE end_date IS NULL
    )
    SELECT 
        CurrentSalaries.job_position_name, 
    CASE 
        WHEN Employee.years_of_experience BETWEEN 1 AND 3 THEN '1-3'
        WHEN Employee.years_of_experience BETWEEN 4 AND 7 THEN '4-7'
        WHEN Employee.years_of_experience >= 8 THEN '8+'
    END AS experience_tier,
        AVG(CurrentSalaries.salary) AS avg_salary, 
        COUNT(*) AS num_employees,
        Employee.gender
    FROM 
        CurrentSalaries
    JOIN 
        Employee 
    ON 
        CurrentSalaries.employee_ssn = Employee.ssn
    GROUP BY 
        CurrentSalaries.job_position_name, 
        experience_tier,
        Employee.gender
    ORDER BY
        CurrentSalaries.job_position_name,
        experience_tier,
        Employee.gender;
    """
    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def find_underpaid_female_employees_and_if_improved(cursor, threshold):
    query = """WITH CurrentSalaries AS (
        SELECT 
            employee_ssn,
            salary
        FROM EmployeeJobPosition
        WHERE end_date IS NULL
    ),
    AverageSalaries AS (
        SELECT 
            job_position_name,
            CASE 
                WHEN Employee.years_of_experience BETWEEN 1 AND 3 THEN '1-3'
                WHEN Employee.years_of_experience BETWEEN 4 AND 7 THEN '4-7'
                WHEN Employee.years_of_experience >= 8 THEN '8+'
            END AS experience_tier,
            AVG(EmployeeJobPosition.salary) AS avg_salary
        FROM 
            EmployeeJobPosition
        JOIN 
            Employee ON EmployeeJobPosition.employee_ssn = Employee.ssn
        WHERE 
            Employee.gender = 'M'
        GROUP BY 
            job_position_name,
            CASE 
                WHEN Employee.years_of_experience BETWEEN 1 AND 3 THEN '1-3'
                WHEN Employee.years_of_experience BETWEEN 4 AND 7 THEN '4-7'
                WHEN Employee.years_of_experience >= 8 THEN '8+'
            END
    )
    SELECT DISTINCT
        Employee.*,
        ejp.job_position_name,
        CASE 
            WHEN Employee.years_of_experience BETWEEN 1 AND 3 THEN '1-3'
            WHEN Employee.years_of_experience BETWEEN 4 AND 7 THEN '4-7'
            WHEN Employee.years_of_experience >= 8 THEN '8+'
        END AS experience_tier,
        ejp.salary AS flagged_salary,
        avg.avg_salary AS male_average,
        cs.salary AS current_salary,
        Employee.gender
    FROM 
        Employee
    JOIN 
        EmployeeJobPosition ejp ON Employee.ssn = ejp.employee_ssn
    LEFT JOIN 
        AverageSalaries avg ON 
            CASE 
                WHEN Employee.years_of_experience BETWEEN 1 AND 3 THEN '1-3'
                WHEN Employee.years_of_experience BETWEEN 4 AND 7 THEN '4-7'
                WHEN Employee.years_of_experience >= 8 THEN '8+'
            END = avg.experience_tier
            AND avg.job_position_name = ejp.job_position_name
    LEFT JOIN
        CurrentSalaries cs ON ejp.employee_ssn = cs.employee_ssn
    WHERE
        Employee.gender = 'F'
        AND ejp.salary < avg.avg_salary - %s;"""
    cursor.execute(query, (threshold,))
    return cursor.fetchall()





@use_db_cursor
def add_employeejob_position(cursor, ssn, position_name, salary, start_date, end_date):
    query = """
    INSERT INTO EmployeeJobPosition (employee_ssn, job_position_name, salary, start_date, end_date)
    VALUES (%s, %s, %s, %s, %s);
    """
    cursor.execute(query, (ssn, position_name, salary, start_date, end_date))


@use_db_cursor
def update_position_query(
    cursor, position_name, new_position_name, new_minimum_salary, new_maximum_salary
):
    query = """
    UPDATE JobPosition 
    SET name = %s, min_salary = %s, max_salary = %s
    WHERE name = %s;
    """
    cursor.execute(
        query,
        (new_position_name, new_minimum_salary, new_maximum_salary, position_name),
    )


@use_db_cursor
def delete_position_query(cursor, position_name):
    query = "DELETE FROM JobPosition WHERE name = %s;"
    cursor.execute(query, (position_name,))


@use_db_cursor
def get_position_by_ssn_and_position_and_start_date_query(
    cursor, ssn, position_name, start_date
):
    query = """
    SELECT * 
    FROM EmployeeJobPosition
    WHERE employee_ssn = %s AND job_position_name = %s AND start_date = %s;
    """
    cursor.execute(query, (ssn, position_name, start_date))
    return cursor.fetchone()


@use_db_cursor
def get_current_position_by_ssn_query(cursor, ssn):
    query = """
    SELECT * 
    FROM EmployeeJobPosition
    WHERE employee_ssn = %s AND end_date IS NULL;
    """
    cursor.execute(query, (ssn,))
    return cursor.fetchone()


@use_db_cursor
def update_employee_position_query(cursor, ssn, position_name, start_date, end_date):
    query = """
    UPDATE EmployeeJobPosition
    SET end_date = %s
    WHERE employee_ssn = %s AND job_position_name = %s AND start_date = %s;
    """
    cursor.execute(query, (end_date, ssn, position_name, start_date))


@use_db_cursor
def delete_employee_position_query(cursor, ssn, position_name, start_date):
    query = """
    DELETE FROM EmployeeJobPosition
    WHERE employee_ssn = %s AND job_position_name = %s AND start_date = %s;
    """
    cursor.execute(query, (ssn, position_name, start_date))


@use_db_cursor
def add_job_position_query(cursor, position_name, min_salary, max_salary):
    query = """
    INSERT INTO JobPosition (name, min_salary, max_salary)
    VALUES (%s, %s, %s);
    """
    cursor.execute(query, (position_name, min_salary, max_salary))


