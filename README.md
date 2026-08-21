# ChatQuery-AI-Multi-Source-Retrieval-Chatbot-System

A lightweight Retrieval-Augmented Generation (RAG) chatbot that retrieves relevant information from a custom knowledge base using FAISS and generates context-aware answers with Flan-T5. 

Built with Python, LangChain, Hugging Face Transformers, FAISS, and Flask.

# ✨ Key Features

🔍 Semantic Search with FAISS 
🧠 LLM-based Response Generation using Flan-T5
🔗 RAG Pipeline using LangChain LCEL
🌐 Flask Web Interface
📚 Custom knowledge-base retrieval
⚡ Fully local vector search and inference
🏗️ Architecture
                 User Question
                       │
                       ▼
                ┌─────────────┐
                │  Flask UI   │
                └──────┬──────┘
                       │
                       ▼
                ┌─────────────┐
                │ FAISS Search│
                └──────┬──────┘
                       │
                Relevant Context
                       │
                       ▼
                ┌─────────────┐
                │ Prompt      │
                └──────┬──────┘
                       │
                       ▼
                ┌─────────────┐
                │  Flan-T5    │
                └──────┬──────┘
                       │
                       ▼
                  Final Answer



# 🔄 How It Works:

1.User submits a question through the Flask UI.
2.The question is passed to the FAISS retriever.
3.FAISS finds the most relevant documents from the knowledge base.
4.Retrieved content is added to the prompt as context.
5.Flan-T5 generates an answer based on the retrieved context.
6.Flask displays the generated response to the user.

# Project Structure

Rag_project/
│
├── app.py                  # Flask application + RAG pipeline
├── requirements.txt        # Project dependencies
├── faiss_store/            # Saved FAISS vector index
│
├── templates/
│   └── index.html           # Chat UI
│
├── static/
│   └── style.css            # UI styling
│
└── README.md



1. Create Virtual Environment
python -m venv venv

2. Activate Environment
Windows CMD:
venv\Scripts\activate.bat

3. Install Dependencies
pip install --upgrade pip
pip install -r requirements.txt

4 . Run the Application
python app.py

Open the application:

http://127.0.0.1:5000

# 🗂️ FAISS Vector Store

The application requires the saved FAISS index inside:

faiss_store/

If the vector store is missing or outdated, regenerate it using:

FAISS__2_.ipynb

Then place the generated faiss_store/ directory in the project root.


# 🔗 LangChain Implementation

This project uses LangChain 1.x with LCEL (LangChain Expression Language).

The RAG pipeline follows:

Retriever → Prompt → LLM → Response

It does not depend on the older RetrievalQA chain approach.

## 🛠️ Tech Stack

- **Python**                    – Core programming language
- **LangChain**                 – RAG pipeline and orchestration
- **FAISS**                     – Vector similarity search
- **Flan-T5**                   – Language model for answer generation
- **Hugging Face Transformers** – Model integration
- **Flask**                     – Backend and web application
- **HTML & CSS**                – Chat interface



# 🎯 What This Project Demonstrates
 
1.Retrieval-Augmented Generation
2.Large Language Models
3.Vector databases
4.Semantic similarity search
5.Prompt engineering
6.LangChain and LCEL
7.Hugging Face Transformers
8.Flask backend development
9.End-to-end GenAI application development

# 🚀 Future Enhancements

Conversational memory
PDF/document upload
Source citations
Improved embedding models
Streaming responses
Docker deployment
Cloud deployment
RAG evaluation and monitoring

# 👨‍💻 Project Focus

Generative AI • RAG • LLMs • NLP • Python • LangChain • FAISS • Hugging Face • Flask

