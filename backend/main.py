
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend.models import (
    ChatRequest,
    ChatResponse,
    ResolutionRequest,
    SeedRequest,
)
from backend.agent import RecallCXAgent
from backend.hindsight_service import get_hindsight_service


BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

    try:
        await get_hindsight_service().close()
    except Exception:
        pass


app = FastAPI(
    title="RecallCX",
    description="Customer support assistant with persistent Hindsight memory.",
    version="1.0.0",
    lifespan=lifespan,
)


app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static",
)


@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "RecallCX",
    }


@app.post("/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest):
    try:
        agent = RecallCXAgent()

        return await agent.handle_message(
            payload.customer_id,
            payload.message,
        )

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Chat processing failed: {str(exc)}",
        )


@app.get("/history/{customer_id}")
async def history(customer_id: str):
    try:
        memory = get_hindsight_service()

        items = await memory.recall(
            customer_id,
            query=(
                "Summarize this customer's previous complaints, "
                "support interactions, confirmed resolutions, "
                "and currently unresolved issues."
            ),
        )

        return {
            "customer_id": customer_id,
            "memories": items,
        }

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Could not retrieve history: {str(exc)}",
        )


@app.get("/insights/{customer_id}")
async def insights(customer_id: str):
    try:
        memory = get_hindsight_service()

        result = await memory.reflect(
            customer_id,
            query=(
                "Summarize this customer's recurring support issues, "
                "preferences, and confirmed resolutions. "
                "Separate facts from uncertain inferences."
            ),
        )

        return {
            "customer_id": customer_id,
            "insights": result,
        }

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Could not generate insights: {str(exc)}",
        )


@app.post("/resolution")
async def resolution(payload: ResolutionRequest):
    try:
        agent = RecallCXAgent()

        await agent.record_resolution(
            payload.customer_id,
            payload.issue_summary,
            payload.resolution,
        )

        return {
            "status": "stored",
            "message": "Confirmed resolution recorded in Hindsight.",
        }

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Could not store resolution: {str(exc)}",
        )


@app.post("/demo/seed")
async def seed_demo(payload: SeedRequest):
    try:
        memory = get_hindsight_service()

        await memory.retain(
            payload.customer_id,
            content=(
                "DEMO HISTORY: On 2026-12-14, "
                "the customer reported that order ORD-1042 was delayed."
            ),
            context="Synthetic demo data, not a live order record.",
        )

        await memory.retain(
            payload.customer_id,
            content=(
                "DEMO HISTORY: On 2026-12-15, "
                "support confirmed that the delay issue "
                "for order ORD-1042 was resolved."
            ),
            context="Synthetic demo data, not a live order record.",
        )

        return {
            "status": "seeded",
            "customer_id": payload.customer_id,
            "message": "Synthetic Rahul demo history stored in Hindsight.",
        }

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Could not seed demo history: {str(exc)}",
        )
