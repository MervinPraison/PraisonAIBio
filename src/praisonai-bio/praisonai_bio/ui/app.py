"""PraisonAIBio Studio — interactive PraisonAIUI workbench for BioModels.org.

Launch with:
    aiui run apps/bio_studio/app.py
"""

from __future__ import annotations

import json
import os
import re
from typing import Any

import praisonaiui as aiui

import praisonai_bio as bio
from praisonai_bio.adapters.basico_adapter import check_basico_available
from praisonai_bio.adapters.sbml_adapter import parse_structure, to_graph
from praisonai_bio.orchestrator.routing_table import route_input
from praisonai_bio.tools._helpers import get_client, normalise_model_id

aiui.set_style("app")
aiui.only_my_pages("chat")
aiui.set_branding(title="PraisonAIBio Studio", logo="🧬")

_MODEL_ID_RE = re.compile(r"(?:BIOMD|MODEL)\d+", re.IGNORECASE)

_FEATURED_MODELS = [
    ["BIOMD0000000206", "Wolf2000_Glycolytic_Oscillations", "Yeast glycolysis", "Curated"],
    ["BIOMD0000000012", "Elowitz2000 - Repressilator", "Synthetic genetic oscillator", "Curated"],
    ["BIOMD0000000010", "Kholodenko2000 - MAPK cascade", "MAPK ultrasensitivity", "Curated"],
    ["BIOMD0000000064", "Teusink2000_Glycolysis", "Yeast glycolysis kinetics", "Curated"],
]


def _bool_param(val: Any, default: bool = True) -> bool:
    if val is None or val == "":
        return default
    if isinstance(val, bool):
        return val
    return str(val).strip().lower() in {"1", "true", "yes", "on"}


def _safe_float(val: Any, default: float) -> float:
    try:
        return float(val)
    except (TypeError, ValueError):
        return default


def _safe_int(val: Any, default: int) -> int:
    try:
        return int(val)
    except (TypeError, ValueError):
        return default


def _preview_to_chart_rows(
    preview: dict[str, Any], max_series: int = 5
) -> tuple[list[dict[str, Any]], list[str]]:
    """Convert simulate_model result_preview dict into row-oriented Recharts records."""
    if not isinstance(preview, dict) or not preview:
        return [], []
    times = preview.get("Time")
    species_keys = [
        k for k, v in preview.items() if k != "Time" and isinstance(v, list) and len(v) > 0
    ][:max_series]
    if not species_keys:
        return [], []
    n = len(preview[species_keys[0]])
    if not isinstance(times, list) or len(times) < n:
        times = list(range(n))
    rows: list[dict[str, Any]] = []
    for idx in range(n):
        row: dict[str, Any] = {"Time": round(float(times[idx]), 4)}
        for sp in species_keys:
            vals = preview[sp]
            if idx < len(vals):
                row[sp] = round(float(vals[idx]), 6)
        rows.append(row)
    return rows, species_keys


def _graph_to_mermaid(graph: dict[str, Any], max_edges: int = 24) -> str:
    """Build a compact Mermaid flowchart from an SBML graph dict."""
    edges = graph.get("edges", [])[:max_edges]
    if not edges:
        return "flowchart LR\n  Empty[No reactions found]"
    nodes_by_id = {n["id"]: n for n in graph.get("nodes", []) if isinstance(n, dict)}
    lines = ["flowchart LR"]
    seen_nodes: set[str] = set()

    def _safe_id(raw: str) -> str:
        return re.sub(r"[^A-Za-z0-9_]", "_", raw) or "n"

    for edge in edges:
        src = str(edge.get("source", ""))
        dst = str(edge.get("target", ""))
        if not src or not dst:
            continue
        s_id, d_id = _safe_id(src), _safe_id(dst)
        for orig, nid in ((src, s_id), (dst, d_id)):
            if nid not in seen_nodes:
                node = nodes_by_id.get(orig, {})
                label = str(node.get("label") or orig).replace('"', "'")[:28]
                if node.get("type") == "reaction":
                    lines.append(f'  {nid}["{label}"]')
                else:
                    lines.append(f'  {nid}(["{label}"])')
                seen_nodes.add(nid)
        lines.append(f"  {s_id} --> {d_id}")
    return "\n".join(lines)


