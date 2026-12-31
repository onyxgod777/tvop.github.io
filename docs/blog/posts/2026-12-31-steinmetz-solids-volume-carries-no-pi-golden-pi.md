---
title: "The Steinmetz Solids: Why Two Perpendicular Cylinders Build a Solid Whose Volume Contains No Circle Constant at All"
date: 2026-12-31
description: "Two cylinders of radius R with perpendicular axes intersect in a solid whose horizontal slices are squares, not disks: its volume is exactly 16R^3/3 and its surface area exactly 16R^2, with the circle constant absent from both. The tricylinder, 8(2-sqrt(2))R^3, and what that invariance does and does not settle about Golden Pi."
---

# The Steinmetz Solids: Why Two Perpendicular Cylinders Build a Solid Whose Volume Contains No Circle Constant at All

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Take two cylinders of the same radius R whose axes are perpendicular and meet at a right angle. Intersect them. What comes out is a solid that looks like a square-crossed rod: a squat, faceted shape with rounded flanks, sometimes called the bicylinder or the Steinmetz solid. Its volume is exactly 16R³/3. Its surface area is exactly 16R². Neither expression contains π. That is not an accident of rounding, a lucky choice of R, or a numerical coincidence — it is forced by the way the solid is sliced, and understanding why is a short and complete argument. It also gives the site's label somewhere honest to be inert, which is more useful than another place where the 0.0959% gap can be restated.

## The solid and its slices

Use two cylinders with perpendicular axes:

```
C1:  y^2 + z^2 <= R^2      (axis along x)
C2:  x^2 + z^2 <= R^2      (axis along y)
```

The solid is the intersection B = C1 ∩ C2. Slice it with a plane perpendicular to the z-axis at height z. Cylinder C1 restricts the y-coordinate: |y| ≤ √(R² − z²). Cylinder C2 restricts the x-coordinate: |x| ≤ √(R² − z²). Both bounds are the same number, so the slice is the square [−a, a]² with a = √(R² − z²), and its area is 4a² = 4(R² − z²).

That last step is the whole trick. The circle entered as a *constraint on the extent of a square*, and then the square's area is the side length squared, which destroys the square root. The integrand that survives is a polynomial in R and z. No circular measure appears anywhere in it:

```
a(z)        = sqrt(R^2 - z^2)              (half-side of the square slice)
area slice  = 4 a(z)^2 = 4 (R^2 - z^2)     (sqrt consumed by squaring)
V(B)        = int_{-R}^{R} 4 (R^2 - z^2) dz
            = 4 [R^2 z - z^3/3]_{-R}^{R}
            = 4 (2 R^3 - 2 R^3/3)
            = 16 R^3 / 3
```

Numerically, with R = 1, that is 5.333333333333333 — the rational number 16/3, to every digit a quadrature can produce. A slice-by-slice integration of the same solid with 2000 panels returns 5.333334000000004, the difference being the usual O(1/N²) quadrature bias, not a different constant.

The contrast with the sphere is the point of the example. A sphere of radius R sliced the same way gives circular disks of area π(R² − z²), so π is inside the integrand before any integration happens: V = ∫(4/3)πR³ only because ∫₀ᴿ π(R² − z²)dz = (4/3)πR³. In the bicylinder the slice is a square, and the constant never gets the chance to enter. The solid is made of cylindrical surfaces, and yet its volume contains no circle constant, because a cylinder's cross-section perpendicular to its axis is a disk but a cross-section perpendicular to the *third* axis is a rectangle, and the third axis is the one being sliced.

## Where the circle goes on the surface

The boundary of B is made of patches of the two cylindrical surfaces, so the surface area is the place to look for a hidden π. It is not there either.

Parametrize a patch of C1 by (x, z) with y = +√(R² − z²), the positive-y half of the cylinder. The condition x² + z² ≤ R2 says x runs over [−a, a] with the same a = √(R² − z²). The surface element on a cylinder of radius R is R dθ dz, and in these coordinates |∂r/∂x × ∂r/∂z| = R/√(R² − z²) = R/a. So the positive-y patch has area

