"""Simulation run comparison engine."""

from __future__ import annotations

from typing import Any

from praisonai_bio.eval.simulation_accuracy import compare_trajectories


def _extract_numeric_series(run: dict[str, Any]) -> dict[str, list[float]]:
    preview = run.get("result_preview", run)
    if not isinstance(preview, dict):
        return {}
    series: dict[str, list[float]] = {}
    for key, val in preview.items():
        if key.lower() == "time":
            continue
        if isinstance(val, list) and val:
            try:
                series[key] = [float(x) for x in val]
            except (TypeError, ValueError):
                continue
        elif isinstance(val, dict) and val:
            try:
                items = sorted(val.items(), key=lambda kv: float(kv[0]))
                series[key] = [float(v) for _, v in items]
            except (TypeError, ValueError):
                continue
    return series


def compare_simulation_runs(
    run_a: dict[str, Any],
    run_b: dict[str, Any],
    step: float = 1.0,
) -> dict[str, Any]:
    """Compare two simulation run payloads and return trajectory metrics."""
    series_a = _extract_numeric_series(run_a if isinstance(run_a, dict) else {})
    series_b = _extract_numeric_series(run_b if isinstance(run_b, dict) else {})
    metrics = compare_trajectories(series_a, series_b, step=step)
    return {
        "run_a_species": sorted(series_a.keys()),
        "run_b_species": sorted(series_b.keys()),
        "metrics": metrics,
        "status": "compared" if metrics else "no_shared_series",
    }
