"""Shared helpers for PraisonAIBio tools."""

from __future__ import annotations

import json
from typing import Any

from praisonai_bio.adapters.biomodels_api import BioModelsClient


def get_client() -> BioModelsClient:
    return BioModelsClient()


def as_json(data: Any) -> str:
    if isinstance(data, str):
        return data
    return json.dumps(data, indent=2, default=str)


def normalise_model_id(model_id: str) -> str:
    return model_id.strip().upper()


def extract_models(search_result: Any) -> list[dict[str, Any]]:
    if isinstance(search_result, list):
        return search_result
    if isinstance(search_result, dict):
        for key in ("models", "results", "entries", "data"):
            if key in search_result and isinstance(search_result[key], list):
                return search_result[key]
    return []


def extract_file_entries(files_response: Any) -> list[dict[str, Any]]:
    """Normalise BioModels /model/files/{id} payloads into a flat list of file dicts.

    Live BioModels.org returns ``{"main": [...], "additional": [...]}`` while
    older stubs and unit-test mocks may return a list or ``{"files": [...]}``.
    Main files are placed first so callers selecting the primary SBML file pick
    them deterministically.
    """
    if isinstance(files_response, list):
        return [item for item in files_response if isinstance(item, dict)]
    if isinstance(files_response, dict):
        combined: list[dict[str, Any]] = []
        for key in ("main", "additional", "files", "entries"):
            val = files_response.get(key)
            if isinstance(val, list):
                combined.extend(item for item in val if isinstance(item, dict))
        return combined
    return []


def file_entry_name(item: dict[str, Any]) -> str:
    """Return the filename from a BioModels file entry dict."""
    return str(item.get("filename") or item.get("name") or "")
