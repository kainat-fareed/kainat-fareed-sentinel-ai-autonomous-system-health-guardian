from sentinel_project.langgraph_flow.workflow import graph


initial_state = {
    "user_query": "CPU usage is above 90%",
    "logs": "",
    "diagnosis": "",
    "remediation": "",
    "verification": False,
    "retry_count": 0,
    "final_response": "",
}

result = graph.invoke(initial_state)

print("\n")
print("=" * 60)
print("FINAL STATE")
print("=" * 60)

for key, value in result.items():
    print(f"{key}:")
    print(value)
    print("-" * 60)