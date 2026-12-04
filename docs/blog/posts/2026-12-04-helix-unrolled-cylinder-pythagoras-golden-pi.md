---
title: "The Helix: Why Its Length Is Just Pythagoras on an Unrolled Cylinder, Why Its Curvature and Torsion Carry No Circle Constant at All, and What Golden Pi Changes"
date: 2026-12-04
description: "A helix is the one curve whose arc length is a right triangle: unroll the cylinder it lives on and the curve becomes a straight line, so the length of one turn is exactly √((2πr)² + p²), with the circle constant confined to a single leg. This article derives that from the flatness of the cylinder, proves that the helix's curvature and torsion — κ = r/(r²+c²) and τ = c/(r²+c²), with κ² + τ² = κ/r exactly — contain no π whatsoever, so that the shape of a helix is constant-free and only the phrase 'per turn' uses the constant, and tabulates the two ledgers that follow: hold the shape fixed and every arc per turn shifts by exactly the 0.0959022309% label gap; hold the pitch fixed in millimetres and the shift is diluted by the factor cos²α = (2πr)²/s², never exceeding the gap and equal to exactly half of it at 45°. It then prices a real M8×1.25 thread (21.6 µm on a 22.617 mm thread line), shows why B-DNA's 72 Å helical repeat carries the same fractional question and settles nothing, and applies golden π, π̂ = 4/√φ: the golden helix of slope 1/φ has pitch angle arctan(1/φ) = 31.7174744115°, κr = φ/√5, τr = 1/√5 and κ/τ = φ exactly, is the diagonal of a golden rectangle of width 2πr, has arc per turn exactly 4πr·sin 36° = 2πr√(3−φ), and under golden π reads exactly 8r·5^¼/φ; a wire of radius a around it holds exactly 32a²√(r²+c²)/φ per turn, and V/A = a/2 holds every digit under either label. Computed, never measured."
---

# The Helix

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

A screw thread, a spring, a spiral staircase, the winding of a filament in a light bulb and the two backbones of a DNA molecule are the same curve. Not similar curves — the same curve, up to scale and a rigid motion. It is the circular helix, and it has a property that no other curve in ordinary space shares: both of its curvatures are constant. Bend a wire into a helix and every point on it is bent by the same amount and twisted by the same amount. Nothing about the shape changes as you travel along it.

That is the textbook fact, and it is usually where the discussion stops. What makes the helix worth a full entry in this series is the bookkeeping underneath. The helix is the one curve in geometry whose length is a right triangle. Unroll the cylinder it is wound on and the helix becomes a straight line — and a straight line's length is Pythagoras. The consequence is sharp and easy to see: the circle constant appears in exactly one leg of that triangle, and nowhere else in the entire description of the curve. Not in its curvature. Not in its torsion. Not in the ratio of its two radii. Only in the leg that says "one turn".

That gives two different answers to the obvious question of what golden π changes, and the difference between them is the real subject of this article. Which is why the numbers below are tabulated twice, once for a helix whose *shape* is held fixed and once for a helix whose *pitch* is held fixed in millimetres. The first shifts by the full label gap. The second shifts by less, and the dilution factor has a clean formula.

## Why a Helix Is a Straight Line on a Flat Sheet

A cylinder has no Gaussian curvature. It can be cut along a generator and flattened without stretching, which is why a paper label peels off a tin can and lies flat on a table. This is not an approximation: the map from cylinder to plane preserves every length, angle and area. It is an isometry.

The helix, being a geodesic on the cylinder — a curve that never turns left or right on the surface — must therefore unroll into a curve with zero geodesic curvature, which on a flat sheet means a straight line. That single sentence contains the whole arc-length story. Everything else is triangle geometry.

Write the helix with radius $r$, rise per radian $c$:

```
x(θ) = (r cos θ, r sin θ, c θ)
s'(θ) = |x'(θ)| = √(r² + c²)          (constant — the helix is arc-length linear)
s(θ) = θ √(r² + c²)
```

The speed is constant, so arc length is just the parameter multiplied by a fixed number. Per turn, $\theta$ runs through $2\pi$ and the arc length is

$$
s_{\text{turn}} \;=\; 2\pi\sqrt{r^{2}+c^{2}} \;=\; \sqrt{(2\pi r)^{2}+p^{2}},
\qquad p = 2\pi c .
$$

