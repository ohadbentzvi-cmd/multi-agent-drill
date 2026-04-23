from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from state.schema import IncidentState
from agents.supervisor import supervisor
from agents.investigator import investigator
from agents.responder import responder
from agents.communicator import communicator


# TODO: Write a routing function that reads state["needs_investigation"]
# and returns either "investigator" or "responder".
# This function is passed to add_conditional_edges below.
#
# def route_after_supervisor(state: IncidentState) -> str:
#     ...


def build_graph():
    checkpointer = MemorySaver()

    builder = StateGraph(IncidentState)

    # TODO: Add nodes — one per agent.
    # builder.add_node("supervisor", supervisor)
    # builder.add_node("investigator", investigator)
    # builder.add_node("responder", responder)
    # builder.add_node("communicator", communicator)

    # TODO: Add edge from START to the first node.
    # builder.add_edge(START, "supervisor")

    # TODO: Add a conditional edge after supervisor.
    # It should route to "investigator" or directly to "responder"
    # based on the routing function you wrote above.
    # builder.add_conditional_edges(
    #     "supervisor",
    #     route_after_supervisor,
    #     {"investigator": "investigator", "responder": "responder"},
    # )

    # TODO: Add edge from investigator to responder.
    # (The interrupt_before handles the pause — no special edge needed here.)
    # builder.add_edge("investigator", "responder")

    # TODO: Add edge from responder to communicator.
    # builder.add_edge("responder", "communicator")

    # TODO: Add edge from communicator to END.
    # builder.add_edge("communicator", END)

    # Compile the graph.
    # interrupt_before=["responder"] pauses execution before every responder call.
    # For non-critical severity, main.py auto-approves. For critical, it prompts.
    # This pattern is simpler than conditional interrupts and demonstrates the
    # human-in-the-loop boundary explicitly for every scenario.
    graph = builder.compile(
        checkpointer=checkpointer,
        # TODO: uncomment and fill in interrupt_before
        # interrupt_before=["responder"],
    )

    return graph
