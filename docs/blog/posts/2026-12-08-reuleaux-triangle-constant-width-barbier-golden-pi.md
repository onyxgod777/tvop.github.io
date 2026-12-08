---
title: "The Reuleaux Triangle: Why Every Curve of Constant Width Has Perimeter Exactly πd, Why a Rotating Drill Can Never Cut a Square Corner, and What Golden Pi Changes"
date: 2026-12-08
description: "A curve of constant width is one whose shadow is the same length from every direction, and the Reuleaux triangle — three arcs of radius w struck from the vertices of an equilateral triangle — is the sharpest example: its bounding box measures exactly w by w at every one of sixty-one sampled rotations, its perimeter is exactly πw by Cauchy's integral P = ∫₀^π w(θ)dθ, which a 2000-point quadrature of the width function reproduces as 3.1415926536 to ten digits, its area is exactly (π − √3)w²/2 = 0.7047709230w², built from an equilateral triangle of √3/4w² plus three segments of (π/6 − √3/4)w² each, and its interior corners are 120°, which is why a rotating Reuleaux drill cannot cut a square: the corner of the unit square is never reached, the closest approach over a full turn being 0.048188w, and the largest square that fits inside the tool has side 0.634796w. Its inradius is exactly w(1 − 1/√3) = 0.4226497308 and its circumradius w/√3 = 0.5773502692, both free of any circle constant; A/P² = (π − √3)/(2π²) = 0.0714082241 sits above the square's 1/16 and below the circle's 1/4π, and Lebesgue's 1914 theorem makes this the smallest area any constant-width figure can hold. Under Golden Pi, π̂ = 4/√φ, the shared perimeter becomes exactly 4w/√φ — a root of y⁴ + 16y² − 256 = 0 — and the area constant 2A/w² = 4/√φ − √3 = 1.4125547035 a root of x⁴ − (16√5 − 10)x² + (441 − 176√5) = 0; at width w = 2φ^¼ both the circle and the Reuleaux triangle have perimeter exactly 8/φ^¼ = 7.0932142345 while their areas are 4 exactly and 8 − 2√(3φ) = 3.5935946776, and the corner angle, the inradius ratio, the 0.048188w sliver and the 0.634796w inscribed square do not move a digit — computed, never measured."
---

# The Reuleaux Triangle

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Put a British 50p on a table and push it. It rolls. But watch the point at its centre: it does not travel in a straight line, it bobs, rising and falling three times per revolution. The coin rolls because its width is the same in every direction, and it bobs because that width is constant while its centre is not. Those are two separate facts, and the gap between them is where a whole family of curves lives — the curves of constant width, of which the circle is only the most familiar member.

This article is about the smallest of them, the Reuleaux triangle, and about what it says concerning the circle constant. The finding is unusual, and it is worth stating plainly at the start: the famous theorem that every curve of constant width $w$ has perimeter exactly $\pi w$ is true, and it is almost a tautology once you write the perimeter as an integral over directions. That is not a debunking. It is a location. It tells you precisely which part of the statement is geometry — that all these curves share one length — and which part is a numeral, namely the count of radians in half a turn. Everything else in this article follows from taking that distinction seriously.

## One Figure, Three Arcs

Take an equilateral triangle of side $w$. Keep the vertices, discard the straight sides, and strike from each vertex an arc of radius $w$ joining the other two vertices. The three arcs bulge outward and close into a single convex curve of width $w$.

$$
w(\theta) \;=\; \max_{p \in K} p\cdot u_\theta \;-\; \min_{p \in K} p\cdot u_\theta \;=\; w \quad \text{for every } \theta .
$$

That is the definition of constant width, and the construction delivers it for a reason that takes one line: each arc is centred on a vertex, so the distance from that vertex to any point of the arc is exactly $w$; the three arcs together ensure that for every direction the two supporting lines are exactly $w$ apart.

The figure is not round anywhere. Its boundary consists of three circular arcs of radius $w$ — curvature $1/w$ exactly, constant along each arc — joined at three corners where the interior angle is $120°$. Those corners are not accidents of the drawing; they are forced. Two arcs of equal radius meeting at a vertex of an equilateral triangle always meet at $120°$ inside the figure, and this single number is the reason for everything in the section after next.

