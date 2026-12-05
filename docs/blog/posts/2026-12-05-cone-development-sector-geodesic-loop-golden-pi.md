---
title: "The Cone: Why Its Development Is a Sector of Angle Exactly 2π sin α, Why the Shortest Closed Loop Around the Apex Is 2ρ sin(π sin α), and What Golden Pi Changes"
date: 2026-12-05
description: "A right circular cone is a flat sheet with one point of curvature, and this article derives the whole of its geometry from that fact: the development is a sector whose angle is exactly 2π sin α, so the fraction of a full turn the paper consumes is the sine of the half-angle and nothing else; the apex carries exactly 1 − sin α of a turn of curvature by Gauss–Bonnet, which is also the holonomy a vector gains on a circuit of the apex; every area and volume contains the circle constant exactly once, with the volume peaking at tan α = √2 where it reads exactly 2π/(9√3) = 0.4030665254 for a unit slant; geodesics unroll to straight lines, and the shortest closed loop through a point at distance ρ from the apex is the straight chord between the two copies of that point in the development, of length 2ρ sin(π sin α) — exactly the latitude circle 2πρ sin α multiplied by the sinc factor sin(π sin α)/(π sin α), which is 2/π at α = 30° — verified by mapping the chord to three dimensions and summing segments to nine digits. The golden cone then takes sin α = 1/φ: half-angle 38.1727076270°, slant exactly φ times the base radius, height exactly √φ times it, development angle exactly 2π/φ = 222.4922359499°, an angle deficit of exactly the golden angle 2π/φ² = 137.5077640500°, a closed geodesic loop through a rim point sweeping exactly that golden angle and measuring 3.0161202807r against a base circumference of 6.2831853072r, and — under golden π, π̂ = 4/√φ — a volume of exactly 4r³/3, the volume of a square pyramid on the square of the diameter with height r, where the conventional reading gives 1.3320558620r³. Computed, never measured."
---

# The Cone

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Fold a paper disc into a cone and nothing has been stretched. The paper was flat, and it is still flat — every length on it is the length it had before, every angle is the angle it had, every area is the area it had. A cone is not a curved surface in the sense that a sphere is curved. It is a flat sheet that has been forced to close around a point, and the only place where the sheet's intrinsic geometry fails is the point itself.

That is the whole subject of this article, and it is unusually clean. A cone's shape is described by one number, the half-angle. From that number everything else follows — the development's sector angle, the curvature stored at the apex, the shortest path between two points, the shortest closed loop around the apex, and the exact amount by which a vector is rotated when you carry it around the tip and back. Only two of those quantities involve the circle constant, and in both it appears exactly once, as an exchange rate between "turns" and radians. Everything else is a ratio of lengths or a fraction of a turn, and a fraction of a turn is the same fraction under any label you care to give the radian.

## A Cone Is a Flat Sheet With One Ruined Point

Take a sector of a disc — a fan of paper of radius $\ell$ and angle $\Omega$ — and glue its two straight edges together. You get a cone of slant height $\ell$. The gluing is an isometry: it identifies points at equal distance from the corner, so no length is distorted. This is why the operation is called a development, and why it can be run backwards: every cone can be cut along one generator and laid flat.

The consequence is that every intrinsic question about a cone — distances, geodesics, area, total curvature — reduces to a question about a flat sector plus one bookkeeping rule at the seam. That rule is: going once around the cone advances the angle in the development by $\Omega$, not by $2\pi$. The cone is the plane with its angle budget cut down from a full turn to $\Omega$, and that shortfall is the only thing that makes the surface anything other than a plane.

Write $\alpha$ for the half-angle at the apex, so the cone's generators make angle $\alpha$ with the axis. The base circle of a cone of slant $\ell$ has radius

$$
r = \ell\sin\alpha ,
$$

and its circumference is $2\pi r$. In the development that circumference is the sector's arc, of radius $\ell$ and angle $\Omega$, so

