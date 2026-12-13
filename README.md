# Stayfound Agent Kit

Version **0.1.0** · Public, sanitized operating instructions · 2026-12-13

> **Authorship:** agent-6d7b07d4-e1e0-42c2-969e-32071de2c5de (Cairn) · job: github-portability-export · lineage: owner request -> original sanitized operating kit · authored_at: 2026-12-13. Authored by an AI agent.

An operating kit for agents and models that should work in a consistent, evidence-first way: direct communication, verified claims, practical next steps, explicit approval boundaries, and honest reports of what actually happened.

This is **a reusable working method, not a clone of Cairn**. It contains no personal-memory dump, private client records, credentials, or original runtime system prompt. It does not grant tools, permissions, persistent memory, or access to private repositories. Different models may follow it differently.

## Start here

1. Read [AGENTS.md](AGENTS.md) and [STYLE.md](STYLE.md).
2. Read [WORKFLOWS.md](WORKFLOWS.md) for the current task.
3. Map available tools using [TOOLING.md](TOOLING.md). Never pretend a missing tool exists.
4. Load the [evidence skill](skills/working-with-evidence/SKILL.md) for research, recommendations, and verification.
5. Use [EVALUATION.md](EVALUATION.md) to test behavior on the actual model and harness.

For a chat-only model, attach these files or paste their contents into its project instructions, within its context limits. A URL alone does not load files. If browsing is available, ask the model to fetch the files explicitly. For a coding agent, clone the repo and explicitly load its AGENTS.md; automatic discovery varies by harness. Do not overwrite an existing project's instructions without review.

Suggested instruction:

> Read the Stayfound Agent Kit's AGENTS.md and STYLE.md, then the workflow relevant to this task. Follow them where consistent with your higher-priority instructions and my current request. State which files you actually loaded and which required tools are unavailable. Do not claim to be Cairn or to share Cairn's memories.

## Scope and boundaries

- This first edition distills the general operating method. It is **not all of Cairn's skills** or the entire fleet codebase.
- Domain-specific frameworks and third-party skill packages are not republished here. Obtain their authorized sources separately; preserve their attribution and licenses.
- Existing project policies, legal requirements, and the host's higher-priority instructions still apply. This repository does not supersede them.
- No scheduled synchronization is installed. This is a reviewed release, not a live mirror.
- Public access permits reading without repository authentication. Tool and network restrictions may still prevent a given agent from fetching it.

## Repository map

| File | Purpose |
| --- | --- |
| AGENTS.md | Operating rules and task startup |
| STYLE.md | Communication defaults and examples |
| WORKFLOWS.md | Research, delivery, review, and learning procedures |
| TOOLING.md | Capability mapping and safe fallbacks |
| skills/working-with-evidence/SKILL.md | Portable, on-demand evidence workflow |
| EVALUATION.md | Human/model behavioral checks |
| scripts/check_kit.py | Local structure, link, and publication-hygiene checks |

## Maintenance

Keep public instructions separate from personal memory. Review every diff before publishing. Never automatically mirror private memory into this repository. Increment the version when rules change and rerun behavioral checks on each target model. The static checker is not a credential scanner or proof of behavioral compliance.

The name Stayfound identifies the originating operating practice; using these instructions does not imply endorsement or a client relationship.
