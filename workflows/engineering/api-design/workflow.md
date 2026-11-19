# API Design Workflow

Workflow id: `api-design`

Use this workflow to design an API contract, authentication model, error model, pagination, versioning, and consumer documentation.

## Files

- Manifest: `workflows/engineering/api-design/workflow.yaml`
- Common schemas: `workflows/templates/schemas/`
- Common artifact templates: `workflows/templates/artifacts/`

## Coordinator Notes

This workflow should align providers and consumers before implementation. Use `integration-development` when the dominant work is connecting to an external system.

This workflow produces plans and verification evidence requirements. Plan-only requests end at Validation & Documentation stage. If implementation/verification is in scope, the selected delivery workflow (`feature-development`, `saas-from-scratch`, or `mobile-app` as product context warrants) performs it, carrying the API design artifacts produced here. The `api-design` workflow ID remains a valid standalone plan/design entry; no aliases or profile resolver.

Stages in order: Requirements & Contract Scope -> Contract Design -> Validation & Documentation.

Follow the manifest for stage order, role delegation, gates, and acceptance criteria.
