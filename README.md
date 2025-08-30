# AI-Powered Meeting Summarizer

This repository contains the source code for the AI-Powered Meeting Summarizer, a full-stack application designed to transcribe, summarize, and analyze meeting recordings.

## Phase 1: Foundation & Infrastructure

This initial phase sets up the foundational backend services, including:
- [cite_start]A FastAPI application with a SOLID architecture[cite: 554].
- [cite_start]A PostgreSQL database with SQLAlchemy models and Alembic for migrations[cite: 556, 560].
- [cite_start]JWT-based authentication with user roles[cite: 555].
- [cite_start]A Docker Compose setup for a consistent local development environment[cite: 558].
- [cite_start]A basic testing framework with Pytest[cite: 559].

### How to Run (Local Development)

1.  **Setup Environment**:
    ```bash
    bash infrastructure/scripts/setup.sh
    ```

2.  **Start Services**:
    ```bash
    bash infrastructure/scripts/start-dev.sh
    ```

The API will be available at `http://localhost:8000`, with auto-generated documentation at `http://localhost:8000/docs`.