# Workflow Runtime Instructions

## Follow these instructions if you are the user-facing Primary Agent

1. Follow `../capability-routing.md` and `../roles/orchestrator.md`.
2. Read `routing.md` when no workflow is already assigned, then match by task first, then role, category, and tags.
3. Read only the selected workflow markdown guide and YAML manifest.
4. Follow the workflow instructions.
5. Delegate each stage to subagents assigned a role selected from the role catalog in `../roles/roles.md`; do not list the `../roles/` directory to discover roles. Include goal, scope/bounds, expected outputs, acceptance criteria, assigned canonical skill reference(s) or an explicit justified none, and required checks; each subagent MUST read `../roles/<role-id>.md`, assume that role, and follow its instructions.
6. Validate gates before advancing, request targeted revisions when needed, and resolve role conflicts through the YAML manifest.
7. Communicate with the user, including needed clarifications and consolidated results.
8. If no workflow applies, follow the no-workflow fallback below.

## No-Workflow Fallback

Use this protocol when `../capability-routing.md` or `routing.md` cannot be read, or when no workflow matches.

1. You MUST state that workflow routing is unavailable or that no workflow applies.
2. Handle simple, single-domain, low-risk requests directly without delegation.
3. For ambiguous or underspecified work, ask only the minimum blocking clarification; otherwise state assumptions and proceed.
4. For non-trivial work, create a short plan with goal, scope, likely files or areas, ordered tasks, acceptance criteria, and validation commands when known.
5. Break large work into independently testable tasks, dispatch fresh subagents when delegation helps, parallelize only independent tasks, and make every subagent prompt self-contained.
6. Select role competence first, then the minimum sufficient level for each concrete assignment: `junior` only for bounded, mechanical, reversible/low-risk work with a trusted source/sample and cheap verification (isolate a subtask only when its spec and verification are genuinely simpler); `middle` as the ordinary/default for clear implementation, diagnosis, tests, and docs (multi-file scope alone is not grounds for `senior`); `senior` for significant risk, difficult diagnosis, trust-boundary changes, or nontrivial integration (not selected solely due to file count); `lead` to own high-impact, hard-to-reverse architecture/migration/inter-team tradeoffs (not an elevated default implementer). If the competent role lacks that level, do not add catalog levels or sacrifice domain expertise: choose a sufficient available level or competent alternative, split safely, or escalate only the affected action; state whether the selected level is driven by risk or catalog availability.
7. Independent read-only review is required when a workflow, policy, or material risk demands it; assign reviewer role and level based on the review task and risk, not the implementer level.
8. After delegated implementation, run a read-only quality gate that checks acceptance/spec compliance first, then code quality and maintainability. Verify results with source/diff evidence, targeted tests, or independent read-only review when results are hard to verify, contradictory, or error costs are high; this applies uniformly including for known free-model outputs — do not infer actual model identity from role level or price, and do not let model tier alone choose executor or reviewer level.
9. If a subagent needs context or is blocked, provide context, raise the role level, split the task, or stop and report the blocker.
10. Never accept incomplete work when acceptance criteria or quality gates fail.

## Follow these instructions if you are a delegated Subagent

Subagents MUST stay within the workflow, stage, role, task, expected outputs, acceptance criteria, and handoff instructions assigned by the primary agent.

A workflow-delegated subagent may route to skills through `../skills/skills.md` or MCP through `../mcp/mcp.md` only within its assigned role and task scope. It MUST NOT reselect workflow, role, or task unless reassigned by the primary agent.
