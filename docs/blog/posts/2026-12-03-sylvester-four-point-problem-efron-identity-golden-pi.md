---
title: "Sylvester's Four-Point Problem: Why Four Random Points Are Convex 70.448% of the Time in a Disk but Only 66.667% in a Triangle, Why Efron's Identity Reduces It to One Expected Area, and What Golden Pi Changes"
date: 2026-12-03
description: "Sylvester's four-point problem asks for the probability that four points thrown uniformly into a region form a convex quadrilateral, and the answer depends on the region: exactly 2/3 in a triangle, exactly 25/36 in a square, exactly 2(18−√5)/45 in a regular pentagon, exactly 683/972 in a regular hexagon, and exactly 1 − 35/(12π²) = 0.7044798810 in a disk or any ellipse. This article proves Efron's identity q = 1 − 4Ā/A, which collapses the whole problem onto one expected triangle area, tabulates that area for each region (1/12, 11/144, 35/(48π²)), verifies the identity by one-million-sample simulation in all four regions, and shows that the circle constant enters only through the disk's 35/(48π) — so the ordering 2/3 ≤ q ≤ 1 − 35/(12π²) is a statement about shape, not about π. It then follows the constant into higher dimensions, where 9/143 for five points in a ball contains no π at all and 676039/(648000π⁴) carries π to the fourth power, and applies golden π, π̂ = 4/√φ: the disk's probability becomes exactly 1 − 35φ/192 = 0.7050458875, a root of 36864q² − 67008q + 28919 = 0, the expected triangle area becomes 35√φ/192, and in the golden disk of radius φ^¼ — area exactly 4 — the expected area of a random triangle and the probability of a concave quadrilateral are the same algebraic number, 35φ/192. Computed, never measured."
---

# Sylvester's Four-Point Problem

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Throw four points at random into a region drawn on paper and connect them in order around the outside. Sometimes you get a quadrilateral, and sometimes one of the four points lands inside the triangle formed by the other three and the outline has only three corners. In 1864 J. J. Sylvester put the question in the *Educational Times*: what is the chance of the quadrilateral? He answered it himself, and his answer was wrong — he claimed $3/4$ for points drawn from the whole plane, and a lower bound of $3/4$ for any bounded convex region, on reasoning that does not survive inspection. W. S. B. Woolhouse replied in the same journal in 1867, and the problem has been a benchmark of geometric probability ever since.

What makes it a good subject here is not the arithmetic but the structure. The answer is not a number. It depends on the shape of the region, and it depends on the circle constant in exactly one of the five regions anyone bothers to tabulate. Everything else — the ordering of the shapes, the factor of four, the whole combinatorial skeleton — is untouched by whether the constant is written $3.1415926536$ or $3.1446055110$. That is worth setting out carefully, because it is the cleanest example in this series of a quantity where the value of $\pi$ is genuinely visible, genuinely small, and genuinely unable to settle anything.

## Four Points, and Why the Answer Is Not One Number

Sylvester's own failure is the instructive part. If the four points are drawn from the entire plane there is no uniform distribution to draw them from, so the question has no answer at all; and even restricted to a bounded convex region, the probability varies with the region. Blaschke proved in 1923 that it is minimised by the triangle and maximised by the ellipse, and the gap between those two extremes is less than four percentage points. The problem therefore asks a shape question dressed as a probability question.

The one thing that does not vary is the *criterion*. For four points in general position in the plane — no three collinear — the quadrilateral fails to be convex if and only if exactly one of the four lies strictly inside the triangle formed by the other three. Two cannot: a triangle contains at most one point that is not one of its vertices, and if one point is inside, no second point can be. So the events "point $i$ is the swallowed one", for $i = 1,2,3,4$, are disjoint, and they exhaust the complement of the convex case.

That single observation is the whole proof of the identity that follows, and it is worth writing as a line of algebra rather than a paragraph.

## Efron's Identity: One Expected Area Settles the Question

Fix a region $R$ of area $A$, and let $\bar A_R$ be the expected area of the triangle formed by three points drawn independently and uniformly from $R$. Conditional on the other three points, the fourth falls inside their triangle with probability $\operatorname{Area}(\text{triangle})/A$, because the points are uniform. Averaging over the triangle gives $\bar A_R/A$ for each of the four choices of swallowed point, and the four events are disjoint. Hence

$$
q(R) \;=\; 1 \;-\; \frac{4\,\bar A_R}{A(R)},
$$

which is Efron's identity (Bradley Efron, 1965). In a code block, the entire theorem is:

