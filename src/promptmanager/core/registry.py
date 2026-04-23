"""Registry pattern for extensible component management."""

from typing import Dict, Type, TypeVar, Generic, Optional, Callable, List, Any
from abc import ABC

T = TypeVar('T')


class Registry(Generic[T], ABC):
    """
    Generic registry for managing pluggable components.

    Supports registration via decorators or explicit registration,
    with optional aliasing for convenience.
    """

    def __init__(self):
        self._items: Dict[str, Type[T]] = {}
        self._instances: Dict[str, T] = {}
        self._aliases: Dict[str, str] = {}
        self._metadata: Dict[str, Dict[str, Any]] = {}

    def register(
        self,
        name: str,
        aliases: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Callable[[Type[T]], Type[T]]:
        """
        Decorator to register a class.

        Usage:
            @registry.register("my_item", aliases=["mi"])
            class MyItem:
                ...
        """
        def decorator(cls: Type[T]) -> Type[T]:
            pass
        return decorator

    def register_class(
        self,
        name: str,
        cls: Type[T],
        aliases: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> None:
        """Explicitly register a class (non-decorator form)."""
        pass

    def get_class(self, name: str) -> Type[T]:
        """Get a registered class by name or alias."""
        resolved_name = self._aliases.get(name, name)

        if resolved_name not in self._items:
            available = list(self._items.keys())
            raise KeyError(
                f"'{name}' not found in registry. Available: {available}"
            )

        return self._items[resolved_name]

    def get_instance(self, name: str, *args, **kwargs) -> T:
        """
        Get or create a singleton instance.

        Creates the instance on first access, returns cached instance thereafter.
        """
        pass

    def create(self, name: str, *args, **kwargs) -> T:
        """Create a new instance (not cached)."""
        pass

    def list_registered(self) -> List[str]:
        """List all registered names."""
        pass

    def list_all(self) -> List[str]:
        """List all names including aliases."""
        pass

    def get_metadata(self, name: str) -> Dict[str, Any]:
        """Get metadata for a registered item."""
        pass

    def is_registered(self, name: str) -> bool:
        """Check if a name is registered."""
        pass

    def clear_instances(self) -> None:
        """Clear all cached instances."""
        pass

    def unregister(self, name: str) -> None:
        """Unregister an item."""
        pass


class ProviderRegistry(Registry):
    """
    Specialized registry for LLM providers.

    Includes provider-specific functionality like API key validation
    and model availability checking.
    """

    def get_provider(self, name: str, config: Any) -> Any:
        """
        Get a configured provider instance.

        Args:
            name: Provider name (e.g., "openai", "anthropic")
            config: Provider configuration

        Returns:
            Configured provider instance
        """
        pass

    def get_available_providers(self) -> List[str]:
        """Get list of providers that have valid configuration."""
        pass


class CompressionRegistry(Registry):
    """Specialized registry for compression strategies."""

    def get_strategy(self, name: str, **kwargs) -> Any:
        """Get a compression strategy instance."""
        pass

    def list_strategies(self) -> List[Dict[str, Any]]:
        """List all strategies with their metadata."""
        pass


class EnhancementRegistry(Registry):
    """Specialized registry for enhancement transformers."""
    pass


class TemplateRegistry(Registry):
    """Specialized registry for prompt templates."""

    def get_template(self, name: str) -> Any:
        """Get a template by name."""
        return self.get_class(name)

    def list_by_style(self, style: str) -> List[str]:
        """List templates matching a style."""
        pass


# Global registry instances
provider_registry = ProviderRegistry()
compression_registry = CompressionRegistry()
enhancement_registry = EnhancementRegistry()
template_registry = TemplateRegistry()
