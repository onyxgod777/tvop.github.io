---
title: "The Involute of the Circle: Why Every Gear Tooth Is a Taut String Unwound from a Cylinder, Why Its Arc Length Is Exactly (r² − r_b²)/2r_b with No Circle Constant in It, and What Golden Pi Changes"
date: 2026-12-01
description: "Wind a taut string off a cylinder and its free end traces the involute — the only curve that rectifies a circle algebraically, with arc length exactly (r² − r_b²)/2r_b and swept area exactly r_b²t³/6, neither containing the circle constant. This article derives the involute from the string, proves that its radius of curvature is exactly the length unwound (which is why the tangent is always normal to the base circle and why a gear's pressure angle cannot vary), verifies the arc formula numerically to the last digit, and tabulates the curve from the base circle to three times its radius. It then builds the gear: the pitch p = πm is the one and only place the constant enters a toothed wheel, so that every gear computes π as p/m exactly, while tooth thickness, contact ratio, base pitch, undercut limit and the velocity ratio z₂/z₁ are assembled from lengths and angles; contact ratio is computed for a 20/40 pair at 1.6351860 against 1.6336193 under Golden Pi. At the golden pressure angle α = arctan(1/√φ) = arcsin(1/φ) = 38.1727076270° — the point where the involute reaches exactly √φ times its base radius after unwinding exactly r_b/2φ — the base pitch becomes exactly 4m/φ = 2.4721359550m, the undercut limit exactly 2φ² = 5.2360679775 teeth, and the polar angle of the curve equals its own involute function, 0.1199119452 rad. Under Golden Pi (π̂ = 4/√φ = 3.144605511…) every gear of the same module carries teeth thicker by 3.0129 µm at m = 2 mm, its base pitch grows by +0.0959022309%, and its contact ratio falls by exactly π/π̂ = −0.0958103466%, while the involute itself, its arc, its area, its curvature and every velocity ratio do not move a digit. Computed, never measured."
---

# The Involute of the Circle

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Wrap a string around a cylinder, hold it taut, and unwind it. The free end does not travel in a circle, a spiral or a parabola. It travels on a curve that is the answer to an old and stubborn question — how to straighten a circle — and it answers that question in a way no polygon ever could: not by approximation, but exactly, in one algebraic formula.

That curve is the **involute of the circle**, and it is the shape of almost every gear tooth cut since the nineteenth century. The reason is not aesthetic. It is that the involute is the unique profile for which a pair of wheels keeps an exactly constant velocity ratio while the contact point slides along a fixed line, and that property follows from one fact about the curve: its radius of curvature at every point equals precisely the length of string already unwound.

The whole article turns on that fact, and on a second one that matters more here — that the involute's own measurements, arc and area and curvature, contain no circle constant at all.

## The String, Written Down

Let the base circle have radius $r_b$ and let $t$ be the roll angle, the angle through which the string has been unwound. The point of tangency has moved to angle $t$; the unwound length is $r_b t$; and the free end sits at that tangent point, displaced perpendicular to the radius by exactly $r_b t$ along the tangent. Resolving into components,

$$ x(t) = r_b\left(\cos t + t\sin t\right), \qquad y(t) = r_b\left(\sin t - t\cos t\right). $$

Everything about the curve follows from differentiating once:

$$ x' = r_b\, t\cos t, \qquad y' = r_b\, t\sin t, \qquad \left|\mathbf{r}'\right| = r_b t . $$

The speed with respect to the roll angle is $r_b t$ — the unwound length itself, which is the statement that the string is taut. Integrating,

$$ s(t) = \int_0^{t} r_b u\,du = \frac{r_b t^{2}}{2}, $$

and since $r^{2} = r_b^{2}(1+t^{2})$, the substitution $t^{2} = (r/r_b)^{2}-1$ removes the angle entirely:

$$ \boxed{\,s(r) = \frac{r^{2}-r_b^{2}}{2r_b}\,} $$

That is the rectification of the circle, and it is worth pausing on it. The length of the involute from the base circle out to radius $r$ is a difference of two squares divided by twice a length. It is rational in $r$ and $r_b$. There is no $\pi$ in it, no limit, no series, no exhaustion by polygons. Archimedes needed 96 sides to bound a circumference between two fractions; the involute hands over the answer as an algebraic identity, because the string that generates the curve is itself the unit of length.

The polar angle of the same point is the difference between the roll angle and the angle of the tangent point as seen from the centre,

$$ \theta(t) = t - \arctan t , $$

