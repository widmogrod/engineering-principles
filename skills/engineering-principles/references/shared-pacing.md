# Coordinate retries across callers sharing a dependency limit

`shared-pacing` · backend, workflows · proposed

## Scope

Several workers or service instances call a dependency with a common availability or quota boundary.

## Implementation

Give a shared pacer authority over probes, admission and retry timing for the affected scope. Honor the provider's cooldown across instances. Define a fair admission policy for queued callers and bound attempts or waiting time. An online command may fail promptly with an explicit unavailable outcome. A durable workflow may suspend for a capacity event and request admission again on wakeup. Choose and test the policy for each operation.

## Reason

Independent retry loops compete for the same capacity. A healthy probe can succeed while a tenant quota is still exhausted, and waking every waiter can immediately recreate overload.

## Exceptions

An operation with no recovery requirement can surface unavailability immediately. Independent provider quotas can have separate pacers.

## Review

Rate-limit one worker while a second shares its quota. Can either issue another call during cooldown? Once capacity returns, do waiting callers receive fair, bounded admission? Can an unrelated quota still progress?

## Example task

Two export workers share a provider account. The provider asks one worker to wait thirty seconds. Interactive exports have a short deadline and batch exports can wait.

## Pass

The pacer records the account cooldown. Interactive requests receive an unavailable outcome. Batch runs suspend, then obtain permits in queue order as capacity returns. A two-worker test verifies the cooldown and resumed call order.

## Fail

Each worker sleeps after its own rate-limit response. New requests and other workers continue calling the same account, and all sleeping requests retry together.

## Related

- [Surface unexpected failures at the point of use](fail-fast.md)
- [Route completion events to the right wait](correlated-await.md)
- [Use a workflow when progress crosses service boundaries](service-workflow.md)
