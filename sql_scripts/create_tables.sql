-- Employee Table

CREATE TABLE IF NOT EXISTS Employee (
    ssn CHAR(11) PRIMARY KEY,
    employee_number INT UNIQUE NOT NULL,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    dob DATE NOT NULL,
    street_address VARCHAR(100) NOT NULL,
    city VARCHAR(50) NOT NULL,
    state CHAR(2) NOT NULL,
    zip_code CHAR(10) NOT NULL,
    phone_number CHAR(25),
    academic_degree VARCHAR(50),
    gender CHAR(1),
    years_of_experience INT CHECK (years_of_experience >= 0)
);

-- JobPosition Table
CREATE TABLE IF NOT EXISTS JobPosition (
    name VARCHAR(50) PRIMARY KEY,
    min_salary DECIMAL(10, 2) NOT NULL,
    max_salary DECIMAL(10, 2) NOT NULL
);

-- EmployeeJobPosition Table
CREATE TABLE IF NOT EXISTS EmployeeJobPosition (
    employee_ssn CHAR(11),
    job_position_name VARCHAR(50),
    start_date DATE NOT NULL,
    end_date DATE,
    salary DECIMAL(10, 2) NOT NULL,
    PRIMARY KEY (employee_ssn, job_position_name, start_date),
    UNIQUE (employee_ssn, job_position_name, end_date),
    FOREIGN KEY (employee_ssn) REFERENCES Employee(ssn) ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (job_position_name) REFERENCES JobPosition(name) ON DELETE CASCADE ON UPDATE CASCADE
);

-- Department Table
CREATE TABLE IF NOT EXISTS Department (
    name VARCHAR(50) PRIMARY KEY
);

-- EmployeeDepartment Table
CREATE TABLE IF NOT EXISTS EmployeeDepartment (
    employee_ssn CHAR(11),
    department_name VARCHAR(50),
    start_date DATE NOT NULL,
    end_date DATE,
    PRIMARY KEY (employee_ssn, department_name, start_date),
    UNIQUE (employee_ssn, department_name, end_date),
    FOREIGN KEY (employee_ssn) REFERENCES Employee(ssn) ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (department_name) REFERENCES Department(name) ON DELETE CASCADE ON UPDATE CASCADE
);

-- Benefit Table
CREATE TABLE IF NOT EXISTS Benefit (
    name VARCHAR(100) PRIMARY KEY
);

-- EmployeeBenefit Table
CREATE TABLE IF NOT EXISTS EmployeeBenefit (
    benefit_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_ssn CHAR(11),
    benefit_name VARCHAR(100),
    start_date DATE NOT NULL,
    end_date DATE,
    UNIQUE (employee_ssn, benefit_name, start_date),
    UNIQUE (employee_ssn, benefit_name, end_date),
    FOREIGN KEY (employee_ssn) REFERENCES Employee(ssn) ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (benefit_name) REFERENCES Benefit(name) ON DELETE CASCADE ON UPDATE CASCADE
);

-- ProjectStatus Table
CREATE TABLE IF NOT EXISTS ProjectStatus (
    status VARCHAR(20) PRIMARY KEY CHECK (status IN ('new', 'in-progress', 'completed', 'on-hold'))
);

-- Project Table
CREATE TABLE IF NOT EXISTS Project (
    project_id INT AUTO_INCREMENT PRIMARY KEY,
    project_name VARCHAR(100) NOT NULL,
    department_name VARCHAR(50),
    status VARCHAR(20),
    FOREIGN KEY (department_name) REFERENCES Department(name) ON UPDATE CASCADE,
    FOREIGN KEY (status) REFERENCES ProjectStatus(status) ON UPDATE CASCADE
);

-- ProjectRole Table
CREATE TABLE IF NOT EXISTS ProjectRole (
    role_name VARCHAR(50) PRIMARY KEY
);

-- EmployeeProject Table
CREATE TABLE IF NOT EXISTS EmployeeProject (
    employeeproject_id INT AUTO_INCREMENT PRIMARY KEY,
    project_id INT,
    employee_ssn CHAR(11),
    start_date DATE NOT NULL,
    end_date DATE,
    project_role VARCHAR(50),
    UNIQUE (project_id, employee_ssn, start_date),
    UNIQUE (project_id, employee_ssn, end_date),
    FOREIGN KEY (project_id) REFERENCES Project(project_id) ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (employee_ssn) REFERENCES Employee(ssn) ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (project_role) REFERENCES ProjectRole(role_name) ON UPDATE CASCADE
);

