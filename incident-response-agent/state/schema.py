from typing import TypedDict, List


class IncidentState(TypedDict):
    # ── Input (set by main.py, never modified by agents) ──────────────────
    incident_log: str       # Last 5 log lines. Supervisor reads this.
    all_logs: str           # Full log history. Investigator reads this.
    recent_changes: str     # Deployments, config changes, migrations.
                            # Investigator reads this.

    # ── Supervisor output ──────────────────────────────────────────────────
    severity: str           # "low" | "medium" | "high" | "critical"
    needs_investigation: bool  # True if deeper investigation is required.
                               # False for healthy system or trivially clear issues.
    initial_assessment: str    # One-line summary. E.g. "Payment service errors detected."

    # ── Investigator output ────────────────────────────────────────────────
    root_cause: str         # Technical root cause. Empty string if skipped.
    affected_services: List[str]  # List of service names impacted.
    mitigation: str         # Recommended fix or next step.
    confidence: str         # "high" | "medium" | "low"
    evidence: str           # Specific log lines or change events that support
                            # the finding. Direct quotes allowed here.

    # ── Human-in-the-loop ─────────────────────────────────────────────────
    human_approved: bool    # Set to True by human during interrupt.
                            # Defaults to False. Responder checks this
                            # before taking critical action.
    human_notes: str        # Optional notes added by human during review.

    # ── Responder output ───────────────────────────────────────────────────
    action_taken: str       # Description of what action was executed.
    ticket_id: str          # Generated ticket ID (mock).

    # ── Communicator output ────────────────────────────────────────────────
    stakeholder_update: str  # Plain-language update. No raw log content.
                             # No technical jargon. Reflects confidence level.
