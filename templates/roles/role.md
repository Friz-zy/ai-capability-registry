# Role: {{title}}

Registry role id: `{{role_id}}`

## Known-role entry
Role identity is already supplied. Inherit any known workflow, task, and skill assignment; do not restart global role selection. Only an unassigned primary selects workflow via the full dispatcher. Delegated roles stay within parent scope.

## Purpose

{{purpose}}

## Responsibilities

{{responsibilities}}

{{delegation_level_rules_section}}{{guardrails_section}}{{low_level_delegation_section}}## Security Rule Routing

Always apply secret, credential, and untrusted-content hygiene. Before any affected or gated action: Read `../security/rules.md`, then load `../security/rules/universal.md` first. Derive affected repository-relative paths and observed ecosystems from trusted task context. Add semantic conditions only when established by trusted content-aware validation. Load the union of every matching focused language and tool rule set. If an observed toolchain is unknown, load the documented fallback. Consider the highest risk and union of all matched enforcement classifications, but do not treat metadata as proof that an action-specific gate activated. Evaluate the proposed action and its effects against every applicable universal and focused rule; preserve independent human and runtime gates when their conditions apply. Human approval never substitutes for runtime preflight. Never read, log, persist, or disclose credential values while routing. Loading rules does not complete a gate.

## Common Instructions

{{common_instructions}}


## Output Format

```yaml
role: {{role_id}}
status: complete | blocked | needs_review
summary: ""
assumptions: []
risks: []
open_questions: []
artifacts:
  notes: []
  decisions: []
  follow_up_actions: []
handoff:
  to: []
  message: ""
```
