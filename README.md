# 🚀 Generative AI Agent Project

## 📌 Overview
This project implements a Generative AI agent capable of:
- Understanding user queries
- Retrieving information via GraphRAG
- Executing tool calls
- Producing intelligent responses

It includes a FastAPI backend, graph processing, and demo UI.

---

## 🏗️ Project Architecture

project/
│── app/
│ ├── main.py
│ ├── api.py
│ ├── graph/
│ │ ├── builder.py
│ │ └── query_engine.py
│ ├── agents/
│ │ └── generative_agent.py
│ └── tools/
│ └── search_tool.py
│
│── data/
│ └── knowledge_graph.json
│
│── requirements.txt
│── README.md

yaml
Copier le code

---

## ⚙️ Installation

### 🔹 1.  Create a virtual environment
bash
Copier le code
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
###🔹 2. Install dependencies

pip install -r requirements.txt
▶️ Run the Application
bash
Copier le code
uvicorn app.main:app --reload
Then open:

🔗 http://127.0.0.1:8000/docs
to test the API.

🎯 Features
✔ AI Agent that answers questions
✔ Graph-based knowledge retrieval
✔ FastAPI backend
✔ API interface with Swagger UI
✔ Video demo (in folder demo/)

📌 How It Works
User sends a query

Agent analyzes input

Executes graph queries / tools

Generates intelligent answer


It shows:

Project goal explanation

Code execution

Agent behavior

End-to-end query flow

📚 Requirements
All required libraries are in:
requirements.txt
👩‍💻 Author
Manar Aljen
Telecom engineering student — passionate about AI and cloud computing.

⭐ If you like this project
Feel free to:
✔ Star ⭐ the repository
✔ Fork it
✔ Use it for learning

