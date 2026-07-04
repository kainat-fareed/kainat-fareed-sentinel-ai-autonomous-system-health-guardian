from sentinel_project.langgraph_flow.state import SentinelState


MAX_RETRIES = 2


def verification_router(state: SentinelState):

    print("\n===== Router =====")

    if state["verification"]:
        print("Verification successful.")
        return "success"

    if state["retry_count"] >= MAX_RETRIES:
        print("Maximum retries reached.")
        return "failed"

    print(f"Retrying diagnosis ({state['retry_count']}/{MAX_RETRIES})")
    return "retry"