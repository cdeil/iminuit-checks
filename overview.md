# Open pull requests and issues

State of 2026-12-17, 17:00 CET, against `develop` at [`6c2889a`](https://github.com/scikit-hep/iminuit/commit/6c2889a3a6a39df09a2ff62f6f8a2c2c31172221).

How this was checked: the candidates were merged into one scratch copy of `develop` with the new Minuit2 6.42. That gave no conflicts,
884 passing tests (macOS, Python 3.14) and no ruff or mypy errors. Each one also passes alone. All changes by contributors were read.

## Pull requests: 17 open

Merged on 2026-12-17: [#1240](https://github.com/scikit-hep/iminuit/pull/1240), [#1268](https://github.com/scikit-hep/iminuit/pull/1268), [#1215](https://github.com/scikit-hep/iminuit/pull/1215), [#1254](https://github.com/scikit-hep/iminuit/pull/1254), [#1265](https://github.com/scikit-hep/iminuit/pull/1265), [#1259](https://github.com/scikit-hep/iminuit/pull/1259), [#1258](https://github.com/scikit-hep/iminuit/pull/1258), [#1223](https://github.com/scikit-hep/iminuit/pull/1223).

### From contributors

| PR | Lines | What it does | State | Next step |
|---|---|---|---|---|
| [#1224](https://github.com/scikit-hep/iminuit/pull/1224) | +69 −1 | `mask` works on multidimensional unbinned data | Approved on 2026-12-17 | Merge from 2026-12-18, if no other maintainer objects |
| [#1231](https://github.com/scikit-hep/iminuit/pull/1231) | +52 −5 | `Template(method="asy")` with a parametric model | Approved on 2026-12-17 | Same |
| [#1232](https://github.com/scikit-hep/iminuit/pull/1232) | +31 −1 | `use_pdf="approximate"` for multidimensional histograms | Approved on 2026-12-17 | Same |
| [#1242](https://github.com/scikit-hep/iminuit/pull/1242) | +54 −3 | Pulls and `ndata` of masked 2D histograms | Test fails without the fix. CI is running | Review when CI is green |
| [#1247](https://github.com/scikit-hep/iminuit/pull/1247) | +8 −5 | Repairs three tests that could not fail | CI is running | Review when CI is green |
| [#1239](https://github.com/scikit-hep/iminuit/pull/1239) | +30 −0 | FAQ: errors near a parameter limit | Example and numbers checked. CI is running | Review when CI is green, then close [#1142](https://github.com/scikit-hep/iminuit/issues/1142) |
| [#1260](https://github.com/scikit-hep/iminuit/pull/1260) (draft) | +54 −0 | Warns when a huge limit range moves the start value | Works for `migrad` and `simplex`. The example in [#1106](https://github.com/scikit-hep/iminuit/issues/1106) calls only `hesse()`: there 1.5 still becomes 954 without a warning | Ask for `hesse` as well |
| [#1175](https://github.com/scikit-hep/iminuit/pull/1175) (draft) | +5 −11 | No sorting before the sum in `UnbinnedNLL`, which makes [large fits 5 to 6 times faster](benchmarks.md#unbinned-fits-became-slower) | The author wants to return to it after the next release | Decide if it should go into this release |
| [#1216](https://github.com/scikit-hep/iminuit/pull/1216) | +65 −0 | Lazy imports | On hold: PySide6 breaks with the lazy imports of Python 3.15 | Wait for PySide6 |
| [#1198](https://github.com/scikit-hep/iminuit/pull/1198) (draft) | +19 −24 | First slider move in the notebook widget | On hold by its author. Conflict in `ipywidget.py` | Wait |
| [#1126](https://github.com/scikit-hep/iminuit/pull/1126) | +582 −26 | Custom integrators for PDFs | Conflict in `cost.py`. No answer since 2026-06-15 to the doubt that this belongs in the cost functions | Decide |

### From this review, waiting for another maintainer

| PR | Lines | What it does | State |
|---|---|---|---|
| [#1261](https://github.com/scikit-hep/iminuit/pull/1261) | +15 −33 | Python 3.11 or newer | One positive comment. CI is running again after an update |
| [#1262](https://github.com/scikit-hep/iminuit/pull/1262) | +35 −7 | `minimize(disp=…)` no longer changes the print level for later fits | No review yet |
| [#1264](https://github.com/scikit-hep/iminuit/pull/1264) | +93 −28 | `py.typed` and corrected public type hints | Question about `UserBound` answered |
| [#1266](https://github.com/scikit-hep/iminuit/pull/1266) | +0 −67 | Removes unused code | Keeps all asserts in use now, see below |
| [#1263](https://github.com/scikit-hep/iminuit/pull/1263) | +29 −42 | More ruff rules | Open comment: one line became two in `_repr_html.py` |
| [#1267](https://github.com/scikit-hep/iminuit/pull/1267) | +24 −1 | VS Code and clangd find the pybind11 headers | Open question: is there a better way? |

### Asserts: later, in their own pull requests

Asserts in the library are handled separately and later. [#1266](https://github.com/scikit-hep/iminuit/pull/1266) no longer touches any that are in use. Details are in [ideas](ideas.md#3-no-assert-in-library-code).

## Issues: 17 open

| Issue | Opened | Topic | Assessment | Next step |
|---|---|---|---|---|
| [#1257](https://github.com/scikit-hep/iminuit/issues/1257) | 2026-12-15 | Release planning | Active | Release after the merges above plus [#1175](https://github.com/scikit-hep/iminuit/issues/1175) |
| [#1250](https://github.com/scikit-hep/iminuit/issues/1250) | 2026-12-13 | `TypeError` with `hessian` but without `g2` | Fixed by [#1215](https://github.com/scikit-hep/iminuit/issues/1215): the example in the issue works on `develop` | Add it as a test, then close |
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

- **Done:** 36 ([#1223](https://github.com/scikit-hep/iminuit/issues/1223)), 52 ([#1254](https://github.com/scikit-hep/iminuit/issues/1254))
- **Covered by open pull requests:** 14 ([#1231](https://github.com/scikit-hep/iminuit/issues/1231)), 49–51 ([#1247](https://github.com/scikit-hep/iminuit/issues/1247)), 69 ([#1175](https://github.com/scikit-hep/iminuit/issues/1175)), 88 ([#1261](https://github.com/scikit-hep/iminuit/issues/1261)). Partly: 66 ([#1264](https://github.com/scikit-hep/iminuit/issues/1264)), 80 ([#1266](https://github.com/scikit-hep/iminuit/issues/1266)), 85 and 87 ([#1263](https://github.com/scikit-hep/iminuit/issues/1263), [#1264](https://github.com/scikit-hep/iminuit/issues/1264)).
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
