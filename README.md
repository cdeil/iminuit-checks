# iminuit checks

Review of [iminuit](https://github.com/scikit-hep/iminuit) in December 2026: what is open, what can be cleaned up, and new measurements.
These are working notes, not an official document of the project. Nothing in here has been submitted yet unless it links to a pull request.

| Document | Content |
|---|---|
| [overview.md](overview.md) | Every open pull request and issue: date, assessment, next step |
| [ideas.md](ideas.md) | Problems found, workarounds that can go, missing tests, developer setup, type checking, CI. Starts with a plan of 30 small pull requests |
| [maintainer-intro.md](maintainer-intro.md) | iminuit in five minutes: architecture, build, CI, release |
| [benchmarks.md](benchmarks.md) | The numbers of the benchmark page, measured again |
| [checks/](checks), [data/](data) | Scripts and timings behind the statements |

## In short

- **17 of 22 open pull requests are ready.** Start with [#1215](https://github.com/scikit-hep/iminuit/pull/1215); it makes every CI run and every clone faster. Suggested order: [overview](overview.md#ready-in-this-order).
- **Finish [#1175](https://github.com/scikit-hep/iminuit/pull/1175) before the release.** `UnbinnedNLL` fits with many points are 5–6 times slower than in 2022, and this pull request fixes it.
- **12 of 17 issues can be closed soon**, most by merging something or with a short answer.
- **The release is already automatic.** It starts when `main` is moved forward to `develop`; there is no button and no manual tag.
- **The core is well tested**: of the mistakes put in on purpose, the tests noticed 79 % in Python and 85 % in C++. Plots, widgets, threads and the published wheels are the weak spots.

## Decisions needed

1. Custom integrators: continue with [#1126](https://github.com/scikit-hep/iminuit/pull/1126) or close it together with [#1115](https://github.com/scikit-hep/iminuit/issues/1115)?
2. May the [old API](ideas.md#1-remove-old-api), deprecated since 2020–2023, be removed?
3. [iOS](ideas.md#why-is-there-an-ios-build): test it, reduce it or drop it?
4. [Pyrefly or ty](ideas.md#type-checking) instead of mypy?
5. Close the old feature requests that nobody works on ([#309](https://github.com/scikit-hep/iminuit/issues/309), [#660](https://github.com/scikit-hep/iminuit/issues/660), [#661](https://github.com/scikit-hep/iminuit/issues/661), [#695](https://github.com/scikit-hep/iminuit/issues/695))?

State: 2026-12-17, `develop` at [`3535e3e`](https://github.com/scikit-hep/iminuit/commit/3535e3e1273c7f00b92d8748f7a7923c01253a64). The review was done with the help of AI (Claude Code).
