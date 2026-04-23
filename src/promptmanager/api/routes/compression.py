"""Compression API routes."""

from fastapi import APIRouter, HTTPException
import time

from ..schemas import CompressRequest, CompressResponse, ErrorResponse
from ...compression import PromptCompressor, StrategyType

router = APIRouter(prefix="/compress", tags=["compression"])


@router.post(
    "",
    response_model=CompressResponse,
    responses={400: {"model": ErrorResponse}, 500: {"model": ErrorResponse}}
)
async def compress_prompt(request: CompressRequest) -> CompressResponse:
    """
    Compress a prompt to reduce token count.

    Supports multiple compression strategies:
    - **lexical**: Fast rule-based compression (stopwords, phrases)
    - **statistical**: TF-IDF based sentence importance ranking
    - **code**: Optimized for code-heavy prompts
    - **hybrid**: Adaptive multi-strategy (recommended)
    """
    pass


@router.post("/estimate")
async def estimate_compression(request: CompressRequest) -> dict:
    """
    Estimate compression results without actually compressing.

    Returns expected token counts and compression ratio.
    """
    pass


@router.post("/tokens")
async def count_tokens(prompt: str, model: str = "gpt-4") -> dict:
    """Count tokens in a prompt."""
    try:
        compressor = PromptCompressor(model=model)
        count = compressor.count_tokens(prompt)

        return {
            "prompt_length": len(prompt),
            "token_count": count,
            "model": model
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