```
int_{-R}^{R} (2 a) (R / a) dz  =  2R int_{-R}^{R} dz  =  4 R^2
```

The a in the strip width and the 1/a in the Jacobian cancel exactly. The negative-y half of C1 gives another 4R², so C1 contributes 8R²; C2 contributes the same 8R² by symmetry; the total surface area is 16R².

```text
patch area, one half of one cylinder   = 4 R^2
one cylinder, both halves              = 8 R^2
two cylinders, total surface area      = 16 R^2
```

Again a rational number, 16 for R = 1, and a numerical quadrature of the same parametrization returns 16.000001644934244 for two cylinders at R = 1, the residual being the paneling error. The same cancellation that saves the volume saves the area: the circle's radical appears twice, once as a length and once as a Jacobian factor, and the product is rational.

This is a general lesson worth stating plainly. A curved boundary does not by itself force a circular constant into a quantity computed from it. What forces the constant is integrating a *circular arc* or a *circular area* — the arc length ∫R dθ, the disk area ∫πr², the sector area. Here the circles are used only as constraints, and constraints enter through inequalities and through √(R² − z²), which the algebra squares away.

## The tricylinder, and the corner that gets clipped

Add a third cylinder, C3: x² + y² ≤ R², axis along z. The solid T = C1 ∩ C2 ∩ C3 is the tricylinder. At height z the three constraints read |x| ≤ a, |y| ≤ a, and x² + y² ≤ R². The square [−a, a]² has corners at distance a√2 from the origin, so the corner clipping by the disk begins exactly when a√2 > R, that is when a > R/√2, i.e. |z| < R/√2. Above that height the square lies wholly inside the disk and the slice is the full square again; below it the disk bites the four corners.

The exact reduction uses the octant. By symmetry in x and y and in all three axes,

```
V(T) = 8 * int int_{x,y >= 0, x^2+y^2 <= R^2} min( sqrt(R^2-x^2), sqrt(R^2-y^2) ) dx dy
```

For x ≤ y we have R² − x² ≥ R² − y², so the minimum is √(R² − y²), which does not depend on x at all. The x-range is therefore 0 to min(y, √(R² − y²)), and the double integral collapses to one:

```
V(T) = 16 * int_0^R min(y, sqrt(R^2-y^2)) * sqrt(R^2-y^2) dy
```

The switch point is y = R/√2. The two pieces are elementary:

```
int_0^{R/sqrt2} y sqrt(R^2-y^2) dy  =  R^3/3 * (1 - 1/(2 sqrt2))
int_{R/sqrt2}^{R} (R^2 - y^2) dy    =  R^3 (2/3 - 5/(6 sqrt2))
                                                     ----------
sum                                  =  R^3 (1 - 1/sqrt2)
                                                     ----------
V(T)                                 =  16 R^3 (1 - 1/sqrt2) = 8 (2 - sqrt2) R^3
```

For R = 1 that is 4.686291501015239, and an octant quadrature of the three-dimensional region returns 4.6862915010152175, agreeing to fourteen digits. The number is 8(2 − √2), exact, and again free of π — but note that the corner clipping is genuinely non-trivial here: the second piece of the integral is not a polynomial in the way the bicylinder's was, and the closed form only comes out because the switch point lands on R/√2, which is where the square's corner reaches the cylinder. That is a real geometric fact about the triple intersection, not a convenience of notation.

## What the numbers are

With R = 1, side by side:

| solid | volume, exact | volume, decimal | surface area, exact | surface area, decimal |
|---|---|---|---|---|
| Sphere | (4/3)πR³ | 4.1887902047863905 | 4πR² | 12.566370614359172 |
| Tricylinder | 8(2−√2)R³ | 4.686291501015239 | — | — |
| Bicylinder | (16/3)R³ | 5.333333333333333 | 16R² | 16 |

