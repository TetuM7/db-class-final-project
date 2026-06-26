import argparse
from faker import Faker
import random
import os

# Initialize Faker
faker = Faker()

# File to save generated SQL
OUTPUT_FILE = "seed_data_new.sql"


def generate_employees(num_employees):
    """Generate SQL for seeding Employee table."""
    sql_statements = []
    ssns = set()  # To ensure unique SSNs

    for _ in range(num_employees):
        ssn = faker.unique.ssn()
        employee_number = faker.unique.random_int(1, 999999)
        first_name = faker.first_name().replace("'", "''")
        last_name = faker.last_name().replace("'", "''")
        dob = faker.date_of_birth(minimum_age=20, maximum_age=60)
        street_address = faker.street_address().replace("'", "''")
        city = faker.city().replace("'", "''")
        state = faker.state_abbr()
        zip_code = faker.zipcode()
        phone_number = faker.phone_number()
        academic_degree = random.choice(["Bachelor", "Master", "PhD"])
        gender = random.choice(["M", "F"])
        years_of_experience = random.randint(2, 10)

        sql_statements.append(
            f"INSERT INTO Employee (ssn, employee_number, first_name, last_name, dob, street_address, city, state, zip_code, phone_number, academic_degree, gender, years_of_experience) "
            f"VALUES ('{ssn}', {employee_number}, '{first_name}', '{last_name}', '{dob}', '{street_address}', '{city}', '{state}', '{zip_code}', '{phone_number}', '{academic_degree}', '{gender}', {years_of_experience});"
        )
        ssns.add(ssn)
    return sql_statements, list(ssns)


def generate_departments():
    """Generate SQL for Department table."""
    departments = ["Engineering", "Marketing", "Human Resources", "Finance", "IT Support"]
    return [f"INSERT INTO Department (name) VALUES ('{dept}');" for dept in departments], departments


def generate_job_positions():
    """Generate SQL for JobPosition table."""
    positions = [
        ("Research Scientist", 70000.00, 120000.00),
        ("Applied Scientist", 75000.00, 130000.00),
        ("Engineer/Programmer", 60000.00, 100000.00),
        ("Senior Programmer", 90000.00, 150000.00),
        ("Director", 120000.00, 200000.00),
    ]
    sql_statements = [
        f"INSERT INTO JobPosition (name, min_salary, max_salary) VALUES ('{name}', {min_salary}, {max_salary});"
        for name, min_salary, max_salary in positions
    ]
    return sql_statements, positions


def generate_project_statuses():
    """Generate SQL for ProjectStatus table."""
    statuses = ["new", "in-progress", "completed"]
    return [f"INSERT INTO ProjectStatus (status) VALUES ('{status}');" for status in statuses], statuses


def generate_projects(num_projects, departments):
    """Generate SQL for Project table."""
    sql_statements = []
    statuses = ["new", "in-progress", "completed"]
    for _ in range(num_projects):
        project_name = faker.catch_phrase().replace("'", "''")
        department_name = random.choice(departments)
        status = random.choice(statuses)

        sql_statements.append(
            f"INSERT INTO Project (project_name, department_name, status) "
            f"VALUES ('{project_name}', '{department_name}', '{status}');"
        )
    #PRoject ID is auto-incremented
    return sql_statements, list(range(1, num_projects + 1))


def generate_benefits():
    """Generate SQL for Benefit table."""
    benefits = [
        "Health Insurance - Company",
        "Health Insurance - Family Member",
        "Health Insurance - Medicare",
        "Health Insurance - Medicaid",
        "Dental Insurance",
        "401k Plan",
        "Life Insurance",
        "Paid Time Off",
    ]
    return [f"INSERT INTO Benefit (name) VALUES ('{benefit}');" for benefit in benefits], benefits


def generate_project_role():
    """Generate SQL for ProjectRole table."""
    roles = ["Leader", "Member", "Developer", "Designer"]
    return [f"INSERT INTO ProjectRole (role_name) VALUES ('{role}');" for role in roles], roles


