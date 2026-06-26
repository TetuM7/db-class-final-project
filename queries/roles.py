from db_util import use_db_cursor


@use_db_cursor
def get_all_project_roles_query(cursor):
    query = "SELECT * FROM ProjectRole;"
    cursor.execute(query)
    return cursor.fetchall()


@use_db_cursor
def update_project_role_query(cursor, role_name, new_role_name):
    query = "UPDATE ProjectRole SET role_name = %s WHERE role_name = %s;"
    cursor.execute(query, (new_role_name, role_name))


@use_db_cursor
def insert_project_role_query(cursor, role_name):
    query = "INSERT INTO ProjectRole (role_name) VALUES (%s);"
    cursor.execute(query, (role_name,))


@use_db_cursor
def delete_project_role_query(cursor, role_name):
    query = "DELETE FROM ProjectRole WHERE role_name = %s;"
    cursor.execute(query, (role_name,))