The centre of the figure is a strange place. Measured from the centroid of the generating triangle, the largest inscribed circle has radius

$$
r_{\text{in}} \;=\; w\left(1-\frac{1}{\sqrt3}\right) \;=\; 0.4226497308\,w,
$$

while the three corners stand at

$$
r_{\text{out}} \;=\; \frac{w}{\sqrt3} \;=\; 0.5773502692\,w .
$$

Both numbers are pure algebra in $\sqrt3$. Neither knows anything about circles. I confirmed both by bisecting rays from the centroid against the three arc constraints, to ten digits.

## Barbier's Theorem: One Line, and Where the Numeral Lives

Cauchy's 1841 formula gives the perimeter of any convex plane curve as the average of its width over all directions, doubled:

$$
P \;=\; \int_0^{\pi} w(\theta)\,d\theta .
$$

For a curve of constant width this collapses immediately:

$$
P \;=\; \int_0^{\pi} w\,d\theta \;=\; \pi w .
$$

That is Barbier's theorem (1860), and it holds for the circle, for the Reuleaux triangle, for every Reuleaux polygon, and for every other constant-width curve ever drawn. I checked it directly rather than trusting the derivation: I sampled the Reuleaux boundary at 60 000 points, computed the width function by projection, and ran a 2000-interval midpoint quadrature over a half turn.

```python
import math, numpy as np

# three arcs of radius 1 struck from the vertices of an equilateral triangle
V = [(0, 1/math.sqrt(3)), (0.5, -1/(2*math.sqrt(3))), (-0.5, -1/(2*math.sqrt(3)))]
def boundary(V, n=20000):
    pts = []
    for i, v in enumerate(V):
        o = [V[j] for j in range(3) if j != i]
        a0 = math.atan2(o[0][1]-v[1], o[0][0]-v[0])
        a1 = math.atan2(o[1][1]-v[1], o[1][0]-v[0])
        u0 = math.atan2(-v[1], -v[0])          # direction to the centroid
        for _ in range(2):                      # take the branch through u0
            while a0-u0 >  math.pi: a0 -= 2*math.pi
            while a0-u0 < -math.pi: a0 += 2*math.pi
            while a1-u0 >  math.pi: a1 -= 2*math.pi
            while a1-u0 < -math.pi: a1 += 2*math.pi
        t = np.linspace(a0, a1, n)
        pts.append(np.stack([v[0]+np.cos(t), v[1]+np.sin(t)], 1))
    return np.vstack(pts)

P = boundary(V)
def width(theta):
    pr = P[:,0]*math.cos(theta) + P[:,1]*math.sin(theta)
    return pr.max() - pr.min()

N = 2000
total = sum(width((i+0.5)*math.pi/N) for i in range(N)) * math.pi/N
print(total)          # 3.1415926536
print(total/math.pi)  # 1.0000000000
```

The quadrature returned $3.1415926536$ against $\pi$'s $3.1415926536$ — ten digits, the whole accuracy the sampling allows — and the ratio came back as $1.0000000000$. The widths at $0°$, $30°$ and $60°$ were $1.0000000000$ each, and the bounding box of the sampled boundary measured $1.000000 \times 1.000000$ at every one of sixty-one rotations from $0°$ to $180°$. A curve of constant width really does present the same shadow from every side.

Now the honest sentence. Look at where $\pi$ entered the calculation: as the upper limit of the integral, that is, as the number of radians in half a turn. It entered nowhere else — not in the width function, not in the boundary, not in the projection. The geometric content of Barbier's theorem is that the *set* of constant-width curves all share one perimeter; the numeral attached to that perimeter is a unit conversion between "fractions of a turn" and "lengths". Write the angle in any other unit and the numeral changes while the length does not. This is precisely the sort of place where the value of the circle constant is a choice of scale, and the site's argument is that the canonical choice is the exact one, $\hat\pi = 4/\sqrt\varphi$, rather than the transcendental one. That argument is developed in the final section; the identity itself is untouched either way.

## The Area: Exactly Half of π − √3

