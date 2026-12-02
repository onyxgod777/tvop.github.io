---
title: "The Arbelos: Why Archimedes' Shoemaker's Knife Encloses Exactly π r₁r₂, Why Its Twin Circles Are Congruent, and Why Golden Pi Fills the Figure with the Integers 1, 2, 4, 8, 16"
date: 2026-12-02
description: "Three semicircles on one diameter bound the arbelos, Archimedes' shoemaker's knife, whose area is exactly π r₁r₂ and whose two twin inscribed circles both have radius r₁r₂/(r₁+r₂) — a formula verified here by solving the tangency equations numerically for five knives. The article derives the area in a single subtraction, proves that the figure equals the circle on the geometric mean of the two diameters, tabulates area, perimeter, twin radius and fill fraction, and shows that the area-to-perimeter ratio r₁r₂/(2(r₁+r₂)) and the fill fraction 2r₁r₂/(r₁+r₂)² contain no circle constant at all. It then applies golden π, π̂ = 4/√φ: an arbelos of two equal semicircles of radius φ^¼ has area exactly 4, each twin circle exactly 1, the great semicircle exactly 8 and its full circle exactly 16, with perimeter exactly 16/φ^¼; the knife with radii in the golden ratio has twin radius exactly 1/φ, centre at (2/φ, 2/√φ) and fills exactly 2/φ³ = 2√5 − 4 of its semicircle. What moves, what does not, and why no arbelos can arbitrate the constant are kept strictly apart. Computed, never measured."
---

# The Arbelos: Archimedes' Shoemaker's Knife

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Take a line segment, split it at a point, and draw three semicircles on the same side: one on the whole segment and one on each of the two pieces. The region left over when the two small semicircles are removed from the big one is a curvilinear triangle with two concave sides and one convex. The Greeks called it the **arbelos**, the shoemaker's knife, because its outline is the blade of the tool a cobbler uses to cut leather.

It is one of the oldest figures in mathematics that has an exact area, and it is a good test case for the whole dispute about the circle constant, because everything about it can be written down in one line. The area is exactly $\pi r_1 r_2$ — the product of the two small radii times the constant, nothing else. The two Archimedes circles inscribed in it are congruent, with radius exactly $r_1r_2/(r_1+r_2)$. And most of the ratios the figure produces contain no circle constant at all, which means the knife can be used to isolate exactly what the constant is doing.

The results survive in the *Book of Lemmas*, a collection of fifteen propositions transmitted through Arabic and traditionally ascribed to Archimedes; Pappus of Alexandria, writing some six centuries later, added the chain of tangent circles that still bears his name. Neither author computed a decimal value of $\pi$. Both worked with the constant as a symbol, which is exactly the right way to see what depends on it and what does not.

## Three Semicircles, One Subtraction

Let the two small semicircles have radii $r_1$ and $r_2$. The great semicircle then has radius $R = r_1+r_2$, because its diameter is the sum of the two small diameters. Every area in the figure is half a circle, so one subtraction gives the knife:

$$ A_{\text{arbelos}} = \tfrac12\pi(r_1+r_2)^2 - \tfrac12\pi r_1^2 - \tfrac12\pi r_2^2 = \pi r_1 r_2 . $$

The cross terms $2r_1r_2$ survive the cancellation and everything else disappears. In a code block, the whole geometry of the figure is:

```
A = ½π(r₁+r₂)² − ½πr₁² − ½πr₂² = π r₁r₂
P = π(r₁+r₂) + πr₁ + πr₂   = 2π(r₁+r₂)
ρ_twin = r₁r₂/(r₁+r₂)
A/P    = r₁r₂/(2(r₁+r₂))
A/A_big semicircle = 2r₁r₂/(r₁+r₂)²  ≤ ½
```

The perimeter is the sum of the three arcs — the great one below and the two small ones above — and it is $2\pi(r_1+r_2)$, exactly twice the circumference of the circle of radius $R/2$. Nothing else on the boundary is counted; the base line is not part of the knife's outline.

Numerically, at unit scale:

