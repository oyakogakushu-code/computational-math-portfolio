import math
import pytest
from computational_math.numerics import bisection, integrate_decay, convergence

@pytest.mark.parametrize('f,a,b,answer',[(lambda x:x*x-2,1,2,math.sqrt(2)),(lambda x:x**3-5,1,2,5**(1/3)),(lambda x:x-1,1,2,1),(lambda x:x-2,1,2,2)])
def test_root(f,a,b,answer):
    r=bisection(f,a,b)
    assert abs(r['root']-answer)<=r['error_bound']+1e-14
    assert r['residual']<1e-10

@pytest.mark.parametrize('f,a,b',[(lambda x:x*x+1,-1,1),(lambda x:x,2,1),(lambda x:float('nan'),1,2)])
def test_bad_bracket(f,a,b):
    with pytest.raises(ValueError): bisection(f,a,b)

def test_max_iter():
    with pytest.raises(RuntimeError): bisection(lambda x:x*x-2,1,2,max_iter=1)

def test_order():
    r=convergence()
    assert abs(r[-1]['euler_order']-1)<.1
    assert abs(r[-1]['rk4_order']-4)<.1
    assert r[-1]['rk4_error']<r[-1]['euler_error']

@pytest.mark.parametrize('method',['euler','rk4'])
def test_zero_rate(method):
    assert integrate_decay(10,method,rate=0)==1

def test_invalid_method():
    with pytest.raises(ValueError): integrate_decay(10,'bad')