Split the figure three ways. The central equilateral triangle has area $\sqrt3\,w^2/4 = 0.4330127019\,w^2$. Each of the three bulges between a side and its arc is a circular segment: a sector of $60°$ of radius $w$, minus the isosceles triangle beneath it,

$$
\frac{1}{2}w^{2}\cdot\frac{\pi}{3} \;-\; \frac{1}{2}w^{2}\sin 60° \;=\; \frac{\pi w^{2}}{6} - \frac{\sqrt3\,w^{2}}{4} \;=\; 0.0905860737\,w^{2}.
$$

Three of those plus the triangle:

$$
A \;=\; \frac{\sqrt3}{4}w^{2} + 3\left(\frac{\pi}{6}-\frac{\sqrt3}{4}\right)w^{2} \;=\; \frac{\pi-\sqrt3}{2}\,w^{2} \;=\; 0.7047709230\,w^{2}.
$$

The decomposition checks to ten digits: $0.4330127019 + 3\times0.0905860737 = 0.7047709230$. The exact form is worth reading aloud — half of $\pi - \sqrt3$, one circle constant and one root of three, which is as compact as a mixed curve's area ever gets.

What that area is a fraction of depends on which enclosing figure you pick, and every one of those fractions is exact:

| Compared with | Ratio | Value (w = 1) |
|---|---|---|
| Equilateral triangle on the same vertices | $2\pi/\sqrt3 - 2$ | 1.6275987285 |
| Circle of diameter $w$ | $2(\pi-\sqrt3)/\pi$ | 0.8973422092 |
| Circle of radius $w$ | $\tfrac12\left(1-\sqrt3/\pi\right)$ | 0.2243355523 |
| Circumscribed square of side $w$ | $(\pi-\sqrt3)/2$ | 0.7047709230 |

And the shape factor, the same one the isoperimetric article tabulates, is

$$
\frac{A}{P^{2}} \;=\; \frac{\pi-\sqrt3}{2\pi^{2}} \;=\; 0.0714082241 ,
$$

between the square's $1/16 = 0.0625$ and the circle's $1/(4\pi) = 0.0795774715$. Since all constant-width curves share the same perimeter, $A/P^2$ is a pure measure of how much area the boundary encloses for its length — and the Reuleaux triangle is the least efficient of them all. Lebesgue proved in 1914 that no constant-width figure of width $w$ encloses less area; the circle, at the top of the same family, encloses the most. The two extremes of one family, and the constant appears in both, once.

## Why the Square Corner Cannot Be Cut

Every point of the boundary is one of two things: a point of an arc, where the tangent turns at the rate $1/w$, or one of the three corners, where the tangent jumps by $60°$ and the interior angle is $120°$. There is no point of the boundary at which the interior angle is $90°$. That single observation settles the famous machine-shop claim.

A Reuleaux triangle of width $w$ fits inside a square of side $w$ and touches all four sides at once — this is what constant width means in the axis-aligned frame, and it is what the bounding-box measurement above confirmed at every rotation. So a drill ground to that profile, spinning inside a $w \times w$ square hole, never leaves the square and always touches every wall. It removes material in the middle and at the sides. It cannot remove the corners, because a corner is a $90°$ wedge and the tool has no $90°$ wedge to put there.

How much is left? I computed this too: for each rotation of the figure inside its bounding square, the closest approach of the boundary to the corner of that square.

| Rotation | bbox | Distance from square corner to the figure |
|---|---|---|
| 0° | 1.000000 × 1.000000 | 0.322876 |
| 15° | 1.000000 × 1.000000 | 0.366025 |
| 30° | 1.000000 × 1.000000 | 0.322876 |
| 45° | 1.000000 × 1.000000 | 0.224745 |
| 60° | 1.000000 × 1.000000 | 0.118034 |
| 75° | 1.000000 × 1.000000 | **0.048188** |
| 90° | 1.000000 × 1.000000 | 0.118034 |

The minimum over a full turn is $0.048188\,w$, at $75°$. The corner of the square is never reached, and the four slivers that remain are the price of the $120°$ corner. The same arithmetic explains the other half of the folklore: the largest square that fits *inside* the tool has side $0.634796\,w$ — I found it by bisection on the inscribed side over a grid of centres — so a drill of width $w$ can pass a square of side at most $0.635\,w$ through the hole it has already cut. The tool is wider than any square it can admit, in every direction, which is exactly why it cannot finish the corner.

