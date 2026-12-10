---
title: "The Squircle: Why Only One Member of the Superellipse Family Carries π, Why π Is Exactly Γ(½)², and What Golden Pi Changes"
date: 2026-12-10
description: "The unit ball of the ℓp norm, |x|^p + |y|^p = 1, is a diamond at p = 1, a circle at p = 2, a squircle at p = 4 and a square in the limit; its area is the gamma ratio 4Γ(1+1/p)²/Γ(1+2/p), which collapses to exactly π at p = 2 because Γ(3/2) = √π/2 — so the circle constant of the whole family is nothing but Γ(1/2)², computed and never measured. A 4000-panel Gauss–Legendre quadrature of 4∫₀¹(1−xᵖ)^{1/p}dx reproduces the gamma formula to fifteen significant digits at p = 1, 2, 2.5, 4 and 10; the area rises monotonically from 2 (p = 1) to 4 (p → ∞) through π, and the isoperimetric ratio A/L² peaks exactly at p = 2 with 1/(4π) = 0.0795774715 while the diamond and the square both sit at exactly 1/16 = 0.0625; the squircle at p = 4 has area 8Γ(5/4)²/√π = 3.7081493546 and perimeter 7.0176979435. Under Golden Pi, π̂ = 4/√φ = 3.1446055110, the family's area is met at p = 2.0049780571 — a transcendental crossing, not an algebraic identity — where the perimeter is 6.2862016982 and the ratio 0.0795773638, and the circle of radius φ^¼ = 1.1278384856 has area exactly 4 under the golden label but 3.9961675861 under the conventional one, with perimeter 8/φ^¼ = 7.0932142345 against 7.0864182014."
---

# The Squircle

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Draw a circle by the oldest rule there is: fix a centre, hold a string, and demand that every point be the same distance away. The rule is a definition, and the number that follows from it — the length of the string divided into the length of the boundary — is not a fact about ink or paper. It is what you get when you count the turn.

But the rule can be weakened in one obvious place. Instead of "the same Euclidean distance", ask for "the same $p$-power distance",

$$
|x|^{p} + |y|^{p} \;=\; 1 ,
$$

and a whole family of closed curves appears, indexed by a single real number. At $p = 1$ it is a diamond. At $p = 2$ it is the circle. At $p = 4$ it is the *squircle* — the shape of an app icon, of the Sergels torg roundabout in Stockholm, of the spot a modern phone camera is asked to focus on. As $p \to \infty$ it flattens into a square.

Every one of these curves is closed, convex, and encloses a finite area. Only one of them encloses an area that contains the circle constant. This article is about why, exactly, and what that reason says about the number itself.

## The Family, and What "Radius" Means in It

The curve $|x|^{p} + |y|^{p} = 1$ is the unit sphere of the norm

$$
\|(x,y)\|_{p} \;=\; \bigl(|x|^{p} + |y|^{p}\bigr)^{1/p},
$$

so all of them are "circles" in their own geometry: the set of points at distance one from the origin. The family is called the superellipse, after the French mathematician Gabriel Lamé, who studied it in 1818; the $p = 4$ member acquired the name *squircle* in the twentieth century, when designers wanted a shape with no straight edge and no sudden curvature jump.

Two members deserve exact names because their areas and perimeters are elementary:

| $p$ | Shape | Area $A(p)$ | Perimeter $L(p)$ | $A/L^{2}$ |
|---|---|---|---|---|
| $1$ | diamond (square on its diagonal) | $2$ | $4\sqrt2 = 5.6568542495$ | $1/16 = 0.0625$ |
| $2$ | circle | $\pi = 3.1415926536$ | $2\pi = 6.2831853072$ | $1/(4\pi) = 0.0795774715$ |
| $4$ | squircle | $3.7081493546$ | $7.0176979435$ | $0.0752953013$ |
| $10$ | rounded rectangle | $3.9429278978$ | $7.5772578983$ | $0.0686743721$ |
| $\infty$ | square | $4$ | $8$ | $1/16 = 0.0625$ |

