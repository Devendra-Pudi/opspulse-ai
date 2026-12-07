import logging
from uuid import uuid4, UUID
from fastapi import APIRouter, BackgroundTasks, status
from app.schemas.alert import AlertPayload, AlertAckResponse

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/webhooks",tags=["webhooks"])


# 1. THE CHEF (Runs in the background AFTER the HTTP response is sent)
async def process_alert_triage(payload: AlertPayload, correlation_id: UUID) -> None:
    logger.info(
        "Starting background triage | correlation_id=%s | alert_id=%s",
        correlation_id,
        payload.alert_id,
    )
    # Sprint 2: Router Agent & Hybrid RAG will go here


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




