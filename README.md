# AI Employee Lifecycle Automator

An AI-powered employee lifecycle automation system that seamlessly integrates candidate parsing, semantic matching, and internal communication.

## 🚀 Overview

This project orchestrates complex HR workflows by bridging conversational interfaces (like Slack) with enterprise systems (like Google Workspace). It utilizes a robust microservices architecture featuring:
- **n8n**: For powerful workflow orchestration and integrations.
- **Python Intelligence Engine**: A FastAPI-based semantic candidate matching engine leveraging FAISS and Sentence Transformers (all-MiniLM-L6-v2) to match incoming job descriptions against candidate profiles efficiently.
- **Docker Compose**: Entirely containerized for quick and consistent local deployments and scalability.

## 🏗️ Architecture

1. **Python Strategy (FastAPI)**: Ingests candidate profile texts, converts them to high-dimensional embeddings using `SentenceTransformer`, and stores them in a FAISS index. Exposes `/index-profile` and `/match-job` endpoints.
2. **Orchestration (n8n)**: Acts as the connective tissue. It listens for events (e.g., Slack triggers or candidate updates), communicates with the Python intelligence engine for decision metrics, and pushes actionable notifications and tasks out.
3. **Data Persistency**: Utilizes local volume mounts for FAISS index persistence across service restarts.

## ✨ Features

- **Semantic Role Matching**: Move beyond simple keyword matching. The system semantically understands candidate profiles against job requirements.
- **Microservice Design**: Independent, decoupled services ensure high availability and easier maintenance.
- **Containerized Network**: Managed via Docker Compose and an internal bridge network (`automator-network`) prioritizing security and low-latency internal API calls.

## 🛠️ Tech Stack

- **Backend**: Python 3, FastAPI, Uvicorn
- **AI/ML**: FAISS (Facebook AI Similarity Search), SentenceTransformers, NumPy
- **Orchestration**: n8n
- **Infrastructure**: Docker, Docker Compose

## 💻 Getting Started

### Prerequisites
- Docker and Docker Compose installed.

### Setup Instructions

1. Clone this repository:
   ```bash
   git clone <your-repo-link>
   cd ai-lifecycle-automator
   ```

2. Copy the `.env` configuration file (or create one):
   ```bash
   cp .env.example .env
   ```
   *Note: Update the variables like `OPENROUTER_API_KEY`, `WEBHOOK_URL`, etc., to match your local setup.*

3. Start the application stack:
   ```bash
   docker-compose up -d --build
   ```

4. The endpoints will be available at:
   - **n8n Orchestrator**: `http://localhost:5678`
   - **Python Engine APIs**: `http://localhost:8000/docs`

## 🧠 Example API Usage

**1. Index a Candidate**
```bash
curl -X POST "http://localhost:8000/index-profile" \
     -H "Content-Type: application/json" \
     -d '{"id": "c1", "text": "Experienced software engineer specializing in Python, microservices, and AI integrations."}'
```

**2. Match against a Job Description**
```bash
curl -X POST "http://localhost:8000/match-job" \
     -H "Content-Type: application/json" \
     -d '{"job_description": "Looking for a backend developer with expertise in LLMs and Fastapi.", "top_k": 3}'
```

## 📜 License

This project is open-source and available under the MIT License.
