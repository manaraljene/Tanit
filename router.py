from fastapi import APIRouter
from pydantic import BaseModel
from agent.agent import Agent

router = APIRouter()

# Initialize your agent
agent = Agent(
    neo4j_uri="bolt://localhost:7687",
    neo4j_user="neo4j",
    neo4j_password="password",
    openai_api_key="YOUR_OPENAI_KEY"
)

class QueryRequest(BaseModel):
    query: str

@router.post("/ask")
def ask(request: QueryRequest):
    response = agent.query(request.query)
    return {"answer": response}

@router.get("/graph-info")
def graph_info():
    nodes = agent.graph.cypher_query("MATCH (n) RETURN DISTINCT labels(n) as label")
    relationships = agent.graph.cypher_query("MATCH ()-[r]->() RETURN DISTINCT type(r) as rel")
    return {"nodes": nodes, "relationships": relationships}
