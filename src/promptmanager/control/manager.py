"""Prompt control manager for centralized prompt management."""

from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List
from pathlib import Path

from .versioning import (
    PromptVersioning,
    PromptVersion,
    PromptHistory,
    VersionStatus,
    FileVersioningBackend,
    MemoryVersioningBackend,
)
from .validation import (
    PromptValidator,
    ValidationResult,
    ValidationCategory,
    ValidationSeverity,
)


@dataclass
class ManagedPrompt:
    """A managed prompt with full metadata."""
    prompt_id: str
    name: str
    content: str
    version: int
    status: VersionStatus
    tags: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ControlConfig:
    """Configuration for prompt control."""
    storage_path: Optional[str] = None  # None = in-memory
    auto_validate: bool = True
    validation_on_create: bool = True
    validation_on_activate: bool = True
    allow_invalid_prompts: bool = False


class PromptControlManager:
    """
    Central manager for prompt control operations.

    Combines versioning, validation, and template management
    into a unified interface.
    """

    def __init__(self, config: Optional[ControlConfig] = None):
        """
        Initialize the control manager.

        Args:
            config: Control configuration
        """
        self.config = config or ControlConfig()

        # Initialize versioning backend
        if self.config.storage_path:
            backend = FileVersioningBackend(self.config.storage_path)
        else:
            backend = MemoryVersioningBackend()

        self.versioning = PromptVersioning(backend)
        self.validator = PromptValidator()

        # Template library
        self._template_library: Dict[str, str] = {}

    # Prompt Management
    def create_prompt(
        self,
        prompt_id: str,
        name: str,
        content: str,
        description: str = "",
        tags: Optional[List[str]] = None,
        validate: Optional[bool] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> ManagedPrompt:
        """
        Create a new managed prompt.

        Args:
            prompt_id: Unique identifier for the prompt
            name: Human-readable name
            content: Prompt content
            description: Version description
            tags: Optional tags for categorization
            validate: Override auto_validate setting
            metadata: Optional metadata

        Returns:
            ManagedPrompt instance

        Raises:
            ValueError: If validation fails and allow_invalid_prompts is False
        """
        pass

    def update_prompt(
        self,
        prompt_id: str,
        content: str,
        description: str = "",
        auto_activate: bool = True,
        validate: Optional[bool] = None
    ) -> ManagedPrompt:
        """
        Create a new version of an existing prompt.

        Args:
            prompt_id: Prompt identifier
            content: New content
            description: Version description
            auto_activate: Whether to automatically activate
            validate: Override auto_validate setting

        Returns:
            ManagedPrompt with new version
        """
        pass

    def get_prompt(
        self,
        prompt_id: str,
        version: Optional[int] = None
    ) -> Optional[ManagedPrompt]:
        """
        Get a prompt by ID and optional version.

        Args:
            prompt_id: Prompt identifier
            version: Specific version (None for active)

        Returns:
            ManagedPrompt or None if not found
        """
        pass

    def get_content(
        self,
        prompt_id: str,
        version: Optional[int] = None
    ) -> Optional[str]:
        """Get just the prompt content."""
        pass

    def activate_version(
        self,
        prompt_id: str,
        version: int,
        validate: Optional[bool] = None
    ) -> ManagedPrompt:
        """
        Activate a specific version.

        Args:
            prompt_id: Prompt identifier
            version: Version number to activate
            validate: Override validation setting

        Returns:
            ManagedPrompt with activated version
        """
        pass

    def list_prompts(self, tag: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        List all managed prompts.

        Args:
            tag: Optional filter by tag

        Returns:
            List of prompt summaries
        """
        pass

    def delete_prompt(self, prompt_id: str) -> bool:
        """Delete a prompt and all its versions."""
        pass

    def tag_prompt(self, prompt_id: str, tags: List[str]) -> None:
        """Add tags to a prompt."""
        pass

    def search_by_tag(self, tag: str) -> List[str]:
        """Find prompts with a specific tag."""
        pass

    # Version History
    def get_history(self, prompt_id: str) -> Optional[PromptHistory]:
        """Get full version history."""
        pass

    def compare_versions(
        self,
        prompt_id: str,
        version_a: int,
        version_b: int
    ) -> Dict[str, Any]:
        """Compare two versions of a prompt."""
        pass

    # Validation
    def validate_prompt(
        self,
        content: str,
        categories: Optional[List[ValidationCategory]] = None
    ) -> ValidationResult:
        """
        Validate prompt content.

        Args:
            content: Prompt content to validate
            categories: Optional category filter

        Returns:
            ValidationResult
        """
        return self.validator.validate(content, categories=categories)

    def validate_stored_prompt(
        self,
        prompt_id: str,
        version: Optional[int] = None
    ) -> ValidationResult:
        """
        Validate a stored prompt.

        Args:
            prompt_id: Prompt identifier
            version: Specific version (None for active)

        Returns:
            ValidationResult
        """
        pass

    # Template Library
    def register_template(self, name: str, content: str) -> None:
        """
        Register a prompt template in the library.

        Args:
            name: Template name
            content: Template content
        """
        pass

    def get_template(self, name: str) -> Optional[str]:
        """Get a template from the library."""
        return self._template_library.get(name)

    def list_templates(self) -> List[str]:
        """List all registered templates."""
        return list(self._template_library.keys())

    def create_from_template(
        self,
        prompt_id: str,
        name: str,
        template_name: str,
        variables: Dict[str, Any],
        description: str = "",
        tags: Optional[List[str]] = None
    ) -> ManagedPrompt:
        """
        Create a prompt from a template.

        Args:
            prompt_id: New prompt identifier
            name: Human-readable name
            template_name: Template to use
            variables: Variables to fill in template
            description: Version description
            tags: Optional tags

        Returns:
            ManagedPrompt
        """
        pass

    # Export/Import
    def export_prompt(self, prompt_id: str, include_history: bool = False) -> Dict[str, Any]:
        """
        Export a prompt to a dictionary.

        Args:
            prompt_id: Prompt identifier
            include_history: Whether to include version history

        Returns:
            Export dictionary
        """
        pass

    def import_prompt(
        self,
        data: Dict[str, Any],
        overwrite: bool = False
    ) -> ManagedPrompt:
        """
        Import a prompt from a dictionary.

        Args:
            data: Import dictionary
            overwrite: Whether to overwrite if exists

        Returns:
            ManagedPrompt
        """
        pass


# Convenience function
def create_control_manager(
    storage_path: Optional[str] = None,
    auto_validate: bool = True
) -> PromptControlManager:
    """
    Create a prompt control manager.

    Args:
        storage_path: Path for file storage (None for in-memory)
        auto_validate: Whether to auto-validate prompts

    Returns:
        PromptControlManager instance
    """
    config = ControlConfig(
        storage_path=storage_path,
        auto_validate=auto_validate
    )
    return PromptControlManager(config)