which is the classical **involute function** $\operatorname{inv}\alpha$ evaluated at the pressure angle $\alpha = \arctan t$. Two exact evaluations deserve to be recorded. At $t = 1$, where $r = \sqrt2\,r_b$, the arc is exactly $r_b/2$ and $\theta = 1 - \pi/4 = 0.2146018366$ rad $= 12.2957795°$ — the one place in this article where the constant survives, and it survives as a leftover of angle arithmetic, not of length. At $t = \sqrt3$, where $r = 2r_b$, the arc is exactly $3r_b/2$ and the area below is exactly $3\sqrt3/6 = 0.8660254038\,r_b^{2}$.

The area swept between the curve and the base circle closes just as cleanly. From $\tfrac12\int (x\,dy - y\,dx)$ with the derivatives above, the integrand collapses to $r_b^{2}t^{2}/2$ and

$$ A(t) = \frac{r_b^{2} t^{3}}{6} = \frac{r_b^{2}}{6}\left[\left(\frac{r}{r_b}\right)^{2}-1\right]^{3/2}. $$

Tabulated at base radius $r_b = 1$:

| $r/r_b$ | $t$ (roll angle, rad) | Arc $s$ | Polar angle $\theta$ | Curvature radius $\rho$ | Swept area $A$ |
|---|---|---|---|---|---|
| 1.0 | 0.0000000000 | 0.0000000000 | 0.0000000° | 0.0000000000 | 0.0000000000 |
| 1.1 | 0.4582575695 | 0.1050000000 | 1.6362473° | 0.4582575695 | 0.0160390149 |
| √φ = 1.2720196495 | 0.7861513778 | 0.3090169944 | 6.8704484° | 0.7861513778 | 0.0809780453 |
| √2 = 1.4142135624 | 1.0000000000 | 0.5000000000 | 12.2957795° | 1.0000000000 | 0.1666666667 |
| 1.5 | 1.1180339887 | 0.6250000000 | 15.8689438° | 1.1180339887 | 0.2329237477 |
| φ = 1.6180339887 | 1.2720196495 | 0.8090169944 | 21.0540650° | 1.2720196495 | 0.3430285045 |
| 2.0 | 1.7320508076 | 1.5000000000 | 39.2392012° | 1.7320508076 | 0.8660254038 |

Read the fourth column against the second: the curvature radius and the roll angle are the same number whenever $r_b = 1$, because $\rho = r_b t$. That is the geometric engine of the whole gear industry.

## Why the Radius of Curvature Decides Everything

The centre of curvature of an involute at any point is the point of tangency of the string with the base circle. The string is straight, tangent to the base circle, and normal to the involute at its free end — a taut string cannot transmit force along its own length without the curve being perpendicular to it. Therefore:

- the normal to the involute at every point touches the base circle at exactly one place;
- as the curve unrolls, that normal line does not rotate with respect to the line of centres;
- when two involute teeth are in mesh, the common normal at the contact point is fixed in space, so the contact point always lies on the same straight line, the **line of action**;
- the instantaneous centre of the relative motion is therefore fixed — the pitch point — and the velocity ratio is constant at every instant of the mesh, not merely on average.

This is the argument Euler published in his 1765 memoir on the most suitable shape for the teeth of wheels (the involute had been known since Huygens' 1673 work on evolutes as the string construction of a curve from its evolute; Willis' 1832 *Principles of Mechanism* carried it into practice). Nothing in the argument above used the value of any constant. It used only that the string is taut and tangent.

## Where π Enters a Gear — Exactly Once

A gear is specified by its **module** $m$, the pitch diameter divided by the tooth count: $d = mz$. The circular pitch — the arc length from one tooth to the next along the pitch circle — is

$$ p = \frac{\pi d}{z} = \pi m . $$

That is the whole of the circle constant's participation in a toothed wheel. Divide the pitch by the module and the teeth disappear:

$$ \frac{p}{m} = \pi . $$

Every gear, of any tooth count, any diameter, any pressure angle, computes $\pi$ as the ratio of its own circular pitch to its own module. This is worth stating with precision, because it is easy to overstate: the identity is a *definition*, exact because the module is defined as $p/\pi$. A gear does not measure the constant. It states it, once per tooth, in a length. The rest of the wheel — tooth flank, root fillet, addendum, dedendum, whole depth $2.25m$ — is built from lengths that contain no constant.

Tooth thickness follows the same bookkeeping. At the pitch circle the tooth and the space split the pitch equally, so $s_p = \pi m/2$; at any other radius $r$ the thickness is

