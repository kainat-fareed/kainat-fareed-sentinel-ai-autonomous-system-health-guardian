from sentinel_project.langgraph_flow.state import SentinelState
from sentinel_project.mcp.server import mcp_server


# =====================================================
# Monitor Node
# =====================================================

def monitor_node(state: SentinelState):

    print("\n===== Monitor Node =====")

    response = mcp_server.get_system_logs()

    if response.success:
        state["logs"] = str(response.data)
    else:
        state["logs"] = response.message

    return state


# =====================================================
# Diagnose Node
# =====================================================

def diagnose_node(state: SentinelState):

    print("\n===== Diagnose Node =====")

    question = f"""
    User Problem:
    {state['user_query']}

    System Logs:
    {state['logs']}
    """

    response = mcp_server.query_knowledge_base(question)

    if response.success:
        state["diagnosis"] = response.data
    else:
        state["diagnosis"] = response.message

    return state


# =====================================================
# Remediation Node
# =====================================================

def remediation_node(state: SentinelState):

    print("\n===== Remediation Node =====")

    diagnosis = state["diagnosis"]

    if "cpu" in diagnosis.lower():
        command = "restart nginx"

    elif "memory" in diagnosis.lower():
        command = "clear cache"

    else:
        command = "health check"

    response = mcp_server.execute_system_command(command)

    if response.success:
        state["remediation"] = response.data
    else:
        state["remediation"] = response.message

    return state


# =====================================================
# Verification Node
# =====================================================

def verification_node(state: SentinelState):

    print("\n===== Verification Node =====")

    if "Simulated execution" in state["remediation"]:

        state["verification"] = True

        state["final_response"] = (
            "Issue remediated successfully."
        )

    else:

        state["verification"] = False

        state["retry_count"] += 1

        state["final_response"] = (
            "Verification failed."
        )

    return state