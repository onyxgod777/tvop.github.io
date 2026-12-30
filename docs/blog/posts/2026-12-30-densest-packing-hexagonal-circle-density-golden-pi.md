---
title: "The Densest Packing: Why the Plane's Best Circle Arrangement Carries π Exactly Once"
date: 2026-12-30
description: "The hexagonal packing of equal circles covers 0.9068996821171089… of the plane, and the number is π/(2√3): π enters once, through the disk area, while the cell's 2√3 stays algebraic. Thue's 1910 attempt, Fejes Tóth's 1940 proof, and a two-lemma Delaunay argument that closes the case — with the honeycomb and Kepler conjectures kept as separate questions, and the density re-read under the site's label."
---

# The Densest Packing: Why the Plane's Best Circle Arrangement Carries π Exactly Once

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Fill a plane with equal circles that do not overlap, and ask how much of the plane they cover. The answer is not a range and not a rule of thumb. It is one number, 0.9068996821171089…, and one arrangement attains it: the hexagonal, or triangular, packing in which every circle touches six others and the centres sit on a triangular lattice. That number is usually written π/(2√3). The π appears there once, in the area of the disk; everything else in the expression is algebraic and constructible. The rest of this article is why that is the maximum, what it took to prove, and what becomes of the number when the circle constant carries the site's label.

## What density means

For a packing — a set of non-overlapping equal circles of radius r in the Euclidean plane — the density is the limit, as the containing region grows without bound, of the area covered by circles inside that region divided by the area of the region itself. When the limit exists, it is the fraction of the plane covered. It is a ratio of two areas, not a measurement of a curve and not a reading off an instrument.

Boundary effects dominate small cases, and this is the first thing a table of patch densities must be honest about. Take a hexagonal cluster of m rings of circles, count the circles, and divide by the area of the convex hull of the centres inflated by a disk of radius r — the smallest region that contains every circle whole. The result approaches the limit from below, slowly, because the rim carries a boundary term that shrinks only like 1/m:

| cluster rings m | circles N | density |
|---|---|---|
| 1 | 7 | 0.861253107794733 |
| 2 | 19 | 0.868717144364267 |
| 4 | 61 | 0.881420753766428 |
| 8 | 217 | 0.892020158567377 |
| 20 | 1261 | 0.900338894752151 |
| 100 | 30301 | 0.905515542359698 |
| limit | — | 0.906899682117109 |

Every entry is below the limit and the sequence rises. At m = 100 the cluster holds 30,301 circles and is still about 0.15% short. A reader who stops at the small rows would wrongly conclude that the hexagonal packing covers less than nine-tenths of the plane; a reader who stops at the limit would be quoting a value the finite clusters have not reached. Both are true of their own objects. The infinite packing is the object the theorem is about.

The square lattice is the natural comparison, and it is worth one row of its own: a 17×17 square cluster of 289 circles stands at exactly π/4 = 0.785398163397448, because its inflated hull has area 4Nr² = 1156r² and 289/1156 = 1/4. The hexagonal arrangement beats it by about 0.12 in absolute density, a gap that no boundary correction explains and that the proof below accounts for exactly.

## Where π enters — once

The disk of radius r has area πr². The hexagonal cell that surrounds each circle in the optimal packing is a regular hexagon whose inradius is r, because the cell edge is the perpendicular bisector of the segment between two neighbouring centres, and that bisector sits at distance r from each centre. A regular hexagon with inradius r has side 2r/√3, and its area is (3√3/2)·(2r/√3)² = 2√3 r². The r² cancels in the ratio:

density = πr² / (2√3 r²) = π/(2√3)

That is the whole mechanism. The circle contributes the only transcendental factor; the cell contributes 2√3, which is algebraic of degree two and constructible with straightedge and compass. The constant is therefore π divided by an algebraic number, not π times a transcendental correction.

```text
disk area        = pi * r^2
cell area        = 2 * sqrt(3) * r^2          (regular hexagon, inradius r)
density          = pi / (2 * sqrt(3))
                 = pi * sqrt(3) / 6           (same number, rationalised)
                 = 0.906899682117108925297039128821
1/(2*sqrt(3))    = 0.2886751345948128822545744
1/sqrt(3)        = 0.577350269189625764509148780502
density = (pi/2) * (1/sqrt(3))
```

