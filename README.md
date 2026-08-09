# Custom SQL Agent

An end-to-end **AI-powered SQL agent** that allows users to query a relational database using natural language.

The system uses **LangGraph** to orchestrate schema inspection, SQL generation, query execution, error recovery, and response generation. A FastAPI backend exposes the agent through an API, while a lightweight web interface provides a chat-style experience.

## Features

- Natural language database querying
- LangGraph-based agent workflow
- LLM-powered SQL generation
- Automatic database schema inspection
- Multi-table JOIN support
- Aggregation queries such as `COUNT` and `SUM`
- SQL execution through SQLAlchemy
- Automatic SQL error recovery
- Read-only SQL enforcement
- Protection against destructive database operations
- FastAPI REST API
- Browser-based chat interface
- SQLite database for local development

## Architecture

```text
                          User
                           |
                           v
                    Frontend Chat UI
                           |
                           v
                      FastAPI API
                           |
                           v
                    LangGraph Agent
                           |
                           v
                  Schema Inspection
                           |
                           v
                    SQL Generation
                           |
                           v
              Read-Only SQL Validation
                           |
                           v
                    SQL Execution
                       /       \
                    Error     Success
                      |          |
                      v          v
                  SQL Retry   Answer
                      |          |
                      +---->-----+
```

## LangGraph Workflow

The core agent follows this workflow:

```text
START
  |
  v
Schema Inspection
  |
  v
SQL Generation
  |
  v
SQL Execution
  |
  +------ SQL Error ------+
  |                       |
  |                       v
  |                  SQL Retry
  |                       |
  |                       +----> SQL Execution
  |
  +------ Success --------+
              |
              v
       Answer Generation
              |
              v
             END
```

## Tech Stack

### Backend

- Python
- FastAPI
- LangGraph
- LangChain
- Groq LLM
- SQLAlchemy
- SQLite
- Pydantic

### Frontend

- HTML
- CSS
- JavaScript
- Fetch API

## Project Structure

```text
custom-sql-agent/
│
├── app/
│   ├── __init__.py
│   ├── agent.py
│   ├── main.py
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   ├── db.py
│   │   └── setup_db.py
│   │
│   └── tools/
│       ├── __init__.py
│       └── sql_tools.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── tests/
│   ├── __init__.py
│   ├── test_agent.py
│   └── test_sql_tools.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Database Schema

The demo database contains three tables.

### Customers

```text
customers
---------
id
name
email
city
```

### Products

```text
products
--------
id
name
category
price
```

### Orders

```text
orders
------
id
customer_id
product_id
quantity
order_date
```

### Relationships

```text
customers.id
     |
     +---- orders.customer_id

products.id
     |
     +---- orders.product_id
```

## Example Queries

The agent supports questions such as:

- How many customers are from Mumbai?
- Show me all products.
- Which customer placed the most orders?
- What is the total value of all orders?
- Show each customer and the products they ordered.

The agent can generate `JOIN` queries automatically when information is distributed across multiple tables.

For example:

```sql
SELECT
    customers.name AS customer_name,
    products.name AS product_name
FROM customers
JOIN orders
    ON customers.id = orders.customer_id
JOIN products
    ON products.id = orders.product_id;
```

## SQL Safety

The agent is designed as a **read-only SQL system**.

Only the following query types are permitted for execution:

```text
SELECT
WITH
```

Operations such as the following are blocked:

```text
INSERT
UPDATE
DELETE
DROP
ALTER
TRUNCATE
```

The application also detects destructive natural-language requests before sending them to the SQL agent.

Example:

```text
Delete all customers.
```

Response:

```text
I can't execute destructive database operations.
This agent is configured for read-only queries.
```

## Error Recovery

If generated SQL fails, the LangGraph workflow passes the database error back to the SQL-generation node.

```text
SQL Generation
      |
      v
SQL Execution
      |
   Error?
      |
      v
Retry SQL Generation
      |
      v
SQL Execution
```

This allows the agent to correct common SQL-generation errors using the actual database error.

## Setup

### 1. Clone the repository

```powershell
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd custom-sql-agent
```

### 2. Create a virtual environment

```powershell
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\activate
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

### 5. Create the database

```powershell
python -m app.database.setup_db
```

This creates the local SQLite database and sample data.

## Run the Backend

From the project root:

```powershell
uvicorn app.main:app --reload
```

Backend API:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## Run the Frontend

Open another terminal:

```powershell
cd frontend
python -m http.server 5500
```

Then open:

```text
http://127.0.0.1:5500
```

## API Example

### Request

```http
POST /query
Content-Type: application/json
```

```json
{
  "question": "Which customer placed the most orders?"
}
```

### Response

```json
{
  "answer": "Rahul Sharma"
}
```

## Testing

Run the SQL tool tests:

```powershell
python -m tests.test_sql_tools
```

Run the agent tests:

```powershell
python -m tests.test_agent
```

The test suite covers:

- Basic database queries
- Customer filtering
- Product retrieval
- Aggregations
- Multi-table JOINs
- SQL generation
- Query execution
- Error handling

## Key Engineering Concepts Demonstrated

This project demonstrates practical AI engineering concepts including:

- Agentic AI
- LangGraph state-based workflows
- LLM tool orchestration
- Natural language to SQL
- Structured database interaction
- Schema-aware reasoning
- SQL validation
- Error-driven retry loops
- API development
- Frontend/backend integration
- AI application security

## Future Improvements

Potential extensions include:

- PostgreSQL/MySQL support
- Authentication and authorization
- Query result pagination
- SQL query history
- Streaming agent responses
- Query execution time limits
- Rate limiting
- More sophisticated SQL validation
- Database connection pooling
- Docker deployment
- Production monitoring and logging

## License

This project is intended for educational and portfolio purposes.
