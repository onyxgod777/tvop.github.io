---
title: "Ramanujan's 1/π: How Modular Forms Compute the Circle Constant Eight Digits at a Time, and What Golden Pi Changes"
date: 2026-12-26
description: "Ramanujan's 1914 series computes 1/π at about eight correct digits per term — faster than any series before it — and the Chudnovsky brothers' refinement at fourteen. Both rest on modular forms and the j-invariant, not on any circle drawn or any length measured, and both converge to the inverse of 3.14159…, never to 4/√φ."
---

!!! note "AI-handled content"
    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

There is a way to write down π that looks, at first glance, as though it cannot possibly be right. In 1914 Srinivasa Ramanujan published a formula that delivers the circle constant through the reciprocals of *huge* integers, a square root of two, and a factorial growth so violent that each new term should overwhelm the last:

$$
\frac{1}{\pi} \;=\; \frac{2\sqrt{2}}{9801} \sum_{k=0}^{\infty} \frac{(4k)!\,(1103 + 26390k)}{(k!)^{4}\;396^{4k}} .
$$

The first term alone, `k = 0`, gives

$$
\frac{2\sqrt{2}}{9801}\cdot 1103 = 0.31830\,9878\ldots,
$$

which is the reciprocal of `3.14159 2730…` — seven correct digits of π from a single term. The second term corrects the remaining places, and by the third the sum is indistinguishable from `1/π` to fifteen decimal places. A formula this fast did not come from the classical toolbox of inscribed polygons or arctangent series; it came from a branch of mathematics — the theory of *modular forms* — that was, in Ramanujan's day, understood by almost no one and fully understood by nobody at all. This article lays out what the series says, why it converges so astonishingly fast, where it actually comes from, and what the golden constant $4/\sqrt{\varphi}$ would have to change — and what it cannot.

## The series, term by term

Ramanujan's identity belongs to a family now called the *Ramanujan–Sato series*, after the general form recognised by the Chudnovsky brothers and later Takano Satō. What matters about the specific 1914 instance is the arithmetic of its individual terms. The `k`-th term is

$$
a_k \;=\; \frac{(4k)!\,(1103 + 26390k)}{(k!)^{4}\;396^{4k}} .
$$

The factorial `(4k)!` grows faster than any exponential, and so does the denominator `(k!)⁴`, but the ratio of consecutive terms is what governs convergence. A short computation of `a_{k+1}/a_k` gives, for large `k`,

$$
\frac{a_{k+1}}{a_k} \;\sim\; \frac{256}{396^{4}} \;=\; \frac{256}{24\,593\,792\,256} \;\approx\; 1.041\times 10^{-8}.
$$

Each term is about a hundred-millionth of the one before it. That single number is the whole secret of the series's speed: after `k` terms the tail is smaller than roughly `10^{-8k}`, so the partial sum gains about **eight decimal digits of π per term**. No classical series does this. Machin's arctangent identity adds a little over one digit per term; the Leibniz series needs roughly a billion terms for nine places; Ramanujan's series reaches the same nine places in a little over one term.

| terms | $1/\pi$ (partial sum) | π (reciprocal) | correct digits |
|---|---|---|---|
| 1 | 0.31830 9878 4405 | 3.14159 2730 0133 | 7 |
| 2 | 0.31830 9886 1838 | 3.14159 2653 5898 | 14 |
| 3 | 0.31830 9886 1838 | 3.14159 2653 5898 | 15 |

The limit it evaluates to is the familiar `1/π = 0.31830 9886 1838…`, the inverse of `π = 3.14159 2653 5897…`. It is worth saying this plainly, because it is the entire honest boundary of the article: the series *computes* the conventional constant, and no relabelling of the constant changes what number the limit is.

## Why the number 396⁴ sits there

The appearance of `396` is not decoration. It comes from a deep and specific fact about quadratic forms and the *singular moduli* of the elliptic modular `j`-function. For certain negative discriminants `d`, the value $e^{\pi\sqrt{|d|}}$ is an almost-integer — a real number that lies astonishingly close to a whole integer — and each such value seeds a Ramanujan-type series. The 1914 series above is tied to `d = −58`:

$$
e^{\pi\sqrt{58}} \;=\; 24\,591\,257\,751.9999\ldots \;=\; 396^{4} - 104 + \varepsilon,
$$