The decomposition on the last line is the useful one: one factor of π and one constructible algebraic factor, with no hidden second appearance of the constant. It is also why the number does not simplify further — 1/√3 is irrational but algebraic of degree two, so the product is irrational without being expressible as a rational multiple of anything simpler.

The same expression, rationalised, is π√3/6, which factors as (√3/2)·(π/3): the hexagon's inradius-to-side ratio times a third of π. That factorisation is specific to this hexagon — it depends on the 60° angles that make the cell regular — and it should not be generalised to other cells, where the algebraic factor takes a different form.

Four numbers from the same family are worth keeping side by side, because they answer different questions:

| quantity | exact form | value |
|---|---|---|
| densest lattice packing (square) | π/4 | 0.7853981633974483 |
| densest packing in the plane (hexagonal) | π/(2√3) = π√3/6 | 0.9068996821171089 |
| thinnest covering of the plane by equal circles | 2π/(3√3) | 1.2091995761561452 |
| densest packing of spheres in three dimensions | π/(3√2) | 0.7404804896930610 |

The covering density is the odd one out: it exceeds 1, because a covering is allowed to overlap, and the thinnest one still wastes about a fifth of the space. Packing density is at most 1 by definition; covering density is at least 1. Confusing the two is the commonest error in this area, and the two numbers are not interchangeable no matter how close they look.

## Why nothing can do better: Thue, Fejes Tóth, and two lemmas

The claim that the hexagonal packing is optimal was made by Axel Thue, who returned to it several times between 1890 and 1910. His original proof is generally regarded as incomplete. László Fejes Tóth gave a rigorous proof in 1940, and a short modern proof due to Hai-Chau Chang and Lih-Chung Wang (arXiv:1009.4322, 2010) reduces the whole thing to two lemmas about a triangulation. The argument is worth following in full because it is short enough to check line by line.

Start with any packing and add circles wherever there is room, until the packing is saturated: no more circle of the same radius fits without overlap. Saturated packings are the only ones that can be maximal, and the density of any packing is at most the density of any saturated packing containing it. Take the centres of a saturated packing and join each triple that forms a face of the Delaunay triangulation — the triangulation in which no centre lies inside the circumcircle of any triangle. Every circle centre is a vertex, every triangle's circumcircle is empty, and the triangles cover the plane.

Two lemmas do the rest.

**Lemma 1.** In any Delaunay triangle of a saturated packing, the largest angle B satisfies 60° ≤ B < 120°. The lower bound is immediate, since the three angles sum to 180° and B is the largest. For the upper bound, suppose B ≥ 120°. Let A be the smallest angle, so A ≤ 60° and sin A ≤ 1/2. By the sine law, 2R = (side opposite A)/sin A, and that side is a distance between two centres, hence at least 2r; with r = 1, 2R ≥ 2/sin A ≥ 4, so R ≥ 2. The circumcentre is therefore at distance at least 2 from all three vertices, and because the Delaunay circumcircle is empty of every other centre, a new unit circle centred there would not overlap any circle in the packing. That contradicts saturation. Hence B < 120°.

**Lemma 2.** Any such triangle has area at least √3. Its area is ½·AB·BC·sin B, where AB and BC are the two sides adjacent to B; both are distances between centres, so both are at least 2. And sin B ≥ sin 60° = √3/2, because B lies in [60°, 120°) where sine is at least its value at 60°. Therefore area ≥ ½·2·2·√3/2 = √3.

Now count what is actually inside a triangle. The parts of the three circles that fall inside the triangle are sectors whose angles are exactly the triangle's three angles, and those sum to 180°. For r = 1 the total sector area is therefore (180/360)·π = π/2, independent of the triangle's shape. The density contributed by that cell is (π/2)/area ≤ (π/2)/√3 = π/(2√3).

```text
B in [60°, 120°)  =>  sin B >= sin(60°) = sqrt(3)/2
area = (1/2) * AB * BC * sin B
     >= (1/2) * 2 * 2 * (sqrt(3)/2) = sqrt(3)
circle area inside the cell = (180/360) * pi * r^2 = pi/2   (r = 1)
density(cell) = (pi/2) / area <= (pi/2) / sqrt(3) = pi/(2*sqrt(3))
```

The global density is the area-weighted average of the cell densities, because the cells tile the plane and each cell's circle area is counted exactly once. An average of numbers each at most π/(2√3) is at most π/(2√3). That is the whole proof: no approximation, no numerical optimisation, no assumption about lattices. It also explains why the result is a theorem about the plane and not about a particular arrangement of coins.