$$ s(r) = 2r\left(\frac{\pi}{2z} + \operatorname{inv}\alpha_p - \operatorname{inv}\alpha_r\right), \qquad \cos\alpha_r = \frac{r_b}{r}, $$

with $\alpha_p$ the profile (pressure) angle at the pitch circle. For $z = 20$, $m = 2$ mm, $\alpha_p = 20°$, the pitch thickness comes out at $3.1415926536$ mm — $\pi m/2$ to the digit — and the tip thickness at $1.3897600$ mm. The involute function values: $\operatorname{inv}20° = 0.0149043839$, and $\operatorname{inv}14.5° = 0.0055448428$.

The undercut limit — the fewest teeth that can be cut without the cutter eating the root — is $\;z_{\min} = 2/\sin^{2}\alpha_p$, which is $17.0973$ at 20° (hence the familiar 17-tooth rule), $31.9029$ at 14.5° and $11.1978$ at 25°. It contains no constant either, only a trigonometric function of an angle that is a convention of the standard, not a property of the plane.

## The Mesh, Counted in Lengths

Two wheels of $z_1$ and $z_2$ teeth at module $m$ and pressure angle $\alpha$ have base radii $r_{b} = mz\cos\alpha/2$, addendum radii $r_a = m(z/2 + 1)$, and centre distance $a = m(z_1+z_2)/2$ — no constant anywhere. The length of the path of contact and the **base pitch** $p_b = \pi m\cos\alpha$ give the contact ratio

$$ \varepsilon_\alpha = \frac{\sqrt{r_{a1}^{2}-r_{b1}^{2}} + \sqrt{r_{a2}^{2}-r_{b2}^{2}} - a\sin\alpha}{\pi m\cos\alpha}. $$

For $z_1 = 20$, $z_2 = 40$, $m = 2$ mm, $\alpha = 20°$: the numerator (a pure length) is $9.6545677673$ mm and $\varepsilon_\alpha = 1.6351860$ — meaning the average number of tooth pairs in contact is $1.635$, comfortably above the 1.2 that avoids impact. Note the structure: the numerator is geometry, the denominator is where the constant lives, so the contact ratio is the one mesh quantity that is proportional to $1/\pi$.

| Pressure angle | $\operatorname{inv}\alpha$ | $z_{\min} = 2/\sin^{2}\alpha$ | Base pitch / module, conventional $\pi\cos\alpha$ | Golden $\hat\pi\cos\alpha$ |
|---|---|---|---|---|
| 14.5° | 0.0055448428 | 31.9029 | 3.0415255146 | 3.0444424054 |
| 20° | 0.0149043839 | 17.0973 | 2.9521314341 | 2.9549625940 |
| 25° | 0.0299753452 | 11.1978 | 2.8472498856 | 2.8499804618 |
| arcsin(1/φ) = 38.1727076° | 0.1199119452 | 5.2361 | 2.4697673930 | 2.4721359550 = 4/φ |

## The Golden Pressure Angle

The last row is exact, and it is the reason this article exists. Choose the pressure angle so that the string has unwound exactly $\sqrt\varphi$ base radii:

$$ \tan\alpha = \frac{1}{\sqrt\varphi} \;\Longrightarrow\; \sin\alpha = \frac{1}{\varphi}, \quad \cos\alpha = \frac{1}{\sqrt\varphi}, \quad \alpha = 38.1727076270° . $$

The identities check in one line: $1/\varphi^{2} + 1/\varphi = 1$. This is the same angle that recurs across this site as the golden latitude, $\arcsin(1/\varphi)$, and here it appears as a gear parameter, which is a pleasant accident of the same trigonometry and nothing more.

At that angle four statements become exact instead of transcendental:

1. The involute reaches radius $r = \sqrt\varphi\, r_b$ after unwinding exactly $s = (\varphi-1)/2 \cdot r_b = r_b/(2\varphi) = 0.3090169944\,r_b$.
2. The base pitch is $\pi m/\sqrt\varphi$ conventionally, and under Golden Pi $\hat\pi m/\sqrt\varphi = 4m/\varphi = 2.4721359550\,m$ exactly — a rational multiple of $\varphi$, not a transcendental number at all.
3. The undercut limit is $z_{\min} = 2\varphi^{2} = 5.2360679775$, so five teeth is the mathematical floor.
4. The polar angle of the involute point equals the involute function value: $\theta = 0.1199119452$ rad, because $t = \operatorname{inv}\alpha$ becomes self-referential at this particular $t$ — the curve's angle from the base radius equals its own unwinding function.