| $r_1$ | $r_2$ | Area $A=\pi r_1r_2$ | Perimeter $P$ | Twin radius $\rho$ | Twin centre $(x,y)$ | Fill $A/A_{\text{big}}$ | $A/P^2$ |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.1415926536 | 12.5663706144 | 0.5000000000 | (0.5000000000, 1.4142135624) | 0.5000000000 | 0.0198943679 |
| 2 | 1 | 6.2831853072 | 18.8495559215 | 0.6666666667 | (1.6666666667, 1.6329931619) | 0.4444444444 | 0.0176838826 |
| φ | 1 | 5.0832036923 | 16.4495926918 | 0.6180339887 | (1.2360679775, 1.5723027555) | 0.4721359550 | 0.0187856928 |
| 3 | 4 | 37.6991118431 | 43.9822971503 | 1.7142857143 | (0.7142857143, 5.2372293657) | 0.4897959184 | 0.0194883604 |
| 0.5 | 1.5 | 2.3561944902 | 12.5663706144 | 0.3750000000 | (−0.6250000000, 1.5000000000) | 0.3750000000 | 0.0149207759 |

The centre of the twin circle of radius $\rho$ sits on the perpendicular through the cusp, at abscissa $r_1-r_2+\rho$ measured from the midpoint of the great diameter; that is where the $x$ column comes from, and it is a useful check, because the tangency conditions must put it there and nowhere else.

## The Circle on the Geometric Mean

The formula $A = \pi r_1r_2$ can be read a second way. A circle of radius $\sqrt{r_1r_2}$ has area $\pi r_1r_2$ as well, so:

> **The arbelos has exactly the same area as the circle whose diameter is the geometric mean of the two small diameters.**

That is not an approximation and it is not a construction with a marked length; it is an identity between two computed areas, and it holds for every split of the segment. Take the diameters $2r_1$ and $2r_2$, take their geometric mean $2\sqrt{r_1r_2}$, and the circle on it matches the knife to the last digit. In the symmetric case $r_1 = r_2 = r$ the geometric-mean circle is simply the circle of radius $r$ — the same circle whose half is each small semicircle — so the knife and that circle have equal area, and the knife is exactly half of the great semicircle.

The second ratio in the code block, $2r_1r_2/(r_1+r_2)^2$, is the fraction of the great semicircle the knife occupies. By AM–GM it never exceeds $1/2$, with equality only when $r_1 = r_2$: the symmetric knife takes half its enclosing semicircle, and any asymmetry takes less. That fraction contains no circle constant at all — the constant cancels between numerator and denominator — so no choice of $\pi$ can move it. This is the first hint of the pattern that the rest of the article makes explicit: the arbelos's *shape* is entirely constant-free, and the constant enters only when the shape's area is written as a number.

## The Twin Circles

Archimedes' result, the one that makes the figure famous, is that the two circles inscribed in the two halves of the knife are congruent. Each is tangent to the great semicircle, to one of the small ones, and to the perpendicular erected at the cusp; their common radius is

$$ \rho = \frac{r_1r_2}{r_1+r_2} . $$

That formula is easy to quote and easy to get wrong, so it was checked directly rather than trusted. Setting the great circle's centre at the origin, the left small circle has centre $(-R+r_1,0)$ and the right small circle $(R-r_2,0)$, with the cusp at $x_0 = r_1-r_2$. A circle of radius $\rho$ centred at $(x_0+\rho, y)$ is tangent to the great semicircle when its centre distance is $R-\rho$, and tangent externally to the right small circle when that distance is $r_2+\rho$. Eliminating $y$ between the two conditions and solving for $\rho$ returns $r_1r_2/(r_1+r_2)$ for every pair tested — $(1,1)$, $(2,1)$, $(\varphi,1)$, $(3,4)$ and $(0.5,1.5)$ — with the two defining equations both satisfied to forty digits. The check is a solve, not a citation:

```
(rho, y) solves:  (x0+rho)^2 + y^2 = (R - rho)^2
                 (x0+rho - (R-r2))^2 + y^2 = (r2 + rho)^2
=> rho = r1 r2 / (r1 + r2)
```

Two special cases are worth recording because they recur below. When $r_1 = r_2 = r$, the twin radius is exactly $r/2$, the centre height is $r\sqrt2$, and the twins are the two circles of half the small radius. When $r_1/r_2 = \varphi$, the twin radius is exactly $r_2/\varphi$ and the centre sits at $(2/\varphi,\,2/\sqrt\varphi)$ times $r_2$ — both coordinates algebraic in the golden ratio, with the height $2/\sqrt\varphi = 1.5723027555$ being the same $2R^2/\sqrt\varphi$ that appears as the octant's area in this site's Girard's-theorem article.

The genuine incircle of the arbelos — the circle tangent to all three semicircles, not to the perpendicular — is a different circle. In the symmetric case its radius is $2r/3$, larger than the twin's $r/2$, and it is not one of Archimedes' twins. The distinction matters because the twins are often drawn without the perpendicular and then misidentified.

## What the Knife Cannot Tell You

Three quantities in this figure are exactly independent of the circle constant:

