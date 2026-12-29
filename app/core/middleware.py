from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from config import settings


def configure_middleware(app: FastAPI) -> None:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
        allow_headers=settings.CORS_ALLOW_HEADERS,
        allow_methods=settings.CORS_ALLOW_METHODS,
    )
