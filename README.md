# Multi-Agent Drill — Incident Response

A teaching project demonstrating why multi-agent architecture is structurally necessary for production incident response.

## Repo structure

```
multi-agent-drill/
├── requirements.txt                 ← shared — install once at the root
├── .env.example                     ← shared — one API key for both projects
├── incident-response-agent/         ← complete working solution (instructor reference)
└── incident-response-agent-starter/ ← student version with stubs to implement
```

**Students work in `incident-response-agent-starter/`.**
The solution in `incident-response-agent/` is a spoiler — don't open it until you've tried.

## The core argument

A single agent loop cannot pause mid-execution to wait for human approval before taking an irreversible action (paging on-call, creating a P1 ticket). LangGraph's `interrupt_before` mechanism makes that boundary explicit and enforceable — but only because the investigation and the action are separate nodes, which requires separate agents.

## Scenarios

| # | Name | What it tests |
|---|---|---|
| 1 | Healthy system | Short-circuit routing — investigator is skipped |
| 2 | Single service failure | Root cause correlation with recent changes |
| 3 | Cascading JWT failure | Human-in-the-loop interrupt for critical severity |
| 4 | Ambiguous failure | Confidence discipline — communicator must not invent a cause |

## Quick start (students)

```bash
git clone https://github.com/ohadbentzvi-cmd/multi-agent-drill.git
cd multi-agent-drill
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # add your OPENAI_API_KEY to .env
cd incident-response-agent-starter
python main.py --scenario 1
```
