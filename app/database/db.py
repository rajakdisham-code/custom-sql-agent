from sqlalchemy import create_engine, text

DATABASE_URL = "sqlite:///./sql_agent.db"

engine = create_engine(DATABASE_URL, echo=False)


def get_db_connection():
    return engine.connect()


def execute_query(query: str):
    with engine.connect() as connection:
        result = connection.execute(text(query))
        return result.fetchall()