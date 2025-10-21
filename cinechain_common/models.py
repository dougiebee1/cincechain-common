from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class VetSource(BaseModel):
    source: str
    details: Dict[str, Any] = {}

class VettedEntity(BaseModel):
    entity: str
    ein: Optional[str] = None
    summary_score: float = Field(..., ge=0.0, le=1.0)
    alerts: List[Dict[str, Any]] = []
    results: Dict[str, Any]
    sources: List[VetSource] = []
