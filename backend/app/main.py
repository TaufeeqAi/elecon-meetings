import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import create_async_engine
from app.core.config import settings
from app.api.v1.router import api_router
from app.core.exceptions import CustomException
from app.models.base import Base # Import the Base class

from dotenv import load_dotenv

load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Define the async context manager for app lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Handles startup and shutdown events for the application.
    - On startup: Creates all database tables if they don't exist.
    """
    logger.info("Application startup: Creating database tables...")
    try:
        engine = create_async_engine(str(settings.ASYNC_DATABASE_URL), echo=True)
        async with engine.begin() as conn:
            # We use `conn` directly here because `Base.metadata` is a global object
            await conn.run_sync(Base.metadata.create_all)
        logger.info("Database tables created successfully.")
    except Exception as e:
        logger.error(f"Failed to create database tables: {e}")
        # Depending on your setup, you might want to raise the exception to stop the app
        # raise e
    finally:
        await engine.dispose()
        
    yield
    
    # On shutdown, you can add any cleanup code here if needed
    logger.info("Application shutdown.")


app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan # Use the new lifespan context manager
)

# Custom exception handler
@app.exception_handler(CustomException)
async def custom_exception_handler(request: Request, exc: CustomException):
    return JSONResponse(
        status_code=exc.code,
        content={"error": exc.message},
    )

# Root endpoint for health check
@app.get("/", tags=["Health Check"])
def read_root():
    return {"status": "ok"}

# Include the API router
app.include_router(api_router, prefix=settings.API_V1_STR)

logger.info("FastAPI application starting...")
