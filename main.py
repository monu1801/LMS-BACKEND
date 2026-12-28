from fastapi import FastAPI, status

from config import settings

from app.routes.healthy import router as health_router

from app.schemas.response import ApiResponse

app = FastAPI(
    title=settings.APP_NAME,
    description="Learning management system Backend",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.include_router(health_router, prefix=settings.API_PREFIX)

@app.get(f"{settings.API_PREFIX}/", response_model=ApiResponse[dict], status_code=status.HTTP_200_OK)
def root():
    return ApiResponse(
        message= f"Welcome to {settings.APP_NAME}",
        data= settings.APP_VERSION,
    )
        


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.APP_ENV == "development",
    )
