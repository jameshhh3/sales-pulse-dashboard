import os
from typing import Optional

import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from openai import OpenAI

from sales_engine import build_analysis_context
from rag_engine import build_rag_tool

APP_VERSION = "0.1.1"
DATA_URL = os.getenv(
    "SALES_DATA_URL",
    "https://raw.githubusercontent.com/jameshhh3/sales-pulse-dashboard/main/data.js",
)

app = FastAPI(title="Sales Pulse AI API", version=APP_VERSION)

allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS",
        "https://jameshhh3.github.io,http://localhost:5500,http://127.0.0.1:5500",
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

_sales_data = None


class ChatRequest(BaseModel):
    question: str = Field(min_length=2, max_length=2000)


class ChatResponse(BaseModel):
    answer: str
    analysis_context: dict
    model: str


async def get_sales_data():
    global _sales_data
    if _sales_data is not None:
        return _sales_data

    try:
        async with httpx.AsyncClient(timeout=30.0, follow_redirects=True) as client:
            response = await client.get(DATA_URL)
            response.raise_for_status()
            source = response.text

        marker = "window.SALES_DATA"
        if marker not in source or "=" not in source:
            raise ValueError("The expected SALES_DATA object was not found.")

        payload = source.split("=", 1)[1].strip()
        if payload.endswith(";"):
            payload = payload[:-1]
        import json
        _sales_data = json.loads(payload)
        return _sales_data
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Could not load the public GitHub sales dataset: {exc}",
        ) from exc


@app.get("/")
async def root():
    return {"service": "Sales Pulse AI API", "version": APP_VERSION}


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "service": "sales-pulse-ai",
        "openai_key_configured": bool(os.getenv("OPENAI_API_KEY")),
        "vector_store_configured": bool(os.getenv("OPENAI_VECTOR_STORE_ID")),
    }


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=503,
            detail="OpenAI API key is not configured on the backend yet.",
        )

    data = await get_sales_data()
    context = build_analysis_context(data, request.question)

    client = OpenAI(api_key=api_key)
    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    instructions = (
        "You are Sales Pulse AI, an analytical assistant for the Sales Pulse Dashboard. "
        "Answer using the supplied calculated dataset context and, when available, retrieved "
        "knowledge-base documents. Do not invent figures, customers, orders, causes, or data. "
        "Clearly distinguish measured facts from hypotheses. The dashboard contains grouped "
        "summaries rather than individual transaction records. The source does not verify its "
        "currency; do not state that amounts are MYR unless the user supplies confirmation. "
        "If the data cannot answer a question, say so. Explain calculations in plain language. "
        "For a named division with low sales, first check its sales rank and do not assume it "
        "is the lowest division. Use the historical_comparison in division_diagnostic when supplied, "
        "respect explicitly requested years and scope, and distinguish the volume effect from realized "
        "sales-per-unit/value-mix effect. Show annual sales, units, margin and product-subcategory "
        "contributions when relevant. State whether the latest year actually fell or rose. "
        "Label stock, pricing, demand, competitor, freight and cost explanations as hypotheses; "
        "grouped data cannot establish individual item or transaction losses. "
        "Recommend targeted checks and state the historical period."
    )

    tools = build_rag_tool()
    response_args = {
        "model": model,
        "instructions": instructions,
        "input": (
            f"User question:\n{request.question}\n\n"
            f"Calculated sales-data context (JSON):\n{context}"
        ),
    }
    if tools:
        response_args["tools"] = tools

    try:
        response = client.responses.create(**response_args)
        answer = response.output_text
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"OpenAI request failed: {exc}",
        ) from exc

    return ChatResponse(
        answer=answer,
        analysis_context=context,
        model=model,
    )
