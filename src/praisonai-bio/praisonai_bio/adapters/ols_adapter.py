"""EBI OLS4 ontology enrichment adapter with offline fallback."""

from __future__ import annotations

from typing import Any

OLS4_SEARCH_URL = "https://www.ebi.ac.uk/ols4/api/search"


def _extract_term_id(uri: str) -> str:
    """Extract a short identifier token from an Identifiers.org or ontology URI."""
    cleaned = uri.rstrip("/")
    if "/" in cleaned:
        return cleaned.rsplit("/", 1)[-1]
    return cleaned


def enrich_terms(identifiers: list[str], timeout: float = 5.0) -> list[dict[str, Any]]:
    """Enrich Identifiers.org URIs using the EBI OLS4 API, falling back gracefully offline."""
    import httpx

    enriched: list[dict[str, Any]] = []
    for uri in identifiers:
        token = _extract_term_id(uri)
        try:
            with httpx.Client(timeout=timeout, follow_redirects=True) as client:
                resp = client.get(
                    OLS4_SEARCH_URL,
                    params={"q": token, "rows": 1, "exact": "true"},
                )
                resp.raise_for_status()
                docs = resp.json().get("response", {}).get("docs", [])
                if docs:
                    doc = docs[0]
                    enriched.append(
                        {
                            "uri": uri,
                            "term_id": token,
                            "label": doc.get("label"),
                            "ontology": doc.get("ontology_name"),
                            "description": (doc.get("description") or [None])[0],
                            "enriched": True,
                            "source": "ebi_ols4",
                        }
                    )
                    continue
        except Exception:
            pass
        enriched.append(
            {
                "uri": uri,
                "term_id": token,
                "label": None,
                "enriched": False,
                "source": "fallback",
            }
        )
    return enriched
