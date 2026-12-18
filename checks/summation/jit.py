"""How accurate and fast are iminuit's jitted cost functions compared with the numpy versions?"""
import math, time
import numpy as np
from iminuit import cost

print("numba used:", hasattr(cost, "_chi2_nb"))
rng = np.random.default_rng(1)
for n in (10**3, 10**5, 10**6):
    y = rng.normal(size=n); ye = np.ones(n); ym = np.zeros(n)
    exact = math.fsum(((y - ym) / ye) ** 2)
    u = math.ulp(exact)
    def best(f, *a):
        t = math.inf
        for _ in range(30):
            t0 = time.perf_counter(); r = f(*a); t = min(t, time.perf_counter() - t0)
        return r, t
    r_np, t_np = best(cost._chi2_np, y, ye, ym)
    r_nb, t_nb = best(cost._chi2_nb, y, ye, ym)
    print(f"chi2 n={n:.0e}: numpy {1e3*t_np:.3f} ms, error {abs(r_np-exact)/u:.0f} ulp; numba {1e3*t_nb:.3f} ms, error {abs(r_nb-exact)/u:.0f} ulp")
    nn = rng.poisson(50, n).astype(float); mu = np.full(n, 50.0)
    t = nn * (np.log(nn) - np.log(mu)) + mu - nn
    exact = 2 * math.fsum(t); u = math.ulp(exact)
    r_np, t_np = best(cost._poisson_chi2_np, nn, mu)
    r_nb, t_nb = best(cost._poisson_chi2_nb, nn, mu)
    print(f"poisson_chi2 n={n:.0e}: numpy {1e3*t_np:.3f} ms, error {abs(r_np-exact)/u:.0f} ulp; numba {1e3*t_nb:.3f} ms, error {abs(r_nb-exact)/u:.0f} ulp")
    x = np.exp(-0.5 * y * y) / 2.5066282746310002
    exact = -math.fsum(np.log(x + cost._TINY_FLOAT)); u = math.ulp(exact)
    r_np, t_np = best(cost._unbinned_nll_np, x)
    r_nb, t_nb = best(cost._unbinned_nll_nb, x)
    print(f"unbinned_nll n={n:.0e}: numpy {1e3*t_np:.3f} ms, error {abs(r_np-exact)/u:.0f} ulp; numba {1e3*t_nb:.3f} ms, error {abs(r_nb-exact)/u:.0f} ulp")
