from neo4j import GraphDatabase

class Neo4jClient:
    def __init__(self):
        from dotenv import load_dotenv
        import os
        load_dotenv()
        uri = os.getenv("NEO4J_URI")
        user = os.getenv("NEO4J_USER")
        password = os.getenv("NEO4J_PASSWORD")
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self):
        self.driver.close()

    def create_sample_graph(self):
        queries = [
            "CREATE (:Person {name:'Alice', age:30})",
            "CREATE (:Person {name:'Bob', age:25})",
            "MATCH (a:Person {name:'Alice'}), (b:Person {name:'Bob'}) CREATE (a)-[:KNOWS]->(b)"
        ]
        with self.driver.session() as session:
            for q in queries:
                session.run(q)

    def query(self, cypher_query):
        with self.driver.session() as session:
            return [record.data() for record in session.run(cypher_query)]

    def get_metadata(self):
        with self.driver.session() as session:
            nodes = session.run("MATCH (n) RETURN DISTINCT labels(n)")
            rels = session.run("MATCH ()-[r]->() RETURN DISTINCT type(r)")
            return {
                "nodes": [n[0] for n in nodes],
                "relationships": [r[0] for r in rels]
            }
