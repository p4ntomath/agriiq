# AgriiQ 
### Intelligence for Agriculture

**AgriiQ** is an AI-powered agricultural intelligence platform designed to centralise agricultural knowledge, data and research, with an initial focus on South Africa.

The platform aims to make agricultural information more accessible through Retrieval-Augmented Generation (RAG), machine learning, data analytics and intelligent information retrieval.

AgriiQ is envisioned as more than an agricultural chatbot. It aims to combine reliable agricultural knowledge with structured datasets and analytical capabilities to support informed agricultural decision-making.

> **Project status:** Early development 

---

## Project Structure

The repository is organised into separate directories to keep the frontend, backend, AI components, datasets, research and supporting scripts independent and manageable.

```text
AgriiQ/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   ├── core/
│   │   ├── services/
│   │   ├── schemas/
│   │   ├── database/
│   │   ├── ai/
│   │   └── main.py
│   │
│   └── requirements.txt
│
├── frontend/
│
├── ai/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── research/
│
├── scripts/
│
├── tests/
│
├── README.md
└── .gitignore
```

### Directory descriptions

| Directory | Purpose |
|---|---|
| `backend/` | Contains the Python backend, API and application logic. |
| `backend/app/api/` | Defines the API endpoints through which the frontend and other services communicate with the backend. |
| `backend/app/api/routes/` | Contains individual API route definitions, organised by functionality. |
| `backend/app/core/` | Houses core application configuration and shared functionality. |
| `backend/app/services/` | Contains the application's business logic and reusable services. |
| `backend/app/schemas/` | Defines data structures, request validation and response formats. |
| `backend/app/database/` | Handles database connections, models and database-related operations. |
| `backend/app/ai/` | Provides the integration point for AI-related backend functionality. |
| `backend/app/main.py` | Entry point for the FastAPI application. |
| `frontend/` | Contains the user-facing web application and interface. |
| `ai/` | Dedicated to AI and machine learning components, including RAG pipelines, embeddings, retrieval and model experimentation. |
| `data/raw/` | Stores original agricultural documents and datasets before processing. |
| `data/processed/` | Stores cleaned, transformed and prepared data for analysis and AI workflows. |
| `data/external/` | Stores data obtained from external sources and integrations. |
| `research/` | Contains literature reviews, technical investigations, research notes and project documentation. |
| `scripts/` | Contains reusable scripts for data collection, processing, automation and maintenance. |
| `tests/` | Contains automated tests for application components and functionality. |

*Note: Some directories are currently placeholders and will receive their contents as development progresses.*

---
