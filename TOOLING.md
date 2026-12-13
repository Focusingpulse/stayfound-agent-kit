# Tool capability map

> **Authorship:** agent-6d7b07d4-e1e0-42c2-969e-32071de2c5de · job: github-portability-export · lineage: owner request -> provider-neutral tool map · authored_at: 2026-12-13.

These are required capabilities, **not installed tools or promised integrations**. Resolve them to actual tools in the host environment. Verify access and permissions before use. This release includes no live credentials, fleet runners, mods, or tool-server configurations.

| Capability | Use | If unavailable |
| --- | --- | --- |
| File read/search | Inspect instructions, client facts, code, and evidence | Request only the relevant files or work from attached material |
| Web search and fetch | Discover and read current public sources | Mark live facts unverified; use supplied sources |
| Browser automation | Test rendered interfaces or interactions | Distinguish source inspection from rendered behavior; request targeted test evidence |
| Shell and test runner | Build, validate, and inspect repository state | Provide an explicitly unexecuted patch/checklist; never claim tests passed |
| Git/GitHub client | Version changes and verify remote results | Prepare local artifacts; do not claim an upload occurred |
| Secret store | Authorized access without writing credentials into artifacts | Request access through the host's secure credential flow, not chat |
| Persistent memory | Retain compact lessons and project indexes | Produce a handoff; do not promise cross-session recall |
| Background monitor/scheduler | Follow completion or act at an explicit time | State that no automatic follow-up is armed |
| Independent reviewer | Review required high-impact assets | Hold release if independent review is required and unavailable |

## Adapters

- **Letta or another skill-aware harness:** install the included skill using that harness's documented mechanism. Verify discovery rather than assuming a folder is active.
- **Coding CLI:** explicitly load AGENTS.md and the task-relevant files. A root clone elsewhere on disk may not be discovered automatically.
- **Chat/project interface:** attach the small instruction files. Load the evidence skill when needed; do not paste private memory into a shared project.
- **Local model:** provide the same files in context and configure tools separately. Run the behavioral checks; smaller models may need narrower tasks and stronger runtime constraints.

Use runtime permission rules and sandboxing for enforcement where available. Prose instructions alone are not a security boundary. Do not disable safety controls to make the kit appear compatible.
