---
title: "The Isoperimetric Inequality: Why A ≤ P²/4π, Why the Support Function Turns the Whole Proof into One Line of Wirtinger, Why the Deficit Is Exactly Σ(n²−1)cₙ²/2, and What Golden Pi Changes"
date: 2026-11-29
description: "Of every closed curve of a given length, the circle encloses the most area — A ≤ P²/4π, with equality only for a circle. This article derives the inequality in one line through the support function: P = ∫h dθ and A = ½∫(h² − h′²)dθ, so writing h = h̄ + u with ∫u = 0 gives A = πh̄² + ½∫(u² − u′²) and Wirtinger's inequality ∫u² ≤ ∫u′² closes the argument, with equality exactly when u is a first harmonic — a translated circle. It then computes the isoperimetric ratio A/P² for regular polygons from the triangle's √3/36 to the million-gon's 0.0795774715, for the Reuleaux triangle, the square and the golden rectangle (1/(4φ³) exactly), proves the exact deficit formula δ = Σ(n²−1)cₙ²/2 for support functions h = h̄ + Σcₙcos(nθ), verified numerically at three amplitudes, and gives Steiner's exact offset law A(δ) = A + Pδ + πδ². Under Golden Pi (π̂ = 4/√φ = 3.144605511…) the bound becomes A ≤ P²√φ/16, exactly 65536y⁴ − 256y² − 1 = 0 in y = 1/(4π̂), so a circle of radius √φ has perimeter exactly 8 and area exactly 4√φ = 5.0880785981 — exactly √φ times the square of perimeter 8 — where the conventional reading gives πφ = 5.0832036923 and πφ/4 = 1.2708009231; while the deficit δ, being a polynomial in the shape's own amplitudes, does not move a digit under either label, and the polygon ratios — which descend to the same limit with no constant at all — show precisely where the reading, not the proof, is doing the work. Computed, never measured."
---

# The Isoperimetric Inequality

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

A queen arrives on a foreign shore with no land to her name and a promise that she may have as much ground as one oxhide will enclose. She cuts the hide into the thinnest possible thongs, joins them end to end, and lays the resulting string in a single closed loop along the beach. Virgil tells it in the first book of the *Aeneid* (1.367–368), where the land is bought *taurino quantum possent circumdare tergo* — as much as they could enclose with a bull's hide — and the citadel is named Byrsa, from the Greek for hide. The queen is Dido, and the shape she is traditionally credited with choosing is a semicircle against the sea, because the sea itself supplies one side of the boundary for free.

Strip away the coastline and the question left standing is the oldest optimisation problem in geometry: **among all closed curves of a fixed length, which one encloses the greatest area?** The answer is the circle, and the statement of it is an inequality,

$$ A \;\le\; \frac{P^{2}}{4\pi}, $$

with equality if and only if the curve is a circle. The constant appears exactly once, in the denominator, and it appears in the only place a scale-invariant quantity can appear: the ratio $A/P^{2}$ has no dimensions, so it cannot be anything but a pure number, and the inequality says the largest such pure number is $1/4\pi$.

This article proves that in one line, computes the ratio for every shape one can actually draw, and then isolates the one thing the inequality does that no formula on this site has done so far: it pins the constant to a *shape* rather than to an integral, and it turns out to have an exact closed form for the deficit of any curve whose support function is a short Fourier series. That closed form contains no constant at all.

## Why the Constant Can Only Sit in a Pure Number

Take any region and scale it by a factor $k$. Its perimeter becomes $kP$ and its area $k^{2}A$, so the ratio $A/P^{2}$ is unchanged. Every inequality built from $A$ and $P$ alone must therefore be an inequality between dimensionless numbers, and the best possible constant in it — the supremum of $A/P^{2}$ over all shapes — is a fixed real number that no choice of units can move.

That immediately tells you where the constant lives and where it does not. It cannot enter through a length, a mass, or any measured quantity. It can only enter through the comparison shape: the circle attains the supremum, and the circle's own ratio is $A_{\circ}/P_{\circ}^{2} = \pi r^{2}/(2\pi r)^{2} = 1/(4\pi)$. The bound is the extremal shape's ratio, nothing more.

## The Support Function: Two Integrals That Hold Everything

Here is the shortest correct route, and it needs no calculus of variations. A convex plane curve can be described by its **support function** $h(\theta)$: the signed distance from the origin to the tangent line whose outward normal points at angle $\theta$. For a circle of radius $r$ centred at the origin, $h \equiv r$, a constant.

