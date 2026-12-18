"""Remaining jitted cost functions: time and error of the numba and NumPy versions."""
import math, time, sys, platform
import numpy as np, numba
from iminuit import cost

print(platform.platform(), "| Python", sys.version.split()[0], "| NumPy", np.__version__, "| numba", numba.__version__)

def best(f, *a, budget=0.15):
    f(*a)
    t0 = time.perf_counter(); f(*a); one = time.perf_counter() - t0
    inner = max(1, int(2e-4 / max(one, 1e-9)))
    reps = max(5, min(200, int(budget / (one * inner + 1e-9))))
    t = math.inf
    for _ in range(reps):
        t0 = time.perf_counter()
        for _ in range(inner):
            f(*a)
        t = min(t, (time.perf_counter() - t0) / inner)
    return t

def ulps(r, terms, scale=1.0):
    exact = scale * math.fsum(terms)
    return abs(r - exact) / math.ulp(exact) if exact != 0 else 0.0

def data(name, n, rng):
    if name == "chi2" or name == "_soft_l1_cost":
        ym = np.linspace(1, 3, n); ye = 0.1 + 0.05 * ym
        y = ym + ye * rng.normal(size=n)
        if name == "chi2":
            return (y, ye, ym), ((y - ym) / ye) ** 2, 1.0
        z = (y - ym) / ye; r = np.hypot(1, z)
        return (y, ye, ym), z * (z / (r + 1)), 2.0
    mu = 50 + 40 * np.sin(np.linspace(0, 3, n)) ** 2
    nn = rng.poisson(mu).astype(float)
    if name == "multinomial_chi2":
        mu = mu * nn.sum() / mu.sum()
        return (nn, mu), nn * (cost.log_or_zero(nn) - cost.log_or_zero(mu)), 2.0
    return (nn, mu), nn * (cost.log_or_zero(nn) - cost.log_or_zero(mu)) + mu - nn, 2.0

names = ["chi2", "poisson_chi2", "multinomial_chi2", "_soft_l1_cost"]
print(f"{'function':18s} {'n':>8s} {'numpy us':>10s} {'numba us':>10s} {'nb/np':>6s} | ulp numpy mean,max | ulp numba mean,max")
for name in names:
    f_np = getattr(cost, f"_{name.lstrip('_')}_np"); f_nb = getattr(cost, f"_{name.lstrip('_')}_nb")
    for n in (10, 100, 1000, 10**4, 10**5, 10**6):
        rng = np.random.default_rng(n)
        args, terms, scale = data(name, n, rng)
        t_np = best(f_np, *args); t_nb = best(f_nb, *args)
        e_np = []; e_nb = []
        for seed in range(20 if n <= 10**5 else 8):
            a, tm, sc = data(name, n, np.random.default_rng(1000 + seed))
            e_np.append(ulps(f_np(*a), tm, sc)); e_nb.append(ulps(f_nb(*a), tm, sc))
        print(f"{name:18s} {n:8d} {1e6*t_np:10.2f} {1e6*t_nb:10.2f} {t_nb/t_np:6.2f} | {np.mean(e_np):7.1f} {np.max(e_np):6.0f} | {np.mean(e_nb):8.1f} {np.max(e_nb):6.0f}")
