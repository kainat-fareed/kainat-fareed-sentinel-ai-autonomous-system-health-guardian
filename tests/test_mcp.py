from sentinel_project.mcp import mcp_server

print("=" * 60)
print("Logs")
print("=" * 60)

print(mcp_server.get_system_logs())

print("=" * 60)
print("Knowledge Base")
print("=" * 60)

print(
    mcp_server.query_knowledge_base(
        "High CPU usage"
    )
)

print("=" * 60)
print("Database")
print("=" * 60)

print(
    mcp_server.query_database(
        "Show all servers"
    )
)

print("=" * 60)
print("Command")
print("=" * 60)

print(
    mcp_server.execute_system_command(
        "restart nginx"
    )
)