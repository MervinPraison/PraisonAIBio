from praisonaiagents import tool

from praisonai_bio.tools._helpers import as_json, normalise_model_id


@tool
def simulate_perturbation(
    model_id: str,
    parameter: str,
    value: float,
    duration: float = 100.0,
    step: float = 0.5,
) -> str:
    """Run a simulation with a single parameter or species override (perturbation scenario)."""
    try:
        from praisonai_bio.adapters.basico_adapter import (
            load_model,
            run_timecourse,
            set_model_parameter,
            summarize_timecourse,
        )

        norm_id = normalise_model_id(model_id)
        model = load_model(model_id=norm_id)
        try:
            applied = set_model_parameter(model, parameter, value)
        except Exception as exc:
            return as_json(
                {
                    "model_id": norm_id,
                    "parameter": parameter,
                    "value": value,
                    "error": f"Failed to set parameter {parameter}={value}: {exc}",
                    "hint": "Check parameter name against SBML global or reaction parameters",
                }
            )
        result = run_timecourse(model, duration=duration, step=step)
        if hasattr(result, "columns"):
            preview, summary = summarize_timecourse(result, max_points=100)
        elif hasattr(result, "head"):
            preview, summary = result.head(10).to_dict(), {}
        else:
            preview, summary = str(result), {}
        return as_json(
            {
                "model_id": norm_id,
                "parameter": applied.get("parameter", parameter),
                "parameter_kind": applied.get("kind"),
                "value": value,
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
