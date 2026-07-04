from sentinel_project.database.nl2sql import nl2sql

question = "Show all servers."

sql = nl2sql.generate_sql(question)

print(sql)

if sql:
    print(nl2sql.execute(sql))