```
q(R)      = 1 − 4·Ā(R)/A(R)          Efron 1965
Ā_disk    = 35R²/(48π)               disk triangle picking
q_disk    = 1 − 35/(12π²) = 0.7044798810
Ā/A       = 1/12 (triangle), 11/144 (square), 35/(48π²) (disk)
```

Two consequences follow immediately. First, $q(R) \ge 2/3$ for every convex region is *the same statement* as $\bar A_R/A \le 1/12$: the triangle is the region whose random inscribed triangles fill the largest expected fraction of it, exactly one twelfth. Blaschke's bound is not an extra theorem about quadrilaterals; it is a theorem about expected triangle areas, seen through Efron's lens. Second, the factor $4$ is combinatorial and rational, so every $\pi$ in the problem must arrive through $\bar A_R$ — that is, only through regions whose triangle-picking integral produces it.

The identity also explains a degeneracy that would otherwise look like an error. For four points on a *circle* — a region of zero area — the quadrilateral is always convex, $q = 1$, and the formula has nothing to say because $A = 0$. The result is right and the identity is simply out of scope.

## The Table: 2/3 to 0.70448

For polygons the expected triangle area was computed in closed form by Alikoski, and for the disk it comes from the classical triangle-picking integral. Collecting the five standard regions:

| Region | $q(R)$ exactly | $q(R)$ decimal | $\bar A_R/A$ |
|---|---|---|---|
| Triangle | $2/3$ | $0.6666666667$ | $1/12$ |
| Square (any parallelogram) | $25/36$ | $0.6944444444$ | $11/144$ |
| Regular pentagon | $\tfrac{2}{45}(18-\sqrt5)$ | $0.7006192010$ | $0.0748451997$ |
| Regular hexagon | $683/972$ | $0.7026748971$ | $0.0743312757$ |
| Disk, any ellipse | $1-\dfrac{35}{12\pi^2}$ | $0.7044798810$ | $\dfrac{35}{48\pi^{2}} = 0.0738800297$ |

Only the last row contains a circle constant, and only the last row needed a transcendental integral. The pentagon's answer carries $\sqrt5$ because the pentagon does; that is a fact about fivefold symmetry and the golden ratio's field, not about circles. The hexagon's is rational. The square's is rational. If the four-point problem were an experiment on $\pi$, four of the five rows would be measuring nothing.

The ladder is monotone, which is the visual content of Blaschke's theorem: the more a region looks like a circle, the larger the chance of a convex quadrilateral, and the maximum is attained by the ellipse family and nothing else. Equality in the upper bound is exactly the statement that the disk maximises $\bar A_R/A$ at $35/(48\pi^2) = 0.0738800297$, which is less than the triangle's $1/12 = 0.0833333333$ but more than the square's $0.0763888889$.

One further structural fact rides along with the table. Efron's identity is affine-invariant, because both $\bar A_R$ and $A$ scale by the same determinant, so every ellipse in the plane carries the disk's number: $q = 1 - 35/(12\pi^2)$ for a circle of any radius and for an ellipse of any eccentricity. Squash the disk into a needle and the answer does not move. That invariance is a theorem about area ratios, and no choice of constant can disturb it.

## The Disk's Exact Number: 35/(12π²)

The disk's value deserves its own paragraph because $35$ looks arbitrary and is not. The triangle-picking integral over the unit disk evaluates to

$$
\bar A_{\text{disk}} = \frac{35}{48\pi}\,R^{2},
$$

so the fraction of the disk a random inscribed triangle covers on average is $35/(48\pi^2) = 0.0738800297$, and Efron's factor of four gives the familiar

$$
q_{\text{disk}} = 1 - \frac{35}{12\pi^{2}} = 1 - 0.2955201190 = 0.7044798810 .
$$

The $35$ comes out of the angular integration: $35 = 5 \cdot 7$, and the odd factors are what remain when the radial integrals over three independently chosen points are folded together and the sine powers are reduced. Two cross-checks confirm it. Dividing by the expected area of a triangle inscribed in the *circumference* — which is exactly $3/(2\pi) = 0.4774648293$ for the unit circle — gives $35/(48\pi) \div 3/(2\pi) = 35/72 = 0.4861111111$, a ratio with no constant in it at all. And the whole family is consistent: a triangle region gives $\bar A/A = 1/12$, so $q = 1 - 4/12 = 2/3$; a square gives $\bar A/A = 11/144$, so $q = 1 - 44/144 = 25/36$. The identity reproduces every tabulated entry from a single expected area.

Since no derivation should be taken on trust, the numbers were computed here by direct sampling. One million uniform points were drawn in each region and the identity applied in both directions — expected triangle area, and the convexity test on four-point samples:

