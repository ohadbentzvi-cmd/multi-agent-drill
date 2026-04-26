"""
Entry point for the incident response agent system.
Students do not modify this file.
"""

import argparse
import sys
from pathlib import Path
from uuid import uuid4

from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

from graph.builder import build_graph


def parse_args():
    parser = argparse.ArgumentParser(description="Incident Response Agent")
    parser.add_argument(
        "--scenario",
        type=int,
        choices=[1, 2, 3, 4],
        required=True,
        help="Scenario number to run (1-4)",
    )
    return parser.parse_args()


def load_scenario(scenario_num: int) -> dict:
    path = Path(__file__).parent / "scenarios" / f"scenario_{scenario_num}.txt"
    if not path.exists():
        print(f"Error: scenario file not found at {path}")
        sys.exit(1)

    content = path.read_text()
    sections: dict[str, str] = {}
    current_section = None
    current_lines: list[str] = []

    for line in content.split("\n"):
        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            if current_section is not None:
                sections[current_section] = "\n".join(current_lines).strip()
            current_section = stripped[1:-1]
            current_lines = []
        else:
            current_lines.append(line)

    if current_section is not None:
        sections[current_section] = "\n".join(current_lines).strip()

    required = {"LAST 5 LOGS", "FULL LOG HISTORY", "RECENT CHANGES"}
    missing = required - set(sections.keys())
    if missing:
        print(f"Error: scenario file missing sections: {missing}")
        sys.exit(1)

    return sections


def print_divider(char="─", width=65):
    print(char * width)


def print_findings(state: dict):
    print("\n")
    print_divider("═")
    print("INCIDENT FINDINGS")
    print_divider("═")
    print(f"Severity:          {state.get('severity', 'unknown')}")
    print(f"Assessment:        {state.get('initial_assessment', '')}")
    if state.get("root_cause"):
        print(f"Root cause:        {state.get('root_cause', '')}")
    if state.get("affected_services"):
        print(f"Affected services: {', '.join(state.get('affected_services', []))}")
    if state.get("confidence"):
        print(f"Confidence:        {state.get('confidence', '')}")
    if state.get("mitigation"):
        print(f"Mitigation:        {state.get('mitigation', '')}")
    print_divider("═")


def main():
    args = parse_args()
    print(f"\nLoading scenario {args.scenario}...")
    scenario_data = load_scenario(args.scenario)

    initial_state = {
        "incident_log": scenario_data["LAST 5 LOGS"],
        "all_logs": scenario_data["FULL LOG HISTORY"],
        "recent_changes": scenario_data["RECENT CHANGES"],
        "severity": "",
        "needs_investigation": False,
        "initial_assessment": "",
        "root_cause": "",
        "affected_services": [],
        "mitigation": "",
        "confidence": "",
        "evidence": "",
        "human_approved": False,
        "human_notes": "",
        "action_taken": "",
        "ticket_id": "",
        "stakeholder_update": "",
    }

    thread_id = str(uuid4())
    config = {"configurable": {"thread_id": thread_id}}

    print(f"Thread ID: {thread_id}")
    print("\nRunning incident response analysis...\n")

    graph = build_graph()

    # First invoke — runs supervisor (and investigator if needed), pauses before responder
    graph.invoke(initial_state, config=config)

    # Get state at the interrupt point
    snapshot = graph.get_state(config)
    state = snapshot.values

    print_findings(state)

    # Human-in-the-loop handling
    if state.get("severity") == "critical":
        print("\n⚠️  CRITICAL INCIDENT — human approval required before action is taken")
        print_divider()
        print(f"Severity:          {state['severity']}")
        print(f"Root cause:        {state.get('root_cause', 'unknown')}")
        services = ", ".join(state.get("affected_services", [])) or "unknown"
        print(f"Affected services: {services}")
        print(f"Confidence:        {state.get('confidence', 'unknown')}")
        print_divider()

        approval_input = input("Approve paging on-call and creating P1 ticket? (y/n): ").strip().lower()
        human_approved = approval_input == "y"

        human_notes = ""
        if human_approved:
            human_notes = input("Add notes (optional, press Enter to skip): ").strip()
            print(f"\n[APPROVED] Proceeding with P1 response.")
        else:
            print(f"\n[DENIED] Critical action blocked by human reviewer.")

        graph.update_state(config, {"human_approved": human_approved, "human_notes": human_notes})
    else:
        severity = state.get("severity", "unknown")
        print(f"\n[AUTO-APPROVE] Severity is '{severity}' — auto-approving action and resuming.")
        graph.update_state(config, {"human_approved": True, "human_notes": ""})

    # Resume — runs responder then communicator
    graph.invoke(None, config=config)

    # Get final state
    final_snapshot = graph.get_state(config)
    final_state = final_snapshot.values

    print("\n")
    print_divider("═")
    print("STAKEHOLDER UPDATE")
    print_divider("═")
    print(final_state.get("stakeholder_update", "(no update generated)"))
    print_divider("═")

    print("\n")
    print_divider("─")
    print("DEBUG: Full Final State")
    print_divider("─")
    skip_fields = {"all_logs", "recent_changes"}
    for key, value in final_state.items():
        if key in skip_fields:
            print(f"{key}: <omitted for readability>")
        else:
            print(f"{key}: {value}")
    print_divider("─")


if __name__ == "__main__":
    main()