@aiui.page(
    "explorer",
    title="Explorer",
    icon="🔍",
    group="BioModels Studio",
    description="Search and discover curated systems biology models on BioModels.org",
    order=1,
)
async def explorer_page(params: dict[str, Any] | None = None) -> dict[str, Any]:
    params = params or {}
    query = str(params.get("q", "glycolysis")).strip() or "glycolysis"
    curated_only = _bool_param(params.get("curated"), default=True)
    limit = max(1, min(_safe_int(params.get("limit"), 10), 25))

    raw = json.loads(
        bio.search_models.run(query=query, num_results=limit, curated_only=curated_only)
    )
    error = raw.get("error") if isinstance(raw, dict) else None
    models = raw.get("models", []) if isinstance(raw, dict) else []

    rows = []
    for m in models:
        if not isinstance(m, dict):
            continue
        mid = str(m.get("id") or "")
        rows.append(
            [
                mid,
                str(m.get("name") or "—")[:65],
                str(m.get("format") or "SBML"),
                str(m.get("curationStatus") or ("Curated" if curated_only else "—")),
                f"https://www.biomodels.org/{mid}" if mid else "—",
            ]
        )

    blocks: list[dict[str, Any]] = [
        aiui.header("BioModels Explorer", level=2),
        aiui.markdown_text(
            "Search curated systems-biology models on **BioModels.org** without writing code. "
            "Copy any Model ID into **Model Inspector** or **Simulate & Perturb**."
        ),
        aiui.form(
            "explorer",
            method="get",
            submit_label="Search BioModels",
            children=[
                aiui.columns(
                    [
                        aiui.text_input(
                            "Pathway, gene, or keyword",
                            name="q",
                            value=query,
                            placeholder="e.g. glycolysis, MAPK, p53, insulin",
                        ),
                        aiui.select_input(
                            "Results",
                            name="limit",
                            options=["5", "10", "15", "25"],
                            value=str(limit),
                        ),
                        aiui.switch_input(
                            "Manually curated only",
                            name="curated",
                            checked=curated_only,
                        ),
                    ]
                )
            ],
        ),
    ]

    if error:
        blocks.append(aiui.alert(f"BioModels search error: {error}", variant="warning"))
    else:
        blocks.append(
            aiui.columns(
                [
                    aiui.metric("Matching models", value=len(rows)),
                    aiui.metric("Query", value=query),
                    aiui.metric("Filter", value="Curated only" if curated_only else "All models"),
                ]
            )
        )
        blocks.append(
            aiui.table(
                headers=["Model ID", "Name", "Format", "Status", "BioModels URL"],
                rows=rows,
                searchable=True,
                caption="Live search results from BioModels.org",
            )
        )

    blocks.append(aiui.divider("Featured starter models"))
    blocks.append(
        aiui.table(
            headers=["Model ID", "Model name", "Pathway", "Curation"],
            rows=_FEATURED_MODELS,
            caption="Reliable curated benchmarks — great first models to inspect or simulate",
        )
    )
    return aiui.layout(blocks)


