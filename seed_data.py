import os
import pymysql
from dotenv import load_dotenv


def get_db():
    return pymysql.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        db=os.getenv("MYSQL_DATABASE"),
        cursorclass=pymysql.cursors.DictCursor,
    )


def delete_all_tables():
    """
    Delete all user-defined tables in the database, excluding system tables.
    """
    cursor, db = None, None
    try:
        db = get_db()
        cursor = db.cursor()
        cursor.execute(f"DROP DATABASE {os.getenv('MYSQL_DATABASE')};")
        cursor.execute(f"CREATE DATABASE {os.getenv('MYSQL_DATABASE')};")
        db.commit()
        print("DB deleted and created.")
    except Exception as e:
        print(f"Error deleting tables: {e}")
    finally:
        if cursor:
            cursor.close()
        if db:
            db.close()


def create_tables():
    """
    Run the `create_tables.sql` script to create the tables in the database.
    """
    cursor, db = None, None
    try:
        db = get_db()
        cursor = db.cursor()
        with open("sql_scripts/create_tables.sql") as f:
            sql = f.read()
            script = sql.split(";")
            script = [s.strip() for s in script]
            for sql in script:
                if not sql:
                    continue
                cursor.execute(sql)
            db.commit()
        print("Tables created.")
    except Exception as e:
        print(f"Error creating tables: {e}")
    finally:
        if cursor:
            cursor.close()
        if db:
            db.close()


def seed_data():

    cursor, db = None, None
    try:
        db = get_db()
        cursor = db.cursor()
        with open("sql_scripts/seed_data_new.sql") as f:
            sql = f.read()
            scripts = sql.split(";")
            scripts = [script.strip() for script in scripts]
            for script in scripts:
                if not script:
                    continue
                cursor.execute(script)
            db.commit()
        print("Data inserted.")
    except Exception as e:
        print(f"Error seeding data: {e}")
    finally:
        if cursor:
            cursor.close()
        if db:
            db.close()


if __name__ == "__main__":
    load_dotenv(".vars.env")
    delete_all_tables()
    create_tables()
    seed_data()
