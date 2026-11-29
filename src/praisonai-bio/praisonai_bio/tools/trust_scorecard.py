from praisonaiagents import tool

from praisonai_bio.tools._helpers import as_json, get_client, normalise_model_id


def _trust_grade(score: int) -> str:
    if score >= 85:
        return "A"
    if score >= 65:
        return "B"
    if score >= 40:
        return "C"
    return "D"


@tool
def trust_scorecard(model_id: str) -> str:
    """Score model trustworthiness from curation status, publication, and metadata."""
    try:
        client = get_client()
        norm_id = normalise_model_id(model_id)
        info = client.get_model_info(norm_id)
        score = 0
        reasons: list[str] = []
        pub_title = None
        curation_status = None

        if isinstance(info, dict):
            curation_raw = info.get("curationStatus", info.get("curationstatus", ""))
            curation_status = str(curation_raw) if curation_raw else None
            curation = str(curation_raw).lower()
            if "curated" in curation and "non-curated" not in curation:
                score += 40
                reasons.append("Manually curated on BioModels")

            pub = info.get("publication")
            has_pub = bool(pub or info.get("doi") or info.get("pubmedId"))
            if has_pub:
                score += 25
                reasons.append("Linked peer-reviewed publication")
                if isinstance(pub, dict):
                    pub_title = pub.get("title")

            has_authors = bool(
                info.get("authors")
                or (isinstance(pub, dict) and pub.get("authors"))
                or info.get("contributors")
            )
            if has_authors:
                score += 15
                reasons.append("Author / curator metadata present")

            if info.get("name"):
                score += 10
                reasons.append("Named model entry")

            if info.get("modellingApproach") or info.get("format"):
                score += 10
                reasons.append("Formal SBML / modelling approach metadata present")

        final_score = min(score, 100)
        return as_json(
            {
                "model_id": norm_id,
                "trust_score": final_score,
                "grade": _trust_grade(final_score),
                "curation_status": curation_status,
                "publication_title": pub_title,
                "reasons": reasons,
                "metadata": info,
            }
        )
    except Exception as exc:
        return as_json({"model_id": model_id, "error": str(exc)})
