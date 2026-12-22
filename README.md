# 🤖 AI Automation Workflow Scripts

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![AI](https://img.shields.io/badge/AI-Automation-7c3aed?style=for-the-badge) ![Human in loop](https://img.shields.io/badge/Human--in--the--Loop-Yes-22c55e?style=for-the-badge)

Python helpers for workforce operations: intake triage, action extraction, governance summaries. **Scripts classify and draft; leaders decide.**

## ▶ Run
```bash
python automation.py
```

## 🔁 Workflow
```mermaid
flowchart LR
 A[Intake] --> B[AI Triage] --> C{Priority?} -->|High| D[Escalate] --> E[Governance Summary]
 C -->|Normal| F[Partner Queue] --> E
 E --> G[Leader Decision]
```

🌐 [maheshkaranam.com](https://maheshkaranam.com) · 💼 [LinkedIn](https://www.linkedin.com/in/maheshkaranam/)
