# Would four cost functions without an instance `__dict__` break users?

Background: [#1288](https://github.com/scikit-hep/iminuit/pull/1288) adds the missing `__slots__` to
`MaskedCostWithPulls` (item 78 of [#1192](https://github.com/scikit-hep/iminuit/issues/1192)). After it,
`LeastSquares`, `BinnedNLL`, `ExtendedBinnedNLL` and `Template` have no instance `__dict__` any more.
Checked on 2026-12-18. Script: [checks/downstream/analyse.py](checks/downstream/analyse.py).

## In short

- **Yes, it breaks some users.** Of 171 public repositories that create one of these four objects, 2 set an attribute
  that does not exist. Today that line does nothing. With the change it raises `AttributeError` and the script stops.
- **No large library is affected.** Gammapy, pyhf, zfit, hist, threeML, flavio, ctapipe, cabinetry, PISA, pyerrors and
  tensorwaves do not create any iminuit cost function. They use `Minuit` with their own likelihoods.
- **The change brings users nothing.** It saves one dictionary per cost function. No result changes and nothing gets faster.
- **Suggestion:** do not merge #1288 and leave item 78 as it is.

## What changes

Run with `develop` and with #1288 on an `ExtendedBinnedNLL` object `c`:

| Statement | `develop` | With #1288 |
|---|---|---|
| `c.errdef = Minuit.LIKELIHOOD` (a misspelt `errordef`) | Works, no effect | `AttributeError` |
| `c.label = "signal region"` (any new attribute) | Works | `AttributeError` |
| `weakref.ref(c)` | Works | `TypeError` |
| `vars(c)` | Works | `TypeError` |
| `c.mask = ...` and the other documented properties | Works | Works |
| A subclass without `__slots__`, any new attribute | Works | Works |

`UnbinnedNLL` and `ExtendedUnbinnedNLL` already behave like the right column today.

## How it was checked

1. GitHub code search for four phrases (`from iminuit.cost import`, `iminuit.cost`, `from iminuit import cost`,
   `from iminuit import Minuit, cost`) in Python files: 237 repositories. Fourteen known large users of iminuit were
   added by hand and searched for `iminuit`.
2. All 1165 matching files of 245 repositories were downloaded and parsed with Python's `ast` module; 12 could not be parsed.
3. The script follows every variable that is assigned one of the cost functions, and reports an assignment to an
   attribute that the object cannot store after the change, `setattr`, `vars`, `__dict__` and weak references.
4. Every report was read by hand.

Limits: this is static and by variable name, not by scope. It sees default branches and plain Python files, no
notebooks and no private code. GitHub reports about 850 matching files for each of the two main phrases; all result pages were read.

## Result

| | |
|---|---|
| Repositories that create one of the four objects | 171 |
| Calls found | `LeastSquares` 612, `ExtendedBinnedNLL` 111, `BinnedNLL` 18, `Template` 3 |
| Attribute assignments on these objects | 92, of which 55 are `mask` or `loss`, which keep working |
| Reports | 37 in 3 repositories |
| False report | 1: a plain function that happens to be called `cost` |
| Real breakage | 36 lines in 14 files of 2 repositories |
| Subclasses of the four | 3, none with `__slots__`, so they keep their `__dict__` |

The two affected repositories hold the same analysis code, [ku-cms/LeptonStudies](https://github.com/ku-cms/LeptonStudies)
and a personal copy of it:

```python
c_pass = cost.ExtendedBinnedNLL(values_pass, edges_pass, model_pass)
c_pass.errdef = Minuit.LIKELIHOOD
```

`errdef` is a misspelling of `errordef`. The line has no effect, and the fit is right anyway, because
`ExtendedBinnedNLL` already has the right `errordef` built in. With #1288 the line raises an error.

The most starred repository that uses these classes is [legend-exp/pygama](https://github.com/legend-exp/pygama)
with 17 calls. It sets no extra attributes and is not affected.

## Options

| Option | Effect |
|---|---|
| Close #1288, leave item 78 | Nothing breaks. Four classes keep a `__dict__` that their `__slots__` suggest they should not have |
| Merge #1288 | Consistent with `UnbinnedNLL`. Breaks scripts that set an unknown attribute, here 2 of 171 repositories, and all code that takes weak references to these objects |
| Merge it in a major release only | Same breakage, announced |

The first option is the suggestion: the gain is tidiness only.
