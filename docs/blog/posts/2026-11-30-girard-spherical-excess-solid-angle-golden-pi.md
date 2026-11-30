---
title: "Girard's Theorem: Why a Spherical Triangle's Area Is Its Angle Sum Minus Half a Turn, Why the Excess Is a Defect and Not a Measurement, and What Golden Pi Changes"
date: 2026-11-30
description: "On a sphere a triangle's angles always sum to more than a straight line, and the surplus is the area: Girard's theorem says K = R²(A + B + C − π), so a surveyor's triangle with angles 68°, 67° and 68° encloses 3.14% of the sphere. This article derives the law from the lune — two half great circles at angle A cut out 2R²A, a fixed fraction A/2π of the sphere — then sums three lunes to get the theorem with every factor accounted for, verifies it numerically against the solid-angle formula for an octant, a scalene triangle and a symmetric one (residuals at 10⁻¹⁶), shows the excess collapsing to the planar value √3/4·a² as the side shrinks (0.4335547 at a = 0.1 against the limit 0.4330127), tabulates the angle sums of a triangle against the fraction of the sphere it holds, and collects Descartes' angular defect, where every Platonic solid pays exactly 4π no matter its shape. The golden line is then drawn twice: a lune of the golden angle 2π/φ² = 137.5077640500° holds exactly 1/φ² = 0.3819660113 of the sphere, and the equilateral spherical triangle with side arccos(1/φ) = 51.8272923730° has angles arccos(1/φ²) = 67.5444848014°, sum 202.6334544043°, excess 0.3950283004543 and area 0.3950283004543R² — both exact algebraic statements, not fits. Under Golden Pi (π̂ = 4/√φ = 3.144605511…) every angle numeral scales by π̂/π = 1.0009590223, so the theorem reads K = R²(A′ + B′ + C′ − π̂) and every spherically enclosed area moves by the same +0.0959022309%: the octant becomes exactly 2R²/√φ = 1.5723027555R², the golden lune exactly 16R²/(φ²√φ) = 4.8045296960R², the whole sphere 16R²/√φ = 12.5784220441R² — algebraic where 4πR² is transcendental — while every fraction of a turn, every excess in degrees and the geodesist's 196.784 km² per arcsecond do not move a digit. Computed, never measured."
---

# Girard's Theorem

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Take a surveyor to a flat field and hand him a triangle. His three angles will sum to 180°. Take the same surveyor to the surface of the Earth and hand him a triangle whose sides are three arcs of great circles — the shortest paths, the routes a string would take pulled taut over the globe — and his angles will sum to something larger. Not slightly larger, and not by an amount that has to be blamed on the instruments: larger by exactly the area of the triangle divided by the square of the radius.

That is Girard's theorem, and it is the cleanest statement in all of geometry of what curvature does to triangles. A sphere cannot hold a planar triangle. Its triangles are fattened, and the fattening is the area.

The theorem is usually printed as

$$ K = R^{2}\,(A + B + C - \pi), $$

where $K$ is the area enclosed by the three geodesics, $R$ the radius, and $A, B, C$ the three interior angles in radians. The bracket is called the **spherical excess**, and the first thing to notice about it is that it is an *angle*. Area, on a sphere, is measured in units of angle times area-per-angle: $R^{2}$ converts the one into the other. There is no separate area formula here, no integration, no appeal to a surface element. One pure angle, multiplied by one square of a length.

The second thing to notice is that the constant appears exactly once, as the baseline of a triangle's angles — the half-turn — and that it appears because a planar triangle's angles sum to a half-turn and not because a sphere has anything to do with $\pi$ at all.

## The Lune: One Circle's Worth of Angle

Before the triangle, the lune — the region between two half great circles that meet at two antipodal points. Such a pair of half-circles divides the sphere into two wedges whose bounding angle at the pole is $A$, and the wedge is nothing but a slice: it holds the same fraction of the sphere's area as its angle holds of a full turn. With the sphere's area $4\pi R^{2}$,

$$ A_{\text{lune}} = \frac{A}{2\pi}\cdot 4\pi R^{2} = 2R^{2}A . $$

The $\pi$ cancels in the multiplication, and what is left is exact and $\pi$-free: a lune's area is twice the square of the radius times its angle, in whatever unit the angle is written — provided the same unit is used in the fraction. Written as a fraction of the sphere the coefficient is $A/2\pi$, which is the honest and only place the circle constant can enter a sphere's bookkeeping.

