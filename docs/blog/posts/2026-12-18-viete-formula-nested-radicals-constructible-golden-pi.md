---
title: "Viète's Product: Why the First Exact Formula for π Is an Infinite Ladder of Constructible Radicals, Why the Limit Is Not Constructible, and What Golden Pi Changes"
date: 2026-12-18
description: "In 1593 François Viète wrote the first exact analytical expression for π: 2/π equals an infinite product of nested square roots of 2, each factor constructible by straightedge and compass, yet the limit transcendental by Lindemann. This article derives the product from the half-angle formula, tabulates its convergence (2.8284, 3.0615, 3.1214, … → 3.14159265358979), and shows every partial product is a degree-2^k constructible number while the limit escapes the field — whereas Golden Pi 4/√φ = 3.1446055110 is itself a single constructible number of degree 4, a nested radical of 5, not of 2, reached in two quadratic steps."
---

# Viète's Product

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

In 1593 the French jurist and mathematician François Viète published a formula that had never existed before: an *exact* expression for the circle constant, written not as a decimal or an approximation but as a completed infinite process. He asserted that

```text
2/π = √(1/2) · √(1/2 + ½√(1/2)) · √(1/2 + ½√(1/2 + ½√(1/2))) · …
```

or, in the form that shows its machinery most clearly,

```text
π/2 = 2/√2 · 2/√(2+√2) · 2/√(2+√(2+√2)) · 2/√(2+√(2+√(2+√2))) · …
```

Every factor is a square root of a number built from 2 and square roots of 2. There are no trigonometric functions, no integrals, no limits written as limits — only an infinite tower of nested radicals. For the first time, π had a *formula* rather than a decimal record. The formula matters for two reasons that pull in opposite directions, and that tension is the subject of this article: every factor of Viète's product is *constructible*, and the limit is not.

## The Half-Angle Engine

The whole product is one identity applied over and over. The half-angle formula for cosine is

$$
\cos\frac{x}{2} \;=\; \sqrt{\frac{1+\cos x}{2}} ,
$$

which, starting from $\cos(\pi/2) = 0$, produces the sequence

$$
\cos\frac{\pi}{4} = \frac{\sqrt2}{2}, \qquad
\cos\frac{\pi}{8} = \frac{\sqrt{2+\sqrt2}}{2}, \qquad
\cos\frac{\pi}{16} = \frac{\sqrt{2+\sqrt{2+\sqrt2}}}{2}, \qquad \dots
$$

Now take the double-angle formula for sine and iterate it $n$ times:

$$
\sin x \;=\; 2\sin\frac{x}{2}\cos\frac{x}{2}
\;=\; 2^{n}\,\sin\frac{x}{2^{n}}\,\prod_{k=1}^{n}\cos\frac{x}{2^{k}} .
$$

Set $x = \pi/2$, where $\sin(\pi/2) = 1$:

$$
1 \;=\; 2^{n}\,\sin\frac{\pi}{2^{n+1}}\,\prod_{k=1}^{n}\cos\frac{\pi}{2^{k+1}} .
$$

As $n\to\infty$ the factor $2^{n}\sin(\pi/2^{n+1})$ tends to $\pi/2$, because $\sin u/u \to 1$ as $u\to 0$. Therefore

$$
\frac{\pi}{2} \;=\; \prod_{k=1}^{\infty}\cos\frac{\pi}{2^{k+1}}
\;=\; \frac{2}{\sqrt2}\cdot\frac{2}{\sqrt{2+\sqrt2}}\cdot\frac{2}{\sqrt{2+\sqrt{2+\sqrt2}}}\cdots
$$

That is Viète's product. Its origin is geometric — the factors are the cosines of the halved angles $\pi/4, \pi/8, \pi/16, \dots$ — but the finished object is purely algebraic: an infinite product of nested radicals.

## A Ladder of Constructible Numbers

Here is the observation that makes the formula structurally interesting. A real number is *constructible* (straightedge and compass) precisely when it lies in a tower of quadratic field extensions of $\mathbb{Q}$ — each step adjoining a square root. The factors of Viète's product are built exactly that way, one radical at a time:

| Factor | Value | Field degree over $\mathbb{Q}$ |
|---|---|---|
| $2/\sqrt2$ | $1.4142135624$ | $2$ |
| $2/\sqrt{2+\sqrt2}$ | $1.0823922003$ | $4$ |
| $2/\sqrt{2+\sqrt{2+\sqrt2}}$ | $1.0195911582$ | $8$ |
| $2/\sqrt{2+\sqrt{2+\sqrt{2+\sqrt2}}}$ | $1.0048385724$ | $16$ |

