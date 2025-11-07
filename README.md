# Incident Tracking API

This is a FastAPI service for tracking incidents using SQLite.

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the server: `uvicorn app.main:app --reload`

## API Endpoints

- `POST /incidents/` - Create a new incident
- `GET /incidents/?status=open` - List incidents, optional status filter (open, in_progress, resolved)
- `PUT /incidents/{id}` - Update incident status by ID