# Surface unexpected failures at the point of use

`fail-fast` · verification, workflows · proposed

## Scope

An operation fails during development or agent-driven execution.

## Implementation

Stop the affected operation and propagate the cause with enough context to identify the failing step. Make the failure visible to the caller or workflow supervisor. Introduce recovery for a named condition only after specifying the outcome and a test. Represent expected domain rejections explicitly so higher-level logic can choose the next action.

## Reason

A catch-all fallback can make a broken implementation look successful to the agent evaluating it.

## Exceptions

A documented domain outcome can select a normal branch. Independent operations may continue when the failed operation is isolated and its failure is recorded.

## Review

Inject an unexpected error. Does the caller see the failed step and cause, and do dependent effects stop? Inject an expected rejection and verify the intended branch.

## Example task

A reservation workflow offers a waitlist when inventory is exhausted. The inventory reader can also fail to decode stored data.

## Pass

SoldOut triggers the waitlist offer. A decoding error fails the reservation step with its cause. Tests inject both conditions and check whether an offer was sent.

## Fail

The inventory reader logs any exception and returns zero availability. Corrupt inventory triggers a waitlist offer and the workflow reports success.

## Related

- [Use a workflow when progress crosses service boundaries](service-workflow.md)
- [Coordinate retries across callers sharing a dependency limit](shared-pacing.md)
