# Keep HTTP concerns at the edge

`transport-boundary` · backend, architecture

## Scope

An HTTP endpoint invokes a use case that should also work from a job or CLI.

## Implementation

Translate the request into explicit inputs in the router. Return a domain result from the service and map it to an HTTP response at the edge.

## Reason

A scheduled job should be able to invoke the same policy without fabricating a request or catching HTTP exceptions.

## Exceptions

Health probes and transport-only endpoints need no service layer. HTTP adapters can import their framework.

## Review

Trace one failure through both callers. Can the job call the same operation with ordinary values and handle the failure without HTTP types?

## Example task

Expose an existing reservation operation to a nightly job and a POST route. Both must handle a sold-out event.

## Pass

Both callers pass an event ID and quantity. The route maps SoldOut to 409 and the job records a skipped item.

## Fail

The job fabricates a web request so the service can read the quantity and raise HTTPException.

## Mechanical coverage

Flag direct Python imports of fastapi, starlette and their submodules in `service.py`, `services/**/*.py`, `domain/**/*.py` under any directory.

## Related

- [Make time and generated IDs controllable](controlled-inputs.md)
