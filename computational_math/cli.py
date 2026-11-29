"""Run deterministic experiments and save machine-readable evidence and figures."""
import argparse
import csv
import json
import math
import platform
from pathlib import Path
import numpy as np
import scipy
import sympy
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from .dynamics import logistic, lyapunov, bifurcation, lorenz, first_crossing
from .numerics import bisection, convergence
from .optimization import solve_allocation
from .probability import exact_distribution, simulate_sum
from .symbolic import symbolic_checks


def write_csv(path, headers, rows):
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)


def savefig(fig, path):
    fig.tight_layout()
    fig.savefig(path, dpi=140)
    plt.close(fig)


def run(out: Path):
    out.mkdir(parents=True, exist_ok=True)
    report = {'environment':{'python':platform.python_version(),'numpy':np.__version__, 'scipy':scipy.__version__, 'sympy':sympy.__version__,'matplotlib':matplotlib.__version__},'checks':{}}
    # Two simple known logistic-map benchmarks: stable fixed point and r=4 typical exponent.
    rates = [2.8, 3.2, 3.9, 4.0]
    est = {str(r):lyapunov(r) for r in rates}
    xs = logistic(3.9,.4,60); ys = logistic(3.9,.4001,60)
    rr, xx = bifurcation(np.linspace(2.5,4,750),keep=100)
    fig, ax = plt.subplots(figsize=(9,5)); ax.scatter(rr,xx,s=.12,alpha=.5); ax.set(xlabel='r',ylabel='Retained iterate',title='Logistic map: bifurcation sweep (finite samples)'); savefig(fig,out/'bifurcation.png')
    fig, ax = plt.subplots(figsize=(9,4)); ax.plot(xs,label='x0=0.4'); ax.plot(ys,label='x0=0.4001',ls='--'); ax.set(xlabel='Iteration',ylabel='State',title='Sensitivity to initial conditions (r=3.9)'); ax.legend(); savefig(fig,out/'logistic_trajectories.png')
    write_csv(out/'logistic_trajectories.csv',['iteration','x','perturbed_x','absolute_difference'],zip(range(len(xs)),xs,ys,np.abs(xs-ys)))
    report['logistic']={'initial_states':[.4,.4001],'r':3.9,'lyapunov_estimates':est,'r4_reference_ln2':math.log(2),'sweep_parameters':750,'retained_per_parameter':100,'burn_in':1000}
    report['checks']['logistic_interval']=bool(np.all((xx>=0)&(xx<=1)))
    report['checks']['lyapunov_benchmarks']=bool(est['2.8']<0 and abs(est['4.0']-math.log(2))<.02)
    t, u=lorenz(); _, v=lorenz((1.000001,1.,1.)); _, refined=lorenz(duration=5.,samples=501,rtol=1e-11,atol=1e-13)
    errors=np.linalg.norm(u-v,axis=1); short_error=float(np.max(np.linalg.norm(u[:501]-refined,axis=1)))
    report['lorenz']={'parameters':{'sigma':10,'rho':28,'beta':8/3},'initial_states':[[1,1,1],[1.000001,1,1]],'sampled_crossing_distance_1':first_crossing(t,errors,1.),'short_time_refinement_max_difference':short_error,'note':'Finite-time trajectories and sampled crossing, not a validated long-term forecast.'}
    report['checks']['lorenz_short_time_refinement']=short_error<1e-5
    fig,ax=plt.subplots(figsize=(8,5)); ax.plot(u[:,0],u[:,2],lw=.7); ax.set(xlabel='x',ylabel='z',title='Lorenz trajectory: x–z projection'); savefig(fig,out/'lorenz.png')
    fig,ax=plt.subplots(figsize=(8,4)); ax.semilogy(t,np.maximum(errors,np.finfo(float).tiny)); ax.axhline(1,ls='--'); ax.set(xlabel='Time',ylabel='Euclidean separation',title='Lorenz: separation of nearby initial states'); savefig(fig,out/'lorenz_separation.png')
    write_csv(out/'lorenz.csv',['t','x','y','z','perturbed_x','perturbed_y','perturbed_z','distance'],((ti,*a,*b,e) for ti,a,b,e in zip(t,u,v,errors)))
    root=bisection(lambda x:x*x-2,1.,2.); rows=convergence()
    report['numerics']={'bisection_sqrt2':root,'analytic_sqrt2':math.sqrt(2),'convergence':rows,'analytic_ode_target':math.exp(-1)}
    report['checks']['bisection']=abs(root['root']-math.sqrt(2))<=root['error_bound']+1e-15
    report['checks']['convergence']=abs(rows[-1]['euler_order']-1)<.1 and abs(rows[-1]['rk4_order']-4)<.1
    fig,ax=plt.subplots(figsize=(7,4)); ax.loglog([r['h'] for r in rows],[r['euler_error'] for r in rows],'o-',label='Euler'); ax.loglog([r['h'] for r in rows],[r['rk4_error'] for r in rows],'s-',label='RK4'); ax.set(xlabel='Step size',ylabel='Absolute error at t=1',title='Numerical convergence against exp(-1)'); ax.legend(); savefig(fig,out/'convergence.png')
    write_csv(out/'convergence.csv',['steps','h','euler_error','rk4_error','euler_order','rk4_order'],((r['steps'],r['h'],r['euler_error'],r['rk4_error'],r.get('euler_order',''),r.get('rk4_order','')) for r in rows))
    report['optimization']=solve_allocation(); report['checks']['optimization']=report['optimization']['reference_max_error']<1e-6
    p=simulate_sum(); dist=exact_distribution(); report['probability']={**p,'distribution':{str(k):str(v) for k,v in dist.items()}}
    report['checks']['probability_exact']=sum(dist.values())==1 and str(dist[7])=='1/6'
    # A stochastic estimate is reported with uncertainty; the acceptance gate uses exact checks, not random CI coverage.
    report['symbolic']=symbolic_checks(); report['checks']['symbolic']=all(report['symbolic']['checks'].values())
    report['all_checks_passed']=all(report['checks'].values())
    (out/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    return report


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path('results'))
    args=parser.parse_args()
    report=run(args.output)
    print(json.dumps({'checks':report['checks'],'all_checks_passed':report['all_checks_passed'],'report':str(args.output/'report.json')},indent=2))
    return 0 if report['all_checks_passed'] else 1

if __name__=='__main__':
    raise SystemExit(main())