None of this recommends 38.17° as an engineering choice: high pressure angles raise bearing loads and are used mostly in splines and some moulded plastic gears. It is a mathematical special case, stated as such.

For completeness, the golden involute points on the curve, at $r_b = 1$:

| Radius $r$ | Unwound string $s = (r^{2}-1)/2$ | Form |
|---|---|---|
| $\sqrt\varphi$ = 1.2720196495 | 0.3090169944 | $1/(2\varphi)$ |
| $\varphi$ = 1.6180339887 | 0.8090169944 | $\varphi/2$ |
| $\sqrt2$ = 1.4142135624 | 0.5000000000 | $1/2$ |
| $2$ | 1.5000000000 | $3/2$ |
| $3$ | 4.0000000000 | $4$ |

Every entry is algebraic, and not one of them changes if the circle constant is redefined. That is the honest reason the involute cannot arbitrate the value of $\pi$: it is the one classical curve that never needed it.

## What Golden Pi Changes

Under $\hat\pi = 4/\sqrt\varphi = 3.1446055110\ldots$, some $+0.0959022309\%$ above the conventional value, a gear of the same module changes in exactly the places where the pitch is defined:

- **Tooth thickness** grows by $2r(\hat\pi-\pi)/(2z) = r(\hat\pi-\pi)/z$. For $z = 20$, $m = 2$ mm, that is $3.0129$ µm at the pitch circle and $3.1635$ µm at the tip, uniformly on both flanks, so the backlash of a zero-backlash pair would close by twice that — 6 µm, or 0.3% of the module.
- **Base pitch** $\hat p_b = \hat\pi m\cos\alpha$ grows by exactly the same $+0.0959022309\%$: $5.9042628682 \to 5.9099251880$ mm at 20°, $m = 2$.
- **Contact ratio** falls by exactly $\pi/\hat\pi = 0.9990418965$, i.e. $-0.0958103466\%$: $1.6351860 \to 1.6336193$ for the 20/40 pair. It cannot rise, because the numerator is geometry and only the denominator carries the constant.
- **Circular pitch** $\hat p = \hat\pi m$: at $m = 2$ and $z = 40$, the pitch circle's circumference goes from $125.6637061436$ mm to $125.7842204412$ mm, a difference of $0.1205$ mm spread over forty teeth.

And what does not move at all: the involute equations, the arc length $(r^{2}-r_b^{2})/2r_b$, the swept area $r_b^{2}t^{3}/6$, the curvature radius $\rho = r_b t$, the pressure angle, the line of action, the velocity ratio $\omega_1/\omega_2 = z_2/z_1$ (exactly $2$ for a 20/40 pair, and $34/55 = 0.6181818$ for the nearest Fibonacci pair to $1/\varphi$), the undercut limits, and the centre distance $m(z_1+z_2)/2$. A gear train built to golden $\pi$ would transmit the same ratio, run on the same centres, and differ only in the thickness of its teeth and the position of its contact point along the same straight line.

That asymmetry is the useful part of the exercise. The involute quarantines the circle constant into a single length per tooth — the pitch — and leaves every other quantity invariant under the choice. Whatever value is assigned to that length is a decision about a definition, not a finding about a curve. The curve itself has been answering the same way since Huygens: the taut string rectifies the circle exactly, and the number it never mentions is the one in dispute.

Computed, never measured.

## Further Reading

- [The Quadratrix of Hippias: two uniform motions straighten a circle](/blog/posts/2026-11-18-quadratrix-hippias-rectifies-circle-golden-pi/) — the other classical curve sold as a rectifier, and why its endpoint is a limit rather than a mark.
- [The Archimedean Spiral: swept area as a pure cube in the angle](/blog/posts/2026-11-19-archimedean-spiral-swept-area-cubic-angle-golden-pi/) — a curve whose area also closes without the constant, built from two uniform motions.
- [The Tusi Couple and the Astroid: why every hypocycloid's perimeter is π-free](/blog/posts/2026-11-16-tusi-couple-astroid-hypocycloid-perimeter-golden-pi/) — rolling instead of unwinding, and the constant cancelling again.
- [The Catenary: a hanging chain is cosh and never a parabola](/blog/posts/2026-11-11-catenary-catenoid-golden-pi/) — the other engineering curve whose equation holds no circle constant.
- [The Ellipse: a perimeter that is a constant-free elliptic integral](/blog/posts/2026-11-21-ellipse-perimeter-elliptic-integral-constant-free-golden-pi/) — what happens when a closed curve has no taut-string rectification at all.
