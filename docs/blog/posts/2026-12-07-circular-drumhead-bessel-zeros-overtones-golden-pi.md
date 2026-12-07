---
title: "The Circular Drumhead: Why a Drum's Overtones Are Bessel Zeros Instead of Whole Multiples, Why the Second Mode Sits at 2.2954× the Fundamental, and What Golden Pi Changes"
date: 2026-12-07
description: "A stretched circular membrane obeys the wave equation, and separating it in polar coordinates hands the radial part to Bessel's equation x²J₀″ + xJ₀′ + x²J₀ = 0, whose power series Σ(−1)ᵏx²ᵏ/(4ᵏ(k!)²) contains no circle constant at all — so the overtones are roots of a rational-coefficient series, not multiples of anything: 2.4048255577, 5.5200781103, 8.6537279129, with ratios 1, 2.2954, 3.5985, 4.9033 that the ear hears as a bell rather than a harmonic series; the nodal circles of the (0,3) mode stand at 0.2779a and 0.6379a, the (0,1) mode carries a mean square of J₁(j₀₁)²/2 = 0.1347570620, and the far field settles to J₀(x) ≈ √(2/πx)cos(x − π/4) with consecutive gaps of 3.1412, 3.14159 and 3.1415926 at n = 10, 100 and 1000, so the constant appears in the spacing and in the amplitude, never in the roots; Rayleigh's fixed-area law ω₁ = j₀₁c√(π/A) carries it once under a square root, giving the disk-to-square ratio 0.9593865920 and Faber–Krahn's minimising property, while Weyl's count divides the area by 4π; under Golden Pi, π̂ = 4/√φ, 4π̂ = 16/√φ = 12.5784220441 is a root of y⁴ + 256y² − 65536 = 0, the counting constant becomes exactly √φ/16 = 0.0795012281, the fixed-area fundamental rises 0.0479396244%, a drum of radius φ^¼ = 1.1278384856 has area exactly 4 and circumference exactly 8/φ^¼ = 7.0932142345, and the far-field amplitude becomes √(√φ/2) = 0.7975022412 with a phase shift of 0.0007532144 rad — computed, never measured."
---

# The Circular Drumhead

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Hit a drum and you do not hear a note with its octaves stacked above it. You hear something duller and stranger — a thud with a metallic edge — and the reason is written in one ordinary differential equation. A violin string, a flute, an organ pipe: all of those give overtones at whole multiples of the fundamental, $2f$, $3f$, $4f$, because their standing waves are sines and a sine fits an integer number of half-waves into a fixed length. A circular membrane does not. Its standing waves are Bessel functions, and the numbers that fit into a fixed radius are the zeros of those functions, which are not multiples of anything.

That is the fact this article is about, and it is worth stating precisely because it is usually stated loosely. The overtones of an ideal circular drum are

$$
2.4048,\quad 5.5201,\quad 8.6537,\quad 11.7915,\quad 14.9309,\ \ldots
$$

in units of $c/a$, where $c$ is the wave speed and $a$ the radius. The ratios to the fundamental are $1$, $2.2954$, $3.5985$, $4.9033$, $6.2087$. The second partial is not twice the first; it is about $2.3$ times the first, and that irrational-looking jump is what makes a drum sound like a drum and not like a string.

## The Equation of a Drum

The membrane obeys the wave equation in two spatial dimensions,

$$
\frac{\partial^{2}u}{\partial t^{2}} \;=\; c^{2}\left(\frac{\partial^{2}u}{\partial x^{2}}+\frac{\partial^{2}u}{\partial y^{2}}\right),
$$

with $u = 0$ on the rim $r = a$. Write the solution as $u = T(t)\,W(r,\theta)$ and separate. The time part is a harmonic oscillator, $T'' = -\omega^{2}T$. The angular part is $\Theta'' = -m^{2}\Theta$ with integer $m$, because the field must close up on itself once around the rim. What is left is the radial equation,

$$
r^{2}W'' + rW' + \left(\frac{\omega^{2}r^{2}}{c^{2}} - m^{2}\right)W = 0,
$$

and with $x = \omega r/c$ this is Bessel's equation of order $m$. For the fundamental family $m = 0$ — the modes with no angular dependence, the ones that look like a cone pumping up and down — the solution regular at the centre is $J_{0}(x)$, and the rim condition $J_{0}(\omega a/c) = 0$ turns the problem into a root-finding problem. Nothing more.

Two features of that derivation are worth pausing on. First, no circle constant was introduced anywhere: not in the Laplacian, not in the separation, not in the boundary condition. Second, the angular quantum number $m$ is an integer for a topological reason — a field that returns to itself after one turn — and not because of any numerical accident. Those two facts will matter in the last section.

## J₀ Without a Circle

Write the series:

