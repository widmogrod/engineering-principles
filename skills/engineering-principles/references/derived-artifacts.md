# Change the source of generated artifacts

`derived-artifacts` · tooling, architecture · proposed

## Scope

Several checked-in files represent the same model or contract and can be generated deterministically.

## Implementation

Choose one editable definition. Regenerate consumers from it and fail verification on missing, stale or obsolete outputs.

## Reason

Hand-editing a generated client may fix one build until regeneration silently undoes the change.

## Exceptions

Preserve independently authored extensions outside generator-owned files. Versioned historical snapshots may intentionally differ.

## Review

Change one source field and regenerate twice. Check that the second run is clean and that removing a definition detects its obsolete output.

## Example task

Add a paused variant to a schema used by a server, generated client and published reference.

## Pass

One schema edit produces the client and reference. CI detects a stale client and a second generation makes no changes.

## Fail

The author edits the client and reference by hand while the schema still lists only running and stopped.

## Related

- [Verify the artifact the user receives](verify-output.md)