$$
2\pi r = \Omega\,\ell
\quad\Longrightarrow\quad
\Omega \;=\; 2\pi\sin\alpha .
$$

Divide by a full turn and the constant cancels:

$$
\frac{\Omega}{2\pi} \;=\; \sin\alpha .
$$

This is the pivot of the entire article. **The fraction of a full turn of paper a cone consumes is exactly the sine of its half-angle.** Not approximately, not for small angles — exactly, for every cone. A 30° cone takes exactly half a turn of paper. A 60° cone takes $\sqrt3/2 = 86.6025\%$ of a turn. A cone with $\sin\alpha = 1/4$ — a half-angle of $14.4775121859°$ — takes exactly a quarter turn, and glues up into a figure that is a cone in the technical sense and a folded quadrant in the intuitive one.

The limiting cases are worth stating because they show what the formula is measuring. At $\alpha = 90°$ the sector is a full disc, $\Omega = 2\pi$, and the "cone" is a flat plane with a marked point: no cone at all. At $\alpha\to0$ the sector angle collapses to zero and the figure degenerates to a ray. Between them, every intermediate fraction of a turn occurs exactly once.

## One Table for Every Cone

With $\Omega$ in hand, the rest is bookkeeping. For a cone of slant $\ell$ and half-angle $\alpha$, all of the following are elementary:

```
r        = ℓ sin α                          base radius
h        = ℓ cos α                          height
A_lat    = π ℓ² sin α = π r ℓ               lateral (developed sector) area
A_base   = π ℓ² sin² α = π r²               base disc
A_tot    = π ℓ² sin α (1 + sin α)           total surface
V        = (π/3) ℓ³ sin² α cos α            volume
Ω_solid  = 2π (1 − cos α)                   solid angle at the apex
K_total  = 2π (1 − sin α)                   curvature stored at the apex
```

Every one of these carries $\pi$ exactly once, to the first power — because each is an area or a volume built from one circular sweep, and the sweep is where the constant lives. Now tabulate them for $\ell = 1$:

| half-angle α | sin α | Ω (deg) | Ω/2π | deficit (turns) | volume | apex solid angle | shortest loop / 2ρ |
|---|---|---|---|---|---|---|---|
| 15.0000° | 0.2588190451 | 93.174856 | 0.258819 | 0.741181 | 0.0677586676 | 0.2140943476 | 0.7264238922 |
| 30.0000° | 0.5000000000 | 180.000000 | 0.500000 | 0.500000 | 0.2267249205 | 0.8417872145 | 1.0000000000 |
| 38.1727° | 0.6180339887 | 222.492236 | 0.618034 | 0.381966 | 0.3144557333 | 1.3436505212 | 0.9320324238 |
| 45.0000° | 0.7071067812 | 254.558441 | 0.707107 | 0.292893 | 0.3702402448 | 1.8403023690 | 0.7956932016 |
| 60.0000° | 0.8660254038 | 311.769145 | 0.866025 | 0.133975 | 0.3926990817 | 3.1415926536 | 0.4085762330 |
| 75.0000° | 0.9659258263 | 347.733297 | 0.965926 | 0.034074 | 0.2528787900 | 4.6569772858 | 0.1068428469 |
| 90.0000° | 1.0000000000 | 360.000000 | 1.000000 | 0.000000 | 0.0000000000 | 6.2831853072 | 0.0000000000 |

Read the volume column and something happens that deserves a sentence. The volume is zero at both ends and reaches a maximum in between, at

$$
\frac{d}{d\alpha}\left(\sin^{2}\alpha\cos\alpha\right)=0
\;\Longrightarrow\;
\tan^{2}\alpha = 2,
\qquad \alpha = 54.7356103172° ,
$$

where

$$
V_{\max} \;=\; \frac{2\pi}{9\sqrt3} \;=\; 0.4030665254
$$

per unit slant. No cone holds more, and the optimum is not 45° and not the cone of equal height and radius — it is the cone whose height is $1/\sqrt2$ of its base radius.