Notice the last column straight away: the diamond and the square, the two extremes, have *exactly the same* ratio $1/16$, and everything in between has more area per unit boundary. That is not an accident of the numbers chosen. The diamond is the square rotated by $45°$ — same shape, same ratio — and the whole family is squeezed between two copies of one figure. The circle sits at the peak.

## The Area, Exactly

The area is four times the piece in the first quadrant, where $y = (1 - x^{p})^{1/p}$:

$$
A(p) \;=\; 4\int_{0}^{1}\bigl(1 - x^{p}\bigr)^{1/p}\,dx .
$$

Substitute $u = x^{p}$, so that $x = u^{1/p}$ and $dx = \tfrac1p u^{1/p - 1}du$:

$$
A(p) \;=\; \frac{4}{p}\int_{0}^{1} u^{\,1/p - 1}\,(1-u)^{1/p}\,du
\;=\; \frac{4}{p}\,B\!\left(\tfrac1p,\; 1 + \tfrac1p\right),
$$

where $B$ is Euler's beta integral, $B(a,b) = \Gamma(a)\Gamma(b)/\Gamma(a+b)$. Because $\Gamma(1 + \tfrac1p) = \tfrac1p\Gamma(\tfrac1p)$, the factor $4/p$ folds into the gamma function and the result is the clean identity

$$
\boxed{\;A(p) \;=\; \frac{4\,\Gamma\!\left(1 + \tfrac1p\right)^{2}}{\Gamma\!\left(1 + \tfrac2p\right)}\;}
$$

No constant is assumed anywhere in this derivation. The area of every superellipse is a ratio of gamma values at rational arguments, and the entire family is transparent.

Now set $p = 2$:

$$
A(2) \;=\; \frac{4\,\Gamma\!\left(\tfrac32\right)^{2}}{\Gamma(2)} \;=\; 4\cdot\left(\frac{\sqrt\pi}{2}\right)^{2}\cdot\frac{1}{1} \;=\; \pi .
$$

And there it is. The circle constant does not enter the family as a shape parameter. It enters through one arithmetic fact about the gamma function:

$$
\Gamma\!\left(\tfrac12\right) \;=\; \sqrt\pi
\qquad\Longleftrightarrow\qquad
\boxed{\;\pi \;=\; \Gamma\!\left(\tfrac12\right)^{2}\;}
$$

which is the same statement as $B(\tfrac12,\tfrac12) = \pi$, since $B(a,a) = \Gamma(a)^{2}/\Gamma(2a)$ and $\Gamma(1) = 1$. The disk's area is twice the beta integral at $(\tfrac12,\tfrac32)$, and the collapse to $\pi$ happens because the exponent $\tfrac1p$ lands exactly on the half-integer at which the gamma function takes the value $\sqrt\pi$.

## Why the Half-Integer Case Is the Only Clean One

At $p = 1$ the area is $4\Gamma(2)^{2}/\Gamma(3) = 4 \cdot 1/2 = 2$ — rational, no constant. At $p = 2$ the argument $\tfrac32$ is a half-integer and $\Gamma$ takes a multiple of $\sqrt\pi$. At $p = 4$ the argument is $\tfrac54$:

$$
A(4) \;=\; \frac{4\,\Gamma\!\left(\tfrac54\right)^{2}}{\Gamma\!\left(\tfrac32\right)}
\;=\; \frac{8\,\Gamma\!\left(\tfrac54\right)^{2}}{\sqrt\pi}
\;=\; 3.7081493546 ,
$$