@aiui.page(
    "inspector",
    title="Model Inspector",
    icon="🧬",
    group="BioModels Studio",
    description="Inspect trust scorecard, SBML species/reactions, annotations, and pathway graph",
    order=2,
)
async def inspector_page(params: dict[str, Any] | None = None) -> dict[str, Any]:
    params = params or {}
    model_id = normalise_model_id(
        str(params.get("model_id", "BIOMD0000000206")) or "BIOMD0000000206"
    )

    blocks: list[dict[str, Any]] = [
        aiui.header("Model Inspector & Trust Scorecard", level=2),
        aiui.form(
            "inspector",
            method="get",
            submit_label="Inspect model",
            children=[
                aiui.text_input(
                    "BioModels ID",
                    name="model_id",
                    value=model_id,
                    placeholder="BIOMD0000000206",
                )
            ],
        ),
    ]

    trust = json.loads(bio.trust_scorecard.run(model_id=model_id))
    if trust.get("error"):
        blocks.append(
            aiui.alert(f"Could not inspect {model_id}: {trust['error']}", variant="error")
        )
        return aiui.layout(blocks)

    info = trust.get("metadata") if isinstance(trust.get("metadata"), dict) else {}
    pub = info.get("publication") if isinstance(info.get("publication"), dict) else {}

    structure: dict[str, Any] = {}
    graph_md = ""
    try:
        sbml_bytes = get_client().download_sbml(model_id)
        structure = parse_structure(sbml_bytes)
        graph_md = _graph_to_mermaid(to_graph(structure))
    except Exception as exc:
        blocks.append(aiui.alert(f"SBML structure unavailable: {exc}", variant="warning"))

    counts = structure.get("counts", {})
    blocks.append(
        aiui.columns(
            [
                aiui.metric(
                    "Trust score",
                    value=f"{trust.get('trust_score', 0)}/100",
                    delta=f"Grade {trust.get('grade', '—')}",
                ),
                aiui.metric("Curation", value=trust.get("curation_status") or "Unknown"),
                aiui.metric("Species", value=counts.get("species", "—")),
                aiui.metric("Reactions", value=counts.get("reactions", "—")),
            ]
        )
    )

    reasons_md = "\n".join(f"- {r}" for r in trust.get("reasons", [])) or "- No trust signals found"
    overview_md = (
        f"### {info.get('name', model_id)}\n\n"
        f"- **Model ID:** `{model_id}` ([View on BioModels](https://www.biomodels.org/{model_id}))\n"
        f"- **Publication:** {pub.get('title') or 'Not listed'}\n"
        f"- **Journal:** {pub.get('journal') or '—'}\n"
        f"- **Approach:** {(info.get('modellingApproach') or {}).get('name', '—')}\n\n"
        f"#### Trust signals\n{reasons_md}"
    )

    species_rows = [
        [sp.get("id") or "—", sp.get("name") or "—", sp.get("compartment") or "—"]
        for sp in structure.get("species", [])[:50]
    ]
    reaction_rows = [
        [
            rx.get("id") or "—",
            rx.get("name") or "—",
            ", ".join(r for r in (rx.get("reactants") or []) if r) or "—",
            ", ".join(p for p in (rx.get("products") or []) if p) or "—",
        ]
        for rx in structure.get("reactions", [])[:50]
    ]

    ann = json.loads(bio.get_annotation.run(model_id=model_id))
    ann_terms = (ann.get("modelLevelAnnotations") or {}).get("terms", [])
    ann_rows = [
        [
            str(t.get("qualifier") or next(iter(t.keys()), "—")),
            str(t.get("name") or next(iter(t.values()), "—")),
            str(t.get("resource") or "—"),
        ]
        for t in ann_terms
        if isinstance(t, dict)
    ]

    blocks.append(
        aiui.tabs(
            [
                {"label": "Overview", "children": [aiui.markdown_text(overview_md)]},
                {
                    "label": f"Species ({len(species_rows)})",
                    "children": [
                        aiui.table(
                            headers=["ID", "Name", "Compartment"],
                            rows=species_rows,
                            searchable=True,
                        )
                    ],
                },
                {
                    "label": f"Reactions ({len(reaction_rows)})",
                    "children": [
                        aiui.table(
                            headers=["ID", "Name", "Reactants", "Products"],
                            rows=reaction_rows,
                            searchable=True,
                        )
                    ],
                },
                {
                    "label": "Pathway Map",
                    "children": [
                        aiui.markdown_text(f"```mermaid\n{graph_md}\n```")
                        if graph_md
                        else aiui.alert("Pathway graph unavailable", variant="info")
                    ],
                },
                {
                    "label": f"Annotations ({len(ann_rows)})",
                    "children": [
                        aiui.table(
                            headers=["Qualifier", "Term", "Resource"],
                            rows=ann_rows,
                        )
                    ],
                },
            ]
        )
    )
    return aiui.layout(blocks)


