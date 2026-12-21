---
title: "The Mandelbrot Set: Why a Discrete Escape Count Times the Square Root of a Distance Tends to Exactly π, Why No Circle Appears Anywhere in the Iteration, and What Golden Pi Changes"
date: 2026-12-21
description: "Iterate z ↦ z² + c starting at zero and count the steps until the orbit escapes past 2. For c = 1/4 + ε the escape count N satisfies N·√ε → π as ε → 0, a limit computed by pure arithmetic with no circle, radius, or angle in sight. This article verifies the limit, explains the parabolic cusp that forces the square-root slowdown, and asks what Golden Pi 4/√φ changes."
---

!!! note "AI-handled content"
    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Take the simplest iteration in all of dynamical systems: square a number and add a constant. Starting from zero,

$$z_{n+1} = z_n^{2} + c, \qquad z_0 = 0.$$

For some values of $c$ the orbit $z_0, z_1, z_2, \dots$ stays bounded forever; for others it runs off to infinity. The set of $c$ for which the orbit *stays* bounded is the **Mandelbrot set** — the famous, endlessly intricate shape whose boundary is a fractal coastline. There is no circle in the construction. There is no radius, no diameter, no angle, no trig function, and no "turn." It is nothing but repeated squaring and adding. Yet hidden inside this bare arithmetic is an exact appearance of $\pi$, the circle constant itself, emerging from a *count* rather than from any geometry. The value is **computed**, never measured: it is the limit of a counting process, and no tape, curve, or physical circle is anywhere in the argument.

## The cusp, and the count that matters

The Mandelbrot set sits in the complex plane, but the discovery we are after lives entirely on the real axis. The set touches the real line in two places: the cardioid's main body runs from $c = -3/4$ to $c = 1/4$, and its **cusp** — the sharp point where the cardioid meets the real axis on the right — is exactly at

$$c = \frac14 = 0.25.$$

The point $c = 1/4$ itself belongs to the set: starting from $z_0 = 0$, the orbit climbs toward $1/2$ and never exceeds it, so it stays bounded. But move an infinitesimal distance to the right, to

$$c = \frac14 + \varepsilon, \qquad \varepsilon > 0,$$

and the orbit now *escapes*. The standard test is to run the iteration until $|z_n| > 2$, since once an orbit exceeds $2$ it is guaranteed to diverge to infinity. Call the number of iterations required the **escape time** $N(\varepsilon)$.

Here is the whole computation, in a few lines of code:

```python
def escape_time(c, maxit=10**9):
    z = 0.0
    for n in range(1, maxit + 1):
        z = z * z + c
        if z > 2.0:          # real orbit stays real for c real
            return n
    return None

# c = 1/4 + eps, eps tiny
for eps in [1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8]:
    N = escape_time(0.25 + eps)
    print(eps, N, N * eps ** 0.5)
```

There is no $\pi$ in that code. There is no mention of a circle. The only objects are a loop, a square, and an add. Now look at what it prints.

## David Boll's discovery: the count times $\sqrt\varepsilon$ tends to $\pi$

In 1991, David Boll noticed something that looks like a computational typo and turns out to be exact. Run the escape count for $c = 1/4 + \varepsilon$ with ever-smaller $\varepsilon$, and the *product* of the escape time with the square root of the distance from the cusp settles on a familiar number:

| $\varepsilon$ | Escape time $N$ | $N \sqrt{\varepsilon}$ |
|---|---|---|
| $10^{-3}$ | 97 | 3.0674 |
| $10^{-4}$ | 312 | 3.1200 |
| $10^{-5}$ | 991 | 3.1338 |
| $10^{-6}$ | 3140 | 3.1400 |
| $10^{-7}$ | 9933 | 3.1411 |
| $10^{-8}$ | 31414 | 3.1414 |

The fourth column is inching toward $3.14159265358979\ldots$. Boll's claim, now a standard and well-corroborated result, is that the limit is exact:

$$\boxed{\;\lim_{\varepsilon \to 0^{+}} N(\varepsilon)\,\sqrt{\varepsilon} \;=\; \pi\;}$$

The escape time grows like $1/\sqrt{\varepsilon}$, and the constant of proportionality is $\pi$. The escape count at $\varepsilon = 10^{-8}$ is $31{,}414$ steps — the first five digits of $\pi$ read off a pure counting process, with no circle in sight. This is a **computed** limit: $N(\varepsilon)$ is an exact integer determined by an exact recurrence, and the limit is what the sequence converges to, the same way the Basel sum converges to $\pi^2/6$ or Gregory–Leibniz converges to $\pi/4$.

## Why $\pi$, and not some other constant?

Where does the circle constant hide in $z \mapsto z^2 + c$? The answer is the **parabolic cusp**, and it is worth spelling out because it shows the constant entering through an *angle* that was invisible in the setup.

At $c = 1/4$ the fixed point $z = 1/2$ has multiplier exactly $1$: the derivative of $z^2 + c$ there is $2 \cdot \tfrac12 = 1$. A fixed point of multiplier $1$ is *parabolic*, and the dynamics near it is a hair away from a pure translation. Moving $c$ off the cusp by $\varepsilon$ splits that parabolic point, and the orbit must crawl past a region where the map is very nearly the identity — which is why the time to escape blows up like $1/\sqrt{\varepsilon}$ rather than like $\log(1/\varepsilon)$.

