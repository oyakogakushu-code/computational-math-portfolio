"""Constrained convex optimization with independent analytic KKT checks."""
import numpy as np
from scipy.optimize import minimize


def quadratic_allocation(target, budget):
    """Minimize 1/2 ||x-target||² subject to x>=0, sum(x)=budget.

    Independent solution: projection onto a simplex via sorted thresholds.
    """
    a = np.asarray(target, dtype=float)
    if a.ndim != 1 or not a.size or not np.all(np.isfinite(a)) or not np.isfinite(budget) or budget < 0:
        raise ValueError('invalid target or budget')
    if budget == 0:
        return np.zeros_like(a)
    u = np.sort(a)[::-1]
    s = np.cumsum(u) - budget
    active = np.flatnonzero(u - s / np.arange(1, len(u)+1) > 0)
    k = active[-1] + 1
    theta = s[k-1]/k
    return np.maximum(a-theta, 0)


def solve_allocation(target=(4., 1., -2., 3.), budget=5.):
    a = np.asarray(target, dtype=float)
    reference = quadratic_allocation(a, budget)
    if budget == 0:
        x = reference.copy()
        status = 'zero-budget boundary case (analytic)'
    else:
        sol = minimize(lambda x: .5*np.dot(x-a,x-a), np.full(a.size,budget/a.size), jac=lambda x:x-a,
            bounds=[(0,None)]*a.size, constraints=[{'type':'eq','fun':lambda x:x.sum()-budget,'jac':lambda x:np.ones_like(x)}],
            method='SLSQP', options={'ftol':1e-12,'maxiter':500})
        if not sol.success:
            raise RuntimeError(sol.message)
        x = sol.x
        status = str(sol.message)
    residual = float(abs(x.sum()-budget))
    min_x = float(x.min())
    delta = float(np.linalg.norm(x-reference, ord=np.inf))
    # KKT: for positive coordinates x_i-a_i+lambda=0; at zero it is >=0.
    active = reference > 0
    lam = float(np.mean(a[active]-reference[active])) if np.any(active) else float(a.max())
    grad = x-a+lam
    kkt = float(max(np.max(np.abs(x*grad)), max(0., -np.min(grad))))
    if residual > 1e-8 or min_x < -1e-8 or delta > 1e-6 or kkt > 1e-5:
        raise RuntimeError('independent feasibility or optimality check failed')
    return {'x':x.tolist(),'reference':reference.tolist(),'objective':float(.5*np.dot(x-a,x-a)),
            'equality_residual':residual,'minimum_coordinate':min_x,'reference_max_error':delta,'kkt_residual':kkt,'solver_status':status}
