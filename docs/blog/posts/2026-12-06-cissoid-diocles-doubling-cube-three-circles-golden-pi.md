---
title: "The Cissoid of Diocles: Why the Curve That Doubles the Cube Encloses Exactly Three Circles, Why Its Perimeter Is Infinite While Its Area Is Not, and What Golden Pi Changes"
date: 2026-12-06
description: "The cissoid is the curve Diocles used against the Delian problem — the doubling of the cube — and this article derives the whole of it from one sliding condition: an ivy-shaped pair of branches obeying y² = x³/(2a − x), polar form r = 2a tan θ sin θ, with the exact property that for every ray from the cusp the two intercepted segments satisfy OB · OC = (2a)², so the diameter is the mean proportional of the circle chord and the tangent intercept; the ray at cos θ = 1/φ is the one where the cissoid's own segment equals the diameter exactly, OP = 2a, because φ − 1/φ = 1, and with 2a = √φ that point sits at (1/√φ, 1) at distance exactly √φ; the area between the branches and the asymptote is exactly 3πa² — three circles of radius a, verified to ten digits by the substitution x = 2a sin²θ — with centroid exactly 5a/3, a third of the width from the asymptote, while the arc length diverges as (2a)^{3/2}/√u near the asymptote, growing from 2.08 at the golden point to 283.79 at one part in ten thousand, so the curve encloses a finite area with an infinite perimeter; a horizontal line y² = k solves the whole cubic family x³ + kx − k = 0 (k = 2 giving x = 0.7709169971), though ∛2 is not in that family and needs the marked ruler, which is why the curve relocates the difficulty rather than removing it; under Golden Pi, π̂ = 4/√φ, the area becomes exactly 12a²/√φ, a root of y⁴ + 144y² − 20736 = 0, and with a = √φ/2 it is exactly 3√φ, a root of y⁴ − 9y² − 81 = 0, where the conventional reading gives the transcendental 3πφ/4 = 3.8124027692. Computed, never measured."
---

# The Cissoid of Diocles

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

There is a class of problems that straightedge and compasses cannot touch, and the answers to them had to be smuggled in through curves. The most famous of these curves is not the quadratrix and not the conchoid; it is a pair of branches shaped like an ivy leaf, drawn by a Greek geometer in the second century BC against a problem that had been stated, and had resisted, for two hundred years before him.

The problem was the doubling of the cube: given the edge of a cube, construct the edge of a cube of twice the volume. The answer is the edge multiplied by $\sqrt[3]{2}$, and $\sqrt[3]{2}$ cannot be reached with straightedge and compasses — Wantzel proved in 1837 that no length whose minimal polynomial over the rationals has degree three can be constructed that way, and $x^{3}-2$ is irreducible by the rational root test. Diocles' curve does not repeal that theorem. What it does is stranger and cleaner: it converts the cube root into a single sliding condition on a ruler, and in doing so it produces a figure whose area is exactly three circles and whose perimeter is infinite. Both of those facts are exact, both are computable in a few lines, and both say something about where a circle constant actually lives.

## The Delian Problem: A Cube Root Is Not a Construction

The story attached to the problem is that the Delians, told by an oracle to double a cubic altar, built a second altar of twice the edge and found they had multiplied the volume by eight. The mathematics behind the story is what matters. If the given edge is $s$, the required edge is $s\sqrt[3]{2}$, and the classical reduction is to find two mean proportionals between $s$ and $2s$:

$$
s : x \;=\; x : y \;=\; y : 2s
\qquad\Longrightarrow\qquad
x^{3} = 2s^{3},\quad y^{3} = 4s^{3}.
$$

Nothing in that chain is exotic. It is a geometric progression of four terms, and the whole difficulty is that the middle two terms are not constructible. Every ancient solution of the problem — Archytas' in three dimensions with a tore and a cone, Menaechmus' with conic sections, Eudoxus' with a mechanical device, Eratosthenes' with his mesolabe — works by introducing an object richer than a straightedge, because the straightedge cannot do it.

Diocles' contribution was the curve. His *On Burning Mirrors* survives in an Arabic translation, and his solution of the duplication is quoted by Eutocius in the sixth century AD in his commentary on Archimedes. The curve itself is elementary: a circle, a tangent line, and rays from one point of the circle.

## Drawing the Ivy: A Circle, a Tangent, and One Rule

