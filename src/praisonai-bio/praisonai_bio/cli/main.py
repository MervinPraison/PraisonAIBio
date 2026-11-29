"""PraisonAIBio CLI utilities (init, validate, tools validate, doctor, bench)."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from importlib.metadata import entry_points
from pathlib import Path

_DEFAULT_SCOUT_AGENT = """# BioModels Scout

Search curated BioModels.org entries, rank candidates, and produce trust scorecards.
Prefer manually curated SBML models with linked peer-reviewed publications.
"""

_DEFAULT_ORCHESTRATOR_AGENT = """# SysBio Orchestrator

Coordinate BioModels discovery, SBML validation, simulation, perturbation comparison,
and reproducible bundle export using PraisonAIBio toolsets.
"""


def _repo_root() -> Path | None:
    candidate = Path(__file__).resolve().parents[4]
    if (candidate / "scripts" / "validate_repo.py").exists():
        return candidate
    if (Path.cwd() / "scripts" / "validate_repo.py").exists():
        return Path.cwd()
    return None


def cmd_init(target_dir: Path | None = None) -> int:
    base = (target_dir or Path.cwd()).resolve()
    praisonai_dir = base / ".praisonai"
    praisonai_dir.mkdir(parents=True, exist_ok=True)
    agents_dir = praisonai_dir / "agents"
    agents_dir.mkdir(parents=True, exist_ok=True)

    root = _repo_root()
    templates = {
        "biomodels-scout.md": _DEFAULT_SCOUT_AGENT,
        "sysbio-orchestrator.md": _DEFAULT_ORCHESTRATOR_AGENT,
    }
    for name, fallback_text in templates.items():
        dest = agents_dir / name
        src = (root / ".praisonai" / "agents" / name) if root else None
        if src and src.exists() and src.resolve() != dest.resolve():
            shutil.copy2(src, dest)
        elif not dest.exists():
            dest.write_text(fallback_text, encoding="utf-8")

    config = praisonai_dir / "config.yaml"
    if not config.exists():
        config.write_text(
            "llm: gpt-4o-mini\n"
            "toolsets:\n"
            "  - sysbio-core\n"
            "biomodels:\n"
            "  base_url: https://www.biomodels.org\n"
            "  curated_only: true\n",
            encoding="utf-8",
        )
    print(f"Initialised {praisonai_dir}")
    print('Next: pip install "praisonai-bio[simulation,ui]" && python -c "import praisonai_bio"')
    return 0


def cmd_validate_check() -> int:
    try:
        from praisonaiagents.toolsets import list_toolsets, resolve_toolset

        import praisonai_bio  # noqa: F401

        names = sorted(
            t for t in list_toolsets() if "sysbio" in t or "biomodels" in t or t == "repro"
        )
        full = resolve_toolset("sysbio-full")
        print(f"OK — praisonai_bio {praisonai_bio.__version__}")
        print(f"Toolsets: {names}")
        print(f"sysbio-full tools: {len(full)}")
        return 0
    except Exception as exc:
        print(f"FAIL — {exc}", file=sys.stderr)
        return 1


def cmd_tools_validate() -> int:
    import praisonai_bio  # noqa: F401

    eps = entry_points(group="praisonaiagents.tools")
    bio_tools = sorted({e.name for e in eps if e.module.startswith("praisonai_bio")})
    print(f"Entry points: {len(bio_tools)} — {', '.join(bio_tools)}")
    return 0 if len(bio_tools) >= 28 else 1


def cmd_doctor_mcp() -> int:
    from praisonaiagents.toolsets import resolve_toolset

    import praisonai_bio
    from praisonai_bio.adapters.basico_adapter import check_basico_available

    print(f"praisonai-bio: {praisonai_bio.__version__}")
    try:
        import praisonaiagents

        print(f"praisonaiagents: {getattr(praisonaiagents, '__version__', 'installed')}")
    except ImportError:
        print("praisonaiagents: MISSING")

    ok, msg = check_basico_available()
    print(f"BASICO: {'OK' if ok else 'MISSING — ' + msg}")

    try:
        import praisonaiui

        print(f"PraisonAIUI (aiui): {getattr(praisonaiui, '__version__', 'installed')}")
    except ImportError:
        print("PraisonAIUI (aiui): OPTIONAL — pip install 'praisonai-bio[ui]'")

    try:
        import matplotlib

        print(f"matplotlib: {matplotlib.__version__}")
    except ImportError:
        print("matplotlib: OPTIONAL — pip install 'praisonai-bio[plot]'")

    full = resolve_toolset("sysbio-full")
    print(f"MCP sysbio-full: {len(full)} tools via praisonai-bio-mcp")
    return 0


def cmd_bench_run() -> int:
    root = _repo_root()
    if root is None:
        print(
            "FAIL — benchmarks/run_all.py is only available in a source checkout", file=sys.stderr
        )
        return 1
    return subprocess.call([sys.executable, str(root / "benchmarks/run_all.py")])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="praisonai-bio", description="PraisonAIBio utilities")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("init", help="Scaffold .praisonai bio template")
    validate = sub.add_parser("validate", help="Validate installation")
    validate.add_argument("target", nargs="?", default="check", choices=["check", "repo"])
    tools = sub.add_parser("tools", help="Tool utilities")
    tools_sub = tools.add_subparsers(dest="tools_cmd")
    tools_sub.add_parser("validate", help="Verify pip entry points")
    doctor = sub.add_parser("doctor", help="Health checks")
    doctor.add_argument("target", nargs="?", default="mcp", choices=["mcp"])
    bench = sub.add_parser("bench", help="Run deterministic benchmarks")
    bench_sub = bench.add_subparsers(dest="bench_cmd")
    bench_sub.add_parser("run", help="Run benchmarks/run_all.py")

    args = parser.parse_args(argv)
    if args.command == "init":
        return cmd_init()
    if args.command == "validate" and args.target == "check":
        return cmd_validate_check()
    if args.command == "validate" and args.target == "repo":
        root = _repo_root()
        if root is None:
            print("FAIL — scripts/validate_repo.py not found", file=sys.stderr)
            return 1
        return subprocess.call([sys.executable, str(root / "scripts" / "validate_repo.py")])
    if args.command == "tools" and args.tools_cmd == "validate":
        return cmd_tools_validate()
    if args.command == "doctor":
        return cmd_doctor_mcp()
    if args.command == "bench" and args.bench_cmd == "run":
        return cmd_bench_run()
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
