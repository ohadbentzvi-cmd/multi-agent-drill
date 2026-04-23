import uuid
from state.schema import IncidentState


def _create_ticket(severity: str, summary: str) -> str:
    ticket_id = f"INC-{str(uuid.uuid4())[:8].upper()}"
    print(f"[MOCK] Ticket created: {ticket_id} | {severity.upper()} | {summary[:60]}")
    return ticket_id


def _notify_channel(channel: str, message: str) -> None:
    print(f"[MOCK] Slack #{channel}: {message}")


def _email_lead(recipient: str, subject: str) -> None:
    print(f"[MOCK] Email → {recipient} | Subject: {subject}")


def _page_oncall(message: str) -> None:
    print(f"[MOCK] PagerDuty alert fired: {message}")


def _open_incident_channel(name: str) -> None:
    print(f"[MOCK] Incident channel created: #{name}")


def responder(state: IncidentState) -> dict:
    severity = state["severity"]
    root_cause = state["root_cause"] or "Unknown"
    affected_services = state["affected_services"]
    human_approved = state["human_approved"]
    human_notes = state.get("human_notes", "")

    print(f"\n[RESPONDER] Severity: {severity} | Human approved: {human_approved}")

    if severity == "low":
        ticket_id = _create_ticket(severity, "Routine health check — no errors detected")
        action_taken = f"Routine ticket logged [{ticket_id}]. No action required."

    elif severity == "medium":
        ticket_id = _create_ticket(severity, root_cause)
        _notify_channel("engineering", f"Incident alert ({severity}): {root_cause}")
        action_taken = f"Ticket created [{ticket_id}]. Engineering channel notified."

    elif severity == "high":
        ticket_id = _create_ticket(severity, root_cause)
        services_str = ", ".join(affected_services) if affected_services else "unknown"
        _email_lead(
            "eng-lead@company.com",
            f"HIGH severity incident: {root_cause[:80]}",
        )
        action_taken = f"Ticket created [{ticket_id}]. Engineering lead notified by email."

    elif severity == "critical":
        # The graph interrupt fires before this node for every run.
        # main.py sets human_approved=True after user confirms, or False if denied.
        if not human_approved:
            raise ValueError(
                "Critical action requires human approval. "
                "This node should not be reached without human_approved=True."
            )

        ticket_id = _create_ticket(severity, root_cause)
        incident_name = f"incident-{str(uuid.uuid4())[:8]}"
        _page_oncall(f"P1: {root_cause}")
        _open_incident_channel(incident_name)
        action_taken = f"P1 ticket created [{ticket_id}]. On-call paged. Incident channel #{incident_name} opened."
        if human_notes:
            action_taken += f" Human notes: {human_notes}"

    else:
        ticket_id = _create_ticket("unknown", root_cause)
        action_taken = f"Ticket created [{ticket_id}]. Severity unknown — defaulting to channel notification."
        _notify_channel("engineering", f"Unknown severity incident: {root_cause}")

    print(f"[RESPONDER] Action taken: {action_taken}")

    return {
        "action_taken": action_taken,
        "ticket_id": ticket_id,
    }
