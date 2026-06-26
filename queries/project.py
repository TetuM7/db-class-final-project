from db_util import use_db_cursor


@use_db_cursor
def get_project_info_by_name_and_status_and_department_query(
    cursor, project_name, status, department_name
):
    query = """
    SELECT *
    FROM Project
    WHERE project_name = %s
    AND status = %s
    AND department_name = %s;
    """
    cursor.execute(query, (project_name, status, department_name))
    return cursor.fetchone()



@use_db_cursor
def get_project_by_project_id(cursor, project_id):
    query = """
    SELECT *
    FROM Project
    WHERE project_id = %s;
    """
    cursor.execute(query, (project_id,))
    return cursor.fetchone()
