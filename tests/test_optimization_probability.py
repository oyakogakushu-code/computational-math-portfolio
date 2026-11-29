from fractions import Fraction
import numpy as np
import pytest
from computational_math.optimization import solve_allocation, quadratic_allocation
from computational_math.probability import exact_distribution, exact_sum_count, simulate_sum
from computational_math.symbolic import symbolic_checks

@pytest.mark.parametrize('target,budget,expected', [([4,1,-2,3],5,[3,0,0,2]),([1,1,1],3,[1,1,1]),([5,-2],0,[0,0]),([-1,-2],2,[1.5,.5]),([9],4,[4])])
def test_allocation(target,budget,expected):
    result=solve_allocation(target,budget)
    assert np.allclose(result['x'],expected,atol=1e-7)
    assert result['kkt_residual']<1e-5

@pytest.mark.parametrize('sides',[1,2,6,10,20])
def test_distribution(sides):
    dist=exact_distribution(sides)
    assert sum(dist.values())==1
    assert dist[sides+1]==Fraction(1,sides)
    assert all(dist[s]==dist[2*sides+2-s] for s in dist)
    assert exact_sum_count(sides,1)==0
    assert exact_sum_count(sides,2*sides+1)==0

def test_six_dice():
    assert [exact_sum_count(6,s) for s in range(2,13)]==[1,2,3,4,5,6,5,4,3,2,1]

def test_seed():
    a=simulate_sum(trials=10000,seed=42)
    assert a==simulate_sum(trials=10000,seed=42)
    assert a['exact']=='1/6'
    assert a['absolute_error']<.03

@pytest.mark.parametrize('total,expected',[(2,1),(3,0)])
def test_deterministic_boundary(total,expected):
    a=simulate_sum(sides=1,total=total,trials=10)
    assert a['estimate']==expected and a['theoretical_standard_error']==0

def test_invalid():
    with pytest.raises(ValueError): quadratic_allocation([1,2],-1)
    with pytest.raises(ValueError): exact_distribution(0)
    with pytest.raises(ValueError): simulate_sum(trials=0)

def test_symbolic():
    assert all(symbolic_checks()['checks'].values())
