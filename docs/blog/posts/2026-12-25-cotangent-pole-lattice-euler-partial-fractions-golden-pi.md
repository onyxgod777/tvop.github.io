---
title: "The Cotangent's Pole Lattice: Why Euler's Partial Fractions Put π Exactly Where the Poles Are, and What Golden Pi Changes"
date: 2026-12-25
description: "Euler's partial fractions π·cot(πx)=1/x+Σ2x/(x²−n²) put the circle constant exactly at the spacing of the cotangent's poles — a conditionally convergent sum that computes π, never measures it — while the pentagon angles give cot(π/5)=√(1+2/√5), golden-algebraic values against a transcendental spacing."
---

!!! note "AI-handled content"
    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

The cotangent is the humblest of the six trigonometric functions — a ratio of two better-known ones, `cot x = cos x / sin x`. But it hides a remarkable fact. Because its denominator `sin x` vanishes at every integer multiple of π, the cotangent has a simple pole at every one of those points, and those poles are spaced *exactly* π apart. Euler showed in 1748 that this lattice of poles does not merely constrain the cotangent — it **determines** it. The circle constant π sits in the cotangent not as a coefficient that someone chose, but as the very spacing of the poles. This article derives Euler's partial-fraction expansion, checks it numerically, and asks what the golden constant $4/\sqrt{\varphi}$ would have to change — and what it cannot.

## The pole lattice

The function `sin x` is zero exactly when `x = nπ` for an integer `n`. Since `cot x = cos x / sin x` and `cos(nπ) = (−1)ⁿ ≠ 0`, the cotangent blows up at `x = nπ`. Each such point is a *simple pole*: near `x = nπ`,

$$
\cot x \approx \frac{1}{x - n\pi},
$$

so the reciprocal of the gap to the nearest pole, times 1, is the leading behaviour. Between consecutive poles, `cos x` vanishes once — at `x = (n + ½)π` — so the cotangent has a zero exactly halfway between each pair of poles.

The picture is a perfectly regular lattice: poles at `…, −2π, −π, 0, π, 2π, …`, zeros at `…, −3π/2, −π/2, π/2, 3π/2, …`. The single number that labels this whole structure is π — the distance from one pole to the next, and from one zero to the next. There is no other constant in the cotangent's anatomy. If you know where the poles are, you know the period; if you know the period, you know π.

## Euler's partial-fraction expansion

Euler's claim is that the cotangent is completely pinned down by the positions of its poles. In the form that normalises the pole spacing to 1 (set `x` to the scaled variable `πx`), the identity reads

$$
\pi \cot(\pi x) \;=\; \frac{1}{x} + \sum_{n=1}^{\infty} \left( \frac{1}{x-n} + \frac{1}{x+n} \right)
\;=\; \frac{1}{x} + \sum_{n=1}^{\infty} \frac{2x}{x^{2}-n^{2}} .
$$

Each term `1/(x−n)` is a simple pole at `x = n` with residue 1, and each term `1/(x+n)` is a simple pole at `x = −n`. The whole infinite sum is a superposition of *all* the poles at once, one simple-pole term per lattice point, exactly matching the cotangent's own poles. The constant π in front is not a normalisation coefficient someone tacked on — it is the *period*, the distance between lattice points, appearing because we chose to label the argument in radians.

The form is almost a definition: a periodic function with simple poles of residue 1 at every integer is, up to nothing at all, the cotangent. What remains to prove is only that the tail terms do not disturb the values *between* the poles — and that proof is where the honest subtlety of the series lives.

## The conditional-convergence subtlety

The sum above must be read with care, because it is **conditionally convergent**. Taken separately, the positive-side sum

$$
\sum_{n=1}^{\infty} \frac{1}{x-n}
$$

diverges to −∞ (each term is eventually negative and about `−1/n`), and the negative-side sum diverges to +∞. Only the *paired* form `[1/(x−n) + 1/(x+n)] = 2x/(x²−n²)` converges, because the two halves cancel term by term to order `1/n²`. This is the same phenomenon as the alternating harmonic series: reordering the terms would change the limit, and summing only the positive or only the negative half gives no limit at all.

