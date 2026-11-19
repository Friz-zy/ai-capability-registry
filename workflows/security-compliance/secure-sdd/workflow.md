# Secure SDD Workflow

Workflow id: `secure-sdd`

Use this full workflow when explicitly requested or when an actual material trust-boundary or security-enforcement change needs independent specification and policy disposition. Ordinary reversible implementation and unchanged-scope verification use a shorter assess, implement, test, and review path.

## Files

- Manifest: `workflows/security-compliance/secure-sdd/workflow.yaml`
- Common schemas: `workflows/templates/schemas/`
- Common artifact templates: `workflows/templates/artifacts/`

## Coordinator Notes

This is a standalone workflow with no portable-guidance, provider, or model dependency.

The canonical sequence is strict: SPECIFY, CLARIFY, INDEPENDENT SPEC REVIEW, PLAN, conditional ARCHITECTURE REVIEW, CHECKLIST, TASKS, VERIFICATION PLAN, ANALYZE, IMPLEMENT, ADVERSARIAL TEST, DETERMINISTIC VERIFY, risk-based SECURITY REVIEW, FINAL INDEPENDENT REVIEW, CONVERGE, and POLICY GATE.

Use `threat-modeling` as an explicit escalation when the change introduces or changes assets, trust boundaries, attacker capabilities, or attack paths. Use `security-review` as an explicit escalation when risk-based implementation security review is required. Neither escalation replaces the required Secure SDD policy gate.

Before PLAN and again in ANALYZE before IMPLEMENT, fresh read-only reviewers assess whether untrusted-content, prompt-injection, dependency provenance, quarantine, integrity, sandbox, and privilege risks apply to the actual scope. Record non-applicable topics without demanding unrelated evidence. ANALYZE reviewers must be disjoint from IMPLEMENT roles and must record material findings, a risk classification, and unresolved conditions. Uncertainty about a material required condition blocks only its dependent action; optional historical provenance missing from a user-authorized, isolated local-image test is recorded as unknown, not escalated into an extra gate. Each conditional ARCHITECTURE REVIEW and SECURITY REVIEW emits exactly one result artifact with status `reviewed`, `escalated`, or `not_applicable` and the fields required for that status. FINAL INDEPENDENT REVIEW consumes the implementation change summary, adversarial and regression evidence, deterministic verification, risk assessment, and conditional review results.

Review snapshots hold only dependent decisions: continue independent investigation, implementation, and safe verification in a successor candidate while review runs. Re-review material changes to the reviewed claims, not every unrelated edit. For missing historical evidence, check whether it applies to the current action and obtain current equivalent evidence where possible; never invent history or claim that a required gate passed. Defer only the affected feature or execution when no compliant route remains, and present the operator with a concrete alternative and the exact unresolved condition.

ARCHITECTURE REVIEW assigns only non-implementer reviewers. Its result assesses the architecture, infrastructure, sandbox and privilege boundaries, and dependency provenance or lock integrity that actually apply; record non-applicable topics. Escalate uncertainty only when a material required condition depends on it. A local image's unavailable historical layer provenance alone does not trigger this review for an explicitly authorized, test-only run with verified isolation.

On deterministic verification failure, DETERMINISTIC VERIFY emits failed verification evidence and an exception request, not an exception decision. The failure is blocking and returns work to remediation and re-verification; it cannot be waived by a HUMAN authority, CONVERGE, or POLICY GATE. A HUMAN disposition is permitted only for an explicitly classified residual risk that remains after remediation and fresh independent re-review. A rejection returns the work to remediation.

Follow the manifest for stage order, role separation, reviewer independence, human escalation, gates, and acceptance criteria.
