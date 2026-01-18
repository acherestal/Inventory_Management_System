# Inventory Management System

A Flask-based REST API with a CLI interface for managing inventory items.
Includes CRUD operations and external API integration.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## API Endpoints
- GET /inventory
- GET /inventory/<id>
- POST /inventory
- PATCH /inventory/<id>
- DELETE /inventory/<id>

## CLI
In another terminal (while the API is running):
```bash
python cli.py
```