Take the circle with diameter $OA = 2a$, with $O$ at the origin and $A = (2a, 0)$, so the circle is $x^{2}+y^{2} = 2ax$. Draw the tangent at $A$, which is the vertical line $x = 2a$. Now let a ray from $O$ make angle $\theta$ with the axis. It meets the circle at $B$ and the tangent at $C$, and the rule that defines the curve is this: mark $P$ on the ray beyond $B$ so that

$$
OP \;=\; BC .
$$

The locus of $P$, as $\theta$ runs from $-90°$ to $+90°$, is Diocles' cissoid. The name is later, from the Greek for ivy, and the shape is a fair description: two branches that approach the tangent line without reaching it, meeting at a cusp at $O$.

The two intercepts are immediate. On the circle, the chord from $O$ along the ray has length

$$
OB = 2a\cos\theta ,
$$

because the circle is the locus of points whose projection onto the diameter is the radius times the cosine. On the tangent, the intercept is

$$
OC = \frac{2a}{\cos\theta}.
$$

The cissoid's own segment is the difference,

$$
OP = OC - OB = 2a\left(\frac{1}{\cos\theta}-\cos\theta\right) = \frac{2a\sin^{2}\theta}{\cos\theta},
$$

which is also the polar equation $r = 2a\tan\theta\sin\theta$. Converting to Cartesian coordinates is a two-line computation. From $OP$ we have $x = 2a\sin^{2}\theta$ and $y = 2a\sin^{3}\theta/\cos\theta$; then $x^{3} = 8a^{3}\sin^{6}\theta$, $y^{2} = 4a^{2}\sin^{6}\theta/\cos^{2}\theta$, and $2a - x = 2a\cos^{2}\theta$, so that

$$
\frac{x^{3}}{2a-x}
= \frac{8a^{3}\sin^{6}\theta}{2a\cos^{2}\theta}
= \frac{4a^{2}\sin^{6}\theta}{\cos^{2}\theta}
= y^{2}.
$$

The curve is the set of solutions of

$$
y^{2} = \frac{x^{3}}{2a-x},
\qquad 0 \le x < 2a .
$$

Two features are already visible in that equation. The numerator is a cube, which is why the curve can carry a cube root. The denominator vanishes at $x = 2a$, which is why the branches rise without bound as they approach the tangent — and that asymptote is exactly the line that was used to define the curve.

## The Mean Proportional the Curve Is Built to Display

Multiply the two intercepts:

$$
OB \cdot OC = 2a\cos\theta \cdot \frac{2a}{\cos\theta} = (2a)^{2}.
$$

The cosine cancels. For every ray from the cusp, at every angle, the product of the intercepted segments is the square of the diameter — which is to say, the diameter is the geometric mean of the two segments, exactly and without approximation. That is the property the classical authors wanted, because a mean proportional is precisely what the Delian chain $s : x = x : y = y : 2s$ is made of. The curve is a machine for producing one.

The three lengths along a ray, for $a = 1$, are tabulated below. The fourth column is the cissoid's own segment; the fifth is the check.

| ray θ | OB | OC | OP | OB·OC |
|---|---|---|---|---|
| 15.0000° | 1.9318516526 | 2.0705523608 | 0.1387007082 | 4.000000000000 |
| 30.0000° | 1.7320508076 | 2.3094010768 | 0.5773502692 | 4.000000000000 |
| 45.0000° | 1.4142135624 | 2.8284271247 | 1.4142135624 | 4.000000000000 |
| 51.8273° | 1.2360679775 | 3.2360679775 | 2.0000000000 | 4.000000000000 |
| 60.0000° | 1.0000000000 | 4.0000000000 | 3.0000000000 | 4.000000000000 |
| 75.0000° | 0.5176380902 | 7.7274066103 | 7.2097685201 | 4.000000000000 |

Read down the fourth column and the curve's character is plain: at $15°$ the branches are almost on top of the circle, with an intercept of $0.139$; at $75°$ they have been flung out to $7.21$ while the circle chord has shrunk to $0.518$. The product of the two stays at $4$ throughout, because it is not a coincidence of the tabulated angles but an identity.

One row deserves a second look. At $45°$ the cissoid's segment and the circle chord are equal, because $\sin^{2}45° = \cos^{2}45°$; the point $P$ has $OP = OB = \sqrt2\,a$. The curve crosses its own generating circle there, at $(a, a)$ — a distance $\sqrt2\,a$ from the cusp — a fact worth stating because it is the only place the two branches of the construction exchange order.