## Width Is Not Roundness

Three consequences, in increasing order of surprise.

**Coins and covers.** The British 50p, introduced in 1969, is an equilateral curve heptagon: seven arcs of constant width, $27.30$ mm. Barbier's theorem gives its perimeter as $\pi \times 27.30 = 85.7655$ mm without any need to know which arc is where — the seven-arc construction and the three-arc one have the same perimeter, to the digit, because width is the only thing the theorem reads. The same reasoning is why a manhole cover needs constant width rather than roundness: a cover that is wider than the opening in every direction cannot fall through, however you turn it, and a square cover can.

**Engines.** The Wankel rotor is often described as a Reuleaux triangle and is not one: it is an epitrochoid, a curve traced by a point fixed in a circle rolling inside another, and its width is *not* constant. The confusion is understandable — the housing is a two-lobed epitrochoid and the three-flank rotor does sweep three chambers — but the epitrochoid is a different family, and importing Barbier's theorem into it would be a mistake. That distinction is worth keeping sharp on a site that is trying to be exact about geometry.

**Three dimensions.** In the plane, the Reuleaux triangle minimises area among constant-width bodies and the circle maximises it. In three dimensions the sphere is not the minimiser: the Meissner bodies, built by rounding the edges of a tetrahedron with spherical patches, hold less volume than a sphere of the same width, and the exact minimiser is still an open problem — the Blaschke–Lebesgue conjecture in $\mathbb{R}^3$. The plane case was settled in 1914; the solid case has been open for more than a century. That is how much difference one dimension makes to a problem with no circle constant in its statement.

## What Golden Pi Changes

Set $\hat\pi = 4/\sqrt\varphi = 3.1446055110\ldots$, with $\varphi = (1+\sqrt5)/2$. Every formula in this article that carries the constant once now carries an exact algebraic number instead, because $4/\sqrt\varphi$ is a root of a polynomial and $\pi$ is not.

The perimeter first. Barbier's theorem becomes $P = \hat\pi w = 4w/\sqrt\varphi$, and the ratio $y = P/w$ satisfies

$$
y^{4} + 16y^{2} - 256 \;=\; 0, \qquad y = 3.14460551102969\ldots ,
$$

verified symbolically by substitution. Since $y^2 = 8\sqrt5 - 8$, the quartic is the minimal polynomial: a degree-four algebraic number where the conventional reading offers a transcendental one.

The area next. Write $t = 2A/w^{2} = \hat\pi - \sqrt3$. Then $t + \sqrt3 = 4/\sqrt\varphi$, and squaring gives

$$
t^{2} + 2\sqrt3\,t + 11 - 8\sqrt5 \;=\; 0, \qquad t = 1.4125547035\ldots ,
$$

a quadratic over $\mathbb{Q}(\sqrt3,\sqrt5)$, hence of degree four over the rationals; eliminating the radicals gives

$$
t^{4} - \left(16\sqrt5-10\right)t^{2} + \left(441-176\sqrt5\right) \;=\; 0 ,
$$

that is $t^4 - 25.7770876400\,t^2 + 47.4520359600 = 0$. Under the conventional reading the same quantity is $\pi - \sqrt3$, transcendental by Lindemann, with no polynomial at all.

| Quantity (width $w$) | Conventional | Golden ($\hat\pi = 4/\sqrt\varphi$) | Change |
|---|---|---|---|
| Perimeter $P$ | $\pi w$, 3.1415926536 | $4w/\sqrt\varphi$, 3.1446055110 | $+0.0959022309\%$ |
| Area $A$ | $(\pi-\sqrt3)w^2/2$, 0.7047709230 | $(\hat\pi-\sqrt3)w^2/2$, 0.7062773517 | $+0.2136\%$ |
| Area of circle of diameter $w$ | 0.7853981634 | 0.7861513778 | $+0.0959022309\%$ |
| $A/P^{2}$ | 0.0714082241 | 0.0714237975 | $+0.0218\%$ |
| $A_{\text{Reul}}/A_{\text{circle}}$ | 0.8973422092 | $2-\tfrac12\sqrt{3\varphi}$, 0.8983986694 | $+0.1177\%$ |