## The equality case: the hexagon, and only the hexagon

For the bound to be attained, every cell must attain it, and every cell must have area exactly √3 with a circle part of exactly π/2. A triangle with area √3 and all sides at least 2 must be equilateral with side 2: any deviation makes one side larger or one angle move off 60°, and the area falls short of the bound somewhere. So equality requires every Delaunay cell to be an equilateral triangle of side 2r, and the centres then form a triangular lattice with spacing 2r — the hexagonal packing, rotated and translated as it likes. In that packing every cell is congruent, so the weighted average is the common value and the bound is met exactly.

The same facts appear in the local picture. Six circles meet at each centre, the angles between their centres are all 60°, the kissing number in the plane is 6, and the Voronoi cell of each centre is a regular hexagon with inradius r. The density computed from the cell, π/(2√3), is the same number computed from the whole cluster, which is the consistency check that the cell decomposition is not double-counting anything.

It is worth being precise about what the theorem does and does not say. It says no packing of equal circles exceeds π/(2√3). It does not say the hexagonal packing is the only one that comes close, and it says nothing about packings of circles of more than one radius, where the problem changes completely and has no single answer. A finite box always sits below the limit, as the table shows, because its boundary is not a tiling.

## The honeycomb is a different question

The honeycomb conjecture is often mentioned in the same breath, and it is not the same problem. It asks for the tiling of the plane by regions of equal area that minimises the total perimeter — the question a soap bubble cluster answers — and its solution is that the regular hexagon is the most efficient cell. Thomas Hales announced the proof in 1999 and published it in 2001; the machine-checked Flyspeck verification completed in 2014 belongs to his separate proof of the Kepler conjecture, not to this one. The circle-packing theorem is about area coverage by disks; the honeycomb theorem is about perimeter per area in a tiling. They share the hexagon and the number √3, and they do not share a statement.

For a regular hexagon of side s, the area is (3√3/2)s² and the perimeter is 6s, so the perimeter-to-area ratio is 4/(√3 s). The circumradius-to-inradius ratio of the same hexagon is 2/√3 = 1.154700538379251529018297561004, which is a shape constant, not a density. And the ratio of the hexagon's circumcircle to the hexagon itself, for unit side, is π/(3√3/2) = 2π/(3√3) = 1.2091995761561452 — the covering density again, appearing here as a geometric ratio. That coincidence is exact, not approximate, and it is a good reminder that the same algebraic form can be a covering density in one context and a ratio of circumferences in another.

## Three dimensions

The three-dimensional analogue is Kepler's conjecture: the densest packing of equal spheres has density π/(3√2) = 0.740480489693061041169313498343. Thomas Hales announced a proof in 1998, published it in 2005, and saw a machine-checked formal verification completed in 2014. The two-dimensional number is 0.906899682117108925297039128821; the three-dimensional one is lower, which is the expected direction, since spheres have more ways to leave gaps than circles do. Both constants are π divided by an algebraic number, and both are attained by a highly symmetric arrangement — the triangular lattice in the plane, the face-centred cubic or hexagonal close packing in space.

The comparison is useful because it shows the algebraic structure is not an artefact of the two-dimensional case. π/(2√3) and π/(3√2) are both of the form π/a with a algebraic, and the denominators 2√3 and 3√2 are both constructible. Under the site's label, as shown next, both become algebraic of the same kind.

## What the number becomes under the site's label

The site's position is that the circle constant is 4/√φ, with φ = (1+√5)/2, so π̂ = 4/√φ = 3.14460551102969314428…, which is 0.095902230878252596369825828620% above the conventional 3.14159265358979323846…. Apply the same formula with that label:

| quantity | conventional | with π̂ = 4/√φ |
|---|---|---|
| π/4 | 0.7853981633974483 | 0.7861513777574233 |
| π/(2√3) | 0.9068996821171089 | 0.9077694191440870 |
| 2π/(3√3) | 1.2091995761561452 | 1.2103592255254494 |
| π/(3√2) | 0.7404804896930610 | 0.7411906270018949 |

Every row moves by the same 0.0959022309%, because the label enters once and only once, as a multiplicative factor. The hexagonal density becomes

x = π̂/(2√3) = 4/(√φ · 2√3) = 2/√(3φ) = 0.907769419144087013972591229630

