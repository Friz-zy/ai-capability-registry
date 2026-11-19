# Performance Testing Workflow

Workflow id: `performance-testing`

Use this workflow to define load profiles, run performance scenarios, identify bottlenecks, estimate capacity, and plan optimization.

## Files

- Manifest: `workflows/quality/performance-testing/workflow.yaml`
- Common schemas: `workflows/templates/schemas/`
- Common artifact templates: `workflows/templates/artifacts/`

## Coordinator Notes

This workflow supports both plan-only and explicit execution routes. It distinguishes scenario plans and plausible hypotheses from actual measured results; execution is only when explicitly in scope and within applicable runtime preflight. Does not imply production load authorization. Keep load/stress as an independent route.

Scope agreement at Load Profile stage determines the route:
- **Plan-only**: Load Profile -> Scenarios & Bottleneck Hypotheses -> Optimization Plan (from hypotheses and capacity estimates) -> terminates
- **Execution**: Load Profile -> Scenarios & Bottleneck Hypotheses -> Environment Readiness Check -> Execution & Measurement -> Optimization Plan (from measured results) -> terminates

### Stage Grouping

| Phase | Stages | Exit Conditions |
|-------|--------|-----------------|
| **Profile & Plan** | Load Profile, Scenarios & Bottleneck Hypotheses | Plan-only scope proceeds to Optimization Plan using hypotheses/estimates; execution scope proceeds to Readiness |
| **Readiness** | Environment Readiness Check | Only when execution in scope; produces readiness_report, scope_readiness (go/no-go). This is a workflow coordinator checkpoint, not the security/rules runtime preflight. |
| **Execution** | Execution & Measurement | Only when execution in scope and readiness gate passed; produces measured_results, hypothesis_validation, capacity_measured, bottleneck_evidence. Measured results appear only when this stage ran; plan-only routes do not reach this stage. |
| **Optimization** | Optimization Plan | Runs in both routes; plan-only consumes hypotheses/estimates, execution consumes measured results. Produces optimization_plan prioritized by evidence source with clear labeling. |

Scope-driven exits:
- **Plan-only**: Load Profile -> Scenarios & Bottleneck Hypotheses -> Optimization Plan (from hypotheses) -> terminates
- **Full execution**: Load Profile -> Scenarios & Bottleneck Hypotheses -> Environment Readiness Check -> Execution & Measurement -> Optimization Plan (from measured results) -> terminates

Execution-only artifacts (`measured_results`, `hypothesis_validation`, `capacity_measured`, `bottleneck_evidence`) are consumed by Optimization Plan only if the Execution stage actually ran; otherwise Optimization Plan uses hypotheses and labeled estimates with no placeholder results or required missing inputs.

Before each actual load run, the primary must independently complete the action-time security router/universal/focused assessment and runtime preflight immediately before execution; if the boundary is unavailable, do not run. Coordinator scope approval is separate from HUMAN approval. Workflow approval does not establish isolation. Non-production/explicit-target limits maintained; no production load authorization by default.

Follow the manifest for stage order, role delegation, gates, and acceptance criteria.