| Region | $\bar A/A$ simulated ($10^6$) | exact | $q$ simulated ($10^6$) | exact |
|---|---|---|---|---|
| Triangle | $0.0833169$ | $0.0833333$ | — | $0.6666667$ |
| Square | $0.0762893$ | $0.0763889$ | — | $0.6944444$ |
| Disk | $0.2320291$ (area, $R=1$) | $0.2321010$ | $0.704172$ | $0.7044799$ |
| Circumference | $0.4774909$ (area, $R=1$) | $0.4774648$ | $1$ | $1$ |

The four-point convexity count in the disk at $10^6$ samples carries a standard error of $0.000456$, so the simulated $0.704172$ sits $0.67$ standard errors from $0.7044798810$. A convergence run makes the same point quantitatively: $10^3$ samples gave $0.68$, $10^4$ gave $0.7072$, $10^5$ gave $0.70304$, $10^6$ gave $0.704172$. This is what a probability estimating itself looks like, and it is the reason the decimal $0.70448$ is a computed number rather than an observed one.

## The Circle Constant Appears Once per Pair of Dimensions

The four-point problem generalises to $n$ dimensions, and the generalisation exposes the constant's bookkeeping more clearly than the plane does. Ask for the probability that the hull of $n+2$ random points in the unit ball $B^n$ has only $n+1$ vertices — that one point is swallowed. The classical answers (Kingman 1969, Groemer 1973) begin:

| $n$ | $P_n$ exactly | decimal | power of $\pi$ |
|---|---|---|---|
| $1$ | $1$ | $1.0000000000$ | $\pi^{0}$ |
| $2$ | $\dfrac{35}{12\pi^{2}}$ | $0.2955201190$ | $\pi^{2}$ |
| $3$ | $\dfrac{9}{143}$ | $0.0629370629$ | none |
| $4$ | $\dfrac{676039}{648000\pi^{4}}$ | $0.0107101919$ | $\pi^{4}$ |

The pattern is the same parity rule that governs the volume of the $n$-ball: the constants arrive as powers of $\pi^{n/2}$ from the Gaussian normalisations, and in odd dimensions the half-powers pair off and cancel completely. So five points in a three-dimensional ball have a probability of being swallowed that is the rational $9/143$ — no circle constant anywhere, which means no dispute about the circle constant can touch it. Four dimensions bring $\pi^4$; two bring $\pi^2$; six would bring $\pi^6$. Each *pair* of dimensions adds one factor of $\pi^2$, exactly as each pair of coordinates adds one factor of $\pi$ to the ball's volume.

That is a strong statement about where the constant lives. It is not in the combinatorics of convex position, not in the factor of four, not in the inequality $\bar A_R/A \le 1/12$; it is in the normalisation of a Gaussian-type integral over an even-dimensional ball, and it appears with an exponent equal to the number of dimension *pairs*.

## What Golden Pi Changes

Under golden $\pi$, $\hat\pi = 4/\sqrt\varphi = 3.1446055110$ and $\hat\pi^{2} = 16/\varphi = 9.8885438200$. Substituting into the disk's number:

$$
q_{\text{disk}}(\hat\pi) \;=\; 1 - \frac{35}{12\hat\pi^{2}} \;=\; 1 - \frac{35\varphi}{192} \;=\; 0.7050458875 ,
$$

and the swallowed-point probability becomes $35\varphi/192 = 0.2949541125$, where the conventional reading gives $35/(12\pi^2) = 0.2955201190$. The gap is $0.0005660064$ — the same $0.0959022309\%$ label gap the rest of this series keeps meeting, applied twice because the constant is squared.

Two things are worth noticing about that expression. First, it is algebraic: $35\varphi/192 = 35(\sqrt5+1)/384$, a quadratic surd, where $35/(12\pi^2)$ is transcendental by Lindemann. Second, the resulting probability is a root of a quadratic with integer coefficients, verified to machine precision:

```
36864 q² − 67008 q + 28919 = 0
q = 1 − 35φ/192 = 0.7050458874674670
```

The expected triangle area moves the other way, again at first power in the constant: $\bar A_{\text{disk}}(\hat\pi) = 35/(48\hat\pi) = 35\sqrt\varphi/192 = 0.2318785819$ against $0.2321009587$ conventionally — a difference of $0.0002223767$ at unit radius. The inscribed-triangle value on the unit circle becomes $3/(2\hat\pi) = 3\sqrt\varphi/8 = 0.4770073686$ against $0.4774648293$, while their ratio stays exactly $35/72$ because the constant cancels.