def _simulate_form(
    model_id: str = "BIOMD0000000206",
    duration: float = 20.0,
    step: float = 0.5,
    parameter: str = "",
    value: str = "",
) -> dict[str, Any]:
    return aiui.form(
        "simulate",
        method="post",
        submit_label="Run simulation",
        children=[
            aiui.columns(
                [
                    aiui.text_input("BioModels ID", name="model_id", value=model_id),
                    aiui.number_input(
                        "Duration", name="duration", value=duration, min_val=1, max_val=1000, step=1
                    ),
                    aiui.number_input(
                        "Step size", name="step", value=step, min_val=0.05, max_val=50, step=0.1
                    ),
                ]
            ),
            aiui.columns(
                [
                    aiui.text_input(
                        "Perturbation parameter (optional)",
                        name="parameter",
                        value=parameter,
                        placeholder="e.g. k0 or (v1).k1",
                    ),
                    aiui.text_input(
                        "Perturbation value (optional)",
                        name="value",
                        value=value,
                        placeholder="e.g. 25.0",
                    ),
                ]
            ),
        ],
    )


@aiui.page(
    "simulate",
    title="Simulate & Perturb",
    icon="📈",
    group="BioModels Studio",
    description="Run BASICO/COPASI ODE simulations and parameter perturbation comparisons",
    order=3,
)
async def simulate_page() -> dict[str, Any]:
    basico_ok, basico_msg = check_basico_available()
    blocks: list[dict[str, Any]] = [
        aiui.header("Simulate & Perturb Workbench", level=2),
        aiui.markdown_text(
            "Run live ODE time-course simulations using **BASICO / COPASI**. "
            "Optionally override a parameter (e.g. `k0 = 25.0` on `BIOMD0000000206`) "
            "to compare baseline vs perturbed dynamics."
        ),
    ]
    if not basico_ok:
        blocks.append(aiui.alert(basico_msg, variant="warning", title="Simulation extra required"))
    blocks.append(_simulate_form())
    return aiui.layout(blocks)


@aiui.register_page_action("simulate")
async def simulate_action(data: dict[str, Any]) -> dict[str, Any]:
    model_id = normalise_model_id(str(data.get("model_id", "BIOMD0000000206")) or "BIOMD0000000206")
    duration = max(0.5, _safe_float(data.get("duration"), 20.0))
    step = max(0.05, _safe_float(data.get("step"), 0.5))
    parameter = str(data.get("parameter", "") or "").strip()
    value_raw = str(data.get("value", "") or "").strip()

    blocks: list[dict[str, Any]] = [
        aiui.header("Simulate & Perturb Workbench", level=2),
        _simulate_form(model_id, duration, step, parameter, value_raw),
    ]

    baseline_str = bio.simulate_model.run(model_id=model_id, duration=duration, step=step)
    baseline = json.loads(baseline_str)
    if baseline.get("error"):
        blocks.append(aiui.alert(baseline["error"], variant="error", title="Simulation failed"))
        return aiui.layout(blocks)

    summary = baseline.get("summary") or {}
    stats = summary.get("species_stats") or {}
    chart_rows, series_keys = _preview_to_chart_rows(baseline.get("result_preview") or {})

    blocks.append(
        aiui.columns(
            [
                aiui.metric("Model", value=model_id),
                aiui.metric("Duration", value=f"{duration:g}"),
                aiui.metric("Time points", value=summary.get("rows", len(chart_rows))),
                aiui.metric("Species tracked", value=len(stats)),
            ]
        )
    )
    if chart_rows and series_keys:
        blocks.append(
            aiui.chart(
                f"{model_id} — Baseline Time-Course",
                data=chart_rows,
                chart_type="line",
                x="Time",
                y=series_keys,
                height=280,
            )
        )

    stat_rows = [
        [sp, s.get("start"), s.get("end"), s.get("min"), s.get("max"), s.get("peak_time")]
        for sp, s in stats.items()
    ]
    if stat_rows:
        blocks.append(
            aiui.table(
                headers=["Species", "Start", "End", "Min", "Max", "Peak time"],
                rows=stat_rows,
                caption="Baseline trajectory summary statistics",
            )
        )

    if parameter and value_raw:
        pert_val = _safe_float(value_raw, 0.0)
        pert_str = bio.simulate_perturbation.run(
            model_id=model_id,
            parameter=parameter,
            value=pert_val,
            duration=duration,
            step=step,
        )
        pert = json.loads(pert_str)
        if pert.get("error"):
            blocks.append(aiui.alert(pert["error"], variant="warning", title="Perturbation failed"))
        else:
            p_rows, p_keys = _preview_to_chart_rows(pert.get("result_preview") or {})
            if p_rows and p_keys:
                blocks.append(
                    aiui.chart(
                        f"{model_id} — Perturbed ({pert.get('parameter')} = {pert_val:g})",
                        data=p_rows,
                        chart_type="line",
                        x="Time",
                        y=p_keys,
                        height=260,
                    )
                )
            cmp = json.loads(
                bio.compare_simulations.run(
                    baseline_json=baseline_str, perturbation_json=pert_str, step=step
                )
            )
            cmp_rows = [
                [
                    sp,
                    round(m["rmse"], 5),
                    round(m["auc_baseline"], 4),
                    round(m["auc_variant"], 4),
                    round(m["auc_variant"] - m["auc_baseline"], 4),
                ]
                for sp, m in (cmp.get("metrics") or {}).items()
                if sp.lower() != "time"
            ]
            if cmp_rows:
                blocks.append(
                    aiui.table(
                        headers=["Species", "RMSE", "Baseline AUC", "Perturbed AUC", "Δ AUC"],
                        rows=cmp_rows,
                        caption=f"Baseline vs perturbation ({parameter} = {pert_val:g})",
                    )
                )

    return {**aiui.layout(blocks), "message": f"Simulated {model_id}"}