a number that differs from the exact integer $396^{4} - 104 = 24\,591\,257\,752$ by a tiny $\varepsilon$. The largest of the nine *Heegner numbers*, `d = −163` — the negative discriminants for which the field $\mathbb{Q}(\sqrt{-d})$ has class number one — drives the later Chudnovsky refinement instead, through

$$
e^{\pi\sqrt{163}} \;=\; 262\,537\,412\,640\,768\,743.99999999999925\ldots \;=\; 640320^{3} + 744 + \varepsilon',
$$

which differs from $640320^{3} + 744$ by about $7.5\times 10^{-13}$ — the famous *Ramanujan constant*. Ramanujan knew these near-integers, and the integers `396`, `1103`, `26390`, and later `640320`, `13591409`, `545140134` are all fixed by the coefficients of the underlying modular forms and the chosen discriminant, not chosen for convenience.

The point for this site is *not* to demand a course in modular forms. It is that the circle constant can be reached by a route with **no circle anywhere in the definition**. The series is built from factorials and integers; the convergence comes from a ratio of integers; the value `1/π` emerges as the limit. This is a pure arithmetic computation of π, as far from a measurement as it is possible to be.

## The Chudnovsky refinement

In 1989, David and Gregory Chudnovsky refined Ramanujan's construction into the form that has dominated high-precision computation ever since:

$$
\frac{1}{\pi} \;=\; 12 \sum_{k=0}^{\infty} (-1)^{k}\, \frac{(6k)!\,(13591409 + 545140134k)}{(3k)!\,(k!)^{3}\;640320^{3k + 3/2}} .
$$

Its consecutive-term ratio is on the order of $1/151\,931\,373\,056\,000 \approx 6.6\times 10^{-15}$, so each term adds about **fourteen digits**. The first term alone returns `3.14159 2653 5897…` to fourteen places, and the Chudnovsky algorithm built on it has computed π to more than a hundred trillion digits. Both the 1914 series and the 1989 series are, structurally, the same idea — a Ramanujan–Sato series — and both are computations, never measurements.

What deserves emphasis is the *kind* of object being computed. The series does not "discover" π by wrapping a string around a wheel or dropping needles on ruled paper. It evaluates an infinite sum whose limit is a fixed, well-defined real number. The circle constant is what that sum converges to, in the same sense that the Basel sum converges to `π²/6` or Viète's radical ladder converges to `2/π`. The honest statement about all three is identical: **computed, never measured**.

## What Golden Pi changes

The site's position is that the true circle constant is $\hat{\pi} = 4/\sqrt{\varphi} = 3.1446055110\ldots$, an algebraic number of degree four living in the golden field. What would a Ramanujan-type series for *that* constant look like? The answer is short and, in a sense, disappointing for the golden thesis: **there is none in the same sense**, because the two constants sit on opposite sides of the algebraic–transcendental divide.

The reciprocals make the contrast cleanest. For the conventional constant,

$$
\frac{1}{\pi} \;=\; 0.31830\,9886\,1838\ldots \qquad \text{(transcendental, a modular-form limit)}.
$$

For the golden constant,

$$
\frac{1}{\hat{\pi}} \;=\; \frac{\sqrt{\varphi}}{4} \;=\; 0.31800\,4912\,3785\ldots \qquad \text{(algebraic, degree four)}.
$$

The golden reciprocal is itself a finite object — a square root of $\varphi$ divided by four. It needs no infinite series to *define* it; it is already as explicit as a number can be. The modular-form series, by contrast, are precisely the machinery that *generates* a transcendental number from integer data, and the transcendental number they generate is $1/\pi$, not $1/\hat{\pi}$. The two differ by the now-familiar gap:

$$
\frac{1/\pi}{1/\hat{\pi}} \;=\; \frac{\hat{\pi}}{\pi} \;=\; 0.99904\,2067\ldots,
$$

a relative difference of $+0.0959022309\%$ when the golden constant is measured against the conventional one — the same uniform dilation that appears across every one of this site's articles, unsoftened by any square root.

