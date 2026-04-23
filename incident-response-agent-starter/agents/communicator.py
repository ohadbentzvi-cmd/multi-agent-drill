"""
Communicator agent — plain-language stakeholder update.

This agent deliberately receives a restricted view of state.
It must NOT receive incident_log, all_logs, recent_changes, or evidence.
This restriction is enforced at the architecture level, not the prompt level:
the agent simply does not have access to the raw data.

Reads from state:
    severity (str)           — from supervisor
    root_cause (str)         — from investigator (may be empty)
    affected_services (list) — from investigator (may be empty)
    mitigation (str)         — from investigator
    confidence (str)         — "high" | "medium" | "low" (or empty if skipped)
    action_taken (str)       — from responder
    ticket_id (str)          — from responder

Does NOT read:
    incident_log, all_logs, recent_changes, evidence
    (do not pass these into the LLM prompt)

Writes to state:
    stakeholder_update (str) — 2-4 sentence plain-language update

Required structured output:
    {
        "stakeholder_update": "..."
    }

Implementation checklist:
    [ ] Define a Pydantic model for the structured output
    [ ] Write a system prompt: no jargon, no log references, non-technical audience
    [ ] CRITICAL prompt instruction: if confidence == "low", do NOT state a root cause.
        Write as if the cause is still under investigation.
        "The engineering team is investigating" beats inventing a cause.
    [ ] Build user message from only the allowed fields listed above
    [ ] Return a dict with stakeholder_update

This agent tests whether your prompt respects the structured state contract.
Scenario 4 (low confidence) will reveal whether you implemented the confidence
discipline correctly.
"""
from state.schema import IncidentState


def communicator(state: IncidentState) -> dict:
    raise NotImplementedError(
        "Implement the communicator agent. "
        "Read the docstring above for the full spec."
    )