@aiui.page(
    "repro",
    title="Repro Bundle",
    icon="📦",
    group="BioModels Studio",
    description="Export auditable SBML, metadata, COMBINE archive, commands, and SHA-256 checksums",
    order=4,
)
async def repro_page() -> dict[str, Any]:
    return aiui.layout(
        [
            aiui.header("Reproducibility Bundle Exporter", level=2),
            aiui.markdown_text(
                "Package any BioModels entry into a self-contained reproducibility folder "
                "containing `model.sbml`, `metadata.json`, `commands.sh`, `checksums.sha256`, "
                "and the official COMBINE archive under `~/.praisonai/biomodels-runs/`."
            ),
            aiui.form(
                "repro",
                method="post",
                submit_label="Export reproducibility bundle",
                children=[
                    aiui.columns(
                        [
                            aiui.text_input(
                                "BioModels ID", name="model_id", value="BIOMD0000000206"
                            ),
                            aiui.text_input(
                                "Run ID",
                                name="run_id",
                                value="studio-repro-run",
                                placeholder="my-study-run",
                            ),
                        ]
                    )
                ],
            ),
        ]
    )


@aiui.register_page_action("repro")
async def repro_action(data: dict[str, Any]) -> dict[str, Any]:
    model_id = normalise_model_id(str(data.get("model_id", "BIOMD0000000206")) or "BIOMD0000000206")
    run_id = str(data.get("run_id", "") or f"{model_id.lower()}-studio").strip()
    out = json.loads(bio.repro_export.run(model_id=model_id, run_id=run_id))

    base_blocks = (await repro_page())["_components"]
    if out.get("error"):
        base_blocks.append(aiui.alert(out["error"], variant="error", title="Export failed"))
        return aiui.layout(base_blocks)

    files = out.get("files", [])
    base_blocks.extend(
        [
            aiui.alert(
                f"Exported {len(files)} artefacts to `{out.get('bundle_dir')}`",
                variant="success",
                title="Reproducibility bundle ready",
            ),
            aiui.table(
                headers=["Artefact file"],
                rows=[[f] for f in files],
                caption=f"Bundle manifest for {model_id}",
            ),
        ]
    )
    return {**aiui.layout(base_blocks), "message": f"Exported bundle for {model_id}"}


