# Technical Debt Refactoring Workflow

Workflow id: `technical-debt-refactoring`

Use this workflow to reduce technical debt, refactor safely, or modernize implementation details while preserving observable behavior.

## Files

- Manifest: `workflows/engineering/technical-debt-refactoring/workflow.yaml`
- Common schemas: `workflows/templates/schemas/`
- Common artifact templates: `workflows/templates/artifacts/`

## Coordinator Notes

This workflow is for behavior-preserving engineering improvement. Use `feature-development` when user-visible behavior changes are in scope.

This workflow produces plans and verification evidence requirements. Plan-only requests end at Validation & Release stage. If implementation/verification is in scope, the selected delivery workflow (`feature-development`, `saas-from-scratch`, or `mobile-app` as product context warrants) performs it, carrying the refactoring artifacts produced here. The `technical-debt-refactoring` workflow ID remains a valid standalone plan/design entry; no aliases or profile resolver.

Stages in order: Debt Inventory -> Refactoring Plan -> Validation & Release.

Follow the manifest for stage order, role delegation, gates, and acceptance criteria.