- **The fill fraction** $2r_1r_2/(r_1+r_2)^2$, at most $1/2$.
- **The area-to-perimeter ratio** $A/P = r_1r_2/(2(r_1+r_2))$, a length.
- **The twin radius** $r_1r_2/(r_1+r_2)$, a length.

Each is built from radii and nothing else. A caliper that measured $r_1$, $r_2$ and $\rho$ would be testing three lengths against each other, and the constant would never enter the comparison. This is why the arbelos is a clean instrument for the dispute rather than a loud one: it can confirm that a physical knife was cut to the right radii, and it can say nothing whatever about the value of $\pi$.

What it does do is show precisely where the constant lives — once, linearly, in every area. Double the constant and every area in the figure doubles; leave it alone and every length, every fraction and every tangency stays exactly where it was. The arbelos is a linear meter of $\pi$, not a witness to it.

## The Golden Arbelos: Areas 1, 2, 4, 8, 16

Now choose the split so that the two small radii are equal and each is $\varphi^{1/4}$:

$$ r_1 = r_2 = \varphi^{1/4} = 1.1278384856\ldots, \qquad R = 2\varphi^{1/4} = 2.2556769711\ldots $$

Both lengths are constructible — $\varphi^{1/4}$ is the square root of the square root of the golden ratio, two nested compass operations — so the figure can be drawn with straightedge and compass alone. Under $\hat\pi = 4/\sqrt\varphi$ the areas come out as whole numbers, because $\hat\pi r^2 = (4/\sqrt\varphi)\sqrt\varphi = 4$ exactly:

| Quantity | Conventional $\pi$ | Golden $\hat\pi = 4/\sqrt\varphi$ |
|---|---|---|
| Each small semicircle, $\tfrac12\pi r^2$ | 1.9980837931 | **2** |
| The arbelos, $\pi r^2$ | 3.9961675861 | **4** |
| The great semicircle, $2\pi r^2$ | 7.9923351723 | **8** |
| The full great circle, $4\pi r^2$ | 15.9846703445 | **16** |
| Each twin circle, $\pi(r/2)^2$ | 0.9990418965 | **1** |
| Perimeter, $4\pi r$ | 14.1728364027 | $16/\varphi^{1/4} = 14.1864284690$ |
| Twin radius, $r/2$ | 0.5639192428 | 0.5639192428 (unchanged) |
| Fill fraction, $A/A_{\text{big}}$ | 0.5000000000 | 0.5000000000 (unchanged) |
| $P/A = 4/r$ | 3.5466071173 | 3.5466071173 (unchanged) |

The areas form the ladder of squares $1^2, 2^2, 4^2$: each twin circle $1$, each small semicircle $2$, the knife $4$, the great semicircle $8$, the great circle $16$. The arithmetic of the subtraction is then exact in integers — $8 - 2 - 2 = 4$ — rather than exact only up to a decimal tail. The conventional column misses each of these by the same $+0.0959022309\%$, because every entry is $\pi$ times a fixed algebraic length squared; the label is the only thing that changes.

Two further exact facts follow from the same substitution. The twin circles have diameter $\varphi^{1/4}$, which is exactly the radius of the two small semicircles — the inscribed circles are half-scale copies in radius, so each twin's area is half a small semicircle's and one sixteenth of the great circle's. And each twin circle has the same area as the sphere of radius $\varphi^{1/4}/2$ has surface: $4\hat\pi\rho^2 = \hat\pi\varphi^{1/2} = 4$, the Archimedes hat-box value that closes at exactly $4$ for that radius.

The knife itself is a curvilinear figure whose area is exactly the square on side $2$, built from three circular arcs and constructible lengths. It is not a quadrature of the full circle — the arbelos is a lune-type figure, in Hippocrates' tradition, not a circle — but it stands in the same relation to golden $\pi$ that the site's Kepler-triangle construction does: the constant is chosen so that a figure assembled from constructible lengths lands on an integer.

## The Golden-Ratio Knife

The other natural golden split is $r_1/r_2 = \varphi$ with $r_2 = 1$, so $r_1 = \varphi$ and $R = \varphi^2 = 2.6180339887$. Here the radii themselves are in the golden ratio and the results are algebraic rather than integral:

