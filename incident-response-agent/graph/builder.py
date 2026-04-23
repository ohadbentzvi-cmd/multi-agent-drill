from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from state.schema import IncidentState
from agents.supervisor import supervisor
from agents.investigator import investigator
from agents.responder import responder
from agents.communicator import communicator


def route_after_supervisor(state: IncidentState) -> str:
    if state["needs_investigation"]:
        return "investigator"
    return "responder"


def build_graph():
    checkpointer = MemorySaver()

    builder = StateGraph(IncidentState)

    builder.add_node("supervisor", supervisor)
    builder.add_node("investigator", investigator)
    builder.add_node("responder", responder)
    builder.add_node("communicator", communicator)

    builder.add_edge(START, "supervisor")
    builder.add_conditional_edges(
        "supervisor",
        route_after_supervisor,
        {"investigator": "investigator", "responder": "responder"},
    )
    builder.add_edge("investigator", "responder")
    builder.add_edge("responder", "communicator")
    builder.add_edge("communicator", END)

    # interrupt_before=["responder"] fires on every run.
    # For non-critical severity, main.py auto-approves before resuming.
    # For critical, main.py prompts for human approval.
    graph = builder.compile(
        checkpointer=checkpointer,
        interrupt_before=["responder"],
    )

    return graph
