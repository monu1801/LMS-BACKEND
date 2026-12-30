from fastapi import FastAPI, status

from config import settings

from app.routes.health import router as health_router

from app.schemas.response import ApiResponse

from app.core.logger import configure_logging

from app.core.lifespan import lifespan

configure_logging()

from app.models import User , UserRole

print(User.__tablename__)
print(User.__table__.columns.keys())


app = FastAPI(
    title=settings.APP_NAME,
    description="Learning management system Backend",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    lifespan=lifespan,
)

app.include_router(health_router, prefix=settings.API_PREFIX)


@app.get(
    f"{settings.API_PREFIX}/",
    response_model=ApiResponse,
    status_code=status.HTTP_200_OK,
)
def root():
    return ApiResponse(
        message=f"Welcome to {settings.APP_NAME}", data={settings.APP_VERSION}
    )


from app.core.middleware import configure_middleware

configure_middleware(app)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.APP_ENV == "development",
    )