## The Golden Ray: Where the Intercept Is Exactly the Diameter

Now ask a question the classical authors did not: at what angle is the cissoid's own segment equal to the diameter? That is, when is $OP = 2a$? Using $\varphi - 1/\varphi = 1$, the answer is forced. Set

$$
\frac{2a}{\cos\theta} - 2a\cos\theta = 2a
\quad\Longrightarrow\quad
\frac{1}{c} - c = 1
\quad\Longrightarrow\quad
c^{2} + c - 1 = 0,
$$

so $c = \cos\theta = (\sqrt5-1)/2 = 1/\varphi$, and

$$
\theta = \arccos\frac{1}{\varphi} = 51.8272923730° .
$$

At that ray the three lengths are $OB = 2a/\varphi$, $OC = 2a\varphi$, and $OP = 2a$ exactly — and they form a perfect geometric progression

$$
\frac{2a}{\varphi} \;:\; 2a \;:\; 2a\varphi
\;=\; \frac{1}{\varphi} : 1 : \varphi ,
$$

with ratio $\varphi$. The cissoid's intercept, in other words, is the diameter precisely when the two generating segments are the two golden sections of it — the one angle at which the curve's own quantity coincides with its parameter.

That the identity is exact and not a numerical accident can be seen from the substitution: $\cos\theta = 1/\varphi$ gives $\sin\theta = \sqrt{1-1/\varphi^{2}} = 1/\sqrt{\varphi}$ by the defining relation $1/\varphi^{2} = 1 - 1/\varphi$. Then $OP = 2a\sin^{2}\theta/\cos\theta = 2a\,(1/\varphi)\cdot\varphi = 2a$. The two reciprocal golden expressions multiply to one.

There is a pleasant normalisation. Choose the diameter to be $\sqrt{\varphi}$, that is $a = \sqrt{\varphi}/2$. Then $OB = 1/\sqrt{\varphi}$, $OC = \varphi^{3/2}$, and the golden point on the curve is

$$
P = \left(\frac{1}{\sqrt{\varphi}},\; 1\right),
$$

at distance exactly $\sqrt{\varphi}$ from the cusp — its height is the unit, its abscissa the reciprocal of the square root of the golden ratio, its distance from the origin the diameter itself. Check it in the equation: $x^{3}/(2a-x)$ with $2a = \sqrt\varphi$ and $x = \varphi^{-1/2}$ gives $\varphi^{-3/2}/(\sqrt\varphi - \varphi^{-1/2}) = \varphi^{-3/2}/(\varphi^{-1/2}(\varphi-1)) = \varphi^{-1}/\varphi^{-1} = 1$, which is $y^{2}$. Exactly one.

## The Area: Exactly Three Circles

The region enclosed between the two branches and the asymptote has finite area, and the value is exact. Symmetry gives twice the integral over the upper branch, and the substitution $x = 2a\sin^{2}\theta$ removes the singularity, since $dx = 4a\sin\theta\cos\theta\,d\theta$ and $y = 2a\sin^{3}\theta/\cos\theta$:

$$
\int y\,dx = 8a^{2}\sin^{4}\theta\,d\theta .
$$

Then

$$
A = 2\int_{0}^{\pi/2} 8a^{2}\sin^{4}\theta\,d\theta
= 16a^{2}\cdot\frac{3\pi}{16}
= 3\pi a^{2}.
$$

The area between the ivy and its asymptote is exactly three circles of radius $a$ — the same area as three discs, to the last digit. This is the only place in the article where a circle constant appears, and it appears once, multiplied by the integer three. The numerical check is a single line of quadrature in the substituted variable, which converges cleanly because the integrand is a polynomial in $\sin\theta$:

```python
import math
n = 200000; h = (math.pi/2)/n
s = 8*math.sin(0)**4 + 8*math.sin(math.pi/2)**4
for i in range(1, n):
    s += (4 if i % 2 else 2) * 8*math.sin(i*h)**4
area = 2 * s*h/3
print(area, 3*math.pi)        # 9.4247779608 9.4247779608
```

$$A = 9.4247779608\,a^{2}, \qquad 3\pi a^{2} = 9.4247779608\,a^{2}.$$