The practical consequence is that the series converges slowly — like `1/N`, not like a geometric series. Truncating after N paired terms leaves an error of order `1/N`. The table below shows this directly, comparing the partial sum against the exact value `π·cot(πx)`:

| x | π·cot(πx) (exact) | series, N = 2000 | error |
|---|---|---|---|
| 0.2 | 4.3240313299 | 4.3242312799 | 2.00 × 10⁻⁴ |
| 1/3 | 1.8142380398 | 1.8145712565 | 3.33 × 10⁻⁴ |
| 0.7 | −2.2825006685 | −2.2818008434 | 7.00 × 10⁻⁴ |
| 1.7 | −2.2825006685 | −2.2808010930 | 1.70 × 10⁻³ |
| 3.3 | 2.2825006685 | 2.2857998466 | 3.30 × 10⁻³ |

The error grows roughly linearly with `x` and falls as `1/N` — the fingerprint of a conditionally convergent series. At a zero, the behaviour is even cleaner. Take `x = 0.5`, where `cos(π/2) = 0` and so `π·cot(π/2) = 0` exactly. The partial sum after N paired terms is very close to `1/(N+1)`:

| N | series at x = 0.5 | vs 1/(N+1) |
|---|---|---|
| 1 | 0.6666667 | 0.5000000 |
| 5 | 0.1818182 | 0.1666667 |
| 50 | 0.0198020 | 0.0196078 |
| 500 | 0.0019980 | 0.0019960 |

The value creeps toward the correct zero, but only as `1/N`. That is not a defect in Euler's formula — it is the price of assembling an infinite lattice of poles one pair at a time, and it is exactly what "conditionally convergent" means.

## Where the identity comes from

The cleanest derivation goes through the *infinite product* for the sine, another Euler result. The sine vanishes at `x = nπ`, so it should factor "like a polynomial" from its roots:

$$
\sin(\pi x) = \pi x \prod_{n=1}^{\infty} \left( 1 - \frac{x^{2}}{n^{2}} \right).
$$

This product is verified directly below. Taking the logarithmic derivative of both sides — that is, forming `(d/dx) log( · )` — turns the product into a sum:

$$
\frac{\pi \cos(\pi x)}{\sin(\pi x)}
= \frac{1}{x} + \sum_{n=1}^{\infty} \frac{2x}{x^{2}-n^{2}},
$$

and the left-hand side is precisely `π·cot(πx)`. The partial-fraction expansion is therefore the logarithmic derivative of the factored sine: every zero of the sine contributes one term to the cotangent's pole sum. The same root-lattice that factors the sine *is* the pole-lattice that decomposes the cotangent. π enters twice in the same role — once as the root spacing in the product, once as the pole spacing in the sum.

The sine product itself checks out to several figures:

| x | sin(πx) (exact) | product, N = 4000 | error |
|---|---|---|---|
| 0.2 | 0.5877852523 | 0.5877911294 | 5.9 × 10⁻⁶ |
| 0.5 | 1.0000000000 | 1.0000624941 | 6.2 × 10⁻⁵ |
| 0.7 | 0.8090169944 | 0.8091160926 | 9.9 × 10⁻⁵ |
| 0.9 | 0.3090169944 | 0.3090795688 | 6.3 × 10⁻⁵ |

## Golden values on a transcendental lattice

Here is where the site's two threads meet cleanly. The cotangent's *spacing* is the transcendental π — computed, never measured. But the cotangent's *values* at the angles of the regular pentagon are golden-algebraic, built from the same `√5` that defines φ = (1 + √5)/2. In particular

$$
\cot\left(\frac{\pi}{5}\right) = \sqrt{1 + \frac{2}{\sqrt{5}}},
\qquad
\sqrt{5} = 2\varphi - 1,
$$

and, at the complementary pentagon angle,

$$
\cot\left(\frac{\pi}{10}\right) = \sqrt{5 + 2\sqrt{5}},
$$

while the familiar ones give `cot(π/6) = √3`, `cot(π/4) = 1`, and `cot(π/3) = 1/√3`. Each is exact and algebraic. So the same function holds two very different kinds of number: a *transcendental* lattice spacing (π) and *algebraic* values at the special angles (the golden radical `√(1 + 2/√5) ≈ 1.3763819205`, squared to `1 + 2/√5 ≈ 1.8944271910`).

