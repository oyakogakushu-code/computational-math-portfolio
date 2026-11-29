# Computational Mathematics & Dynamical Systems Portfolio

[![Computational mathematics checks](https://github.com/oyakogakushu-code/computational-math-portfolio/actions/workflows/python.yml/badge.svg)](https://github.com/oyakogakushu-code/computational-math-portfolio/actions/workflows/python.yml)

**An AI-assisted portfolio of reproducible computational mathematics, numerical experiments, and result validation.**

The project connects mathematical specifications to executable Python workflows. It emphasizes nonlinear dynamical systems, independently checkable numerical results, special cases, and transparent reporting. It is a new demonstration project, not a reproduction of graduate research or a claim of independent professional Python development. The owner should study, reproduce, and extend the implementation personally before presenting it as evidence of individual coding proficiency.

## Verification snapshot

The bundled [verified run](examples/verified_run/report.json) was generated in an execution environment with Python 3.13.5 on 2026-11-29. **47 pytest cases passed; 8 numerical/symbolic acceptance checks passed.** GitHub Actions **run #1 passed** on 2026-11-29 for [commit `cc7cbe5`](https://github.com/oyakogakushu-code/computational-math-portfolio/commit/cc7cbe5f1d1fd032068a745a48f289c0c8394ab1) (34 seconds, with one generated experiment artifact). The workflow runs the test suite and the CLI acceptance checks. The numerical values below are from the bundled local run; the remote run status was confirmed in the Actions summary.

| Experiment | Independent validation | Measured result |
|---|---|---|
| Logistic map | Interval invariance; stable fixed point; r=4 reference ln(2) | finite-time exponent 0.693176 vs 0.693147 |
| Lorenz system | Equilibrium tests; short-time tighter-tolerance comparison | maximum trajectory difference 8.16e-8 over t=0..5 |
| Bisection | sqrt(2), bracket width and residual | 1.4142135623724243; residual 1.90e-12 |
| Euler and RK4 | Exact solution exp(-t) | final observed orders 1.010 and 4.019 |
| Constrained optimization | Analytic simplex projection, feasibility and KKT residual | optimum (3, 0, 0, 2); objective 3.5 |
| Two dice | Exact rational probabilities; seeded simulation | 0.16564 vs exact 1/6 (100,000 trials) |
| Symbolic checks | Exact polynomial expansion and fixed-point substitution | all four identities/checks passed |

## 1. Nonlinear dynamical systems

The logistic map is `x[n+1] = r*x[n]*(1-x[n])`, with `0 <= r <= 4` and `0 <= x[0] <= 1`. The bifurcation sweep retains 100 iterates after 1,000 transient iterations at each of 750 parameter values. The finite-time Lyapunov estimate averages `log(abs(r*(1-2*x)))` after burn-in. A zero derivative produces negative infinity rather than an artificial finite value. At r=4, ln(2) is the theoretical Lyapunov exponent for almost every initial point with respect to the invariant measure; exceptional orbits exist. A finite-time positive estimate is evidence of sensitivity, not a rigorous proof of chaos.

![Computed logistic bifurcation sweep](examples/verified_run/bifurcation.png)

The Lorenz model uses sigma=10, rho=28, beta=8/3. Two initial states differ by 1e-6 in x. We integrate using SciPy's DOP853 method and verify short-time convergence with a tighter tolerance. The first sampled separation above 1 occurs at t=25.2 in this run; it is a grid-dependent observation, not an exact crossing time or a guaranteed prediction horizon.

![Computed Lorenz trajectory](examples/verified_run/lorenz.png)

![Computed Lorenz separation](examples/verified_run/lorenz_separation.png)

## 2. Numerical methods

Bisection solves x²−2=0 on [1,2], retaining a sign-changing bracket. The reported bracket half-width is an error indicator under continuity and correct sign evaluation; floating-point arithmetic is not a rigorous interval certificate. The Euler and classical fourth-order Runge–Kutta methods solve y'=-y, y(0)=1 against the analytic solution y(t)=exp(-t). Halving the step size gives an observed order close to 1 and 4 respectively. These empirical checks do not prove general convergence theorems.

![Computed convergence study](examples/verified_run/convergence.png)

## 3. Optimization and exact probability

The convex allocation problem minimizes 1/2 ||x-a||² subject to nonnegativity and a fixed total allocation. The SciPy SLSQP solution is checked against an independently implemented analytic projection onto a simplex, including feasibility and KKT residuals. The zero-budget boundary case is handled analytically.

For two independent fair dice, exact rational probabilities are computed by counting ordered outcomes. A seeded Monte Carlo experiment reports absolute error, theoretical standard error and a Wilson interval. Random sampling is not treated as a proof of exact probabilities.

## 4. Symbolic validation

SymPy checks the two-dimensional Cauchy–Schwarz algebraic certificate, a square inequality identity, and logistic-map fixed-point relations, including the singular parameter r=0. These are computer algebra checks of specified expressions, not Lean-style kernel-verified proofs.

## Run from a terminal

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python -m computational_math.cli --output results
```

The CLI returns a nonzero exit code if an acceptance check fails and writes JSON, CSV and figures. `requirements.txt` pins direct dependencies used in the recorded run, not every transitive dependency or platform-specific binary. Long-time chaotic trajectories may differ across platforms and tolerance choices even when aggregate properties agree. Do not promise bitwise-identical outputs.

| File | Purpose |
|---|---|
| `computational_math/dynamics.py` | maps, parameter sweep, finite-time exponents, Lorenz ODE |
| `computational_math/numerics.py` | bisection, Euler, RK4, convergence |
| `computational_math/optimization.py` | convex optimization and independent reference |
| `computational_math/probability.py` | exact counts and seeded simulation |
| `computational_math/symbolic.py` | symbolic identities and fixed points |
| `computational_math/cli.py` | command-line experiments and reports |
| `tests/` | regression, benchmark, edge-case and input checks |
| `examples/verified_run/` | actual generated numerical evidence and figures |
| `docs/` | Japanese overview, tasks, validation protocol and publication guide |

See [task specifications](docs/TASKS.md), [validation protocol](docs/VALIDATION.md), and [日本語ガイド](docs/README_JA.md).
