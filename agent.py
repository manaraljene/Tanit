from agent.query_graph import GraphRAG
from openai import OpenAI

class Agent:
    def __init__(self, neo4j_uri, neo4j_user, neo4j_password, openai_api_key):
        self.graph = GraphRAG(neo4j_uri, neo4j_user, neo4j_password, openai_api_key)
        self.llm = OpenAI(api_key=openai_api_key)

    def decide_tool(self, query):
        """
        Simple keyword-based tool routing
        """
        keywords = ["project", "tool", "person", "topic"]
        if any(word in query.lower() for word in keywords):
            return "graph"
        return "search"

    def query(self, user_input):
        tool_choice = self.decide_tool(user_input)

        if tool_choice == "graph":
            context = self.graph.get_context(user_input)
            prompt = f"Answer the question using the context below:\n\n{context}"
        else:
            prompt = f"Answer this general question: {user_input}"

        response = self.llm.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
