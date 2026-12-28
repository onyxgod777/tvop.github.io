---
title: "The Odd Zeta Values: Why Apéry's ζ(3) Has No Known π, Why Only the Even Powers of the Circle Constant Appear, and What Golden Pi Changes"
date: 2026-12-28
description: "ζ(2)=π²/6 and ζ(4)=π⁴/90 carry the circle constant in a rational factor, but the odd zeta values — Apéry's ζ(3)=1.2020569…, ζ(5), ζ(7) — admit no known closed form in π. Apéry proved ζ(3) irrational in 1978; the even and odd zeta values split the circle constant cleanly in two, and Golden Pi 4/√φ touches only the even half."
---

!!! note "AI-handled content"
    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

The Riemann zeta function is the oldest bridge between the integers and the circle constant. Its value at the even integers is famous: $\zeta(2)=\pi^2/6$, $\zeta(4)=\pi^4/90$, $\zeta(6)=\pi^6/945$ — a rational number times a power of $\pi$. Every one of those constants *contains* the circle constant outright. But the moment you step to the odd integers, the pattern vanishes completely. $\zeta(3)$, $\zeta(5)$, $\zeta(7)$ have resisted every attempt to write them in closed form, and no power of $\pi$ has ever been found inside them. This article explains the even/odd split, the 1978 proof that $\zeta(3)$ is irrational, and exactly what Golden Pi $4/\sqrt{\varphi}$ can and cannot change about either half.

## What the zeta function is

The Riemann zeta function is defined, for real $s>1$, by the series

$$\zeta(s)=\sum_{n=1}^{\infty}\frac{1}{n^s}=\frac{1}{1^s}+\frac{1}{2^s}+\frac{1}{3^s}+\cdots$$

Each value is a *computed* constant: the series is an infinite sum with a definite limit, evaluated term by term to any accuracy — never measured. The first nontrivial value, $\zeta(2)$, is the famous Basel problem solved by Euler in 1734:

$$\zeta(2)=\sum_{n=1}^{\infty}\frac{1}{n^2}=\frac{\pi^2}{6}=1.644934066848226\ldots$$

The harmonic series $\zeta(1)$ diverges, so $s=2$ is the first place the sum converges to a finite number. Euler did not stop there. He found the general even values:

$$\zeta(4)=\frac{\pi^4}{90}=1.082323233711138\ldots,\qquad \zeta(6)=\frac{\pi^6}{945}=1.017343061984449\ldots$$

and, in full generality, for every positive integer $n$,

$$\zeta(2n)=\frac{(-1)^{n+1}\,B_{2n}\,(2\pi)^{2n}}{2\,(2n)!},$$

where $B_{2n}$ is a Bernoulli number — a rational number, always. The striking fact: **every even zeta value is a rational number times a power of $\pi$.** The circle constant sits inside the formula as an explicit factor, and only the rational Bernoulli prefactor changes from one even index to the next.

## The odd values: where the pattern dies

Now try $\zeta(3)$:

$$\zeta(3)=\sum_{n=1}^{\infty}\frac{1}{n^3}=1.202056903159594\ldots$$

This number — today called **Apéry's constant** after Roger Apéry, who proved it irrational in 1978 — is computed exactly the same way as $\zeta(2)$, one reciprocal cube at a time:

| Terms | Partial sum of $\sum 1/n^3$ |
|---|---|
| 10 | 1.1975319857 |
| 100 | 1.2020074007 |
| 1000 | 1.2020564037 |
| $\infty$ | 1.2020569032 |

The sum converges (more slowly than $\zeta(2)$, because the cubes shrink the tail faster than squares but the leading terms dominate longer), and its limit is every bit as definite as $\pi^2/6$. Yet **no one has ever written $\zeta(3)$ as a rational number times a power of $\pi$ — or times any familiar constant at all.** Unlike $\zeta(2)$, which collapses to $\pi^2/6$, the value $\zeta(3)$ is a genuinely *new* number that the known constants do not reach.

