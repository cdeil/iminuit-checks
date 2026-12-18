# Open pull requests and issues

State of 2026-12-18, 16:15 CET, against `develop` at [`205f032`](https://github.com/scikit-hep/iminuit/commit/205f032e281e78df3ca6d7419de173d6b44fc429).

How this was checked: in the night before, `develop` at `6df89bf` passed 828 tests (macOS, Python 3.14) and had no ruff or mypy errors. The pull
requests open then were merged into scratch copies of it, alone and all together (881 passing tests), and all changes by contributors were read.
Of the three new pull requests from the morning of 2026-12-18, [#1273](https://github.com/scikit-hep/iminuit/pull/1273) and [#1274](https://github.com/scikit-hep/iminuit/pull/1274) were tested against `develop` at `7175ac9`; the draft [#1272](https://github.com/scikit-hep/iminuit/pull/1272) was not.

## Pull requests: 31 open

Merged on 2026-12-17 and in the night after: [#1240](https://github.com/scikit-hep/iminuit/pull/1240), [#1268](https://github.com/scikit-hep/iminuit/pull/1268), [#1215](https://github.com/scikit-hep/iminuit/pull/1215), [#1254](https://github.com/scikit-hep/iminuit/pull/1254), [#1265](https://github.com/scikit-hep/iminuit/pull/1265), [#1259](https://github.com/scikit-hep/iminuit/pull/1259), [#1258](https://github.com/scikit-hep/iminuit/pull/1258), [#1223](https://github.com/scikit-hep/iminuit/pull/1223), [#1262](https://github.com/scikit-hep/iminuit/pull/1262), [#1263](https://github.com/scikit-hep/iminuit/pull/1263), [#1266](https://github.com/scikit-hep/iminuit/pull/1266), [#1270](https://github.com/scikit-hep/iminuit/pull/1270), [#1269](https://github.com/scikit-hep/iminuit/pull/1269), [#1264](https://github.com/scikit-hep/iminuit/pull/1264), [#1271](https://github.com/scikit-hep/iminuit/pull/1271), [#1239](https://github.com/scikit-hep/iminuit/pull/1239), [#1231](https://github.com/scikit-hep/iminuit/pull/1231). That is 17.
Merged on 2026-12-18: [#1224](https://github.com/scikit-hep/iminuit/pull/1224), [#1232](https://github.com/scikit-hep/iminuit/pull/1232) and [#1247](https://github.com/scikit-hep/iminuit/pull/1247) after the one-day wait, and [#1175](https://github.com/scikit-hep/iminuit/pull/1175) (no sorting before the sum in `UnbinnedNLL`, [large fits 5 to 6 times faster](benchmarks.md#unbinned-fits-became-slower), details in [summation.md](summation.md)) by another maintainer. That is 21 since 2026-12-17.

### From contributors

| PR | Lines | What it does | State | Next step |
|---|---|---|---|---|
| [#1242](https://github.com/scikit-hep/iminuit/pull/1242) | +54 −3 | Pulls and `ndata` of masked 2D histograms | CI green, no review yet. Checked here: boolean masks in 2D and 3D fail in 12 of 12 cases on `develop` and in none with it. On `205f032`: 880 tests pass with it, 3 of its tests fail without. Approved on 2026-12-18 | Merge from the afternoon of 2026-12-19, if no other maintainer objects |
| [#1260](https://github.com/scikit-hep/iminuit/pull/1260) (draft) | +54 −0 | Warns when a start value close to a limit is moved | On hold. The cause is in Minuit2, see [below](#the-moved-start-value-1106-and-1260). Its author agrees and offers three ways: keep the warning until iminuit ships a fixed Minuit2, close it, or help with the fix | Keep as a draft until [root-project/root#24707](https://github.com/root-project/root/pull/24707) is decided; then reduce it to starts of `migrad` and `simplex` next to a limit, or merge it as a stopgap if the review there takes long |
| [#1272](https://github.com/scikit-hep/iminuit/pull/1272) (draft) | +115 −0 | Cost functions with keyword-only parameters or `**kwargs` ([#981](https://github.com/scikit-hep/iminuit/issues/981)) | New on 2026-12-18. 881 tests pass with it, coverage drops by 0.07 %. Checked here: the adapter hides the attributes of a cost object (`ndata`, `grad`, `visualize`), so `ndof` becomes NaN for such an object. These findings were posted on 2026-12-18, with the design question to the maintainer who asked for the feature | Wait for the answers |
| [#1273](https://github.com/scikit-hep/iminuit/pull/1273) | +35 −11 | "2.30" compares equal to "2.30.0" (item 29), and a rejected `mask` keeps the previous one (item 32) | New on 2026-12-18, CI green. Checked here: 880 tests pass merged into `develop`, and 6 of its tests fail without the change. Invalid masks of four kinds on five cost functions all keep the previous mask and value. Approved on 2026-12-18 | Merge from the afternoon of 2026-12-19, if no other maintainer objects |
| [#1274](https://github.com/scikit-hep/iminuit/pull/1274) | +17 −6 | LaTeX output keeps the sign of minus infinity (item 30), no warning from the log spacing check for one point (item 34) | New on 2026-12-18, CI green. Checked here: 880 tests pass merged into `develop`, and 2 of its tests fail without the change. The sign is kept in 12 combinations of infinite values and errors; an empty array no longer raises. Approved on 2026-12-18 | Same |
| [#1216](https://github.com/scikit-hep/iminuit/pull/1216) | +65 −0 | Lazy imports | On hold: PySide6 breaks with the lazy imports of Python 3.15 | Wait for PySide6 |
| [#1198](https://github.com/scikit-hep/iminuit/pull/1198) (draft) | +19 −24 | First slider move in the notebook widget | On hold by its author. Conflict in `ipywidget.py` | Wait |
| [#1126](https://github.com/scikit-hep/iminuit/pull/1126) | +582 −26 | Custom integrators for PDFs | Conflict in `cost.py`. No answer since 2026-06-15. On 2026-12-18 a maintainer wrote that the feature is wanted, but not in this form. The maintainers were then asked in the pull request how to handle it and [#1115](https://github.com/scikit-hep/iminuit/issues/1115) | Wait for the answer |

### From this review

| PR | Lines | What it does | State | Next step |
|---|---|---|---|---|
| [#1261](https://github.com/scikit-hep/iminuit/pull/1261) | +15 −33 | Python 3.11 or newer | One maintainer agrees, another slightly prefers it after the release | Merge right after the release |
| [#1275](https://github.com/scikit-hep/iminuit/pull/1275) | +25 −4 | Qt widget: a changed limit applies before the fit that it triggers (item 46) | Opened on 2026-12-18, CI green | Needs an approval from another maintainer |
| [#1276](https://github.com/scikit-hep/iminuit/pull/1276) | +10 −2 | Masked unbinned data keeps the memory layout of the input. Before, C-ordered 2D data reached the model in Fortran order | Opened on 2026-12-18, CI running | Same |
| [#1277](https://github.com/scikit-hep/iminuit/pull/1277) | +9 −1 | Gradient of `ExtendedUnbinnedNLL` when the mask leaves no events. Before: (0, 0) instead of (2, 0) in a two-parameter example | Opened on 2026-12-18, CI green | Same |
| [#1278](https://github.com/scikit-hep/iminuit/pull/1278) | +10 −13 | Tests: no directory race in `test_draw.py`, patched modules are restored (item 55) | Opened on 2026-12-18, CI green | Same |
| [#1279](https://github.com/scikit-hep/iminuit/pull/1279) | +10 −8 | Docstring: `migrad` searches locally, and how `iterate` and `use_simplex` work. Closes [#639](https://github.com/scikit-hep/iminuit/issues/639) | Opened on 2026-12-18, CI green | Same |
| [#1280](https://github.com/scikit-hep/iminuit/pull/1280) | +79 −6 | `hesse()` warns when it makes a valid minimum invalid. Closes [#746](https://github.com/scikit-hep/iminuit/issues/746) | Opened on 2026-12-18, CI green | Needs an approval from another maintainer |
| [#1281](https://github.com/scikit-hep/iminuit/pull/1281) | +16 −8 | Repairs four tests that could not fail (item 53) | Opened on 2026-12-18 | Same |
| [#1282](https://github.com/scikit-hep/iminuit/pull/1282) | +6 −1 | Test counts only the gradient calls made by MINOS | Opened on 2026-12-18 | Same |
| [#1283](https://github.com/scikit-hep/iminuit/pull/1283) | +41 | FAQ: an own integration rule for a binned fit, as an answer to [#1115](https://github.com/scikit-hep/iminuit/issues/1115) without new code | Opened on 2026-12-18 | Same |
| [#1284](https://github.com/scikit-hep/iminuit/pull/1284) | +18 −1 | `m.limits = None` removes all limits (item 25) | Opened on 2026-12-18, CI green | Needs an approval from another maintainer |
| [#1285](https://github.com/scikit-hep/iminuit/pull/1285) | +16 −1 | A rejected error is replaced as for a new `Minuit` object (item 26) | Opened on 2026-12-18 | Same |
| [#1286](https://github.com/scikit-hep/iminuit/pull/1286) | +15 | `**kwargs` in a docstring signature is no parameter (item 27) | Opened on 2026-12-18. The docs build failed because a notebook kernel did not start (port in use), unrelated to the change | Rerun the docs job, then same |
| [#1287](https://github.com/scikit-hep/iminuit/pull/1287) | +23 −3 | Parameter names are escaped in HTML (item 35) | Opened on 2026-12-18, CI green | Same |
| [#1288](https://github.com/scikit-hep/iminuit/pull/1288) | +22 | Four cost functions lose their instance `__dict__` (item 78) | Opened on 2026-12-18, CI green. A [check of 245 repositories](slots-downstream.md) shows that it breaks scripts in 2 of the 171 that use these classes; all affected lines are the same misspelt attribute, and no library or package is affected | Proposed to merge as it is. Needs an approval from another maintainer |
| [#1289](https://github.com/scikit-hep/iminuit/pull/1289) | +32 −2 | `hesse()` computes the EDM goal from the current `tol` and `errordef` (item 19) | Opened on 2026-12-18 | Needs an approval from another maintainer |
| [#1290](https://github.com/scikit-hep/iminuit/pull/1290) | +17 −1 | Without limits, the widget step is 1 % of the value (item 45, first half) | Opened on 2026-12-18, CI green | Same |
| [#1291](https://github.com/scikit-hep/iminuit/pull/1291) | +25 −3 | Pickling a `FunctionMinimum` keeps `g2` (item 23) | Opened on 2026-12-18, CI green | Same |
| [#1292](https://github.com/scikit-hep/iminuit/pull/1292) | +108 −125 | The module hiding helper leaves the package and becomes a pytest fixture, which also fixes the dependence on the test order (item 54). Background: [module-hiding.md](module-hiding.md) | Opened on 2026-12-18 | Needs an approval from another maintainer |
| [#1293](https://github.com/scikit-hep/iminuit/pull/1293) | +14 −3 | `pdg_format` rounds the error once (item 31). The old output has a wrong last digit for 3.0 % of 200 000 random errors | Opened on 2026-12-18 | Needs an approval from another maintainer |
| [#1294](https://github.com/scikit-hep/iminuit/pull/1294) | +7 −3 | `nox` starts without network (item 59) | Opened on 2026-12-18 | Same |
| [#1295](https://github.com/scikit-hep/iminuit/pull/1295) | +7 −7 | The coverage settings move into `pyproject.toml` | Opened on 2026-12-18. Runs the full wheel build | Same |
| [#1267](https://github.com/scikit-hep/iminuit/pull/1267) | +24 −1 | VS Code and clangd find the pybind11 headers | Review question: is there a less hacky way? Two macOS wheel jobs did not finish (a download timeout while installing uv, and a cancelled job), so CI needs a rerun | A simpler variant is prepared: no CMake code, the documented way of scikit-build-core (build without isolation into `build/`), one command in the contributor guide. clangd then reports no errors in all C++ files |

### The moved start value: [#1106](https://github.com/scikit-hep/iminuit/issues/1106) and [#1260](https://github.com/scikit-hep/iminuit/pull/1260)

Minuit2 maps every value that is closer than 1.5·10⁻⁸ of the range to a two-sided limit onto one point, 9.5·10⁻⁷ of the range inside.
For the start of a minimizer this helps: without it `migrad` accepts a wrong minimum about twice as often (4.1–5.5 % instead of 2.4–2.8 % of 3000 random fits that start there).
For everything else it is a bug: `hesse()` alone evaluates the function at 954 instead of 1.5 in the example of the issue, and `scipy()` reports a minimum at 0.00095 instead of 6·10⁻⁸.

A fix for Minuit2 was submitted on 2026-12-18 as [root-project/root#24707](https://github.com/root-project/root/pull/24707): the transformation keeps small distances to the limits, and only the minimizers move their start.
With it `hesse()` stays at 1.5, the minimizers start where they started before, the 14 standalone tests and 14 unit tests of Minuit2 pass on macOS and Linux, and iminuit passes its 828 tests.
A value exactly on a limit is still evaluated slightly inside.
An independent review of the fix found a regression for a start exactly on a limit; it is fixed and covered by a test.

**The tests of ROOT fail with it (2026-12-18).** The full test suite had not been run before the pull request. Two RooFit
tests fail on all platforms: one expects a parameter to come back bit for bit after a fit on empty data and gets
2.0000000000000004 for 2, the other compares two ways of minimizing to 10⁻¹⁰ and now sees 10⁻⁹. Both come from the new
formulas, which round differently in the outer half of the range, not only next to the limits. One of the new tests also
fails on Intel macOS for very large internal values. The fix has to keep the old formulas bit for bit everywhere except
in the narrow band next to a limit. The evaluation, with a prototype of that narrow fix, is in [minuit2-limits.md](minuit2-limits.md).

### Prepared and tested, not submitted

Local branches, each merged into `develop` at `6df89bf` and tested there (macOS, Python 3.14). The first two and the branches named in the batch below were tested again on `205f032`, where `develop` alone passes 877 tests. "Fails without" is the number of
tests that fail when the tests of the branch run without its change. Except for the first two, they were written on 2026-12-14 and have not been read line by line again.

| Branch | Lines | What it does | Fails without | Passes with | Note |
|---|---|---|---|---|---|
| `qt-limits-before-fit` | +25 −4 | Qt widget: a changed limit applies before the fit that it triggers (item 46). Before, the fit used the old limit and the widget showed another value than `Minuit` held | 2 | 830 | Submitted as [#1275](https://github.com/scikit-hep/iminuit/pull/1275) |
| `test-isolation` | +10 −13 | Tests: `mkdir(exist_ok=True)` for `tests/fig`, and `monkeypatch` in `test_progressbar_html` (item 55) | | 828 | Tests only. Running `test_draw.py` alone with 3 workers on a fresh checkout failed in 10 of 30 runs before and in 0 of 30 after. Submitted as [#1278](https://github.com/scikit-hep/iminuit/pull/1278) |
| `pdg-latex-preserve-sign` | +6 −3 | LaTeX output keeps the sign of minus infinity ([#1192](https://github.com/scikit-hep/iminuit/issues/1192) item 30) | 1 | 828 | Not needed any more: [#1274](https://github.com/scikit-hep/iminuit/pull/1274) does it |
| `transactional-cost-mask` | +27 −3 | A failed `mask` assignment keeps the old mask (item 32) | 2 | 830 | Not needed any more: [#1273](https://github.com/scikit-hep/iminuit/pull/1273) does it |
| `warn-hesse-invalid-minimum` | +77 −5 | `hesse()` warns when it makes a valid minimum invalid ([#746](https://github.com/scikit-hep/iminuit/issues/746)) | 1 | 833 | |
| `unbinned-mask-layout` | +10 −2 | Masked multidimensional data stays C-contiguous. With [#1224](https://github.com/scikit-hep/iminuit/pull/1224) alone, `data[..., mask]` turns C-ordered data into Fortran order, while Fortran-ordered data needs no conversion | 20 | 877 | Submitted as [#1276](https://github.com/scikit-hep/iminuit/pull/1276) |
| `extended-unbinned-empty-gradient` | +9 −1 | Gradient of `ExtendedUnbinnedNLL` when the mask leaves no events (division by zero today) | 4 | 877 | Submitted as [#1277](https://github.com/scikit-hep/iminuit/pull/1277) |
| `asy-zero-prediction` | +25 −1 | `Template(method="asy")`: keeps bins where the model predicts exactly zero with zero variance, which are dropped today | 3 | 831 | Follow-up to [#1231](https://github.com/scikit-hep/iminuit/pull/1231). Alternative to the next one, a design question |
| `asy-parametric-zero-mean` | +49 −1 | Same case: returns infinity for a positive count in such a bin when the model has no template arrays | 3 | 833 | Alternative to the previous one |
| `docs-migrad-local-retries` | +10 −8 | Docstring: `migrad` searches locally ([#639](https://github.com/scikit-hep/iminuit/issues/639)) | | 828 | Submitted as [#1279](https://github.com/scikit-hep/iminuit/pull/1279) |
| `docs-hesse-validity` | +7 | Docstring: `hesse()` can change the validity | | 828 | Docs only, goes with the warning |
| `docs-wide-parameter-limits` | +13 | FAQ: effect of very wide limits | | 828 | Docs only. Revise after the Minuit2 fix |
| `docs-custom-bin-integration` | +41 | FAQ: own integration over bins | | 828 | Docs only |
| `audit-cost-tests` | +17 −9 | Tests that could not fail (item 53) | | 828 | Tests only |
| `minos-gradient-delta` | +6 −1 | Checks the gradient calls in MINOS | | 877 | Tests only. Rebased on `205f032` |

Four older branches need a rebase before they can be judged (`partial-signature`, `covariance-cast-check`, `validate-covariance-cast`, `observe-python-g2-callback`).

**Submitted on 2026-12-18:** `warn-hesse-invalid-minimum` as [#1280](https://github.com/scikit-hep/iminuit/pull/1280), `audit-cost-tests` as [#1281](https://github.com/scikit-hep/iminuit/pull/1281), `minos-gradient-delta` as [#1282](https://github.com/scikit-hep/iminuit/pull/1282) and `docs-custom-bin-integration` as [#1283](https://github.com/scikit-hep/iminuit/pull/1283).

**Nine more fixes for [#1192](https://github.com/scikit-hep/iminuit/issues/1192), prepared on 2026-12-18.** One branch per fix, each with a test that fails without it. Eight of them were submitted on 2026-12-18 as [#1284](https://github.com/scikit-hep/iminuit/pull/1284) to [#1291](https://github.com/scikit-hep/iminuit/pull/1291). `hide-modules-restore` was held back and replaced by [#1292](https://github.com/scikit-hep/iminuit/pull/1292): the helper leaves the package and becomes a pytest fixture, see [module-hiding.md](module-hiding.md).

| Item | Branch | Lines | What it fixes |
|---|---|---|---|
| 19 | `hesse-edm-goal` | +32 −2 | `hesse()` computes the EDM goal from the current `tol` and `errordef` |
| 23 | `pickle-fmin-g2` | +25 −3 | Pickling a `FunctionMinimum` keeps `g2` (C++) |
| 25 | `limits-none` | +18 −1 | `m.limits = None` removes all limits |
| 26 | `error-heuristic-value` | +16 −1 | A rejected error is replaced as for a new `Minuit` object |
| 27 | `docstring-var-keyword` | +15 | `**kwargs` in a docstring signature is no parameter |
| 35 | `html-escape-names` | +23 −3 | Parameter names are escaped in HTML |
| 45, first half | `widget-step-from-value` | +17 −1 | Without limits, the widget step is 1 % of the value |
| 54 | `hide-modules-restore` | +29 | `hide_modules` restores the reloaded module, so the tests no longer depend on their order |
| 78 | `masked-cost-slots` | +22 | Four cost functions lose their instance `__dict__` |

All nine merge without conflict together with the open pull requests [#1242](https://github.com/scikit-hep/iminuit/pull/1242) and [#1273](https://github.com/scikit-hep/iminuit/pull/1273) to [#1279](https://github.com/scikit-hep/iminuit/pull/1279) and the four branches above; that combination passes 915 tests and ruff.

**Submitted on 2026-12-18 as well:** `pdg-rounding-thresholds` as [#1293](https://github.com/scikit-hep/iminuit/pull/1293), `nox-offline` as [#1294](https://github.com/scikit-hep/iminuit/pull/1294) and `coverage-config-pyproject` as [#1295](https://github.com/scikit-hep/iminuit/pull/1295).

### Asserts: later, in their own pull requests

Asserts in the library are handled separately and later. Details are in [ideas](ideas.md#3-no-assert-in-library-code).

## Issues: 15 open

| Issue | Opened | Topic | Assessment | Next step |
|---|---|---|---|---|
| [#1296](https://github.com/scikit-hep/iminuit/issues/1296) | 2026-12-18 | Licence header in `pdg_format.py` and its test file | Two files carry a BSD 2-Clause text from 2020, all others fall under the MIT licence of the repository | Wait for the answer of the copyright holder |
| [#1257](https://github.com/scikit-hep/iminuit/issues/1257) | 2026-12-15 | Release planning | Active. Open point: a change of `pyproject.toml` starts the full wheel build with more than 50 jobs | [#1175](https://github.com/scikit-hep/iminuit/issues/1175) is merged. Left before the release: the approved pull requests, then one pull request that raises the version and fills the changelog (47 commits since 2.33.0). Plan: keep merging and fixing for a few days, release around Monday, 2026-12-21 |
| [#1243](https://github.com/scikit-hep/iminuit/issues/1243) | 2026-12-06 | Analytic gradient for `cost.Template` | Good proposal with derivation and numbers (up to 5 times fewer calls). `Template` is the only cost function without a gradient | Invite a pull request |
| [#1192](https://github.com/scikit-hep/iminuit/issues/1192) | 2026-09-08 | Review with 91 items | Still useful. All items are checked again now, see [below](#status-of-the-review-in-1192) | Update the checkboxes, work through the small ones |
| [#1115](https://github.com/scikit-hep/iminuit/issues/1115) | 2025-10-30 | Custom integrator | A maintainer wants the feature, but not as in [#1126](https://github.com/scikit-hep/iminuit/issues/1126). The branch `docs-custom-bin-integration` shows in the FAQ how to do it today with an own `scaled_cdf` | Wait for the maintainers' answer in the pull request |
| [#1106](https://github.com/scikit-hep/iminuit/issues/1106) | 2025-08-26 | Huge limits move the start value | Confirmed. Comes from the variable transformation in Minuit2. A user wrote that the value should never move | Fix in Minuit2 is [submitted](#the-moved-start-value-1106-and-1260): [root-project/root#24707](https://github.com/root-project/root/pull/24707). It reaches iminuit with the next update of the bundled Minuit2 |
| [#982](https://github.com/scikit-hep/iminuit/issues/982) | 2024-04-05 | Arrays of different sizes as arguments | Still not possible. The discussion ended with "not a good fit" | Close, with a short FAQ example on packing parameters into one array |
| [#981](https://github.com/scikit-hep/iminuit/issues/981) | 2024-04-02 | Keyword-only cost functions | Still fails: `def cost(*, a, b)` gives "a is not one of the parameters []" | The draft [#1272](https://github.com/scikit-hep/iminuit/pull/1272) implements it |
| [#746](https://github.com/scikit-hep/iminuit/issues/746) | 2022-04-05 | `hesse()` can make a valid minimum invalid | Still happens, but only with strategy 0: 23 of 1497 random fits, and none of 1499 with the default strategy | [#1280](https://github.com/scikit-hep/iminuit/pull/1280) adds the warning and closes it |
| [#718](https://github.com/scikit-hep/iminuit/issues/718) | 2022-03-03 | Parallel computation | Documented on the benchmark page; works with numba | Add the [note on threads](benchmarks.md#parallel-fits), then close |
| [#695](https://github.com/scikit-hep/iminuit/issues/695) | 2021-10-25 | Tutorial on MCMC | No activity since 2021 | Close unless somebody wants to write it |
| [#661](https://github.com/scikit-hep/iminuit/issues/661) | 2021-06-04 | Global Bayesian optimization | Asked again on 2026-12-18. First answer: no features that no user asked for | Close if nobody objects |
| [#660](https://github.com/scikit-hep/iminuit/issues/660) | 2021-06-04 | nlopt | Same as [#661](https://github.com/scikit-hep/iminuit/issues/661). An interface to register minimizers was suggested as the alternative | Close if nobody objects |
| [#639](https://github.com/scikit-hep/iminuit/issues/639) | 2021-04-09 | Document local and global minima | Still missing: the word "global" appears nowhere in the docs | [#1279](https://github.com/scikit-hep/iminuit/pull/1279) closes it |
| [#309](https://github.com/scikit-hep/iminuit/issues/309) | 2018-09-11 | JOSS paper | No activity since 2021 | Decide: write it or close |

Closed on 2026-12-18 with an answer: [#1142](https://github.com/scikit-hep/iminuit/issues/1142) (link to the new FAQ entry) and [#1041](https://github.com/scikit-hep/iminuit/issues/1041). [#1250](https://github.com/scikit-hep/iminuit/issues/1250) was closed on 2026-12-17.
With the suggestions above, 9 more issues could be closed soon: [#1106](https://github.com/scikit-hep/iminuit/issues/1106), [#982](https://github.com/scikit-hep/iminuit/issues/982), [#981](https://github.com/scikit-hep/iminuit/issues/981), [#746](https://github.com/scikit-hep/iminuit/issues/746), [#718](https://github.com/scikit-hep/iminuit/issues/718), [#661](https://github.com/scikit-hep/iminuit/issues/661), [#660](https://github.com/scikit-hep/iminuit/issues/660), [#695](https://github.com/scikit-hep/iminuit/issues/695) and [#639](https://github.com/scikit-hep/iminuit/issues/639).

## Status of the review in [#1192](https://github.com/scikit-hep/iminuit/issues/1192)

Checked again on `develop`. The last 19 items were checked on 2026-12-18.

**Where the 91 items stand on 2026-12-18, 16:15 CET:** 39 are marked as done in the issue. Of the other 52, 8 are done
since, 18 are covered by 16 open pull requests, 7 are partly done and 19 are not started.

The 19 that are not started:

| Kind | Items | Note |
|---|---|---|
| Wrong behaviour, small | 28, 37, 40 | A deprecated keyword silently wins over the new one; `minimize(jac="2-point")` and `minos()` with all parameters fixed end in a bare `AssertionError`. Checked again on `205f032` |
| Wrong behaviour, widgets | 47, 48, second half of 45 | Same lines as the draft [#1198](https://github.com/scikit-hep/iminuit/pull/1198) |
| A decision | 81 | Remove the API deprecated in 2020–2023 |
| Performance | 71–74 | No wrong result; 74 would change results |
| Cleanup | 75–77, 79, 82–84, 90, 91 | No wrong result. A few lines each for 83, 84 and 91 |

So every item with wrong behaviour is merged or in an open pull request, except three small ones and the widget items.

- **Done:** 14 ([#1231](https://github.com/scikit-hep/iminuit/issues/1231)), 36 ([#1223](https://github.com/scikit-hep/iminuit/issues/1223)), 49–51 ([#1247](https://github.com/scikit-hep/iminuit/issues/1247)), 52 ([#1254](https://github.com/scikit-hep/iminuit/issues/1254)), 69 ([#1175](https://github.com/scikit-hep/iminuit/issues/1175)). Partly: 39 (static methods), 66 and 89 ([#1264](https://github.com/scikit-hep/iminuit/issues/1264)), 80 ([#1266](https://github.com/scikit-hep/iminuit/issues/1266)), 85 and 87 ([#1263](https://github.com/scikit-hep/iminuit/issues/1263), [#1264](https://github.com/scikit-hep/iminuit/issues/1264)), 86 (`super` and `yield from`).
- **Covered by open pull requests:** 29 and 32 ([#1273](https://github.com/scikit-hep/iminuit/issues/1273)), 30 and 34 ([#1274](https://github.com/scikit-hep/iminuit/issues/1274)), 19 ([#1289](https://github.com/scikit-hep/iminuit/issues/1289)), 23 ([#1291](https://github.com/scikit-hep/iminuit/issues/1291)), 25 ([#1284](https://github.com/scikit-hep/iminuit/issues/1284)), 26 ([#1285](https://github.com/scikit-hep/iminuit/issues/1285)), 27 ([#1286](https://github.com/scikit-hep/iminuit/issues/1286)), 31 ([#1293](https://github.com/scikit-hep/iminuit/issues/1293)), 35 ([#1287](https://github.com/scikit-hep/iminuit/issues/1287)), 45 first half ([#1290](https://github.com/scikit-hep/iminuit/issues/1290)), 46 ([#1275](https://github.com/scikit-hep/iminuit/issues/1275)), 53 ([#1281](https://github.com/scikit-hep/iminuit/issues/1281)), 54 ([#1292](https://github.com/scikit-hep/iminuit/issues/1292)), 55 ([#1278](https://github.com/scikit-hep/iminuit/issues/1278)), 59 ([#1294](https://github.com/scikit-hep/iminuit/issues/1294)), 78 ([#1288](https://github.com/scikit-hep/iminuit/issues/1288)), 88 ([#1261](https://github.com/scikit-hep/iminuit/issues/1261)).
- **No longer happen:** 33, and from 40 the name mismatch and the short mask.
- **Performance, duplication or tidiness, no wrong result:** 71–76, 79, 82–84, 86, 89–91. Worth a pull request only where it is a few lines: unused names in the tests (83), the typo "covage" in the noxfile (84), four dict comprehensions (86), `minversion` of pytest and the stale `.gitignore` (91).
- **Still happen:**

| Item | Problem | Size |
|---|---|---|
| 19 | `hesse()` keeps the old EDM goal after `tol` changes | branch `hesse-edm-goal` |
| 23 | Pickling a `FunctionMinimum` loses `g2` | branch `pickle-fmin-g2` |
| 25 | `m.limits = None` raises `TypeError` | branch `limits-none` |
| 26 | A rejected error of 0 is replaced without looking at the parameter value | branch `error-heuristic-value` |
| 27 | The docstring parser returns `**kwargs` as a parameter | branch `docstring-var-keyword` |
| 28 | A deprecated keyword silently overrides the new one | goes away with the [deprecated API](ideas.md#1-remove-old-api) |
| 29 | Version "2.30" counts as older than "2.30.0" | open pull request [#1273](https://github.com/scikit-hep/iminuit/pull/1273) |
| 30 | LaTeX output shows minus infinity without the sign | open pull request [#1274](https://github.com/scikit-hep/iminuit/pull/1274) |
| 31 | `pdg_format(1, 0.3549)` gives `1.0 ± 0.4`, not `1.00 ± 0.35`. The same double rounding gives a wrong last digit in 3 % of all cases | open pull request [#1293](https://github.com/scikit-hep/iminuit/pull/1293) |
| 32 | A failed `mask` assignment leaves the bad mask in place | open pull request [#1273](https://github.com/scikit-hep/iminuit/pull/1273) |
| 34 | Log spacing detection still warns for a single point | open pull request [#1274](https://github.com/scikit-hep/iminuit/pull/1274) |
| 35 | Parameter names are not escaped in HTML | branch `html-escape-names` |
| 37, 40 | Assertion errors that users can trigger, see [ideas](ideas.md#3-no-assert-in-library-code) | medium |
| 39 | `print_level` is per thread: set in the main thread, a worker thread reads 0 and prints nothing | docstring, or a design decision |
| 45 | The step of the interactive widgets ignores the value | branch `widget-step-from-value`. The rounded min/max boxes of the notebook widget are left for after [#1198](https://github.com/scikit-hep/iminuit/pull/1198) |
| 46 | Qt widget: changing the minimum or maximum fits before the limits are updated. The fit saw the old limits, and the value shown differs from the one in `Minuit` | small (about 12 lines and a test) |
| 47 | Qt widget never closes its figure (5 widgets leave 5 figures). The notebook widget never clears the axes on backends other than inline | small. Overlaps [#1198](https://github.com/scikit-hep/iminuit/pull/1198) |
| 48 | Warnings during a redraw escape and repeat on every redraw | small. Overlaps [#1198](https://github.com/scikit-hep/iminuit/pull/1198) |
| 53 | One test compares without `assert`, another tests the wrong class | small |
| 54 | `test_without_numba.py` right before `test_LeastSquares_pickle` breaks the second test | branch `hide-modules-restore` |
| 55 | Tests: `mkdir` without `exist_ok` fails in 5 of 40 parallel runs of `test_draw.py`; a monkeypatch is not restored; the backend is set at import | small, tests only |
| 59 | `nox` needs the network to start | open pull request [#1294](https://github.com/scikit-hep/iminuit/pull/1294) |
| 78 | Cost functions have a `__dict__` although they define `__slots__` | branch `masked-cost-slots` |
