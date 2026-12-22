# AI Automation Workflow Scripts

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![AI](https://img.shields.io/badge/AI-Automation-7c3aed?style=for-the-badge) ![People decide](https://img.shields.io/badge/People-Decide-22c55e?style=for-the-badge)

I use these Python scripts to triage intake, pull out actions and draft governance summaries. The scripts help me move faster. People still make the final decision.

Run it with `python automation.py`.

```mermaid
flowchart LR
 A[Intake] --> B[AI triage] --> C{Priority} -->|High| D[Escalate] --> E[Governance summary]
 C -->|Normal| F[Partner queue] --> E
 E --> G[Leader decision]
```

My website is [maheshkaranam.com](https://maheshkaranam.com). I also write on [LinkedIn](https://www.linkedin.com/in/maheshkaranam/).
