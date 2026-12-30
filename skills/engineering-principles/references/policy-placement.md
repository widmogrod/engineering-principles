# Place policy where the relevant facts are available

`policy-placement` · backend, identity · exploratory

## Scope

Exploring how to divide access checks between ingress, transitions and query execution.

## Implementation

Try enforcing each decision at the lowest shared point with the facts it needs. Authenticate at ingress. Evaluate action-specific rules with the current resource and verified actor. Constrain reads before pagination and counting. Check whether every caller passes through those decisions.

## Reason

A proxy can know who called without knowing current ownership. Filtering only returned rows can leak counts and leave pages incomplete.

## Exceptions

The exact placement remains open. A shared policy evaluator or storage policy may work when it sees the same facts. Serializable filters from a caller are requests, never authority.

## Review

Compare list, count, lookup and a write for a denied actor. Can a raw query skip the builder? Can a stale ownership check survive a transfer?

## Example task

Explore a design where editors can see only their own drafts, including the total count.

## Pass

The service intersects requested filters with verified scope before fetching or counting. The transition checks the current owner. Tests exercise a raw query and an ownership change.

## Fail

The UI hides other drafts after fetching a page. Count still includes all drafts and a direct command skips the owner check.

## Related

- [Make the service message explicit at the trust boundary](explicit-messages.md)
- [Separate command intent from query data](cqrs.md)
- [Give each command one aggregate to change](aggregate-command.md)
