# Make time and generated IDs controllable

`controlled-inputs` · design, testing · proposed

## Scope

A decision or a replayable transition depends on current time or a newly allocated identity.

## Implementation

Supply the instant and identity as values or narrow dependencies. Capture one instant per decision and use it throughout.

## Reason

Reading the clock twice can put the guard and the recorded outcome on opposite sides of a deadline.

## Exceptions

Elapsed-time telemetry outside the decision can use the system clock directly.

## Review

Find a deterministic test exactly at the deadline. Can you repeat it with the same IDs and no sleeps or global patches?

## Example task

Implement invitation acceptance. An invitation expires at its deadline. Record the acceptance time and a new membership ID on success.

## Pass

A fixed clock at the deadline produces rejection. A supplied earlier instant and ID produce an exact, repeatable membership.

## Fail

The test sleeps until the invitation should expire and checks only that a randomly generated ID is nonempty.

## Related

- [Reject invalid transitions without changing state](state-transitions.md)
