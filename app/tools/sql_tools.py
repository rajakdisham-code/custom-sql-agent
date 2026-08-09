from sqlalchemy import inspect, text

from app.database.db import engine


def list_tables() -> list[str]:
    """List all tables in the database."""
    inspector = inspect(engine)
    return inspector.get_table_names()


def get_schema(table_name: str) -> str:
    """Get columns and foreign keys for a table."""

    inspector = inspect(engine)

    if table_name not in inspector.get_table_names():
        return f"Table '{table_name}' does not exist."

    columns = inspector.get_columns(table_name)

    schema = []

    for column in columns:
        schema.append(
            f"{column['name']} ({column['type']})"
        )

    foreign_keys = inspector.get_foreign_keys(table_name)

    if foreign_keys:
        schema.append("\nForeign Keys:")

        for fk in foreign_keys:
            schema.append(
                f"{fk['constrained_columns']} -> "
                f"{fk['referred_table']}.{fk['referred_columns']}"
            )

    return (
        f"Table: {table_name}\n"
        + "\n".join(schema)
    )


def execute_sql(query: str):
    """Execute a read-only SQL query."""

    query = query.strip()

    # Remove markdown fences if the LLM accidentally adds them
    if query.startswith("```"):
        query = query.replace("```sql", "")
        query = query.replace("```", "")
        query = query.strip("`").strip()

    normalized = query.lower().strip()

    # Only SELECT / WITH queries
    if not normalized.startswith(("select", "with")):
        raise ValueError(
            "Only SELECT and WITH queries are allowed."
        )

    # Block dangerous SQL keywords
    forbidden = [
        "insert ",
        "update ",
        "delete ",
        "drop ",
        "alter ",
        "create ",
        "replace ",
        "truncate ",
        "attach ",
        "detach ",
    ]

    for keyword in forbidden:
        if keyword in normalized:
            raise ValueError(
                f"Forbidden SQL operation detected: {keyword.strip()}"
            )

    with engine.connect() as connection:
        result = connection.execute(text(query))

        columns = result.keys()
        rows = result.fetchall()

        return [
            dict(zip(columns, row))
            for row in rows
        ]