$$
J_{0}(x) \;=\; \sum_{k=0}^{\infty} \frac{(-1)^{k}}{4^{k}\,(k!)^{2}}\,x^{2k}
\;=\; 1 - \frac{x^{2}}{4} + \frac{x^{4}}{64} - \frac{x^{6}}{2304} + \cdots
$$

Every coefficient is rational. The function is defined by a power series with rational coefficients, its zeros are the roots of a polynomial limit whose coefficients are rational, and therefore the zeros are *not* multiples of any constant — they are algebraic-computational objects determined by the series alone. This is the structural point behind the drum's inharmonicity, and it is also the reason a circle constant cannot be smuggled into the roots: there is no place to put it.

The series converges everywhere and oscillates forever, with the amplitude dying as $x^{-1/2}$. For large argument,

$$
J_{0}(x) \;=\; \sqrt{\frac{2}{\pi x}}\,\cos\!\left(x - \frac{\pi}{4}\right) + O\!\left(x^{-3/2}\right),
$$

and here the constant finally appears — twice, once in the amplitude and once in the phase. It appears because the far field is a standing wave whose wavelength in $x$ is a full turn of the cosine, and a turn is where a circle constant lives. The roots, at large $n$, are then spaced by that wavelength, which is why consecutive gaps settle toward the constant even though no individual root is a multiple of it.

Numerically, at $x = 1000$ the asymptotic form gives $0.0247860980$ against the true $0.0247866862$ — an error of $2.37\times10^{-5}$ relative, which is the $O(x^{-3/2})$ term behaving as advertised.

## The Zeros, Tabulated

Computed from the series to thirty digits and rounded here:

| $n$ | $j_{0,n}$ | $j_{0,n}/j_{0,1}$ | $j_{0,n}/(n-\tfrac14)$ |
|---:|---:|---:|---:|
| 1 | 2.4048255577 | 1.0000000000 | 3.2064340772 |
| 2 | 5.5200781103 | 2.2954172674 | 3.1543303491 |
| 3 | 8.6537279129 | 3.5984846740 | 3.1468101497 |
| 4 | 11.7915344390 | 4.9032805730 | 3.1444091842 |
| 5 | 14.9309177085 | 6.2087321310 | 3.1433510971 |
| 6 | 18.0710639679 | 7.5145009620 | 3.1427937337 |
| 7 | 21.2116366299 | 8.8204471060 | 3.1424646860 |
| 8 | 24.3524715307 | 10.1265023010 | 3.1422543910 |
| 10 | 30.6346064684 | 12.7388060900 | 3.1420109200 |
| 15 | 46.3411883717 | 19.2700831100 | 3.1417754830 |

The table contains an honest trap, and it is worth walking into it deliberately. Look at $n = 4$: $j_{0,4}/3.75 = 3.1444091837$ — within $2\times10^{-4}$ of $4/\sqrt\varphi = 3.1446055110$, or six parts in a hundred thousand. It is a striking coincidence, and it is exactly that: a coincidence. The ratio column drifts steadily downward, reaching $3.1417754830$ by $n = 15$, and the drift continues without limit toward $3.1415926536$. Anyone who stopped at $n = 4$ and declared the asymptotic constant settled could be refuted by computing one more row. That is the discipline this site applies to every number it prints: the next term is the test.

## Where Whole Multiples Fail

| Interval | Ratio (computed) | Nearest small rational | Error |
|---|---:|---:|---:|
| $f_2/f_1$ | 2.2954172674 | $9/4 = 2.25$ | 2.02% |
| $f_3/f_1$ | 3.5984846740 | $18/5 = 3.6$ | 0.04% |
| $f_4/f_1$ | 4.9032805730 | $5$ | 1.94% |
| $f_5/f_1$ | 6.2087321310 | $31/5 = 6.2$ | 0.14% |

There is no scheme here. The near-misses at $3.5985$ and $6.2087$ are not evidence of an underlying rational grid; they are the shallow end of a sequence that never repeats. A string's overtones are rational multiples *by construction* — the boundary condition is "$n$ half-waves fit", and $n$ is an integer. A drum's boundary condition is "$J_{0}$ vanishes", and the vanishing points answer to a Bessel series rather than to an integer count. The difference between a harmonic and an inharmonic spectrum is therefore the difference between a sine and a Bessel function, which is the difference between a straight boundary and a round one.

Add the angular family and the spectrum thickens further: the first mode with one nodal diameter has $j_{1,1} = 3.8317059702$, so the pair $(m,n) = (1,1)$ sits at $1.5933405057$ times the axisymmetric fundamental. Two modes this close, sounding together and beating, are part of why a real drum's attack sounds noisy rather than pitched.

## Nodal Circles

For the axisymmetric mode $(0,n)$ the membrane is divided into $n-1$ concentric nodal circles at radii $j_{0,k}/j_{0,n}$, $k = 1,\ldots,n-1$, measured in units of $a$:

| Mode | Nodal radii | First antinode centre |
|---|---|---:|
| $(0,2)$ | 0.43565064 | inner disk |
| $(0,3)$ | 0.27789475, 0.63788441 | inner disk |
| $(0,5)$ | 0.16106348, 0.36970789, 0.57958446, 0.78973943 | inner disk |

These are ratios of zeros, and a ratio of two roots of the same series is scale-free. Nothing about a circle constant enters: a nodal radius is the answer to "where does the $k$-th oscillation change sign, as a fraction of where the $n$-th does". Jiggle the drum's radius and this table does not move by a digit. Jiggle the tuning and it does not move either. Only the shape of the boundary could move it, and the boundary is a circle by assumption.

Mean-square displacement is the other scale-free statement worth having. On the unit disk the $(0,1)$ mode has

$$
\int_{0}^{1} x\,J_{0}(j_{0,1}x)^{2}\,dx \;=\; \frac{J_{1}(j_{0,1})^{2}}{2} \;=\; 0.1347570620,
$$

verified numerically to fifteen digits, with $J_{1}(j_{0,1}) = 0.5191474973$. For the second mode the same integral reads $0.0578900693$ and for the third $0.0368431756$. All pure algebra in the zeros.

## The Far Field: Gaps That Settle

| $n$ | $j_{0,n+1} - j_{0,n}$ |
|---:|---:|
| 10 | 3.1412137450 |
| 100 | 3.1415886950 |
| 1000 | 3.1415926140 |

The spacing converges, and the convergence rate is visible: each tenfold increase in $n$ buys roughly one more correct digit. The asymptotic law $j_{0,n} \approx \pi(n - \tfrac14)$ is likewise a statement about *spacing*, not about any single root. Its error, computed directly, falls from $0.0486$ at $n = 1$ (2.02%) to $0.00835$ at $n = 5$ (0.056%), $0.00408$ at $n = 10$, $0.00080$ at $n = 50$ and $3.98\times10^{-5}$ at $n = 1000$ — a clean $1/n$ decay, exactly as the Bessel expansion predicts.

So the constant's role in a drum is precisely this: it is the asymptotic wavelength, the amplitude normaliser and the phase offset. It is not a property of any individual overtone. Any claim that a drum "computes $\pi$" is therefore a claim about a limit, and limits are computed, never measured — a distinction this site enforces on itself everywhere.

## Rayleigh's Fixed-Area Law

Put the constant's single appearance in the frequency formula on display. With the rim condition $\omega a/c = j_{0,1}$,

$$
\omega_{1} \;=\; \frac{j_{0,1}\,c}{a} \;=\; j_{0,1}\,c\sqrt{\frac{\pi}{A}}, \qquad A = \pi a^{2}.
$$

The constant enters exactly once, under a square root, because the area of a disk carries it once and the radius is the square root of the area. For the square membrane of side $L$ the lowest admissible mode is $m = n = 1$, with $k = \pi\sqrt{2}/L$, so its fundamental is $\omega = \pi\sqrt2\,c/\sqrt{A}$ and a disk of the same area sounds *lower* than a square by

$$
\frac{\omega_{\text{disk}}}{\omega_{\text{square}}} \;=\; \frac{j_{0,1}}{\sqrt{2\pi}} \;=\; 0.9593865920.
$$

Rayleigh conjectured in *The Theory of Sound* (1877) that among all membranes of a given area the disk has the lowest fundamental frequency; the conjecture was proved as the Faber–Krahn inequality, and the equality case is the disk. The computed ratio above is that inequality made concrete: for unit area the square sits at $\pi\sqrt2 = 4.4428829382$ in units of $c$ and the disk at $j_{0,1}\sqrt\pi = 4.2624423205$. The drum therefore sits at the bottom of a variational ladder, and the number that puts it there, $j_{0,1}$, is a Bessel zero rather than a circle constant. What the circle contributes is the conversion from radius to area.

## The Counting Law: Area Over 4π

Count the modes with $j_{m,n} < K$ and the count grows like the area:

$$
N(K) \;\sim\; \frac{A\,K^{2}}{4\pi} \;=\; \frac{a^{2}K^{2}}{4}
\quad (a = 1),
$$

which is Weyl's law in two dimensions: one mode per $(2\pi)^{2}/A$ of wave-vector area, because the allowed wave-vectors fill a lattice of density $A/(2\pi)^{2}$ in the plane. In two dimensions the constant appears squared and cancels one of its two copies, leaving $1/(4\pi)$ — the same $1/(4\pi)$ that shows up in the solid-angle normalisation, in the Coulomb constant and in the Gaussian-beam divergence.

That fragility is worth naming: the constant here is not multiplying a length, it is dividing an area in wave-vector space. Change the label and the *count* changes, even though no mode's shape does.