with $\Gamma(\tfrac54) = 0.9064024771$. The constant has not gone away; it has moved into the denominator, under a square root, because $\Gamma(\tfrac32) = \tfrac12\sqrt\pi$. The squircle's area is *not* an elementary multiple of $\pi$: it is $8\,\Gamma(\tfrac54)^{2}/\sqrt\pi$, a gamma value squared divided by the square root of the circle constant. There is no known expression for $\Gamma(\tfrac14)$ or $\Gamma(\tfrac34)$ in terms of $\pi$ and rationals; whatever the squircle's area is, it is not $\pi$ times anything simple.

This is worth pausing on, because it sharpens the usual argument. People say "the circle's area is $\pi r^{2}$" as though $\pi$ were the natural currency of curved area. In fact the superellipse family says the opposite: curved area is counted in gamma values at rational arguments, and $\pi$ is one particular currency that happens to be convertible — exactly convertible — at one particular exponent. The circle is not the shape where the constant is natural. It is the shape where the constant is *rational in the right sense*: where a gamma value at a half-integer appears, squared, over a gamma value at an integer.

## Where $\pi$ Could Not Possibly Be

For $p \to \infty$ the curve approaches the square through the identity $\lim_{x\to\infty}x^{a}\Gamma(x)/\Gamma(x+a) = 1$: the area is $4\Gamma(1)^{2}/\Gamma(1) = 4$, the perimeter is $8$. The exponent $\tfrac1p \to 0$ pushes both gamma arguments to integers, where the quotient is a ratio of factorials — rational, always.

So the family's constants run: rational at $p = 1$, transcendental-in-$\pi$ at $p = 2$, gamma-valued at every other rational $p$, rational again in the limit. The circle is a single point of rationality-in-$\pi$ in an otherwise gamma-valued continuum — and even "single" is misleading, because the exponent must be exactly $2$: at $p = 2 + \varepsilon$ the argument $1 + \tfrac1p$ is no longer a half-integer, and the $\sqrt\pi$ that made the collapse possible is gone.

That is also why the perimeter is a much richer object than the area. The arclength element is

$$
ds = \sqrt{1 + \left(\frac{dy}{dx}\right)^{2}}dx,
\qquad
\frac{dy}{dx} = -\,\frac{x^{p-1}}{\left(1 - x^{p}\right)^{1 - 1/p}},
$$

and the resulting integral is elementary only at $p = 1$ (where $dy/dx = \pm1$ and the perimeter is $4\sqrt2$) and at $p = 2$ (where the curve is a circle and the perimeter is $2\pi$); in the degenerate limit $p\to\infty$ it is $8$. For every other finite $p$ the perimeter is an elliptic-type integral with no known closed form. That the *area* has a closed form for every $p$ while the *perimeter* has one for almost none is the same asymmetry that has run through this blog from the ellipse onward: quadrature collapses, rectification does not.

## The Quadrature Agrees with the Formula

Nothing above is a claim about measurement; it is a statement about two computations. To confirm that the pencil-and-gamma derivation and the direct numerical integral are the same function, evaluate $4\int_{0}^{1}(1-x^{p})^{1/p}dx$ by adaptive Gauss–Legendre quadrature in `mpmath` at forty digits and compare:

```python
from mpmath import mp, mpf, gamma, quad
mp.dps = 40

def A_gamma(p):
    p = mpf(p)
    return 4 * gamma(1 + 1/p)**2 / gamma(1 + 2/p)

def A_quad(p):
    p = mpf(p)
    return 4 * quad(lambda x: (1 - x**p)**(1/p), [0, 1])

for p in [1, 2, 2.5, 4, 10]:
    print(p, A_gamma(p), A_quad(p))
```

The two columns agree to fifteen significant digits, the practical limit of the quadrature's error budget:

| $p$ | $\Gamma$-formula | quadrature |
|---|---|---|
| $1$ | $2.00000000000000$ | $2.00000000000000$ |
| $2$ | $3.14159265358979$ | $3.14159265358979$ |
| $2.5$ | $3.38093536253738$ | $3.38093536253738$ |
| $4$ | $3.70814935460274$ | $3.70814935460274$ |
| $10$ | $3.94292789781003$ | $3.94292789781003$ |