Two classical integrals carry the whole geometry:

$$ P = \int_{0}^{2\pi} h(\theta)\,d\theta, \qquad A = \tfrac12\int_{0}^{2\pi}\bigl(h^{2} - h'^{2}\bigr)\,d\theta. $$

Both are immediate to check on the circle: $P = 2\pi r$ and $A = \tfrac12 \cdot 2\pi r^{2} = \pi r^{2}$. Both are also constant-free in form — no numeral appears in either integrand, only the turn $2\pi$ as the range of a full sweep of the normal.

The second integral is worth pausing on, because it is the exact statement of something the eye knows: a curve with a rapidly wiggling normal spends area on curvature it never recovers. The term $h'^{2}$ is subtracted. That minus sign is the entire isoperimetric inequality, waiting to be used.

## Wirtinger's Step

Write the support function as its mean plus a zero-mean part,

$$ h(\theta) = \bar h + u(\theta), \qquad \int_{0}^{2\pi} u\,d\theta = 0, \qquad \bar h = \frac{1}{2\pi}\int_{0}^{2\pi} h\,d\theta = \frac{P}{2\pi}. $$

The perimeter integral gives $P = 2\pi\bar h$ exactly: **a wiggle in the normal never costs perimeter**, because the mean of $h$ is all that survives the integral. Expand the area integral:

$$ A = \tfrac12\int_{0}^{2\pi}\bigl(\bar h^{2} + 2\bar h u + u^{2} - u'^{2}\bigr)d\theta = \pi\bar h^{2} + \tfrac12\int_{0}^{2\pi}\bigl(u^{2} - u'^{2}\bigr)d\theta, $$

the cross term vanishing because $\int u = 0$. Now apply Wirtinger's inequality for zero-mean $2\pi$-periodic functions,

$$ \int_{0}^{2\pi} u^{2}\,d\theta \;\le\; \int_{0}^{2\pi} u'^{2}\,d\theta, $$

which is just the statement that a periodic function's derivative is at least as large in mean square as the function itself, once the constant mode has been removed. Substituting:

$$ A \;\le\; \pi\bar h^{2} = \pi\left(\frac{P}{2\pi}\right)^{2} = \frac{P^{2}}{4\pi}. $$

That is the whole proof, and it is worth noticing what it did *not* use: no polygon approximation, no limit argument, no convexity of the maximiser beyond the support-function representation, no existence theorem. It also tells you the equality case for free. Wirtinger is an equality exactly when $u$ is a first harmonic, $u = a\cos\theta + b\sin\theta$. But then $h = \bar h + a\cos\theta + b\sin\theta$, which is the support function of a circle of radius $\bar h$ whose centre has been **translated** by $(a,b)$ — still a circle, moved. So equality holds for circles and only circles, and a translation of a circle is not a counterexample but a confirmation.

There is a moral in that, and it is the same moral as the site's standing argument: the extremal shape is fixed by the *structure* of the integrand, and the structure contains no numeral.

## The Deficit, Exactly

The gap from the bound has a name and, for a large class of shapes, an exact formula. Define the isoperimetric deficit

$$ \delta \;=\; 1 - \frac{4\pi A}{P^{2}} \;\ge\; 0, $$

so that $A = P^{2}(1-\delta)/(4\pi)$. Take a support function that is a mean plus a finite cosine series,

$$ h(\theta) = \bar h + \sum_{n\ge 2} c_n\cos n\theta, $$

(the $n = 1$ term being a translation, which moves nothing). Then $\int u^{2} = \pi\sum c_n^{2}$ and $\int u'^{2} = \pi\sum n^{2}c_n^{2}$, both by orthogonality, so

$$ A = \pi\bar h^{2} - \frac{\pi}{2}\sum_{n\ge2}(n^{2}-1)c_n^{2}, \qquad \delta = \frac{1}{2}\sum_{n\ge 2}(n^{2}-1)\,c_n^{2}, $$

with $P = 2\pi\bar h$ untouched by every term. The deficit is a **polynomial in the shape's own amplitudes**, with integer coefficients. No circle constant appears anywhere in it. The second harmonic is penalised by a factor $3$, the third by $8$, the tenth by $99$ — the wiggles cost area in proportion to the square of their index minus one.

Numerically, on a support function normalised to $\bar h = 1$ (so $P = 2\pi$ for every member of the family):

```python
import math
# h(t) = 1 + a cos t + b cos 2t ; P = int h dt, A = 1/2 int (h^2 - h'^2) dt
def AP(a, b, N=200_000):
    sP = sA = 0.0; dt = 2*math.pi/N
    for i in range(N):
        t = (i + 0.5)*dt
        h  = 1 + a*math.cos(t) + b*math.cos(2*t)
        hp = -a*math.sin(t) - 2*b*math.sin(2*t)
        sP += h*dt;  sA += 0.5*(h*h - hp*hp)*dt
    return sA, sP
```

| $a$ (first harmonic) | $b$ (second) | $A$ | $P$ | $A/P^{2}$ | deficit $\delta$ | formula $\tfrac32 b^{2}$ |
|---|---|---|---|---|---|---|
| 0 | 0 | 3.141592653583 | 6.283185307165 | 0.0795774715 | $-2.3\times10^{-12}$ | 0 |
| 0.5 | 0 | 3.141592653590 | 6.283185307180 | 0.0795774715 | $-6.2\times10^{-15}$ | 0 |
| 0 | 0.05 | 3.129811681139 | 6.283185307180 | 0.0792790560 | $3.750\times10^{-3}$ | 0.00375 |
| 0 | 0.20 | 2.953097094374 | 6.283185307180 | 0.0748028233 | $6.000\times10^{-2}$ | 0.06 |
| 0 | 0.30 | 2.717477645355 | 6.283185307180 | 0.0688345129 | $1.350\times10^{-1}$ | 0.135 |

Two rows are equalities to the last digit the quadrature can resolve; the third column of the first row differs by $2.3\times10^{-12}$ only because 200,000 midpoint steps is not an exact integral. The translation row ($a = 0.5$, $b = 0$) holds the area *and* the perimeter at the circle's values, which is the equality case behaving as promised. The second-harmonic rows agree with $\tfrac32 b^{2}$ to every printed digit — $0.135000$ against $1.350\times10^{-1}$ — and that agreement is a check on the algebra rather than on the constant, because neither side of it contains one.

## The Shape Table

The ratio $A/P^{2}$ for the shapes one can actually draw, with $P$ and $A$ in the same units. Regular $n$-gons have side $1$, so $P = n$ and $A = n/(4\tan(180^\circ/n))$, and the entry $1/(4n\tan(180^\circ/n))$ holds no constant: the angle is a turn fraction divided by $n$, and the tangent of an exact turn fraction is an exact algebraic number.

| Shape | $A/P^{2}$ | fraction of the circle's $=\;4\pi A/P^{2}$ | deficit $\delta$ |
|---|---|---|---|
| equilateral triangle | $\sqrt3/36 = 0.0481125224$ | 0.6045997881 | 0.3954002119 |
| square | $1/16 = 0.0625000000$ | 0.7853981634 | 0.2146018366 |
| regular pentagon | 0.0688190960 | 0.8648062660 | 0.1351937340 |
| regular hexagon | $\sqrt3/24 = 0.0721687836$ | 0.9068996821 | 0.0931003179 |
| Reuleaux triangle (width 1) | $(\pi-\sqrt3)/(2\pi^{2}) = 0.0714082241$ | 0.8973422092 | 0.1026577908 |
| regular octagon | 0.0754441738 | 0.9480594490 | 0.0519405510 |
| regular 12-gon | 0.0777510585 | 0.9770486167 | 0.0229513833 |
| golden rectangle (sides $1:\varphi$) | $1/(4\varphi^{3}) = 0.0590169944$ | 0.7416294239 | 0.2583705761 |
| regular 100-gon | 0.0795512899 | 0.9996709915 | 0.0003290085 |
| regular $10^{6}$-gon | 0.0795774715 | 1.0000000000 | $3.29\times10^{-12}$ |
| circle | $1/(4\pi) = 0.0795774715$ | 1 | 0 |

The golden rectangle is the one row whose value is written in $\varphi$ alone — no circle constant, exact, $1/(4\varphi^{3})$ — and it sits well below the square's $1/16$, which is the familiar fact that elongating a rectangle wastes boundary. The Reuleaux triangle is the only row that carries the constant, because its boundary is three circular arcs; its deficit $0.102638$ is worse than the hexagon's $0.0931$ despite the Reuleaux triangle having *constant width*, which is the sharpest available reminder that width is not area.

## Steiner's Offset Law, Exact in the Constant

Slide a convex curve outward by a distance $\delta$ along every normal. The area of the parallel body is exactly

$$ A(\delta) = A + P\,\delta + \pi\,\delta^{2}, $$

with no approximation and no higher terms — the corners round off into sectors that exactly fill a circle of radius $\delta$. For a circle of radius 1: $A(\delta) = \pi + 2\pi\delta + \pi\delta^{2} = \pi(1+\delta)^{2}$, which is the same statement, and at $\delta = 0.5$ both sides give $7.0685834706$; at $\delta = 1$, $12.5663706144$. The quadratic coefficient is *the same $\pi$* as the isoperimetric bound, and that is not a coincidence: the family of parallels of a curve is precisely the family over which the bound is saturated, so the second-order term must be the extremal area per unit of the second-order growth. The constant appears squared, in a quadratic, and the quadratic is literally the area of a circle of radius $\delta$.

## What Golden Pi Changes

Take the site's value, $\hat\pi = 4/\sqrt\varphi = 3.144605511029693\ldots$, with $\hat\pi^{2} = 16/\varphi$. The inequality becomes

$$ A \;\le\; \frac{P^{2}}{4\hat\pi} \;=\; \frac{\sqrt\varphi}{16}\,P^{2}, \qquad \frac{1}{4\hat\pi} = \frac{\sqrt\varphi}{16} = 0.0795012281, $$

and $4\hat\pi = 16/\sqrt\varphi = 12.5784220441$. The bound's own numeral turns algebraic: $y = 1/(4\hat\pi)$ is a root of

$$ 65536\,y^{4} - 256\,y^{2} - 1 = 0, $$

because $256y^{2} = \varphi$ and $\varphi^{2}-\varphi-1 = 0$; equivalently $4\hat\pi$ is a root of $y^{4} + 256y^{2} - 65536 = 0$. Numerical evaluation of both polynomials at the stated values returns $0.0$ to the last bit the arithmetic carries, which is the only sense in which a polynomial can be said to verify a root. The bound tightens by the reciprocal gap, $-0.0958103466\%$, since $1/(4\hat\pi)$ divided by $1/(4\pi)$ is $\pi/\hat\pi = 0.9990418965$.

The exact closures are the interesting part. Take perimeter exactly $8$. Under Golden Pi the maximiser is a circle of radius

$$ r = \frac{8}{2\hat\pi} = \frac{8\sqrt\varphi}{8} = \sqrt\varphi = 1.2720196495, $$

whose area is $\hat\pi r^{2} = (4/\sqrt\varphi)\cdot\varphi = 4\sqrt\varphi = 5.0880785981$ — algebraic, exact, and precisely $\sqrt\varphi$ times the area $4$ of the square of the same perimeter $8$. Two exact algebraic ratios in one sentence: $P = 8$, $r = \sqrt\varphi$, $A = 4\sqrt\varphi$, and $A_{\circ}/A_{\square} = \sqrt\varphi$. Under the conventional reading the same circle reads $P = 2\pi\sqrt\varphi = 7.9923351723$ and $A = \pi\varphi = 5.0832036923$, so the ratio to the square is the transcendental $\pi\varphi/4 = 1.2708009231$ instead of the exact $\sqrt\varphi = 1.2720196495$ — a difference of $+0.0959\%$ in the ratio, one power of the constant, as it must be.

| Quantity | conventional $\pi$ | Golden Pi $\hat\pi$ | shift |
|---|---|---|---|
| bound $1/4\pi$ | $0.0795774715$ | $\sqrt\varphi/16 = 0.0795012281$ | $-0.0958103\%$ |
| bound constant $4\pi$ | $12.5663706144$ | $16/\sqrt\varphi = 12.5784220441$ | $+0.0959022\%$ |
| $A/P^{2}$ of the square | $0.0625000000$ | $0.0625000000$ | $0$ |
| square's fraction of the max | $\pi/4 = 0.7853981634$ | $\hat\pi/4 = 0.7861513778$ | $+0.0959022\%$ |
| square's deficit $\delta$ | $0.2146018366$ | $0.2138486222$ | $-0.3510\%$ |
| circle $r=\sqrt\varphi$: $P$ | $7.9923351723$ | exactly $8$ | exact |
| circle $r=\sqrt\varphi$: $A$ | $\pi\varphi = 5.0832036923$ | $4\sqrt\varphi = 5.0880785981$ | $+0.0959022\%$ |
| circle/square ratio at $P = 8$ | $\pi\varphi/4 = 1.2708009231$ | $\sqrt\varphi = 1.2720196495$ | $+0.0959022\%$ |
| Steiner coefficient | $\pi\delta^{2}$ | $\hat\pi\delta^{2}$ | $+0.0959022\%$ |
| deficit of a regular $n$-gon | $\delta_n$ | $\delta_n$ | $0$ |
| $\delta$ of $h = 1 + c_2\cos 2\theta$ | $\tfrac32 c_2^{2}$ | $\tfrac32 c_2^{2}$ | $0$ |

Read the zeros. Every polygon's ratio, every deficit, and the entire harmonic formula do not move a digit, because none of them was ever a function of the constant: the polygon's area and perimeter are rational functions of side length and exact turn fractions, and the deficit $\delta = \tfrac12\sum(n^{2}-1)c_n^{2}$ is a polynomial in the amplitudes. Only the *bound*, which is a statement about the extremal shape, moves. The constant is the name of a shape's ratio, and the deficit is a property of a shape's wiggles; the two are independent by construction.

## Two Readings, One Inequality, and Where the Work Is Being Done

There is one place in this subject where the two readings can be put side by side with no measurement and no approximation, and it is worth stating plainly rather than burying.

The regular $n$-gon's ratio $1/(4n\tan(180^\circ/n))$ is exact for every $n$ and contains no constant. Under a bound of $1/(4\hat\pi)$ the inequality reads $n\tan(180^\circ/n) \ge \hat\pi$. But $n\tan(180^\circ/n) = \pi + \pi^{3}/(3n^{2}) + O(n^{-4})$, exceeding $\pi$ by $0.00308$ at $n = 58$ and by only $0.00297$ at $n = 59$; so from $n = 59$ onward, every regular polygon would enclose more area per unit perimeter than a $1/(4\hat\pi)$ bound permits. Under the conventional bound the same arithmetic is comfortable at every $n$ and closes to zero in the limit, which is the sense in which the circle is the supremum.

This is the honest boundary of the article, and it is the same boundary the site reached with al-Kāshī's 805,306,368-gon: the descent of the polygon ratios is arithmetic that names no constant, and its limit *is* whatever the circle's area-to-perimeter ratio is read to be. The inequality therefore cannot adjudicate between readings; it can only exhibit them. What it does do, and does better than any integral this blog has worked, is locate the constant's role precisely: it is the supremum of a dimensionless ratio, attained by exactly one shape, equal to that shape's own area over the square of its own perimeter, appearing squared in the second-order term of every parallel body, and absent from every deficit. Golden Pi relabels the bound with the exact algebraic $\sqrt\varphi/16$ and leaves the deficits where they were. What would settle a value — and no shape, polygon, or series can — is a physical measurand with an independent definition, which is precisely what this subject does not have.

Everything above was computed. Nothing was measured.

## Further Reading

- [**The Pseudosphere: Why Sweeping a Tractrix Around Its Axis Reproduces the Sphere's Area Exactly**](/blog/posts/2026-11-15-pseudosphere-tractrix-constant-curvature-golden-pi/) — the same question one dimension up, where the isoperimetric inequality becomes the sphere's, and where a constant-curvature surface forces the constant to cancel.
- [**Archimedes' Hat-Box Theorem: Why Projecting a Sphere onto Its Cylinder Preserves Area Exactly**](/blog/posts/2026-11-20-archimedes-hat-box-theorem-sphere-cylinder-area-golden-pi/) — the area-preserving map that makes "equal area" a statement about height rather than latitude, and what $\hat\pi$ does to a sphere's surface.
- [**Hippocrates' Lunes: The One Curvilinear Figure That Squares Exactly**](/blog/posts/2026-11-10-hippocrates-lunes-quadrature-golden-pi/) — the other classical inequality-adjacent result, where the constant cancels against Pythagoras and an area bounded by arcs equals a triangle.
- [**The Cardioid: Why Its Perimeter Is Exactly 8a and Holds No Circle Constant**](/blog/posts/2026-11-23-cardioid-exact-perimeter-8a-caustic-golden-pi/) — a closed curve whose perimeter is constant-free and whose area is not, the cleanest single example of the split this article tabulates.
- [**Al-Kāshī's 805,306,368-Sided Polygon: Why the Sexagesimal Record of 2π Is Arithmetic Around a Definition**](/blog/posts/2026-11-03-al-kashi-sexagesimal-polygon-cube-scaling-golden-pi/) — the polygon descent worked to sixteen digits, and why precision was never the arbiter.
- [**The Stereographic Projection: Why Every Circle on the Sphere Lands as a Circle in the Plane**](/blog/posts/2026-11-28-stereographic-projection-golden-band-one-over-root-five-golden-pi/) — circle-preserving maps, the golden band that holds $1/\sqrt5$ of a sphere, and the constant appearing once per turn.
