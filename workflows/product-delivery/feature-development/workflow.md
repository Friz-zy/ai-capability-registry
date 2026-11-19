# Feature Development Workflow

Use this workflow when the user wants to add, change, or improve functionality in an existing product.

## Files

- Manifest: `workflows/product-delivery/feature-development/workflow.yaml`
- Common schemas: `workflows/templates/schemas/`
- Common artifact templates: `workflows/templates/artifacts/`

## Coordinator Notes

This workflow follows specification-driven delivery: **Specification** (Discovery & Requirements, UX/UI Design) -> **Plan** (Architecture & Planning, Development Planning, QA & Testing) -> **Implementation** -> **Verification** -> **Release** (conditional on scope) -> **Support** (only when release executed).

This workflow is shorter than new-product workflows, but regression risk is higher because existing users, systems, data, APIs, and design patterns may already exist. Preserve existing product and codebase constraints unless the user explicitly asks to change them.

### Stage Grouping (Specification-Driven Delivery Contract)

| Phase | Stages | Exit Conditions |
|-------|--------|-----------------|
| **Specification** | Discovery & Requirements, UX/UI Design | Specification-only scope terminates after UX/UI Design gate; produces feature_spec, user_stories, acceptance criteria |
| **Plan** | Architecture & Planning, Development Planning, QA & Testing | Plan-only scope terminates after QA & Testing gate; produces implementation_plan, task_breakdown, test_plan, verification_evidence_requirements. No implementation_changes, test_results, or release artifacts. |
| **Implementation** | Implementation | Only when agreed scope includes implementation; produces implementation_changes |
| **Verification** | Verification | Only when agreed scope includes implementation+verification; produces test_results, regression_results, verification_evidence |
| **Release** | Release & Deployment | Only when agreed scope includes release and Verification succeeded; produces release_plan, rollout_strategy, rollback_plan, release_notes. Otherwise workflow terminates after Verification with no release artifacts. |
| **Support** | Support, Analytics & Iteration | Only when release was executed and follow-up is separately in scope; produces analytics_plan, feedback_summary_plan, follow_up_backlog. Skipped for plan-only and no-release routes. |

Scope-driven exits (authored text, not a conditional executor):
- **Specification only**: terminates after UX/UI Design gate
- **Plan only**: terminates after QA & Testing gate (Plan phase exit)
- **Implementation + Verification**: runs Implementation -> Verification, terminates after Verification gate
- **Full delivery**: runs all stages through Release gate
- **Support**: only when release was executed and follow-up separately in scope

UX/UI Design applicability: when feature_spec documents no UX impact, the UX/UI Design stage records that disposition and produces no UX artifacts. Downstream stages (Architecture & Planning, Development Planning, Implementation) consume feature_spec directly for UX disposition; they do not require placeholder UX artifacts.

Use staged parallel delegation inside each stage, then validate outputs against the manifest acceptance criteria before continuing.
