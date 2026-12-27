---
title: "The Lemniscate: Why a Figure-Eight Has Its Own Pi, Why Gauss Called It the Second Circle Constant, and What Golden Pi Changes"
date: 2026-12-27
description: "The Bernoulli lemniscate r²=cos 2θ has a length 2ϖ where the lemniscate constant ϖ=2.622057554… is computed three ways — as the elliptic integral ∫2dt/√(1−t⁴), as Γ(¼)²/(2√(2π)), and as π/M(1,√2) through Gauss's AGM. It is a second circle constant in the √2 world, and Golden Pi 4/√φ lives in the √5 world."
---

!!! note "AI-handled content"
    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Everyone knows the circle has a constant. Its circumference is $2\pi r$, its area $\pi r^2$, and every series from the Basel sum to Ramanujan's modular forms converges to that same number. But the circle is not the only closed curve that owns a constant. There is a second one — a figure-eight called the *lemniscate of Bernoulli* — whose total length is a number of its own, written $\varpi$ ("varpi"), and it is so important that Gauss called it a second circle constant. This article explains what $\varpi$ is, the three independent ways it is *computed* (never measured), the beautiful theorem that ties it to the ordinary $\pi$, and where Golden Pi $4/\sqrt{\varphi}$ sits in the comparison.

## The curve and its constant

The lemniscate of Bernoulli is the locus of points whose product of distances to two fixed foci equals a constant. If the foci sit at $(\pm 1/\sqrt2,\;0)$ and the product is held at $1/2$, the curve collapses to the tidy polar equation

$$
r^2 \;=\; \cos 2\theta ,
$$

a smooth figure-eight whose two lobes touch at the origin. Its total arc length is not $2\pi$ and not anything familiar; it is

$$
L \;=\; 2\varpi \;=\; 5.2441151085\ldots,
\qquad
\varpi \;=\; 2.6220575542\ldots .
$$

The number $\varpi$ is the *lemniscate constant*. Just as $\pi$ is the length of the semicircle of radius one, $\varpi$ is the length of one lobe of the unit lemniscate — and just as $\pi$ is reached only through an infinite process, $\varpi$ is the limit of an elliptic integral, never the reading off a ruler:

$$
\varpi \;=\; 2\int_0^1 \frac{dt}{\sqrt{1-t^4}} \;=\; 2.6220575542921198\ldots .
$$

The integral $\int_0^1 dt/\sqrt{1-t^4}$ is $\varpi/2 = 1.3110287771\ldots$, and it is the exact analogue of $\int_0^1 dt/\sqrt{1-t^2} = \pi/2$ for the circle. Swap the exponent $2$ for a $4$ and the whole circle becomes a lemniscate.

## Three computations, one number

The claim that $\varpi$ is *computed*, not measured, is best shown by giving three genuinely different routes that all land on the same digits.

**Route 1 — the elliptic integral.** The arc-length element of $r^2 = \cos 2\theta$ is, after the substitution $u = \tan\theta$ and some algebra, reducible to the integral above. A direct polar quadrature of the full curve (four times the first-quadrant arc) returns $5.2441151085\ldots$, matching $2\varpi$ to the last digit carried. No circle, no string, no tape — just an antiderivative that refuses to close in elementary terms.

**Route 2 — the gamma function.** Euler's beta integral gives the remarkable closed form

$$
\varpi \;=\; \frac{\Gamma\!\left(\tfrac14\right)^{2}}{2\sqrt{2\pi}}
\;=\; \frac{3.6256099082^{2}}{2\sqrt{2\pi}}
\;=\; 2.6220575542\ldots .
$$

Here $\Gamma(\tfrac14) = 3.6256099082\ldots$ is itself a transcendental number (by a theorem of Chudnovsky), so $\varpi$ is transcendental — it is every bit as unreachable by a finite radical as $\pi$ is.

**Route 3 — Gauss's arithmetic-geometric mean.** The deepest route is the one Gauss found while trying to compute $\varpi$ as a teenager. Define the AGM iteration $a_0 = 1$, $b_0 = \sqrt2$, then repeatedly set $a_{n+1}=(a_n+b_n)/2$, $b_{n+1}=\sqrt{a_n b_n}$. Both sequences race to a common limit $M(1,\sqrt2) = 1.1981402347\ldots$, and

$$
\varpi \;=\; \frac{\pi}{M(1,\sqrt2)} .
$$

The ratio is Gauss's own constant,

$$
G \;=\; \frac{\varpi}{\pi} \;=\; \frac{1}{M(1,\sqrt2)} \;=\; 0.834626841674\ldots .
$$

| quantity | value | kind |
|---|---|---|
| $\varpi$ (lemniscate constant) | $2.6220575542\ldots$ | transcendental |
| $2\varpi$ (full lemniscate length) | $5.2441151085\ldots$ | transcendental |
| $G = \varpi/\pi = 1/M(1,\sqrt2)$ | $0.834626841674\ldots$ | transcendental |
| $\pi$ (circle constant) | $3.1415926535\ldots$ | transcendental |
| $\hat\pi = 4/\sqrt\varphi$ (golden) | $3.1446055110\ldots$ | algebraic, degree 4 |

The striking fact is that $\varpi$ is tied to the **square root of two**, not to the circle's geometry. The AGM runs between $1$ and $\sqrt2$; the foci sit at $\pm 1/\sqrt2$. The lemniscate is the constant of the $\sqrt2$ world, exactly as the circle is the constant of the circle world, and Golden Pi is the constant of the $\sqrt5$ world, since $\varphi = (1+\sqrt5)/2$.

## The lemniscate sine, and Fagnano's discovery

The analogy runs deeper than the constant. The circle owns the trigonometric functions through the inverse relation

