"""
Investigator agent — deep root cause analysis.

This agent is the only one that reads raw log data.
Nothing downstream (responder, communicator) receives raw logs —
only the structured findings this agent produces.

Reads from state:
    all_logs (str)          — full log history
    recent_changes (str)    — deployments, migrations, scheduled jobs
    severity (str)          — from supervisor (for context)
    initial_assessment (str) — from supervisor (add depth, don't repeat it)

Writes to state:
    root_cause (str)           — technical root cause with causal chain
    affected_services (list)   — list of service name strings
    mitigation (str)           — recommended fix or immediate next step
    confidence (str)           — "high" | "medium" | "low"
    evidence (str)             — specific log lines or change events cited

Required structured output:
    {
        "root_cause": "...",
        "affected_services": ["service-a", "service-b"],
        "mitigation": "...",
        "confidence": "high" | "medium" | "low",
        "evidence": "specific timestamps and log lines"
    }

Implementation checklist:
    [ ] Define a Pydantic model for the structured output
    [ ] Instantiate the LLM with temperature=0
    [ ] Write a system prompt: senior SRE doing deep investigation
    [ ] The prompt must instruct: cite specific evidence, do not guess,
        if confidence is low then root_cause must describe the uncertainty
        rather than asserting a cause
    [ ] Build a user message from all_logs, recent_changes, severity, initial_assessment
    [ ] Return a dict with the five state fields this agent owns

Important: look for timing correlations between recent_changes and error onset.
           Scenario 2 cannot be solved without reading beyond the last 5 lines.
"""
from state.schema import IncidentState


def investigator(state: IncidentState) -> dict:
    raise NotImplementedError(
        "Implement the investigator agent. "
        "Read the docstring above for the full spec."
    )
