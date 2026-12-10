# FinSight AI — Financial Investigation Agent

An AI-powered financial investigation platform that helps users understand their spending patterns, identify unusual changes, and discover opportunities to save money using their actual transaction data.

Instead of simply displaying spending totals, FinSight AI investigates financial activity and explains why spending changed, which categories contributed to the change, and what users can do about it.


## Problem Statement

Most people know how much money they spend, but they don't necessarily understand why their spending changes.

Traditional expense trackers primarily display transaction lists, charts, and monthly totals. They often leave users to manually investigate their financial activity.

FinSight AI addresses this problem by combining financial analytics with an AI-powered investigation system.

For example, a user can ask:

> Why did I spend ₹8,000 more this month?

The system retrieves relevant transaction data, compares spending patterns, identifies significant changes, and generates an explanation grounded in actual financial records.

## Key Features

- User registration and login with JWT authentication.
- Protected API endpoints and user-specific financial data.
- CSV-based transaction uploads.
- Transaction history with income and expense records.
- Monthly financial dashboard and spending summaries.
- AI-powered financial investigations using natural-language questions.
- Evidence-based explanations generated using a local language model.
- Persistent investigation history and conversation retrieval.

## Architecture

The application follows a client-server architecture with a separate frontend and backend.

                 USER
                  |
                  v
        +--------------------+
        |   React Frontend   |
        |  TypeScript + CSS  |
        +--------------------+
                  |
             HTTP / REST
                  |
                  v
        +--------------------+
        |   FastAPI Backend  |
        +--------------------+
                  |
          +-------+--------+
          |                |
          v                v
   +-------------+  +------------------+
   | PostgreSQL  |  | Investigation    |
   |  Database   |  |    Engine        |
   +-------------+  +------------------+
                            |
                            v
                    +---------------+
                    | Financial     |
                    | Evidence      |
                    | Generation    |
                    +---------------+
                            |
                            v
                    +---------------+
                    | Ollama /      |
                    | Qwen3 4B      |
                    +---------------+
                            |
                            v
                    +---------------+
                    | AI-Generated  |
                    | Explanation   |
                    +---------------+
                            |
                            v
                    PostgreSQL
                    (Persistence)

## Technology Stack

Python
FastAPI
PostgreSQL
Psycopg
React
TypeScript
Vite
CSS
Ollama
Qwen3 4B
React Markdown 
JWT
uv


## Project Structure

```text
financial-agent/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── services/
│   │   ├── agent/
│   │   └── main.py
│   │
│   ├── schema.sql
│   ├── pyproject.toml
│   ├── uv.lock
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── types/
│   │   ├── App.tsx
│   │   ├── App.css
│   │   └── main.tsx
│   │
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.ts
│
├── .gitignore
└── README.md


## How the AI Investigation Works

The investigation engine separates financial computation from language generation.

The language model explains financial evidence rather than independently inventing or calculating financial figures.

The investigation workflow:

1. The user submits a natural-language financial question.
2. The backend retrieves relevant user-specific financial records.
3. Python and PostgreSQL perform financial calculations, comparisons, and aggregations.
4. Structured financial evidence is assembled for the language model.
5. The language model interprets the evidence and generates an explanation.
6. The investigation and conversation messages are stored in PostgreSQL.
7. FastAPI returns the response to the frontend.

This design keeps financial calculations deterministic while using the LLM for language understanding and explanation.

## Database Design

The application uses PostgreSQL as its primary relational database.

Relationships:

- A user can have multiple transactions.
- A transaction can belong to a category.
- A user can create multiple investigations.
- An investigation can contain multiple conversation messages.

Foreign keys and database constraints help maintain referential integrity and data consistency.

## Getting Started

Prerequisites:

- Python
- uv
- Node.js and npm
- PostgreSQL
- Ollama

### 1. Clone the repository

```bash
git clone <repository-url>
cd financial-agent
```

### 2. Set up the backend

Navigate to the backend directory:

```bash
cd backend
```

Install Python dependencies:

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file inside the `backend/` directory.

Example:

```env
DATABASE_URL=postgresql://<username>:<password>@localhost:5433/financial_agent

AI_PROVIDER=ollama
AI_MODEL=qwen3:4b
AI_BASE_URL=http://localhost:11434
```

Configure the authentication secret and any other required application settings using your local configuration.

Never commit actual credentials, passwords, or authentication secrets.

### 4. Set up PostgreSQL

Create the application database and configure the required database permissions.

Execute the SQL statements in `backend/schema.sql` against the database.

### 5. Set up Ollama

Install Ollama and download the required model:

```bash
ollama pull qwen3:4b
```

Ensure the Ollama service is running.

### 6. Start the backend

From the `backend/` directory:

```bash
uv run python -m uvicorn app.main:app --reload
```

Backend URL:

```text
http://localhost:8000
```

### 7. Set up the frontend

Open a second terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

### 8. Start the frontend

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

The frontend communicates with the backend through the API URL configured in its API service.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Authenticate a user |
| POST | `/transactions/upload` | Upload transactions through CSV |
| GET | `/transactions` | Retrieve transaction history |
| GET | `/analytics/monthly` | Retrieve monthly analytics |
| POST | `/agent/investigate` | Start a financial investigation |
| GET | `/agent/investigations` | Retrieve investigation history |
| GET | `/agent/investigations/{id}` | Retrieve a saved investigation |

Protected endpoints require a valid authentication token.

## CSV Format

The transaction upload endpoint expects the following CSV columns:

```csv
date,amount,type,category,merchant,description
2026-12-01,750,expense,Food,Restaurant A,Lunch
2026-12-02,1200,expense,Transport,Cab Service,Cab ride
2026-12-03,500,income,Salary,Employer,Monthly salary
```

Supported transaction types:

- `income`
- `expense`

## Engineering Decisions

### Separation of frontend and backend

The frontend and backend are independently developed applications communicating through REST APIs.

This separation improves maintainability and allows each application to be deployed independently.

### Deterministic financial calculations

Financial calculations are performed using Python and PostgreSQL rather than relying on LLM-generated arithmetic.

This improves numerical reliability and makes results easier to verify.

### Local LLM inference

Ollama provides local model inference, reducing dependence on external AI APIs during development.

The AI provider is designed to be replaceable as the application evolves.

### Relational data modelling

PostgreSQL provides structured storage, foreign-key relationships, constraints, and indexing for financial records.

### Persistent investigations

Investigation records and conversation messages are stored separately, allowing previous conversations to be retrieved without rerunning the AI investigation.

## Future Improvements

- Category-level spending comparisons.
- More advanced financial insights and anomaly detection.
- Improved financial evidence generation and validation.
- Registration and logout interfaces.
- Better authentication and token-expiration handling.
- Automated backend and frontend testing.
- Improved responsive design.
- Production deployment.
- Additional LLM provider support.

## Project Status

Current stage: MVP development and integration testing.

The core backend, frontend, authentication, transaction management, analytics, AI investigation, and investigation history workflows have been implemented.

Further work will focus on integration reliability, financial evidence accuracy, testing, and deployment.

---

FinSight AI — Understand your money. Investigate your spending.