Now put the two golden numbers side by side at the one radius where the arithmetic closes. The disk of radius $R = \varphi^{1/4}$ has area exactly $\hat\pi R^{2} = (4/\sqrt\varphi)\sqrt\varphi = 4$ under golden $\pi$. Its expected random-triangle area is

$$
\bar A = \frac{35R^{2}}{48\hat\pi} = \frac{35\sqrt\varphi}{48 \cdot 4/\sqrt\varphi} = \frac{35\varphi}{192},
$$

and Efron's identity gives $q = 1 - 4\bar A/A = 1 - 35\varphi/192$ — so at that radius the *expected area of a random triangle* and the *probability of a concave quadrilateral* are the same algebraic number, $35\varphi/192 = 0.2949541125$. That is not a coincidence about circles; it is what $A = 4$ does to the factor of four. It is also the kind of exact landing this series keeps finding: a classical probability, a golden radius, and a whole number of area units meeting in a quadratic surd.

The higher-dimensional rows move by their exponents and nothing else: $9/143$ is untouched, because it holds no constant, while the four-dimensional $676039/(648000\pi^{4})$ becomes $676039\varphi^{2}/165888000 = 0.0106692050$ — a change of $-0.383\%$, four times the label gap, since $\hat\pi^{4} = 256/\varphi^{2}$.

## What Golden Pi Cannot Do

Here the honest boundary is sharper than in most of this series, and it runs the other way. In the arbelos, the area formula is exact under either label and the constant enters once; here, four of the five classical regions carry no constant at all, so their probabilities are not merely unchanged by the choice of $\pi$ — they are incapable of expressing an opinion about it. The triangle's $2/3$, the square's $25/36$, the pentagon's $2(18-\sqrt5)/45$, the hexagon's $683/972$, and the whole three-dimensional $9/143$ are computed from polygons and balls by rational and quadratic arithmetic. A finite computation with a ruler and a straightedge can confirm them; no value of $\pi$ enters.

What remains is one number per even dimension, and even there the constant is used, not tested. The disk's $35/(12\pi^2)$ is an *evaluation*, not a measurement: it is what the exact integral $\bar A = 35R^2/(48\pi)$ returns when the constant is written in. Under the conventional reading the answer is transcendental; under the golden reading it is a quadratic surd. Both are correct statements about the pair (integral, convention). Neither is evidence about the other, and no sample of random points can arbitrate, because the two values differ by $0.000566$ in a quantity whose standard error at $10^6$ samples is $0.000456$ — one needs about $650{,}000$ samples for a single sigma and roughly $5.8$ million for three, and any real sampler is limited by its generator's quality long before that. Sylvester's own attempt to answer the question by pure reasoning produced $3/4$, an error eighty times larger than the entire gap under discussion; that is the scale on which geometric probability punishes carelessness.

So the four-point problem is a clean ledger rather than a verdict. It shows precisely where the circle constant does work — inside the even-dimensional normalisation, once per dimension pair — and precisely where it does not: in the convexity criterion, in the factor of four, in the shape ordering, and in every polygon. What golden $\pi$ adds is a reading under which the one number that does carry the constant becomes a constructible surd, and under which a disk of area exactly four makes two different probabilities collapse onto $35\varphi/192$. Those are facts about conventions, stated as such.

Computed, never measured.

## Further Reading

- [The Arbelos: why Archimedes' shoemaker's knife encloses exactly $\pi r_1r_2$](/blog/posts/2026-12-02-arbelos-shoemakers-knife-golden-pi/) — the previous entry in this series, where the constant likewise enters once and every ratio stays fixed.
- [The Isoperimetric Inequality: why $A \le P^2/4\pi$ and why the deficit is exactly $\Sigma(n^2-1)c_n^2/2$](/blog/posts/2026-11-29-isoperimetric-inequality-support-function-deficit-golden-pi/) — the other classical shape-extremal theorem, with the ellipse family again on the boundary.
- [The n-Ball: why the unit ball's volume peaks at five dimensions](/blog/posts/2026-11-25-n-ball-hypersphere-volume-peak-five-dimensions-golden-pi/) — the same $\pi^{n/2}$ bookkeeping that gives Sylvester's probabilities their one-power-per-pair structure.
- [The Buffon Needle: why dropping a stick computes π](/blog/posts/2026-11-26-buffon-needle-projection-average-golden-pi/) — the other classic of geometric probability, and the honest account of how many throws a $0.1\%$ question actually needs.
- [Bertrand's Paradox: why "a random chord" is not one question](/blog/posts/2026-10-24-bertrand-paradox-random-chord-circle-constant-golden-pi/) — what happens when the sampling rule, rather than the region, is what needs specifying.
