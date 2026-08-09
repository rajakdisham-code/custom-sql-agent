from app.tools.sql_tools import (
    list_tables,
    get_schema,
    execute_sql,
)


print("Tables:")
print(list_tables())

print("\nCustomers schema:")
print(get_schema("customers"))

print("\nQuery result:")
print(execute_sql("SELECT * FROM customers"))