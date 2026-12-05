# PeopleSphere AI – HR Management & AI Knowledge Assistant

An AI-powered HR management application that combines employee management, machine learning-based HR query classification, and an intelligent document-based knowledge assistant powered by Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG).

PeopleSphere AI explores how traditional enterprise applications can be enhanced with Machine Learning, Generative AI, and MLOps practices to provide intelligent access to organizational knowledge.

## 🚀 Project Overview

PeopleSphere AI is a full-stack application built using **Python, FastAPI, React, and MySQL**.

The project integrates three major capabilities:

- **HR Management:** Employee, department, and project management.
- **Machine Learning:** Classification of employee HR queries into predefined categories.
- **Generative AI:** Document-based question answering using LangChain, ChromaDB, and Ollama.

The application uses separate backend services for core HR operations and ML-based query classification, alongside a document-based RAG pipeline for answering employee questions.

> **Project Status: 🚧 In Progress**
>
> PeopleSphere AI is an ongoing development project. Features are being implemented incrementally, with a focus on full-stack development, AI integration, MLOps, and production-oriented architecture.

## ✨ Key Features

### 1. HR Management

- Employee management
- Department management
- Project management
- RESTful API-based backend architecture
- MySQL database integration
- SQLAlchemy ORM
- Alembic database migrations

### 2. AI Knowledge Assistant

- AI-powered conversational interface
- Document-based question answering
- PDF and DOCX document ingestion
- Text extraction and document processing
- Semantic search and document retrieval
- Context-aware response generation using Ollama
- Source information included with relevant answers
- Conversation history management

### 3. Machine Learning – HR Query Classification

An ML-based classification service predicts the category of employee HR queries.

**Supported categories:**

| Category | Example query |
|---|---|
| LEAVE | I want to apply for annual leave |
| ATTENDANCE | My attendance is not updated |
| PAYROLL | I need my salary slip |
| ONBOARDING | How do I complete employee onboarding? |
| OTHER | Queries outside the predefined categories |

**ML implementation:**

- Text preprocessing
- TF-IDF feature extraction
- Model training and evaluation
- Model comparison
- Hyperparameter tuning
- Logistic Regression, Multinomial Naive Bayes, and Linear SVC experiments
- Selected model: Linear SVC
- Scikit-learn Pipeline for preprocessing and prediction
- Model serialization using Joblib
- FastAPI prediction endpoint

### 4. MLOps – MLflow Integration

The project incorporates an MLflow-based workflow for tracking and managing machine learning experiments.

- MLflow experiment tracking
- Parameter and metric logging
- Model artifact logging
- Model comparison and selection
- Model registration
- MLflow Model Registry integration
- Loading registered model versions for prediction
- Automated training and model registration pipeline

**MLflow experiment:** `PeopleSphere_HR_Classification`

**Registered model:** `PeopleSphere_HR_Classifier`

### 5. Retrieval-Augmented Generation (RAG)

- Document loading and processing
- Text chunking and splitting
- Embedding generation
- Vector storage using ChromaDB
- Semantic similarity search
- Context retrieval
- LLM-based response generation

### 6. Multiple AI Implementation Approaches

The project maintains separate implementation areas to explore different approaches to AI application development:

- Custom RAG implementation
- LangChain-based RAG implementation
- Ollama LLM integration
- Embedding generation and vector search

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React.js, JavaScript |
| Database | MySQL |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Machine Learning | Scikit-learn |
| ML Algorithms | Logistic Regression, Multinomial Naive Bayes, Linear SVC |
| Feature Extraction | TF-IDF |
| Model Serialization | Joblib |
| MLOps | MLflow |
| AI Framework | LangChain |
| LLM | Ollama – Llama 3.2 |
| Vector Database | ChromaDB |
| Embeddings | Ollama – nomic-embed-text |
| Document Processing | PDF, DOCX |
| API Architecture | REST APIs |
| Version Control | Git, GitHub |

## 🏗️ System Architecture

The application follows a modular architecture with separate services for HR management, ML-based classification, and AI-powered document retrieval.

