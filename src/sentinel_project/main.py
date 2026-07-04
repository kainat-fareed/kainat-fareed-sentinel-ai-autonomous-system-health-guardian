#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from sentinel_project.crew import SentinelProject

from sentinel_project.query_router import router

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Sentinel AI entry point.
    """

    print("=" * 70)
    print("Sentinel AI Monitoring System")
    print("=" * 70)

    while True:

        query = input("\nEnter your request (or 'exit'): ")

        if query.lower() == "exit":
            break

        response = router.handle_query(query)

        print("\n")
        print("=" * 70)
        print("RESULT")
        print("=" * 70)

        if response["mode"] == "database":

            print("\nGenerated SQL:")
            print(response["sql"])

            print("\nQuery Results:")
            print(response["result"])

        else:

            print(response["result"]["final_response"])

            

def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        SentinelProject().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        SentinelProject().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }

    try:
        SentinelProject().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = SentinelProject().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")
