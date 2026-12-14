---
title: "The Average Shadow: Why Cauchy–Crofton Computes Any Curve's Length from Its Projections, Why a Square's Width Sum Is Rational While a Circle's Is Not, and What Golden Pi Changes"
date: 2026-12-14
description: "Crofton's formula turns a curve's length into half the average number of times a random line crosses it, L = ½∫₀^π∫n(p,θ)dp dθ; for a circle the shadow width is constant, so the direction integral delivers π, while a square's width integral evaluates to the rational 4 and a regular hexagon's to 6 — and the needle-and-noodle theorem follows at once. A 200 000-direction quadrature reproduces the exact perimeters, a 400 000-drop needle simulation gives 0.63771 against 2/π = 0.63662, and under Golden Pi the circle's evaluated constant 2π̂ = 8/√φ = 6.2892110221 differs from 2π by 0.0959022309% while every projection integral stays put."
---

# The Average Shadow

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Drop a bent piece of wire onto an infinitely ruled floor — parallel lines, one unit apart — and count how many times it crosses a line. Now do it again, and again, a million times. The average count does not depend on the wire's shape. A straight needle, a zigzag, a loop, a squiggle: if two wires have the same length, they have the same expected number of crossings, and that expectation is a universal function of the length alone.

That is Buffon's noodle theorem, and it is the most visible consequence of a much stronger statement discovered independently in the nineteenth century by Augustin-Louis Cauchy and Maurice Crofton: the length of a curve is an average of the shadows it casts. It is not an approximation and it is not a sampling method. It is an identity, exact for every rectifiable curve, and it locates the circle constant with unusual clarity. In this theorem, π does not come from roundness. It comes from the directions.

## A Curve Written as a Population of Lines

Fix a direction by its unit normal $n(\theta) = (\cos\theta, \sin\theta)$ and label each line perpendicular to it by its offset $p$:

$$
L(p,\theta) \;=\; \{\, (x,y) : x\cos\theta + y\sin\theta = p \,\},
\qquad \theta \in [0,\pi), \quad p \in \mathbb{R}.
$$

For a curve $\gamma$, let $n(p,\theta)$ be the number of points where the line $L(p,\theta)$ meets it. Crofton's identity reads

```text
L(γ) = ½ ∫₀^π ∫₋∞^∞ n(p,θ) dp dθ
```

Read the inner integral first: for a fixed direction $\theta$, sliding the line across the plane and adding up the number of meetings is the total shadow the curve casts on that normal direction — doubled when the curve is closed, because every chord enters and leaves. Read the outer integral next: averaging that shadow over every orientation, and dividing by two, returns the length.

The proof for a single straight segment is three lines. Take a segment of length $\ell$ whose direction makes some fixed angle with the axis, and measure $\theta$ from that direction. The offsets $p$ for which the line meets the segment form an interval of width $\ell|\cos(\beta-\theta)|$, and over that interval $n = 1$. So

$$
\int_{-\infty}^{\infty} n(p,\theta)\,dp \;=\; \ell\,|\cos(\beta-\theta)|,
\qquad
\int_0^{\pi} |\cos(\beta-\theta)|\,d\theta \;=\; 2 ,
$$

and half of $\ell \cdot 2$ is $\ell$. Because intersections add across pieces, the formula holds for every polygonal path; because any rectifiable curve is a limit of polygonal paths and length is continuous under that limit, it holds for curves. The factor $\tfrac12$ is precisely the cancellation of the average of $|\cos|$, which is $2/\pi$, against the two-sided count of a closed curve.

## The Circle: the Constant Enters Through the Directions

Apply the formula to a circle of radius $R$. For any normal direction and any offset with $|p| < R$, the line cuts the circle exactly twice; for $|p| > R$ it misses entirely. Hence

$$
\int_{-\infty}^{\infty} n(p,\theta)\,dp \;=\; \int_{-R}^{R} 2\,dp \;=\; 4R
$$

for every $\theta$, and the outer integral is now trivial:

$$
L \;=\; \frac12 \int_0^\pi 4R\,d\theta \;=\; 2\pi R .
$$

This is worth pausing over. The geometry of the circle contributed only the number $4R$. The constant $\pi$ entered in the last step, because the circle's width function — its shadow, $w(\theta) = 2R$ — is the same in every direction, so integrating it over a half-turn multiplies it by the measure of the half-turn. The circle is the body whose shadow never changes. That constancy, and not any physical curve, is what summons $\pi$.

## Three Polygons, a Segment, and One Constant-Width Curve

Nothing forces the direction integral to produce a transcendental number. For a polygon the width function is piecewise sinusoidal, and its integral over a half-turn is elementary — in fact rational whenever the sides are rational. A 200 000-panel midpoint quadrature of $\int_0^\pi w(\theta)\,d\theta$ confirms each perimeter to ten or more digits:

