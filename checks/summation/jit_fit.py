"""Whole fits with and without the numba versions of the cost functions. Argument: numba | numpy."""
import sys, time, math
if sys.argv[1] == "numpy":
    sys.modules["numba"] = None  # makes "from numba import njit" fail, as if numba were not installed
import numpy as np
from scipy.special import ndtr
from iminuit import Minuit, cost
assert hasattr(cost, "_chi2_nb") == (sys.argv[1] == "numba")

def line(x, a, b):
    return a + b * x

def cdf(xe, mu, sigma):
    return ndtr((xe - mu) / sigma)

def scdf(xe, n, mu, sigma):
    return n * ndtr((xe - mu) / sigma)

def run(make, start, reps):
    c = make()
    m = Minuit(c, **start); m.migrad(); m.hesse()  # warm up, includes compilation
    best = math.inf
    for _ in range(reps):
        c = make(); m = Minuit(c, **start)
        t0 = time.perf_counter(); m.migrad(); m.hesse(); best = min(best, time.perf_counter() - t0)
    vals = np.array(m.values)
    tc = math.inf
    for _ in range(2000):
        t0 = time.perf_counter(); c(*vals); tc = min(tc, time.perf_counter() - t0)
    return best, m.nfcn, tc, m.fmin.is_valid

rng = np.random.default_rng(1)
for n in (20, 100, 1000, 100000):
    x = np.linspace(0, 1, n); ye = np.full(n, 0.1); y = line(x, 1, 2) + ye * rng.normal(size=n)
    t, nf, tc, ok = run(lambda: cost.LeastSquares(x, y, ye, line), dict(a=0, b=0), 30 if n <= 1000 else 5)
    print(f"LeastSquares      n={n:6d}: fit {1e3*t:8.3f} ms, nfcn {nf:4d}, one cost call {1e6*tc:8.2f} us, valid {ok}")
    t, nf, tc, ok = run(lambda: cost.LeastSquares(x, y, ye, line, loss="soft_l1"), dict(a=0, b=0), 30 if n <= 1000 else 5)
    print(f"LeastSquares soft n={n:6d}: fit {1e3*t:8.3f} ms, nfcn {nf:4d}, one cost call {1e6*tc:8.2f} us, valid {ok}")
for nb in (20, 100, 1000, 100000):
    d = rng.normal(0, 1, 10000 if nb <= 1000 else 10**7)
    w, xe = np.histogram(d, bins=nb, range=(-4, 4))
    t, nf, tc, ok = run(lambda: cost.BinnedNLL(w, xe, cdf), dict(mu=0.1, sigma=1.2), 30 if nb <= 1000 else 5)
    print(f"BinnedNLL         n={nb:6d}: fit {1e3*t:8.3f} ms, nfcn {nf:4d}, one cost call {1e6*tc:8.2f} us, valid {ok}")
    t, nf, tc, ok = run(lambda: cost.ExtendedBinnedNLL(w, xe, scdf), dict(n=len(d) * 0.9, mu=0.1, sigma=1.2), 30 if nb <= 1000 else 5)
    print(f"ExtendedBinnedNLL n={nb:6d}: fit {1e3*t:8.3f} ms, nfcn {nf:4d}, one cost call {1e6*tc:8.2f} us, valid {ok}")