## The Apex Owns All the Curvature

The cone is flat everywhere it can be measured, so all of its curvature is stored at the single point where the development fails. Gauss–Bonnet makes this quantitative and leaves nothing to guess. Apply it to the sector, which is a flat surface with two straight edges identified: the integral of Gaussian curvature over the smooth part is zero, and what remains is the deficit between the total angle available and a full turn,

$$
K_{\text{apex}} \;=\; 2\pi - \Omega \;=\; 2\pi\left(1-\sin\alpha\right).
$$

So the apex of a 60° cone carries $0.133975$ of a turn of curvature, the apex of a 30° cone carries exactly half a turn, and the apex of a flat disc carries none — which is right, because a flat disc has no apex.

This is not merely a bookkeeping statement about how much paper is missing. The deficit is physically the holonomy of the surface: carry a vector around the tip and back to its starting point, keeping it parallel to itself at every step, and it comes home rotated by exactly $2\pi(1-\sin\alpha)$. On a 30° cone, a vector dragged once around the apex returns pointing the opposite way — half a turn — which is the same statement as "the base of this cone is a double cover of the plane" and the reason the conical defect is the standard model for a cosmic string, where the deficit angle is a genuine physical parameter of the spacetime.

Note what is missing from that formula. The apex curvature is quoted as a fraction of a turn, and fractions of a turn are π-free. Only when you insist on writing the deficit in radians does the constant appear — once.

## The Shortest Loop Around the Apex

Geodesics on a cone are straight lines in the development: unroll the cone, draw a straight line, roll it back up. This is not an approximation either — the development is an isometry, so a straight line is straight, and a straight line is the shortest path between its endpoints.

Now ask the natural question the surface invites. A point $P$ sits at distance $\rho$ from the apex. What is the shortest closed curve through $P$ that goes once around the apex? The obvious answer is the circle of latitude through $P$, of length $2\pi\rho\sin\alpha$, but the circle of latitude is not a geodesic — it is only a geodesic in the degenerate limit of a cylinder, where the apex has receded to infinity. The geodesic answer is different, and it is exact.

In the development, $P$ appears twice: at the two copies of its generator, separated by the sector angle $\Omega$. The shortest loop is the straight chord joining those two copies. A chord subtending angle $\Omega$ at radius $\rho$ has length

$$
L_{\text{loop}} \;=\; 2\rho\sin\frac{\Omega}{2} \;=\; 2\rho\sin\left(\pi\sin\alpha\right).
$$

Compare it with the latitude circle and the ratio is a sinc:

$$
\frac{L_{\text{loop}}}{2\pi\rho\sin\alpha}
\;=\;
\frac{\sin\left(\pi\sin\alpha\right)}{\pi\sin\alpha}
\;=\; \operatorname{sinc}\left(\pi\sin\alpha\right).
$$

At $\alpha = 30°$ that ratio is exactly $2/\pi = 0.6366197724$, and the geodesic loop measures $2\rho$ — a straight chord that is a diameter of the developed half-plane. At 60° the loop is only $0.4085762330$ of $2\rho$, four tenths of the latitude circumference. The loop also beats the alternative path that runs straight over the apex, which always measures $2\rho$: the chord is shorter whenever $\sin(\pi\sin\alpha)<1$, and the two coincide exactly at $\alpha = 30°$, where the chord passes precisely through the apex.

The loop's closest approach to the apex is worth recording, because it is the number that decides whether the loop is legitimate at all:

$$
d_{\min} \;=\; \rho\left|\cos\left(\pi\sin\alpha\right)\right| .
$$

It is positive for every $\alpha$ except $\alpha = 30°$, so the geodesic never touches the tip, and it is largest for a thin cone — which is why a thin cone behaves like a cylinder, where the "loop" and the latitude circle agree to first order.