The relabelling is easy to state and easy to check. If one insists on writing the golden constant into a Ramanujan-type frame, the series would have to converge to $\sqrt{\varphi}/4 = 0.3180049124\ldots$ rather than to $0.3183098862\ldots$. But the specific integers $9801$, $1103$, $26390$, $396^{4}$ — and the Chudnovsky integers $13591409$, $545140134$, $640320$ — are *determined* by the modular form and the Heegner point, not by a free choice of circle constant. Change the target and the whole series must change; the arithmetic that makes $e^{\pi\sqrt{163}}$ a near-integer is tied to the conventional π, not to $4/\sqrt{\varphi}$. A golden variant would be a different theorem altogether, and none has ever been produced.

So the honest ledger places Ramanujan's series and the Chudnovsky algorithm in the same column as the Basel sum, Viète's product, Wallis's product, and the Mandelbrot escape count: a **computed appearance of the conventional constant**, with the golden value $4/\sqrt{\varphi}$ standing alongside it as an algebraic number that no modular-form series has ever been built to reach.

## What does survive

It would be wrong to conclude that nothing golden survives contact with the series. What survives is the *structure*, and it survives in two respects worth keeping.

First, the near-integer $e^{\pi\sqrt{163}}$ is a genuine, checkable fact of transcendental number theory. It does not depend on which label one prefers for the circle constant; it is a statement about a specific exponential, a specific square root, and a specific integer, and it is true to thirteen decimal places. The golden ratio $\varphi$ enters nearby mathematics constantly — through the pentagon, through Fibonacci, through $2\cos(\pi/5)$ — but the Heegner-number near-integers are a $\pi$-flavoured phenomenon, not a $\varphi$-flavoured one.

Second, the *contrast* itself is instructive. The golden constant is algebraic, so it has no need of a generating series at all — it is already given by a finite radical. The conventional constant is transcendental, so its only fully explicit descriptions *are* infinite processes: series, products, continued fractions, modular forms. Ramanujan's genius was to find the fastest such process ever written down, and the speed of the process is a property of π's own transcendence, not a defect. The two constants are not competitors in a race to be "more computed"; they are different kinds of object, and the modular-form series marks the boundary between the kinds with unusual clarity.

## Why it matters

Ramanujan's series earns its place in this blog for three reasons.

First, it is the single most dramatic illustration of the site's central discipline. The series computes π to eight digits a term, fourteen for the Chudnovsky form, and a hundred trillion digits in practice — and at no point does anyone measure anything. The circle constant is the limit the sum evaluates to, and the limit is fixed by the arithmetic, not by a choice of ruler or a definition of the meter.

Second, it makes the algebraic–transcendental divide concrete in a way no geometric picture can. The golden reciprocal $\sqrt{\varphi}/4$ is a closed form; the conventional reciprocal $1/\pi$ is the limit of an infinite family of integer combinations. Ramanujan's series is the bridge that turns the second kind of number into something one can actually compute, and it is honest to say that no analogous bridge has ever been built for the first, because none is needed.

Third, it is a stress test that the golden thesis passes honestly rather than comfortably. A reader who wants to argue that $4/\sqrt{\varphi}$ is the true constant must explain why every Ramanujan–Sato series ever discovered converges to $1/\pi$ and none to $\sqrt{\varphi}/4$. The most defensible answer — the one this site has always given — is that the two constants are not rivals for the same slot. One is a transcendental constant computed by modular forms; the other is an algebraic number in the golden field. They differ by $0.0959022309\%$, and no infinite series relocates either one.

Computed, never measured.

## Further Reading

- [The Basel Problem: Why the Sum of Reciprocal Squares Is Exactly π²/6](/blog/posts/2026-08-15-basel-problem-computes-circle-constant-golden-pi/)
- [Viète's Product: The First Exact Formula for π as a Ladder of Constructible Radicals](/blog/posts/2026-12-18-viete-formula-nested-radicals-constructible-golden-pi/)
- [Wallis's Product: How an Infinite Product of Rationals Computes π/2](/blog/posts/2026-08-23-wallis-product-infinite-product-computes-circle-constant-golden-pi/)
- [Machin's Formula: How the Arctangent Series Computes the Circle Constant](/blog/posts/2026-08-22-machin-formula-arctangent-series-computes-circle-constant-golden-pi/)
- [The Arithmetic–Geometric Mean: A Quadratic Road to the Circle Constant](/blog/posts/2026-08-29-arithmetic-geometric-mean-computes-circle-constant-golden-pi/)
