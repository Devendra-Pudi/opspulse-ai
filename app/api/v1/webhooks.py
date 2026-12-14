from functools import lru_cache
import logging
from uuid import uuid4, UUID
from fastapi import APIRouter, BackgroundTasks, status
from app.schemas.alert import AlertPayload, AlertAckResponse
from app.agents.router import AlertRouterAgent

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/webhooks",tags=["webhooks"])

@lru_cache
def get_router_agent() -> AlertRouterAgent:
    return AlertRouterAgent()

# 1. THE CHEF (Runs in the background AFTER the HTTP response is sent)
async def process_alert_triage(payload: AlertPayload, correlation_id: UUID) -> None:
    logger.info(
        "Starting background triage | correlation_id=%s | alert_id=%s",
        correlation_id,
        payload.alert_id,
    )
    # Sprint 2: Router Agent & Hybrid RAG will go here
    agent = get_router_agent()
    decision = await agent.classify_alert(payload, correlation_id)
    logger.info(
        "Triage complete | correlation_id=%s | severity=%s | category=%s | escalate=%s | query=%s",
        correlation_id,
        decision.severity,
        decision.category,
        decision.requires_human_escalation,
        decision.optimized_search_query,
    )
    # Sprint 3: Pass decision.optimized_search_query into Hybrid Retriever here


# 2. THE WAITER (Handles the HTTP POST request immediately)
@router.post("/alert", status_code=status.HTTP_202_ACCEPTED, response_model=AlertAckResponse)
async def receive_alert(
    payload: AlertPayload,
    background_tasks: BackgroundTasks,
) -> AlertAckResponse:
    correlation_id = uuid4()
    background_tasks.add_task(process_alert_triage, payload, correlation_id)
    
    return AlertAckResponse(
        status="accepted",
        correlation_id=correlation_id,
        alert_id=payload.alert_id,
    )




