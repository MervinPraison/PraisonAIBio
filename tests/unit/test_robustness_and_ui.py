"""Regression and robustness tests for BioModels API, BASICO simulation, security, CLI, and UI."""

from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

ROOT = Path(__file__).resolve().parents[2]
BUNDLED_SBML = ROOT / "demo_data" / "sbml" / "BIOMD0000000206.xml"


def test_extract_file_entries_live_and_legacy_shapes():
    from praisonai_bio.tools._helpers import extract_file_entries, file_entry_name

    live = {
        "main": [{"name": "BIOMD0000000206_url.xml"}],
        "additional": [{"name": "BIOMD0000000206.sedml"}],
    }
    entries = extract_file_entries(live)
    assert [file_entry_name(e) for e in entries] == [
        "BIOMD0000000206_url.xml",
        "BIOMD0000000206.sedml",
    ]

    legacy = {"files": [{"filename": "model.xml"}]}
    assert [file_entry_name(e) for e in extract_file_entries(legacy)] == ["model.xml"]


@patch("httpx.Client")
def test_get_model_info_uses_canonical_json_endpoint_and_rejects_html(mock_client_cls):
    from praisonai_bio.adapters.biomodels_api import BioModelsClient

    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.headers = {"content-type": "application/json;charset=utf-8"}
    mock_response.json.return_value = {"name": "Wolf2000_Glycolytic_Oscillations"}
    mock_response.raise_for_status = MagicMock()
    mock_client = MagicMock()
    mock_client.__enter__ = MagicMock(return_value=mock_client)
    mock_client.__exit__ = MagicMock(return_value=False)
    mock_client.get.return_value = mock_response
    mock_client_cls.return_value = mock_client

    client = BioModelsClient(max_retries=0)
    info = client.get_model_info("BIOMD0000000206")
    assert info["name"] == "Wolf2000_Glycolytic_Oscillations"
    called_url = mock_client.get.call_args.args[0]
    assert called_url == "https://www.biomodels.org/BIOMD0000000206"

    # HTML 200 response when format=json must raise ValueError instead of silently returning str
    html_resp = MagicMock()
    html_resp.status_code = 200
    html_resp.headers = {"content-type": "text/html;charset=utf-8"}
    html_resp.json.side_effect = ValueError("not json")
    html_resp.raise_for_status = MagicMock()
    mock_client.get.return_value = html_resp
    with pytest.raises(ValueError, match="Expected JSON"):
        client.get_model_info("BIOMD0000000206")


def test_trust_scorecard_live_biomodels_schema():
    from praisonai_bio.tools.trust_scorecard import trust_scorecard

    live_payload = {
        "name": "Wolf2000_Glycolytic_Oscillations",
        "curationStatus": "CURATED",
        "publication": {"title": "Glycolytic oscillations", "authors": [{"name": "J. Wolf"}]},
        "modellingApproach": {"name": "ordinary differential equation model"},
    }
    with patch("praisonai_bio.tools.trust_scorecard.get_client") as mock_get:
        mock_get.return_value.get_model_info.return_value = live_payload
        out = json.loads(trust_scorecard.run(model_id="BIOMD0000000206"))
        assert out["trust_score"] == 100
        assert out["grade"] == "A"
        assert out["curation_status"] == "CURATED"
        assert out["publication_title"] == "Glycolytic oscillations"


def test_advanced_search_preserves_curated_filter_with_field():
    from praisonai_bio.tools.advanced_search import advanced_search

    with patch("praisonai_bio.tools.advanced_search.get_client") as mock_get:
        mock_client = MagicMock()
        mock_client.search_advanced.return_value = {"models": [{"id": "BIOMD0000000206"}]}
        mock_get.return_value = mock_client
        out = json.loads(advanced_search.run(query="glycolysis", field="name", curated_only=True))
        assert 'name:"glycolysis"' in out["query"]
        assert 'curationstatus:"Manually curated"' in out["query"]


def test_get_annotation_parses_live_qualifier_format():
    from praisonai_bio.tools.get_annotation import get_annotation

    live_info = {
        "name": "Wolf2000",
        "curationStatus": "CURATED",
        "modelLevelAnnotations": [
            {
                "qualifier": "bqbiol:hasTaxon",
                "accession": "4932",
                "name": "Saccharomyces cerevisiae",
                "resource": "Taxonomy",
                "uri": "http://identifiers.org/taxonomy/4932",
            }
        ],
    }
    with patch("praisonai_bio.tools.get_annotation.get_client") as mock_get:
        mock_get.return_value.get_model_info.return_value = live_info
        out = json.loads(get_annotation.run(model_id="BIOMD0000000206"))
        ann = out["modelLevelAnnotations"]
        assert len(ann["terms"]) == 1
        assert ann["terms"][0]["qualifier"] == "bqbiol:hasTaxon"
        assert "http://identifiers.org/taxonomy/4932" in ann["identifiers"]