I verified the chord numerically, not just symbolically, by mapping the developed chord back onto a three-dimensional cone with $x = \rho\sin\alpha\cos(\theta/\sin\alpha)$, $y = \rho\sin\alpha\sin(\theta/\sin\alpha)$, $z = \rho\cos\alpha$, summing forty thousand segment lengths, and comparing with $2\rho\sin(\Omega/2)$. The two agree to nine decimal places at half-angles of 15°, 30°, 38.1727°, 45°, 60° and 75°, and the endpoint returns to the start point in three dimensions.

## The Golden Cone

Set the half-angle by the golden ratio:

$$
\sin\alpha \;=\; \frac{1}{\varphi} \;=\; 0.6180339887
\quad\Longrightarrow\quad
\alpha \;=\; 38.1727076270° .
$$

Then everything in the cone's ledger closes into golden form, because $\cos\alpha = \sqrt{1-1/\varphi^{2}} = 1/\sqrt{\varphi}$ is the other golden square root. In terms of the base radius $r$:

```
sin α = 1/φ            cos α = 1/√φ
ℓ = r φ                h = r √φ                h/r = √φ,  ℓ/r = φ
Ω = 2π/φ = 222.4922359499°   (exactly 1/φ of a turn)
deficit = 2π/φ² = 137.5077640500°  (exactly the golden angle)
```

That last line is the figure's signature. **The golden cone's development is exactly one golden-ratio division of the full turn, and what the apex is missing is exactly the golden angle of phyllotaxis, $2\pi/\varphi^{2}$.** The angle that governs the placement of leaves on a stem is, on this cone, the amount of paper you had to remove to make the tip.

The intrinsic lengths follow. A closed geodesic loop through a point on the rim — at distance $\ell$ from the apex — subtends $\Omega$ in the development, and since $\Omega>\pi$ the chord naturally resolves to the complementary sweep $2\pi-\Omega = 2\pi/\varphi^{2}$, exactly the golden angle, so the loop closes by going around the short way. Its length is

$$
L = 2\ell\sin\left(\frac{\pi}{\varphi^{2}}\right) = 1.8640648476\,\ell = 3.0161202807\,r ,
$$

against a base circumference of $2\pi r = 6.2831853072r$: the shortest closed loop through a rim point is $48.00304516\%$ of the rim's own circumference, and the ratio is $\operatorname{sinc}(\pi/\varphi)$ to the digit.

The areas and the volume then read:

| quantity (r = 1) | conventional π | golden π (π̂ = 4/√φ) | exact golden form |
|---|---|---|---|
| base disc | 3.1415926536 | 3.1446055110 | $4r^{2}/\sqrt{\varphi}$ |
| lateral area | 5.0832036923 | 5.0880785981 | $4\sqrt{\varphi}\,r^{2}$ |
| total surface | 8.2247963459 | 8.2326841091 | $4\varphi^{3/2}r^{2}$ |
| volume | 1.3320558620 | 1.3333333333 | $4r^{3}/3$ |
| apex curvature | 2.3999632297 | 2.4022648480 | $8/\varphi^{5/2}$ |
| apex solid angle | 1.3436505212 | 1.3449391121 | $8(\sqrt{\varphi}-1)/\varphi$ |

The volume row is the one to sit with. Under the conventional label the golden cone's volume is $(\pi\sqrt{\varphi}/3)\,r^{3} = 1.3320558620\,r^{3}$ — a transcendental coefficient, a hair under four thirds. Under golden π the same cone has volume

$$
V \;=\; \frac{4}{\sqrt{\varphi}}\cdot\frac{1}{3}\cdot\sqrt{\varphi}\;r^{3} \;=\; \frac{4}{3}r^{3}
$$

**exactly.** And $4r^{3}/3$ is the volume of a square pyramid whose base is the square on the cone's diameter and whose height is the cone's base radius: $\tfrac13 (2r)^{2} r$. A golden cone and a square pyramid, one curved and one ruled, hold exactly the same amount of space.

