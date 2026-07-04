# This file defines the shared state that moves through every LangGraph node

from typing import TypedDict


class SentinelState(TypedDict):
    # Original user request
    user_query: str

    # Logs collected by Monitor Agent
    logs: str

    # Root cause from Diagnostician Agent
    diagnosis: str

    # Proposed remediation
    remediation: str

    # Verification result
    verification: bool

    # Retry counter
    retry_count: int

    # Final output
    final_response: str