from praisonaiagents import tool

from praisonai_bio.tools._helpers import (
    as_json,
    extract_file_entries,
    get_client,
    normalise_model_id,
)


@tool
def list_model_files(model_id: str) -> str:
    """List all files attached to a BioModels entry (SBML, SED-ML, figures, archives)."""
    try:
        client = get_client()
        model_id = normalise_model_id(model_id)
        files = client.list_files(model_id)
        entries = extract_file_entries(files)
        out = {"model_id": model_id, "files": entries, "count": len(entries)}
        if isinstance(files, dict):
            out["main"] = files.get("main", [])
            out["additional"] = files.get("additional", [])
        return as_json(out)
    except Exception as exc:
        return as_json({"error": str(exc)})
