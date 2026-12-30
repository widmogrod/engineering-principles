# Keep HTTP concerns out of state transitions

`transport-boundary` · backend, architecture · proposed

## Scope

An HTTP handler dispatches a domain command or query.

## Implementation

Let the handler own transport, validation, orchestration and response mapping. Give the transition ordinary typed values and explicit dependencies. Return domain outcomes that the handler translates to HTTP.

## Reason

A handler can coordinate substantial work while a transition remains testable without an HTTP request, framework exception or running server.

## Exceptions

HTTP adapters and upload handlers may depend on framework types. A file named service.py may itself be an adapter. Inspect the role before treating an import as a violation.

## Review

Can a unit test exercise a rejected transition with ordinary values? Does an API test separately check the public response?

## Example task

Report a sold-out event consistently to a web client and a nightly reservation job.

## Pass

Both clients call the API. Its handler loads inventory and maps the transition's SoldOut result to 409. A unit test covers rejection and an API test covers the response.

## Fail

The inventory transition reads quantity from a web request and raises HTTPException, so even its unit test needs the framework.

## Mechanical coverage

Flag direct Python imports of fastapi, starlette and their submodules in `service.py`, `services/**/*.py`, `domain/**/*.py` under any directory.

## Related

- [Use the same service API from every client](api-entrypoint.md)
- [Make time and generated IDs controllable](controlled-inputs.md)