| Lune angle | Area at $R = 1$ | Fraction of the sphere | Fraction of a turn |
|---|---|---|---|
| 30° | 1.0471975512 | 1/12 | 1/12 |
| 45° | 1.5707963268 | 1/8 | 1/8 |
| 60° | 2.0943951024 | 1/6 | 1/6 |
| 90° | 3.1415926536 | 1/4 | 1/4 |
| 120° | 4.1887902048 | 1/3 | 1/3 |
| 137.5077640500° | 4.7999264595 | 0.3819660113 | — |
| 180° | 6.2831853072 | 1/2 | 1/2 |

The column of fractions is exact at every row, and the fractions are quarter, third, sixth of the sphere — turn arithmetic, not circle arithmetic. The half-turn lune is a hemisphere, which is the sanity check the whole theorem stands on.

## Summing the Lunes

Now put a spherical triangle on the sphere and extend its three sides to full great circles. Each pair of sides, extended, bounds a lune whose angle is the triangle's corresponding angle. So the three lunes of angles $A$, $B$ and $C$ have total area

$$ 2R^{2}(A + B + C). $$

Cover the sphere with those three lunes and count what each patch of surface is covered by. The triangle itself is covered three times — once by each lune. Its antipodal image, the congruent triangle on the far side, is also covered three times. Every other point of the sphere is covered exactly once. Since the three lunes together are exactly two copies of the sphere's area $4\pi R^{2}$ of coverage,

$$ 2R^{2}(A+B+C) = 4\pi R^{2} + 4K, $$

because the triangle and its antipode together are each over-counted by two. Divide by $2R^{2}$ and the theorem falls out:

$$ K = R^{2}(A + B + C - \pi). $$

Nothing was assumed. No integral was evaluated, no limit taken. The area of a curved triangle came out of counting how many times a point is covered, which is why the result is exact for every triangle on every sphere and not a small-triangle approximation.

Check it against the solid angle formula, which knows nothing of angles at all — it takes the three vertex vectors, projects the spherical triangle onto the unit sphere, and returns a number:

```python
import math
def area(v1, v2, v3):
    a, b, c = (normalise(v) for v in (v1, v2, v3))
    return 2 * math.atan2(abs(dot(a, cross(b, c))),
                          1 + dot(a, b) + dot(b, c) + dot(c, a))

# octant: (1,0,0), (0,1,0), (0,0,1)
#   angles 90°, 90°, 90°  ->  sum 270°, excess 90° = 1.5707963268
#   returns                            1.5707963268   residual  0.0

# scalene: (1,.3,.2), (.1,1,.4), (.2,.1,1)
#   angles 68.620°, 75.649°, 73.367°  ->  sum 217.6360722293°
#   excess 0.6568733779  returns       0.6568733779   residual -1.1e-16
```

Two independent routes to the same number, one passing through the angles and one through the solid angle, agreeing to the last bit a double can hold. This is what a theorem looks like when it is checked rather than trusted.

## The Excess Is a Defect, Not a Measurement

Girard's bracket is a *defect*: the amount by which a sphere's triangle fails to be flat. Flatness would be $A+B+C = \pi$; the sphere adds $E = A+B+C-\pi$, and $E$ is zero only when the triangle is a point. Because the defect is additive across a subdivision — split a spherical triangle with a geodesic and the two excesses add to the original, since the two new angles at the split point sum to a straight angle and cancel — the excess behaves like a charge that cannot be created or destroyed by cutting. That additivity is the whole reason it is the area, up to the constant $R^{2}$.

The planar limit is the test. For an equilateral spherical triangle of side $a$ on the unit sphere, the spherical law of cosines gives the angle through

$$ \cos A = \frac{\cos a - \cos^{2} a}{\sin^{2} a}, $$

and the area is $E = 3A - \pi$. Small $a$ should reproduce the plane, where the area is $\tfrac{\sqrt3}{4}a^{2}$ and the excess therefore tends to $\tfrac{\sqrt3}{4}a^{2}$ — coefficient $0.4330127019$.