def generate_employee_job_positions(employee_ssns, job_positions):
    sql_statements = []
    current_salaries = {}

    # Generate current job position for each employee
    for ssn in employee_ssns:
        random_job_position = random.choice(job_positions)
        job_position_name = random_job_position[0]
        start_date = faker.date_between(start_date="-5y", end_date="today")
        salary = round(random.uniform(random_job_position[1] + 5000, random_job_position[2]), 2)
        sql_statements.append(
            f"INSERT INTO EmployeeJobPosition (employee_ssn, job_position_name, start_date, salary) "
            f"VALUES ('{ssn}', '{job_position_name}', '{start_date}', {salary});"
        )
        current_salaries[ssn] = (job_position_name, start_date, salary)

    # Generate past job positions for each employee
    for ssn in employee_ssns:
        num_past_positions = random.randint(0, 3)
        previous_start_date = current_salaries[ssn][1]
        previous_salary = current_salaries[ssn][2]

        for i in range(num_past_positions):
            random_job_position = random.choice(job_positions)
            job_position_name = random_job_position[0]
            end_date = previous_start_date
            start_date = faker.date_between(start_date="-10y", end_date=end_date)
            salary = round(random.uniform(random_job_position[1], previous_salary - 5000), 2)

            sql_statements.append(
                f"INSERT INTO EmployeeJobPosition (employee_ssn, job_position_name, start_date, end_date, salary) "
                f"VALUES ('{ssn}', '{job_position_name}', '{start_date}', '{end_date}', {salary});"
            )

            # Update for next past position
            previous_start_date = start_date
            previous_salary = salary

    return sql_statements


def generate_employee_departments(employee_ssns, departments):
    """Generate SQL for EmployeeDepartment table."""
    sql_statements = []

#   # For each employee, generate a current department
    for ssn in employee_ssns:
        department_name = random.choice(departments)
        start_date = faker.date_between(start_date="-5y", end_date="today")
        sql_statements.append(
            f"INSERT INTO EmployeeDepartment (employee_ssn, department_name, start_date) "
            f"VALUES ('{ssn}', '{department_name}', '{start_date}');"
        )

    # Generate old departments for each employee
    for ssn in employee_ssns:
        for _ in range(random.randint(0, 3)):
            department_name = random.choice(departments)
            start_date = faker.date_between(start_date="-5y", end_date="today")
            end_date = faker.date_between(start_date=start_date, end_date="today")
            sql_statements.append(
                f"INSERT INTO EmployeeDepartment (employee_ssn, department_name, start_date, end_date) "
                f"VALUES ('{ssn}', '{department_name}', '{start_date}', '{end_date}');"
            )

    return sql_statements


def generate_employee_benefits(employee_ssns, benefits):
    """Generate SQL for EmployeeBenefit table."""
    sql_statements = []
    # Generate a current health benefit for each employee
    health_benefits = [benefit for benefit in benefits if "Health" in benefit]
    for ssn in employee_ssns:
        start_date = faker.date_between(start_date="-5y", end_date="today")
        health_benefit = random.choice(health_benefits)
        sql_statements.append(
            f"INSERT INTO EmployeeBenefit (employee_ssn, benefit_name, start_date) "
            f"VALUES ('{ssn}', '{health_benefit}', '{start_date}');"
        )

    # Generate old health benefits for each employee
    for ssn in employee_ssns:
        for _ in range(random.randint(0, 3)):
            start_date = faker.date_between(start_date="-5y", end_date="today")
            end_date = faker.date_between(start_date=start_date, end_date="today")
            health_benefit = random.choice(health_benefits)
            sql_statements.append(
                f"INSERT INTO EmployeeBenefit (employee_ssn, benefit_name, start_date, end_date) "
                f"VALUES ('{ssn}', '{health_benefit}', '{start_date}', '{end_date}');"
            )
    # Generate old or current benefits for each employee (not health ones)
    non_health_benefits = [benefit for benefit in benefits if "Health" not in benefit]

    for ssn in employee_ssns:
        for _ in range(random.randint(0, 3)):
            start_date = faker.date_between(start_date="-5y", end_date="today")
            end_date = random.choice([None, faker.date_between(start_date=start_date, end_date="today")])
            benefit = random.choice(non_health_benefits)
            end_date_value = f"'{end_date}'" if end_date else "NULL"
            sql_statements.append(
                f"INSERT INTO EmployeeBenefit (employee_ssn, benefit_name, start_date, end_date) "
                f"VALUES ('{ssn}', '{benefit}', '{start_date}', {end_date_value});"
            )

    return sql_statements



