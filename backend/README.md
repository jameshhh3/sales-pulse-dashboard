# Sales Pulse AI backend

## Deploy on Render

1. Create a new **Web Service** in Render and connect `jameshhh3/sales-pulse-dashboard`.
2. Select branch `main`.
3. Set Root Directory to `backend`.
4. Runtime: Python.
5. Build command: `pip install -r requirements.txt`.
6. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`.
7. Add environment variables:
   - `OPENAI_API_KEY`: your secret OpenAI API key (keep it only in Render).
   - `OPENAI_MODEL`: `gpt-4.1-mini`.
   - `OPENAI_VECTOR_STORE_ID`: leave unset until the knowledge base is uploaded.
   - `SALES_DATA_URL`: the raw GitHub URL shown in `render.yaml`.
   - `CORS_ORIGINS`: `https://jameshhh3.github.io`.
8. Deploy. Open `https://YOUR-RENDER-SERVICE.onrender.com/health` and check that it returns JSON.

## Local run

From this directory, install requirements and run:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Create a local `.env` from `.env.example` and load it using your preferred environment-variable manager. Never commit the real `.env` file.

## API

- `GET /`: service information
- `GET /health`: health and configuration status (does not reveal secrets)
- `POST /api/chat`: ask a sales question; JSON body: `{"question":"Compare sales by division in 2023"}`

The service reads the aggregated `data.js` file from GitHub. Numerical summaries are computed in `sales_engine.py`; OpenAI explains the results. File Search is enabled when `OPENAI_VECTOR_STORE_ID` is configured.

## Important data constraints

The source data is grouped, not transaction-level. It cannot answer questions about a specific customer or order. Currency is not verified by the source documentation.
