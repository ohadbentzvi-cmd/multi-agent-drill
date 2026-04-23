from typing import TypedDict


# TODO: Implement the full IncidentState schema.
#
# Start here before writing any agents. Understanding state ownership
# is the foundation of the whole system — each field is written by exactly
# one agent and read by the agents that come after it.
#
# Fields to define (in data-flow order):
#
# ── Input (set by main.py, never written by agents) ───────────────────────
#   incident_log: str          last 5 log lines. Supervisor reads this only.
#   all_logs: str              full log history. Investigator reads this.
#   recent_changes: str        deployments/migrations. Investigator reads this.
#
# ── Supervisor output ──────────────────────────────────────────────────────
#   severity: str              "low" | "medium" | "high" | "critical"
#   needs_investigation: bool  True if deeper analysis is needed.
#                              False for healthy system or obvious non-issue.
#   initial_assessment: str    one-line triage summary.
#
# ── Investigator output ────────────────────────────────────────────────────
#   root_cause: str            technical root cause. Empty string if skipped.
#   affected_services: list    list of impacted service name strings.
#   mitigation: str            recommended fix or immediate next step.
#   confidence: str            "high" | "medium" | "low"
#   evidence: str              specific log lines or change events cited.
#
# ── Human-in-the-loop ─────────────────────────────────────────────────────
#   human_approved: bool       set by human during the interrupt. Default False.
#   human_notes: str           optional notes added by human during review.
#
# ── Responder output ───────────────────────────────────────────────────────
#   action_taken: str          description of the action executed.
#   ticket_id: str             generated ticket ID (mock).
#
# ── Communicator output ────────────────────────────────────────────────────
#   stakeholder_update: str    plain-language update. No raw logs, no jargon.


class IncidentState(TypedDict):
    incident_log: str  # Only this field is provided as a starting point.
                       # Add the rest of the fields above.
