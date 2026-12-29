import logging

from contextlib import asynccontextmanager

from sqlalchemy import text

from fastapi import FastAPI

from app.db.database import engine

from config import settings


logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logging.info(f"Starting: {settings.APP_NAME}")

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        logger.info("Database connected successfully")
        yield
    finally:
        engine.dispose()
        logger.info("Database resources released")
        logger.info("Application stopped")