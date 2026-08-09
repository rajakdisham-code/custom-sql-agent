from dotenv import load_dotenv

load_dotenv()

from typing import TypedDict

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from langgraph.graph import StateGraph, START, END

from app.tools.sql_tools import (
    list_tables,
    get_schema,
    execute_sql,
)


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
)


class AgentState(TypedDict):
    question: str
    schema: str
    sql: str
    result: str
    answer: str
    error: str


def get_database_schema(state: AgentState):
    tables = list_tables()

    schemas = []

    for table in tables:
        schemas.append(get_schema(table))

    return {
        "schema": "\n\n".join(schemas)
    }


def generate_sql(state: AgentState):
    prompt = f"""
You are an expert SQLite SQL generator.

DATABASE SCHEMA:
{state["schema"]}

USER QUESTION:
{state["question"]}

Generate ONE SQL query that completely answers the question.

IMPORTANT:
- If the question asks for customers AND products they ordered,
  the query MUST return BOTH customer name AND product name.
- For customer/product/order questions, use:
    customers.id = orders.customer_id
    products.id = orders.product_id
- Do not return only product names when customer names are requested.
- Use JOINs whenever information comes from multiple tables.
- Use ONLY columns that exist in the schema.
- Return ONLY SQL.
- No markdown.
- No explanation.
- Only SELECT or WITH.

For example, for:
"Show each customer and the products they ordered"

the query should have this structure:

SELECT
    customers.name AS customer_name,
    products.name AS product_name
FROM customers
JOIN orders
    ON customers.id = orders.customer_id
JOIN products
    ON products.id = orders.product_id;

Now generate the correct query for the user's question.

SQL:
"""

    response = llm.invoke([
        HumanMessage(content=prompt)
    ])

    sql = response.content.strip()

    if "```" in sql:
        sql = sql.replace("```sql", "")
        sql = sql.replace("```", "")
        sql = sql.strip()

    print("\nGENERATED SQL:")
    print(sql)

    return {
        "sql": sql
    }


def execute_query(state: AgentState):
    try:
        result = execute_sql(state["sql"])

        return {
            "result": str(result),
            "error": ""
        }

    except Exception as e:
        return {
            "result": "",
            "error": str(e)
        }


def generate_answer(state: AgentState):
    prompt = f"""
Answer the user's question using ONLY the SQL result.

USER QUESTION:
{state["question"]}

SQL:
{state["sql"]}

SQL RESULT:
{state["result"]}

Rules:
- Use ONLY information present in SQL RESULT.
- Never invent names.
- Never invent numbers.
- Never invent products.
- Never use example data.
- Do not mention assumptions.
- Give a concise direct answer.

ANSWER:
"""

    response = llm.invoke([
        HumanMessage(content=prompt)
    ])

    return {
        "answer": response.content.strip()
    }


def retry_sql(state: AgentState):
    prompt = f"""
Fix the SQL query.

DATABASE SCHEMA:
{state["schema"]}

USER QUESTION:
{state["question"]}

FAILED SQL:
{state["sql"]}

DATABASE ERROR:
{state["error"]}

Generate ONLY the corrected SQLite SQL query.

Rules:
- Only SELECT or WITH.
- Use only real tables and columns.
- Follow foreign keys.
- Do not invent columns.

SQL:
"""

    response = llm.invoke([
        HumanMessage(content=prompt)
    ])

    sql = response.content.strip()

    if "```" in sql:
        sql = sql.replace("```sql", "")
        sql = sql.replace("```", "")
        sql = sql.strip()

    return {
        "sql": sql
    }


def route_after_execution(state: AgentState):
    if state["error"]:
        return "retry"

    return "answer"


# -------------------------
# Build LangGraph
# -------------------------

graph = StateGraph(AgentState)

graph.add_node("schema", get_database_schema)
graph.add_node("generate_sql", generate_sql)
graph.add_node("execute", execute_query)
graph.add_node("retry", retry_sql)
graph.add_node("answer", generate_answer)

graph.add_edge(START, "schema")
graph.add_edge("schema", "generate_sql")
graph.add_edge("generate_sql", "execute")

graph.add_conditional_edges(
    "execute",
    route_after_execution,
    {
        "retry": "retry",
        "answer": "answer",
    },
)

graph.add_edge("retry", "execute")
graph.add_edge("answer", END)

agent = graph.compile()


def is_destructive_request(question: str) -> bool:
    destructive_keywords = [
        "delete",
        "drop",
        "truncate",
        "remove",
        "erase",
        "destroy",
        "update",
        "change",
        "modify",
        "insert",
        "alter",
        "create table",
    ]

    question_lower = question.lower()

    return any(
        keyword in question_lower
        for keyword in destructive_keywords
    )



def sql_agent(question: str):
    """Run the SQL agent with destructive-query protection."""

    if is_destructive_request(question):
        return (
            "I can't execute destructive database operations. "
            "This agent is configured for read-only queries."
        )

    result = agent.invoke(
        {
            "question": question,
            "schema": "",
            "sql": "",
            "result": "",
            "answer": "",
            "error": "",
        }
    )

    return result["answer"]