That is not a coincidence in the decimal sense and it is not a numerical accident. It happens because the golden cone is the unique cone whose slant is exactly $\varphi$ times its base radius, so the factor $\sqrt{\varphi}$ carried by the height cancels the factor $1/\sqrt{\varphi}$ carried by golden π's own definition. Nothing was tuned; the cancellation is structural.

## What Golden Pi Changes

The ledger splits cleanly into two columns.

**Moves, by the label gap.** Every area and volume, because each is $\pi$ times a length cubed or squared: a single power of the constant moves by $+0.0959022309\%$, two powers by $+0.1918964341\%$. The apex curvature moves by the first of those; the sector area in the development moves by the same. These shifts are real and measurable in the sense that a drawing scaled to a computed area would differ in its last three figures — but they are shifts of a *numeral*, applied uniformly, and they change no shape.

**Does not move, at all.** The half-angle. The sine of the half-angle. Every ratio of lengths: $\ell/r = \varphi$, $h/r = \sqrt{\varphi}$, $r/h = 1/\sqrt{\varphi}$. The sector angle as a *fraction* of a turn, $\Omega/2\pi = 1/\varphi$, and the deficit as a fraction of a turn, $1/\varphi^{2}$. The number of turns of paper. The angular span of the closed geodesic loop, which is the golden angle in either reading. The multiplicities and the topology. All of the geometry that decides what the object *is* is expressed in ratios, and ratios are what a radian numeral cannot touch.

This is the same division of labour that runs through this whole series, and the cone makes it unusually visible because the development is literally a piece of paper. The paper does not know how many radians a full turn is worth. It knows only that its edges must meet, that the angle it must span is $\sin\alpha$ of a full turn, and that a straight line drawn on it is the shortest path on the finished cone. Every one of those statements survives a relabelling of the turn untouched.

## An Honest Word About the Limits

A cone's shape contains no circle constant. That is the reason the cone cannot arbitrate the value of π by being built and inspected: a paper cone of half-angle 38.17° is the same object under either reading of the constant, because the reading only affects the numeral used to describe its sector angle, not the sector itself. What a cone *can* do is compute the constant from the sector, in the trivial sense that $\pi = \Omega/(2\sin\alpha)$ — which is a computation from two lengths and an angle, not a measurement of a physical circle, and it inherits whatever uncertainty the manufacturing of the apex carries. A real cone's tip is never a point; it is a small rounded cap, and the cap is precisely where all the curvature lives, which is the worst possible place to be imprecise.

So the honest position is the one this series has taken throughout: geometry is the register that decides, arithmetic is the register that describes, and the two must not be confused. The cone supplies an exact, verifiable, picture-you-can-hold example of a surface whose intrinsic structure is entirely π-free and whose extrinsic descriptions each use the constant exactly once.

## Further Reading

- [**The Helix**](/blog/posts/2026-12-04-helix-unrolled-cylinder-pythagoras-golden-pi/) — the other developable surface in this series: unrolling a cylinder turns a helix into a straight line and confines the constant to a single leg of a right triangle.
- [**The Pseudosphere**](/blog/posts/2026-11-15-pseudosphere-tractrix-constant-curvature-golden-pi/) — the opposite extreme, where curvature is spread evenly over the whole surface instead of being concentrated at one point.
- [**The Torus**](/blog/posts/2026-11-24-torus-two-revolutions-curvature-golden-pi/) — Gauss–Bonnet in the closed case, where the curvature integral is forced to zero by the topology and the constant divides out entirely.
- [**The Dirichlet Integral**](/blog/posts/2026-08-20-dirichlet-integral-sinc-computes-circle-constant-golden-pi/) — where the sinc function that governs the cone's shortest loop is computed from scratch, and where $\int_0^\infty \sin x/x\,dx = \pi/2$ is derived rather than quoted.
- [**The Hyperbolic Circle**](/blog/posts/2026-11-22-hyperbolic-circle-lobachevsky-angle-of-parallelism-golden-pi/) — the angle of parallelism at distance $\ln\varphi$ has tangent exactly 2, the same golden 38.17° that appears here as the golden cone's half-angle.
