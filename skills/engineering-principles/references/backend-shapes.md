# Generate client types from backend message shapes

`backend-shapes` · backend, contracts, tooling · proposed

## Scope

A backend owns the API and clients in other languages consume its messages.

## Implementation

Select the public shapes in backend code. Generate client types for commands, queries, results, errors and exposed events from those definitions. Preserve wire tags, field names, nullability and payloads. Exercise actual serialized values in a client.

## Reason

A hand-written client union can compile while rejecting the server's next variant. Deriving it from the backend makes the change visible at each consumer.

## Exceptions

Keep internal state and persistence fields private. A client may map a generated response to a local view model. Static types alone cannot validate untrusted input at runtime.

## Review

Add a variant in the backend, regenerate and compile the client. Can the client decode a real server payload and handle its tag? Check that a stale generated file fails verification.

## Example task

Expose a new proof rejection result from a Go service to a TypeScript UI and a CLI.

## Pass

The Go result union adds Rejected with a reason. Shape export generates the TypeScript union. Both clients consume the same serialized rejection in contract tests.

## Fail

The UI adds a handwritten rejected flag to its success type. The CLI infers rejection from text in the response.

## Related

- [Change the source of generated artifacts](derived-artifacts.md)
- [Make the service message explicit at the trust boundary](explicit-messages.md)
- [Separate command intent from query data](cqrs.md)
