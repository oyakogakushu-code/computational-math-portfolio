"""Nonlinear maps and ODEs. Finite-time estimates are not proofs of chaos."""
import numpy as np
from scipy.integrate import solve_ivp


def logistic(r: float, x0: float, steps: int) -> np.ndarray:
    """Return x_0,...,x_steps for x_(n+1)=r*x_n*(1-x_n)."""
    if not (0 <= r <= 4 and 0 <= x0 <= 1) or steps < 0:
        raise ValueError('require 0 <= r <= 4, 0 <= x0 <= 1, steps >= 0')
    x = np.empty(steps + 1)
    x[0] = x0
    for i in range(steps):
        x[i + 1] = r * x[i] * (1 - x[i])
    return x


def lyapunov(r: float, x0: float = .123456789, burn: int = 2000, samples: int = 20000) -> float:
    """Estimate mean log|f'(x)| after discarding transients; zero derivative gives -inf."""
    if burn < 0 or samples <= 0:
        raise ValueError('invalid burn or samples')
    orbit = logistic(r, x0, burn + samples - 1)[burn:]
    derivative = np.abs(r * (1 - 2 * orbit))
    if np.any(derivative == 0):
        return float('-inf')
    return float(np.mean(np.log(derivative)))


def bifurcation(parameters, x0=.123456789, burn=1000, keep=100):
    """Return arrays of parameter values and retained iterates (vectorized sweep)."""
    r = np.asarray(parameters, dtype=float)
    if r.ndim != 1 or not r.size or np.any(~np.isfinite(r)) or np.any((r < 0) | (r > 4)) or not 0 <= x0 <= 1 or burn < 0 or keep < 1:
        raise ValueError('invalid parameter sweep')
    x = np.full(r.shape, x0)
    for _ in range(burn):
        x = r * x * (1 - x)
    values = []
    for _ in range(keep):
        x = r * x * (1 - x)
        values.append(x.copy())
    return np.tile(r, keep), np.concatenate(values)


def lorenz_rhs(t, state, sigma=10., rho=28., beta=8/3):
    x, y, z = state
    return np.array([sigma*(y-x), x*(rho-z)-y, x*y-beta*z])


def lorenz(initial=(1., 1., 1.), duration=30., samples=3001, rtol=1e-9, atol=1e-11):
    """DOP853 solution on a common time grid; check integration status."""
    initial = np.asarray(initial, dtype=float)
    if initial.shape != (3,) or not np.all(np.isfinite(initial)) or duration <= 0 or samples < 2 or rtol <= 0 or atol <= 0:
        raise ValueError('invalid integration inputs')
    t = np.linspace(0, duration, samples)
    sol = solve_ivp(lorenz_rhs, (0, duration), initial, method='DOP853', t_eval=t, rtol=rtol, atol=atol)
    if not sol.success or sol.y.shape != (3, samples) or not np.all(np.isfinite(sol.y)):
        raise RuntimeError(sol.message)
    return t, sol.y.T


def first_crossing(t, errors, threshold):
    """First sampled threshold crossing, or None; not an exact event time."""
    if threshold <= 0:
        raise ValueError('threshold must be positive')
    t, errors = np.asarray(t), np.asarray(errors)
    if t.ndim != 1 or t.shape != errors.shape or np.any(~np.isfinite(t)) or np.any(~np.isfinite(errors)) or np.any(errors < 0) or np.any(np.diff(t) <= 0):
        raise ValueError('invalid samples')
    hit = np.flatnonzero(errors >= threshold)
    return float(t[hit[0]]) if hit.size else None
