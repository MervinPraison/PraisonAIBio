import praisonai_bio  # noqa: F401
from praisonaiagents import Agent

print(
    Agent(
        name="repro-publisher",
        toolsets=["repro"],
        model="gpt-4o-mini",
    ).start(
        "Export a repro bundle for BIOMD0000000206 with run_id demo-repro-study "
        "(omit output_dir so it saves safely under ~/.praisonai/biomodels-runs/)."
    )
)
