# Engineering principles

Describe the feature once. This catalog gives coding agents and reviewers a shared
set of engineering expectations they can carry from one project to the next.
Each entry explains when a rule applies and how to verify it.

Start with the [catalog and agent skill](skills/engineering-principles/SKILL.md).
The [backend walkthrough](skills/engineering-principles/backend.md) follows one
CLI command through a state machine, a workflow waiting for an event and a
query projection. Entries are proposals or explicitly marked experiments.
Adopt the ones that fit your project. A directory name alone cannot establish design intent.

## Keep guidance cheap to use

A coding agent should reach the applicable rule quickly, with little context,
in any harness that can read text files. Keep the entry point small and put
examples and background in references the agent opens on demand. When changing
how agents find guidance, try a representative task and check which rule they
select, how many reads it takes and how much text they need.

## Try a review

Consider a scheduled job that must reuse a web reservation endpoint. If the job
needs a fake HTTP request to check inventory, the [transport boundary](skills/engineering-principles/references/transport-boundary.md)
has leaked. Pass the event ID and quantity to the operation instead. A test can
now exercise sold-out inventory without starting a server.

Give your agent the skill directory, including its references, or copy it to
`.agents/skills/engineering-principles/` in a target project. For example, ask it
to review a diff for applicable principles, cite evidence and identify which
tests would disprove its conclusions.

With Python 3.11+ and no dependencies, run the following from this checkout.

```sh
python3 catalog.py lint /path/to/project
python3 catalog.py check
python3 -m unittest -v
```

`lint` scans matching Python files without executing them. The first mechanical
rule detects direct framework imports, including aliases and submodules. It
cannot see indirect dependencies or decide whether a file is actually an
adapter. Review flagged paths before adopting this as a gate. No matching
files, invalid syntax and findings all exit nonzero. `check` validates the
catalog, links and generated files independently of any target project.

## Evaluate a reviewer

```sh
python3 catalog.py evals > /tmp/review-cases.jsonl
python3 catalog.py score /tmp/verdicts.json
```

Exploratory entries are discussion prompts. By default, lint, eval export and
scoring skip them. To try them, pass `--include-experiments` to both `evals`
and `score`. An experimental case tests the suggested design on its own terms.

Give a reviewer only the JSONL, one case at a time. Ask whether the proposed
response satisfies the scoped rule, using the review question. Collect a JSON
object mapping every case ID to `"pass"` or `"fail"`. The scorer reports wrong
IDs and exits nonzero on any mismatch or incomplete submission. Keep the
reference answers and repository out of the reviewer's context during scoring.

These paired examples calibrate review judgment. They do not measure whether an
agent can implement the feature. For an implementation trial, give the agent
the task and skill, then independently inspect its patch and run the relevant
tests using the review question. Record missing evidence as unknown.

## Add a principle

1. Find a decision in working code and a test or counterexample that reveals
   why it matters. Separate the general decision from local tools and thresholds.
2. Copy [an entry](principles/controlled-inputs.toml) into `principles/<stable-id>.toml`.
   Set `status = "exploratory"` for open design questions. The default is `proposed`.
   Use areas for discovery and related IDs to link decisions across areas.
   Describe scope, rule, rationale, exception and a falsifiable review question.
   Write a fresh task and two realistic responses that differ on that decision.
3. For an objective signal, optionally add a [check](principles/transport-boundary.toml).
   The Python import checker interprets file globs and forbidden module names
   directly. New check kinds need an implementation and positive and negative tests.
4. Run `python3 catalog.py build`, inspect the diff, then run `check` and the tests.
   Commit the definitions and generated skill together. Remove obsolete reference
   files explicitly. Each generated reference doubles as the human documentation.

Keep private project names, paths, captures and proprietary examples out of
published entries. Local extraction notes can live in the ignored `.local/` directory.
