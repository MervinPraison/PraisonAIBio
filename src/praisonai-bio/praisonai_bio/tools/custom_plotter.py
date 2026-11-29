import json
from pathlib import Path

from praisonaiagents import tool

from praisonai_bio.tools._helpers import as_json


@tool
def custom_plotter(
    data_json: str,
    x_column: str,
    y_column: str,
    title: str = "Simulation plot",
    output_path: str = "plot.png",
) -> str:
    """Create a line plot from simulation data (JSON or CSV-like dict)."""
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return as_json({"error": "Install plot support: pip install praisonai-bio[plot]"})
    try:
        data = json.loads(data_json) if isinstance(data_json, str) else data_json
        if isinstance(data, dict) and "result_preview" in data:
            data = data["result_preview"]
        if not isinstance(data, dict) or not data:
            return as_json({"error": "No plottable data found"})

        y_raw = data.get(y_column)
        if y_raw is None:
            non_time = [k for k in data if k.lower() != "time"]
            y_raw = data[non_time[0]] if non_time else next(iter(data.values()))

        if isinstance(y_raw, dict):
            ordered = sorted(y_raw.items(), key=lambda kv: float(kv[0]))
            x = [float(k) for k, _ in ordered]
            y = [float(v) for _, v in ordered]
        else:
            y = [float(v) for v in list(y_raw)]
            x_raw = data.get(x_column)
            if x_raw is not None and not isinstance(x_raw, dict):
                x = [float(v) for v in list(x_raw)][: len(y)]
            else:
                x = list(range(len(y)))

        out = Path(output_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.plot(x, y, linewidth=2)
        ax.set_title(title)
        ax.set_xlabel(x_column)
        ax.set_ylabel(y_column)
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(out, dpi=150)
        plt.close(fig)
        return as_json({"saved": str(out), "title": title, "points": len(y)})
    except Exception as exc:
        return as_json({"error": str(exc)})
