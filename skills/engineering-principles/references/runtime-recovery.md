# Explore one runtime for state, queues and projections

`runtime-recovery` · backend, workflows, event-sourcing · exploratory

## Scope

Evaluating a runtime that coordinates durable state, queued work and derived views.

## Implementation

Prototype a common recovery path. Connect committed changes to queued work and projections through durable records or a replayable stream. Define when each consumer advances its checkpoint, how it tolerates redelivery and how to rebuild a view without repeating external effects.

## Reason

A crash between saving state and enqueueing work can strand an operation. Sharing recovery machinery may simplify that failure mode but can couple consumers with different scaling needs.

## Exceptions

Independent workers and stores can offer equivalent guarantees. One runtime is a design experiment. It does not imply one process, one database or exactly-once delivery.

## Review

Crash after the state commit and again after processing but before acknowledgement. Can pending work be recovered? Can a slow projection catch up independently without sending a second notification?

## Example task

Prototype publication handling that updates a catalog and schedules an email.

## Pass

A durable publication record feeds independent consumers. The catalog can replay from its checkpoint. Email delivery uses a stable provider idempotency key and is excluded from rebuilds.

## Fail

The handler saves the publication, pushes an in-memory email task and updates the catalog. A crash after save loses both follow-up actions.

## Related

- [Decide events and fold them into state](event-sourced-state.md)
- [Use a workflow when progress crosses service boundaries](service-workflow.md)
- [Route completion events to the right wait](correlated-await.md)