Each factor is constructible, and each *partial product* is too — the $n$-th partial product lies in a field of degree $2^{n}$ over $\mathbb{Q}$. So Viète's formula can be read as an infinite staircase of constructible numbers:

```text
π ≈ 2 · (2/√2) · (2/√(2+√2)) · … · (2/√(2+√(2+…+√2)))   [n radicals]
```

Every rung is a length a compass could in principle draw. The ladder ascends forever, and the number it ascends *toward* is not on it.

## The Limit Is Not Constructible

Constructibility is not closed under limits. A sequence of constructible numbers may converge to a number that no tower of quadratic extensions contains, and π is the canonical example. Lindemann's 1882 theorem states that π is *transcendental* — it satisfies no polynomial with rational coefficients at all, hence lies in no finite tower of quadratic extensions, hence cannot be constructed. Viète's product makes this failure vivid: it *is* the escape, an infinite process whose every finite stage is constructible and whose limit is not.

Convergence is fast because the process is effectively a doubling. Each additional factor roughly doubles the number of correct binary digits, the standard signature of quadratic (or near-quadratic) convergence:

| Terms $n$ | Partial product $2\prod_{k\le n}$ | Error $\|\pi_n-\pi\|$ |
|---|---|---|
| 1 | $2.8284271247$ | $3.13\times10^{-1}$ |
| 2 | $3.0614674589$ | $8.01\times10^{-2}$ |
| 3 | $3.1214451523$ | $2.01\times10^{-2}$ |
| 4 | $3.1365484905$ | $5.04\times10^{-3}$ |
| 5 | $3.1403311570$ | $1.26\times10^{-3}$ |
| 10 | $3.1415914215$ | $1.23\times10^{-6}$ |
| 20 | $3.1415926536$ | $1.17\times10^{-12}$ |
| 30 | $3.1415926536$ | $4.0\times10^{-15}$ |

The limit is $\pi = 3.14159265358979\ldots$, and it is reached only in the infinite limit — no finite truncation of Viète's product is $\pi$ itself, and none ever lands on $3.1446055110$.

## The Nested Radical of Five

Now bring in the golden ratio. The golden ratio admits its own infinite nested radical,

$$
\varphi \;=\; \sqrt{1+\sqrt{1+\sqrt{1+\sqrt{1+\cdots}}}} \;=\; \frac{1+\sqrt5}{2} ,
$$

but — and this is the decisive difference — the infinite tower is a *curiosity* here, not a necessity. The golden ratio has a finite closed form, $\varphi = (1+\sqrt5)/2$, and so does its square root:

$$
\sqrt\varphi \;=\; \sqrt{\frac{1+\sqrt5}{2}} .
$$

It is a nested radical of **5**, and it is *finite*: one outer square root applied to $\sqrt5$. There is no infinite process anywhere in it. A compass and straightedge can construct it in exactly two quadratic steps:

$$
\mathbb{Q} \;\xrightarrow{\sqrt5}\; \mathbb{Q}(\sqrt5) \;\xrightarrow{\sqrt{\varphi}}\; \mathbb{Q}(\sqrt\varphi),
$$

a tower of degree $2\cdot2 = 4 = 2^{2}$. Golden π is therefore

$$
\hat\pi \;=\; \frac{4}{\sqrt\varphi} \;=\; \frac{4}{\sqrt{(1+\sqrt5)/2}} \;=\; 3.1446055110296931\ldots,
$$

a single constructible number of degree four, with minimal polynomial

```text
y⁴ + 16y² − 256 = 0
```

and the reciprocal identity

```text
1/π̂ = √φ/4 = 0.3180049124,     π̂² = 16/φ = 9.8885438200
```

## The Recursion Itself

Strip the formula to its engine. Every factor is $2/\sqrt{a_k}$, where the $a_k$ obey the single recurrence

$$
a_0 = 0, \qquad a_{k+1} = \sqrt{\,2 + a_k\,} .
$$

So $a_1 = \sqrt2$, $a_2 = \sqrt{2+\sqrt2}$, and so on, each step wrapping the previous one in "square root of two plus …". The sequence climbs monotonically toward the fixed point of $f(x)=\sqrt{2+x}$, which is the solution of $x = \sqrt{2+x}$, namely $x = 2$:

