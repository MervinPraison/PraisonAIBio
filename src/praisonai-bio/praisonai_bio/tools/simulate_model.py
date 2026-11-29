from praisonaiagents import tool

from praisonai_bio.adapters.basico_adapter import (
    load_model,
    run_timecourse,
    summarize_timecourse,
)
from praisonai_bio.tools._helpers import as_json, normalise_model_id


@tool
def simulate_model(
    model_id: str | None = None,
    sbml_path: str | None = None,
    duration: float = 100.0,
    step: float = 0.1,
) -> str:
    """Run a time-course simulation on a BioModels SBML model."""
    try:
        norm_id = normalise_model_id(model_id) if model_id else None
        model = load_model(model_id=norm_id, sbml_path=sbml_path)
        result = run_timecourse(model, duration=duration, step=step)
        if hasattr(result, "columns"):
            preview, summary = summarize_timecourse(result, max_points=100)
        elif hasattr(result, "to_dict"):
            preview, summary = result.to_dict(), {}
        else:
            preview, summary = str(result), {}
        return as_json(
            {
                "model_id": norm_id or model_id,
                "duration": duration,
                "step": step,
                "summary": summary,
                "result_preview": preview,
            }
        )
    except ImportError as exc:
        return as_json({"error": str(exc), "hint": "pip install praisonai-bio[simulation]"})
    except Exception as exc:
        return as_json({"error": str(exc)})
