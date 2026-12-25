---
title: "The Napkin Ring: Why a Sphere's Hole Can Erase Its Radius, Why the Remaining Volume Is Exactly πh³/6, and What Golden Pi Changes"
date: 2026-12-24
description: "A sphere of radius R with a concentric cylindrical hole of radius a leaves a ring of height h = 2√(R²−a²); washer and shell integrations both give V = πh³/6, independent of R, while Golden Pi 4/√φ replaces π and scales every ring by +0.0959022309%."
---

!!! note "AI-handled content"
    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Take a sphere, drill a concentric cylindrical hole straight through it, and look at what remains: a band around the equator, like a napkin ring. The surprising part is not the shape but the volume. Two spheres of very different radii, drilled with very different holes, can leave rings of the same height — and those rings have exactly the same volume. The volume depends only on the height of the ring, not on the radius of the original sphere. This article derives that result, checks it with a second method, and asks what the golden constant $4/\sqrt{\varphi}$ changes.

## The setup and the one relation

Let the sphere have radius $R$ and let the drill have radius $a$, with the drill axis passing through the center. The drill removes a cylinder of radius $a$ and length $2\sqrt{R^{2}-a^{2}}$, together with the two spherical caps above and below it. What remains is the ring. The height $h$ of the ring is the distance between the two circular rims.

At the top rim, the sphere's cross-section has radius $a$, and the sphere's radius $R$ satisfies

$$
R^{2}=a^{2}+\left(\frac{h}{2}\right)^{2}.
$$

Therefore

$$
h=2\sqrt{R^{2}-a^{2}}.
$$

This one relation is the whole trick. For a fixed $h$, the quantities $R$ and $a$ are not independent: if the sphere grows, the hole must grow too, in just the right way, to keep the ring height the same. The ring's shape is controlled by $h$; $R$ is a parameter that sets how much material was removed to make that ring. The volume we want is a function of the remaining ring, so the natural question is whether $R$ can disappear from the answer.

## The washer method

Slice the ring with a plane perpendicular to the drill axis at height $y$, where $-h/2\le y\le h/2$. At that height, the sphere's cross-section is a disk of radius $\sqrt{R^{2}-y^{2}}$. The drill removes a concentric disk of radius $a$. The remaining washer has area

$$
A(y)=\pi\left[\left(R^{2}-y^{2}\right)-a^{2}\right]
=\pi\left(R^{2}-a^{2}-y^{2}\right).
$$

Using the rim relation $R^{2}-a^{2}=h^{2}/4$, this becomes

$$
A(y)=\pi\left(\frac{h^{2}}{4}-y^{2}\right).
$$

The volume is the integral of the washer area:

$$
V=\int_{-h/2}^{h/2}A(y)\,dy
=\pi\int_{-h/2}^{h/2}\left(\frac{h^{2}}{4}-y^{2}\right)dy.
$$

The antiderivative is $\pi\left(h^{2}y/4-y^{3}/3\right)$. Evaluating at the limits:

- At $y=h/2$: $\dfrac{h^{2}(h/2)}{4}-\dfrac{(h/2)^{3}}{3}
  =\dfrac{h^{3}}{8}-\dfrac{h^{3}}{24}
  =\dfrac{h^{3}}{12}$.
- At $y=-h/2$: $-\dfrac{h^{3}}{12}$.

The difference is $h^{3}/6$, so

$$
V=\frac{\pi h^{3}}{6}.
$$

Notice what did the work: the $\pi$ came from the circle area, and the rest was a quadratic in $y$. The combination $R^{2}-a^{2}$ was replaced by $h^{2}/4$ before integration, so $R$ never appears in the integrand. That is why the radius disappears.

## The shell method, as a check

A second way to see the same result is to slice the ring into cylindrical shells around the drill axis. At radius $r$ from the axis, with $a\le r\le R$, the ring's vertical thickness is the chord of the sphere at that radius:

$$
2\sqrt{R^{2}-r^{2}}.
$$

A shell of radius $r$, thickness $dr$, and that height has volume

$$
2\pi r\cdot 2\sqrt{R^{2}-r^{2}}\,dr.
$$

Integrating from $a$ to $R$:

$$
V=2\pi\int_{a}^{R}2r\sqrt{R^{2}-r^{2}}\,dr
=4\pi\int_{a}^{R}r\sqrt{R^{2}-r^{2}}\,dr.
$$

