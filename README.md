# Legal Document Search Portal - Backend

FastAPI backend for legal document search functionality.

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the server:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

- `GET /` - Health check
- `GET /health` - Health status
- `POST /generate` - Search legal documents

## Development

The application follows a modular structure:

- `app/main.py` - FastAPI application setup
- `app/models.py` - Pydantic models
- `app/schemas.py` - API schemas
- `app/routes/` - API route handlers
- `app/utils/` - Utility functions and mock data

