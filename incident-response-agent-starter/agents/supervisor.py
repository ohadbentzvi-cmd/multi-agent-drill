"""
Supervisor agent — first-responder triage.

This is the simplest agent and the right one to implement first.
It makes a single LLM call and returns three fields.

Reads from state:
    incident_log (str) — the last 5 log lines ONLY.
    Do not pass all_logs or recent_changes to this agent.

Writes to state:
    severity (str)            — "low" | "medium" | "high" | "critical"
    needs_investigation (bool) — True if deeper investigation is required
    initial_assessment (str)  — one-line summary of what you see

Required structured output:
    {
        "severity": "low" | "medium" | "high" | "critical",
        "needs_investigation": True | False,
        "initial_assessment": "one-line string"
    }

Implementation checklist:
    [ ] Define a Pydantic model for the structured output
    [ ] Instantiate the LLM with temperature=0
    [ ] Call llm.with_structured_output(YourModel)
    [ ] Write a system prompt: first-responder doing a quick triage
    [ ] Write a user message that includes state["incident_log"]
    [ ] Return a dict with the three state fields this agent owns

Note: The supervisor does NOT decide what action to take.
      It only classifies. Action is the responder's job.
      Set needs_investigation=False only for clearly healthy logs.
"""
from state.schema import IncidentState


def supervisor(state: IncidentState) -> dict:
    raise NotImplementedError(
        "Implement the supervisor agent. "
        "Read the docstring above for the full spec."
    )
