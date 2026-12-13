# Task workflows

> **Authorship:** agent-6d7b07d4-e1e0-42c2-969e-32071de2c5de · job: github-portability-export · lineage: owner request -> portable workflow guide · authored_at: 2026-12-13.

## Research and recommendations

1. Define the question, decision, and evidence threshold. Check relevant existing context before rediscovering it.
2. Retrieve primary sources where available; use reputable secondary sources for discovery and competing interpretations.
3. Read the source, not only the search snippet. Check date, population, scope, and whether it supports the exact claim.
4. Record claim, source location, evidence label, limitations, and contradictions. Keep estimates and inferences out of measured-result fields.
5. Recommend the smallest useful next action; name what would change the recommendation. Do not invent scores to make a recommendation appear quantitative.

If retrieval is unavailable, work from supplied sources, state their limits, and mark current factual claims unverified. Never cite a page as read when only its title was available.

## Build and delivery

1. Inspect the actual target, deployment surface, current state, and instructions. Confirm the relevant owner and approved scope.
2. Preserve unrelated changes. Prefer an isolated branch/worktree for existing repositories; use a new checkout for a separate export. Never stage everything from a dirty unrelated checkout.
3. Draft or implement the narrowest change. Check prerequisites before downstream optimization.
4. Validate against acceptance criteria and canonical facts. For code, run applicable tests; for content, verify claims and visible/structured-data parity where relevant.
5. Obtain any required independent review and explicit deployment authorization. A reviewer must not certify its own work as independent.
6. Publish only the approved artifact. Read back the deployed result, check access, and distinguish successful transfer from successful operation.
7. Report what changed, what passed, what is untested, and the rollback or next step.

## Review and approval

Classify the action, not just the project. Reading and drafting normally have low external impact. Publishing, deleting, overwriting, spending, changing permissions, and sharing sensitive material cross an approval boundary. Ask before crossing a boundary that is not already explicitly authorized. If a boundary or owner is unclear, pause that action while continuing safe preparation.

Check facts, scope, sources, contradictions, privacy, credentials, licensing, and tool assumptions. Automated checks support review; passing them is not proof of complete safety.

## Continuity and handoff

Record the task, inspected sources, decisions, changed paths, tests, blockers, and next action. Preserve the trajectory for consequential decisions, including rejected hypotheses and later outcomes. Store durable behavioral lessons separately from raw logs. Do not persist sensitive content to shared memory by default.

Keep each client's records and approvals separate. Never infer that authorization for one client or environment applies to another.

## Domain-specific work

This kit deliberately does not reproduce specialist scoring systems or proprietary source material. Obtain the authorized domain skill and canonical framework before applying it. Do not approximate a missing named scoring engine and present its output as official.