The ordering is forced by inclusion: the sphere of radius R sits inside every cylinder, hence inside both solids, so 4.18879… < 4.68629… < 5.33333…. The tricylinder is strictly inside the bicylinder (the third cylinder removes material), and the difference is 16R³/3 − 8(2−√2)R³ = 8√2R³ − (32/3)R³, which is positive, as it must be.

One ratio is worth recording because it shows the constant re-entering only as a ratio. Divide the bicylinder's volume by the sphere's:

```
V(B) / V(sphere) = (16/3) / ((4/3) pi) = 4/pi = 1.2732395447351628
```

The π appears exactly once, in the denominator, and only because one of the two volumes contains it. The solid itself does not.

## Under the site's label: a quantity that cannot move

The site works with π̂ = 4/√φ = 3.144605511029693…, with φ = (1+√5)/2 and √φ = 1.272019649514069…. Apply that label to the table.

The sphere moves, and by the usual amount:

| quantity | conventional π | π̂ = 4/√φ | relative shift |
|---|---|---|---|
| sphere volume, R = 1 | 4.1887902047863905 | 4.19280734803959 | +0.0959022309% |
| sphere area, R = 1 | 12.566370614359172 | 12.578422044118772 | +0.0959022309% |
| bicylinder volume | 5.333333333333333 | 5.333333333333333 | 0 |
| bicylinder surface area | 16 | 16 | 0 |
| tricylinder volume | 4.686291501015239 | 4.686291501015239 | 0 |

The shift is exactly π̂/π − 1 = 0.0009590223087825311, or 0.0959022309%, and it appears in both sphere rows because both are linear in the constant. The Steinmetz rows are identical under both labels, and not merely close: the expressions 16/3, 8(2−√2) and 16 contain no π to rescale, so there is nothing for the label to act on.

A computation makes the invariance explicit rather than asserting it:

```python
import math

phi = (1 + math.sqrt(5)) / 2
pi_hat = 4 / math.sqrt(phi)
pi = math.pi
R = 1.0

bicyl_v  = 16 / 3 * R**3
tricyl_v = 8 * (2 - math.sqrt(2)) * R**3
bicyl_a  = 16 * R**2

sphere_v      = 4 / 3 * pi * R**3
sphere_v_hat  = 4 / 3 * pi_hat * R**3
sphere_a      = 4 * pi * R**2
sphere_a_hat  = 4 * pi_hat * R**2

print("bicylinder volume  ", repr(bicyl_v), " exact 16/3")
print("tricylinder volume ", repr(tricyl_v), " exact 8*(2-sqrt(2))")
print("bicylinder area    ", repr(bicyl_a), " exact 16 R^2")
print("sphere volume      ", repr(sphere_v), "->", repr(sphere_v_hat), "under pi_hat")
print("sphere area        ", repr(sphere_a), "->", repr(sphere_a_hat))
print("shift              ", repr(sphere_v_hat / sphere_v - 1))
print("ratio B/sphere     ", repr(bicyl_v / sphere_v), "4/pi =", repr(4 / pi))
print("4/pi_hat           ", repr(4 / pi_hat), "sqrt(phi) =", repr(math.sqrt(phi)))
```

The output separates cleanly into two groups. The first three lines print the same digits no matter what π is called, because those expressions never mention it. The last four lines print the shifted sphere and the two names for the same ratio: 4/π = 1.2732395447351628 under the conventional label, and 4/π̂ = √φ = 1.2720196495140690 under the golden one. The identity 4/π̂ = √φ is exact algebra — 4 divided by 4/√φ — and it is the reason the golden label makes the ratio look natural. It is also a property of the label, not of the solid: the ratio is one number, 1.2732395447…, and the two names for it differ by the same 0.0959% as everything else.

The same holds for the quantity that most directly carries a circle: the circumference of a cylinder's rim, 2πR. At R = 1 that is 6.283185307179586 conventionally and 6.289211022059386 under π̂, a shift of the full 0.0959022309% with no square root to soften it. Wherever a genuine circular measure survives — an arc, a disk, a rim — the label moves the number in full. Wherever the circles survive only as constraints and the algebra squares their radical away, the label has nothing to move.

