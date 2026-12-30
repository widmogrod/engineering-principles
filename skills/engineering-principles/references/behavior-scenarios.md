# Specify behavior with executable scenarios

`behavior-scenarios` · testing, frontend, backend · proposed

## Scope

A feature changes an observable interaction, calculation or business rule.

## Implementation

Write a concrete starting condition, action and expected outcome. Exercise the normal path and a boundary that could change the answer. Run the scenarios against the implementation.

## Reason

A test of internal calls can stay green while the user sees the wrong result.

## Exceptions

A pure refactor can reuse existing scenarios when they already cover the risk. Plain test functions are sufficient.

## Review

Name a plausible wrong implementation and the assertion that would catch it. Check whether a refactor preserving the outcome would still pass.

## Example task

Add pinned highlighting to a graph. A pin survives pointer exit and a second click on the pinned node clears it.

## Pass

Tests click A, leave A, and check that unrelated nodes remain dimmed. A second click followed by exit restores all nodes.

## Fail

Tests assert that the click handler called setPinned twice but never check highlighting after pointer exit.

## Related

- [Verify the artifact the user receives](verify-output.md)
