# Make the service message explicit at the trust boundary

`explicit-messages` · backend, contracts, identity · proposed

## Scope

A request crosses from a client or proxy into a service that acts for a principal.

## Implementation

Define the wire payload and trusted envelope separately. Carry the operation, target, business inputs and relevant correlation data explicitly. Bind the actor to verified identity at ingress. If a proxy performs authentication or coarse access checks, define how the service verifies that context and excludes forged client values.

## Reason

A business decision should be explainable from the validated message and owned state. Hidden session lookups and caller-selected privileges make that decision hard to reproduce.

## Exceptions

Anonymous operations can declare anonymous access. Credentials belong in the authentication mechanism and should stay out of domain events. A service can verify identity directly without a proxy.

## Review

Compare a UI request and CLI request for the same actor. Trace where each field comes from. What happens when the payload claims a different actor or the proxy is bypassed?

## Example task

Allow the CLI to request publication on behalf of the signed-in editor.

## Pass

The request names the booklet. Ingress validates the caller, constructs the actor context and rejects conflicting identity claims. The service checks that the editor may publish this booklet.

## Fail

The proxy checks that somebody signed in. The handler then trusts an admin role passed in the JSON body.

## Related

- [Place policy where the relevant facts are available](policy-placement.md)
- [Generate client types from backend message shapes](backend-shapes.md)
- [Route completion events to the right wait](correlated-await.md)