def test_export_policy_prevents_prefix_traversal_and_system_writes():
    from praisonai_bio.policy.export_policy import is_allowed_export_path

    # Must block system directories even with .sbml / .png suffix
    assert is_allowed_export_path("/etc/passwd") is False
    assert is_allowed_export_path("/etc/evil.sbml") is False
    assert is_allowed_export_path("/usr/local/evil.png") is False
    # Must block sibling prefix-spoof directory
    evil_sibling = str(Path.home() / ".praisonai" / "biomodels-runs-evil" / "out.txt")
    assert is_allowed_export_path(evil_sibling) is False
    # Must allow legitimate bundle dir and /tmp/*.sbml
    good_bundle = str(Path.home() / ".praisonai" / "biomodels-runs" / "run1" / "bundle")
    assert is_allowed_export_path(good_bundle) is True
    assert is_allowed_export_path("/tmp/out.sbml") is True


def test_repro_export_refuses_git_root_and_defaults_safely(tmp_path):
    from praisonai_bio.tools.repro_export import repro_export

    fake_repo = tmp_path / "repo"
    (fake_repo / ".git").mkdir(parents=True)
    with patch("praisonai_bio.tools.repro_export.get_client") as mock_get:
        mock_client = MagicMock()
        mock_client.download_sbml.return_value = b"<sbml/>"
        mock_client.get_model_info.return_value = {"name": "test"}
        mock_get.return_value = mock_client

        err = json.loads(repro_export.run(model_id="BIOMD0000000206", output_dir=str(fake_repo)))
        assert "error" in err
        assert "git repository root" in err["error"]

        safe = json.loads(repro_export.run(model_id="BIOMD0000000206", run_id="pytest-safe-run"))
        assert "error" not in safe
        assert "biomodels-runs" in safe["bundle_dir"]
        assert (Path(safe["bundle_dir"]) / "checksums.sha256").exists()


def test_cli_init_doctor_and_validate(tmp_path):
    from praisonai_bio.cli.main import cmd_doctor_mcp, cmd_init, cmd_validate_check

    assert cmd_init(target_dir=tmp_path) == 0
    assert (tmp_path / ".praisonai" / "config.yaml").exists()
    assert (tmp_path / ".praisonai" / "agents" / "biomodels-scout.md").exists()
    # Second invocation must be idempotent (no SameFileError)
    assert cmd_init(target_dir=tmp_path) == 0
    assert cmd_validate_check() == 0
    assert cmd_doctor_mcp() == 0


def test_orchestrator_comparison_engine():
    from praisonai_bio.orchestrator.comparison import compare_simulation_runs

    run_a = {"result_preview": {"Time": [0, 1, 2], "ATP": [1.0, 2.0, 1.5]}}
    run_b = {"result_preview": {"Time": [0, 1, 2], "ATP": [1.0, 1.5, 1.0]}}
    out = compare_simulation_runs(run_a, run_b, step=1.0)
    assert out["status"] == "compared"
    assert out["metrics"]["ATP"]["rmse"] > 0


def test_basico_offline_simulation_perturbation_and_scan():
    from praisonai_bio.adapters.basico_adapter import (
        check_basico_available,
        load_model,
        run_steady_state,
        run_timecourse,
        set_model_parameter,
        summarize_timecourse,
    )

    ok, _ = check_basico_available()
    if not ok or not BUNDLED_SBML.exists():
        pytest.skip("BASICO or bundled SBML not available")

    model = load_model(sbml_path=str(BUNDLED_SBML))
    tc = run_timecourse(model, duration=10.0, step=0.5)
    preview, summary = summarize_timecourse(tc, max_points=50)
    assert summary["rows"] == 21
    assert "Time" in preview
    assert "ATP" in summary["species_stats"]

    applied = set_model_parameter(model, "k0", 25.0)
    assert applied["kind"] == "global_parameter"
    ss = run_steady_state(model)
    assert "ok" in ss and "concentrations" in ss

    with pytest.raises(ValueError, match="not found"):
        set_model_parameter(model, "nonexistent_param_xyz", 1.0)


def test_ui_studio_helpers_and_deterministic_reply():
    pytest.importorskip("praisonaiui")
    from praisonai_bio.ui.app import (
        _deterministic_bio_reply,
        _graph_to_mermaid,
        _preview_to_chart_rows,
    )

    rows, keys = _preview_to_chart_rows({"Time": [0, 1], "ATP": [1.0, 2.0], "NAD": [0.5, 0.4]})
    assert keys == ["ATP", "NAD"]
    assert len(rows) == 2 and rows[0]["Time"] == 0.0

    mermaid = _graph_to_mermaid(
        {
            "nodes": [
                {"id": "s1", "type": "species", "label": "Glucose"},
                {"id": "r1", "type": "reaction", "label": "Hexokinase"},
            ],
            "edges": [{"source": "s1", "target": "r1", "type": "reactant"}],
        }
    )
    assert "flowchart LR" in mermaid and "s1 --> r1" in mermaid

    with patch("praisonai_bio.tools.search_models.get_client") as mock_get:
        mock_get.return_value.search.return_value = {
            "models": [{"id": "BIOMD0000000206", "name": "Wolf2000"}]
        }
        reply = _deterministic_bio_reply("search glycolysis")
        assert "BIOMD0000000206" in reply
