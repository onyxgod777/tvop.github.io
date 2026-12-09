---
title: "The Pipe: Why Hagen–Poiseuille's Law Carries π Exactly Once, Why Capillary Rise Carries It Zero Times, and What Golden Pi Changes"
date: 2026-12-09
description: "Push a viscous fluid through a tube and the pressure gradient balances the shear on a cylindrical shell, so the velocity profile is a paraboloid — u(r) = Δp(R² − r²)/4μL — that contains no circle constant at all; every π in the answer arrives later, once, from the area element dA = r dr dθ when the profile is integrated over the cross-section, giving Q = πΔpR⁴/8μL, mean velocity ΔpR²/8μL (the constant cancels), and a flux per radian of Q/2π = ΔpR⁴/16μL, which is an integral no one would call irrational. A 20 000-interval Simpson quadrature of 2π∫u r dr reproduces the closed form to a relative error of 6.7 × 10⁻¹⁶ for R = 1 mm and Δp/L = 100 Pa/m, where the mean velocity is 12.475 mm/s, the Reynolds number 24.86 — laminar, and computed without any π at all — and the flow 2.351 mL/min. Then the contrast: capillary rise, 2πRγ cos θ = ρgπR²h, cancels the constant term by term and yields h = 2γ cos θ/ρgR, identical to the last digit under either label, so the cleanest surface-tension experiment in physics is completely blind to the question; Venturi metering keeps the constant only inside one cross-sectional area; the drag coefficient, entrance length and Darcy–Weisbach pressure drop keep none. Under Golden Pi, π̂ = 4/√φ, the volumetric flow becomes Q̂ = ΔpR⁴/2√φ μL with 2√φ = 2.5440392990 a root of y⁴ − 4y² − 16 = 0, every flow rate rises by exactly 0.0959022309%, the hydraulic resistance falls by 0.0958103466%, the Reynolds number and every capillary height do not move a digit, and at radius φ^¼ mm — a tube of area exactly 4 mm² — the golden flux is exactly Δp√φ/2μL with √φ/2 = 0.6360098248 a root of 16y⁴ − 4y² − 1 = 0; and the honest closing arithmetic: since Q scales as the fourth power of the radius, resolving a 0.0959% change in flow would require the radius known to 0.024%, a quarter of a micrometre on a one-millimetre tube — computed, never measured."
---

# The Pipe

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Two of the oldest quantitative laws in fluid mechanics stand side by side, and only one of them contains the circle constant. Push water slowly through a narrow tube and the flow is governed by Hagen–Poiseuille's law, $Q = \pi \Delta p R^{4}/8\mu L$ — the constant is there, plainly, in front. Stand the same tube upright in a dish of water and the liquid climbs it to $h = 2\gamma\cos\theta/\rho g R$ — and the constant has vanished, cancelled cleanly out of an equation where it appeared twice.

Both statements are exact consequences of the same continuum mechanics. Neither is a measurement of anything transcendental. What separates them is not physics and not precision: it is bookkeeping, specifically the question of whether the derivation ever multiplies by the area of a disc. That is the theme of this article — a ledger of where $\pi$ is charged in a pipe, where it is refunded, and what happens to the ledger when the constant is read as $4/\sqrt\varphi$ instead.

## The Shear First: A Constant-Free Profile

Take a horizontal tube of radius $R$, length $L$, filled with a Newtonian fluid of viscosity $\mu$, and hold a pressure difference $\Delta p$ across it. Look at a cylindrical shell of fluid of radius $r$ and length $L$, and ask what pushes it forward and what holds it back.

The pressure acts on the end faces, giving a force $\Delta p \cdot \pi r^{2}$. The viscous drag acts on the curved surface, giving $\tau \cdot 2\pi r L$. For steady flow these balance:

$$
\Delta p\,\pi r^{2} \;=\; \tau\, 2\pi r L
\qquad\Longrightarrow\qquad
\tau(r) \;=\; \frac{\Delta p\, r}{2L}.
$$

The first thing to notice is that $\pi$ has already cancelled once, on the way in. Both the driving area and the wetted perimeter are proportional to it, and the shear stress at a given radius does not care what either is. This cancellation is not a trick; it is the same one that will reappear in the capillary, where the constant drops out of both sides of a force balance and never reaches the answer.

Newton's law of viscosity ties the shear to the velocity gradient, $\tau = -\mu\, du/dr$ (the sign because the velocity falls outward), so

