from pydantic import BaseModel, Field
from typing import Literal



class RoutingDecision(BaseModel):
    severity: Literal["P0","P1","P2","P3"] = Field(...,description="P0=complete outage, P1=major issue, P2=moderate issue, P3=minor issue")
    category: Literal["database","network","compute","application","security","unknown"] = Field(...,description="category of the incident")
    extracted_entities: list[str] = Field(..., description="list of services/entities attached")
    optimized_search_query: str = Field(...,description="optimized search query for knowledge base")
    requires_human_escalation: bool = Field(..., description="true when manual intervention is needed.")
    reasoning: str = Field(..., description="short explanation of the decision.")