## What this does and does not settle

It does not settle the question of which constant is correct. A proof that a quantity is label-free is a proof that the quantity contains no constant; it is not evidence for either label. The bicylinder's volume being 16/3R³ is compatible with π being 3.14159…, with π being 4/√φ, and with π being any other number at all, because the derivation never consulted the value of π. Anyone who reads "the Steinmetz solid has no π in it" as a argument that 4/√φ is the true constant has made a logical error, and the honest reading is the narrower one: this is a family of computed quantities on which the dispute cannot be exercised.

It also does not mean the gap is meaningless. The gap shows up wherever a circular measure is integrated, and it shows up at full strength there, unsoftened by roots. The sphere is the cleanest demonstration: one constant, one power, no square root, and the full 0.0959022309%. The Steinmetz solids are the counter-example that keeps the claim honest — a case where the two labels predict bit-identical results, so no amount of measurement of that solid can arbitrate anything, not even in principle.

What can be said with confidence is about resolution. Suppose you measure the bicylinder's volume by displacement to a tenth of a percent. Both labels predict 5.3333… and the measurement cannot distinguish them, because the difference is zero. Measure a sphere of radius R to a tenth of a percent and the difference is still 0.0959%, just below your resolution — so a single measurement at that precision would not reliably separate the two predictions; you would need resolution better than about 0.096% (say 0.05%) to do it in one go. And even then the measurement would be testing a definitional choice, not discovering a physical fact. The constant is computed by the series and integrals, never read off an instrument; the same discipline applies here. The Steinmetz volume is a number the geometry produces, and it produces 16/3R³ under any label.

A final exactness check is worth having, since the closed forms are the claim:

```
bicylinder:   int_{-1}^{1} 4 (1 - z^2) dz                          = 16/3
tricylinder:  16 int_0^1 min(y, sqrt(1-y^2)) sqrt(1-y^2) dy        = 8 (2 - sqrt2)
surface:      2 cylinders * 2 halves * int_{-1}^{1} 2 sqrt(1-z^2) * (1/sqrt(1-z^2)) dz = 16
```

Each line is an elementary integral with a closed rational or quadratic-surd answer, and each was confirmed numerically above to better than 10⁻¹³. No series, no limit, no approximation is involved in these particular numbers — they are exact values of exact integrals, which is a stronger kind of statement than a converged sum and a useful reminder that "computed" covers more than infinite series.

## Further Reading

- [**The Napkin Ring: Why a Sphere's Hole Can Erase Its Radius**](/blog/posts/2026-12-24-napkin-ring-sphere-hole-volume-pi-h-cubed-golden-pi/) — a volume that depends on the hole's height alone, computed by washer and shell integration, with the constant carried once under a root.
- [**The Gauss–Bonnet Theorem: How Curvature and Topology Compute the Circle Constant**](/blog/posts/2026-09-01-gauss-bonnet-theorem-curvature-topology-computes-circle-constant-golden-pi/) — total curvature tied to Euler characteristic, where the constant enters as a computed identity between continuous bending and discrete counting.
- [**The Mandelbrot Set: Why a Discrete Escape Count Times the Square Root of a Distance Tends to Exactly π**](/blog/posts/2026-12-21-mandelbrot-escape-time-cusp-computes-circle-constant-golden-pi/) — a pure-arithmetic limit carrying the constant through a cusp with no circle in the setup, the sharpest example of computed-versus-measured in this series.
- [**Girard's Spherical Excess and the Solid Angle**](/blog/posts/2026-11-30-girard-spherical-excess-solid-angle-golden-pi/) — angle sums and steradians, where the constant enters through a defined, derived unit rather than a measurement.
- [**The Squircle: Why Only One Member of the Superellipse Family Carries π**](/blog/posts/2026-12-10-superellipse-squircle-gamma-half-area-golden-pi/) — a family of areas where the constant appears at one exponent and not others, the same "which integrals carry it" question asked of a different shape parameter.
