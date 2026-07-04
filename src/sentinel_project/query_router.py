from sentinel_project.config.llm import llm
from sentinel_project.database.nl2sql import nl2sql
from sentinel_project.langgraph_flow.workflow import graph


class QueryRouter:
    """
    Intelligent router that decides whether a query should be
    handled by the Incident Workflow (LangGraph) or
    the Database Intelligence Agent (NL2SQL).
    """

    def classify_query(self, query: str) -> str:
        prompt = f"""
You are a routing assistant.

Classify the user's request into ONLY ONE category.

Categories:

DATABASE
- Asking about servers
- Asking about logs
- Asking about incidents
- Asking about CPU
- Asking about memory
- Asking for reports
- Asking for statistics
- Asking for SQL/database information

INCIDENT
- User reports a problem
- User wants troubleshooting
- User wants diagnosis
- User wants remediation
- User reports a failure
- User reports high CPU
- User reports downtime

Return ONLY ONE WORD:

DATABASE

or

INCIDENT

User Request:
{query}
"""

        response = llm.call(prompt)

        decision = response.strip().upper()

        if "DATABASE" in decision:
            return "database"

        return "incident"

    def handle_query(self, query: str):

        mode = self.classify_query(query)

        if mode == "database":

            print("\n========== DATABASE MODE ==========\n")

            sql = nl2sql.generate_sql(query)

            result = nl2sql.execute(sql)

            return {
                "mode": "database",
                "sql": sql,
                "result": result
            }

        print("\n========== INCIDENT MODE ==========\n")

        initial_state = {
            "user_query": query,
            "logs": "",
            "diagnosis": "",
            "remediation": "",
            "verification": False,
            "retry_count": 0,
            "final_response": "",
        }

        result = graph.invoke(initial_state)

        return {
            "mode": "incident",
            "result": result
        }


router = QueryRouter()