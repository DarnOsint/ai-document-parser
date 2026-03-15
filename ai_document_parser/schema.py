"""Document schema definitions and validation."""

from __future__ import annotations

import json
from typing import Any

from pydantic import BaseModel, Field


class FieldDefinition(BaseModel):
    """Definition of a single extractable field."""

    name: str
    field_type: str = "string"
    required: bool = False
    description: str = ""


class DocumentSchema:
    """Defines and validates the schema for extracted document fields.

    Attributes:
        fields: List of field definitions for the schema.
    """

    def __init__(self) -> None:
        self._fields: list[FieldDefinition] = []
        self._confidence_scores: dict[str, float] = {}

    def define_fields(self, fields: list[dict[str, Any]]) -> None:
        """Define the fields that should be extracted from a document.

        Args:
            fields: A list of dicts, each with keys 'name', and optionally
                    'field_type', 'required', and 'description'.
        """
        self._fields = [FieldDefinition(**f) for f in fields]

    def validate(self, data: dict[str, Any]) -> dict[str, list[str]]:
        """Validate extracted data against the defined schema.

        Args:
            data: Dictionary of extracted field values.

        Returns:
            A dict with 'errors' (list of validation error messages) and
            'warnings' (list of warning messages).
        """
        errors: list[str] = []
        warnings: list[str] = []

        for field_def in self._fields:
            value = data.get(field_def.name)
            if field_def.required and (value is None or value == ""):
                errors.append(f"Required field '{field_def.name}' is missing or empty.")
            elif value is None:
                warnings.append(f"Optional field '{field_def.name}' was not extracted.")

        return {"errors": errors, "warnings": warnings}

    def get_confidence(self, field_name: str) -> float:
        """Return the confidence score for a specific field.

        Args:
            field_name: The name of the field.

        Returns:
            Confidence as a float between 0.0 and 1.0.
        """
        return self._confidence_scores.get(field_name, 0.0)

    def set_confidence(self, field_name: str, score: float) -> None:
        """Set the confidence score for a specific field.

        Args:
            field_name: The name of the field.
            score: Confidence value between 0.0 and 1.0.
        """
        self._confidence_scores[field_name] = max(0.0, min(1.0, score))

    def to_json(self) -> str:
        """Serialize the schema definition to a JSON string.

        Returns:
            JSON string representing all defined fields.
        """
        return json.dumps(
            [f.model_dump() for f in self._fields],
            indent=2,
        )

    @property
    def field_names(self) -> list[str]:
        """Return a list of all defined field names."""
        return [f.name for f in self._fields]
