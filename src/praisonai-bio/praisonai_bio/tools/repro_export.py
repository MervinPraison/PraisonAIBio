import hashlib
import io
import json
import zipfile
from pathlib import Path

from praisonaiagents import tool

from praisonai_bio.state.session import run_dir, save_json
from praisonai_bio.tools._helpers import (
    as_json,
    extract_file_entries,
    file_entry_name,
    get_client,
    normalise_model_id,
)


def _write_optional_files(client, model_id: str, out: Path, written: list[str]) -> None:
    """Download SED-ML, COMBINE archive, and curation artefacts when available."""
    try:
        combine = client.download_combine_archive(model_id)
        combine_path = out / f"{model_id}_combine.zip"
        combine_path.write_bytes(combine)
        written.append(combine_path.name)
        with zipfile.ZipFile(io.BytesIO(combine)) as zf:
            manifest = {"archive_files": zf.namelist()}
            (out / "combine_manifest.json").write_text(
                json.dumps(manifest, indent=2), encoding="utf-8"
            )
            written.append("combine_manifest.json")
    except Exception:
        pass

    try:
        files = client.list_files(model_id)
        for item in extract_file_entries(files):
            name = file_entry_name(item)
            lower = name.lower()
            if lower.endswith(".sedml") or lower.endswith(".sedml.xml"):
                content = client.download_file(model_id, name)
                dest = out / Path(name).name
                dest.write_bytes(content)
                written.append(dest.name)
            elif "curation" in lower or lower.endswith(".png") or lower.endswith(".svg"):
                content = client.download_file(model_id, name)
                dest = out / Path(name).name
                dest.write_bytes(content)
                written.append(dest.name)
    except Exception:
        pass


def _resolve_bundle_dir(model_id: str, output_dir: str | None, run_id: str | None) -> Path:
    """Resolve a safe bundle directory, refusing to overwrite a git repository root."""
    if not output_dir or output_dir.strip() in {".", "./"}:
        target_run = run_id or f"{model_id.lower()}-bundle"
        return run_dir(target_run) / "bundle"
    out = Path(output_dir)
    if (out.resolve() / ".git").exists():
        raise ValueError(
            f"Refusing to export bundle directly into git repository root '{out.resolve()}'. "
            "Pass a dedicated subdirectory (e.g. 'bundles/my-study') or omit output_dir."
        )
    return out


@tool
def repro_export(
    model_id: str,
    output_dir: str | None = None,
    run_id: str | None = None,
) -> str:
    """Export a reproducibility bundle (SBML, metadata, COMBINE, SED-ML, commands, checksums)."""
    try:
        client = get_client()
        model_id = normalise_model_id(model_id)
        out = _resolve_bundle_dir(model_id, output_dir, run_id)
        out.mkdir(parents=True, exist_ok=True)
        written: list[str] = []

        sbml = client.download_sbml(model_id)
        sbml_path = out / "model.sbml"
        sbml_path.write_bytes(sbml)
        written.append(sbml_path.name)

        meta = client.get_model_info(model_id)
        meta_path = out / "metadata.json"
        meta_path.write_text(json.dumps(meta, indent=2, default=str), encoding="utf-8")
        written.append(meta_path.name)

        _write_optional_files(client, model_id, out, written)

        commands = out / "commands.sh"
        commands.write_text(
            f"#!/usr/bin/env bash\n# Repro bundle for {model_id}\n"
            "python -c \"import praisonai_bio; "
            "from praisonai_bio.tools.sedml_simulate import sedml_simulate; "
            f"print(sedml_simulate.run(model_id='{model_id}'))\"\n",
            encoding="utf-8",
        )
        written.append(commands.name)

        readme = out / "README.md"
        readme.write_text(
            f"# Reproducibility bundle\n\nModel: `{model_id}`\nRun: `{run_id or 'manual'}`\n",
            encoding="utf-8",
        )
        written.append(readme.name)

        checksums = []
        for p in sorted(out.iterdir()):
            if p.is_file() and p.name != "checksums.sha256":
                digest = hashlib.sha256(p.read_bytes()).hexdigest()
                checksums.append(f"{digest}  {p.name}")
        (out / "checksums.sha256").write_text("\n".join(checksums) + "\n", encoding="utf-8")
        written.append("checksums.sha256")

        result = {
            "model_id": model_id,
            "bundle_dir": str(out.resolve()),
            "files": sorted(set(written)),
        }
        if run_id:
            save_json(run_id, "repro_manifest.json", result)
            result["session_dir"] = str(run_dir(run_id))
        return as_json(result)
    except Exception as exc:
        return as_json({"error": str(exc)})
