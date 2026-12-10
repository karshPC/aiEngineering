# AI Engineering Journey

A hands-on journey into AI Engineering, focused on building practical applications using Large Language Models (LLMs), APIs, vector databases, and AI-powered systems.

This repository documents my learning, implementations, experiments, and projects throughout the journey.

## Day 1 — Introduction & Environment Setup

The first day focused on understanding the learning roadmap and preparing the local development environment for building AI applications.

### Objectives

- Understand the scope and direction of AI Engineering.
- Set up the local Python development environment.
- Configure the required API integrations.
- Set up a local vector database using Qdrant.
- Prepare the project environment for upcoming implementations.

### Technology Stack

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| Visual Studio Code | Development environment |
| Git | Version control |
| Docker | Container management |
| Qdrant | Vector database |
| Groq API | LLM API integration |
| Google Gemini API | LLM API integration |
| OpenRouter API | Access to supported LLMs |

### Local Infrastructure

Qdrant is configured locally through Docker.

- **Qdrant endpoint:** `http://localhost:6333`
- **Storage:** Persistent local storage using `qdrant_storage/`
- **Access:** Local development environment

### Configuration

API credentials and environment-specific configuration are maintained separately in a `.env` file.

Sensitive files, local database storage, and virtual environment directories are excluded from version control using `.gitignore`.

### Repository Structure

```text
aiEngineering/
├── .vscode/
├── qdrant_storage/
├── venv/
├── .env
├── .gitignore
├── Episode01.txt
├── main.py
└── README.md
```

### Key Takeaway

Day 1 established the foundation for the upcoming hands-on work in AI Engineering. The development environment and supporting infrastructure are being prepared to support LLM applications, retrieval-augmented generation (RAG), and AI agents in subsequent sessions.

---

**Learning Track:** AI Engineering  
**Course:** Free AI Engineer Course — Padho with Pratyush  
**Session:** Episode 01 — Introduction & Setup