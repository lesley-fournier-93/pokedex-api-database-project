from backend.database import execute_sql_file


def create_database_objects():
    execute_sql_file("sql/01_create_tables.sql")
    return {
        "status": "success",
        "message": "PostgreSQL tables were recreated successfully."
    }


def run_clean_transformation():
    execute_sql_file("sql/02_create_clean_tables.sql")
    return {
        "status": "success",
        "message": "Clean transformation completed successfully."
    }


def run_reporting_views():
    execute_sql_file("sql/03_create_reporting_views.sql")
    return {
        "status": "success",
        "message": "Reporting views were created successfully."
    }
