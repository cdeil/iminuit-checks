"""Show three problems in iminuit 2.33 that are described in ideas.md."""

from __future__ import annotations

import warnings
from typing import Annotated

import numpy as np
from iminuit import Minuit, describe
from iminuit.typing import Gt

warnings.simplefilter("ignore")

print("1. hesse() ignores Minuit.precision")
rng = np.random.default_rng(1)
x = np.linspace(0, 1, 100, dtype=np.float32)
y = (1 + 2 * x + rng.normal(0, 0.1, 100)).astype(np.float32)


def cost(a, b, dtype):
    r = (y.astype(dtype) - dtype(a) - dtype(b) * x.astype(dtype)) / dtype(0.1)
    return float(np.sum(r * r, dtype=dtype))


best = Minuit(lambda a, b: cost(a, b, np.float64), a=1, b=2).migrad()
best.hesse()
print("   correct errors:              ", np.round(best.errors, 4))
for precision in (None, 1e-6):
    m = Minuit(lambda a, b: cost(a, b, np.float32), *best.values, name=("a", "b"))
    m.precision = precision
    m.hesse()
    print(
        f"   float32, precision={precision!s:6}:   ",
        np.round(m.errors, 4),
        "valid:",
        m.valid,
    )

print("2. contours for 8 sigma and more")
m = Minuit(lambda x, y: x**2 + y**2, x=0, y=0)
m.errordef = 1
m.migrad()
for cl in (7, 8, 9):
    try:
        size = np.ptp(m.mncontour("x", "y", cl=cl, size=20), axis=0) / 2
        print(f"   cl={cl}: half size", np.round(size, 4))
    except ValueError:
        print(f"   cl={cl}: no contour found")

print("3. limits in annotations given as strings")
Positive = Annotated[float, Gt(0)]


def model(x, a: Positive, b: Annotated[float, Gt(0)]): ...


print("  ", describe(model, annotations=True), "(a and b should be the same)")
