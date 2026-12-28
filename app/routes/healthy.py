from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.db.database import get_db

from app.schemas.response import ApiResponse


router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/", status_code=status.HTTP_200_OK, response_model=ApiResponse[dict])
def get_health():
    return ApiResponse(
        message="Backend is healthy"
    )


@router.get("/database", status_code=status.HTTP_200_OK, response_model=ApiResponse[dict])
def database_health(db: Annotated[Session, Depends(get_db)]):
    try:
        db.execute(text("SELECT 1"))

        return ApiResponse(
            message="Database is healthy"
        )

    except SQLAlchemyError as exc:
        raise HTTPException(
            detail="Database connection failed",
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        ) from exc