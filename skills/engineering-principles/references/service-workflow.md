# Use a workflow when progress crosses service boundaries

`service-workflow` · backend, workflows · proposed

## Scope

Completing an operation depends on another service's independent decision, delayed result or retry.

## Implementation

Let a workflow own progress across services. Send explicit commands to the owners, record the pending step and await the relevant event when completion is asynchronous. Define the next action on success, failure and timeout. Keep each owner's local transitions in its state machine.

## Reason

A workflow remembers what has already happened after a request ends. Each service can enforce its own invariants without keeping a transaction open across a remote call.

## Exceptions

A single lookup or a self-contained transition rarely warrants a workflow. If another service can react independently and nobody needs to track completion, publishing a fact may suffice.

## Review

Stop the caller after the first service accepts work. Show how progress resumes, which step owns retries and why a repeated delivery cannot repeat an irreversible effect.

## Example task

Publish a booklet only after a rendering service finishes producing a proof.

## Pass

A workflow requests rendering with a stable job ID, waits for completion and sends PublishBooklet. A failed render ends the attempt. Timeout reconciles the job before retrying.

## Fail

The booklet transition marks the booklet published as soon as the renderer accepts a request and relies on the HTTP connection staying open.

## Related

- [Give each command one aggregate to change](aggregate-command.md)
- [Route completion events to the right wait](correlated-await.md)
- [Use the same service API from every client](api-entrypoint.md)
