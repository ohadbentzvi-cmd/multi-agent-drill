from typing import List
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

from state.schema import IncidentState

SYSTEM_PROMPT = """You are a senior SRE doing a deep investigation of a production incident.

You will receive:
- The full log history
- Recent system changes (deployments, config changes, migrations, scheduled jobs)
- The initial severity classification and one-line assessment

Your job:
1. Identify the root cause with a clear causal chain
2. List all affected services
3. Recommend a concrete mitigation strategy
4. Assess your confidence level honestly
5. Provide specific evidence from the logs or change log

Rules you must follow:
- You MUST cite specific log lines, timestamps, or change events as evidence — do not paraphrase
- If you cannot determine the root cause with confidence, say so explicitly — do NOT guess
- If confidence is low, the root_cause field must describe what is unclear, not assert a cause
- Do not repeat the initial_assessment verbatim — add technical depth and specifics
- Look for correlations between the change log and error onset times

Confidence levels:
- high: Clear causal chain backed by direct evidence (timestamps align, specific events correlate)
- medium: Probable cause but some uncertainty remains
- low: Multiple possible explanations, none conclusive given available evidence"""


class InvestigatorOutput(BaseModel):
    root_cause: str = Field(description="Technical root cause. If low confidence, describe what is unclear.")
    affected_services: List[str] = Field(description="List of service names impacted")
    mitigation: str = Field(description="Recommended fix or immediate next step")
    confidence: str = Field(description="Confidence level: 'high', 'medium', or 'low'")
    evidence: str = Field(description="Specific log lines or change events supporting the finding")


def investigator(state: IncidentState) -> dict:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    structured_llm = llm.with_structured_output(InvestigatorOutput)

    user_message = (
        f"Severity: {state['severity']}\n"
        f"Initial assessment: {state['initial_assessment']}\n\n"
        f"Full log history:\n{state['all_logs']}\n\n"
        f"Recent changes:\n{state['recent_changes']}"
    )

    result = structured_llm.invoke([
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=user_message),
    ])

    print(f"\n[INVESTIGATOR] Root cause: {result.root_cause}")
    print(f"[INVESTIGATOR] Affected services: {result.affected_services}")
    print(f"[INVESTIGATOR] Confidence: {result.confidence}")
    print(f"[INVESTIGATOR] Evidence: {result.evidence}")
    print(f"[INVESTIGATOR] Mitigation: {result.mitigation}")

    return {
        "root_cause": result.root_cause,
        "affected_services": result.affected_services,
        "mitigation": result.mitigation,
        "confidence": result.confidence,
        "evidence": result.evidence,
    }
