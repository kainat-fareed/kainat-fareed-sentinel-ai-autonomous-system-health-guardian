from sentinel_project.mcp.server import mcp_server

commands = [
    "restart nginx",
    "system_reboot",
    "shutdown",
]

for command in commands:

    print("=" * 60)

    print(command)

    result = mcp_server.execute_system_command(command)

    print(result)