| Side $a$ (rad) | Angle $A$ | Excess $E$ | $E/a^{2}$ | Fraction of sphere |
|---|---|---|---|---|
| 0.1 | 60.082803° | 0.0043355469 | 0.433554691 | 0.000345012 |
| 0.5 | 62.134327° | 0.1117530927 | 0.447012371 | 0.008893029 |
| 1.0 | 69.465165° | 0.4955948957 | 0.495594896 | 0.039438189 |
| 1.2 | 74.574902° | 0.7631400632 | 0.529958377 | 0.060728757 |
| 1.5 | 86.212052° | 1.3724598225 | 0.609982143 | 0.109216882 |
| $\pi/2$ | 90.000000° | 1.5707963268 | 0.636619772 | 0.125 |

At $a = 0.1$ the ratio sits at $0.4335547$, within $0.13\%$ of $\sqrt3/4$ and closing as $a^{2}$ falls; the residual is the curvature correction, and it is not noise. At the far end, $a = \pi/2$ is the octant, and the ratio becomes exactly $2/\pi = 0.6366197724$ — the octant is the eighth of the sphere, and $E/a^{2}$ there is nothing but the constant rearranged. The table is the theorem's whole argument in one sweep: the defect *is* the curvature, and it is invisible at laboratory scale only because a surveyor works on a patch whose excess is buried under the instrument's own error.

## Every Polyhedron Pays the Same 4π

The same defect shows up in flat-faced form, and there it lands somewhere the shape cannot avoid. At a vertex of a polyhedron, the face angles occupy less than a full turn, and the shortfall — Descartes' angular defect — is the discrete curvature concentrated at that point. Sum the defects over every vertex:

| Solid | Vertices | Faces | Edges | Total defect | Defect per vertex |
|---|---|---|---|---|---|
| tetrahedron | 4 | 4 | 6 | $4\pi = 12.5663706144$ | $\pi$ |
| cube | 8 | 6 | 12 | $4\pi$ | $\pi/2$ |
| octahedron | 6 | 8 | 12 | $4\pi$ | $2\pi/3$ |
| dodecahedron | 20 | 12 | 30 | $4\pi$ | $\pi/10$ |
| icosahedron | 12 | 20 | 30 | $4\pi$ | $\pi/3$ |

Every one of the five Platonic solids pays exactly $4\pi$, the sphere's total curvature, however differently its corners are cut. The reason is Euler's $\chi = V - E + F = 2$: the total defect is $2\pi\chi$, a topological invariant, and a tetrahedron cannot spend its curvature more cheaply than a dodecahedron can. The constant is not a property of the shape at all. It is what remains of a half-turn after all the sharing-out is accounted for, and any attempt to argue about how big $\pi$ is from the *shape* of a polyhedron runs straight into the fact that the shape cancels.

## Where the Constant Actually Sits

Write Girard's law in turns and the constant falls out of the formula entirely. A full turn is $2\pi$ radians, the sphere's area is $4\pi R^{2} = (2\pi R^{2})$ turns' worth, and

$$ \frac{K}{4\pi R^{2}} = \frac{A+B+C}{2\pi} - \frac{1}{2} . $$

Every quantity on the right is a fraction of a turn. A triangle with angle sum 181° holds $1/720$ of the sphere; 200° holds $20/720$; 270° holds $90/720 = 1/8$. Those fractions are exact and contain no constant whatsoever. The numeral in front of them is $1/(2\pi)$ only because we chose to graduate the circle in $2\pi$ parts. The theorem's geometry is turn arithmetic; only its *labelling* touches $\pi$.

This is worth being blunt about, because the two are constantly confused. Girard's theorem does not compute the ratio of a circumference to a diameter, and no observation of a spherical triangle can decide what that ratio is. The theorem consumes a value for the half-turn and returns an area. Substitute a different value for the half-turn and every numeral stating an angle moves — the geometry does not, and the fractions of a turn do not. Any experiment that claims to adjudicate the circle constant through a spherical excess is really comparing two sets of numerals, not two geometries.

The other place the constant hides is geodesy, and it hides profitably. On a sphere of radius 6371 km, one arcsecond of excess corresponds to

$$ K = R^{2}E = (6.371\times10^{6})^{2}\times\frac{\pi}{180\times3600} = 196.7841326812\ \text{km}^{2}, $$

so an equatorial survey network spanning a few thousand square kilometres accumulates arcseconds of excess that must be subtracted before the planar trigonometry will close. That is Girard's theorem doing real work: the correction is not optional, and its size is set by the area, not by any doubt about the constant.

