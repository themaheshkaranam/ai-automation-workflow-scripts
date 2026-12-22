"""AI-automation workflow helpers for workforce operations.
Human-in-the-loop: scripts classify and draft; leaders decide.
Run: python automation.py
"""
import re
from dataclasses import dataclass

@dataclass
class Intake:
    title: str
    text: str
    priority: str = "Normal"
    actions: tuple = ()

KEYWORDS = {"urgent": "High", "escalation": "High", "sla": "High", "governance": "Normal", "partner": "Normal"}

def triage(title, text):
    low = (title + " " + text).lower()
    priority = next((v for k, v in KEYWORDS.items() if k in low), "Normal")
    actions = tuple(re.findall(r"(?:action|todo|owner)[:\-]\s*([^.;\n]+)", text, flags=re.I))
    return Intake(title, text, priority, actions)

def summary(items):
    lines = ["# Governance summary"]
    for i in items:
        lines.append(f"- [{i.priority}] {i.title} | actions: {', '.join(i.actions) or 'none captured'}")
    return "\n".join(lines)

if __name__ == "__main__":
    sample = [triage("Partner SLA review", "Urgent SLA risk. Action: confirm recovery plan. Owner: MSP lead"), triage("Global delivery update", "Governance checkpoint. Todo: share dashboard")]
    print(summary(sample))