def generate_employee_project_roles(project_ids, employee_ssns, role_names):

    # Generate a project leader for each project
    sql_statements = []
    for project_id in project_ids:
        employee_ssn = random.choice(employee_ssns)
        start_date = faker.date_between(start_date="-5y", end_date="today")
        sql_statements.append(
            f"INSERT INTO EmployeeProject (employee_ssn, project_id, project_role, start_date) "
            f"VALUES ('{employee_ssn}', {project_id}, 'Leader', '{start_date}');"
        )

    possible_roles = [roles for roles in role_names if roles != "Leader"]
    # Generate between 1 and 5 other roles for each project currently
    for project_id in project_ids:
        for _ in range(random.randint(1, 5)):
            employee_ssn = random.choice(employee_ssns)
            start_date = faker.date_between(start_date="-5y", end_date="today")
            role = random.choice(possible_roles)
            sql_statements.append(
                f"INSERT INTO EmployeeProject (employee_ssn, project_id, project_role, start_date) "
                f"VALUES ('{employee_ssn}', {project_id}, '{role}', '{start_date}');"
            )

    # Generate old roles for each project
    for project_id in project_ids:
        for _ in range(random.randint(3, 10)):
            employee_ssn = random.choice(employee_ssns)
            start_date = faker.date_between(start_date="-5y", end_date="today")
            end_date = faker.date_between(start_date=start_date, end_date="today")
            role = random.choice(role_names)
            sql_statements.append(
                f"INSERT INTO EmployeeProject (employee_ssn, project_id, project_role, start_date, end_date) "
                f"VALUES ('{employee_ssn}', {project_id}, '{role}', '{start_date}', '{end_date}');"
            )
    
    return sql_statements

def generate_seed_sql(args):
    """Generate the complete SQL seed file."""
    sql_statements = []

    # Employees
    employee_sql, employee_ssns = generate_employees(args.employees)
    sql_statements.extend(employee_sql)

    # Departments
    department_sql, departments = generate_departments()
    sql_statements.extend(department_sql)

    # Job Positions
    job_position_sql, job_positions = generate_job_positions()
    sql_statements.extend(job_position_sql)
    # Project Statuses
    status_sql, statuses = generate_project_statuses()
    sql_statements.extend(status_sql)

    # Projects
    project_sql, project_ids = generate_projects(args.projects, departments)
    sql_statements.extend(project_sql)

    # Benefits
    benefit_sql, benefits = generate_benefits()
    sql_statements.extend(benefit_sql)



    # Employee Job Positions
    sql_statements.extend(generate_employee_job_positions(employee_ssns, job_positions))

    # Employee Departments
    sql_statements.extend(generate_employee_departments(employee_ssns, departments))

    # Employee Benefits
    sql_statements.extend(generate_employee_benefits(employee_ssns, benefits))

    # Project Roles
    role_sql, role_names = generate_project_role()
    sql_statements.extend(role_sql)

    # Employee Project Roles
    roles_sql = generate_employee_project_roles(project_ids, employee_ssns, role_names)
    sql_statements.extend(roles_sql)

    # Write to file
    with open(OUTPUT_FILE, "w") as file:
        file.write("-- Seed Data for MySQL Database\n")
        file.write("-- Generated by Python Script\n\n")
        for statement in sql_statements:
            file.write(statement + "\n")

    print(f"SQL seed file '{OUTPUT_FILE}' created successfully!")


def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Generate SQL seed data for MySQL database.")
    parser.add_argument("--employees", type=int, default=50, help="Number of employees to generate.")
    parser.add_argument("--projects", type=int, default=50, help="Number of projects to generate.")
    return parser.parse_args()


def main():
    args = parse_arguments()
    generate_seed_sql(args)


if __name__ == "__main__":
    main()
