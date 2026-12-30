# Separate command intent from query data

`cqrs` · backend, contracts · proposed

## Scope

A service exposes operations that change state and operations that retrieve information.

## Implementation

Give the service separate Command and Query entry points. Model commands as a discriminated union of named intentions with variant-specific fields. Give queries serializable, typed filters, ordering and pagination, or a tagged union for distinct read shapes. Handle every supported variant explicitly. A query never advances business state.

## Reason

The caller can see the effect of an operation from its message. A query can be repeated or used to build a view without triggering a business action.

## Exceptions

A command can return the resulting state. CQRS alone requires neither separate databases nor event sourcing.

## Review

Trace a read twice and inspect business writes. Add a command variant and identify the exhaustive match or test that would expose a missing handler.

## Example task

Let users list unread alerts and acknowledge selected alerts.

## Pass

Query accepts an unread filter and cursor. Command handles AcknowledgeAlert with a required alert ID. Repeating the list leaves all alerts unread.

## Fail

Query accepts markSeen=true and acknowledges each alert as the page is fetched.

## Related

- [Give each command one aggregate to change](aggregate-command.md)
- [Decide events and fold them into state](event-sourced-state.md)
- [Generate client types from backend message shapes](backend-shapes.md)
