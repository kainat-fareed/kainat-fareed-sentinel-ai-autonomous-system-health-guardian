from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from sentinel_project.mcp.server import mcp_server




# ==========================================================
# Database Tool
# ==========================================================

class DatabaseToolInput(BaseModel):
    nl_query: str = Field(
        ...,
        description="Natural language query for the telemetry database."
    )


class DatabaseTool(BaseTool):

    name: str = "Telemetry Database Tool"

    description: str = (
        "Designed for the Data Intelligence Agent. Converts natural language "
        "questions into SQL queries and retrieves structured telemetry data from "
        "the system database. Supports server inventory, infrastructure metrics, "
        "resource utilization, incident analysis, and operational reporting."

    )

    args_schema: Type[BaseModel] = DatabaseToolInput


    def _run(self, nl_query: str):

        response = mcp_server.query_database(nl_query)

        if response.success:
            return response.data

        return response.message

# ==========================================================
# Log Tool
# ==========================================================

class LogToolInput(BaseModel):

    source: str = Field(
        default="system",
        description="Log source"
    )


class LogTool(BaseTool):

    name: str = "System Log Tool"

    description: str = (
        "Designed for the Monitor Agent. Retrieves recent infrastructure logs and "
        "telemetry required for anomaly detection, monitoring, and incident "
        "investigation. Use this tool whenever system logs are needed for health "
        "assessment."
    )

    args_schema: Type[BaseModel] = LogToolInput

    
    def _run(self, source: str):

        response = mcp_server.get_system_logs()

        if response.success:
            return response.data

        return response.message


# ==========================================================
# Knowledge Base Tool
# ==========================================================

class KnowledgeToolInput(BaseModel):

    question: str = Field(
        ...,
        description="Question for troubleshooting knowledge."
    )


class KnowledgeBaseTool(BaseTool):

    name: str = "Knowledge Base Tool"

    description: str = (
        "Designed for the Diagnostician Agent. Performs semantic retrieval over "
        "the troubleshooting knowledge base to identify likely root causes, known "
        "issues, recommended remediation steps, and operational best practices."
    )

    args_schema: Type[BaseModel] = KnowledgeToolInput


    def _run(self, question: str):

        response = mcp_server.query_knowledge_base(question)

        if response.success:
            return response.data

        return response.message


# ==========================================================
# Command Tool
# ==========================================================

class CommandToolInput(BaseModel):

    command: str = Field(
        ...,
        description="System command."
    )


class CommandTool(BaseTool):

    name: str = "System Command Tool"

    description: str = (
        "Designed for the Remediation Agent. Simulates execution of infrastructure "
        "commands to resolve detected issues. Includes safety guardrails that "
        "prevent execution of high-risk operations during critical system states "
        "or high database load."
    )

    args_schema: Type[BaseModel] = CommandToolInput

    def _run(self, command: str):

        response = mcp_server.execute_system_command(command)

        if response.success:
            return response.data

        return response.message