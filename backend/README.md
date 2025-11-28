# Backend - Social Media AI Agent

FastAPI backend that:
- Stores brand profiles in memory
- Generates 7-day content plans
- Generates daily captions using OpenAI

## Run Instructions

1. Open a terminal in the `backend` folder.

2. Create virtual env (optional but recommended):

   ```bash
   python -m venv venv
   # Windows: venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in this folder:

   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. Run the server:

   ```bash
   uvicorn main:app --reload --port 8000
   ```

6. Open docs in browser: http://127.0.0.1:8000/docs