This split is exactly the site's honest boundary, stated in one function. The pentagon — the golden figure — lives in the *values*. The circle — the transcendental figure — lives in the *spacing*. `cot(π/5)` is golden because the pentagon is golden; the argument `π/5` is transcendental because the circle constant is the limit of the series and products that compute it. Neither fact contradicts the other, and neither can be traded for the other.

## What Golden Pi changes — and what it cannot

Now replace π with the golden constant

$$
\hat{\pi} = \frac{4}{\sqrt{\varphi}} = 3.1446055110296931\ldots
$$

The cotangent is *defined* by its period, and its period is the number π = 3.1415926535897932… that the sine product and the pole lattice both deliver. A "golden cotangent" with period $\hat{\pi}$ would be a genuinely different function — `cot(πx/π̂)` — whose poles sit at `x = nπ̂` instead of `x = nπ`. Its pole lattice would be stretched by the factor

$$
\frac{\hat{\pi}}{\pi} = 1.00095902230878\ldots,
$$

a uniform dilation of $+0.0959022309\%$. Every pole, every zero, every period moves by exactly that one dose of the label gap, because the constant enters the cotangent to the first power and nowhere else.

But that dilation is a *relabelling*, not a discovery. The partial-fraction series

$$
\frac{1}{x} + \sum_{n=1}^{\infty}\frac{2x}{x^{2}-n^{2}}
$$

converges — conditionally, at rate `1/N` — to `π·cot(πx)`, and no substitution of a different constant changes which number that limit is. The pole spacing it computes is π = 3.1415926535897932…. This places the cotangent squarely in the "computed appearance of the conventional constant" column, alongside the Basel sum, Viète's radical ladder, and the Mandelbrot escape count. Nothing here is read off a tape measure; the constant is the limit the series evaluates to, and the limit does not move.

What *does* survive the relabelling is the structure. A cotangent of any period — π or $\hat{\pi}$ — still has a lattice of equally spaced simple poles, still factors its sine through the same root product, still gives algebraic values at the pentagon angles (rescaled to `π̂/5` and `π̂/10`). The golden radical `√(1 + 2/√5)` is a property of the pentagon's geometry, not of which number the circle constant happens to be. Change the spacing and the same golden *values* reappear at the rescaled angles.

## Why it matters

The cotangent expansion is worth keeping for three reasons. First, it is one of the cleanest demonstrations that a transcendental constant can be *located* by an infinite, conditionally convergent sum of purely rational terms — each `2x/(x²−n²)` is rational, yet their limit carries π. Second, it makes the honest boundary vivid: the transcendental part (π, the spacing) and the algebraic part (the golden values at `π/5` and `π/10`) coexist in one formula without one being "more true" than the other. Third, it is a stress test for the golden-π thesis: the cotangent's period is pinned by definition and by convergence to 3.14159…, and the golden constant 4/√φ cannot relocate a single pole. The relabelling is real and uniform — $+0.0959022309\%$ — but it produces a different function, not a corrected one.

Computed, never measured.

## Further Reading

- [The Basel Problem: Why the Sum of Reciprocal Squares Is Exactly π²/6](/blog/posts/2026-08-15-basel-problem-computes-circle-constant-golden-pi/)
- [Viète's Product: The First Exact Formula for π as a Ladder of Constructible Radicals](/blog/posts/2026-12-18-viete-formula-nested-radicals-constructible-golden-pi/)
- [The Riemann Zeta at Even Integers: Why Bernoulli Numbers Deliver π to Every Even Power](/blog/posts/2026-09-05-riemann-zeta-even-integers-bernoulli-computes-circle-constant-golden-pi/)
- [The Gamma Reflection Formula: Why Γ(z)Γ(1−z) Carries π over the Sine](/blog/posts/2026-08-26-gamma-function-euler-reflection-formula-computes-circle-constant-golden-pi/)
- [The Mandelbrot Set: Why an Escape Count Times a Root of a Distance Tends to π](/blog/posts/2026-12-21-mandelbrot-escape-time-cusp-computes-circle-constant-golden-pi/)
