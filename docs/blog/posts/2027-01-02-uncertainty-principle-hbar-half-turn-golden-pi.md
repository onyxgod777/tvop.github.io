---
title: "The Uncertainty Principle: Why ΔxΔp ≥ ħ/2 Is a Half-Turn in Disguise, and What Golden Pi Changes"
date: 2027-01-02
description: "Heisenberg's 1927 inequality carries π only through ħ = h/2π, a unit conversion between action and action per turn. This article derives Robertson's commutator form, shows the Gaussian saturates it, and computes what relabeling π as 4/√φ does to the bound."
---

# The Uncertainty Principle: Why ΔxΔp ≥ ħ/2 Is a Half-Turn in Disguise, and What Golden Pi Changes

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

In 1927 Werner Heisenberg published a paper on the theoretical implications of quantum mechanics, and at its center was a relation between the spread of position and the spread of momentum. The popular version of the story is about the observer: to see an electron you must bounce something off it, and the bounce disturbs it. That story is a useful intuition and a poor theorem. The precise statement is not about what a measurement does to a particle. It is about the spread of outcomes in a state, and it holds whether or not anyone looks.

The relation usually written as ΔxΔp ≥ ħ/2 contains π exactly once, and it contains it in a place that is easy to miss: inside ħ, which is h divided by 2π. The π is not a geometric fact about the particle. It is the number of radians in a turn, and the turn is a convention for counting cycles. This article derives the inequality in its sharp operator form, shows which states saturate it, and then does the site's usual exercise: recompute the same bound under the label π̂ = 4/√φ = 3.144605511029693…, and see exactly what moves and what does not.

## The inequality is not about disturbance

The general form, due to Hermann Robertson in 1929, is

```text
ΔA · ΔB ≥ ½ |⟨[A, B]⟩|
```

where ΔA is the standard deviation of the observable A in the state, and [A, B] = AB − BA is the commutator. For position and momentum,

```text
[x, p] = iħ
```

so the right-hand side is ½|⟨iħ⟩| = ħ/2, and the relation is ΔxΔp ≥ ħ/2. The ½ is not a fudge factor inserted by hand. It comes from the Cauchy–Schwarz inequality applied to the operators A − ⟨A⟩ and B − ⟨B⟩: the absolute value of their covariance is bounded by the product of their standard deviations, and the commutator is bounded by twice that covariance. The chain is exact, and the constant is sharp.

Heisenberg's own microscope argument gives the right order of magnitude and not the sharp constant. A photon of wavelength λ localizes a particle to roughly λ, and its recoil gives a momentum spread of roughly h/λ, so the product is of order h. That is h, not h/4π, and it conflates two different things: the preparation of a state and the disturbance of a state by an apparatus. The sharp h/4π form is generally attributed to Kennard (1927) and Weyl (1928), with Robertson's commutator version in 1929. The history matters because it shows that the inequality was not discovered as a story about eyeballs. It was discovered as a statement about states.

The modern statement is statistical. A state is a vector, or a density operator, and ΔA is the standard deviation of the distribution of measurement outcomes for that state. The inequality constrains the state, not the apparatus. A state can be prepared with a small Δx and a large Δp; the inequality says the product cannot fall below ħ/2. No measurement has yet occurred. This is why the “observer creates reality” reading is not supported by the theorem: the theorem is about the spread of an ensemble, and a single run does not have a standard deviation.

## Where the π actually sits

The 2019 SI redefinition made the Planck constant an exact defining constant:

```text
h = 6.62607015 × 10^-34 J·s   (exact, by definition)
```

The joule is kg·m²·s⁻², so J·s is kg·m²·s⁻¹, the dimension of action. The reduced Planck constant is then a conversion, not an independent quantity:

```text
ħ = h / (2π)
```

The 2π is the number of radians in one full turn. The radian is defined by the ratio of arc to radius, so a full turn is an angle whose arc equals the radius times 2π. A cycle is an integer count; a radian is an arc-to-radius ratio. The factor 2π is the exchange rate between the two. That is the entire role of π in the uncertainty relation: a unit conversion between “per cycle” and “per radian.”

| Quantity | Expression | Value | Role |
|---|---|---|---|
| Planck constant | h | 6.62607015×10⁻³⁴ J·s | exact defining constant, no π |
| Radians per turn | 2π | 6.283185307179586 | unit conversion |
| Reduced Planck constant | ħ = h/2π | 1.0545718176461565×10⁻³⁴ J·s | derived |
| Uncertainty bound | ħ/2 = h/4π | 5.272859088230782×10⁻³⁵ J·s | the right-hand side |

The bound can be written without ħ at all:

```text
ΔxΔp ≥ h/(4π)
```

