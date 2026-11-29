"""Root-finding and ODE convergence against known analytic answers."""
import math
import numpy as np


def bisection(f, a, b, xtol=1e-12, max_iter=1000):
    """Bracket a continuous real function's root; report bracket half-width and residual."""
    if not (math.isfinite(a) and math.isfinite(b) and a < b and math.isfinite(xtol) and xtol > 0 and max_iter > 0):
        raise ValueError('invalid bracket or tolerance')
    fa, fb = float(f(a)), float(f(b))
    if not (math.isfinite(fa) and math.isfinite(fb)):
        raise ValueError('non-finite function values')
    if fa == 0 or fb == 0:
        return {'root': a if fa == 0 else b, 'error_bound': 0., 'residual': 0., 'iterations': 0}
    if (fa > 0) == (fb > 0):
        raise ValueError('root must be bracketed by opposite signs')
    for k in range(1, max_iter + 1):
        m = a/2 + b/2
        fm = float(f(m))
        if not math.isfinite(fm):
            raise ValueError('non-finite function value')
        half = b/2 - a/2
        if fm == 0 or half <= xtol:
            return {'root': m, 'error_bound': 0. if fm == 0 else half, 'residual': abs(fm), 'iterations': k}
        if m == a or m == b:
            raise RuntimeError('floating-point resolution exhausted')
        if (fm > 0) == (fa > 0):
            a, fa = m, fm
        else:
            b, fb = m, fm
    raise RuntimeError('iteration limit reached')


def integrate_decay(steps, method='rk4', rate=1., duration=1.):
    """Integrate y'=-rate*y, y(0)=1 with Euler or classical RK4."""
    if steps < 1 or rate < 0 or duration <= 0 or not (math.isfinite(rate) and math.isfinite(duration)):
        raise ValueError('invalid ODE parameters')
    if method not in ('euler', 'rk4'):
        raise ValueError('unknown method')
    h = duration / steps
    y = 1.
    f = lambda v: -rate*v
    for _ in range(steps):
        k1 = f(y)
        if method == 'euler':
            y += h*k1
        else:
            k2 = f(y+h*k1/2)
            k3 = f(y+h*k2/2)
            k4 = f(y+h*k3)
            y += h*(k1+2*k2+2*k3+k4)/6
    return y


def convergence(steps=(8, 16, 32, 64)):
    """Observed order from errors at successive step sizes; exact target exp(-1)."""
    if len(steps) < 2 or any(n < 1 for n in steps) or any(a >= b for a,b in zip(steps, steps[1:])):
        raise ValueError('need increasing positive step counts')
    rows = []
    for n in steps:
        e = abs(integrate_decay(n, 'euler') - math.exp(-1))
        k = abs(integrate_decay(n, 'rk4') - math.exp(-1))
        rows.append({'steps': int(n), 'h': 1/n, 'euler_error': e, 'rk4_error': k})
    for i in range(1,len(rows)):
        for name in ('euler', 'rk4'):
            a,b = rows[i-1][name+'_error'],rows[i][name+'_error']
            rows[i][name+'_order'] = math.log(a/b)/math.log(steps[i]/steps[i-1]) if a > 0 and b > 0 else None
    return rows
