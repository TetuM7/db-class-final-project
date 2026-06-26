## Intro to Databases Final Project

### By: Reed Uhlik & Tetu Mbah

This site uses Flask and PyMySQL to connect to a local MYSQL database.

## Project Structure

There are three main directories in this project:

1. `routes` - Contains the routes for the application
2. `templates` - Contains the HTML templates for the application
3. `queries` - Contains the SQL queries for the application that are called from routes

## Setup Instructions

1. Clone the repository
2. Make sure you have mysql community server installed
3. Create and activate a virtual environment using `python -m venv .env` in the program directory. To install all of the requirements, run `pip install -r requirements.txt`
4. Create a `.vars.env` file in the root directory with the following contents:

```
MYSQL_USER=<your mysql username>
MYSQL_PASSWORD=<your mysql password>
MYSQL_HOST=<your mysql host>
MYSQL_DATABASE=<your mysql database>
SECRET_KEY=<your secret key>
```

5. Seed the database by running `python3 seed_data.py`. If you wish to generate your own data, you can use the sql_scripts/generate_seed_data.py file and customize the number of records generated.
6. Run the application with `flask run` - this will start the application on `127.0.0.1:5000`
