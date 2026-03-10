from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.models.database import Base

class AuditRecord(Base):
    __tablename__ = "audit_records"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    total_rows = Column(Integer)
    duplicate_rows = Column(Integer)
    uploaded_at = Column(DateTime, default=datetime.utcnow)