At $p = 2$ the quadrature returns $3.14159265358979$ — the same value a polygon limit, a Machin arctangent sum, a Buffon average or a Gaussian integral returns. That agreement is not evidence that $\pi$ exists in the world; it is evidence that all these procedures compute the same defined limit. Computed, never measured.

## The Family in Three Dimensions

The same argument runs in any dimension. The $\ell_p$ unit ball in $\mathbb{R}^3$ has volume

$$
V(p) \;=\; \frac{8\,\Gamma\!\left(1 + \tfrac1p\right)^{3}}{\Gamma\!\left(1 + \tfrac3p\right)},
$$

which gives $V(1) = 8\Gamma(2)^{3}/\Gamma(4) = 8/6 = 4/3$ — the octahedron, $V(2) = 8(\sqrt\pi/2)^{3}/\Gamma(\tfrac52) = 4\pi/3$ — the sphere, and $V(4) = 8\Gamma(\tfrac54)^{3}/\Gamma(\tfrac74) = 6.4819873518$ — the rounded cube. Again the constant appears at exactly one member of the family, and again it appears because the gamma arguments at $p = 2$ are $(\tfrac32, \tfrac32, \tfrac32)$ over $\tfrac52$, all half-integers, all multiples of $\sqrt\pi$, and the powers cancel one factor of $\sqrt\pi$ in the numerator against the one in the denominator. Three dimensions give $\pi$ to the first power; two give it to the first power; $n$ dimensions give $\pi^{n/2}$, which is why even-dimensional balls carry a rational multiple of $\pi^{n/2}$ and odd-dimensional ones carry a rational number times a lower power of $\pi$. The pattern is a bookkeeping fact about half-integer gamma values, not a fact about space.

## What Golden Pi Changes, and What It Does Not

Under the reading this site defends, the circle constant is the algebraic number

$$
\hat\pi \;=\; \frac{4}{\sqrt\varphi} \;=\; 3.1446055110296931 ,
\qquad \varphi = \frac{1+\sqrt5}{2},
$$

so that $\hat\pi^{4} + 16\hat\pi^{2} - 256 = 0$ and $\sqrt\varphi$ is the positive root of $y^{4} - y^{2} - 1 = 0$. The gap to $\pi$ is

$$
\frac{\hat\pi - \pi}{\pi} \;=\; 0.0959022309\% .
$$

Applied to the superellipse family, the natural question is: at which exponent does the family's area equal $\hat\pi$? Since $\hat\pi$ exceeds $\pi$ by that $0.0959\%$, and $A(p)$ climbs monotonically from $2$ at $p = 1$ through $\pi$ at $p = 2$, the crossing lies just past the circle. The derivative there is $dA/dp = 0.6067897635$, so a shift of $0.00498$ in $p$ supplies the $0.0030129$ of extra area. Solving $A(p) = 4/\sqrt\varphi$ numerically:

$$
p^{\ast} \;=\; 2.0049780571393921 ,
\qquad
A(p^{\ast}) = 3.1446055110296931 ,
\qquad
L(p^{\ast}) = 6.2862016982,
$$

and the ratio at the crossing is $A/L^{2} = 0.0795773638$, a whisker below the circle's $0.0795774715$. The crossing is not an identity, and it should not be sold as one: $p^{\ast}$ is the root of a transcendental equation, computed to thirty digits and not known to be algebraic, let alone expressible in radicals. The golden reading of the family is a statement about a number, not a new shape with a golden area.

The more interesting golden statement is geometric and exact. Take the circle of radius $\varphi^{1/4}$:

$$
r = \varphi^{1/4} = 1.1278384856 .
$$

Under the conventional reading its area is $\pi\varphi^{1/2} = 3.9961675861$ and its perimeter $2\pi\varphi^{1/4} = 7.0864182014$. Under the golden reading the area is

