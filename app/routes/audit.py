import logging
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.audit_service import process_audit_file
from app.models.database import SessionLocal
from typing import List
from app.models.audit_model import AuditRecord
from app.schemas.audit_schema import (UploadResponse,AuditHistoryResponse)
from fastapi import HTTPException
from fastapi import Depends
from sqlalchemy.orm import Session
from app.models.database import get_db


router = APIRouter()

# Create logger for this file
logger = logging.getLogger(__name__)

@router.post("/upload", response_model=UploadResponse)
async def upload_audit(file: UploadFile = File(...), db: Session = Depends(get_db),):
    #validate file type
    if not file.filename.endswith(('.csv','xlsx')):
        raise HTTPException(status_code=400, detail='Only CSV and XLSX files are valid')
    
    #validate file size (5MB)
    contents = await file.read()

    if len(contents) > 5 *1024 *1024:
        raise HTTPException(status_code=400, detail='File size exceed 5 MB')
    
    file.file.seek(0)
    try:
        logger.info(f"File uploaded: {file.filename}")

        insights = process_audit_file(file)

        # Save to DB
        record = AuditRecord(
            filename=file.filename,
            total_rows=insights["total_rows"],
            duplicate_rows=insights["duplicate_rows"],
        )
        db.add(record)
        db.commit()

        logger.info("File processed and saved successfully")

        return {"filename": file.filename, "insights": insights}

    except Exception as e:
        logger.error(f"Error processing file: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    
@router.get("/history", response_model=List[AuditHistoryResponse])
def get_audit_history(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    try:
        # db = SessionLocal()
        records = db.query(AuditRecord).offset(skip).limit(limit).all()
        # db.close()

        return [
            {
                "id": record.id,
                "filename": record.filename,
                "total_rows": record.total_rows,
                "duplicate_rows": record.duplicate_rows,
                "uploaded_at": record.uploaded_at,
            }
            for record in records
        ]

    except Exception as e:
        logger.error(f"Error fetching history: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch history")