$$
\frac{du}{dr} \;=\; -\frac{\Delta p\, r}{2\mu L},
\qquad
u(r) \;=\; \frac{\Delta p}{4\mu L}\left(R^{2}-r^{2}\right),
$$

using the no-slip condition $u(R) = 0$. This is a paraboloid of revolution — the classic Poiseuille profile — and there is no circle constant anywhere in it. Its peak is on the axis, $u_{\max} = \Delta p R^{2}/4\mu L$, and its shape is fixed: whatever the fluid, whatever the tube, $u(r)/u_{\max} = 1 - (r/R)^{2}$.

## The Flux Integral: Where the Constant Is Charged

Flow rate is the integral of velocity over the cross-section, and this is the one step where the geometry of a disc enters:

$$
Q \;=\; \int u\, dA \;=\; \int_{0}^{2\pi}\!\!\int_{0}^{R} u(r)\, r\, dr\, d\theta
\;=\; 2\pi \int_{0}^{R} u(r)\, r\, dr .
$$

Substituting the profile,

$$
Q \;=\; \frac{2\pi \Delta p}{4\mu L}\int_{0}^{R}\left(R^{2}r - r^{3}\right)dr
\;=\; \frac{2\pi \Delta p}{4\mu L}\left(\frac{R^{4}}{2}-\frac{R^{4}}{4}\right)
\;=\; \frac{\pi \Delta p R^{4}}{8\mu L}.
$$

So the constant enters exactly once, and it enters as the angular measure of a full turn: the $\theta$-integral contributed $2\pi$, and the radial integral contributed the rest. Nothing about viscosity, pressure or the fourth power of the radius is irrational. The $\pi$ in Hagen–Poiseuille is the price of quoting a flux per full turn of a disc.

That is not a rhetorical claim. Divide it out:

$$
\frac{Q}{2\pi} \;=\; \frac{\Delta p R^{4}}{16\mu L},
$$

a completely constant-free expression — the volumetric flow per radian of the tube's cross-section. It is not a quantity anyone tabulates, but it is the honest core of the law, and it is rational in the data.

Two neighbours behave the same way. The mean velocity over the cross-section,

$$
\bar v \;=\; \frac{Q}{\pi R^{2}} \;=\; \frac{\Delta p R^{2}}{8\mu L},
$$

has the constant refunded immediately, and is exactly half the axial peak, $u_{\max} = 2\bar v$ — a ratio with no $\pi$ in it. The hydraulic resistance, on the other hand, holds the reciprocal:

$$
R_{h} \;=\; \frac{\Delta p}{Q} \;=\; \frac{8\mu L}{\pi R^{4}} .
$$

Every $\pi$ in the resistance is the same single factor, seen from below.

## A Numerical Check

Because the closed form comes from a two-step integral, it is worth confirming that a numerical quadrature reproduces it and that nothing was dropped in the angular integration:

```python
import math
phi = (1 + 5**0.5) / 2
mu, R, dpL = 1.002e-3, 1e-3, 100.0          # water at 20 C, 1 mm tube, 100 Pa/m

u = lambda r: dpL * (R*R - r*r) / (4*mu)

n, h = 20000, R / 20000
s = sum((1 if i in (0, n) else 4 if i % 2 else 2) * u(i*h) * i*h
        for i in range(n + 1))
Q_num = 2 * math.pi * s * h / 3
print(Q_num, math.pi * dpL * R**4 / (8*mu))
```

The output is `3.919152511963318e-08` against an exact `3.9191525119633155e-08`, a relative error of $6.7\times10^{-16}$ — seven parts in $10^{16}$, which is round-off, not method. The corresponding mean velocity is $12.4750499$ mm/s and the flow is $2.351$ mL/min.

## The Fourth Power

With $\Delta p/L = 100$ Pa/m in water at 20 °C ($\rho = 998.2$ kg/m³, $\mu = 1.002$ mPa·s), the law gives the following, all computed from $\pi = 3.14159265358979\ldots$:

| $R$ (mm) | $Q$ (nL/s) | $\bar v$ (mm/s) | $\mathrm{Re} = 2\rho\bar v R/\mu$ | $Q$ under Golden Pi (nL/s) |
|---:|---:|---:|---:|---:|
| 0.2 | 0.062706 | 0.4990 | 0.199 | 0.062766 |
| 0.5 | 2.449472 | 3.1188 | 3.107 | 2.451821 |
| 1.0 | 39.191525 | 12.4750 | 24.855 | 39.229116 |
| 2.0 | 627.064407 | 49.9002 | 198.84 | 627.665849 |

