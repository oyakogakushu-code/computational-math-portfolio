# Validation and reproducibility protocol

1. Freeze the problem statement: domain, initial conditions, parameters, units, target accuracy and acceptance conditions.
2. Derive a mathematical reference independently when feasible; otherwise state invariants, limiting cases and uncertainty.
3. Implement the algorithm with explicit input checks and report solver failures.
4. Run baseline, boundary, negative-input, regression and convergence checks.
5. Compare numerical outputs against analytic references or an independent method. Use absolute/relative tolerances appropriate to scale. Do not use visual agreement as the sole check.
6. Preserve the environment versions, input parameters, seed, code revision and output artifacts.
7. Record PASS, FAIL, N/A or NOT VERIFIED for each applicable check. Explain N/A; never silently skip a required step or mark a blocked step as passed.

## Severity examples

| Severity | Example | Response |
|---|---|---|
| Critical | Change the mathematical problem to make a test pass; claim a numerical experiment proves a universal theorem; falsify evidence | reject, document and escalate |
| Major | solver fails, wrong domain, missing boundary case, residual exceeds tolerance | correct and rerun applicable tests |
| Minor | cosmetic label or documentation wording without mathematical impact | correct and verify consistency |

Project-specific definitions take precedence. A successful test suite is evidence about tested behavior, not a proof of correctness for every input. Avoid accepting results solely because two implementations agree if they may share the same underlying assumption or bug.

## Recorded run

- Environment: see `examples/verified_run/report.json`.
- pytest: 47 passed.
- CLI: 8 acceptance checks passed, JSON generated with strict finite serialization.
- CI: GitHub Actions run #1 succeeded on 2026-11-29 for [commit `cc7cbe5`](https://github.com/oyakogakushu-code/computational-math-portfolio/commit/cc7cbe5f1d1fd032068a745a48f289c0c8394ab1); the workflow ran pytest and the CLI, and uploaded the validated-experiments artifact. The Actions summary confirms success; the full remote numerical report has not been independently compared with the bundled local report.
- Remaining limitations: no rigorous chaos proof, no guaranteed prediction accuracy, no verified earthquake forecasting, no fully locked transitive environment, no external peer review. Owner's independent implementation and personal review are not established by these results.
