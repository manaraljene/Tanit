from neo4j import GraphDatabase
from dotenv import load_dotenv
import os

load_dotenv()

class Neo4jClient:
    def __init__(self):
        uri = os.getenv("NEO4J_URI")
        user = os.getenv("NEO4J_USER")
        password = os.getenv("NEO4J_PASSWORD")

        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def test_connection(self):
        try:
            with self.driver.session() as session:
                result = session.run("RETURN 'Neo4j Connected!' AS message")
                return result.single()["message"]
        except Exception as e:
            return str(e)

    def close(self):
        self.driver.close()


# ---------- RUN TEST ----------
client = Neo4jClient()

print("Testing Neo4j connection...")
print(client.test_connection())

client.close()
