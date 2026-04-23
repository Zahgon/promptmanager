"""LLM Provider abstractions for provider-agnostic design."""

from .base import LLMProvider, LLMConfig, LLMResponse
from ..core.registry import provider_registry

__all__ = [
    "LLMProvider",
    "LLMConfig",
    "LLMResponse",
    "get_provider",
    "list_providers",
]


def get_provider(name: str = "openai", **kwargs) -> LLMProvider:
    """
    Get a configured LLM provider instance.

    Args:
        name: Provider name ("openai", "anthropic", "litellm")
        **kwargs: Provider-specific configuration

    Returns:
        Configured LLMProvider instance
    """
    pass


def list_providers() -> list:
    """List all available providers."""
    pass


# Import providers to register them
from . import openai_provider, anthropic_provider, litellm_adapter
