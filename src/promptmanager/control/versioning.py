"""Prompt versioning system."""

import hashlib
import json
from datetime import datetime
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional, Any
from enum import Enum
from pathlib import Path


class VersionStatus(Enum):
    """Status of a prompt version."""
    DRAFT = "draft"
    ACTIVE = "active"
    DEPRECATED = "deprecated"
    ARCHIVED = "archived"


@dataclass
class PromptVersion:
    """A single version of a prompt."""
    version_id: str
    prompt_id: str
    content: str
    version_number: int
    status: VersionStatus = VersionStatus.DRAFT
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    created_by: str = "system"
    description: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)
    parent_version: Optional[str] = None
    content_hash: str = ""

    def __post_init__(self):
        if not self.content_hash:
            self.content_hash = self._compute_hash()
        if not self.version_id:
            self.version_id = f"{self.prompt_id}_v{self.version_number}"

    def _compute_hash(self) -> str:
        """Compute content hash for change detection."""
        pass

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        pass

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PromptVersion":
        """Create from dictionary."""
        pass


@dataclass
class PromptHistory:
    """History of all versions for a prompt."""
    prompt_id: str
    name: str
    current_version: int = 0
    versions: List[PromptVersion] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    metadata: Dict[str, Any] = field(default_factory=dict)

    def get_version(self, version_number: int) -> Optional[PromptVersion]:
        """Get a specific version."""
        pass

    def get_active_version(self) -> Optional[PromptVersion]:
        """Get the currently active version."""
        pass

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        pass

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PromptHistory":
        """Create from dictionary."""
        pass


class VersioningBackend:
    """Abstract backend for version storage."""

    def save(self, history: PromptHistory) -> None:
        raise NotImplementedError

    def load(self, prompt_id: str) -> Optional[PromptHistory]:
        raise NotImplementedError

    def list_all(self) -> List[str]:
        raise NotImplementedError

    def delete(self, prompt_id: str) -> bool:
        raise NotImplementedError


class FileVersioningBackend(VersioningBackend):
    """File-based versioning backend."""

    def __init__(self, storage_dir: str):
        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(parents=True, exist_ok=True)

    def _get_path(self, prompt_id: str) -> Path:
        """Get file path for a prompt."""
        pass

    def save(self, history: PromptHistory) -> None:
        """Save prompt history to file."""
        pass

    def load(self, prompt_id: str) -> Optional[PromptHistory]:
        """Load prompt history from file."""
        pass

    def list_all(self) -> List[str]:
        """List all prompt IDs."""
        pass

    def delete(self, prompt_id: str) -> bool:
        """Delete a prompt and its history."""
        pass


class MemoryVersioningBackend(VersioningBackend):
    """In-memory versioning backend for testing."""

    def __init__(self):
        self._storage: Dict[str, PromptHistory] = {}

    def save(self, history: PromptHistory) -> None:
        pass

    def load(self, prompt_id: str) -> Optional[PromptHistory]:
        pass

    def list_all(self) -> List[str]:
        pass

    def delete(self, prompt_id: str) -> bool:
        pass


class PromptVersioning:
    """
    Prompt versioning manager.

    Handles version creation, retrieval, and management.
    """

    def __init__(self, backend: Optional[VersioningBackend] = None):
        """
        Initialize versioning manager.

        Args:
            backend: Storage backend (defaults to in-memory)
        """
        self.backend = backend or MemoryVersioningBackend()

    def create_prompt(
        self,
        prompt_id: str,
        name: str,
        content: str,
        description: str = "",
        created_by: str = "system",
        tags: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> PromptVersion:
        """
        Create a new prompt with initial version.

        Args:
            prompt_id: Unique prompt identifier
            name: Human-readable name
            content: Prompt content
            description: Version description
            created_by: Author identifier
            tags: Optional tags
            metadata: Optional metadata

        Returns:
            The created PromptVersion
        """
        pass

    def create_version(
        self,
        prompt_id: str,
        content: str,
        description: str = "",
        created_by: str = "system",
        auto_activate: bool = False,
        metadata: Optional[Dict[str, Any]] = None
    ) -> PromptVersion:
        """
        Create a new version of an existing prompt.

        Args:
            prompt_id: Prompt identifier
            content: New content
            description: Version description
            created_by: Author identifier
            auto_activate: Whether to automatically activate this version
            metadata: Optional metadata

        Returns:
            The created PromptVersion
        """
        pass

    def activate_version(self, prompt_id: str, version_number: int) -> PromptVersion:
        """
        Activate a specific version.

        Args:
            prompt_id: Prompt identifier
            version_number: Version to activate

        Returns:
            The activated version
        """
        pass

    def get_version(
        self,
        prompt_id: str,
        version_number: Optional[int] = None
    ) -> Optional[PromptVersion]:
        """
        Get a specific version or the active version.

        Args:
            prompt_id: Prompt identifier
            version_number: Specific version (None for active)

        Returns:
            The PromptVersion or None
        """
        pass

    def get_content(
        self,
        prompt_id: str,
        version_number: Optional[int] = None
    ) -> Optional[str]:
        """Get prompt content for a version."""
        pass

    def get_history(self, prompt_id: str) -> Optional[PromptHistory]:
        """Get full version history for a prompt."""
        pass

    def list_prompts(self) -> List[Dict[str, Any]]:
        """List all prompts with summary info."""
        pass

    def compare_versions(
        self,
        prompt_id: str,
        version_a: int,
        version_b: int
    ) -> Dict[str, Any]:
        """
        Compare two versions of a prompt.

        Args:
            prompt_id: Prompt identifier
            version_a: First version number
            version_b: Second version number

        Returns:
            Comparison result with diff info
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
