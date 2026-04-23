"""Jinja2-based template engine for prompt generation."""

import os
from pathlib import Path
from typing import Dict, Any, List, Optional, Callable
from dataclasses import dataclass, field

from jinja2 import Environment, FileSystemLoader, BaseLoader, TemplateNotFound, select_autoescape


@dataclass
class TemplateMetadata:
    """Metadata for a prompt template."""
    name: str
    description: str
    required_variables: List[str]
    optional_variables: List[str] = field(default_factory=list)
    recommended_for: List[str] = field(default_factory=list)  # Task types
    example_usage: Optional[str] = None


class DictLoader(BaseLoader):
    """Jinja2 loader that loads templates from a dictionary."""

    def __init__(self, templates: Dict[str, str]):
        self.templates = templates

    def get_source(self, environment: Environment, template: str):
        pass


class TemplateEngine:
    """
    Jinja2-based template engine for generating prompts.

    Provides a flexible templating system with custom filters,
    built-in templates, and support for user-defined templates.
    """

    BUILTIN_DIR = Path(__file__).parent / "builtin"

    def __init__(
        self,
        template_dirs: Optional[List[str]] = None,
        custom_templates: Optional[Dict[str, str]] = None,
        autoescape: bool = False
    ):
        """
        Initialize the template engine.

        Args:
            template_dirs: Additional directories to search for templates
            custom_templates: Dictionary of template_name -> template_content
            autoescape: Whether to auto-escape HTML (usually False for prompts)
        """
        self.template_dirs = template_dirs or []
        self.custom_templates = custom_templates or {}
        self.template_metadata: Dict[str, TemplateMetadata] = {}

        # Build loader chain
        loaders = []

        # Add custom templates loader
        if self.custom_templates:
            loaders.append(DictLoader(self.custom_templates))

        # Add custom directories
        for dir_path in self.template_dirs:
            if os.path.isdir(dir_path):
                loaders.append(FileSystemLoader(dir_path))

        # Add built-in templates
        if self.BUILTIN_DIR.exists():
            loaders.append(FileSystemLoader(str(self.BUILTIN_DIR)))

        # Create environment with choice loader
        from jinja2 import ChoiceLoader
        self.env = Environment(
            loader=ChoiceLoader(loaders) if loaders else None,
            autoescape=select_autoescape() if autoescape else False,
            trim_blocks=True,
            lstrip_blocks=True,
        )

        # Register custom filters
        self._register_filters()

        # Register built-in template metadata
        self._register_builtin_metadata()

    def _register_filters(self) -> None:
        """Register custom Jinja2 filters."""
        pass

    def _register_builtin_metadata(self) -> None:
        """Register metadata for built-in templates."""
        pass

    def render(
        self,
        template_name: str,
        variables: Optional[Dict[str, Any]] = None,
        **kwargs
    ) -> str:
        """
        Render a template with the given variables.

        Args:
            template_name: Name of the template file or registered template
            variables: Dictionary of template variables
            **kwargs: Additional variables as keyword arguments

        Returns:
            Rendered prompt string
        """
        # Merge variables
        all_vars = {**(variables or {}), **kwargs}

        try:
            template = self.env.get_template(template_name)
            return template.render(**all_vars).strip()
        except TemplateNotFound:
            raise ValueError(f"Template '{template_name}' not found")

    def render_string(self, template_string: str, variables: Optional[Dict[str, Any]] = None, **kwargs) -> str:
        """
        Render a template from a string.

        Args:
            template_string: The template content as a string
            variables: Dictionary of template variables
            **kwargs: Additional variables as keyword arguments

        Returns:
            Rendered prompt string
        """
        pass

    def add_template(self, name: str, content: str, metadata: Optional[TemplateMetadata] = None) -> None:
        """
        Add a custom template.

        Args:
            name: Template name (used for retrieval)
            content: Template content (Jinja2 syntax)
            metadata: Optional metadata about the template
        """
        pass

    def add_filter(self, name: str, func: Callable) -> None:
        """
        Add a custom filter function.

        Args:
            name: Filter name to use in templates
            func: Filter function
        """
        pass

    def list_templates(self) -> List[Dict[str, Any]]:
        """
        List all available templates with metadata.

        Returns:
            List of template information dictionaries
        """
        templates = []

        # Get built-in templates
        if self.BUILTIN_DIR.exists():
            for f in self.BUILTIN_DIR.glob("*.j2"):
                name = f.name
                meta = self.template_metadata.get(name)
                templates.append({
                    "name": name,
                    "type": "builtin",
                    "description": meta.description if meta else "",
                    "required_variables": meta.required_variables if meta else [],
                    "optional_variables": meta.optional_variables if meta else [],
                })

        # Get custom templates
        for name in self.custom_templates:
            meta = self.template_metadata.get(name)
            templates.append({
                "name": name,
                "type": "custom",
                "description": meta.description if meta else "",
                "required_variables": meta.required_variables if meta else [],
                "optional_variables": meta.optional_variables if meta else [],
            })

        return templates

    def get_template_info(self, template_name: str) -> Optional[Dict[str, Any]]:
        """Get detailed information about a specific template."""
        pass

    def validate_variables(self, template_name: str, variables: Dict[str, Any]) -> List[str]:
        """
        Validate that all required variables are provided.

        Args:
            template_name: Template to validate against
            variables: Variables to check

        Returns:
            List of missing required variable names
        """
        pass