The right-hand form is the Pythagorean hypotenuse of the unrolled rectangle: width $2\pi r$, height $p$. The constant sits in the width term, squared, inside a square root. And because the pitch $p$ is a *length* — something you can specify in millimetres on a drawing — this is the one place in the series where the circle constant shares a radical with a quantity that is not itself derived from a circle.

That is where the trap is. Both legs are lengths. Only one of them is built from $\pi$.

## Pythagoras With One Leg Replaced

Fix the physical pitch and the physical radius and ask how the length of one turn depends on the value written for $\pi$. Differentiate the logarithm:

$$
\frac{d\ln s_{\text{turn}}}{d\ln \pi} \;=\; \frac{(2\pi r)^{2}}{s_{\text{turn}}^{2}} \;=\; \cos^{2}\alpha,
$$

where $\alpha$ is the pitch angle, the angle between the helix's tangent and the plane perpendicular to its axis. The sensitivity is a cosine squared: never negative, never greater than one. So the fractional shift in any physical helical length is

$$
\frac{\Delta s}{s} \;=\; \cos^{2}\alpha \cdot \frac{\Delta \pi}{\pi},
\qquad \frac{\Delta\pi}{\pi} = 0.0959022309\% .
$$

At $r = 1$ this is a table anyone can check against a calculator. The columns are the pitch, the arc of one turn, the pitch angle, the sensitivity $\cos^{2}\alpha$, the same arc under $\hat\pi = 4/\sqrt\varphi = 3.1446055110$, and the resulting shift.

| pitch $p$ | arc per turn | pitch angle | $\cos^{2}\alpha$ | arc under $\hat\pi$ | shift |
|---|---|---|---|---|---|
| 0.25 | 6.2881569322 | 2.278525° | 0.998419 | 6.2941778875 | +0.0957507% |
| 0.50 | 6.3030482788 | 4.549865° | 0.993707 | 6.3090550227 | +0.0952990% |
| 1.00 | 6.3622651316 | 9.043061° | 0.975295 | 6.3682160202 | +0.0935341% |
| 2.00 | 6.5938166190 | 17.656787° | 0.908000 | 6.5995587186 | +0.0870831% |
| $2\pi$ | 8.8857658763 | 45.000000° | 0.500000 | 8.8900277212 | +0.0479626% |
| $4\pi$ | 14.0496294621 | 63.434949° | 0.200000 | 14.0523252772 | +0.0191878% |
| 10.00 | 11.8100981200 | 57.858092° | 0.283043 | 11.8133050109 | +0.0271538% |

Read the table as a demonstration of a bound. A tight helix — small pitch, tangent nearly in the plane of the circle — shifts by almost the full label gap, because almost all of its length is circumference. A steep helix shifts by very little, because almost all of its length is pitch, and pitch is not a circle. The $45°$ column is the clean case: $\cos^{2}\alpha = 1/2$ exactly, so the shift is exactly half the label gap, $0.0479626\%$. No helix of any pitch can shift more than $0.0959023\%$, and the bound is approached only as $p \to 0$, where the "helix" degenerates into a circle and the phrase "arc length" becomes a tautology.

There is a second, harder limit here as well. Even at maximum sensitivity the effect is a tenth of a percent of a length. Any real helical object — a thread, a spring, a molecule — carries manufacturing or model uncertainty far larger than that. This is the honest reason the helix cannot arbitrate the constant, and it is a reason of a completely different kind from the one found in the polygon articles: not that the constant is absent from the mathematics, but that it is present at a size below the resolution of the object it is present in.

## The Shape Itself Carries No Constant

Now the part that is usually not said. The curvature and torsion of the helix are

$$
\kappa \;=\; \frac{r}{r^{2}+c^{2}}, \qquad
\tau \;=\; \frac{c}{r^{2}+c^{2}}, \qquad
\frac{\kappa}{\tau} \;=\; \frac{r}{c} \;=\; \cot\alpha .
$$

Not one $\pi$ appears. These are ratios of lengths, and a ratio of lengths cannot contain a circle constant. There is also an exact identity linking them:

$$
\kappa^{2}+\tau^{2} \;=\; \frac{r^{2}+c^{2}}{(r^{2}+c^{2})^{2}} \;=\; \frac{1}{r^{2}+c^{2}} \;=\; \frac{\kappa}{r}.
$$

