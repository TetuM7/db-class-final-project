# db_util.py
from flask import g
import pymysql
import os
import pymysql.cursors
from functools import wraps


def get_db():
    """
    Get a database connection for the current request.
    """
    if "db" not in g:
        g.db = pymysql.connect(
            host=os.getenv("MYSQL_HOST"),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            db=os.getenv("MYSQL_DATABASE"),
            cursorclass=pymysql.cursors.DictCursor,
        )
    return g.db


def close_db(exception=None):
    """
    Close the database connection at the end of the request.
    """
    db = g.pop("db", None)
    if db is not None:
        db.close()


def use_db_cursor(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            db = get_db()
            cursor = db.cursor()
            result = func(cursor, *args, **kwargs)
            db.commit()
            return result
        except Exception as e:
            # Log the exception
            print(f"Database error in {func.__name__}: {e}")
            db.rollback()
            raise e

        finally:
            if cursor:
                cursor.close()

    return wrapper
