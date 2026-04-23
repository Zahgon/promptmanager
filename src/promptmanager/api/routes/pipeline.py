"""Pipeline API routes."""

from fastapi import APIRouter, HTTPException

from ..schemas import PipelineRequest, PipelineResponse, PipelineStepResponse, ErrorResponse
from ...pipeline import process_prompt
from ...enhancement import EnhancementLevel

router = APIRouter(prefix="/pipeline", tags=["pipeline"])


@router.post(
    "",
    response_model=PipelineResponse,
    responses={500: {"model": ErrorResponse}}
)
async def run_pipeline(request: PipelineRequest) -> PipelineResponse:
    """
    Process a prompt through a configurable pipeline.

    The pipeline can include:
    - **Compression**: Reduce token count while preserving meaning
    - **Enhancement**: Improve clarity and effectiveness
    - **Validation**: Check for security and quality issues

    Steps are executed in order: enhance -> compress -> validate
    """
    pass


@router.post("/compress-enhance")
async def compress_and_enhance(
    prompt: str,
    compression_ratio: float = 0.7,
    enhancement_level: str = "moderate"
) -> dict:
    """
    Quick endpoint to compress and enhance a prompt.

    Runs enhancement first, then compression.
    """
    pass
