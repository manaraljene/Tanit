from agent.agent import Agent
import os
from dotenv import load_dotenv

load_dotenv()
agent = Agent(
    neo4j_uri=os.getenv("NEO4J_URI"),
    neo4j_user=os.getenv("NEO4J_USER"),
    neo4j_password=os.getenv("NEO4J_PASSWORD"),
    openai_api_key=os.getenv("OPENAI_API_KEY")
)

def main():
    print("Welcome to Agent CLI. Type 'exit' to quit.")
    while True:
        query = input("You: ")
        if query.lower() == "exit":
            break
        response = agent.query(query)
        print("Agent:", response)

if __name__ == "__main__":
    main()
