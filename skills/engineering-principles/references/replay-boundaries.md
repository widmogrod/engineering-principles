# Replay provider responses through the real client

`replay-boundaries` · integration, testing, backend · proposed

## Scope

An integration parses a third-party wire format and routine tests need to run offline.

## Implementation

Substitute the network transport. Feed representative, sanitized responses through the production client and decoder. Make live refresh explicit and review fixture changes.

## Reason

Mocking the decoded object hides mismatches in field names, pagination and optional values.

## Exceptions

Separate opt-in live tests are useful for discovering provider drift. Never commit credentials or personal data in captures.

## Review

Disable networking and change a required field in a fixture. Does the test reach the production decoder and detect the broken contract?

## Example task

Test a paginated catalog client in offline CI. The second page omits an optional image field.

## Pass

A fake transport serves two synthetic payloads and checks the cursor. The real client returns both items with a missing image on the second.

## Fail

A stub returns a ready-made list of item objects, bypassing page traversal and decoding.

## Related

- [Specify behavior with executable scenarios](behavior-scenarios.md)
