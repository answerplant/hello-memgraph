from fastapi import FastAPI
from neo4j import GraphDatabase

app = FastAPI()
driver = GraphDatabase.driver("bolt://localhost:7687", auth=("neo4j", "password"))

@app.get("/nodes/{node_id}")
def get_node(node_id: int):
    with driver.session() as session:
        result = session.run("MATCH (n) WHERE id(n) = $id RETURN n", id=node_id)
        return result.single()

@app.post("/nodes")
def create_node(label: str, properties: dict):
    with driver.session() as session:
        result = session.run(
            f"CREATE (n:{label} $props) RETURN n",
            props=properties
        )
        return result.single()