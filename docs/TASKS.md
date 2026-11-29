# Computational mathematics task catalog

Each task specifies the mathematical contract, implementation, evidence and acceptance criteria. These are newly designed portfolio exercises, not confidential employer tasks.

| ID | Specification | Expected result or invariant | Validation |
|---|---|---|---|
| D01 | Iterate the logistic map on [0,1], 0<=r<=4 | orbit remains in [0,1] | test endpoints and multiple r values |
| D02 | Compute the second fixed-point formula for r!=0 (coincides with zero at r=1) | 1-1/r; derivative 2-r | substitution and stable-orbit test; r=0 separately |
| D03 | Estimate the Lyapunov exponent | ln(0.8) at r=2.8; approximately ln(2) at r=4 for typical orbit | burn-in, reference comparison, zero derivative handling |
| D04 | Generate a bifurcation diagram | 750 parameter values, 100 retained states each | scalar/vector implementation comparison |
| D05 | Integrate Lorenz equations at given parameters | zero and nonzero equilibrium residuals vanish | short-time numerical refinement; no long-term exactness claim |
| D06 | Measure separation of neighboring trajectories | first sampled threshold crossing or no crossing | event/grid interpretation and test cases |
| N01 | Compute sqrt(2) by bisection | root bracket, residual, analytic comparison | sign and endpoint tests; invalid brackets rejected |
| N02 | Integrate y'=-y using Euler and RK4 | error tends toward zero on refinement | exact exp(-1), orders near 1 and 4 |
| O01 | Minimize squared allocation error with simplex constraints | (3,0,0,2) for default target | analytic projection, feasibility, KKT, zero budget |
| P01 | Count all ordered two-dice sums | exact probabilities sum to one | symmetry, edge cases, generalized sides |
| P02 | Estimate probability of sum seven | exact value 1/6, report simulation uncertainty | reproducible seed, exact reference, Wilson interval |
| S01 | Validate polynomial certificates | expanded difference is zero | exact SymPy expansion |

## Extension challenges (not implemented or claimed as verified)

- Compare several ODE solvers across tolerance settings and computational cost.
- Estimate Lyapunov exponents for the Lorenz system via variational equations and periodic renormalization.
- Compare simplex projection against randomized feasible perturbations and more independent solvers.
- Add rigorous interval arithmetic for certified root brackets.

These are suggested exercises for personal development. They are not claims about past research findings.
