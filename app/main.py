import logging
from fastapi import FastAPI
from app.routes import audit
from app.models.database import engine
from app.models import audit_model


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
)

app = FastAPI(title="Audit Data Insights API")
audit_model.Base.metadata.create_all(bind=engine)

app.include_router(audit.router, prefix="/audit", tags=["Audit"])

@app.get("/")
def root():
    return {"message": "Audit Data Insights API is running."}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

