import math
import numpy as np
import pytest
from computational_math.dynamics import logistic, lyapunov, bifurcation, lorenz, lorenz_rhs, first_crossing

@pytest.mark.parametrize('r,x0',[(0,.3),(1,.1),(2,.7),(3.2,.9),(4,.1234),(4,1),(4,0)])
def test_interval(r,x0):
    a=logistic(r,x0,100)
    assert a.size==101 and a[0]==x0
    assert np.all((a>=0)&(a<=1))

@pytest.mark.parametrize('r',[1.2,2.5,2.8])
def test_fixed_point(r):
    x=1-1/r
    assert np.allclose(logistic(r,x,20),x,atol=1e-12)

def test_stable_convergence():
    assert logistic(2.8,.2,500)[-1]==pytest.approx(1-1/2.8,abs=1e-10)

def test_lyapunov():
    assert lyapunov(2.8)==pytest.approx(math.log(.8),abs=1e-8)
    assert lyapunov(4.)==pytest.approx(math.log(2),abs=.02)
    assert lyapunov(2.,.5,burn=0,samples=10)==-math.inf

def test_bifurcation_scalar_equivalence():
    r=np.array([2.8,3.5,4.])
    p,x=bifurcation(r,burn=20,keep=5)
    assert p.size==x.size==15
    for i,ri in enumerate(r):
        assert np.allclose(x[i::3],logistic(ri,.123456789,25)[21:])

def test_lorenz_equilibria():
    assert np.allclose(lorenz_rhs(0,(0,0,0)),0)
    a=math.sqrt((8/3)*27)
    assert np.allclose(lorenz_rhs(0,(a,a,27)),0)
    _,s=lorenz((0,0,0),duration=1,samples=10)
    assert np.all(s==0)

def test_lorenz_refinement():
    _,a=lorenz(duration=3,samples=301)
    _,b=lorenz(duration=3,samples=301,rtol=1e-11,atol=1e-13)
    assert np.max(np.linalg.norm(a-b,axis=1))<1e-6

def test_crossing():
    assert first_crossing([0,1,2],[.1,.2,2.],1)==2
    assert first_crossing([0,1],[.1,.2],1) is None

@pytest.mark.parametrize('args',[(5,.4,10),(2,-.1,10),(2,.2,-1)])
def test_invalid_logistic(args):
    with pytest.raises(ValueError): logistic(*args)
