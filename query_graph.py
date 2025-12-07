from openai import OpenAI
from neo4j import GraphDatabase
import numpy as np

class GraphRAG:
    def __init__(self, neo4j_uri, user, password, openai_api_key):
        self.driver = GraphDatabase.driver(neo4j_uri, auth=(user, password))
        self.client = OpenAI(api_key=openai_api_key)

    def embed_text(self, text):
        response = self.client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding

    def vector_search(self, query_embedding, top_k=3):
        """
        Retrieve top_k nodes based on cosine similarity of embeddings stored in Neo4j.
        """
        with self.driver.session() as session:
            result = session.run("""
            MATCH (n)
            WHERE exists(n.embedding)
            RETURN n.name AS name, n.embedding AS emb
            """)
            nodes = []
            for record in result:
                emb = np.array(record["emb"])
                sim = np.dot(emb, query_embedding) / (np.linalg.norm(emb) * np.linalg.norm(query_embedding))
                nodes.append((record["name"], sim))
            nodes.sort(key=lambda x: x[1], reverse=True)
            return nodes[:top_k]

    def cypher_query(self, query):
        with self.driver.session() as session:
            result = session.run(query)
            return [record.data() for record in result]

    def get_context(self, query_text):
        query_emb = self.embed_text(query_text)
        vector_results = self.vector_search(query_emb)
        cypher_results = self.cypher_query("MATCH (p:Project)-[:USES_TOOL]->(t:Tool) RETURN p.name, t.name LIMIT 5")
        context = {
            "vector_results": vector_results,
            "cypher_results": cypher_results
        }
        return context
