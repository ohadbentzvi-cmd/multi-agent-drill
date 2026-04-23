from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

from state.schema import IncidentState

SYSTEM_PROMPT = """You are a technical communications specialist writing stakeholder updates for production incidents.

Your audience is non-technical — executives, customer success, and support teams. They do not understand log files, error codes, or system internals.

Strict rules:
1. No technical jargon. No acronyms without explanation. No error codes.
2. No references to log lines, stack traces, or internal system names.
3. Keep it to 2-4 sentences. State: what happened, what is being done, what comes next.
4. Tone: calm, factual, professional. Never alarming, never dismissive.

CRITICAL — confidence handling:
If the `confidence` field is "low":
- Do NOT state a root cause as fact. The cause is still unknown.
- Use phrases like "the engineering team is investigating the cause"
- Never invent certainty that does not exist in the data
- "We are investigating" is more honest and useful than a fabricated cause

If confidence is "high" or "medium", you may describe the general nature of the issue in plain terms — but still no technical details."""


_SEVERITY_IMPACT = {
    "low": "no significant user impact",
    "medium": "limited impact on some users",
    "high": "significant disruption to users",
    "critical": "major service outage affecting many users",
}


class CommunicatorOutput(BaseModel):
    stakeholder_update: str = Field(description="Plain-language stakeholder update, 2-4 sentences")


def communicator(state: IncidentState) -> dict:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    structured_llm = llm.with_structured_output(CommunicatorOutput)

    severity = state["severity"]
    affected = ", ".join(state["affected_services"]) if state["affected_services"] else "none identified"

    user_message = (
        f"Severity: {severity} ({_SEVERITY_IMPACT.get(severity, 'unknown impact')})\n"
        f"Root cause: {state['root_cause'] or 'Under investigation'}\n"
        f"Affected services: {affected}\n"
        f"Mitigation: {state['mitigation'] or 'In progress'}\n"
        f"Confidence: {state['confidence'] or 'unknown'}\n"
        f"Action taken: {state['action_taken']}\n"
        f"Ticket ID: {state['ticket_id']}\n\n"
        "Write a plain-language stakeholder update."
    )

    result = structured_llm.invoke([
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=user_message),
    ])

    print(f"\n[COMMUNICATOR] Stakeholder update written.")

    return {
        "stakeholder_update": result.stakeholder_update,
    }
