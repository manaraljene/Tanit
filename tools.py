# Example custom tools
class SearchTool:
    def run(self, query: str):
        return f"Search result for: {query}"

class GraphQueryTool:
    def __init__(self, graph_client):
        self.graph_client = graph_client

    def run(self, cypher_query: str):
        return self.graph_client.query(cypher_query)
