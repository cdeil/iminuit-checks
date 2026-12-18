"""Does the summation method change an unbinned fit? Normal + exponential mixture, 4 parameters."""
import math, sys, time, warnings
import numpy as np
from iminuit import Minuit, cost

n = int(float(sys.argv[1])) if len(sys.argv) > 1 else 1_000_000
TINY = cost._TINY_FLOAT

sums = {
    "math.fsum (exact)": lambda logs: -math.fsum(logs),
    "np.sum (pairwise)": lambda logs: -float(np.sum(logs)),
    "np.sort + np.sum (old)": lambda logs: -float(np.sum(np.sort(logs))),
    "naive loop (as numba np.sum)": lambda logs: -float(np.cumsum(logs)[-1]),
}


def pdf(x, f, mu, sigma, tau):
    return f * np.exp(-0.5 * ((x - mu) / sigma) ** 2) / (sigma * 2.5066282746310002) + (1 - f) * np.exp(-x / tau) / tau


for seed in range(3):
    rng = np.random.default_rng(seed)
    x = np.where(rng.random(n) < 0.2, rng.normal(1.0, 0.1, n), rng.exponential(1.0, n))
    ref = None
    for name, s in sums.items():
        cost._unbinned_nll = lambda v, s=s: s(np.log(v + TINY))
        c = cost.UnbinnedNLL(x, pdf)
        m = Minuit(c, f=0.3, mu=0.9, sigma=0.15, tau=1.3)
        m.limits["f"] = (0, 1)
        m.limits["sigma", "tau"] = (0, None)
        t0 = time.perf_counter()
        m.migrad()
        m.hesse()
        dt = time.perf_counter() - t0
        v, e = np.array(m.values), np.array(m.errors)
        if ref is None:
            ref = (v, e, m.fval)
        print(f"n {n:.0e} seed {seed} {name:30} valid {m.valid} accurate {m.accurate} nfcn {m.nfcn:4} time {dt:5.1f} s "
              f"fval-fval_exact {m.fval - ref[2]:+.2e} max|dvalue|/sigma {np.max(np.abs(v - ref[0]) / ref[1]):.1e} "
              f"max|derror|/error {np.max(np.abs(e / ref[1] - 1)):.1e}", flush=True)
    if seed:
        continue
    # Noise of the function value: steps of 1e-10 sigma in mu change the true value by less than 1e-18.
    best, err = ref[0], ref[1]
    logs0 = np.log(pdf(x, *best) + TINY)
    total = math.fsum(logs0)
    print(f"  2*NLL = {-2 * total:.6e}, one ulp of it = {math.ulp(2 * total):.1e}")
    rows = {k: [] for k in list(sums) + ["offset: np.sum(logs - logs at start)"]}
    for k in range(1, 201):
        p = best.copy()
        p[1] += k * 1e-10 * err[1]
        logs = np.log(pdf(x, *p) + TINY)
        exact = -2 * math.fsum(logs)
        for name, s in sums.items():
            rows[name].append(2 * s(logs) - exact)
        d = logs - logs0
        rows["offset: np.sum(logs - logs at start)"].append(-2 * float(np.sum(d)) - (-2 * math.fsum(d)))
    for name, r in rows.items():
        r = np.array(r)
        print(f"  error of 2*NLL over 200 nearby points, {name:38}: rms {np.sqrt(np.mean(r**2)):.1e} max {np.max(np.abs(r)):.1e}")
    # the exact result itself is quantized to the ulp of the total; with an offset the total is small
    d = np.log(pdf(x, *(best + 0.5 * err)) + TINY) - logs0
    print(f"  with an offset: 2*NLL difference for a shift of 0.5 sigma in all parameters = {-2 * math.fsum(d):.6f}, "
          f"one ulp of it = {math.ulp(2 * math.fsum(d)):.1e}")
