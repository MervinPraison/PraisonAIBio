from praisonaiagents import tool

from praisonai_bio.adapters.basico_adapter import (
    load_model,
    run_timecourse,
    set_model_parameter,
    summarize_timecourse,
)
from praisonai_bio.tools._helpers import as_json, normalise_model_id


@tool
def parameter_scan(
    model_id: str,
    parameter: str,
    start: float,
    end: float,
    steps: int = 5,
    duration: float = 50.0,
    step: float = 1.0,
) -> str:
    """Scan a model parameter across a range and report simulation summary statistics per point."""
    try:
        if steps < 1:
            return as_json({"error": f"steps must be >= 1, got {steps}"})
        norm_id = normalise_model_id(model_id)
        model = load_model(model_id=norm_id)

        points: list[dict] = []
        step_size = (end - start) / max(steps - 1, 1) if steps > 1 else 0.0
        for i in range(steps):
            val = float(start + i * step_size)
            applied = set_model_parameter(model, parameter, val)
            result = run_timecourse(model, duration=duration, step=step)
            _, summary = summarize_timecourse(result, max_points=50)
            points.append(
                {
                    "parameter_value": round(val, 6),
                    "parameter_kind": applied.get("kind"),
                    "species_stats": summary.get("species_stats", {}),
                }
            )
        return as_json(
            {
                "model_id": norm_id,
                "parameter": parameter,
                "range": [start, end],
                "steps": steps,
                "duration": duration,
                "scan": points,
            }
        )
    except ImportError as exc:
        return as_json({"error": str(exc), "hint": "pip install praisonai-bio[simulation]"})
    except Exception as exc:
        return as_json({"error": str(exc)})