Two columns deserve comment. First, the fourth power: multiplying the radius by ten multiplies the flow by ten thousand exactly, which is why a pipe's bore dominates every other design choice and why a 0.1% change in a constant is a much smaller effect than a 0.1% change in a radius. Second, the Reynolds number column: it is computed without the constant at all, from $\bar v$ and $R$, which means the laminar–turbulent transition — the single most consequential fact about a pipe — is entirely independent of how one writes the circle constant.

## Capillary Rise: The Cleanest Cancellation

Now stand the tube upright in a liquid. Surface tension pulls a meniscus up the wall with a force $2\pi R\gamma\cos\theta$ (perimeter times surface tension times the cosine of the contact angle), and gravity pulls the raised column down with weight $\rho g \cdot \pi R^{2} \cdot h$ (density times area times height). Setting them equal:

$$
2\pi R\gamma\cos\theta \;=\; \rho g\, \pi R^{2} h
\qquad\Longrightarrow\qquad
h \;=\; \frac{2\gamma\cos\theta}{\rho g R}.
$$

The constant appears on both sides and cancels identically. Jurin's 1718 law needs no circle constant, and this is not an accident of algebra — it is the same structural fact as the shear balance at the top of the article: a perimeter divided by an area gives $1/R$, and the transcendental factor rides along on both numerator and denominator.

For water at 20 °C ($\gamma = 0.0728$ N/m, $\theta = 0$):

| $R$ (mm) | capillary rise $h$ (mm) |
|---:|---:|
| 0.2 | 74.369 |
| 0.5 | 29.748 |
| 1.0 | 14.874 |

Every entry is identical under $\hat\pi = 4/\sqrt\varphi$ — to the last digit, necessarily, because the letter $\pi$ does not survive the cancellation. A reader looking for a laboratory test that distinguishes one numeral from the other will not find it here. This is a location statement, not an argument: it says the question of the circle constant is simply not addressed by capillary rise, in the same way that a statement about the colour of a car is not addressed by its odometer.

## Venturi Metering: One Area, One Constant

A converging–diverging throat measures flow from a pressure drop. Bernoulli's equation along the centreline, $\tfrac12\rho v^{2} + p = \text{const}$, contains no constant; continuity, $A_{1}v_{1} = A_{2}v_{2}$, contains none either. Combining them,

$$
Q \;=\; A_{2}\sqrt{\frac{2\Delta p}{\rho\left(1-\beta^{4}\right)}},
\qquad \beta = \frac{A_{2}}{A_{1}},
$$

so the constant survives only inside $A_{2}$ — and inside the ratio $\beta^{4}$ it is already gone. With $r_{2} = 10$ mm, $\beta = 0.5$ and $\Delta p = 20$ kPa in water, the factor under the root is $6.537859$ m/s and the discharge is $2.053929$ L/s, or $2.055899$ L/s under Golden Pi. Again: one constant, one place, one multiplication.

## Under Golden Pi

Write $\hat\pi = 4/\sqrt\varphi = 3.1446055110$, so that $\hat\pi/\pi = 1.0009590223$ — the familiar $+0.0959022309\%$. Substituting into the pipe law:

$$
\hat Q \;=\; \frac{4}{\sqrt\varphi}\cdot\frac{\Delta p R^{4}}{8\mu L}
\;=\; \frac{\Delta p R^{4}}{2\sqrt\varphi\,\mu L},
$$

where $2\sqrt\varphi = 2.5440392990$ is a root of $y^{4} - 4y^{2} - 16 = 0$ — algebraic of degree four, where the conventional coefficient $\pi/8 = 0.3926990817$ is transcendental. Because $Q$ is linear in the constant, the fractional shift is the whole label gap:

$$
\frac{\hat Q}{Q} \;=\; \frac{\hat\pi}{\pi} \;=\; 1.0009590223 .
$$

The consequences fan out predictably, and it is worth being precise about which ones move:

| Quantity | Dependence on $\pi$ | Change under $\hat\pi$ |
|---|---|---|
| Flux $Q$ | $\pi^{+1}$ | $+0.0959022309\%$ |
| Flux per radian $Q/2\pi$ | $\pi^{0}$ | none |
| Mean velocity $\bar v$ | $\pi^{0}$ | none |
| Profile $u(r)$ | $\pi^{0}$ | none |
| Reynolds number | $\pi^{0}$ | none |
| Hydraulic resistance $R_{h}$ | $\pi^{-1}$ | $-0.0958103466\%$ |
| Capillary rise $h$ | $\pi^{0}$ (cancels) | none |
| Venturi discharge | $\pi^{+1}$ (via $A_{2}$) | $+0.0959022309\%$ |

