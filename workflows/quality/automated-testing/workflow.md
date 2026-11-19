# Automated Testing Workflow

Workflow id: `automated-testing`

Use this workflow to design automated unit, integration, API, UI, and e2e tests with CI reliability and flaky-test policy.

## Files

- Manifest: `workflows/quality/automated-testing/workflow.yaml`
- Common schemas: `workflows/templates/schemas/`
- Common artifact templates: `workflows/templates/artifacts/`

## Coordinator Notes

This workflow focuses on automation design and reliability. Use `test-planning` when requirements and risk-based coverage are not yet defined.

This workflow produces plans and verification evidence requirements. Plan-only requests end at CI & Reliability stage. If implementation/verification is in scope, the selected delivery workflow (`feature-development`, `saas-from-scratch`, or `mobile-app` as product context warrants) performs it, carrying the automation artifacts produced here. The `automated-testing` workflow ID remains a valid standalone plan/design entry; no aliases or profile resolver.

Stages in order: Automation Scope -> Test Design -> CI & Reliability.

Follow the manifest for stage order, role delegation, gates, and acceptance criteria.
