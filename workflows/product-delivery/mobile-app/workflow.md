# Mobile App Workflow

Use this workflow when the user wants to build an iOS, Android, Flutter, React Native, native, cross-platform, or mobile-first app.

## Files

- Manifest: `workflows/product-delivery/mobile-app/workflow.yaml`
- Common schemas: `workflows/templates/schemas/`
- Common artifact templates: `workflows/templates/artifacts/`

## Coordinator Notes

This workflow follows specification-driven delivery: **Specification** (Discovery & Requirements, UX/UI Design) -> **Plan** (Architecture & Planning, Development Planning, QA & Testing) -> **Implementation** -> **Verification** -> **Release** (conditional on scope) -> **Support** (only when release executed).

This workflow adds platform decisions, offline behavior, push notifications, app permissions, store review, signing, and limited rollback constraints. Do not treat mobile releases like web releases.

### Stage Grouping (Specification-Driven Delivery Contract)

| Phase | Stages | Exit Conditions |
|-------|--------|-----------------|
| **Specification** | Discovery & Requirements, UX/UI Design | Specification-only scope terminates after UX/UI Design gate; produces PRD, platform_scope, mobile_user_flows, UI states, acceptance criteria |
| **Plan** | Architecture & Planning, Development Planning, QA & Testing | Plan-only scope terminates after QA & Testing gate; produces implementation_plan, task_breakdown, mobile_test_plan, verification_evidence_requirements. No implementation_changes, test_results, or release artifacts. |
| **Implementation** | Implementation | Only when agreed scope includes implementation; produces implementation_changes |
| **Verification** | Verification | Only when agreed scope includes implementation+verification; produces test_results, regression_results, verification_evidence |
| **Release** | Release & Deployment | Only when agreed scope includes release and Verification succeeded; produces mobile_release_plan, store_submission_plan, rollout_strategy, rollback_constraints, release_notes. Otherwise workflow terminates after Verification with no release artifacts. |
| **Support** | Support, Analytics & Iteration | Only when release was executed; produces analytics_plan, store_feedback_plan, crash_monitoring_plan, iteration_backlog. Skipped for plan-only and no-release routes. |

Scope-driven exits (authored text, not a conditional executor):
- **Specification only**: terminates after UX/UI Design gate
- **Plan only**: terminates after QA & Testing gate (Plan phase exit)
- **Implementation + Verification**: runs Implementation -> Verification, terminates after Verification gate
- **Full delivery**: runs all stages through Release gate
- **Support**: only when release was executed

Use staged parallel delegation inside each stage, then validate outputs against the manifest acceptance criteria before continuing.