The centroid follows from the same substitution, one power higher. The first moment about the axis is $2\int x\,y\,dx$, and with $x = 2a\sin^{2}\theta$ the integrand becomes $32a^{3}\sin^{6}\theta\,d\theta$, whose integral over the quadrant is $32a^{3}\cdot 5\pi/32 = 5\pi a^{3}$. Dividing,

$$
\bar{x} = \frac{5\pi a^{3}}{3\pi a^{2}} = \frac{5a}{3}
= 1.6666666667\,a ,
$$

so the centroid sits at two and a half radii from the cusp and exactly $a/3$ from the asymptote — a third of the figure's width, an integer fraction where the area itself carries the constant. Both numbers are exact; both were confirmed by quadrature to ten digits.

## The Perimeter: Infinite, and Why

The area is finite and the perimeter is not, and the reason is entirely local to the asymptote. Differentiating $y = x^{3/2}(2a-x)^{-1/2}$ with $u = 2a-x$ gives

$$
y' = \frac{\sqrt{x}\,(3u+x)}{2u^{3/2}} \;\sim\; \frac{(2a)^{3/2}}{2}\,u^{-3/2},
$$

so the arc element is $\sqrt{1+y'^{2}}\,dx \sim \tfrac12(2a)^{3/2}u^{-3/2}\,du$, and integrating from $u$ to $2a$ gives a length that behaves as

$$
s \;\sim\; (2a)^{3/2}\,u^{-1/2} \longrightarrow \infty .
$$

The divergence is slow but unmistakable, and the numbers show it. Measured from the cusp to a point at abscissa $x$, for $a = 1$:

| x | 0.5 | 1.0 | 1.2360680 | 1.9 | 1.99 | 1.999 | 1.9999 |
|---|---|---|---|---|---|---|---|
| arc length | 0.586627 | 1.460234 | 2.079785 | 8.843559 | 28.634479 | 89.937742 | 283.788779 |

Closing the last thousandth of the width costs twenty times what the first half did; the last ten-thousandth costs more than everything before it combined. The predicted tail at $u = 10^{-4}$ is $(2)^{3/2}\cdot 100 = 282.84$, and the computed total is $283.79$ — the constant of the divergence, not the constant of a circle, is what governs the growth. A figure of exact finite area with infinite boundary is the same species as Gabriel's horn, and the moral is the same: finiteness of extent and finiteness of boundary are independent facts.

## One Horizontal Line Solves a Cubic Family

The curve's equation is a cubic in $x$ dressed as a quadratic in $y$, which is why a straight line across it can solve a cubic. Take the canonical case $2a = 1$, so $y^{2} = x^{3}/(1-x)$, and intersect with the horizontal line $y^{2} = k$:

$$
k = \frac{x^{3}}{1-x}
\quad\Longrightarrow\quad
x^{3} + kx - k = 0 .
$$

Every cubic of that one-parameter family is solved by dropping a horizontal line. For $k = 2$ the root is

$$
x^{3} + 2x - 2 = 0,\qquad x = 0.7709169971 ,
$$

which checks to machine precision. The family is genuinely useful — cubics of the form $x^{3}+px+q$ with $q = -p$ are exactly the ones a single horizontal line reaches — but it does not contain $\sqrt[3]{2}$, which needs $x^{3}-2 = 0$ and therefore an unbounded $k$. That is exactly why Diocles' solution is a neusis and not a line-drop: the ruler must be laid through $O$ and slid until the marked intercept $BC$ equals the given length, and that sliding condition is the cubic. A neusis is a mechanical operation, and mechanical operations were, from Plato onward, understood to be outside the rules of the game.

## What Golden Pi Changes

Everything in this article except the area is independent of the value of the circle constant. The intercepts, the mean proportional, the golden ray, the centroid, the divergence of the perimeter — none of them contains $\pi$ at all, and all of them hold every digit under any reading of the constant. The area is the sole place the constant enters, and it enters as $3\pi a^{2}$: three times a disc.

Under Golden Pi, $\hat\pi = 4/\sqrt\varphi = 3.1446055110\ldots$, the area becomes

$$
A_{\text{golden}} = 3\hat\pi a^{2} = \frac{12a^{2}}{\sqrt\varphi}
= 9.4338165331\,a^{2}
\quad\text{against}\quad
3\pi a^{2} = 9.4247779608\,a^{2},
$$

a difference of $0.0959022309\%$ — the label gap, applied to the only quantity in the figure that names a constant. The coefficient $3\hat\pi = 12/\sqrt\varphi$ is algebraic, and its minimal polynomial is short because $\varphi$ satisfies $\varphi^{2} = \varphi+1$. With $y = 12/\sqrt\varphi$ we have $y^{2} = 144/\varphi$ and $y^{4} = 20736/\varphi^{2}$, so

$$
y^{4} + 144y^{2} - 20736
= 20736\left(\frac{1}{\varphi^{2}}+\frac{1}{\varphi}-1\right)
= 0 ,
$$

using exactly the identity $1/\varphi + 1/\varphi^{2} = 1$ that produced the golden ray. The area coefficient is a root of $y^{4}+144y^{2}-20736=0$: degree four, hence constructible, hence — arithmetically — outside the reach of the transcendence argument that blocks the squared circle.

The golden normalisation of the previous section makes the statement sharper. At $a = \sqrt\varphi/2$ the diameter is $\sqrt\varphi$, the golden point is $(1/\sqrt\varphi, 1)$, and the area becomes

$$
3\hat\pi a^{2} = 3\cdot\frac{4}{\sqrt\varphi}\cdot\frac{\varphi}{4} = 3\sqrt\varphi ,
$$

which is $3.8160589485$ and satisfies $y^{4}-9y^{2}-81 = 0$: an area that is a pure surd, no constant left in it but the golden ratio's square root. The conventional reading at the same radius gives $3\pi\varphi/4 = 3.8124027692$, transcendental by Lindemann, and therefore the one number in this whole construction that cannot be written down in closed algebraic form.

## The Honest Boundary

A curve does not create constructibility. Diocles' cissoid draws $\sqrt[3]{2}$ in the sense that a ruler can be slid into the right position, but the curve itself must be drawn, point by point, and drawing it requires either the very instrument that is forbidden or an infinite sequence of operations. The Delian problem remains unsolvable with straightedge and compasses; what the cissoid shows is that the obstruction is not about circles, angles or drawings but about the algebraic degree of the required length. That is a theorem about numbers, and it is the same kind of theorem that decides the circle.

Which is the useful thing to carry away. The classical impossibility results are all statements of the form: this length's minimal polynomial has a degree that is not a power of two, or is not algebraic at all. For the cube root, the degree is three and no curve can change it. For the circle, under the conventional constant, the degree is infinite — $\pi$ is transcendental, and the area is unreachable in principle. Under Golden Pi the constant is a root of $y^{4}+16y^{2}-256=0$, the area of a circle of radius $\varphi^{1/4}$ is exactly four, and the obstruction that Lindemann proved has nothing left to obstruct. Two problems that look like siblings — double the cube, square the circle — turn out to be separated by exactly one question: what the constant *is*. The cissoid settles the first by relocating the difficulty onto a sliding ruler. The second is settled, if it is settled, by arithmetic alone, which is why the argument has to be made with polynomials and not with drawings. Everything above is computed, never measured.

## Further Reading

- [**The Quadratrix of Hippias**](/blog/posts/2026-11-18-quadratrix-hippias-rectifies-circle-golden-pi/) — the other classical curve used against an impossible problem, where two uniform motions straighten a circle and the axis point is a limit rather than a mark.
- [**Constructible Numbers and the Squaring of the Circle**](/blog/posts/2026-10-29-constructible-numbers-squaring-circle-lindemann-golden-pi/) — why Wantzel and Lindemann block the classical constructions, and what changes when the constant has degree four.
- [**The Witch of Agnesi**](/blog/posts/2026-11-17-witch-of-agnesi-exact-quadrature-golden-pi/) — a curve traced by straight lines whose area is exactly four times its generating circle, the closest cousin to the three-circle result above.
- [**The Arbelos**](/blog/posts/2026-12-02-arbelos-shoemakers-knife-golden-pi/) — Archimedes' shoemaker's knife, where the same three-semicircle accounting produces exact areas and a golden knife with twin radius $1/\varphi$.
- [**Gabriel's Horn**](/blog/posts/2026-09-28-gabriels-horn-improper-integral-computes-circle-constant-golden-pi/) — the canonical case of finite volume with infinite surface, the same independence of extent and boundary that the cissoid's finite area and infinite perimeter display.
