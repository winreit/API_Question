from fastapi import FastAPI
from app.database import engine, Base
from app.logging_config import setup_logging
from app.api import questions, answers
import logging

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Q&A API",
    description="API сервис для вопросов и ответов",
    version="1.0.0"
)

# Setup logging
setup_logging()

@app.on_event("startup")
def startup():
    logger.info("Starting application")
    # Синхронное создание таблиц
    Base.metadata.create_all(bind=engine)

@app.on_event("shutdown")
def shutdown():
    logger.info("Shutting down application")

# Include routers
app.include_router(questions.router, prefix="/questions", tags=["questions"])
app.include_router(answers.router, prefix="/answers", tags=["answers"])

@app.get("/")
async def root():
    return {"message": "Q&A API Service"}