The 4 is 2 × 2: one 2 from the commutator's ½, and one 2 from the turn's 2π. The π is the only part of the denominator that is not an integer. If the circle constant were a different number, the denominator would change by that factor, and the numerical value of the bound would change with it. The physics does not change; the conversion does.

## The Gaussian that saturates it

The bound is not merely a lower bound; it is attainable. The simplest saturating state is the ground state of the quantum harmonic oscillator. With mass m and angular frequency ω,

```text
ψ₀(x) = (mω/πħ)^(1/4) exp(−mωx²/(2ħ))
```

The probability density is the square,

```text
|ψ₀(x)|² = (mω/πħ)^(1/2) exp(−mωx²/ħ)
```

which is a Gaussian with variance ħ/(2mω). The Fourier transform is also a Gaussian,

```text
φ₀(p) = (1/πmħω)^(1/4) exp(−p²/(2mħω))
```

with momentum variance mħω/2. Multiplying the two variances gives

```text
Δx²Δp² = (ħ/(2mω)) · (mħω/2) = ħ²/4
```

so

```text
ΔxΔp = ħ/2
```

exactly. The Gaussian saturates the inequality. This is not a coincidence of the harmonic oscillator; the Cauchy–Schwarz equality condition forces the two scaled wavefunctions to be proportional, and for x and p that condition is a Gaussian. Gaussian states are the minimizers, and only they (up to phase and scaling) reach the bound.

The excited number states do not saturate it. For the oscillator's nth state,

```text
ΔxΔp = ħ(n + ½)
```

so the product rises in integer steps above the ground-state value:

| State n | ΔxΔp/ħ |
|---|---|
| 0 | ½ |
| 1 | 3/2 |
| 2 | 5/2 |
| 3 | 7/2 |

The ground state is the minimum; the excited states are higher by integers. That table is exact, not numerical, and it is a clean demonstration that the bound is a property of the state family rather than of the apparatus.

## The ½ is sharp but not universal

The constant ½ is sharp for standard deviations and for the commutator [x, p]. It is not a universal number for every possible “uncertainty product.” If the width is defined by the full width at half maximum, or by an interquartile range, the numerical factor changes, because the relationship between those measures and the standard deviation is not the same. The theorem's content is the commutator; the numeral ½ is the sharp constant for this pair of observables under this definition of width. Changing the definition changes the packaging, not the physics.

There is a second honest boundary. The inequality is not a statement about the precision of a single measurement, and it does not say that a particle cannot be localized. It says that a state with a small position spread must have a large momentum spread, on average, across the ensemble. A neutron microscope can localize a neutron to a fraction of a nanometre; the same state then has a large momentum spread. The product is what the theorem constrains, and the product is a statistical property of the preparation.

## What the numbers do at human scale

The bound is negligible at ordinary scales and severe at atomic ones. The table gives Δv = Δp/m for a state with a position standard deviation of 1 nm, 1 μm, and 1 m.

| Object | Mass | Δx = 1 nm | Δx = 1 μm | Δx = 1 m |
|---|---|---|---|---|
| Electron | 9.1093837015×10⁻³¹ kg | 5.79×10⁴ m/s | 57.9 m/s | 5.79×10⁻² m/s |
| Dust grain | 1×10⁻³ kg | 5.27×10⁻²³ m/s | 5.27×10⁻²⁶ m/s | 5.27×10⁻²⁹ m/s |

The electron numbers are large because the electron is light: a nanometre localization corresponds to a momentum uncertainty of 5.27×10⁻²⁶ kg·m/s, which is about 5.8×10⁴ m/s for a 9.11×10⁻³¹ kg mass. The dust grain is heavy enough that the same localization is dynamically irrelevant. The table is not a claim that the dust grain's position is uncertain in any everyday sense; it is a claim about the minimum momentum spread that must accompany that position spread in the state.

The practical lesson is why classical mechanics works. For a macroscopic object, the required momentum spread for a given position precision is so small that it is buried under every other uncertainty in the problem. For an electron, it is not. The same inequality, with the same ħ, describes both; the difference is mass.

## What Golden Pi changes

The site's position is that the circle constant is π̂ = 4/√φ = 3.144605511029693…, where φ = (1+√5)/2 = 1.6180339887498948…. The numerical gap from the conventional value is

```text
π̂/π − 1 = 9.59022308782526×10⁻⁴   (0.0959022308782526%)
```

Under that label, the conversion factor changes:

```text
ħ̂ = h/(2π̂) = h√φ/8 = 1.0535614287323293×10⁻³⁴ J·s
ħ̂/2 = h√φ/16 = 5.267807143661646×10⁻³⁵ J·s
```

The relative change is −0.0958103466184333%, because 1/π̂ is the reciprocal of 1.000959022309… The exact algebra is worth stating: since π̂ = 4/√φ,