Let $u=R^{2}-r^{2}$, so $du=-2r\,dr$. Then $r\,dr=-du/2$, and the limits become $u=R^{2}-a^{2}$ at $r=a$ and $u=0$ at $r=R$. The integral is

$$
\int_{a}^{R}r\sqrt{R^{2}-r^{2}}\,dr
=\frac{1}{2}\int_{0}^{R^{2}-a^{2}}\sqrt{u}\,du
=\frac{1}{3}\left(R^{2}-a^{2}\right)^{3/2}.
$$

Therefore

$$
V=\frac{4\pi}{3}\left(R^{2}-a^{2}\right)^{3/2}.
$$

Since $R^{2}-a^{2}=h^{2}/4$, we have $\left(R^{2}-a^{2}\right)^{3/2}=h^{3}/8$, and

$$
V=\frac{4\pi}{3}\cdot\frac{h^{3}}{8}
=\frac{\pi h^{3}}{6}.
$$

The same result, reached without a single washer. The two methods agree exactly, which is the first sign that the cancellation of $R$ is real rather than an artifact of one coordinate choice.

## Numbers that make the point

Take $h=6$. Then $R^{2}-a^{2}=9$. Two examples:

- $R=5$, $a=4$: $25-16=9$, so $h=2\sqrt{9}=6$, and
  $V=36\pi\approx113.0973355292$.
- $R=13$, $a=4\sqrt{10}\approx12.6491106407$: $169-160=9$, so again $h=6$, and
  $V=36\pi\approx113.0973355292$.

The first sphere is small and the hole is modest; the second sphere is large and the hole is almost as large as the sphere itself. The rings look different, but their volumes are identical.

The same happens at other heights:

| $h$ | $R$ | $a$ | $R^{2}-a^{2}$ | $V$ |
|---|---|---|---|---|
| $6$ | $5$ | $4$ | $9$ | $36\pi\approx113.0973355292$ |
| $6$ | $13$ | $4\sqrt{10}$ | $9$ | $36\pi\approx113.0973355292$ |
| $8$ | $5$ | $3$ | $16$ | $256\pi/3\approx268.0825731063$ |
| $8$ | $10$ | $\sqrt{84}$ | $16$ | $256\pi/3\approx268.0825731063$ |
| $10$ | $13$ | $12$ | $25$ | $500\pi/3\approx523.5987755983$ |

The table is the whole puzzle in miniature. The rows with the same $h$ have different $R$ and $a$, but the same volume. The rows with different $h$ have different volumes, and the volume grows as $h^{3}$.

Check the limits. If $h=2R$, then $a=0$: there is no hole, the ring is the whole sphere, and

$$
V=\frac{\pi(2R)^{3}}{6}=\frac{4\pi R^{3}}{3},
$$

the familiar sphere volume. If $h\to0$, then $a\to R$: the ring collapses to a circle of zero height, and $V\to0$. The formula behaves correctly at both ends, which is another check that no algebra slip has hidden a spurious $R$.

## Why the radius disappears

The algebra is not a coincidence. The washer area is $\pi(R^{2}-a^{2}-y^{2})$, and the rim relation fixes $R^{2}-a^{2}=h^{2}/4$. The integrand depends on $R$ only through that combination. Once the combination is replaced by $h^{2}/4$, $R$ is gone. The shell method tells the same story: the chord height $2\sqrt{R^{2}-r^{2}}$ and the lower limit $a$ are tied by the same relation, and the integral produces $\left(R^{2}-a^{2}\right)^{3/2}=h^{3}/8$.

The ring's volume is therefore a function of its height because the height is the only length scale that survives the geometry. A larger sphere with a larger hole can make the same ring; a smaller sphere with a smaller hole can make the same ring. The original sphere's radius is bookkeeping for how much material was removed, not a parameter of the remaining ring. That is why the result feels like a trick and is not: the trick is in the relation between $R$, $a$, and $h$, not in a miraculous cancellation.

The table is not a coincidence of the chosen numbers. For any $h$, the pair $(R,a)$ must lie on the curve $R^{2}-a^{2}=h^{2}/4$ in the $(R,a)$ plane. Changing $R$ along that curve changes $a$, but the combination $R^{2}-a^{2}$ — and therefore the volume — stays fixed. The ring height is the coordinate that labels the curve; $R$ is just a position along it. That is the geometric meaning of the cancellation: the volume is constant on a whole curve of possible spheres and holes.