```text
                         React Frontend
                              |
                +-------------+-------------+
                |                           |
          HR Management                AI Chatbot
                |                           |
          FastAPI Backend             ML Classification API
             :8000                         :8001
                |                           |
          +-----+------+              ML Prediction Service
          |            |                    |
       Routers      Services             MLflow Registry
          |            |                    |
          +-----+------+               Registered Model
                |                           |
          MySQL Database              Predicted HR Category


                         AI RAG Pipeline
                              |
                       User HR Question
                              |
                       Query Processing
                              |
                      ChromaDB Retrieval
                              |
                      Relevant Context
                              |
                        Ollama LLM
                              |
                       Generated Answer
                              |
                     Sources and Response
```

**Chatbot integration flow:**

1. The frontend receives an employee's HR question.
2. The ML Classification API predicts its HR category.
3. The predicted category is displayed in the chatbot.
4. The same question is sent to the LangChain RAG endpoint.
5. The RAG service retrieves relevant company documents from ChromaDB.
6. Ollama generates an answer using the retrieved context.
7. The chatbot displays the answer and available document sources.

The classification and RAG services currently perform separate tasks: classification predicts the query category, while RAG independently retrieves relevant documents.

## 🔄 RAG Workflow

The AI Knowledge Assistant follows a Retrieval-Augmented Generation workflow.

1. **Document Upload:** Organizational documents in PDF and DOCX formats are provided for processing.
2. **Document Loading:** Extract text from uploaded documents.
3. **Text Splitting:** Divide extracted content into smaller chunks.
4. **Embedding Generation:** Convert text chunks into vector embeddings.
5. **Vector Storage:** Store embeddings and associated metadata in ChromaDB.
6. **User Query:** Receive a question through the chatbot interface.
7. **Semantic Search:** Convert the question into an embedding and retrieve relevant document chunks.
8. **Context Injection:** Provide retrieved information as context to the LLM.
9. **Response Generation:** Generate a context-aware answer using Ollama.
10. **Source Attribution:** Return relevant document source information with the response.

## 🔄 MLOps Workflow

The HR Query Classification module follows an ML experiment and model management workflow.

```text
        HR Query Dataset
                |
         Data Validation
                |
        Data Preprocessing
                |
          Feature Extraction
              (TF-IDF)
                |
           Train-Test Split
                |
          Model Training
                |
          Model Evaluation
                |
         Model Comparison
                |
       Hyperparameter Tuning
                |
         Model Selection
                |
        MLflow Experiment
             Tracking
                |
          Model Logging
                |
        Model Registration
                |
        MLflow Model Registry
                |
        Prediction Service
                |
          FastAPI Endpoint
```

MLflow is used to track experiments, record evaluation metrics, log model artifacts, and manage registered model versions.

The prediction service loads the configured registered model version from MLflow Model Registry.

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
├── ml/
│   ├── data/
│   │   └── HR query dataset
│   ├── models/
│   │   └── ML model-related files
│   ├── api.py
│   ├── config.py
│   ├── prediction_service.py
│   ├── run_pipeline.py
│   └── ML training and evaluation modules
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
- MLflow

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

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Database Configuration

Configure the MySQL database connection using the environment variables expected by the backend configuration.

Create the required database and configure the connection credentials.

Run database migrations:

```bash
alembic upgrade head
```

### 4. Run the Main Backend

```bash
uvicorn main:app --reload --port 8000
```

Main backend:

```text
http://localhost:8000
```

Swagger documentation:

```text
http://localhost:8000/docs
```

### 5. MLflow Setup

Start the MLflow tracking server:

```bash
mlflow server --host 127.0.0.1 --port 5000
```

MLflow UI:

```text
http://127.0.0.1:5000
```

Make sure the MLflow tracking URI and registered model configuration match the settings in the ML configuration.

### 6. Run the HR Classification API

Start the ML prediction service:

```bash
uvicorn ml.api:app --reload --port 8001
```

ML API:

```text
http://127.0.0.1:8001
```

ML API Swagger documentation:

```text
http://127.0.0.1:8001/docs
```

The prediction endpoint is:

```text
POST /predict
```

Example request:

```json
{
  "query": "I want to apply for annual leave"
}
```

Example response:

```json
{
  "query": "I want to apply for annual leave",
  "predicted_category": "LEAVE"
}
```

### 7. Ollama Setup

Install and start Ollama, then pull the required models.

```bash
ollama pull llama3.2:3b