def _deterministic_bio_reply(message: str) -> str:
    """Fast local BioModels tool router so Chat works even without OPENAI_API_KEY."""
    text = message.strip()
    match = _MODEL_ID_RE.search(text)
    model_id = normalise_model_id(match.group(0)) if match else None
    tool_hint = route_input(text)

    if model_id and ("trust" in text.lower() or "score" in text.lower()):
        res = json.loads(bio.trust_scorecard.run(model_id=model_id))
        if res.get("error"):
            return f"Could not score `{model_id}`: {res['error']}"
        reasons = "\n".join(f"- {r}" for r in res.get("reasons", []))
        return (
            f"### Trust Scorecard — `{model_id}`\n\n"
            f"- **Score:** **{res.get('trust_score')}/100** (Grade **{res.get('grade')}**)\n"
            f"- **Curation:** {res.get('curation_status')}\n"
            f"- **Publication:** {res.get('publication_title') or '—'}\n\n"
            f"{reasons}"
        )

    if model_id and tool_hint == "simulate_model":
        res = json.loads(bio.simulate_model.run(model_id=model_id, duration=20.0, step=0.5))
        if res.get("error"):
            return f"Simulation error for `{model_id}`: {res['error']}"
        stats = (res.get("summary") or {}).get("species_stats") or {}
        lines = [f"### Baseline Simulation — `{model_id}` (duration 20)", ""]
        lines.append("| Species | Start | End | Peak |")
        lines.append("|---|---:|---:|---:|")
        for sp, s in list(stats.items())[:8]:
            lines.append(f"| `{sp}` | {s['start']} | {s['end']} | {s['max']} |")
        return "\n".join(lines)

    if model_id:
        res = json.loads(bio.sbml_summarise.run(model_id=model_id))
        if res.get("error"):
            return f"Could not inspect `{model_id}`: {res['error']}"
        counts = res.get("structure") or {}
        return (
            f"### `{model_id}` — {res.get('name', 'BioModels Entry')}\n\n"
            f"- **Curation:** {res.get('curationStatus', '—')}\n"
            f"- **Species:** {counts.get('species', '—')} · "
            f"**Reactions:** {counts.get('reactions', '—')} · "
            f"**Compartments:** {counts.get('compartments', '—')}\n\n"
            f'Try asking: *"Trust score for {model_id}"* or *"Simulate {model_id}"*.'
        )

    cleaned = re.sub(
        r"^(search|find|discover|models?\s+for|show\s+me)\s+", "", text, flags=re.IGNORECASE
    ).strip()
    query = cleaned or "glycolysis"
    res = json.loads(bio.search_models.run(query=query, num_results=5, curated_only=True))
    models = res.get("models", []) if isinstance(res, dict) else []
    if not models:
        return (
            f"No curated models matched **{query}**. Try a broader keyword like "
            "`glycolysis`, `MAPK`, `p53`, or a specific ID like `BIOMD0000000206`."
        )
    lines = [f"### Curated BioModels matching `{query}`", ""]
    for m in models:
        lines.append(f"- **`{m.get('id')}`** — {m.get('name', 'Untitled')}")
    lines.append('\nAsk *"Inspect BIOMD0000000206"* or *"Simulate BIOMD0000000206"* next.')
    return "\n".join(lines)


@aiui.reply
async def on_message(message: str) -> None:
    """Answer BioModels questions via PraisonAI Agent (when API key is set) or direct tools."""
    if os.environ.get("OPENAI_API_KEY"):
        try:
            from praisonaiagents import Agent

            from praisonai_bio.config.presets import DISCOVERY_AGENT

            agent = Agent(
                **DISCOVERY_AGENT,
                toolsets=["sysbio-core"],
                model=os.environ.get("PRAISONAI_MODEL", "gpt-4o-mini"),
            )
            answer = agent.start(message)
            await aiui.say(str(answer))
            return
        except Exception as exc:
            fallback = _deterministic_bio_reply(message)
            await aiui.say(f"{fallback}\n\n*(Agent fallback triggered: {exc})*")
            return

    await aiui.say(_deterministic_bio_reply(message))
