import math
import numpy as np
import numba as nb
from iminuit import cost
from iminuit.cost import log_or_zero

rng = np.random.default_rng(1)
n = 10**6
k = rng.poisson(50, n).astype(float); mu = np.full(n, 50.0)
jit = nb.njit(nogil=True, error_model="numpy")

@jit
def terms(k, mu):
    return k * (log_or_zero(k) - log_or_zero(mu)) + mu - k

@jit
def total(k, mu):
    return 2 * np.sum(k * (log_or_zero(k) - log_or_zero(mu)) + mu - k)

@jit
def naive(t):
    s = 0.0
    for v in t:
        s += v
    return 2 * s

t = terms(k, mu)
t_np = k * (log_or_zero(k) - log_or_zero(mu)) + mu - k
exact = 2 * math.fsum(t_np); u = math.ulp(exact)
print("jitted terms equal numpy terms:", np.array_equal(t, t_np), "dtype", t.dtype)
print("jitted total - exact:", (total(k, mu) - exact) / u, "ulp")
print("naive loop over the same terms - exact:", (naive(t_np) - exact) / u, "ulp")
print("np.cumsum (also naive) - exact:", (2 * np.cumsum(t_np)[-1] - exact) / u, "ulp")
print("smallest and largest term:", t_np.min(), t_np.max(), "mean", t_np.mean())