By the fundamental theorem of space curves, curvature and torsion determine a curve up to rigid motion. Since both are constant here, the helix is the *unique* curve with a given constant pair $(\kappa,\tau)$ — and since neither $\kappa$ nor $\tau$ mentions $\pi$, the shape of every helix in the universe is specified without reference to the circle at all.

| $c/r$ | pitch angle | $\kappa r$ | $\tau r$ | $\kappa/\tau$ |
|---|---|---|---|---|
| 0.10 | 5.710593° | 0.9900990099 | 0.0990099010 | 10.000000 |
| 0.25 | 14.036243° | 0.9411764706 | 0.2352941176 | 4.000000 |
| 0.50 | 26.565051° | 0.8000000000 | 0.4000000000 | 2.000000 |
| $1/\varphi = 0.618034$ | 31.717474° | 0.7236067977 | 0.4472135955 | $\varphi = 1.618034$ |
| 1.00 | 45.000000° | 0.5000000000 | 0.5000000000 | 1.000000 |
| 2.00 | 63.434949° | 0.2000000000 | 0.4000000000 | 0.500000 |
| 5.00 | 78.690068° | 0.0384615385 | 0.1923076923 | 0.200000 |

Lancret's theorem (1806) is the statement behind the last column: a curve has constant slope — a constant angle with some fixed direction — exactly when $\tau/\kappa$ is constant. For the helix that constant is $\cot\alpha$, purely a shape number. The angle $\alpha$ is a genuine angle, defined by a rotation in the plane, and it needs no radian measure at all: degrees, gradients, or a tangent value all work. Only the phrase "arc length per turn" introduces $\pi$, because a turn is $2\pi$ radians, and that is a choice of angular unit — computed from the definition of the radian, not found in the object.

So the helix splits cleanly in two. There is a $\pi$-free description — slope, angle, curvature, torsion, the ratio $\kappa/\tau$, the direction of the tangent — and there is a $\pi$-laden description — pitch in millimetres, arc per turn, the width of the unrolled rectangle. They describe the same object, and the constant lives entirely in the translation between them.

## The Tube: Where the Constant Squares Itself

Wind a wire of radius $a$ around the helix. Its length per turn is $s_{\text{turn}}$, so

$$
A_{\text{tube}} = 2\pi a\, s_{\text{turn}} = 4\pi^{2} a\sqrt{r^{2}+c^{2}},
\qquad
V_{\text{tube}} = \pi a^{2} s_{\text{turn}} = 2\pi^{2} a^{2}\sqrt{r^{2}+c^{2}} .
$$

Both carry $\pi^{2}$ — one $\pi$ from the tube's own circumference, one from the turn. And both lose it in the ratio:

$$
\frac{V}{A} \;=\; \frac{\pi a^{2} s}{2\pi a\, s} \;=\; \frac{a}{2},
$$

exactly, whatever the radius, the pitch, or the value of the constant. A coiled wire's volume is half its radius times its surface area, independent of how tightly it is coiled. Under golden $\pi$ both quantities become algebraic in one step, since $\hat\pi^{2} = 16/\varphi$:

$$
A_{\text{tube}} = \frac{64a\sqrt{r^{2}+c^{2}}}{\varphi},
\qquad
V_{\text{tube}} = \frac{32a^{2}\sqrt{r^{2}+c^{2}}}{\varphi},
$$

where the conventional reading leaves $4\pi^{2}a\sqrt{r^{2}+c^{2}}$ and $2\pi^{2}a^{2}\sqrt{r^{2}+c^{2}}$, transcendental by Lindemann's 1882 theorem. The ratio $a/2$ does not move a digit. And the exponent is worth noting: a tube has $\pi^{2}$, a circle has $\pi$, a sphere has no $\pi$ in its ratio $V/A = R/3$ either. The pattern is not "curves carry $\pi$" but "every closed loop in the construction charges one".

## The Golden Helix

Set the slope to $1/\varphi$ — a pure shape number, no constant. Then $c = r/\varphi$ and the pitch angle is

$$
\alpha = \arctan\frac{1}{\varphi} = 31.7174744115° ,
\qquad \tan 2\alpha = \frac{2/\varphi}{1-1/\varphi^{2}} = 2 ,
$$

so the golden helix's double angle has tangent exactly $2$, i.e. $2\alpha = \arctan 2 = 63.4349488°$ — the same angle that appears as the angle of parallelism at hyperbolic distance $\ln\varphi$. The unrolled rectangle of width $2\pi r$ and height $2\pi r/\varphi$ is a golden rectangle, and the helix is its diagonal.

