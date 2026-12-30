# How a booklet goes from draft to published

An editor runs `booklets publish b7`. The rendering service may take minutes, two
editors may submit the same draft, and a proof for an earlier revision may arrive
late. Which component gets to decide that the booklet is published?

## One API for every caller

The CLI submits the same request as the UI. An acceptance test can start a
server on a local port and act as a third client. See [API entry points](references/api-entrypoint.md).

```text
CLI / UI / acceptance test
            │
            ▼
   authenticated service API
            ├── Command(RequestPublication) → booklet transition → stored events
            │                                                        │
            └── Query(ById) ← catalog projection ←───────────────────┘
```

The [handler](references/transport-boundary.md) has real work to do. It validates
the payload, binds the verified actor, loads the current draft, runs the
transition, commits accepted events and maps the outcome to a response.
A proxy may authenticate the caller. The service still needs a trustworthy
[actor and message](references/explicit-messages.md) and a decision about
whether that actor may publish this particular booklet.

## The backend owns the wire contract

An illustrative [CQRS](references/cqrs.md) contract, shown as a generated client might see it:

```ts
type Command =
  | { type: "RequestPublication", bookletId: string, revision: number }
  | { type: "ConfirmProof", bookletId: string, revision: number, jobId: string }
type Query = { ids: string[], status?: "draft" | "pending" | "published" }
type Outcome =
  | { type: "Accepted", publicationId: string }
  | { type: "AlreadyPending", publicationId: string }
  | { type: "RevisionConflict", currentRevision: number }
  | { type: "Forbidden" }
```

In a Go backend, define the exported variants and serialization tags in Go.
Use shape export to [generate the TypeScript model](references/backend-shapes.md).
Expose only the variants each client needs. For instance, the editor client
has no reason to send the workflow's ConfirmProof command. Enforce that
restriction at the server as well.

## One state machine per owner, one workflow across owners

The booklet [owns the publication decision](references/aggregate-command.md).
On revision 4, RequestPublication moves Draft to Pending. Two requests that
read the same draft race to append PublicationRequested. The losing writer
reloads and returns AlreadyPending for that revision. One publication starts.

The renderer owns its own job. A [workflow](references/service-workflow.md)
connects these decisions. Its progress survives the initial API response.
Here is the successful path in pseudocode.

```text
on PublicationRequested(bookletId=b7, revision=4, publicationId=p9)
    start or resume run p9
    send RenderProof(bookletId=b7, revision=4, jobId=j2, correlationId=p9)
    await ProofReady where metadata.correlationId=p9 and jobId=j2
    send ConfirmProof(bookletId=b7, revision=4, jobId=j2)
```

The run ID ties work together. The job ID distinguishes attempts within the
run. A [correlated wait](references/correlated-await.md) must survive a fast
reply arriving before the worker suspends. On timeout, reconcile job j2
before scheduling another attempt. On terminal failure, ask the booklet
owner to record failure so it can leave Pending.

Even a correctly routed reply can be stale. If the editor has superseded
revision 4, the booklet rejects confirmation for revision 4. A unit test can
exercise that [transition](references/state-transitions.md) without a server.
The acceptance test submits a request, delivers the late reply and checks
through Query that revision 5 remains unpublished.

## What does the reader see?

For an [event-sourced booklet](references/event-sourced-state.md), replaying
the accepted facts reconstructs its state. A catalog projection answers
queries. If the view updates asynchronously, Accepted means work has started.
The CLI can show the publication ID and query progress until a terminal
outcome or a bounded timeout. Reading progress never advances publication.

## Two experiments

- [Policy placement](references/policy-placement.md). Compare enforcing scope in a query builder with enforcement at the shared read boundary. Send a raw query and check both results and counts.
- [Shared runtime](references/runtime-recovery.md). Crash after committing PublicationRequested. Compare how a shared runtime and separate workers recover the render request and rebuild the catalog.
