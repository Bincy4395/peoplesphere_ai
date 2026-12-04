# PeopleSphere AI – HR Management & AI Knowledge Assistant

An AI-powered HR management application that combines employee management capabilities with an intelligent document-based knowledge assistant using Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG).

PeopleSphere AI aims to simplify HR operations and provide intelligent access to organizational knowledge through conversational AI.

## 🚀 Project Overview

PeopleSphere AI is a full-stack application developed using **Python, FastAPI, React, and MySQL**, with Generative AI capabilities powered by **LangChain, ChromaDB, and Ollama**.

The application combines traditional HR management functionality with an AI-powered assistant that can process organizational documents, retrieve relevant information, and generate context-aware responses.

> **Project Status: 🚧 In Progress**
>
> PeopleSphere AI is an ongoing full-stack development project. It is being developed incrementally, with a focus on integrating HR management capabilities with Generative AI and Retrieval-Augmented Generation (RAG).
>
> New features, AI capabilities, and architectural improvements are being explored and implemented as part of the ongoing development.

## ✨ Key Features

### 1. HR Management
- Employee management
- Department management
- Project management
- RESTful API-based backend architecture
- MySQL database integration

### 2. AI Knowledge Assistant
- AI-powered conversational interface
- Document-based question answering
- PDF and DOCX document ingestion
- Text extraction and document processing
- Semantic search and document retrieval
- Context-aware response generation using LLMs

### 3. Retrieval-Augmented Generation (RAG)
- Document loading and processing
- Text chunking and splitting
- Embedding generation
- Vector storage using ChromaDB
- Semantic similarity search
- Context retrieval for LLM-based response generation

### 4. Multiple AI Implementation Approaches

The project includes separate AI implementation areas to explore and understand different approaches to building AI applications:

- Custom RAG implementation
- LangChain-based RAG implementation
- LLM integration using Ollama

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React.js |
| Database | MySQL |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| AI Framework | LangChain |
| LLM | Ollama |
| Vector Database | ChromaDB |
| Embeddings | Ollama Embedding Models |
| Document Processing | PDF, DOCX |
| API Architecture | REST APIs |
| Version Control | Git, GitHub |

## 🏗️ System Architecture

The application follows a modular architecture separating frontend, backend, database, and AI processing components.

```text
                 React Frontend
                       |
                       |
                 FastAPI Backend
                       |
          +------------+------------+
          |            |            |
       Routers      Services     Repositories
          |            |            |
          +------------+------------+
                       |
                  MySQL Database

                 AI Knowledge Assistant
                       |
                Document Ingestion
                       |
                 Text Extraction
                       |
                  Text Chunking
                       |
                Embedding Generation
                       |
                   ChromaDB
                       |
                Semantic Retrieval
                       |
                  Retrieved Context
                       |
                   Ollama LLM
                       |
                 AI Generated Answer
```

## 🔄 RAG Workflow

The AI Knowledge Assistant follows a Retrieval-Augmented Generation workflow.

1. **Document Upload:** Organizational documents in PDF and DOCX formats are provided for processing.
2. **Document Loading:** Extract text from uploaded documents.
3. **Text Splitting:** Divide extracted content into smaller chunks for efficient retrieval.
4. **Embedding Generation:** Convert text chunks into vector embeddings.
5. **Vector Storage:** Store embeddings and associated metadata in ChromaDB.
6. **User Query:** Receive a question through the chatbot interface.
7. **Semantic Search:** Convert the question into an embedding and retrieve relevant document chunks.
8. **Context Injection:** Provide retrieved information as context to the LLM.
9. **Response Generation:** Generate a context-aware answer using Ollama.

## 📁 Project Structure

```text
peoplesphere_ai/
│
├── ai/
│   └── Custom AI and RAG implementation
│
├── ai_langchain/
│   └── LangChain-based AI implementation
│
├── documents/
│   └── Document storage
│
├── frontend/
│   └── React application
│
├── migrations/
│   └── Alembic database migrations
│
├── models/
│   └── Database models
│
├── repositories/
│   └── Data access layer
│
├── routers/
│   └── FastAPI route handlers
│
├── schemas/
│   └── Request and response schemas
│
├── services/
│   └── Business logic
│
├── database.py
├── main.py
├── alembic.ini
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### Prerequisites

Make sure the following tools are installed:

- Python
- Node.js and npm
- MySQL
- Ollama
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Bincy4395/peoplesphere_ai.git

cd peoplesphere_ai
```

### 2. Backend Setup

Create and activate a virtual environment.

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Database Configuration

Configure your MySQL database connection using the environment variables expected by the backend configuration.

Create the required database and configure the connection credentials.

Run database migrations:

```bash
alembic upgrade head
```

### 4. Run Backend

```bash
uvicorn main:app --reload
```

Backend API:

```text
http://localhost:8000
```

FastAPI Swagger Documentation:

```text
http://localhost:8000/docs
```

### 5. Frontend Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server using the frontend's configured development script.

### 6. Ollama Setup

Install and start Ollama, then pull the required LLM and embedding models.

Example:

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

Make sure the backend AI configuration uses the correct Ollama model names and service URL.

## 🧠 Key Concepts Explored

This project provides practical exposure to:

- Generative AI and Large Language Models
- Retrieval-Augmented Generation (RAG)
- LangChain components
- Document Loaders
- Text Splitters
- Embeddings
- Vector Databases
- Semantic Search
- Context Retrieval
- LLM Integration
- REST API Development
- Database Design and ORM
- Modular Backend Architecture

## 🔮 Future Enhancements

- Advanced Agentic AI workflows
- AI agents for automating HR operations
- Tool calling and external system integrations
- Model Context Protocol (MCP) integration
- Improved document access control
- Role-based access and authorization enhancements
- AI response evaluation and monitoring
- Cloud deployment and CI/CD automation

## 🎯 Project Objective

The primary objective of PeopleSphere AI is to explore how traditional enterprise applications can be enhanced with Generative AI and intelligent knowledge retrieval.

It serves as a practical learning and development project for understanding full-stack development, AI integration, RAG architectures, and modern AI application development.

## 👩‍💻 Developer

**Bincy Mathew**

Senior Software Engineer | Backend & AI Application Development

- GitHub: https://github.com/Bincy4395
- Project: https://github.com/Bincy4395/peoplesphere_ai

---

*PeopleSphere AI – Connecting HR Management with Intelligent Knowledge Assistance.*
