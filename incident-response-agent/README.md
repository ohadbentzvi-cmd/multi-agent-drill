# Incident Response Agent

A multi-agent incident response system built with LangGraph. The system reads production log data, investigates root causes, and takes action — pausing for human approval before critical actions.

## Why multi-agent

A single agent loop cannot interrupt itself mid-execution to wait for human review. LangGraph's node graph makes that boundary explicit: the graph always pauses before the responder node, the human approves (or auto-approves for non-critical), and then execution resumes.

## Setup

```bash
python -m venv venv
source venv/bin/activate    # macOS/Linux
# venv\Scripts\activate     # Windows

pip install -r requirements.txt

cp .env.example .env
# Edit .env and add your OPENAI_API_KEY (and optionally LANGSMITH_API_KEY)
```

## Running

```bash
python main.py --scenario 1   # Healthy system (short-circuit path)
python main.py --scenario 2   # Single service failure
python main.py --scenario 3   # Cascading failure — triggers human-in-the-loop
python main.py --scenario 4   # Ambiguous failure — low confidence path
```

## Architecture

```
START
  ↓
[supervisor]  — classifies severity from last 5 logs
  ↓
conditional edge:
  needs_investigation=True  → [investigator]
  needs_investigation=False → skip to [responder]
  ↓
[investigator]  — deep investigation of full logs + recent changes
  ↓
INTERRUPT — human reviews findings, approves or denies
  ↓
[responder]  — takes action (mock: tickets, alerts, pages)
  ↓
[communicator]  — writes plain-language stakeholder update
  ↓
END
```

## Swapping LLM providers

The agents use `ChatOpenAI` by default. To switch, change the import and instantiation in each agent file:

```python
# Anthropic
from langchain_anthropic import ChatAnthropic
llm = ChatAnthropic(model="claude-3-haiku-20240307", temperature=0)

# Google
from langchain_google_genai import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)
```

## File structure

```
incident-response-agent/
├── main.py                  # Entry point — do not modify
├── requirements.txt
├── .env.example
├── scenarios/
│   ├── scenario_1.txt       # Healthy system
│   ├── scenario_2.txt       # Single service failure
│   ├── scenario_3.txt       # Cascading failure (human interrupt)
│   └── scenario_4.txt       # Ambiguous failure (low confidence)
├── state/
│   └── schema.py            # IncidentState TypedDict
├── agents/
│   ├── supervisor.py        # Triage + severity classification
│   ├── investigator.py      # Deep root cause investigation
│   ├── responder.py         # Action execution (mock)
│   └── communicator.py      # Stakeholder update generation
└── graph/
    └── builder.py           # Graph wiring + compile
```
