from sentinel_project.query_router import router

queries = [
    "Show all active servers.",
    "How many incidents occurred?",
    "Which server has the highest CPU usage?",
    "CPU usage is above 95%.",
    "My web server is down.",
    "Diagnose memory leak on database server."
]

for query in queries:
    print("=" * 80)
    print(query)

    response = router.handle_query(query)

    print(response["mode"])