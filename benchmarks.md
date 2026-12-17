# Benchmarks, repeated in December 2026

The numbers on iminuit's [benchmark page](https://scikit-hep.org/iminuit/benchmark.html) were measured in 2022 and 2023
on a laptop from 2018. Here they are repeated on two current machines. All times are medians; the full table is in
[data/timings.csv](data/timings.csv) (milliseconds).

| | Mac | Linux |
|---|---|---|
| Processor | Apple M5 Pro, 18 cores | Intel Core i5-14600K, 20 threads |
| "Now" | Python 3.14, iminuit 2.33 + all ready pull requests, Minuit2 6.42, pybind11 3.1.0, NumPy 2.5.5, numba 0.68.1, numba-stats 1.14.0, SciPy 1.18.1 | same |
| "2022" | Python 3.10, iminuit 2.11.2, NumPy 1.22.4, numba 0.56.0, numba-stats 1.1.0, SciPy 1.9.1 | same |

Running both sets of versions on the same machine separates new software from new hardware.

## Result

- **`UnbinnedNLL` has become much slower for large samples.** This is the only clear regression in iminuit itself, and [#1175](https://github.com/scikit-hep/iminuit/pull/1175) removes it.
- **The layer between Python and C++ is faster than in 2022.** Fits with 10 points, where this matters most, take 8–50 % less time.
- **Parallel numba costs far more for small samples than the page suggests**, because current machines have more cores.
- **RooFit has caught up.** On one thread it is now a little faster than numba.
- The comparison of minimizers and the statistical study still give the same picture.

## Unbinned fits became slower

Fit of 4 parameters with `UnbinnedNLL`, in milliseconds:

| Points | Mac 2022 | Mac now | Mac now, without the sort | Linux 2022 | Linux now |
|---:|---:|---:|---:|---:|---:|
| 1,000 | 0.68 | 1.36 | 0.72 | 0.50 | 2.84 |
| 100,000 | 90 | **479** | 87 | 33 | **516** |
| 1,000,000 | 966 | **5871** | 934 | 480 | **6323** |

Since 2.29.0 ([#1022](https://github.com/scikit-hep/iminuit/pull/1022), August 2024) the logarithms are sorted before they are summed, to make the sum more accurate.
It does not work out that way:

| Sum of 1,000,000 logarithms | Time | Relative error |
|---|---:|---:|
| Sorted, with numba (now) | 57.4 ms | 4.5e-14 |
| Sorted, without numba (now) | 26.6 ms | 0 |
| Plain `np.sum` ([#1175](https://github.com/scikit-hep/iminuit/pull/1175)) | 1.8 ms | 0 |
| Compensated sum (Neumaier) with numba | 1.9 ms | 0 |

`np.sum` adds in pairs, which is already accurate. numba's loop adds one by one, so it stays the least accurate even after sorting.
`UnbinnedNLL(log=True)` and the binned cost functions are not affected.

**Linux lost another factor of 2–3**, in all numba code and not only in iminuit. The likely reason: the numba packages of 2022 used Intel's vector math library (SVML) for `exp` and `log`,
and today's do not. `numba -s` reports "SVML Operational: True" for 0.56 and "False" for 0.68. iminuit cannot change this.

## Statements on the benchmark page

| Statement | Today |
|---|---|
| numba-stats is ten times faster than SciPy for small samples and three times for large ones | Small samples: yes, 22–25 times. Large: 1.4 times (Mac), 2.6 times (Linux). SciPy improved and numba lost SVML on Linux |
| `UnbinnedNLL` loses hardly any speed against the best handwritten function | **No longer true**: 5–6 times slower at 100,000 points. True again with [#1175](https://github.com/scikit-hep/iminuit/issues/1175) |
| A numba `cfunc` has the smallest overhead | Yes. 10 points: 0.08 ms, against 0.11 ms for a compiled function and 0.21 ms for `UnbinnedNLL` (Mac) |
| `parallel=True, fastmath=True` is fastest for large samples and slower for small ones | Yes, but see below |
| RooFit's CPU backend is comparable to numba | RooFit is now 1.2–1.6 times faster on one thread |
| The other RooFit backends are slower | Not `codegen`: it was 5 times slower than `cpu` and is now equally fast |
| Parallel numba beats RooFit by a large margin | Yes: 4.5 times (Mac) and 6 times (Linux) faster than the fastest RooFit variant at 1,000,000 points |
| Binned fits are 100 times faster | Yes: 59 times at 10,000 points, more than 1000 times at 1,000,000 |

RooFit generates its own random data, so compare it only roughly.

### Parallel fits

Time of a fit in milliseconds, numba with `parallel=True, fastmath=True` against one thread:

| Points | Mac, 1 thread | Mac, 18 threads | Mac, 6 threads | Linux, 1 thread | Linux, 20 threads | Linux, 6 threads |
|---:|---:|---:|---:|---:|---:|---:|
| 1,000 | 0.65 | 26 | 8.7 | 0.97 | 14 | 3.6 |
| 100,000 | 91 | 40 | 27 | 93 | 27 | 18 |
| 1,000,000 | 991 | 108 | 211 | 1115 | 95 | 138 |

Starting the threads costs time on every call. With few points that makes a fit 14–40 times slower, not slightly slower.
Up to about 100,000 points, fewer threads are faster. The page should recommend `NUMBA_NUM_THREADS`.

**New option: free-threaded Python.** 400 independent fits in 4 threads ran 3.8 times faster than one after the other, with exactly the same results
([checks/threads.py](checks/threads.py), Python 3.14t). With normal Python there is no gain. The page does not mention this yet.

## Call overhead

One call from C++ into a Python function that receives an array, on the Mac: 246 ns with 2 parameters, 264 ns with 50.
iminuit replaces pybind11's standard conversion for `std::vector<double>` with its own. That is still worth it: with the standard one the same calls take 514 and 1282 ns.

## Other minimizers

Function calls per parameter and largest deviation from the truth (medians of 16 problems, [checks/minimizers.py](checks/minimizers.py)):

| | 2 parameters | 10 parameters | 100 parameters |
|---|---|---|---|
| Minuit2, strategy 0 | 20 (7e-4) | 30 (1e-2) | 53 (1e-2) |
| Minuit2, strategy 1 (default) | 26 (7e-4) | 41 (2e-6) | 110 (1e-6) |
| Minuit2, strategy 2 | 31 (7e-4) | 59 (2e-6) | 218 (1e-6) |
| nlopt BOBYQA | 21 (3e-4) | 45 (6e-2) | 47 (3e-2) |
| nlopt NEWUOA | 16 (6e-5) | 34 (7e-3) | 49 (3e-2) |
| nlopt PRAXIS | 29 (5e-13) | 44 (2e-4) | 208 (2e-3) |
| nlopt SBPLX | 36 (1e-3) | 47 (9e-4) | 50 (7e-4) |
| SciPy BFGS | 22 (2e-6) | 37 (2e-6) | 90 (2e-6) |
| SciPy CG | 16 (8e-8) | 14 (7e-8) | 13 (4e-7) |
| SciPy L-BFGS-B (new here) | 16 (1e-7) | 15 (7e-7) | 16 (3e-7) |
| SciPy Powell | 43 (3e-12) | 40 (5e-12) | 49 (7e-12) |
| SciPy Nelder-Mead | 71 (3e-5) | 200 (4e+0) | 200 (1e+1) |

The discussion on the page still fits: Minuit2 is a good all-rounder, CG and Powell are best on this problem, Nelder-Mead should not be used.
L-BFGS-B is as good as CG and deserves a line. One sentence is too optimistic: strategy 0 does reduce the accuracy here from 10 parameters on (1e-2 instead of 2e-6).

## The statistical study

The notebook "Performance of cost functions" runs without changes in 21 seconds. Least-squares fits still report the right variance (ratio 0.8–1.15).
The robust losses still report 1.3 to 2.3 times too much from 30 points on, as the notebook warns.

## Problems in the benchmark code

- `doc/plots/bench.py` cannot run. It uses `Minuit.np_values`, removed in version 2.0, and has no `if __name__ == "__main__"`, which parallel processes need on macOS.
- The stored result `bench/cost.json` does not fit the current `bench/test_cost.py`; most tests have other names.
- The plots come from code that is not in the repository, so nobody can redraw them.

**Suggestion:** repair `bench.py`, add a script that draws the plots from the stored results, then update the page after [#1175](https://github.com/scikit-hep/iminuit/issues/1175) is merged.

## Repeat it

```bash
uv run --with iminuit --with numba-stats --with pytest-benchmark pytest bench/test_cost.py --benchmark-json=new.json
```

Run it in an iminuit checkout. RooFit is included if ROOT is installed; `pip install ROOT` now works on Linux and macOS (alpha version).