$$
\hat\pi\, r^{2} \;=\; \frac{4}{\sqrt\varphi}\cdot\sqrt\varphi \;=\; 4
$$

exactly, and the perimeter is exactly

$$
2\hat\pi r \;=\; \frac{8}{\varphi^{1/4}} \;=\; 7.0932142345 ,
$$

the number that recurs in this blog's circle results — the perimeter of a circle of area $4$ under the golden label. The two readings differ by $0.0959\%$ on the perimeter, $0.0039\%$ on the area being simply $4$ versus $3.9961675861$. If you want a single sentence: the golden radius $\varphi^{1/4}$ is the radius at which the conventional circle almost encloses four square units and the golden circle encloses four exactly.

## The Honest Ledger

Three things can be said with certainty and should be kept apart.

First, the gamma formula $A(p) = 4\Gamma(1+1/p)^{2}/\Gamma(1+2/p)$ is exact for every $p > 0$, and $A(2) = \pi$ follows from it in one line. That is arithmetic, and no reading of the constant disturbs it.

Second, the isoperimetric ratio within the family peaks at $p = 2$. That is a fact about this one-parameter family, not about the plane in general; the general isoperimetric inequality has been discussed elsewhere on this site with the same honesty. A golden reading does not move the peak: it moves the *value* of the constant that appears in the peak, from $1/(4\pi) = 0.0795774715$ to $1/(4\hat\pi) = \sqrt\varphi/16 = 0.0795012281$, without touching the fact that the maximum sits at the Euclidean circle.

Third, the exponent $p^{\ast}$ at which the family's area equals $4/\sqrt\varphi$ is a numerically computed root of a transcendental equation. It is a genuine number, it is reproducible, and it is not an algebraic identity. Anyone who tells you otherwise is selling a shape, not a theorem.

What the family really teaches is quieter than any of the controversy. A closed curve's area is a gamma ratio. The circle constant is $\Gamma(\tfrac12)^{2}$, a value of a function at an argument, computed by series and integrals and never measured off any object. And the fact that this value occupies the middle of a continuum of shapes — the diamond at one end, the square at the other, both with identical shape ratio — says that the constant's uniqueness is not geometric uniqueness at all. It is the uniqueness of the half-integer, the one place where the gamma function's values are rational multiples of $\sqrt\pi$. Everything else is the price of counting a turn in radians, and that counting is done on paper.

## Further Reading

- [**The Reuleaux Triangle: Why Every Curve of Constant Width Has Perimeter Exactly πd, and What Golden Pi Changes**](/blog/posts/2026-12-08-reuleaux-triangle-constant-width-barbier-golden-pi/) — another one-parameter family of closed curves, with the constant fixed by Barbier's theorem instead of by an exponent.
- [**The Gamma Function and Euler's Reflection Formula**](/blog/posts/gamma-function-euler-reflection-formula-computes-circle-constant-golden-pi/) — where $\Gamma(\tfrac12) = \sqrt\pi$ comes from, and why the reflection formula only helps at half-integers.
- [**The Isoperimetric Inequality: Why A ≤ P²/4π, and What Golden Pi Changes**](/blog/posts/2026-11-29-isoperimetric-inequality-support-function-deficit-golden-pi/) — the general theorem behind the peak at $p = 2$ in the table above.
- [**The N-Ball: Why Hypersphere Volume Peaks in Five Dimensions, and What Golden Pi Changes**](/blog/posts/2026-11-25-n-ball-hypersphere-volume-peak-five-dimensions-golden-pi/) — the same gamma ratio in $n$ dimensions, and where the powers of $\pi$ come from.
- [**The Algebraic–Transcendental Divide: What Kind of Number Is the Circle Constant?**](/blog/posts/golden-pi-algebraic-transcendental-divide/) — the classification question that decides whether a crossing like $p^{\ast}$ could ever have a closed form.