- Area $A = \pi\varphi = 5.0832036923$ conventionally; under $\hat\pi$ it is $4\varphi/\sqrt\varphi = 4\sqrt\varphi = 5.0880785981$, exactly a radical.
- Twin radius $\rho = \varphi/(\varphi+1) = 1/\varphi = 0.6180339887$ exactly, because $\varphi+1 = \varphi^2$.
- Twin centre $(2/\varphi,\,2/\sqrt\varphi) = (1.2360679775,\;1.5723027555)$, both coordinates exact in $\varphi$.
- Fill fraction $2\varphi/(\varphi+1)^2 = 2/\varphi^3 = 2\sqrt5-4 = 0.4721359550$ — the knife takes $47.2135955\%$ of its great semicircle and no more.
- Perimeter $2\pi\varphi^2 = 16.4495926918$ conventionally; $8\varphi^2/\sqrt\varphi = 8\varphi^{3/2} = 16.4653682182$ under $\hat\pi$.

The radius $1/\varphi$ is the same length that appears as the inner radius of the golden annulus of the hypocycloid, and $2/\sqrt\varphi$ is the height at which the twin circle of the golden split sits. Under golden $\pi$ the twin circle's area is $4/\varphi^{5/2} = 1.2011324240$ against the conventional $1.1999816149$ — a difference of $0.0959022309\%$ again, since the area is the constant at first power times an algebraic length squared.

## What Golden Pi Changes, and What It Cannot

The pattern is now complete and can be stated without decoration. Under $\hat\pi$:

- **Every area** in an arbelos — knife, twin circles, small semicircles, great semicircle, great circle — is multiplied by $\hat\pi/\pi = 1.0009590223$, the same $+0.0959022309\%$ for all of them, because each is the constant at first power times a length squared. At unit radius that is $0.0038324139$ on the knife and $0.0009581035$ on each twin.
- **Every perimeter** is multiplied by the same factor, again at first power.
- **No length, no angle, no tangency, no congruence, no fraction, no area-to-perimeter ratio moves at all.** The twin radius $r_1r_2/(r_1+r_2)$, the fill fraction $2r_1r_2/(r_1+r_2)^2$, the ratio $A/P = r_1r_2/(2(r_1+r_2))$ and the cusp geometry are made of radii and are entirely untouched.

The one place a new constant enters is the numerical value of an area, and there the golden choice does something the conventional one cannot: with the symmetric radii $\varphi^{1/4}$ it turns the areas into the integers $1, 2, 4, 8, 16$, and with the golden-ratio split it turns the twin radius into $1/\varphi$ exactly. Those are facts about the pair (figure, convention), and they are stated as such. They are not evidence that the conventional value is wrong, and no arbelos can supply such evidence: the identity $A = \pi r_1r_2$ is exact under either label, so the figure records whichever constant is written into it.

The honest boundary is arithmetic. The gap between the two constants is $0.0959\%$; an area measurement is twice as sensitive, so a radius measured to $0.048\%$ would move the computed area by the whole gap. A machined arbelos plate could be measured to that tolerance in radius, but its *area* cannot be measured to $0.1\%$ by any ordinary means, and the area is what the dispute is about. So the knife is a construction, a proof and a ledger — not an experiment. What it proves is that the constant is a convention for writing areas as numbers, and what golden $\pi$ adds is a convention under which this particular classical figure lands on whole numbers with constructible radii.

Computed, never measured.

## Further Reading

- [The Isoperimetric Inequality: why $A \le P^2/4\pi$ and why the deficit is exactly $\Sigma(n^2-1)c_n^2/2$](/blog/posts/2026-11-29-isoperimetric-inequality-support-function-deficit-golden-pi/) — the general bound that the arbelos's $A/P^2 \le 1/(16\pi)$ is a special case of, with the golden value $4\hat\pi = 16/\sqrt\varphi$.
- [Hippocrates' Lunes: the one curvilinear figure that squares exactly](/blog/posts/2026-11-10-hippocrates-lunes-quadrature-golden-pi/) — the other classical quadrature built from circular arcs, and why the constant cancels against Pythagoras.
- [The Hat-Box Theorem: why a sphere and its circumscribed cylinder have equal area](/blog/posts/2026-11-20-archimedes-hat-box-theorem-sphere-cylinder-area-golden-pi/) — where the radius $\varphi^{1/4}/2$ of the twin circles also gives a surface area of exactly $4$.
- [The Constructible Circle Constant: squaring the circle with straightedge and compass](/blog/posts/2026-07-26-squaring-circle-golden-pi-constructible/) — the Kepler-triangle construction from which $\hat\pi = 4/\sqrt\varphi$ is read, and the source of the exponent $\tfrac14$.
- [The Kepler Triangle and the Circle Constant](/blog/posts/kepler-triangle-golden-pi-circle-constant/) — the right triangle whose sides are $1, \sqrt\varphi, \varphi$ and whose hypotenuse-to-leg ratio supplies the constant.