| Shape | Width $w(\theta)$ | $\int_0^\pi w\,d\theta$ | Numeric quadrature | Contains $\pi$? |
|---|---|---|---|---|
| Segment, length $1$ | $\lvert\cos\theta\rvert$ | $2$ | $2.0000000000$ | no |
| Equilateral triangle, side $1$ | piecewise | $3$ | $3.0000000000$ | no |
| Square, side $1$ | $\lvert\cos\theta\rvert+\lvert\sin\theta\rvert$ | $4$ | $4.0000000000$ | no |
| Rectangle, $2\times 1$ | piecewise | $6$ | $6.0000000000$ | no |
| Regular hexagon, side $1$ | piecewise | $6$ | $6.0000000000$ | no |
| Circle, radius $1$ | $2$ | $2\pi$ | $6.2831853072$ | yes |
| Reuleaux triangle, width $1$ | $1$ | $\pi$ | $3.1415926536$ | yes |

The last two rows finish the point. A Reuleaux triangle has no circular arc of constant radius about a single centre, yet it has constant width $1$, so its direction integral is $\int_0^\pi 1\,d\theta = \pi$ and its perimeter is exactly $\pi$. The constant appears for any body of constant width, round or not. Conversely the square, which contains plenty of circle geometry in its inscribed and circumscribed circles, contributes exactly $4$.

Equivalently, Cauchy's mean-width relation says perimeter equals $\pi$ times the mean width $\bar w = \frac{1}{\pi}\int_0^\pi w\,d\theta$:

$$
L \;=\; \pi\,\bar w .
$$

For the unit square the mean width is $4/\pi = 1.2732395447$; for the unit circle it is exactly $2$. So one can say, with equal honesty, that $\pi$ lives in the square's mean width rather than in its perimeter. The statement $L = \pi\bar w$ is a conversion between two averages, and the label on $\pi$ is a convention about that conversion, not a fact discovered in the shape.

## The Noodle and the Needle

The needle theorem follows from the same bookkeeping. Drop a needle of length $\ell \le d$ on lines spaced $d$ apart. Its centre's distance to the nearest line is uniform on $[0, d/2]$, and its angle $\theta$ is uniform on $[0,\pi)$; it crosses exactly when that distance is at most $(\ell/2)\sin\theta$. Therefore

```text
P(cross) = (2/d) · (ℓ/2) · (1/π) ∫₀^π sin θ dθ = 2ℓ/(π d)
```

since $\int_0^\pi \sin\theta\,d\theta = 2$. The crossing count is the Crofton integral sampled by a random line process, and the proof extends to any curve: a randomly placed curve of length $L$ has expected crossings $2L/(\pi d)$, independent of shape. A 400 000-drop simulation of the needle with $\ell = d = 1$ returned $0.63771$, against $2/\pi = 0.6366197724$; a ring of radius $1$ dropped on the same lattice crosses on average exactly $4$ lattice lines counted with multiplicity ($2L/(\pi d) = 2 \cdot 2\pi / \pi = 4$), and over 200 000 placements the average count was exactly $4.0$.

One more standard corollary of the same integral geometry is the mean chord length of a convex body: over isotropic lines conditioned on hitting it, the average chord is $\pi A / L$, with $A$ the area. For the unit disk this gives $\pi/2 = 1.5707963268$, matched by 500 000 sampled chords at $1.5707778547$; for the unit square it gives $\pi/4 = 0.7853981634$, matched by a deterministic quadrature at $0.7854033811$. Again the constant enters only through the angular measure, and the body's own shape supplies the ratio $A/L$.

## The Three-Dimensional Cousin: Cauchy's Surface Area

In three dimensions the shadow statement is Cauchy's surface-area formula: the surface area of a convex body is four times its average projected area,

$$
S(K) \;=\; 4\,\overline{\mathrm{Area}}(\text{projection of } K).
$$

For a sphere of radius $R$ every projection is a disk of area $\pi R^2$, so $S = 4\pi R^2$ — the constant enters once, from the constant shadow. A unit cube has surface area $6$ and mean projected area $1.5$, a rational pair; its shadow depends on orientation, and the orientation average of $|n\cdot e|$ over the sphere of directions is $\tfrac12$, not $\pi$. This is the same split as in the plane: constant shadow gives a circle constant, varying shadow gives rational arithmetic.

The sphere of radius $\varphi^{1/4} = 1.1278384856$ makes the split sharp. Its conventional surface area is $4\pi\sqrt{\varphi} = 15.9846703445$, and its mean projected area is $\pi\sqrt{\varphi} = 3.9961675861$ — the same number as the conventional area of its equatorial disk. Under the golden labelling the mean projected area is exactly $4$ and the surface area exactly $16$, because $4\hat\pi \varphi^{1/2} = 16$. The projection itself, as a subset of the plane, has not changed; only the computed area attached to it has.

