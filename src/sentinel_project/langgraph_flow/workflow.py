from langgraph.graph import StateGraph, END

from sentinel_project.langgraph_flow.state import SentinelState
from sentinel_project.langgraph_flow.nodes import (
    monitor_node,
    diagnose_node,
    remediation_node,
    verification_node,
)
from sentinel_project.langgraph_flow.router import verification_router


# ============================================
# Create Graph
# ============================================

workflow = StateGraph(SentinelState)

# --------------------------------------------
# Add Nodes
# --------------------------------------------

workflow.add_node("monitor", monitor_node)

workflow.add_node("diagnose", diagnose_node)

workflow.add_node("remediation", remediation_node)

workflow.add_node("verification", verification_node)

# --------------------------------------------
# Entry Point
# --------------------------------------------

workflow.set_entry_point("monitor")

# --------------------------------------------
# Normal Flow
# --------------------------------------------

workflow.add_edge(
    "monitor",
    "diagnose"
)

workflow.add_edge(
    "diagnose",
    "remediation"
)

workflow.add_edge(
    "remediation",
    "verification"
)

# --------------------------------------------
# Conditional Routing
# --------------------------------------------

workflow.add_conditional_edges(
    "verification",
    verification_router,
    {
        "success": END,
        "retry": "diagnose",
        "failed": END,
    },
)

# --------------------------------------------
# Compile Graph
# --------------------------------------------

graph = workflow.compile()