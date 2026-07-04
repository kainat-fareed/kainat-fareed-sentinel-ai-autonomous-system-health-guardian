import json
import re

from sentinel_project.database.db import db
from sentinel_project.config.llm import llm


class NL2SQL:

    def __init__(self):
        self.schema = db.get_schema()

    def get_schema_text(self):

        schema = ""

        for table, columns in self.schema.items():

            schema += f"\nTable: {table}\n"

            for col in columns:

                schema += (
                    f"- {col['name']} ({col['type']})\n"
                )

        return schema

    def generate_sql(self, question: str):

        prompt = f"""
You are an expert SQLite engineer.

Database Schema:

{self.get_schema_text()}

Rules:

1. Generate ONLY one SQLite SELECT query.
2. Return ONLY plain SQL.
3. Do NOT use markdown.
4. Do NOT wrap the SQL in ```sql or ``` fences.
5. Never generate UPDATE.
6. Never generate DELETE.
7. Never generate INSERT.
8. Never generate DROP.
9. Never generate ALTER.
10. If the question cannot be answered using the schema, return exactly:

OUT_OF_SCOPE

Question:

{question}
"""

        response = llm.call(prompt)

        sql = response.strip()

        # Remove markdown code fences if present
        sql = sql.replace("```sql", "")
        sql = sql.replace("```", "")
        sql = sql.strip()

        if sql == "OUT_OF_SCOPE":
            return None

        return sql

    def validate(self, sql: str):

        sql = sql.strip().lower()

        if sql.endswith(";"):
            sql = sql[:-1]

        if not sql.startswith("select"):
            return False

        blocked = [
            "drop",
            "delete",
            "update",
            "insert",
            "alter",
            "truncate",
            "create"
        ]

        for word in blocked:

            if word in sql:
                return False

        return True

    def execute(self, sql: str):

        if not self.validate(sql):

            raise Exception(
                "Unsafe SQL blocked."
            )

        return db.execute(sql)


nl2sql = NL2SQL()