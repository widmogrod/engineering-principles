# Give each command one aggregate to change

`aggregate-command` · backend, design · proposed

## Scope

A command requests a change governed by a single consistency boundary.

## Implementation

Name the target aggregate and resolve its current state. Use a state machine to decide which transitions are legal for that state and command. Commit the accepted change against the version used to decide it. Delegate changes owned by other aggregates to their own commands.

## Reason

The owner of an invariant can reject a stale or illegal decision without guessing what another service has already committed.

## Exceptions

An aggregate may contain many entities. Changing several line items together is appropriate when one order owns the invariant. A creation command can start from absent state.

## Review

Identify the one state and version that justify the write. If two writers race, can a stale decision still commit? Which other owners does the handler mutate?

## Example task

Let an editor change three pages in a draft booklet. Published booklets are immutable.

## Pass

ReviseBooklet targets one booklet and edits its pages together. If publication wins the version race, the command reloads and rejects the revision.

## Fail

The handler checks draft status once, then writes the pages individually even after a concurrent publish succeeds.

## Related

- [Reject invalid transitions without changing state](state-transitions.md)
- [Use a workflow when progress crosses service boundaries](service-workflow.md)
- [Decide events and fold them into state](event-sourced-state.md)