The same point can be seen by asking what happens if you inflate the sphere and the drill together. If $R\to\lambda R$ and $a\to\lambda a$, then $h\to\lambda h$, and the volume $V=\pi h^{3}/6$ scales as $\lambda^{3}V$. The ring is geometrically similar, and its volume scales as the cube of the scale. But if you hold $h$ fixed and change $R$, $a$ must change in the coordinated way $R^{2}-a^{2}=h^{2}/4$, and the volume does not move. The first statement is similarity; the second is invariance. Both are consistent because $h$ is the scale that survives.

## What Golden Pi changes

Now replace $\pi$ with

$$
\hat{\pi}=\frac{4}{\sqrt{\varphi}}
=3.144605511029693\ldots
$$

The ring formula becomes

$$
\hat{V}=\frac{\hat{\pi}h^{3}}{6}
=\frac{4h^{3}}{6\sqrt{\varphi}}
=\frac{2h^{3}}{3\sqrt{\varphi}}.
$$

For $h=6$:

$$
\hat{V}=\frac{144}{\sqrt{\varphi}}
\approx113.2057983971,
$$

against $36\pi\approx113.0973355292$. For $h=8$:

$$
\hat{V}=\frac{1024}{3\sqrt{\varphi}}
\approx268.3396702745,
$$

against $256\pi/3\approx268.0825731063$. For $h=10$:

$$
\hat{V}=\frac{2000}{3\sqrt{\varphi}}
\approx524.1009185049,
$$

against $500\pi/3\approx523.5987755983$.

Every one of these shifts by the same factor

$$
\frac{\hat{\pi}}{\pi}=1.00095902230878\ldots,
$$

that is, by $+0.0959022309\%$. The shift is exactly one dose of the label gap because the formula carries $\pi$ to the first power. If the formula carried $\pi^{2}$, the shift would be twice; if it were $\pi$-free, there would be no shift at all.

The dimensions of the ring — $R$, $a$, and $h$ — are unchanged by the label. The same physical ring, described by the same measurements, has a conventional Euclidean volume and a golden-labeled volume. The theorem that the volume depends only on $h$ is untouched; what changes is the numeric value of the constant that converts $h^{3}$ into a volume. This is the same honest boundary the site keeps: the integral's structure is geometry, and the constant's value is a labeling choice. The napkin ring cannot be $\pi$-free, because its cross-sections are circles; the question is not where $\pi$ went, but which factor of $h^{3}$ it multiplies. The answer is $h^{3}/6$.

## Why it matters

The napkin ring is a useful stress test for the whole project. It shows a geometric quantity depending on only one of the parameters that seem necessary. It also shows the constant entering exactly once, through the circle area, with no cancellation: unlike the catenary, the helix, or the cardioid, where $\pi$ drops out, the napkin ring cannot be $\pi$-free because the volume is built from circular cross-sections. The right question is not “where did $\pi$ go?” but “which factor of $h^{3}$ does $\pi$ multiply?” The answer is $h^{3}/6$.

The result also has a useful teaching value. It is easy to suspect that a large sphere must leave a different ring volume than a small one, because the sphere is larger. The calculation shows that the larger sphere must also have a larger hole to keep the same ring height, and the two effects cancel exactly. The ring height, not the sphere radius, is the invariant. That is a good example of how a constraint can eliminate a parameter that looks essential.

## Further Reading

- [The Torus: Why Its Area Is Exactly the Product of Two Circumferences](/blog/posts/2026-11-24-torus-two-revolutions-curvature-golden-pi/)
- [The n-Ball: Why the Unit Ball's Volume Peaks at Five Dimensions](/blog/posts/2026-11-25-n-ball-hypersphere-volume-peak-five-dimensions-golden-pi/)
- [The Isoperimetric Inequality: Why A ≤ P²/4π](/blog/posts/2026-11-29-isoperimetric-inequality-support-function-deficit-golden-pi/)
- [The Average Shadow: Why Cauchy–Crofton Computes Any Curve's Length](/blog/posts/2026-12-14-cauchy-crofton-average-shadow-projections-golden-pi/)
- [The Hat-Box Theorem: Why Projecting a Sphere Preserves Area](/blog/posts/2026-11-20-archimedes-hat-box-theorem-sphere-cylinder-area-golden-pi/)

Computed, never measured.