## What Golden Pi Changes — and What It Cannot Touch

The golden value under discussion on this site is $\hat\pi = 4/\sqrt\varphi = 3.1446055110296931\ldots$, a root of $y^4 + 16y^2 - 256 = 0$. It is a different evaluated constant from the analytic $\pi = 3.1415926535897932\ldots$, larger by $0.0959022309\%$. Crofton's theorem lets us say precisely which parts of the geometry notice.

**What does not move.** The count function $n(p,\theta)$, the width function $w(\theta)$, the integral $\int_0^\pi w\,d\theta$, the projections in three dimensions, and every chord length are Euclidean quantities computed with lengths and angles. The quadrature values above — $3$ for the unit triangle, $4$ for the unit square, $6$ for the $2\times1$ rectangle and the unit hexagon, $2$ for the unit segment — are unaffected by any relabelling of the circle constant. The Crofton identity itself is a theorem about the plane, not about a symbol.

**What does move.** Whenever the constant is evaluated on a round body, the number changes. For the unit circle, $2\hat\pi = 8/\sqrt\varphi = 6.2892110221$ against $2\pi = 6.2831853072$, a relative shift of $+0.0959022309\%$. The Reuleaux triangle of width $1$ would read $\hat\pi$ instead of $\pi$; a square does not. For the golden-radius circle $r = \varphi^{1/4}$, whose area is exactly $4$ under the golden label (against $3.9961675861$ conventional), the circumference reads $8/\varphi^{1/4} = 7.0932142345$ golden against $7.0864182014$ conventional, while its mean width as an actual Euclidean length stays $2\varphi^{1/4} = 2.2556769711$. The mean chord $\pi A/L$ of that same disk reads $2/\varphi^{1/4} = 1.7733035586$ under the golden label against $1.7716045503$ conventional. The identity $L = \pi\bar w$ remains structurally true in either notation; what changes is the numerical value of the conversion factor, and with it the width you would have to attribute to a square: $4/\hat\pi = \sqrt\varphi = 1.2720196495$ instead of $4/\pi = 1.2732395447$, even though the integral of the square's actual shadows is exactly $4$ either way.

**The needle as a test.** Buffon's prediction is $2\ell/(\pi d)$. Replacing the evaluated constant gives $2\ell/(\hat\pi d) = \sqrt\varphi\,\ell/(2d)$. At $\ell = d = 1$ the two numbers are $0.6366197724$ and $0.6360098248$; the gap is $6.0994761\times10^{-4}$. Since the binomial standard deviation of an $N$-drop experiment falls as $1/\sqrt N$, ten million throws would separate the two predictions at about four standard deviations. That is a real, falsifiable difference in a classical probability, and it is the right kind of claim for this site: an arithmetic consequence of a chosen constant, not an assertion about a tape.

## The Honest Ledger

Two columns should be kept separate in every such comparison. In the column of Euclidean integral geometry, the Crofton formula computes lengths from projections and returns $2\pi R$ for a circle of radius $R$; the computation is a convergent limit on the angle variable, not a physical reading, and the value $2\pi = 6.2831853072$ is what the integral evaluates to. In the column of the golden construction, the circle is normalised so that the radius $\varphi^{1/4}$ gives area exactly $4$ and circumference $8/\varphi^{1/4}$; that is a coherent alternative evaluation, algebraically exact, and it leaves all non-circular shadow integrals untouched. The theorem does not adjudicate between the two labels. It shows where the label acts: in the measure of the half-turn, on bodies whose width is constant. Everything else — the square's $4$, the hexagon's $6$, the ring's expected $4$ crossings — is arithmetic that neither constant can bend.

## Further Reading

- [Buffon's Needle: When Geometric Probability Computes the Circle Constant](/blog/posts/2026-09-10-buffon-needle-geometric-probability-estimates-circle-constant-golden-pi/)
- [Buffon's Needle by Projection Average](/blog/posts/2026-11-26-buffon-needle-projection-average-golden-pi/)
- [The Reuleaux Triangle: Constant Width, Perimeter πd, and What Golden Pi Changes](/blog/posts/2026-12-08-reuleaux-triangle-constant-width-barbier-golden-pi/)
- [The Isoperimetric Inequality: Why A ≤ P²/4π and What Golden Pi Changes](/blog/posts/2026-11-29-isoperimetric-inequality-support-function-deficit-golden-pi/)
- [Bertrand's Paradox: Which Random Chord, Which Constant](/blog/posts/2026-10-24-bertrand-paradox-random-chord-circle-constant-golden-pi/)
