# Verify the artifact the user receives

`verify-output` · delivery, data, frontend · proposed

## Scope

The change produces an export, report, packaged application or rendered view.

## Implementation

Exercise the delivery path and open the result with a representative consumer. Check a meaningful value or interaction and report the evidence.

## Reason

Passing transformation tests can miss a broken writer, missing asset or rendering error.

## Exceptions

If a required consumer is unavailable, state what was checked, the substitute used and what remains unverified.

## Review

Can another person reproduce the check from the command, input and observed result? Does it inspect the final artifact?

## Example task

Add a totals row to a spreadsheet export and demonstrate that it works for an empty dataset.

## Pass

The test generates the workbook, reopens it with a spreadsheet reader and verifies the totals label and zero value for empty input.

## Fail

The test inspects an in-memory list before serialization and checks that a file exists.

## Related

- [Specify behavior with executable scenarios](behavior-scenarios.md)