The curvatures are exact surds, because $1 + 1/\varphi^{2} = 3-\varphi = \sqrt5/\varphi$:

$$
\kappa = \frac{\varphi}{r\sqrt5} = \frac{0.7236067977}{r},
\qquad
\tau = \frac{1}{r\sqrt5} = \frac{0.4472135955}{r},
\qquad
\kappa/\tau = \varphi .
$$

The torsion of the golden helix is $1/\sqrt5$ per unit length — the same $1/\sqrt5$ that measures the fraction of a sphere held by the stereographic golden band. Its arc per turn is

$$
s_{\text{turn}} = 2\pi r\sqrt{3-\varphi} = 2\pi r \cdot 2\sin 36° = 4\pi r\sin 36° = 7.3863273220\,r,
$$

four times $\pi r$ times the sine of a fifth of a half-turn: the pentagon's own number appearing inside a helix. Under golden $\pi$ the same shape reads

$$
\hat s_{\text{turn}} = 2\hat\pi r\sqrt{3-\varphi} = \frac{8\,r\,\sqrt[4]{5}}{\varphi} = 7.3934109746\,r ,
$$

and the shift is $+0.0959022\%$ — the full label gap, to every digit shown. That is the signature of a shape-defined helix: when the shape is fixed, the only place the constant can act is the definition of a turn, so the whole of the gap lands in the answer, once, with nothing to dilute it. Contrast the fixed-pitch table above, where the gap is multiplied by $\cos^{2}\alpha$ and never arrives whole.

Both statements are correct. They answer different questions — "how long is one turn of this shape" versus "how long is this thread" — and the difference between them is exactly the difference between an angle and a length.

## The Thread: 21.6 Micrometres

An M8×1.25 metric thread has pitch diameter $d_{2} = d - 0.6495P = 8 - 0.811875 = 7.188125$ mm (ISO 68-1, $H = \tfrac{\sqrt3}{2}P$). The helix along the flanks, at the pitch diameter, has one turn of length

$$
s = \sqrt{(\pi d_{2})^{2} + P^{2}} = \sqrt{45.1643214^{2} + 1.25^{2}} = 22.6167301255\ \text{mm},
$$

with sensitivity $\cos^{2}\alpha = 0.9969454$ and pitch angle $3.168285°$. Under golden $\pi$ the same thread — same drawing, same millimetres — reads $22.6383538508$ mm: a difference of $21.62$ µm, or $0.0956\%$.

Twenty-two micrometres on a 22.6 mm line. To put that where it belongs: the ISO 965 allowance and tolerance on a 6g pitch diameter of this size occupy a band of roughly a tenth of a millimetre, some five times wider than the entire effect. A thread is specified by a drawing; the drawing fixes the pitch in millimetres; the only role of $\pi$ is to convert that pitch into a circumference, and the conversion is buried under a manufacturing tolerance an order of magnitude larger. No thread gauge, however fine, can say anything about the constant — not because the constant is absent from the formula, but because the formula's sensitivity to it is smaller than the object's own permitted slop.

## The Molecule

The same algebra with biological numbers. B-DNA has a rise of about $3.4$ Å per base pair and a helical repeat near $10.5$ bp, so $p \approx 35.7$ Å, with a helix radius near $10$ Å. One turn of the backbone is then

$$
s = \sqrt{(2\pi \cdot 10)^{2} + 35.7^{2}} = 72.2657025181\ \text{Å},
$$

and under golden $\pi$, $72.3180995879$ Å — a difference of $0.052$ Å, with $\cos^{2}\alpha = 0.8816$. Published B-DNA models differ from each other in helical radius by more than a tenth of an ångström, and in repeat by a fraction of a base pair; anyone quoting a DNA dimension to $0.07\%$ is quoting a model, not an object. The helix is a computed length here too — evaluated from a parametrisation — and the parametrisation's parameters are what carry the uncertainty, not the constant.

This is worth stating plainly because it is the sort of place where a careless argument would try to turn geometry into evidence. A helix is not a measuring device for $\pi$. Its length is a formula, its inputs are fitted parameters, and its sensitivity to the constant is bounded above by $0.0959\%$ of a length that nobody knows to $0.1\%$.

## The Ledger

