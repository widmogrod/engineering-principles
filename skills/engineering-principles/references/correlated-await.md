# Route completion events to the right wait

`correlated-await` · backend, workflows, messaging · proposed

## Scope

A workflow suspends until an event arrives and several runs or steps may await the same event type.

## Implementation

Send the workflow run ID as correlationId on the initiating command and propagate it through completion event metadata. Route by correlationId and expected event type. If the run can have multiple matching waits, also match a job, step or callback ID. Record consumption so a duplicate cannot advance a later step.

## Reason

An aggregate ID names the resource. A correlation ID links work across services. A delivery ID identifies a particular event. Two runs may process the same resource and one run may receive multiple events.

## Exceptions

A callback engine may use a unique callback token that resolves directly to a specific pending wait. A correlation ID alone is neither a deduplication key nor proof of identity.

## Review

Interleave two runs for the same resource. Deliver B first, repeat B and deliver an expired event. Check that only B advanced once. Also test a completion arriving before suspension is durable.

## Example task

Two print workflows await ProofReady for the same booklet. A previous attempt can still report success.

## Pass

The renderer echoes correlationId and jobId. A durable inbox retains early events. Each run consumes only its current job's ProofReady once and ignores stale attempts.

## Fail

The engine resumes the first waiter for ProofReady with the matching booklet ID, regardless of workflow or attempt.

## Related

- [Use a workflow when progress crosses service boundaries](service-workflow.md)
- [Make the service message explicit at the trust boundary](explicit-messages.md)
- [Explore one runtime for state, queues and projections](runtime-recovery.md)
