from praisonaiagents import tool

from praisonai_bio.tools._helpers import as_json, get_client, normalise_model_id


def _extract_model_level_annotations(info: dict) -> dict:
    """Parse structured BioModels modelLevelAnnotations and Identifiers.org URIs."""
    out: dict = {"terms": [], "identifiers": [], "resources": []}
    annotations = info.get("modelLevelAnnotations") or info.get("modelLevelAnnotation") or []
    if isinstance(annotations, dict):
        annotations = [annotations]
    for block in annotations if isinstance(annotations, list) else []:
        if not isinstance(block, dict):
            continue
        if "qualifier" in block:
            out["terms"].append(
                {
                    "qualifier": block.get("qualifier"),
                    "name": block.get("name"),
                    "accession": block.get("accession"),
                    "resource": block.get("resource"),
                }
            )
        for key in ("is", "isDescribedBy", "hasTaxon", "isDerivedFrom", "occursIn"):
            if key in block:
                out["terms"].append({key: block[key]})
        for uri_key in ("identifier", "uri", "resource"):
            val = block.get(uri_key)
            if isinstance(val, str):
                if "identifiers.org" in val:
                    if val not in out["identifiers"]:
                        out["identifiers"].append(val)
                elif uri_key != "resource" or val.startswith("http"):
                    if val not in out["resources"]:
                        out["resources"].append(val)
    for key in ("is", "isDescribedBy", "hasTaxon", "isDerivedFrom"):
        if key in info:
            out["terms"].append({key: info[key]})
    return out


@tool
def get_annotation(model_id: str, enrich_ols: bool = False) -> str:
    """Retrieve structured MIRIAM / modelLevelAnnotations for a BioModels model."""
    try:
        client = get_client()
        model_id = normalise_model_id(model_id)
        info = client.get_model_info(model_id)
        structured = _extract_model_level_annotations(info) if isinstance(info, dict) else {}
        result = {
            "model_id": model_id,
            "modelLevelAnnotations": structured,
            "curationStatus": info.get("curationStatus") if isinstance(info, dict) else None,
            "name": info.get("name") if isinstance(info, dict) else None,
        }
        if enrich_ols:
            try:
                from praisonai_bio.adapters.ols_adapter import enrich_terms

                result["ols_enrichment"] = enrich_terms(structured.get("identifiers", []))
            except ImportError:
                result["ols_enrichment"] = {"note": "OLS adapter unavailable"}
        return as_json(result)
    except Exception as exc:
        return as_json({"model_id": model_id, "error": str(exc)})
