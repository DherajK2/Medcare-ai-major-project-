# Local Development Setup

## 1. Start the Backend (FastAPI)

From the repository root:

```bash
PYTHONPATH=backend backend/venv/bin/python3 -m uvicorn app.main:app --reload --port 8000
```

*(Or activate the virtual environment and run from `backend/`: `source venv/bin/activate && uvicorn app.main:app --reload --port 8000`)*

## 2. Start the Frontend (+ 3D Anatomy Service)

From the repository root (runs `frontend` and `anatomy` concurrently):

```bash
npm run dev
```

Or run only the main React frontend:

```bash
cd frontend && npm run dev
```

## 3. Stop Running Node Processes (macOS)

```bash
killall node
```
