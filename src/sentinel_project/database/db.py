from pathlib import Path
import sqlite3


class DatabaseManager:
    """SQLite Database Manager"""


    def __init__(self):

        project_root = Path(__file__).resolve().parents[3]

        self.database_path = (
            project_root /
            "data" /
            "system_telemetry.db"
        )

        self.connection = sqlite3.connect(
            self.database_path,
            check_same_thread=False
        )

        self.connection.row_factory = sqlite3.Row




    def execute(self, query: str, params: tuple = ()):

        cursor = self.connection.cursor()

        cursor.execute(query, params)

        rows = cursor.fetchall()

        return [dict(row) for row in rows]
    



    def execute_non_query(self, query: str, params: tuple = ()):

        cursor = self.connection.cursor()

        cursor.execute(query, params)

        self.connection.commit()




    def get_tables(self):

        sql = """
        SELECT name
        FROM sqlite_master
        WHERE type='table';
        """

        return self.execute(sql)
    

    

    def get_schema(self):

        schema = {}

        tables = self.get_tables()

        for table in tables:

            table_name = table["name"]

            columns = self.execute(
                f"PRAGMA table_info({table_name});"
            )

            schema[table_name] = columns

        return schema


db = DatabaseManager()