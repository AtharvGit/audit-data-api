from pydantic import BaseModel
from typing import Dict, Any
from datetime import datetime


class AuditInsightsResponse(BaseModel):
    total_rows: int
    total_columns: int
    missing_values: Dict[str, int]
    duplicate_rows: int
    numeric_summary: Dict[str, Any]
    anomaly_counts: Dict[str, int]
    quality_score: float


class UploadResponse(BaseModel):
    filename: str
    insights: AuditInsightsResponse


class AuditHistoryResponse(BaseModel):
    id: int
    filename: str
    total_rows: int
    duplicate_rows: int
    uploaded_at: datetime