## A Golden Triangle on the Sphere

Two constructions on the sphere land exactly on the golden ratio, and neither is a fit.

**The golden lune.** Take the lune whose angle is the golden angle, $A = 2\pi/\varphi^{2}$. Numerically $A = 2.3999632297$ rad $= 137.5077640500°$, and the lune holds

$$ \frac{A}{2\pi} = \frac{1}{\varphi^{2}} = 0.3819660113 $$

of the sphere exactly — an algebraic fraction of the whole surface, where almost every other lune's fraction is a transcendental numeral. Its area is $2R^{2}\cdot 2\pi/\varphi^{2} = 4\pi R^{2}/\varphi^{2}$, i.e. $4.7999264595R^{2}$.

**The golden spherical triangle.** Look for the equilateral triangle whose side is $a = \arccos(1/\varphi) = 51.8272923730°$. Put $x = \cos a = 1/\varphi$ into the spherical law of cosines and the arithmetic collapses:

$$ \cos A = \frac{1/\varphi - 1/\varphi^{2}}{1 - 1/\varphi^{2}} = \frac{1/\varphi^{3}}{1/\varphi} = \frac{1}{\varphi^{2}}, \qquad\text{so}\qquad A = \arccos\frac{1}{\varphi^{2}} . $$

The three steps are worth doing slowly, because they are the kind of identity that looks like a slip. With $\varphi^{2} = \varphi + 1$ and $\varphi - 1 = 1/\varphi$, the numerator is $1/\varphi - 1/\varphi^{2} = \bigl(\varphi-1\bigr)/\varphi^{2} = 1/\varphi^{3} = 0.2360679775$, the denominator is $1 - 1/\varphi^{2} = 1/\varphi$, and the quotient is $1/\varphi^{2} = 0.3819660113$. The trigonometric identity in the middle is not needed to write the triangle down — it is what makes the answer algebraic instead of a numerical coincidence. Hence

$$ A = \arccos(1/\varphi^{2}) = 67.5444848014°, \quad A+B+C = 202.6334544043°, $$

$$ E = 3\arccos(1/\varphi^{2}) - \pi = 0.3950283005, \qquad K = 0.3950283005\,R^{2}, $$

which is $3.1435353339\%$ of the sphere, and which the solid-angle formula reproduces to $10^{-16}$. Both the side and the angles are stated by an inverse cosine of an algebraic number: the triangle is exact even though the excess is not a rational multiple of $\pi$. That is a stronger kind of exactness than a closed form for the constant, and it is available here precisely because the construction names no circle at all.

## What Golden Pi Changes

Set $\hat\pi = 4/\sqrt\varphi = 3.144605511029693$. Every angle in the theorem is an arc divided by a radius, so each angle's numeral scales by $\hat\pi/\pi = 1.0009590223087825$ — the same $+0.0959022309\%$ gap that every area, volume and circumference on this site carries, because it is one ratio and not a family. Angles in degrees, which are turns divided into 360, do not move at all.

So the theorem reads, with primed numerals,

