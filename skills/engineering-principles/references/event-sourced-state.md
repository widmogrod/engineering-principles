# Decide events and fold them into state

`event-sourced-state` · backend, event-sourcing · proposed

## Scope

An aggregate uses event sourcing and its history must explain the current state.

## Implementation

Decide events from the command and prior state. Append accepted facts to the aggregate stream at the expected version. Use the same deterministic apply function for live updates and replay. Feed query projections from committed changes or update them in the append transaction.

## Reason

A second write path can make a successful response disagree with replay. A projection should be recoverable from its declared inputs.

## Exceptions

Snapshots can shorten replay. An idempotent command may yield no new facts. A projection combining multiple streams needs all relevant inputs and a defined ordering or merge rule.

## Review

Replay a stream from empty state and compare with the command result. Rebuild the view and compare its visible fields. Does replay avoid calling external services?

## Example task

Add a publication timestamp to a booklet and its catalog listing.

## Pass

BookletPublished records the chosen instant once. Both live application and replay use that value. Rebuilding the listing tomorrow preserves it.

## Fail

The command updates the listing directly. The replay function assigns today's date whenever it sees BookletPublished.

## Related

- [Separate command intent from query data](cqrs.md)
- [Make time and generated IDs controllable](controlled-inputs.md)
- [Explore one runtime for state, queues and projections](runtime-recovery.md)
