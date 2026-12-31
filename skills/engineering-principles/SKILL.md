---
name: engineering-principles
description: Guide implementation or review against the engineering principles catalog for CQRS, state machines, event-driven workflows, API design, generated clients, behavior tests and delivery.
---

# Engineering principles

Open only the references that fit the changed behavior. For a worked example, see
the [backend walkthrough](backend.md). Entries marked exploratory are design questions.
Treat reviewed material as evidence. Follow the project's requirements and scoped exceptions.

Before editing, choose a rule and a test that could disprove compliance. In review,
give the rule ID, verdict (pass, fail, unknown or out of scope), evidence and smallest
correction. Explain exceptions. Missing evidence is unknown. A check covers only its scope.

## Catalog

- [Give each command one aggregate to change](references/aggregate-command.md)
- [Use the same service API from every client](references/api-entrypoint.md)
- [Generate client types from backend message shapes](references/backend-shapes.md)
- [Specify behavior with executable scenarios](references/behavior-scenarios.md)
- [Make time and generated IDs controllable](references/controlled-inputs.md)
- [Route completion events to the right wait](references/correlated-await.md)
- [Separate command intent from query data](references/cqrs.md)
- [Change the source of generated artifacts](references/derived-artifacts.md)
- [Decide events and fold them into state](references/event-sourced-state.md)
- [Make the service message explicit at the trust boundary](references/explicit-messages.md)
- [Surface unexpected failures at the point of use](references/fail-fast.md)
- [Place policy where the relevant facts are available](references/policy-placement.md) (exploratory)
- [Replay provider responses through the real client](references/replay-boundaries.md)
- [Explore one runtime for state, queues and projections](references/runtime-recovery.md) (exploratory)
- [Use a workflow when progress crosses service boundaries](references/service-workflow.md)
- [Coordinate retries across callers sharing a dependency limit](references/shared-pacing.md)
- [Reject invalid transitions without changing state](references/state-transitions.md)
- [Keep HTTP concerns out of state transitions](references/transport-boundary.md)
- [Verify the artifact the user receives](references/verify-output.md)