Pick the golden radius $R = \varphi^{1/4}\,\text{mm} = 1.1278384856$ mm. Under Golden Pi the cross-section is $\hat\pi R^{2} = (4/\sqrt\varphi)\cdot\sqrt\varphi = 4$ mm² exactly — a tube whose area is an integer in square millimetres — and the flux is exactly

$$
\hat Q \;=\; \frac{\Delta p\,\sqrt\varphi}{2\mu L},
\qquad \frac{\sqrt\varphi}{2} = 0.6360098248 = \text{a root of } 16y^{4}-4y^{2}-1=0 .
$$

At $\Delta p/L = 100$ Pa/m that is $63.47$ µL/s against the conventional reading of the same tube, $63.41$ µL/s. The ordinary coefficient $\pi/8$ and the golden $1/(2\sqrt\varphi)$ differ by exactly the label gap; there is no other difference, because there is no other place the constant could enter.

## What a Flow Measurement Can and Cannot Resolve

It is tempting to end by proposing an experiment. The arithmetic says something more interesting than a proposal.

Because $Q \propto R^{4}$, the sensitivity to the tube's radius is four times the sensitivity to the constant:

$$
\frac{dQ}{Q} \;=\; 4\,\frac{dR}{R} .
$$

To see a $0.0959\%$ change in flow you must know the radius to $0.024\%$ — on a 1 mm tube, a quarter of a micrometre, $\pm0.24$ µm. That is achievable in principle with a precision bore and a great deal of care, and it is measured as a physical length, which is a genuine measurand. But notice what such an experiment would establish: it would compare a measured flow to a computed coefficient. The constant itself is never measured in the process, because the constant is not an object in the apparatus. It is a number that appears when a closed curve's turn is counted in radians, and that counting is done on paper.

Capillary rise, meanwhile, would not respond at all: $\partial \ln h/\partial \ln \pi = 0$ exactly. There is a pleasing discipline in that. A physical theory is not made more or less testable by which numeral you prefer; it is made testable by where the numeral sits in the algebra, and in a pipe it sits in exactly one place — the area of a disc — while the flow's dependence on the fluid, the bore, the length and the turbulence threshold sits in places the constant never visits.

Hagen measured flows in 1839 and Poiseuille in 1840–41, and what their experiments established was the fourth power of the radius and the inverse of the length, together with the viscosity of water. The prefactor was never the point of the measurement, and it could not have been: the prefactor is a definition wearing a geometric costume. Under either reading of the circle constant, the profile is a paraboloid, the peak is twice the mean, the shear at the wall is $4\mu\bar v/R$, and a doubled bore carries sixteen times the flow. Those are the pipe's facts. The rest is the price of a turn.

## Further Reading

- [**Stokes' Law: Why the Drag on a Sphere Is Exactly 6πμRv, Why Only One Power of the Constant Survives, and What Golden Pi Changes**](/blog/posts/2026-10-31-stokes-law-drag-sphere-6pi-viscosity-golden-pi/) — the same viscosity, a different geometry, and the constant arriving through a surface integral rather than a cross-section.
- [**The Coaxial Cable: Why Its Characteristic Impedance Is a Logarithm and Not a Circle, Why the 2π Cancels, and What Golden Pi Changes**](/blog/posts/2026-11-02-coaxial-cable-characteristic-impedance-2pi-golden-pi/) — a case where the per-radian bookkeeping is exactly what makes the constant disappear.
- [**The Fine-Structure Constant: Why 4π Appears in the Denominator, Why It Cancels in the Ratio, and What Golden Pi Changes**](/blog/posts/2026-09-13-fine-structure-constant-4pi-cancels-golden-pi/) — the same ledger applied to a genuine physical measurand.
- [**The Heat Kernel: Why Diffusion Spreads as √t, Why the Constant Enters Only Under a Root, and What Golden Pi Changes**](/blog/posts/2026-09-17-heat-kernel-diffusion-computes-circle-constant-golden-pi/) — the same parabolic equation, one dimension down, with the constant in a different place.
- [**The Buffon Needle: Why Dropping a Stick Computes π, Why the Answer Is Only an Average of a Projection, and What Golden Pi Changes**](/blog/posts/2026-11-26-buffon-needle-projection-average-golden-pi/) — a probability whose constant comes from averaging over a turn, and what that average is worth.
