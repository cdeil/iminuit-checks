"""Accuracy and speed of summation methods for sums of log-likelihood terms."""
import math, sys, time
import numpy as np

try:
    import numba as nb
except ImportError:
    nb = None


def np_sum(x):
    return float(np.sum(x))


def sort_sum(x):
    return float(np.sum(np.sort(x)))


def fsum(x):
    return math.fsum(x)


def builtin_sum(x):
    return sum(x.tolist())


def block_fsum(x, block=128):
    """Pairwise sums of blocks, then an exact sum of the block sums."""
    m = len(x) // block * block
    parts = x[:m].reshape(-1, block).sum(axis=1)
    return math.fsum(parts) + 0.0 if m == len(x) else math.fsum([*parts.tolist(), *x[m:].tolist()])


def block_fsum_1024(x):
    return block_fsum(x, 1024)


def two_sum_cascade(x):
    """Pairwise tree in which every addition also yields its rounding error (TwoSum)."""
    s = np.asarray(x, dtype=np.float64)
    errors = []
    while s.size > 1:
        if s.size % 2:
            errors.append(float(s[-1]))  # carried exactly to the final exact sum
            s = s[:-1]
        a = s[0::2]
        b = s[1::2]
        t = a + b
        bb = t - a
        errors.append(float(np.sum((a - (t - bb)) + (b - bb))))
        s = t
    return math.fsum([float(s[0]), *errors]) if s.size else math.fsum(errors)


def lanes_neumaier(x, lanes=4096):
    """Neumaier summation in `lanes` independent lanes, then an exact sum of the lanes."""
    n = len(x) // lanes * lanes
    if n == 0:
        return math.fsum(x)
    v = x[:n].reshape(-1, lanes)
    s = v[0].astype(np.float64)
    c = np.zeros(lanes)
    for row in v[1:]:
        t = s + row
        big = np.abs(s) >= np.abs(row)
        c += np.where(big, (s - t) + row, (row - t) + s)
        s = t
    return math.fsum([*s.tolist(), *c.tolist(), *x[n:].tolist()])


def longdouble_sum(x):
    return float(np.sum(x, dtype=np.longdouble))


methods = {
    "np.sum (pairwise)": np_sum,
    "np.sort + np.sum (old code)": sort_sum,
    "math.fsum (exact)": fsum,
    "builtin sum(x.tolist())": builtin_sum,
    "block sums of 128 + fsum": block_fsum,
    "block sums of 1024 + fsum": block_fsum_1024,
    "TwoSum cascade (numpy)": two_sum_cascade,
    "Neumaier in 4096 lanes (numpy)": lanes_neumaier,
    "np.sum(dtype=longdouble)": longdouble_sum,
}

if nb is not None:
    jit = nb.njit(nogil=True, cache=False, error_model="numpy")

    @jit
    def nb_naive(x):
        return np.sum(x)

    @jit
    def nb_kahan(x):
        s = 0.0
        c = 0.0
        for v in x:
            y = v - c
            t = s + y
            c = (t - s) - y
            s = t
        return s

    @jit
    def nb_neumaier(x):
        s = 0.0
        c = 0.0
        for v in x:
            t = s + v
            if abs(s) >= abs(v):
                c += (s - t) + v
            else:
                c += (v - t) + s
            s = t
        return s + c

    @jit
    def nb_pairwise(x):
        # same scheme as numpy: blocks of 128 with eight accumulators, then a tree
        n = x.size
        if n < 8:
            s = 0.0
            for v in x:
                s += v
            return s
        if n <= 128:
            r = np.zeros(8)
            m = n - n % 8
            for i in range(0, m, 8):
                for j in range(8):
                    r[j] += x[i + j]
            s = ((r[0] + r[1]) + (r[2] + r[3])) + ((r[4] + r[5]) + (r[6] + r[7]))
            for i in range(m, n):
                s += x[i]
            return s
        h = n // 2
        h -= h % 8
        return nb_pairwise(x[:h]) + nb_pairwise(x[h:])

    for f in (nb_naive, nb_kahan, nb_neumaier, nb_pairwise):
        f(np.ones(1000))
    methods.update({
        "numba np.sum (naive loop)": nb_naive,
        "numba Kahan loop": nb_kahan,
        "numba Neumaier loop": nb_neumaier,
        "numba pairwise": nb_pairwise,
    })


def datasets(n, rng):
    x = rng.normal(size=n)
    yield "log N(0,1) at normal samples", -0.5 * x * x - 0.9189385332046727
    s = rng.random(n) < 0.1
    z = np.where(s, rng.normal(0.5, 0.01, n), rng.exponential(1, n))
    pdf = 0.1 * np.exp(-0.5 * ((z - 0.5) / 0.01) ** 2) / (0.01 * 2.5066282746310002) + 0.9 * np.exp(-z)
    yield "log of peak + exponential mixture", np.log(pdf)
    yield "wide range: log of lognormal(0, 20)", rng.normal(0, 20, n)


def timeit(f, x):
    best = math.inf
    reps = 0
    start = time.perf_counter()
    while reps < 3 or (time.perf_counter() - start < 0.3 and reps < 200):
        t0 = time.perf_counter()
        f(x)
        best = min(best, time.perf_counter() - t0)
        reps += 1
    return best


if __name__ == "__main__":
    n = int(float(sys.argv[1])) if len(sys.argv) > 1 else 1_000_000
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    print(f"n = {n:.0e}, {trials} random data sets per case, error in ulp of the exact sum, numpy {np.__version__}")
    print(f"longdouble mantissa bits: {np.finfo(np.longdouble).nmant}")
    rng = np.random.default_rng(1)
    names = [name for name, _ in datasets(10, rng)]
    err = {m: {d: [] for d in names} for m in methods}
    for trial in range(trials):
        for dname, x in datasets(n, np.random.default_rng([trial, n])):
            exact = math.fsum(x)
            u = math.ulp(exact)
            for m, f in methods.items():
                if m.startswith("builtin") and trial >= 5:
                    continue
                err[m][dname].append(abs(f(x) - exact) / u)
    x = next(datasets(n, np.random.default_rng(5)))[1]
    base = timeit(np_sum, x)
    tlog = timeit(np.log, np.exp(x))
    print(f"np.log of the same array: {1e3 * tlog:.3f} ms")
    print(f"{'method':32} {'ms':>8} {'x np.sum':>9} | " + " | ".join(f"{d[:24]:>24}" for d in names))
    print(f"{'':32} {'':>8} {'':>9} | " + " | ".join(f"{'mean / max ulp':>24}" for d in names))
    for m, f in methods.items():
        t = timeit(f, x)
        cells = " | ".join(f"{np.mean(err[m][d]):>11.2f} / {np.max(err[m][d]):>10.1f}" for d in names)
        print(f"{m:32} {1e3 * t:8.3f} {t / base:9.1f} | {cells}")
