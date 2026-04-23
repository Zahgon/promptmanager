"""Health check routes."""

from fastapi import APIRouter

from ..schemas import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """
    Health check endpoint.

    Returns the status of the API and its components.
    """
    pass


@router.get("/")
async def root() -> dict:
    """Root endpoint with API information."""
    pass