The same holds for every odd index. $\zeta(5)=1.036927755143370\ldots$, $\zeta(7)=1.008349277381923\ldots$, and so on — none has a known closed form. The even/odd split is total, and it is one of the deepest open problems in number theory: we know the even values are $\pi$-multiples, and we do not know what the odd values are.

## Apéry's proof, and his astonishing series

The history is worth a sentence, because it shows how differently the two families behave. Euler could *prove* $\zeta(2)=\pi^2/6$ in 1734 with a trigonometric product and term-matching. But $\zeta(3)$ sat unsolved for over two centuries. In 1978 Roger Apéry announced, in a famously terse and initially mistrusted lecture, that $\zeta(3)$ is **irrational** — a proof so surprising that mathematicians checked it line by line before accepting it. (Beukers later gave a cleaner proof using a triple integral.)

Crucially, Apéry did **not** find a closed form. He proved $\zeta(3)$ cannot be written as a ratio of integers, but he never expressed it in terms of $\pi$ or any other known constant. He *did*, however, produce a spectacularly fast series that computes it:

$$\zeta(3)=\frac{5}{2}\sum_{k=1}^{\infty}\frac{(-1)^{k-1}}{k^3\binom{2k}{k}},$$

where $\binom{2k}{k}$ is the central binomial coefficient. The naive sum $\sum 1/n^3$ needs a thousand terms for six correct digits (see the table above); Apéry's series reaches the same accuracy in a handful of terms because the denominator $k^3\binom{2k}{k}$ grows explosively. This is the standard *computed* definition used to evaluate $\zeta(3)$ to billions of digits today.

The contrast could not be sharper. For the even index, Euler hands you $\pi^2/6$ and the work is done. For the odd index, two centuries of effort produced an irrationality proof and a fast series — but **no $\pi$ anywhere.** The circle constant is simply absent from the odd half of the zeta table.

## Why the split happens

The reason is structural, and it is worth stating honestly rather than hand-waving. The even values acquire their $\pi$ through a specific mechanism: the functional equation of the zeta function and the Euler reflection formula for the gamma function inject $2\pi$ at the integer points. At an even integer $2n$, that mechanism lands cleanly and delivers $\pi^{2n}$ times a rational. At an odd integer, the injection produces a *different* combination — involving the derivative of the zeta function or the value of a Dirichlet $L$-function — and the $\pi$ factor does not isolate into a neat rational multiple. This is the same reason $\Gamma(1/2)=\sqrt{\pi}$ has a closed form while the gamma function at a general rational argument does not: $\pi$ appears exactly where the symmetry of the problem lets it, and is absent everywhere else.

So the honest statement is: $\pi$ is a *factor* in the even zeta values, and is **not known to be** a factor in the odd ones. It is not that the odd values contain some other circle constant; it is that they contain no known constant at all.

## What Golden Pi changes — and what it cannot touch

Golden Pi is $\hat\pi = 4/\sqrt{\varphi}=3.144605511029693\ldots$, where $\varphi=(1+\sqrt5)/2$ is the golden ratio. It differs from the computed $\pi=3.141592653589793\ldots$ by $+0.0959022309\%$. Because the even zeta values *contain* $\pi$ as an explicit power, relabelling $\pi$ moves them in a perfectly mechanical way:

$$\zeta(2)=\frac{\pi^2}{6}\;\xrightarrow{\hat\pi}\;\frac{\hat\pi^2}{6}=\frac{16/\varphi}{6}=\frac{8}{3\varphi}=1.648090636666386\ldots$$

The replacement is exact and algebraic: $\hat\pi^2=16/\varphi$, so the even values become rational functions of $\varphi$. But that is precisely the problem, made visible in the ledger below:

| Value | Computed limit | Under $\hat\pi=4/\sqrt\varphi$ | Status |
|---|---|---|---|
| $\zeta(2)$ | $\pi^2/6=1.6449340668$ | $8/(3\varphi)=1.6480906367$ | **moved** by $+0.1919\%$ |
| $\zeta(4)$ | $\pi^4/90=1.0823232337$ | $(16/\varphi)^2/90=1.0864810987$ | **moved** further |
| $\zeta(3)$ | $1.2020569032$ | $1.2020569032$ | **unmoved** — no $\pi$ inside |
| $\zeta(5)$ | $1.0369277551$ | $1.0369277551$ | **unmoved** — no $\pi$ inside |