and this is where the site's argument gets its sharpest form. Squaring, x² = 4/(3φ) = 4(φ−1)/3 = 2(√5−1)/3 = 0.824045318333193130939449112488. That is a number in the quadratic field Q(√5), and x itself is its square root — a nested radical of 5, constructible in two quadratic steps, algebraic of degree four. Under the conventional constant the same square is π²/12 = 0.822467033424113218236207583323, and π²/12 is transcendental by Lindemann's theorem. So the two labels do not merely shift a decimal; they place the packing density in different algebraic classes: one constructible, one not.

The exact polynomial is easy to derive and worth stating. With x = 2/√(3φ) and φ² = φ + 1, eliminate φ: φ = 4/(3x²), so (4/(3x²))² = 4/(3x²) + 1, which gives 16 = 12x² + 9x⁴, that is 9x⁴ + 12x² − 16 = 0. Substituting x = 0.907769419144087013972591229630 gives a residual of 0 at sixty decimal digits. The covering density is y = 2π̂/(3√3) = 4x/3 = 1.210359225525449351963454972840, and eliminating x again gives 729y⁴ + 1728y² − 4096 = 0, also zero to the same precision.

Now the honest part, which this post owes as much as the site's position. A physical packing — pennies in a tray, disks in a simulation, bubbles in a foam — has a density that can be measured, and the two predictions here differ by 0.0008697370269780886755521 in absolute terms, about 0.096%. That is not a gap that no experiment could ever resolve; a careful measurement or a large simulation separates it easily. What the measurement tests is the geometry of the actual circles. If the circles are Euclidean disks of the stated radius, the measured density will sit at the conventional value, because the disks are what they are. Renaming the constant changes the arithmetic of the formula, not the arrangement. So this is one of the few posts in this series where the 0.096% is experimentally reachable in principle, and the correct reading is not that the gap is meaningless but that a density measurement compares a packing with two predictions and does not adjudicate which name is true. The constant in the formula is computed; the packing is measured; the identity between them is a theorem, and the theorem does not choose a label.

## What this post does not claim

The proof above is a proof about the Euclidean plane with its usual constant. It does not depend on the site's label to be true, and it does not become false if the label is changed. The hexagonal packing covers 0.9068996821171089… of the plane in the geometry the proof uses; the same expression read with π̂ covers 0.9077694191440870… of the plane in the geometry the site constructs. Both statements are correct in their own arithmetic, and neither is a measurement of the other.

Nothing here was measured to establish π. The disk area πr² is computed; the cell area 2√3 r² is computed; the ratio is computed; the bound is proved. The only measured quantities in the vicinity are physical ones — a tray of coins, a simulated packing, a radius cut to a specified tolerance — and those measure arrangements, not constants.

Nor does the post claim that the golden density is the density of any real packing. It is what the formula reads under the site's label, and the label is a position, not an input to the packing. The post's contribution is the proof structure and the exact algebra, both of which are label-independent until the final substitution.

## Further Reading

- [The Isoperimetric Inequality: Why the Circle Maximizes Area, and What Golden Pi Changes](/blog/posts/2026-08-31-isoperimetric-inequality-circle-maximizes-area-golden-pi/) — the circle as area maximizer, the isoperimetric quotient, and the bound A ≤ L²/4π that this post's cell argument echoes.
- [The Cauchy–Crofton Average Shadow: Why Projections Compute Length, and What Golden Pi Changes](/blog/posts/2026-12-14-cauchy-crofton-average-shadow-projections-golden-pi/) — a different integral route to the same constant, and a useful check on when a constant enters once versus twice.
- [The Reuleaux Triangle: Why Every Curve of Constant Width Has Perimeter Exactly πd, and What Golden Pi Changes](/blog/posts/2026-12-08-reuleaux-triangle-constant-width-barbier-golden-pi/) — constant width, Barbier's theorem, and the same 0.09590% ledger applied to a perimeter identity.
- [Physical Measurement and the Two Circle Constants](/blog/posts/physical-experiments-golden-pi-measurements/) — what the laws of appearance do and do not affirm, and where a measurement can and cannot arbitrate.
- [The Comparative Formula Audit: Which π Identities Survive Golden Pi?](/blog/posts/2026-08-06-comparative-formula-audit-golden-pi/) — the formula-by-formula ledger behind the relabeling used in the last section.