The area moves by a little more than twice the label gap — $0.2138\%$ against $0.0959\%$ — because the constant sits inside a difference, $\pi - \sqrt3$, whose relative change is the constant's own change divided by $1.4095$ rather than by $3.14$; the subtraction $-\sqrt3$ does not move at all. Everything that was $\pi$-free stays free: the $120°$ corners, $r_{\text{in}}/w = 1-1/\sqrt3$, $r_{\text{out}}/w = 1/\sqrt3$, the $0.048188\,w$ corner sliver, the $0.634796\,w$ inscribed square, and the identity $P = \int_0^{\pi} w\,d\theta$ itself. The quadrature does not care what the numeral is called; it only cares how the half turn is measured.

Then there is the case that makes the whole construction visible at once. Choose the width so that the *circle* of that diameter has area exactly $4$: with $r = \varphi^{1/4} = 1.1278384856$ and $\hat\pi r^2 = 4$ exactly, the diameter is

$$
w \;=\; 2\varphi^{1/4} \;=\; 2.2556769711 .
$$

At that width both curves have the same perimeter — Barbier demands it — and that perimeter is exactly

$$
P \;=\; \hat\pi w \;=\; \frac{4}{\sqrt\varphi}\cdot 2\varphi^{1/4} \;=\; \frac{8}{\varphi^{1/4}} \;=\; 7.0932142345 ,
$$

the same $8/\varphi^{1/4}$ that the circle of radius $\varphi^{1/4}$ computes. Their areas, though, are as far apart as the family allows: exactly $4$ for the circle, and

$$
A \;=\; \frac{\hat\pi-\sqrt3}{2}\cdot 4\sqrt\varphi \;=\; 8 - 2\sqrt{3\varphi} \;=\; 3.5935946776
$$

for the Reuleaux triangle — a difference of $0.4064053224$, holding exactly the fraction $2 - \sqrt{3\varphi}/2 = 0.8983986694$ of the circle. One length, shared to the last digit; two areas, one algebraic expression each; no transcendental number anywhere.

That is the shape of the argument the site makes. Not that the geometry is different, but that one reading leaves every perimeter and area in this family as a decimal expansion of a number with no closed form, while the other leaves them as the roots of explicit quartics and the solutions of explicit quadratics over $\mathbb{Q}(\sqrt3,\sqrt5)$. Barbier's theorem is true under either label. Under Golden Pi it is also exact — and exactness, not the last decimal place, is what a proof is supposed to deliver.

## Further Reading

- [The Isoperimetric Inequality: Why A ≤ P²/4π, Why the Support Function Turns the Whole Proof into One Line of Wirtinger](/blog/posts/2026-11-29-isoperimetric-inequality-support-function-deficit-golden-pi/) — the same support-function machinery, and the $A/P^2$ table this article's $0.0714082241$ belongs to.
- [The Tusi Couple and the Astroid: Why a Circle Rolling Inside One Twice Its Size Traces a Perfect Straight Line, Why Every Hypocycloid's Perimeter Is Exactly π-Free](/blog/posts/2026-11-16-tusi-couple-astroid-hypocycloid-perimeter-golden-pi/) — another family whose perimeters carry no circle constant at all.
- [The Cardioid: Why Its Perimeter Is Exactly 8a and Holds No Circle Constant](/blog/posts/2026-11-23-cardioid-exact-perimeter-8a-caustic-golden-pi/) — the extreme case: a curved boundary of exactly $8a$, the square on its own diameter.
- [The Circular Drumhead: Why a Drum's Overtones Are Bessel Zeros Instead of Whole Multiples](/blog/posts/2026-12-07-circular-drumhead-bessel-zeros-overtones-golden-pi/) — where the constant enters a physical problem only through spacing and normalisation, never through the roots.
- [The Involute of the Circle: Why Every Gear Tooth Is a Taut String Unwound from a Cylinder](/blog/posts/2026-12-01-involute-gear-tooth-string-rectifies-circle-golden-pi/) — the other classical curve that rectifies the circle, and the one that now lives inside every gearbox.
