# Integration Development Workflow

Workflow id: `integration-development`

Use this workflow to design and deliver an integration with an external system, API, SaaS, data provider, or partner service.

## Files

- Manifest: `workflows/engineering/integration-development/workflow.yaml`
- Common schemas: `workflows/templates/schemas/`
- Common artifact templates: `workflows/templates/artifacts/`

## Coordinator Notes

This workflow emphasizes external constraints, contracts, credentials, failure handling, idempotency, and operational readiness.

This workflow produces plans and verification evidence requirements. Plan-only requests end at Testing, Release & Operations stage. If implementation/verification is in scope, the selected delivery workflow (`feature-development`, `saas-from-scratch`, or `mobile-app` as product context warrants) performs it, carrying the integration artifacts produced here. The `integration-development` workflow ID remains a valid standalone plan/design entry; no aliases or profile resolver.

Stages in order: Integration Discovery -> Contract & Failure Design -> Testing, Release & Operations.

Follow the manifest for stage order, role delegation, gates, and acceptance criteria.
