"""Compare Minuit2 with other minimizers on the problem from iminuit's benchmark page.

Same problem as doc/plots/bench.py in iminuit, which no longer runs. Prints the median over
16 random problems: function calls per parameter, and the largest deviation from the truth.
"""

import warnings
from concurrent.futures import ProcessPoolExecutor

import nlopt
import numpy as np
from iminuit import Minuit
from scipy.optimize import minimize

NPARS = (2, 10, 100)
MINUIT = {f"Minuit2, strategy {s}": s for s in (0, 1, 2)}
NLOPT = {f"nlopt {a}": f"LN_{a}" for a in ("BOBYQA", "NEWUOA", "PRAXIS", "SBPLX")}
SCIPY = {f"SciPy {a}": a for a in ("BFGS", "CG", "L-BFGS-B", "Powell", "Nelder-Mead")}


class Cost:
    errordef = 1

    def __init__(self, truth):
        self.truth = truth
        self.ncall = 0

    def __call__(self, par, *args):
        self.ncall += 1
        z = self.truth - par
        return np.sum(z**2 + 0.1 * z**4)


def fit(name, cost):
    start = np.zeros(len(cost.truth))
    if name in MINUIT:
        m = Minuit(cost, start)
        m.strategy = MINUIT[name]
        return np.array(m.migrad().values)
    if name in NLOPT:
        opt = nlopt.opt(getattr(nlopt, NLOPT[name]), len(start))
        opt.set_min_objective(lambda par, grad: float(cost(par)))
        opt.set_xtol_abs(1e-2)
        return opt.optimize(start)
    return minimize(cost, start, method=SCIPY[name]).x


def run(seed):
    warnings.simplefilter("ignore")
    rng = np.random.default_rng(seed)
    out = {}
    for npar in NPARS:
        truth = 5 * rng.standard_normal(npar)
        for name in (*MINUIT, *NLOPT, *SCIPY):
            cost = Cost(truth)
            deviation = np.max(np.abs(fit(name, cost) - truth))
            out[name, npar] = cost.ncall / npar, deviation
    return out


def main():
    with ProcessPoolExecutor() as pool:
        results = list(pool.map(run, range(16)))
    print(f"{'':22}" + "".join(f"{f'{n} parameters':>22}" for n in NPARS))
    for name in (*MINUIT, *NLOPT, *SCIPY):
        row = [np.median([r[name, n] for r in results], axis=0) for n in NPARS]
        print(f"{name:22}" + "".join(f"{calls:12.0f}{dev:10.0e}" for calls, dev in row))


if __name__ == "__main__":
    main()
