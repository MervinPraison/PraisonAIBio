"""BioModels.org REST API client (https://www.biomodels.org)."""

from __future__ import annotations

import os
import time
from typing import Any

DEFAULT_BASE_URL = "https://www.biomodels.org"
DEFAULT_USER_AGENT = "praisonai-bio/0.2.0 (+https://bio.praison.ai)"
_RETRYABLE_STATUSES = frozenset({429, 500, 502, 503, 504})


def get_base_url() -> str:
    return os.environ.get("BIOMODELS_BASE_URL", DEFAULT_BASE_URL).rstrip("/")


def _extract_files_list(files: Any) -> list[dict[str, Any]]:
    if isinstance(files, list):
        return [item for item in files if isinstance(item, dict)]
    if isinstance(files, dict):
        entries: list[dict[str, Any]] = []
        for key in ("main", "additional", "files", "entries"):
            val = files.get(key)
            if isinstance(val, list):
                entries.extend(item for item in val if isinstance(item, dict))
        return entries
    return []


class BioModelsClient:
    """Resilient REST client for BioModels.org."""

    def __init__(
        self,
        base_url: str | None = None,
        timeout: float = 30.0,
        max_retries: int = 2,
    ) -> None:
        self.base_url = (base_url or get_base_url()).rstrip("/")
        self.timeout = timeout
        self.max_retries = max(0, max_retries)

    def _request(
        self,
        url: str,
        params: dict[str, Any] | None = None,
        expect_json: bool = False,
    ) -> Any:
        import httpx

        last_exc: Exception | None = None
        headers = {"User-Agent": DEFAULT_USER_AGENT}
        if expect_json:
            headers["Accept"] = "application/json"

        for attempt in range(self.max_retries + 1):
            try:
                with httpx.Client(timeout=self.timeout, follow_redirects=True) as client:
                    response = client.get(url, params=params or {}, headers=headers)
                    status = getattr(response, "status_code", 200)
                    if isinstance(status, int) and status in _RETRYABLE_STATUSES:
                        if attempt < self.max_retries:
                            time.sleep(0.5 * (attempt + 1))
                            continue
                    response.raise_for_status()
                    content_type = (response.headers.get("content-type") or "").lower()
                    if "json" in content_type:
                        return response.json()
                    if expect_json:
                        try:
                            return response.json()
                        except Exception as json_exc:
                            raise ValueError(
                                f"Expected JSON from {url}, got {content_type or 'unknown'}"
                            ) from json_exc
                    return response.text
            except httpx.HTTPError as exc:
                last_exc = exc
                if attempt < self.max_retries:
                    time.sleep(0.5 * (attempt + 1))
                    continue
                raise
        if last_exc is not None:
            raise last_exc
        raise RuntimeError(f"Request to {url} failed without response")

    def _get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        url = f"{self.base_url}/{path.lstrip('/')}"
        expect_json = bool(params and params.get("format") == "json")
        return self._request(url, params=params, expect_json=expect_json)

    def _get_bytes(self, path: str, params: dict[str, Any] | None = None) -> bytes:
        import httpx

        url = f"{self.base_url}/{path.lstrip('/')}"
        headers = {"User-Agent": DEFAULT_USER_AGENT}
        last_exc: Exception | None = None
        for attempt in range(self.max_retries + 1):
            try:
                with httpx.Client(timeout=self.timeout, follow_redirects=True) as client:
                    response = client.get(url, params=params or {}, headers=headers)
                    status = getattr(response, "status_code", 200)
                    if isinstance(status, int) and status in _RETRYABLE_STATUSES:
                        if attempt < self.max_retries:
                            time.sleep(0.5 * (attempt + 1))
                            continue
                    response.raise_for_status()
                    return response.content
            except httpx.HTTPError as exc:
                last_exc = exc
                if attempt < self.max_retries:
                    time.sleep(0.5 * (attempt + 1))
                    continue
                raise
        if last_exc is not None:
            raise last_exc
        raise RuntimeError(f"Download from {url} failed")

    def search(
        self,
        query: str,
        offset: int = 0,
        num_results: int = 10,
        sort: str | None = None,
    ) -> dict[str, Any]:
        params: dict[str, Any] = {
            "query": query,
            "offset": offset,
            "numResults": num_results,
            "format": "json",
        }
        if sort:
            params["sort"] = sort
        return self._get("search", params)

    def get_model_info(self, model_id: str) -> dict[str, Any]:
        model_id = model_id.strip().upper()
        # BioModels canonical JSON endpoint is /{model_id}?format=json
        # (Note: /v1/model/{id} returns an HTML 200 page on biomodels.org.)
        return self._get(model_id, {"format": "json"})

    def search_v1(
        self,
        query: str,
        offset: int = 0,
        num_results: int = 10,
    ) -> dict[str, Any]:
        return self.search(query, offset=offset, num_results=num_results)

    def list_all_model_ids(self, offset: int = 0, num_results: int = 100) -> dict[str, Any]:
        return self.search("curationstatus:*", offset=offset, num_results=num_results)

    def path2models_representative(self, model_id: str) -> dict[str, Any]:
        model_id = model_id.strip().upper()
        return self._get(f"p2m/representative/{model_id}", {"format": "json"})

    def search_parameters(
        self,
        query: str,
        offset: int = 0,
        num_results: int = 10,
    ) -> dict[str, Any]:
        params = {
            "query": query,
            "offset": offset,
            "numResults": num_results,
            "format": "json",
        }
        return self._get("parameterSearch/search", params)

    def list_files(self, model_id: str) -> dict[str, Any]:
        model_id = model_id.strip().upper()
        return self._get(f"model/files/{model_id}", {"format": "json"})

    def download_sbml(self, model_id: str, filename: str | None = None) -> bytes:
        model_id = model_id.strip().upper()
        if not filename:
            files = self.list_files(model_id)
            candidates = _extract_files_list(files)
            for item in candidates:
                name = str(item.get("filename") or item.get("name") or "")
                lower = name.lower()
                if (lower.endswith(".xml") or lower.endswith(".sbml")) and not lower.endswith(
                    ".sedml.xml"
                ):
                    filename = name
                    break
            if not filename:
                filename = f"{model_id}_url.xml"
        return self._get_bytes(f"model/download/{model_id}", params={"filename": filename})

    def download_sedml(self, model_id: str, filename: str) -> bytes:
        return self.download_file(model_id, filename)

    def download_file(self, model_id: str, filename: str) -> bytes:
        """Download a named file from a BioModels entry."""
        model_id = model_id.strip().upper()
        return self._get_bytes(f"model/download/{model_id}", params={"filename": filename})

    def download_combine_archive(self, model_id: str) -> bytes:
        """Download the full COMBINE archive (all model files) as a zip bundle."""
        model_id = model_id.strip().upper()
        return self._get_bytes(f"model/download/{model_id}")

    def search_advanced(
        self,
        query: str,
        offset: int = 0,
        num_results: int = 10,
        sort: str | None = None,
        **extra: Any,
    ) -> dict[str, Any]:
        """Advanced search with optional sort and extra API parameters."""
        params: dict[str, Any] = {
            "query": query,
            "offset": offset,
            "numResults": num_results,
            "format": "json",
        }
        if sort:
            params["sort"] = sort
        params.update({k: v for k, v in extra.items() if v is not None})
        return self._get("search", params)

    @staticmethod
    def curated_filter(query: str, curated_only: bool = True) -> str:
        if not curated_only:
            return query
        token = 'curationstatus:"Manually curated"'
        if token.lower() in query.lower():
            return query
        return f"{query} AND {token}" if query else token
