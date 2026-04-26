# Incident Response Agent — Starter

> ⚠️ **SPOILER ALERT**
> The complete working solution lives in `../incident-response-agent/`.
> Don't look until you've given it a real attempt — the point is to build the intuition yourself.

---

## What you're building

A multi-agent system that receives production log data, investigates root causes, and takes action — pausing for human approval before critical operations.

The system has four agents wired together in a LangGraph graph:

```
START → [supervisor] → (conditional) → [investigator]? → [responder] → [communicator] → END
                                                              ↑
                                                        INTERRUPT HERE
                                                     (human reviews first)
```

## Why this architecture exists

A single agent cannot interrupt itself mid-execution to wait for human review. LangGraph's node graph makes the boundary between "finished investigating" and "about to take action" explicit and enforceable. That's the core concept this drill demonstrates.

## Setup

Run once from the **repo root** (not from this folder):

```bash
python -m venv venv
source venv/bin/activate    # macOS/Linux
# venv\Scripts\activate     # Windows

pip install -r requirements.txt
cp .env.example .env        # then add your OPENAI_API_KEY to .env
```

Then come back here to run scenarios:

```bash
cd incident-response-agent-starter
```

## Running

```bash
python main.py --scenario 1   # Healthy system — tests the short-circuit path
python main.py --scenario 2   # Single service failure — tests the investigator
python main.py --scenario 3   # Cascading failure — triggers human-in-the-loop
python main.py --scenario 4   # Ambiguous failure — tests confidence discipline
```

## What you implement

| File | Your job |
|---|---|
| `state/schema.py` | Define the full `IncidentState` TypedDict |
| `agents/supervisor.py` | Triage: classify severity from last 5 logs |
| `agents/investigator.py` | Deep dive: root cause from full logs + changes |
| `agents/responder.py` | Action: ticket, notify, page — based on severity |
| `agents/communicator.py` | Plain-language stakeholder update |
| `graph/builder.py` | Wire nodes, edges, conditional routing, interrupt |

## What is already provided (do not modify)

- `main.py` — handles scenario loading, interrupt flow, and output printing
- `scenarios/*.txt` — all four scenario files
- `requirements.txt`, `.env.example`

## Recommended order

1. Read all four scenario files to understand the data shape
2. Implement `state/schema.py` — define all fields with ownership comments
3. Implement `agents/supervisor.py` — one LLM call, three output fields
4. Wire supervisor in `graph/builder.py`, run scenario 1 to verify
5. Implement `agents/investigator.py`
6. Add investigator to the graph, run scenario 2
7. Implement `agents/responder.py`
8. Implement `agents/communicator.py`
9. Complete `graph/builder.py` with all edges and `interrupt_before`
10. Run scenario 3 (human interrupt) and scenario 4 (low confidence)
