# Open pull requests and issues

State of 2026-12-17, 14:00 CET, against `develop` at [`3535e3e`](https://github.com/scikit-hep/iminuit/commit/3535e3e1273c7f00b92d8748f7a7923c01253a64).

How this was checked: all ready pull requests were merged into one scratch copy. That gave no conflicts, 880 passing tests
(macOS, Python 3.14) and no ruff or mypy errors. All changes by contributors were read.
"Test fails without the fix" means that the new tests were run on `develop` and fail there.

Pull requests of contributors need a maintainer's review on GitHub; the assessments here do not replace it.

## Pull requests: 22 open, 17 ready

### Ready, in this order

| PR | Opened | Lines | What it does | Assessment | Next step |
|---|---|---|---|---|---|
| [#1215](https://github.com/scikit-hep/iminuit/pull/1215) | 2026-09-15 | +162 −86 | Minuit2 6.42 from GooFit/Minuit2 instead of the whole ROOT repository | **Ready**, approved. Also fixes [#1250](https://github.com/scikit-hep/iminuit/issues/1250). CI checkouts drop from 20–50 s to 1–11 s, and failed ROOT clones were one reason for red jobs | Merge first |
| [#1254](https://github.com/scikit-hep/iminuit/pull/1254) | 2026-12-14 | +3 −1 | The JAX test fits the function it was meant to fit | **Ready**, approved | Merge |
| [#1265](https://github.com/scikit-hep/iminuit/pull/1265) | 2026-12-17 | +0 −1 | Removes an outdated TODO | **Ready**. The red job was cancelled, not a failure | Merge |
| [#1261](https://github.com/scikit-hep/iminuit/pull/1261) | 2026-12-17 | +15 −33 | Python 3.11 or newer | **Ready**. 4 red macOS jobs: cancelled, runner lost, ROOT clone broke | Restart the failed jobs, merge |
| [#1262](https://github.com/scikit-hep/iminuit/pull/1262) | 2026-12-17 | +35 −7 | `minimize(disp=…)` no longer changes the print level for later fits | **Ready**. Test fails without the fix | Review, merge |
| [#1264](https://github.com/scikit-hep/iminuit/pull/1264) | 2026-12-17 | +93 −28 | `py.typed` and corrected public type hints | **Ready** | Review, merge |
| [#1263](https://github.com/scikit-hep/iminuit/pull/1263) | 2026-12-17 | +29 −42 | More ruff rules | **Ready**. 2 red macOS jobs: one cancelled, one download timeout | Restart the failed jobs, merge |
| [#1266](https://github.com/scikit-hep/iminuit/pull/1266) | 2026-12-17 | +0 −79 | Removes unused code and 12 asserts that cannot fail | **Ready**. Coveralls is red because of −0.002 %, the other red job was cancelled | Review, merge |
| [#1223](https://github.com/scikit-hep/iminuit/pull/1223) | 2026-10-12 | +59 −5 | `NormalConstraint`: switch between errors and a full covariance matrix | **Ready**. Test fails without the fix. Covers item 36 of [#1192](https://github.com/scikit-hep/iminuit/issues/1192). Waiting for two months | Review, merge |
| [#1224](https://github.com/scikit-hep/iminuit/pull/1224) | 2026-10-12 | +69 −1 | `mask` works on multidimensional unbinned data | **Ready**. Test fails without the fix. Waiting for two months | Review, merge |
| [#1231](https://github.com/scikit-hep/iminuit/pull/1231) | 2026-11-10 | +52 −5 | `Template(method="asy")` with a parametric model | **Ready**. Test fails without the fix. Covers item 14 of [#1192](https://github.com/scikit-hep/iminuit/issues/1192) | Review, merge |
| [#1232](https://github.com/scikit-hep/iminuit/pull/1232) | 2026-11-13 | +31 −1 | `use_pdf="approximate"` for multidimensional histograms | **Ready**. Test fails without the fix | Review, merge |
| [#1242](https://github.com/scikit-hep/iminuit/pull/1242) | 2026-12-03 | +54 −3 | Pulls and `ndata` of masked 2D histograms | **Ready after an update**. Test fails without the fix. 5 red jobs are old problems: a flaky test since rewritten, a download timeout, and Pyodide builds since repaired by [#1245](https://github.com/scikit-hep/iminuit/pull/1245) | Update the branch, then merge |
| [#1259](https://github.com/scikit-hep/iminuit/pull/1259) | 2026-12-16 | +12 −1 | Correct correlations for very small variances | **Ready**. Test fails without the fix | Review, merge |
| [#1258](https://github.com/scikit-hep/iminuit/pull/1258) | 2026-12-15 | +25 −4 | Soft L1 loss stays correct for extreme residuals | **Ready**. Test fails without the fix. The function takes twice as long (238 instead of 123 µs for 100,000 points), which is fine for a fit | Review, merge |
| [#1247](https://github.com/scikit-hep/iminuit/pull/1247) | 2026-12-08 | +8 −5 | Repairs three tests that could not fail | **Ready**. Covers items 49–51 of [#1192](https://github.com/scikit-hep/iminuit/issues/1192) | Click "Approve and run", then merge |
| [#1239](https://github.com/scikit-hep/iminuit/pull/1239) | 2026-11-30 | +30 −0 | FAQ: errors near a parameter limit | **Ready**. The example was run; all printed numbers are right. Answers [#1142](https://github.com/scikit-hep/iminuit/issues/1142) | Click "Approve and run", then merge |

### Needs work or a decision

| PR | Opened | Lines | What it does | Assessment | Next step |
|---|---|---|---|---|---|
| [#1175](https://github.com/scikit-hep/iminuit/pull/1175) (draft) | 2026-09-08 | +5 −11 | No sorting before the sum in `UnbinnedNLL` | **Worth finishing before the release.** The sort came with 2.29.0 and makes unbinned fits of large samples [5 to 6 times slower](benchmarks.md#unbinned-fits-became-slower). It does not make them more accurate | Take out of draft, review, merge |
| [#1260](https://github.com/scikit-hep/iminuit/pull/1260) (draft) | 2026-12-17 | +54 −0 | Warns when a huge limit range moves the start value | **Not ready.** It warns in `migrad` and `simplex`, but the example in [#1106](https://github.com/scikit-hep/iminuit/issues/1106) calls only `hesse()`: there 1.5 still becomes 954 without a warning | Ask for `hesse` as well |
| [#1216](https://github.com/scikit-hep/iminuit/pull/1216) | 2026-09-15 | +65 −0 | Lazy imports | **On hold.** Approved, but PySide6 breaks with the lazy imports of Python 3.15 | Wait for the PySide6 fix |
| [#1198](https://github.com/scikit-hep/iminuit/pull/1198) (draft) | 2026-09-11 | +19 −24 | First slider move in the notebook widget | **On hold** by its author. Conflict in `ipywidget.py` | Wait |
| [#1126](https://github.com/scikit-hep/iminuit/pull/1126) | 2026-02-24 | +582 −26 | Custom integrators for PDFs | **Not ready.** Conflict in `cost.py`. A maintainer doubted on 2026-06-15 that this belongs in the cost functions; no answer since | Decide. Suggestion: close it, and show in a tutorial how to build a CDF from a PDF |

## Issues: 17 open

| Issue | Opened | Topic | Assessment | Next step |
|---|---|---|---|---|
| [#1257](https://github.com/scikit-hep/iminuit/issues/1257) | 2026-12-15 | Release planning | Active | Release after the merges above plus [#1175](https://github.com/scikit-hep/iminuit/issues/1175) |
| [#1250](https://github.com/scikit-hep/iminuit/issues/1250) | 2026-12-13 | `TypeError` with `hessian` but without `g2` | Confirmed on `develop`, works with [#1215](https://github.com/scikit-hep/iminuit/issues/1215) | Closes with [#1215](https://github.com/scikit-hep/iminuit/issues/1215) |
| [#1243](https://github.com/scikit-hep/iminuit/issues/1243) | 2026-12-06 | Analytic gradient for `cost.Template` | Good proposal with derivation and numbers (up to 5 times fewer calls). `Template` is the only cost function without a gradient | Invite a pull request |
| [#1192](https://github.com/scikit-hep/iminuit/issues/1192) | 2026-09-08 | Review with 91 items | Still useful, see [below](#status-of-the-review-in-1192) | Update the checkboxes, work through the small ones |
| [#1142](https://github.com/scikit-hep/iminuit/issues/1142) | 2026-07-01 | Small HESSE errors near a limit | Expected behaviour: HESSE describes the shape at the minimum, not the allowed range. MINOS is the right tool | Merge [#1239](https://github.com/scikit-hep/iminuit/issues/1239), link it, close |
| [#1115](https://github.com/scikit-hep/iminuit/issues/1115) | 2025-10-30 | Custom integrator | Depends on the decision on [#1126](https://github.com/scikit-hep/iminuit/issues/1126) | Decide together |
| [#1106](https://github.com/scikit-hep/iminuit/issues/1106) | 2025-08-26 | Huge limits move the start value | Confirmed. Comes from the variable transformation in Minuit2 | Closes with [#1260](https://github.com/scikit-hep/iminuit/issues/1260) once it covers `hesse` |
| [#1041](https://github.com/scikit-hep/iminuit/issues/1041) | 2024-09-21 | Default `use_simplex=True` changed results | Answered in 2024, the default is there to stay | Close |
| [#982](https://github.com/scikit-hep/iminuit/issues/982) | 2024-04-05 | Arrays of different sizes as arguments | Still not possible. The discussion ended with "not a good fit" | Close, with a short FAQ example on packing parameters into one array |
| [#981](https://github.com/scikit-hep/iminuit/issues/981) | 2024-04-02 | Keyword-only cost functions | Still fails: `def cost(*, a, b)` gives "a is not one of the parameters []" | Small feature (about 60 lines), or at least a clearer message |
| [#746](https://github.com/scikit-hep/iminuit/issues/746) | 2022-04-05 | `hesse()` can make a valid minimum invalid | Still happens, but only with strategy 0: 23 of 1497 random fits, and none of 1499 with the default strategy | Small pull request: warn and suggest another `migrad()` |
| [#718](https://github.com/scikit-hep/iminuit/issues/718) | 2022-03-03 | Parallel computation | Documented on the benchmark page; works with numba | Add the [note on threads](benchmarks.md#parallel-fits), then close |
| [#695](https://github.com/scikit-hep/iminuit/issues/695) | 2021-10-25 | Tutorial on MCMC | No activity since 2021 | Close unless somebody wants to write it |
| [#661](https://github.com/scikit-hep/iminuit/issues/661) | 2021-06-04 | Global Bayesian optimization | No activity since 2021. Any minimizer can be combined with iminuit, see the tutorial "Using external minimizers" | Close |
| [#660](https://github.com/scikit-hep/iminuit/issues/660) | 2021-06-04 | nlopt | Same as [#661](https://github.com/scikit-hep/iminuit/issues/661) | Close |
| [#639](https://github.com/scikit-hep/iminuit/issues/639) | 2021-04-09 | Document local and global minima | Still missing: the word "global" appears nowhere in the docs | Small docs pull request (about 15 lines), then close |
| [#309](https://github.com/scikit-hep/iminuit/issues/309) | 2018-09-11 | JOSS paper | No activity since 2021 | Decide: write it or close |

With the suggestions above, 12 issues could be closed soon: [#1250](https://github.com/scikit-hep/iminuit/issues/1250), [#1142](https://github.com/scikit-hep/iminuit/issues/1142), [#1106](https://github.com/scikit-hep/iminuit/issues/1106), [#1041](https://github.com/scikit-hep/iminuit/issues/1041), [#982](https://github.com/scikit-hep/iminuit/issues/982), [#981](https://github.com/scikit-hep/iminuit/issues/981), [#746](https://github.com/scikit-hep/iminuit/issues/746), [#718](https://github.com/scikit-hep/iminuit/issues/718), [#661](https://github.com/scikit-hep/iminuit/issues/661), [#660](https://github.com/scikit-hep/iminuit/issues/660), [#695](https://github.com/scikit-hep/iminuit/issues/695) and [#639](https://github.com/scikit-hep/iminuit/issues/639).

## Status of the review in [#1192](https://github.com/scikit-hep/iminuit/issues/1192)

Checked again on `develop`.

- **Covered by open pull requests:** 14 ([#1231](https://github.com/scikit-hep/iminuit/issues/1231)), 36 ([#1223](https://github.com/scikit-hep/iminuit/issues/1223)), 49–51 ([#1247](https://github.com/scikit-hep/iminuit/issues/1247)), 52 ([#1254](https://github.com/scikit-hep/iminuit/issues/1254)), 69 ([#1175](https://github.com/scikit-hep/iminuit/issues/1175)), 88 ([#1261](https://github.com/scikit-hep/iminuit/issues/1261)). Partly: 66 ([#1264](https://github.com/scikit-hep/iminuit/issues/1264)), 80 ([#1266](https://github.com/scikit-hep/iminuit/issues/1266)), 85 and 87 ([#1263](https://github.com/scikit-hep/iminuit/issues/1263), [#1264](https://github.com/scikit-hep/iminuit/issues/1264)).
- **No longer happen:** 33, and from 40 the name mismatch and the short mask.
- **Not checked again:** 39, 46–48, 55, 71–76, 79, 82–84, 86, 89–91.
- **Still happen:**

| Item | Problem | Size |
|---|---|---|
| 19 | `hesse()` keeps the old EDM goal after `tol` changes | small |
| 23 | Pickling a `FunctionMinimum` loses `g2` | small |
| 25 | `m.limits = None` raises `TypeError` | small |
| 26 | A rejected error of 0 is replaced without looking at the parameter value | small |
| 27 | The docstring parser returns `**kwargs` as a parameter | small |
| 28 | A deprecated keyword silently overrides the new one | goes away with the [deprecated API](ideas.md#1-remove-old-api) |
| 29 | Version "2.30" counts as older than "2.30.0" | goes away with the deprecated API |
| 30 | LaTeX output shows minus infinity without the sign | small |
| 31 | `pdg_format(1, 0.3549)` gives `1.0 ± 0.4`, not `1.00 ± 0.35` | check the PDG rule first |
| 32 | A failed `mask` assignment leaves the bad mask in place | small |
| 34 | Log spacing detection still warns for a single point | small |
| 35 | Parameter names are not escaped in HTML | small |
| 37, 40 | Assertion errors that users can trigger, see [ideas](ideas.md#3-no-assert-in-library-code) | medium |
| 45 | The step of the interactive widgets ignores the value | small |
| 53 | One test compares without `assert`, another tests the wrong class | small |
| 54 | `test_without_numba.py` right before `test_LeastSquares_pickle` breaks the second test | small |
| 59 | `nox` needs the network to start | small |
| 78 | Cost functions have a `__dict__` although they define `__slots__` | small |
