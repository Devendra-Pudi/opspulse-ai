from datetime import datetime
import uuid
from typing import Any,Literal
from pydantic import BaseModel, Field, field_validator

class AlertPayload(BaseModel):
    alert_id: str = Field(...,min_length=1)
    source: Literal["datadog","pagerduty","prometheus"]
    service_name: str 
    raw_message: str
    error_code: str | None = None
    timestamp: datetime
    metadata: dict[str,Any] = Field(default_factory=dict)

    @field_validator("service_name","raw_message")
    @classmethod
    def valid_not_blank(cls,value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Must not be Blank.")
        return value
    
    @field_validator("raw_message")
    @classmethod
    def valid_raw_message_length(cls,value: str) -> str:
        if len(value) < 10:
            raise ValueError("must be at least 10 characters after stripping whitespace")
        return value
class AlertAckResponse(BaseModel):
    status: str = Field(...,min_length=1)
    correlation_id: uuid.UUID
    alert_id: str
