"""Lazy BASICO/COPASI adapter for SBML simulation."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path
from typing import Any

MAX_STEP_NUMBER = 100_000


def check_basico_available() -> tuple[bool, str]:
    try:
        import basico  # noqa: F401

        return True, ""
    except ImportError:
        return False, "Install simulation support: pip install praisonai-bio[simulation]"


def load_model(model_id: str | None = None, sbml_path: str | None = None) -> Any:
    ok, msg = check_basico_available()
    if not ok:
        raise ImportError(msg)
    from basico import load_model as basico_load

    if sbml_path:
        return basico_load(Path(sbml_path))
    if model_id:
        from praisonai_bio.tools._helpers import get_client, normalise_model_id

        client = get_client()
        sbml_bytes = client.download_sbml(normalise_model_id(model_id))
        path = write_temp_sbml(sbml_bytes)
        try:
            return basico_load(Path(path))
        finally:
            try:
                if os.path.exists(path):
                    os.unlink(path)
            except OSError:
                pass
    raise ValueError("Provide model_id or sbml_path")


def list_model_parameters(model: Any) -> dict[str, list[str]]:
    """Return available reaction parameters, global parameters, and species names."""
    ok, msg = check_basico_available()
    if not ok:
        raise ImportError(msg)
    from basico import get_parameters, get_reaction_parameters, get_species

    def _names(df: Any) -> list[str]:
        if df is None or not hasattr(df, "index"):
            return []
        return [str(x) for x in df.index.tolist()]

    return {
        "reaction_parameters": _names(get_reaction_parameters(model=model)),
        "global_parameters": _names(get_parameters(model=model)),
        "species": _names(get_species(model=model)),
    }


def set_model_parameter(model: Any, parameter: str, value: float) -> dict[str, Any]:
    """Set a reaction parameter, global parameter, or species initial concentration."""
    ok, msg = check_basico_available()
    if not ok:
        raise ImportError(msg)
    from basico import set_parameters, set_reaction_parameters, set_species

    available = list_model_parameters(model)
    rx_params = available["reaction_parameters"]
    gl_params = available["global_parameters"]
    species = available["species"]

    if parameter in rx_params:
        set_reaction_parameters(name=parameter, value=float(value), model=model)
        return {"parameter": parameter, "value": float(value), "kind": "reaction_parameter"}

    if parameter in gl_params:
        set_parameters(name=parameter, initial_value=float(value), model=model)
        return {"parameter": parameter, "value": float(value), "kind": "global_parameter"}

    if parameter in species:
        set_species(name=parameter, initial_concentration=float(value), model=model)
        return {"parameter": parameter, "value": float(value), "kind": "species"}

    # Fallback: match suffix for reaction parameters such as "(v1).k1" when user passes "k1"
    suffix_matches = [p for p in rx_params if p.endswith(f".{parameter}")]
    if len(suffix_matches) == 1:
        matched = suffix_matches[0]
        set_reaction_parameters(name=matched, value=float(value), model=model)
        return {
            "parameter": matched,
            "requested": parameter,
            "value": float(value),
            "kind": "reaction_parameter",
        }

    sample_gl = gl_params[:8]
    sample_rx = rx_params[:8]
    sample_sp = species[:8]
    raise ValueError(
        f"Parameter '{parameter}' not found in model. "
        f"Global parameters: {sample_gl}; "
        f"Reaction parameters: {sample_rx}; "
        f"Species: {sample_sp}"
    )


def run_timecourse(
    model: Any,
    duration: float = 100.0,
    step: float = 0.1,
    use_reactions: bool = False,
) -> Any:
    ok, msg = check_basico_available()
    if not ok:
        raise ImportError(msg)
    if duration <= 0:
        raise ValueError(f"duration must be positive, got {duration}")
    if step <= 0:
        raise ValueError(f"step must be positive, got {step}")
    from basico import run_time_course

    step_number = min(max(int(round(duration / step)), 1), MAX_STEP_NUMBER)
    return run_time_course(model=model, duration=duration, step_number=step_number)


def summarize_timecourse(
    result: Any, max_points: int = 100
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Build a compact preview dict (for plotting/comparing) and summary statistics."""
    if not hasattr(result, "columns") or not hasattr(result, "__len__"):
        return {"raw": str(result)}, {}

    n_rows = len(result)
    if n_rows == 0:
        return {}, {"rows": 0, "columns": list(result.columns)}

    # Evenly downsample long trajectories so tool JSON stays compact for LLMs & UI
    if n_rows > max_points:
        stride = max(n_rows // max_points, 1)
        sampled = result.iloc[::stride]
        if sampled.index[-1] != result.index[-1]:
            sampled = result.iloc[list(range(0, n_rows, stride)) + [n_rows - 1]]
    else:
        sampled = result

    times = [float(t) for t in sampled.index.tolist()]
    preview: dict[str, Any] = {"Time": times}
    species_stats: dict[str, dict[str, float]] = {}

    for col in result.columns:
        col_name = str(col)
        series = result[col]
        preview[col_name] = [round(float(v), 6) for v in sampled[col].tolist()]
        try:
            vals = [float(v) for v in series.tolist()]
            peak_idx = max(range(len(vals)), key=lambda i: vals[i])
            peak_t = float(result.index[peak_idx])
            species_stats[col_name] = {
                "start": round(vals[0], 6),
                "end": round(vals[-1], 6),
                "min": round(min(vals), 6),
                "max": round(max(vals), 6),
                "peak_time": round(peak_t, 6),
            }
        except (TypeError, ValueError):
            continue

    summary = {
        "rows": n_rows,
        "sampled_rows": len(times),
        "columns": [str(c) for c in result.columns],
        "species_stats": species_stats,
    }
    return preview, summary


def run_steady_state(model: Any) -> dict[str, Any]:
    ok, msg = check_basico_available()
    if not ok:
        raise ImportError(msg)
    from basico import get_species, run_steadystate

    status = run_steadystate(model=model)
    out: dict[str, Any] = {"steady_state_status": status, "ok": status == 1}
    try:
        sp = get_species(model=model)
        if sp is not None and hasattr(sp, "iterrows"):
            concentrations: dict[str, float] = {}
            for name, row in sp.iterrows():
                conc = row.get("concentration") if hasattr(row, "get") else None
                if conc is not None:
                    concentrations[str(name)] = round(float(conc), 6)
            if concentrations:
                out["concentrations"] = concentrations
    except Exception:
        pass
    return out


def save_sbml(model: Any, path: str) -> str:
    ok, msg = check_basico_available()
    if not ok:
        raise ImportError(msg)
    from basico import save_model

    Path(path).parent.mkdir(parents=True, exist_ok=True)
    save_model(model, path)
    return path


def write_temp_sbml(content: bytes) -> str:
    fd, path = tempfile.mkstemp(suffix=".xml")
    with open(fd, "wb") as f:
        f.write(content)
    return path
