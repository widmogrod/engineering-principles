# Use the same service API from every client

`api-entrypoint` · backend, architecture, testing · proposed

## Scope

A UI, CLI, job, peer service or acceptance test invokes a service operation, even from the same repository or process.

## Implementation

Make the published API the default path. Use the same serialized contract and handler for colocated and remote clients. Let the handler validate, establish actor context, dispatch commands or queries, load and commit state, and map results. Keep lifecycle decisions in transitions. Run integration and acceptance scenarios through the actual API.

## Reason

A direct implementation call can skip validation, authorization or response mapping. One route makes these behaviors part of what every consumer tests. Serialization and transport add latency, so measure it before optimizing.

## Exceptions

Call transitions and reducers directly in unit tests. For a measured bottleneck, document any in-process shortcut and prove parity with the API on validation, permissions, results and errors.

## Review

Follow a CLI invocation and an acceptance test to the handler. Would both fail if the wire tag changed or the handler stopped checking permissions?

## Example task

Add a publish subcommand to a CLI shipped in the server repository and test an editor's denied request.

## Pass

The CLI calls the running API via its client. The acceptance test submits a real request and checks the denial response and unchanged booklet through the API.

## Fail

The CLI imports the server repository and updates the record. The acceptance test invokes a transition with a hard-coded editor.

## Related

- [Keep HTTP concerns out of state transitions](transport-boundary.md)
- [Separate command intent from query data](cqrs.md)
- [Make the service message explicit at the trust boundary](explicit-messages.md)
- [Specify behavior with executable scenarios](behavior-scenarios.md)
