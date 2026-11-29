"""Exact symbolic identities and fixed points, including singular parameters."""
import sympy as sp


def symbolic_checks():
    x,y,a,b,c,d,r = sp.symbols('x y a b c d r', real=True)
    identity = sp.expand((a*a+b*b)*(c*c+d*d)-(a*c+b*d)**2-(a*d-b*c)**2)
    difference = sp.expand(x*x+y*y-2*x*y-(x-y)**2)
    fixed = sp.factor(r*x*(1-x)-x)
    generic = sp.simplify(fixed.subs(x,1-1/r))
    zero = sp.simplify(fixed.subs(r,0))
    derivative = sp.diff(r*x*(1-x),x)
    checks = {'cauchy_schwarz_certificate':identity == 0,'square_bound_certificate':difference == 0,
              'nonzero_parameter_fixed_point':generic == 0,'zero_parameter_residual_is_minus_x':zero == -x}
    if not all(checks.values()):
        raise AssertionError('symbolic validation failed')
    return {'checks':checks,'fixed_point_residual':str(fixed),'fixed_points':{'r_nonzero':['0','1 - 1/r'],'r_zero':['0']},
            'derivative':str(derivative),'nonzero_fixed_point_derivative':str(sp.simplify(derivative.subs(x,1-1/r)))}
