# How precise is the sum in the cost functions?

Background: [#1175](https://github.com/scikit-hep/iminuit/pull/1175) removes the sort before the sum in `UnbinnedNLL`.
The open question in its review is whether a more precise sum is worth its cost. Measured on 2026-12-18 with
NumPy 2.5.5, numba 0.68.1 and Python 3.14 on the two machines of the [benchmarks](benchmarks.md).
Scripts: [checks/summation/](checks/summation).

## In short

- **`np.sum` is already at the last bit.** For a million log-likelihood terms it differs from the exactly rounded
  result by at most 1 ulp (unit in the last place), and it agrees with it in about 70 % of the cases.
  With 100 million terms it is still within 1 ulp.
- **The sort never helped.** It costs 40 to 250 times the sum and is not more precise. For terms of both signs it is worse.
- **An exactly rounded sum costs little, but changes nothing in a fit.** Block sums plus `math.fsum` cost 20 to 30 % more
  than `np.sum`. Fit results differ by 10⁻⁹ of an error.
- **The imprecise path is numba.** Inside a jitted function `np.sum` is a plain loop: hundreds to thousands of ulp off
  for a million terms. From about 100 000 points on, the jitted cost functions are also not faster than NumPy.
- **What limits the precision is the size of the total.** A sum of 1.8 million cannot be known better than 2·10⁻¹⁰,
  whatever the algorithm. RooFit and zfit subtract an offset for this reason.

## Sum of one million terms

Error against `math.fsum` in ulp of the total, mean and maximum over 40 random data sets.
"Realistic" are log densities of a normal distribution and of a peak on an exponential background, which gave the same
numbers. "Wide" are normal numbers of both signs with a width of 20, which is harder than any likelihood.
Taking the logarithm of the same array takes 1.5 ms (Mac) and 2.1 ms (Linux).

| Method | Mac | Linux | Realistic: mean, max | Wide: mean, max |
|---|---|---|---|---|
| `np.sum` (pairwise) | 0.10 ms | 0.13 ms | 0.3, 1 | 5, 54 |
| `np.sum(np.sort(x))`, the current code | 24 ms | 5.8 ms | 0.3–0.5, 1 | 948, 12970 |
| Block sums of 1024 with `np.sum`, then `math.fsum` | 0.12 ms | 0.16 ms | 0.0, 1 | 6, 122 |
| TwoSum in a pairwise tree, pure NumPy | 1.5 ms | 3.5 ms | 0, 0 | 0, 0 |
| Neumaier in 4096 lanes, pure NumPy | 2.0 ms | 2.9 ms | 0, 0 | 0, 0 |
| `math.fsum` | 18 ms | 23 ms | exact | exact |
| `sum(x.tolist())`, Neumaier since Python 3.12 | 10 ms | 13 ms | 0, 0 | 0, 0 |
| `np.sum(x, dtype=np.longdouble)` | 0.10 ms | 2.3 ms | 0.3, 1 on the Mac; 0, 0 on Linux | 5, 54; 0, 0 |
| numba: `np.sum`, which is a plain loop there | 0.47 ms | 0.38 ms | 150–177, 445 | 684, 18156 |
| numba: Kahan loop | 1.8 ms | 1.5 ms | 0, 0 | 1, 6 |
| numba: Neumaier loop | 0.62 ms | 0.92 ms | 0, 0 | 0, 0 |
| numba: pairwise with eight accumulators, as in NumPy | 0.30 ms | 0.45 ms | 0.3, 1 | 5, 54 |

With 100 million terms (Linux, 3 data sets) `np.sum` stays within 1 ulp for realistic terms, block sums plus `fsum`
are exact at 1.1 times the cost, and the plain loop is 300 to 1800 ulp off on average.

`longdouble` has 80 bits only on x86 with Linux or macOS. On Apple Silicon and on Windows it is the same as `float64`.

## Effect on a fit

`UnbinnedNLL` with one million events, a peak on an exponential background and four parameters, three data sets.
The reference is the same fit with `math.fsum`.

| Sum | Function calls | Largest shift of a value | Largest change of an error | Noise of the function value |
|---|---|---|---|---|
| `np.sum` | same | 1.5·10⁻⁹ of its error | 2·10⁻⁷ | 1·10⁻¹⁰, at most 1 ulp |
| sorted, as today | same | 7·10⁻¹⁰ | 5·10⁻⁷ | 1.5·10⁻¹⁰ |
| plain loop, as in numba | 2 more in two of three fits | 4·10⁻⁷ | 1·10⁻⁴ | 5·10⁻⁸ |

One ulp of the total of 1.8 million is 2.3·10⁻¹⁰. Even an exact sum is rounded to that. If the logarithms at the start
values are subtracted term by term, the total near the minimum is of order one and one ulp is 10⁻¹⁶.

## The jitted cost functions

iminuit 2.33.0 and `develop`, both machines, error in ulp against `math.fsum`:

| Function | Points | NumPy version | numba version |
|---|---|---|---|
| `chi2` | 10⁵ | 0.06–0.11 ms, 0 ulp | 0.11–0.16 ms, 121 ulp |
| `chi2` | 10⁶ | 0.6–2.1 ms, 0 ulp | 1.1–3.0 ms, 69 ulp |
| `poisson_chi2` | 10⁶ | 6.3–14 ms, 0 ulp | 6.7–14 ms, 21630 ulp |
| `_unbinned_nll` | 10⁶ | 8–27 ms, 0 ulp | 57–66 ms, 265 ulp |

With 1000 points the numba versions are 1.3 to 2 times faster (0.001 to 0.010 ms) and 1 to 7 ulp off, except
`_unbinned_nll` on Linux, which is slower there as well.
The terms are identical in both versions, and a plain loop over the NumPy terms gives the same result as numba.
`poisson_chi2` is so far off because every bin has the same expectation in this test: a few term values repeat, and
the rounding of a plain loop then adds up instead of averaging out.
An absolute error of 3·10⁻⁶ on a chi-square of a million still does no harm.

## What other projects do

| Project | Sum of the likelihood terms |
|---|---|
| NumPy | Pairwise since 1.9 (2014), which closed [numpy#2448](https://github.com/numpy/numpy/issues/2448). No compensated sum: [numpy#8786](https://github.com/numpy/numpy/issues/8786) is open since 2017. Pairwise only along the fast axis; `cumsum`, `einsum` and reductions that cast in chunks are not |
| Python | [`math.fsum`](https://docs.python.org/3/library/math.html#math.fsum) is exact. The builtin `sum` uses Neumaier since 3.12, for `float` objects only, so not for `sum(array)` |
| SciPy | Nothing public |
| ROOT, RooFit | [`ROOT::Math::KahanSum`](https://github.com/root-project/root/blob/13fa4754e611b6dafe036acd253b5e841ea5b4d2/math/mathcore/inc/Math/Util.h#L95-L141) with several accumulators. The likelihood keeps sum and carry and [subtracts an offset](https://github.com/root-project/root/blob/13fa4754e611b6dafe036acd253b5e841ea5b4d2/roofit/roofitcore/src/RooFit/EvalContext.cxx#L101-L113) from both |
| Minuit2 | Plain loops in its own Fumili cost functions |
| zfit | [Kahan sum above 200 000 events](https://github.com/zfit/zfit/blob/c567d3103ddff7848a3f595f7c032ee1821877d4/src/zfit/core/loss.py#L131-L141), and a constant subtracted per event by default |
| pyhf, Gammapy (most statistics) | `np.sum` |
| Sherpa | [Kahan sum](https://github.com/sherpa/sherpa/blob/b98a9e3e637d9ce9d1859b7d0dd8d6c4e2de3ef2/sherpa/include/sherpa/utils.hh#L214-L230) in C++ |
| Stan, numba | Plain loop |
| Julia, Arrow, PyTorch | Pairwise or blocked sums |
| pandas, DuckDB | Kahan in group and rolling sums |
| Boost.Histogram | Neumaier accumulator, [documented as 3 to 5 times slower](https://github.com/boostorg/histogram/blob/dd8498eee7ec2196e2ba8239e269d88fd4534972/include/boost/histogram/accumulators/sum.hpp#L20-L28) |

Compensated sums (Kahan, Neumaier) cost 4 to 7 operations per element and need a loop, so they are only available
with a compiler. With numba they work only without `fastmath`, which iminuit does not set.

## Suggestions

1. **Merge [#1175](https://github.com/scikit-hep/iminuit/pull/1175) with the plain `np.sum`.** It is 40 to 250 times
   faster than the sort and as precise.
2. **Optional: block sums plus `math.fsum`** (five lines) if an exactly rounded result is wanted. It needs terms of
   one sign to be reliable, which a sum of logarithms usually has. No fit result changes.
3. **Separate topic: the numba paths.** Either sum with eight accumulators or Neumaier inside the jitted functions,
   or use numba only for small arrays, where it is faster. This is where iminuit loses precision today.
4. **Separate idea: an offset option** as in RooFit and zfit. It is the only measure that makes the function value
   more precise than the last bit of a large total.
