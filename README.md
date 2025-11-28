# Social Media AI Agent (Full Stack)

This project contains:

- `backend/` – FastAPI server using OpenAI to generate content ideas, weekly plans, and daily captions.
- `frontend/` – React interface for entering brand details and viewing the generated content.

## Quick Start

### 1. Backend

```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
pip install -r requirements.txt
```

Create `.env` in `backend`:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

Run the server:

```bash
uvicorn main:app --reload --port 8000
```

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open the shown URL (usually http://localhost:5173) and use the UI.
