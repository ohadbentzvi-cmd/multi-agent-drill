from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

from state.schema import IncidentState

SYSTEM_PROMPT = """You are a first-responder on-call engineer doing a quick triage of a production incident.

You will receive the last 5 log lines from the system. Your job is to:
1. Classify the severity level
2. Decide whether deeper investigation is needed
3. Write a one-line assessment

Severity guidelines:
- low: System is healthy, no errors, routine traffic
- medium: Some errors or degraded performance, system still partially functional
- high: Service failures with clear user impact, significant error rate
- critical: Multiple services down, cascading failures, or complete service outage

Set needs_investigation=False ONLY when:
- The system is clearly healthy (all INFO logs, no errors)
- The issue is so trivially obvious that investigation adds nothing

Set needs_investigation=True for anything that requires reading beyond these 5 lines.

You do NOT decide what action to take — that is the responder's job. You only classify."""


class SupervisorOutput(BaseModel):
    severity: str = Field(description="Severity level: 'low', 'medium', 'high', or 'critical'")
    needs_investigation: bool = Field(description="True if deeper investigation is needed")
    initial_assessment: str = Field(description="One-line summary of the situation")


def supervisor(state: IncidentState) -> dict:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    structured_llm = llm.with_structured_output(SupervisorOutput)

    result = structured_llm.invoke([
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=f"Last 5 log lines:\n\n{state['incident_log']}"),
    ])

    print(f"\n[SUPERVISOR] Severity: {result.severity}")
    print(f"[SUPERVISOR] Needs investigation: {result.needs_investigation}")
    print(f"[SUPERVISOR] Assessment: {result.initial_assessment}")

    return {
        "severity": result.severity,
        "needs_investigation": result.needs_investigation,
        "initial_assessment": result.initial_assessment,
    }