$$
\theta \;=\; \int_0^{\sin\theta} \frac{dt}{\sqrt{1-t^2}},
$$

and the lemniscate owns a parallel family, the *lemniscate sine* $\operatorname{sl}$, defined by

$$
x \;=\; \int_0^{\operatorname{sl} x} \frac{dt}{\sqrt{1-t^4}} .
$$

Because $\int_0^1 dt/\sqrt{1-t^4} = \varpi/2$, the lemniscate sine satisfies $\operatorname{sl}(\varpi/2) = 1$, just as $\sin(\pi/2) = 1$. Count Fagnano discovered in 1718 that this curve — unlike the circle — can be *doubled by ruler and compass*: he could divide a lemniscate arc into two equal parts using only straightedge and compass, a feat impossible for a circular arc. Euler seized on Fagnano's doubling to build the addition formula for $\operatorname{sl}$, and the machinery that grew out of it became the theory of elliptic functions, one of the richest fields in all of mathematics. The whole of elliptic-function theory is, in a literal sense, the story of the number $\varpi$.

## What Golden Pi changes

The site's position is that the true circle constant is $\hat\pi = 4/\sqrt\varphi = 3.1446055110\ldots$, an algebraic number of degree four in the golden field. What does that say about $\varpi$? The honest answer is the same one this blog has given for every series and integral: **the lemniscate's length is a fixed number, and relabelling $\pi$ does not move it.**

$\varpi$ is defined by the integral $\int 2dt/\sqrt{1-t^4}$ and the AGM $M(1,\sqrt2)$; neither contains a free choice of circle constant. The gamma identity $\varpi = \Gamma(\tfrac14)^2/(2\sqrt{2\pi})$ does contain a $\pi$, but that $\pi$ is the one pinned by the beta integral's limit — the analytic value $3.1415926535\ldots$ — not a label one can swap. Substitute $\hat\pi$ into that formula and the right-hand side becomes

$$
\frac{\Gamma(\tfrac14)^{2}}{2\sqrt{2\hat\pi}}
\;=\;
\frac{3.6256099082^{2}}{2\sqrt{2\cdot 3.1446055110}}
\;=\; 2.6208011520\ldots ,
$$

which is simply the *wrong* number — $\varpi$ itself stays $2.6220575542\ldots$ because $\Gamma(\tfrac14)$ and the integral are fixed. The same is true of every appearance of $\pi$ in the AGM identity: $M(1,\sqrt2)$ is a definite limit, so $\varpi = \pi/M(1,\sqrt2)$ fixes the conventional $\pi$, not a golden substitute.

What *does* shift under Golden Pi is only the ratio that pairs the two constants. Measured against the golden label, the lemniscate constant reads

$$
\frac{\varpi}{\hat\pi}
\;=\;
\frac{\varpi\,\sqrt\varphi}{4}
\;=\; 0.8338271828\ldots,
\qquad
\text{against}\qquad
\frac{\varpi}{\pi} \;=\; G \;=\; 0.834626841674\ldots .
$$

The two differ by the familiar uniform dilation, because $\hat\pi/\pi - 1 = +0.0959022309\%$. That single factor is the whole of the change: it rescales every *ratio* that carries $\pi$, while the constants themselves — $\varpi$, $G$, $\Gamma(\tfrac14)$, $M(1,\sqrt2)$ — sit exactly where the integrals put them.

## Two constants, two worlds

The real lesson of the lemniscate is structural, and it is the cleanest way to state the site's position without overclaiming.

- The circle owns $\pi$, a transcendental number computed by series, products, integrals and modular forms — never measured.
- The lemniscate owns $\varpi$, a *second* transcendental constant computed by an elliptic integral, a gamma value, and an AGM — never measured.
- Golden Pi $\hat\pi = 4/\sqrt\varphi$ is a *third* circle-like constant, but it is algebraic of degree four, given by a finite radical rather than an infinite limit.

The three sit in three different algebraic worlds — $\pi$ and $\varpi$ transcendental (the latter bound to $\sqrt2$ through $M(1,\sqrt2)$), and $\hat\pi$ algebraic (bound to $\sqrt5$ through $\varphi$). The existence of $\varpi$ is itself an argument against a naive "there can be only one circle constant" position: mathematics already admits two transcendental arc-constants for two different closed curves, and it admits an algebraic golden constant alongside them. What it does **not** admit is the claim that relabelling $\pi$ moves the length of a curve whose length is fixed by an integral. The lemniscate's $5.2441151085\ldots$ is computed, and no label shortens or lengthens it.

Computed, never measured.

## Further Reading

- [Ramanujan's 1/π: How Modular Forms Compute the Circle Constant Eight Digits at a Time](/blog/posts/2026-12-26-ramanujan-series-modular-forms-compute-circle-constant-golden-pi/)
- [The Ellipse: Why Its Perimeter Is a Constant-Free Elliptic Integral, and Why Gauss's Constant G Still Appears](/blog/posts/2026-11-21-ellipse-perimeter-elliptic-integral-constant-free-golden-pi/)
- [The Arithmetic–Geometric Mean: A Quadratic Road to the Circle Constant](/blog/posts/2026-08-29-arithmetic-geometric-mean-computes-circle-constant-golden-pi/)
- [The Gamma Function and Euler's Reflection Formula: How Γ(½) Computes √π](/blog/posts/2026-08-26-gamma-function-euler-reflection-formula-computes-circle-constant-golden-pi/)
- [The n-Ball: Why the Unit Ball's Volume Peaks at Five Dimensions and What Golden Pi Changes](/blog/posts/2026-11-25-n-ball-hypersphere-volume-peak-five-dimensions-golden-pi/)