$$ K = R^{2}\,(A' + B' + C' - \hat\pi), \qquad A' = A\,\frac{\hat\pi}{\pi}, $$

and the identity is preserved term for term:

$$ 3A' - \hat\pi = \frac{\hat\pi}{\pi}\left(3A - \pi\right) = 1.0009590223 \times 0.3950283005 = 0.3954071414 . $$

The sphere grows by the same factor, so the *fraction* of the sphere that any triangle holds is untouched. Concretely:

| Quantity | Conventional | Golden | Change |
|---|---|---|---|
| Sphere, $4\pi R^{2}$ | 12.5663706144 | $16R^{2}/\sqrt\varphi$ = 12.5784220441 | +0.0959022309% |
| Octant (three right angles) | 1.5707963268 | exactly $2R^{2}/\sqrt\varphi$ = 1.5723027555 | +0.0959022309% |
| Golden lune, $137.5077640500°$ | 4.7999264595 | exactly $16R^{2}/(\varphi^{2}\sqrt\varphi)$ = 4.8045296960 | +0.0959022309% |
| Golden triangle | 0.3950283005 | 0.3954071414 | +0.0959022309% |
| One arcsecond of excess on Earth | 196.7841326812 km² | 196.9728530545 km² | +0.0959022309% |

Notice what the table is *not*: it is not a list of disagreements. Each row moves by the identical factor, because Girard's law is a product of one radius-squared and one angle, and only the angle's numeral is at stake. The octant is the sharpest illustration available anywhere on the site: three right angles, a quarter-turn each, enclose exactly one eighth of the sphere — and under Golden Pi that eighth is $2R^{2}/\sqrt\varphi$, algebraic of degree two, sitting where the conventional reading leaves the transcendental $\pi R^{2}/2$. No measurement was involved in either statement, and none could separate them at a bench; the difference is a labelling of the same angle.

What does not move: every angle in degrees, every fraction of a turn, the ratio $K/(4\pi R^{2})$, the defect-per-vertex column of the polyhedra table, Euler's $\chi = 2$, and the statement that a triangle on a sphere is fatter than its planar twin by exactly its own area over $R^{2}$. Those are the theorem. What moves is the price of writing a turn as a number.

## What the Theorem Does Not Say

It does not say that $\pi$ was computed here. Girard's theorem is a statement about the excess of a spherical triangle measured in units of angle; its content is the identity between cover-counting and angle surplus, and that identity survives any consistent graduation of the circle. The site's position is that the correct graduation is $\hat\pi = 4/\sqrt\varphi$, and the reason is not that some spherical excess came out $0.0959\%$ larger — it is that the construction of the circle from the golden section is exact, as set out in the algebraic proofs and the squaring arguments linked below. A reader who wants to test the claim will not find the test in a theodolite. He will find it in the algebra.

It also does not say that the excess is a measurand. Areas on a sphere are computed from angles; the angles of a geodesic triangle are computed from the triangle; the theorem closes the loop without a single physical quantity being read off an object. The one genuinely measured number in the neighbourhood — the radius of the Earth, $6.371\times10^{6}$ m, good to a few parts in $10^{5}$ from satellite geodesy — enters as $R^{2}$ and is irrelevant to the constant.

The history is worth keeping straight and is easy to check. Albert Girard stated the theorem in his *Invention nouvelle en l'algèbre* (1626). Bonaventura Cavalieri re-derived it in 1632 in the *Directorium generale uranometricum*, the book of practical astronomy where a working spherical excess was most needed. Legendre used it in the 1780s to reduce geodetic triangles, and Gauss made the excess the prototype of his *theorema elegantissimum* in 1827 — the result that the excess equals the integral of the curvature over the enclosed surface, which is Gauss–Bonnet in embryo and which generalises Girard to every curved surface whatsoever. Read in that direction, Girard's theorem is not a curiosity about spheres. It is the first appearance of the principle that curvature *is* angle defect, and that the sum of all defects on a closed surface is fixed by its topology and by nothing else.

That is the honest end point. A turn is a turn. A sphere holds eight octants and cannot be talked out of it. The circle constant enters Girard's theorem once, in the exchange rate between turns and numerals, and everything the theorem actually proves — the defect, the additivity, the octant, the $4\pi$ that every solid pays — is independent of what that exchange rate is set to. Under Golden Pi the numerals change by one algebraic factor of $1.0009590223$; the geometry does not move a digit.

Computed, never measured.

## Further Reading

- [The Hat-Box Theorem: sphere, cylinder and equal-area zones](/blog/posts/2026-11-20-archimedes-hat-box-theorem-sphere-cylinder-area-golden-pi/) — the sphere's area from strips rather than triangles.
- [The Isoperimetric Inequality: why A ≤ P²/4π and where the constant enters](/blog/posts/2026-11-29-isoperimetric-inequality-support-function-deficit-golden-pi/) — the same question of "which constant, and at which power".
- [The Hyperbolic Circle: Lobachevsky's 2π sinh r and the angle of parallelism at ln φ](/blog/posts/2026-11-22-hyperbolic-circle-lobachevsky-angle-of-parallelism-golden-pi/) — the negative-curvature mirror of this article.
- [The Pseudosphere: constant negative curvature and the geodesic triangle's defect](/blog/posts/2026-11-15-pseudosphere-tractrix-constant-curvature-golden-pi/) — Girard with the sign flipped.
- [Hippocrates' Lunes: the one curvilinear figure that squares exactly](/blog/posts/2026-11-10-hippocrates-lunes-quadrature-golden-pi/) — area between arcs, where the constant cancels against Pythagoras.
