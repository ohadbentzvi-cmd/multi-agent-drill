"""
Responder agent — takes action based on severity and findings.

This is NOT an LLM agent. It is pure Python logic.
All actions are mock implementations (print statements + uuid ticket IDs).
No external services are called.

Reads from state:
    severity (str)           — "low" | "medium" | "high" | "critical"
    root_cause (str)         — from investigator (may be empty if skipped)
    affected_services (list) — from investigator (may be empty if skipped)
    mitigation (str)         — from investigator
    confidence (str)         — from investigator
    human_approved (bool)    — set by human during the interrupt in main.py
    human_notes (str)        — optional notes from human review

Writes to state:
    action_taken (str)  — description of what was executed
    ticket_id (str)     — mock ticket ID (use uuid4)

Action logic to implement:
    severity == "low"      → log a routine ticket only
    severity == "medium"   → create ticket + notify team Slack channel
    severity == "high"     → create ticket + email engineering lead
    severity == "critical" → REQUIRES human_approved == True
                             create P1 ticket + page on-call + open incident channel
                             raise ValueError if human_approved is False

Implementation checklist:
    [ ] Generate ticket IDs with uuid4 (e.g. f"INC-{str(uuid4())[:8].upper()}")
    [ ] Each mock action is a print() statement — no real integrations needed
    [ ] For critical: check human_approved before taking action
    [ ] Include human_notes in action_taken string if present
    [ ] Return a dict with action_taken and ticket_id

Note: The graph always interrupts before this node (interrupt_before=["responder"]).
      For non-critical runs, main.py auto-approves. For critical, main.py prompts.
      This node just reads the flag — it does not implement the interrupt itself.
"""
from state.schema import IncidentState


def responder(state: IncidentState) -> dict:
    raise NotImplementedError(
        "Implement the responder agent. "
        "Read the docstring above for the full spec."
    )