## What Golden Pi Changes

Take the site's value $\hat\pi = 4/\sqrt\varphi = 3.1446055110$, with $\varphi = (1+\sqrt5)/2$ and $\hat\pi^{2} = 16/\varphi = 9.8885438200$. Three quantities move, and they move in exactly the way the algebra says.

**The counting constant.** $1/(4\hat\pi) = \sqrt\varphi/16 = 0.0795012281$, against the conventional $0.0795774715$ — a change of $-0.0959022309\%$, which is precisely the label gap, since the constant appears to the first power. The Golden-π constant is algebraic: $y = \sqrt\varphi/16$ satisfies $y^{2} = \varphi/256$, and $\varphi^{2} = \varphi + 1$ turns that into

$$
65536\,y^{4} - 256\,y^{2} - 1 = 0,
$$

verified to $4\times10^{-31}$ at $y = 0.0795012281$ (the residual is rounding, not error). Likewise $4\hat\pi = 16/\sqrt\varphi = 12.5784220441$ is a root of

$$
y^{4} + 256\,y^{2} - 65536 = 0,
$$

because $\varphi\,y^{2} = 256$ and $\varphi^{2} = \varphi + 1$ give $65536 = 256y^{2} + y^{4}$; the computed left side at $y = 12.5784220441$ is $-1.3\times10^{-26}$.

**The fixed-area fundamental.** Because $\omega_{1} = j_{0,1}c\sqrt{\pi/A}$, a membrane of fixed area gains

$$
\sqrt{\frac{\hat\pi}{\pi}} - 1 \;=\; +0.0479396244\%,
$$

half the label gap, since the constant sits under a square root. In absolute terms the unit-area drum moves from $2.4048255577$ to $2.4059784220$ in units of $c$. The disk-to-square ratio falls from $0.9593865920$ to $0.9589268860$ — a change of $-0.0479166533\%$, again half the gap, because in this ratio both constants sit under the same square root.

**The far-field amplitude and phase.** The asymptotic form becomes

$$
J_{0}(x) \;\approx\; \sqrt{\frac{2}{\hat\pi x}}\,\cos\!\left(x - \frac{\hat\pi}{4}\right),
$$

with amplitude $\sqrt{2/\hat\pi} = \sqrt{\sqrt\varphi/2} = 0.7975022412$ against $0.7978845608$, and a phase offset of $(\hat\pi - \pi)/4 = 0.0007532144$ rad. The zeros themselves, the node radii, the ratio table and the mean-square values do not move at all, because they are roots and ratios of a rational series — a useful reminder that the label lives in the *conversion*, not in the eigen-structure.

**A golden drum.** Choose the radius $r = \varphi^{1/4} = 1.1278384856$. Its area is exactly

$$
\hat\pi r^{2} = \frac{4}{\sqrt\varphi}\cdot\sqrt\varphi = 4,
$$

its circumference is exactly $2\hat\pi r = 8/\varphi^{1/4} = 7.0932142345$, and its fundamental is $j_{0,1}/r = 2.1322428597$ in units of $c$ — a frequency that mixes the algebraic $\varphi^{1/4}$ with the non-algebraic $j_{0,1}$, which is the honest exception here: the drum's *geometry* turns algebraic under Golden Pi, but its *spectrum* remains a matter of computing roots.

The pattern is consistent with every figure this blog has examined. Where a quantity is a ratio of the figure's own parts, the constant is absent and nothing moves. Where a quantity converts a radius into an area, a circumference or a count, the constant appears exactly once per power, and the Golden-π reading is algebraic where the conventional one is transcendental. A drum is a good test case because it hands you both kinds of quantity in the same object: an inharmonic spectrum that owes nothing to any circle, and a frequency law whose only constant is the one that turns a radius into an area.

## Further Reading

- [The Cissoid of Diocles](/blog/posts/2026-12-06-cissoid-diocles-doubling-cube-three-circles-golden-pi/) — a curve with finite area and infinite perimeter, and exactly three circles under the constant.
- [The Cone's Development](/blog/posts/2026-12-05-cone-development-sector-geodesic-loop-golden-pi/) — a flat sheet, one point of curvature, and the constant appearing once per turn.
- [The Helix](/blog/posts/2026-12-04-helix-unrolled-cylinder-pythagoras-golden-pi/) — where curvature carries no constant at all and Pythagoras carries the whole of it.
- [The n-Ball](/blog/posts/2026-11-25-n-ball-hypersphere-volume-peak-five-dimensions-golden-pi/) — one power of the constant per pair of dimensions, and the peak at five.
- [Girard's Theorem](/blog/posts/2026-11-30-girard-spherical-excess-solid-angle-golden-pi/) — why an excess of angle is an area, and why a defect is not a measurement.