$$
\sqrt{2+\sqrt{2+\sqrt{2+\cdots}}} \;=\; 2 .
$$

This is why the product does not collapse to zero even though each factor is a hair above $1$: as $a_k \to 2$, the factor $2/a_k \to 1$, and the factors approach $1$ *fast enough* that their infinite product converges to the finite number $\pi/2$. The $n$-th factor overshoots $1$ by roughly $1/2^{n}$, and the telescoping of those tiny surpluses is exactly the $\pi/2$ that accumulates — the same balance by which $2\cdot\tfrac12\cdot\tfrac43\cdot\tfrac34\cdots$ hovers near a finite limit while the individual terms never reach it.

The point bears repeating because it is the whole difference from the golden case. The recurrence $a_{k+1}=\sqrt{2+a_k}$ needs infinitely many steps to reach its fixed point $2$, and $\pi$ needs infinitely many factors. The golden ratio's nested radical, $\sqrt{1+\sqrt{1+\cdots}}$, also needs infinitely many steps to reach its fixed point $\varphi$ — but $\varphi$ is *also* given in one finite step, $(1+\sqrt5)/2$. Viète's $\pi$ has no such finite step. That asymmetry, not the size of the digit gap, is where the two constants genuinely differ.

## What Golden Pi Changes

The contrast, then, is this. Viète's product builds the conventional constant $\pi$ as a limit of infinitely many nested radicals of **2** — each factor constructible, the limit transcendental, escaping every finite field. Golden π is a *single* nested radical of **5**, constructible in two steps, with no limit involved at all. The two numbers are distinct:

$$
\hat\pi - \pi \;=\; \frac{4}{\sqrt\varphi} - \pi \;=\; +0.0030128574\ldots \;=\; +0.0959022309\% .
$$

The gap is the recurring $0.0959022309\%$ that appears throughout this site, and it is a first-power quantity: $2\hat\pi = 8/\sqrt\varphi = 6.2892110221$ against $2\pi = 6.2831853072$, and $\hat\pi^{2} = 16/\varphi = 9.8885438200$ against $\pi^{2} = 9.8696044011$ (a doubled gap of $+0.1918964341\%$).

But Viète's product cannot *deliver* golden π. The half-angle engine, iterated, converges to $3.14159265358979\ldots$ and to nothing else, because its factors are the cosines $\cos(\pi/2^{k+1})$ of the halved angles, and those angles are halved from a full turn whose radian measure is $2\pi$. The construction encodes the *definition* of the constant it returns. Any polygon-doubling scheme — Archimedes' exhaustion, al-Kāshī's 805-million-sided polygon, Viète's product — computes the same number because they all implement the same limit: the perimeter of an inscribed $n$-gon as $n$ grows.

Golden π is reached by no such limit. It is not a truncation of Viète's product (no truncation is $4/\sqrt\varphi$), and it is not the limit of nested $\sqrt2$ radicals. It is a *different number*, supplied by a *different* construction — one that squares the circle exactly at radius $\varphi^{1/4}$, where the area reads $4$ rather than the transcendental $\pi\sqrt\varphi$. The honest statement is therefore not that Viète got π "wrong" and a nested radical of 5 gets it "right," but that the two belong to different structures: an infinite process with a transcendental limit, versus a finite constructible closed form.

## Further Reading

- [The Constructible Line: Lindemann, Wantzel, and the Degree Test](2026-10-29-constructible-numbers-squaring-circle-lindemann-golden-pi/) — why the circle constant is barred from straightedge and compass, and why $4/\sqrt\varphi$ is not.
- [Al-Kāshī's 805,306,368-Sided Polygon](2026-11-03-al-kashi-sexagesimal-polygon-cube-scaling-golden-pi/) — the sexagesimal record of $2\pi$ and why the polygon's defect scales as the cube of the constant.
- [The Quadratrix of Hippias](2026-11-18-quadratrix-hippias-rectifies-circle-golden-pi/) — another infinite process that rectifies the circle, whose endpoint is a limit and not a mark.
- [Five Algebraic Proofs of 4/√φ](five-algebraic-proofs-4-over-root-phi-pi/) — the algebraic character of golden π in five independent derivations.
- [Squaring the Circle with Golden Pi](squaring-circle-golden-pi-geometric-proof/) — the exact quadrature at radius $\varphi^{1/4}$.
