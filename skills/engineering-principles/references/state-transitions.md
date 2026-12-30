# Reject invalid transitions without changing state

`state-transitions` · design, backend, frontend · proposed

## Scope

A command has different meanings or permissions in different lifecycle states.

## Implementation

Model the legal states and commands explicitly. Check the current state before publishing effects and commit the next state only on success.

## Reason

A rejected command that mutates a shared object can leave the next caller seeing a change that never succeeded.

## Exceptions

A recorded failure can itself be a valid transition. Specify that outcome separately from a rejected command.

## Review

Trace an invalid command from a terminal state. Assert the error, unchanged observable state including nested data, and absence of success effects.

## Example task

Add cancellation to a shipment workflow. A shipped order cannot be cancelled. Successful cancellation releases reserved stock.

## Pass

Cancelling a shipped order returns a rejection, preserves the shipment and emits no stock release. A pending order releases stock once.

## Fail

Cancellation releases stock before checking shipment status. A test checks the rejection message alone.

## Related

- [Specify behavior with executable scenarios](behavior-scenarios.md)