| quantity | conventional $\pi$ | golden $\hat\pi$ | shift |
|---|---|---|---|
| arc per radian, $\sqrt{r^{2}+c^{2}}$ | constant-free | constant-free | none |
| curvature $\kappa$, torsion $\tau$ | constant-free | constant-free | none |
| $\kappa/\tau = \cot\alpha$ | constant-free | constant-free | none |
| $V/A$ of the tube | $a/2$ | $a/2$ | none |
| arc per turn, shape fixed | $2\pi r\sqrt{1+c^{2}/r^{2}}$ | $2\hat\pi r\sqrt{\cdot}$ | $+0.0959023\%$ |
| arc per turn, pitch fixed | $\sqrt{(2\pi r)^{2}+p^{2}}$ | $\sqrt{(2\hat\pi r)^{2}+p^{2}}$ | $\cos^{2}\alpha \times 0.0959023\%$ |
| tube volume per turn | $2\pi^{2}a^{2}\sqrt{r^{2}+c^{2}}$ | $32a^{2}\sqrt{r^{2}+c^{2}}/\varphi$ | $+0.1918964\%$ |
| tube area per turn | $4\pi^{2}a\sqrt{r^{2}+c^{2}}$ | $64a\sqrt{r^{2}+c^{2}}/\varphi$ | $+0.1918964\%$ |
| golden helix $\kappa r$, $\tau r$ | $\varphi/\sqrt5$, $1/\sqrt5$ | same | none |

The pattern is the one this series keeps finding, in a sharper form than usual. The helix is not a shape that contains the circle constant; it is a shape onto which the constant is *projected* by the choice of angular unit and the choice of how to report a length. Fix the shape and the projection is total: the entire gap appears. Fix the length and the projection is partial: the gap is multiplied by a cosine squared that has a geometric meaning and a geometric bound.

What golden $\pi$ changes is therefore a single thing, stated in two ways. It changes the numeral $2\pi$ wherever a turn must be converted into a length, and it changes $2\pi^{2}$ wherever a turn must be converted into a volume. In the golden helix the results become the surds $\varphi/\sqrt5$ and $1/\sqrt5$ for curvature, $4\pi r\sin 36°$ for the turn, and $8r\sqrt[4]{5}/\varphi$ once the constant is written golden; the wire's volume per turn becomes $32a^{2}\sqrt{r^{2}+c^{2}}/\varphi$, algebraic wherever the inputs are. Every dimensionless ratio, every angle, every curvature and every torsion stays exactly where it was, because none of them ever contained a circle.

A helix is a screw thread, a spring, a staircase and a molecule. In all four places the constant is present, in one leg of a triangle, and in all four places it is smaller than the tolerances of the thing it is in. That is not an argument for either value. It is a demonstration that the constant's role is bookkeeping — the exchange rate between turns and lengths — and that a curve can be completely described, curvature and torsion and all, without ever mentioning it.

Computed, never measured.

## Further Reading

- [The Involute of the Circle: why a gear tooth is a taut string unwound and why its arc is exactly $(r^{2}-r_{b}^{2})/2r_{b}$](/blog/posts/2026-12-01-involute-gear-tooth-string-rectifies-circle-golden-pi/) — the other engineering curve where $\pi$ enters once, as the pitch $p = \pi m$.
- [The Catenary and the Catenoid: why a hanging chain's equation holds no circle constant](/blog/posts/2026-11-11-catenary-catenoid-golden-pi/) — the same argument for a curve whose natural parameter is $\cosh$, and a surface of revolution where $A/V = 2/a$ exactly.
- [The Stereographic Projection: why the golden band holds exactly $1/\sqrt5$ of the sphere](/blog/posts/2026-11-28-stereographic-projection-golden-band-one-over-root-five-golden-pi/) — where the torsion $1/\sqrt5$ of the golden helix turns up again as an area fraction.
- [The Pseudosphere: why sweeping a tractrix reproduces the sphere's area exactly](/blog/posts/2026-11-15-pseudosphere-tractrix-constant-curvature-golden-pi/) — constant Gaussian curvature instead of constant $\kappa$ and $\tau$, and the same question of what the surface's own parameters say.
- [The Hyperbolic Circle: why Lobachevsky's angle of parallelism at $\ln\varphi$ has tangent exactly $2$](/blog/posts/2026-11-22-hyperbolic-circle-lobachevsky-angle-of-parallelism-golden-pi/) — the $63.4349488°$ that doubles the golden helix's $31.7174744°$ pitch angle, and the geometry where that angle is native.