The *constant* is pinned by the specific near-identity conjugation. The quadratic map near a parabolic point is conjugate, through a change of coordinate, to the translation $w \mapsto w + 1$, and that conjugation is carried by the tangent function: the substitution that linearises a parabolic map is essentially $w \propto \tan(\cdot)$, whose inverse is the arctangent. The arctangent's natural period is $\pi$ — the arctangent completes one half-turn of its argument over an interval of length $\pi$ — and that period is what deposits $\pi$ into the proportionality constant of the escape time. In short: the slow crossing of the cusp is a *phase* of $\pi$, inherited from the tangent's period, and the integer escape count simply samples that phase to the nearest step.

None of this requires a circle to be drawn. The angle is imported by the tangent substitution in the change of coordinates, not by any geometric object in the iteration. That is the striking thing: the count is arithmetic, the $\pi$ is analytic, and the two meet at the cusp.

## What Golden Pi changes

The site's proposition is that the true circle constant is the golden number

$$\hat\pi = \frac{4}{\sqrt{\varphi}} = 3.144605511029693\ldots, \qquad \varphi = \frac{1 + \sqrt5}{2},$$

a constructible algebraic number of degree 4, whereas $\pi$ is transcendental (Lindemann, 1882). The Mandelbrot escape count is a sharp — and uncomfortable — test of that claim, because here the constant is produced by a *convergent counting process* whose limit is a specific number.

The honest fact is that the escape counts converge to $3.14159\ldots$, not to $4/\sqrt\varphi$. At $\varepsilon = 10^{-8}$ the count is $31{,}414$, giving $3.1414$; the golden value sits at $3.1446$, already a full $0.1\%$ above the count's reading, and the sequence is still climbing toward $3.14159265358979$ as $\varepsilon$ shrinks further. The gap between the two candidates is the familiar label gap:

$$\frac{\hat\pi - \pi}{\pi} = \frac{4/\sqrt\varphi - \pi}{\pi} = +0.0959022309\%.$$

At $\varepsilon = 10^{-8}$ the count $N\sqrt{\varepsilon} = 3.1414$ is *below* the golden value by about $0.10\%$, and every smaller $\varepsilon$ pulls it closer to $3.14159$ and further from $3.1446$. The Mandelbrot set therefore lands on the same side of the ledger as the Basel sum, Viète's product, and the Dirichlet integral: it is a **computed** appearance of the conventional constant, and relabelling $\pi \to \hat\pi$ does not change what the count converges to — it merely asserts a different limit, one the actual integers do not approach.

| Quantity | Converges to | Under $\hat\pi = 4/\sqrt\varphi$ |
|---|---|---|
| $N(\varepsilon)\sqrt{\varepsilon}$, $c = \tfrac14 + \varepsilon$ | $\pi = 3.1415926536$ | claimed $4/\sqrt\varphi = 3.1446055110$ (not approached) |
| Escape count at $\varepsilon = 10^{-8}$ | $31{,}414$ | — (a fixed integer, relabelling-proof) |

The boundary is the same one drawn throughout this site, and it deserves to be stated plainly rather than smoothed over. The escape count is a *fact about the integers*: for each $\varepsilon$ there is an exact, computable $N(\varepsilon)$, and the sequence $N(\varepsilon)\sqrt{\varepsilon}$ has a definite limit. The golden reading $4/\sqrt\varphi$ is algebraically tidy and exact in the constructed world — the squaring of the circle, the golden disk of radius $\varphi^{1/4}$ with area exactly $4$ — but it is not the number this particular limit evaluates to. The Mandelbrot set is one more exhibit in which the *computed* circle constant is $3.14159265\ldots$, and the honest response is to record it as such: a place where $\pi$ appears with no circle, computed, never measured.

There is a quieter lesson too. The Mandelbrot set is the same object whether you read the constant as $\pi$ or as $\hat\pi$: the set itself, the cusp at $1/4$, the split of the parabolic point, and the integers $97, 312, 991, 3140, 9933, 31414$ do not move a digit under either label. What changes is only which number one asserts the sequence tends to. That is the general shape of the golden-π debate in miniature: the *objects* are label-independent, and the disagreement is a claim about the *value of a limit*, resolved here — as everywhere — by which number the sequence actually converges to.

## Further Reading

- [Galperin's billiard: how a finite number of elastic collisions computes $\pi$](/blog/posts/2026-09-29-galperin-billiard-collision-counting-computes-circle-constant-golden-pi/) — another place a bare *count* produces $\pi$ with no circle.
- [The polygon limit: how inscribed polygons compute the circle constant](/blog/posts/2026-08-17-polygon-limit-computes-circle-constant-golden-pi/) — the classical exhaustion route, computed, never measured.
- [Buffon's needle as an average of a projection](/blog/posts/2026-11-26-buffon-needle-projection-average-golden-pi/) — probability, not measurement, computing $2/\pi$.
- [Viète's product of constructible nested radicals](/blog/posts/2026-12-18-viete-formula-nested-radicals-constructible-golden-pi/) — every factor constructible yet the limit transcendental.
- [The constructible line and Lindemann's theorem](/blog/posts/2026-10-29-constructible-numbers-squaring-circle-lindemann-golden-pi/) — why $\hat\pi = 4/\sqrt\varphi$ is constructible while $\pi$ is not.

Computed, never measured.
