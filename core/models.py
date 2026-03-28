"""Pydantic v2 data models for Light CC."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class ToolDef(BaseModel):
    """A tool definition in Claude API format."""

    name: str
    description: str
    input_schema: dict[str, Any]


class ToolResult(BaseModel):
    """Result from executing a tool."""

    tool_use_id: str
    content: str
    is_error: bool = False


class SkillDef(BaseModel):
    """A skill parsed from a markdown file."""

    name: str
    description: str = ""
    tools: list[str] = Field(default_factory=list)
    prompt: str = ""  # The markdown body — injected into system prompt

    def resolve_arguments(self, args: str) -> str:
        """Replace $ARGUMENTS in the prompt with the user's input."""
        return self.prompt.replace("$ARGUMENTS", args)


class CommandDef(BaseModel):
    """A slash command parsed from a markdown file (commands/*.md)."""

    name: str
    description: str = ""
    tools: list[str] = Field(default_factory=list)
    prompt: str = ""  # The markdown body — injected into system prompt

    def resolve_arguments(self, args: str) -> str:
        """Replace $ARGUMENTS in the prompt with the user's input."""
        return self.prompt.replace("$ARGUMENTS", args)


class UserProfile(BaseModel):
    """Per-user profile and paths."""

    user_id: str
    data_dir: str
