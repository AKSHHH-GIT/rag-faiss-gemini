# RAG Project using FAISS + Gemini 2.5
## What is this project?
This project is a simple **Retrieval-Augmented Generation (RAG)** system.
It allows you to:
- Upload documents
- Convert them into embeddings
- Store them in a FAISS vector database
- Ask questions
- Get answers only from your documents using Google Gemini 2.5
This is not a normal chatbot.
It answers only from the provided documents.
---
## What We Built
We built a pipeline like this:
Document → Chunking → Embeddings → FAISS → Retriever → Gemini → Answer
Step-by-step:
1. Load documents
2. Split into smaller chunks
3. Convert text into vector embeddings
4. Store embeddings in FAISS
5. Retrieve relevant chunks when a question is asked
6. Send retrieved context to Gemini 2.5
7. Gemini generates answer using only that context
---
## 1. Technologies Used
- Python
- LangChain
- FAISS (Vector Database)
- HuggingFace Embeddings
- Google Gemini 2.5 (LLM)
- dotenv (for API key)
---
## 2. Project Structure
rag-faiss-gemini/
│
├── data/ # Contains input documents
├── vectorstore/ # FAISS database (generated after ingest)
├── ingest.py # Converts documents to embeddings
├── chat.py # Runs the RAG chatbot
├── .env # Stores API key (not uploaded)
└── README.md
---
## 3. Setup Instructions
###  Clone the repository
git clone https://github.com/AKSHHH-GIT/rag-faiss-gemini.git
cd rag-faiss-gemini
###  Create virtual environment
python -m venv venv
venv\Scripts\activate
###  Install dependencies
pip install -r requirements.txt
(If requirements.txt not present, install manually)
pip install langchain
pip install langchain-community
pip install langchain-huggingface
pip install langchain-google-genai
pip install faiss-cpu
pip install python-dotenv
pip install sentence-transformers
---
###  Add your Google API key
Create a file named `.env`
Inside it:
GOOGLE_API_KEY=your_api_key_here
---
## 4. How to Run the Project
### Step 1: Ingest documents
python ingest.py
This will:
- Load documents from data folder
- Split into chunks
- Create embeddings
- Store them in FAISS
---
### Step 2: Start chatbot
python chat.py
Now you can ask questions based on your documents.
Type `exit` to stop.
---
## 5. How RAG Works in This Project
When you ask a question:
1. The question is converted into embedding
2. FAISS finds top 3 similar chunks
3. Those chunks are sent as context to Gemini 2.5
4. Gemini answers only from that context
If answer is not found in context:
It says "I don't know."
---
## 6. Why This Project is Important
This project demonstrates:
- Understanding of embeddings
- Vector databases
- Retrieval systems
- LLM integration
- Prompt engineering
- End-to-end RAG pipeline
This is a real-world AI architecture used in:
- Chatbots
- Document Q&A systems
- Enterprise AI systems
- Knowledge base assistants
---
## Future Improvements
- Add Streamlit UI
- Deploy on cloud
- Add multiple document support
- Add PDF support
- Add memory feature
