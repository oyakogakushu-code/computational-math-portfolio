"""Exact ordered dice probabilities and seeded Monte Carlo validation."""
from fractions import Fraction
import math
import numpy as np


def exact_sum_count(sides, total):
    if sides < 1:
        raise ValueError('sides must be positive')
    return sum(1 for a in range(1,sides+1) if 1 <= total-a <= sides)


def exact_distribution(sides=6):
    if sides < 1:
        raise ValueError('sides must be positive')
    return {s:Fraction(exact_sum_count(sides,s),sides*sides) for s in range(2,2*sides+1)}


def simulate_sum(sides=6,total=7,trials=100000,seed=20261129):
    if sides < 1 or trials < 1:
        raise ValueError('sides and trials must be positive')
    rng = np.random.default_rng(seed)
    rolls = rng.integers(1,sides+1,size=(trials,2))
    hits = int(np.count_nonzero(rolls.sum(axis=1)==total))
    exact = Fraction(exact_sum_count(sides,total),sides*sides)
    p = float(exact)
    estimate = hits/trials
    se = math.sqrt(p*(1-p)/trials)
    # Wilson interval avoids degenerate plug-in Wald intervals at boundaries.
    z = 1.959963984540054
    denom = 1+z*z/trials
    center = (estimate+z*z/(2*trials))/denom
    radius = z*math.sqrt(estimate*(1-estimate)/trials+z*z/(4*trials*trials))/denom
    return {'trials':trials,'seed':seed,'hits':hits,'exact':str(exact),'estimate':estimate,
            'absolute_error':abs(estimate-p),'theoretical_standard_error':se,
            'wilson_95_interval':[max(0.,center-radius),min(1.,center+radius)]}
