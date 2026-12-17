"""Run many independent fits in parallel threads and compare with the same fits in sequence."""

import sys
import time
import warnings
from concurrent.futures import ThreadPoolExecutor

import iminuit
import numpy as np
from iminuit import Minuit, cost

warnings.simplefilter("ignore")


def fit(seed):
    rng = np.random.default_rng(seed)
    x = np.linspace(0, 1, 50)
    y = 1 + 2 * x + rng.normal(0, 0.1, x.size)
    m = Minuit(
        cost.LeastSquares(x, y, 0.1, lambda x, a, b, c: a + b * x + c * x**2),
        a=0,
        b=0,
        c=0,
    )
    m.migrad()
    m.hesse()
    m.minos()
    m.mncontour("a", "b", size=10)
    return (*m.values, *m.errors, m.merrors["a"].lower, m.merrors["a"].upper)


print(
    sys.version.split()[0],
    "GIL enabled:",
    sys._is_gil_enabled(),
    "iminuit",
    iminuit.__version__,
)
n = 400
t = time.perf_counter()
sequential = [fit(i) for i in range(n)]
t1 = time.perf_counter() - t
for threads in (4, 12):
    t = time.perf_counter()
    with ThreadPoolExecutor(threads) as pool:
        parallel = list(pool.map(fit, range(n)))
    print(
        f"{threads} threads: results equal: {parallel == sequential}, speed-up {t1 / (time.perf_counter() - t):.1f}"
    )
