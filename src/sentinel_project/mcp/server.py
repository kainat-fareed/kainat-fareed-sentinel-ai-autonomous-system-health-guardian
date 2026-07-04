from sentinel_project.database.db import db
from sentinel_project.database.nl2sql import nl2sql
from sentinel_project.rag.retriever import retriever

from .models import MCPResponse


class MCPServer:

    def get_system_logs(self):

        try:
            logs = db.execute(
                """
                SELECT *
                FROM logs
                ORDER BY timestamp DESC
                LIMIT 20;
                """
            )

            return MCPResponse(
                success=True,
                data=logs
            )

        except Exception as e:

            return MCPResponse(
                success=False,
                message=str(e)
            )



    def query_database(self, question: str):

        try:

            sql = nl2sql.generate_sql(question)

            if sql is None:
                return MCPResponse(
                    success=False,
                    message="Question is outside the database schema."
                )

            result = nl2sql.execute(sql)

            return MCPResponse(
                success=True,
                data={
                    "sql": sql,
                    "result": result
                }
            )

        except Exception as e:

            return MCPResponse(
                success=False,
                message=str(e)
            )



    def query_knowledge_base(self, question: str):

        try:

            docs = retriever.search(question)

            answer = "\n\n".join(
                doc.page_content
                for doc in docs
            )

            return MCPResponse(
                success=True,
                data=answer
            )

        except Exception as e:

            return MCPResponse(
                success=False,
                message=str(e)
            )




    def execute_system_command(self, command: str):
        
        dangerous_commands = [
            "system_reboot",
            "shutdown",
            "rm -rf",
            "format"
        ]

        health = self.get_system_health()

        if not health.success:
            return health

        cpu = health.data["max_cpu"]

        if cpu >= 90 and command in dangerous_commands:

            return MCPResponse(
             success=False,
                message=(
                    f"Command '{command}' blocked. "
                    "Critical CPU load detected."
                )
            )

        return MCPResponse(
            success=True,
            data=f"Simulated execution: {command}"
        )




    def get_system_health(self):
        """
        Returns the current system health based on telemetry.
        """

        try:

            result = db.execute("""
                SELECT
                    cpu_usage_percent,
                    memory_usage_percent
                FROM servers;
            """)

            max_cpu = max(row["cpu_usage_percent"] for row in result)
            max_memory = max(row["memory_usage_percent"] for row in result)

            return MCPResponse(
                success=True,
                data={
                    "max_cpu": max_cpu,
                    "max_memory": max_memory
                }
            )

        except Exception as e:

            return MCPResponse(
                success=False,
                message=str(e)
            )


mcp_server = MCPServer()