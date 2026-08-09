from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.agent import sql_agent


app = FastAPI(
    title="Custom SQL Agent",
    description="LangGraph-powered natural language SQL agent",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    question: str


class QueryResponse(BaseModel):
    answer: str


@app.get("/")
def root():
    return {
        "message": "Custom SQL Agent API is running"
    }


@app.post("/query", response_model=QueryResponse)
def query_database(request: QueryRequest):
    answer = sql_agent(request.question)

    return {
        "answer": answer
    }