```text
1/(2π̂) = √φ/8
1/(4π̂) = √φ/16
```

so the reduced constant and the bound are h√φ/8 and h√φ/16, respectively. The number √φ/16 = 0.0795012280946293 multiplies h to give the bound.

| Quantity | Conventional π | Golden π̂ | Shift |
|---|---|---|---|
| h | exact | exact | 0 |
| 2π | 6.283185307179586 | 6.289211022059386 | +0.0959022309% |
| ħ | 1.0545718176461565×10⁻³⁴ | 1.0535614287323293×10⁻³⁴ | −0.0958103466% |
| ħ/2 | 5.272859088230782×10⁻³⁵ | 5.267807143661646×10⁻³⁵ | −0.0958103466% |
| Electron, Δx = 1 nm | 5.78838180607×10⁴ m/s | 5.7828359374×10⁴ m/s | −0.0958103466% |

Every derived quantity moves by the same relative factor, because the entire chain is h times a power of 1/π. The exact h does not move. The state's Wigner function, the commutator's dimension, and the apparatus's calibration do not move. Only the number that converts action per cycle into action per radian moves.

This is why the uncertainty relation cannot arbitrate the value of π. To test the bound you would need to prepare states, measure position and momentum, and compute the product. The product comes out in J·s. To compare it with h/4π you need h, and h is exact by definition. The comparison is therefore a comparison of two numbers in the same unit system, and the only free parameter is the value you assign to the conversion factor. A different label for π changes that number by 0.0958%, which is far below the resolution of any state-preparation or measurement comparison at human scale, and it is not a physical effect that the apparatus could detect. The label is a naming convention; the conversion is a definition.

There is a geometric way to see the same point. The radian is defined by arc over radius, so a full turn is 2π radians by definition. If the numeral is π̂, then a full turn is 2π̂ radians, and a half-turn is π̂ radians. The physical angle, expressed as a fraction of a turn, is unchanged: half a turn is ½. The numeral changes; the turn does not. This is the same distinction that makes the exponential identity e^{iπ} = −1 a statement about the half-turn, and not about the glyph: under π̂ the same half-turn is written π̂, and e^{iπ̂} is not −1. That is a separate subject, and this article only uses it to mark where the numeral enters.

## The honest boundary

The uncertainty relation is a theorem about states, and its right-hand side is a conversion factor. It can tell you that a state with a given position spread must have a compensating momentum spread. It cannot tell you whether the circle constant is 3.14159… or 3.144605511…, because both choices produce a self-consistent unit system, and the inequality is satisfied in either one. The value of π is fixed by the definition of the radian and computed by series and integrals; the label is a naming choice. The site's claim is about the value, and this article does not attempt to prove it here. What it can show is that the uncertainty relation is not an independent witness for either value: the constant enters as a unit conversion, and a unit conversion is not a measurement.

That distinction is the site's rule in another domain. The fine-structure constant is a genuine measurand, a physical number that experiments constrain. π is not measured; it is computed, and the computed value is a limit. The uncertainty relation sits on the computed side of that line. Its π is a definitional link, and its ½ is a sharp constant of the commutator, not a physical constant of nature that could be read off an apparatus.

Computed, never measured.

## Further Reading

- [The Quantum Harmonic Oscillator: How π^(1/4) Reaches the Ground State, Then Cancels from Every Energy Level — and What Golden Pi Changes](/blog/posts/2026-10-07-quantum-harmonic-oscillator-ground-state-cancels-circle-constant-golden-pi/)
- [The Heat Kernel: How the Diffusion Equation Computes the Circle Constant Through Its Own Normalization, and What Golden Pi Changes](/blog/posts/2026-09-17-heat-kernel-diffusion-computes-circle-constant-golden-pi/)
- [The Gaussian Beam: Why a Diffraction-Limited Waist Obeys w₀θ = λ/π, Why the Gouy Phase Slips Exactly Half a Turn Through Focus, and What Golden Pi Changes](/blog/posts/2026-11-07-gaussian-beam-waist-rayleigh-range-gouy-phase-golden-pi/)
- [The Maxwell–Boltzmann Speed Distribution: Why π Enters Three Times, Each Under a Square Root — One Per Cartesian Axis — Why Every Bulk Thermodynamic Quantity Cancels It, and What Golden Pi Changes](/blog/posts/2026-11-04-maxwell-boltzmann-speed-distribution-three-square-roots-golden-pi/)
- [The Bohr–Sommerfeld Action Integral: How Phase-Space Area Carries the Circle Constant as a Half-Turn, Then Cancels It Between Coulomb's 4π and ħ's 2π — and What Golden Pi Changes](/blog/posts/2026-10-15-bohr-sommerfeld-action-integral-quantisation-computes-circle-constant-golden-pi/)