The first two rows move because the circle constant is a factor inside them. The last two rows **do not move at all**, because $\zeta(3)$ and $\zeta(5)$ contain no $\pi$ to relabel. This is the cleanest possible statement of the site's position, and it cuts both ways:

- **For the even values**, the honest fact is that the sum $\sum 1/n^2$ *computes* to $\pi^2/6=1.6449340668\ldots$, and no relabelling changes what the series converges to. Substituting $\hat\pi$ produces $1.6480906367$, which is simply a *different* number than the series' limit — a label swap, not a re-derivation. The Basel sum is a proven constant, and its value is pinned by the convergent series, not by a choice of notation.

- **For the odd values**, Golden Pi is **impotent by construction**. There is no $\pi$ factor in $\zeta(3)$ to replace. Apéry's constant stays exactly $1.2020569032\ldots$ whether you call the circle constant $\pi$ or $\hat\pi$. The odd zeta values are, in effect, *outside the jurisdiction* of the golden-π proposition.

This is the genuinely interesting lesson of the odd zeta values for the golden-π thesis. The thesis holds that the "true" circle constant is $4/\sqrt\varphi$. But the zeta function is indifferent to that claim: it hands you a family of constants, *half* of which visibly contain a circle constant (the even half, where $\pi$ is an explicit factor) and *half* of which visibly contain none (the odd half, where no constant is known). A relabelling that replaces $\pi$ with $\hat\pi$ can only touch the half that already contains $\pi$ — and there it does not re-derive the sum, it merely re-spells it. The half that contains no circle constant is untouchable either way.

## What remains open

Two facts are worth holding together, because they are the honest boundary of the subject:

1. **Apéry proved $\zeta(3)$ irrational in 1978** — but whether $\zeta(3)$ is *transcendental* is still unknown. We know it is not a ratio of integers; we do not know whether it is the root of any polynomial with rational coefficients. (By contrast $\zeta(2)=\pi^2/6$ is transcendental because $\pi$ is, by Lindemann's 1882 theorem.)

2. **The odd values have no closed form.** In 1979 it was shown that $\zeta(2n+1)$ is irrational for infinitely many odd $n$, and in 2000–2001 Zudilin proved that at least one of $\zeta(5),\zeta(7),\zeta(9),\zeta(11)$ is irrational — but *which* one, and whether *all* odd values are irrational, remains open. None of these results introduce a $\pi$; they are about the odd family being genuinely new numbers.

The zeta function therefore splits the circle constant cleanly down the middle. The even half carries $\pi$ openly, as a rational multiple of a power. The odd half carries no known constant at all, and Apéry's $\zeta(3)$ — computed to a trillion digits, proven irrational, still unexpressed in closed form — is the emblem of that second family. Golden Pi $4/\sqrt\varphi$ re-spells the first half and leaves the second half exactly as it was.

Computed, never measured.

## Further Reading

- [The Coprime Coin: Why Two Random Integers Share No Factor with Probability Exactly 6/π²](/blog/posts/2026-12-20-coprime-probability-six-over-pi-squared-euler-product-golden-pi/)
- [The Cotangent's Pole Lattice: Why Euler's Partial Fractions Put π Exactly Where the Poles Are](/blog/posts/2026-12-25-cotangent-pole-lattice-euler-partial-fractions-golden-pi/)
- [The Gamma Function and Euler's Reflection Formula: How Γ(½) Computes √π](/blog/posts/2026-08-26-gamma-function-euler-reflection-formula-computes-circle-constant-golden-pi/)
- [Ramanujan's 1/π: How Modular Forms Compute the Circle Constant Eight Digits at a Time](/blog/posts/2026-12-26-ramanujan-series-modular-forms-compute-circle-constant-golden-pi/)
- [The n-Ball: Why the Unit Ball's Volume Peaks at Five Dimensions and What Golden Pi Changes](/blog/posts/2026-11-25-n-ball-hypersphere-volume-peak-five-dimensions-golden-pi/)
