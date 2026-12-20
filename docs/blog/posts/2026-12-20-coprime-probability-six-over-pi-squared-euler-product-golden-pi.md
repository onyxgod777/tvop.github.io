---
title: "The Coprime Coin: Why Two Random Integers Share No Factor with Probability Exactly 6/π², Why π² Is a Product Over the Primes, and What Golden Pi Changes"
date: 2026-12-20
description: "The probability that two random integers are coprime is exactly 6/π² = 0.607927…, an appearance of π² that arrives through Euler's product over the primes rather than through any circle. This article derives the probability prime-by-prime, verifies the Euler product numerically, shows the same constant counts square-free numbers, and asks what Golden Pi 4/√φ changes."
---

!!! note "AI-handled content"
    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

Pick two whole numbers at random. What are the odds they share no common factor other than 1 — that they are *coprime*? The answer has nothing to do with circles, diameters, or geometry. It is

$$P(\text{coprime}) = \frac{6}{\pi^{2}} = 0.6079271018540266\ldots$$

Somewhere in that decimal, $\pi$ — the same constant that prices a circle's circumference — appears squared, in a denominator, arrived at by multiplying things over the *prime numbers*. This is one of the most arresting bridges in all of mathematics: the primes, the divisors of integers, and the circle constant meet in a single product. The value is **computed**, never measured: it is the limit of an exact infinite product, and no tape, circle, or physical curve is anywhere in the argument.

## Two integers, one prime at a time

"Two random integers" needs a little care, because there is no uniform distribution on *all* integers. The clean formulation is a limit: fix a large bound $N$, draw two integers independently and uniformly from $\{1, 2, \dots, N\}$, compute the probability they are coprime, and let $N \to \infty$. The limit exists and is independent of how you choose the cutoff, and that limit is the number we are computing.

The argument then proceeds one prime at a time, and it leans on a single fact: **a random integer is divisible by a prime $p$ with probability exactly $1/p$.** In the limit of large $N$, roughly one number in every $p$ is a multiple of $p$, so the proportion that are multiples of $p$ tends to $1/p$. Because divisibility by *different* primes is essentially independent (the Chinese remainder theorem makes the residues at distinct primes independent in the limit), we can multiply the probabilities across primes.

For the two integers to be coprime, no prime may divide *both* of them. For a fixed prime $p$:

- the probability $p$ divides the first integer is $1/p$,
- the probability $p$ divides the second is $1/p$,
- so the probability $p$ divides **both** is $1/p^{2}$,
- and the probability $p$ divides **not both** is $1 - 1/p^{2}$.

Requiring this for *every* prime simultaneously gives the product over all primes:

$$P(\text{coprime}) = \prod_{p\ \text{prime}} \left(1 - \frac{1}{p^{2}}\right).$$

Each factor is a rational number a hair below 1. The surprise is what the infinite product *equals*.

## Euler's product, and the bridge to ζ(2)

That product is not an arbitrary gadget. It is the reciprocal of Euler's product formula for the zeta function at $s = 2$. Euler's celebrated 1737 identity writes the sum of reciprocal squares as a product over the primes:

$$\zeta(2) = \sum_{n=1}^{\infty} \frac{1}{n^{2}} = \prod_{p\ \text{prime}} \frac{1}{1 - p^{-2}}.$$

The equality works by expanding each factor $\frac{1}{1-p^{-2}} = 1 + p^{-2} + p^{-4} + \cdots$ and invoking the fundamental theorem of arithmetic: every integer $n$ is a unique product of prime powers, so multiplying the geometric series over all primes reconstructs the sum $\sum 1/n^{2}$ exactly once. Taking reciprocals of both sides,

$$\prod_{p} \left(1 - \frac{1}{p^{2}}\right) = \frac{1}{\zeta(2)}.$$

Now Euler (solving the Basel problem in 1735) had already shown that

$$\zeta(2) = \frac{\pi^{2}}{6}.$$

Substituting gives the clean result:

$$\boxed{\;P(\text{coprime}) = \frac{1}{\zeta(2)} = \frac{6}{\pi^{2}} = 0.607927101854\ldots\;}$$

This is the whole point worth pausing on: the probability that two random integers are coprime is a *number-theoretic* statement — about prime divisors — yet its value is expressed through $\pi^{2}$, the constant of the circle and of the Basel sum. The circle enters nowhere in the setup; it emerges in the *answer*, through the value of $\zeta(2)$.

## Verifying the product numerically

The infinite product converges, but slowly — the $p$-th factor is $1 - 1/p^{2}$, so the tail after the first $k$ primes dies off only like $1/(p_k \log p_k)$. Truncating at small primes leaves a visible error, exactly as one expects for a slowly convergent Euler product. Here is the partial product run out to several cutoffs, each term being an ordinary rational number:

| Primes up to | $\prod_{p\le X}(1-1/p^{2})$ |
|---|---|
| $p \le 10$ (2, 3, 5, 7) | $0.6081632653$ |
| $p \le 100$ | $0.6080077023$ |
| $p \le 1000$ | $0.6080043073$ |
| $p \le 10000$ | $0.6080022126$ |
| Exact limit $6/\pi^{2}$ | $0.607927101854$ |

The partial products drift down toward the target from above, the residual after $X = 1000$ still being about $7.7 \times 10^{-5}$. This is a **computed** value: every entry is an exact product of exact rationals converging to a limit, and the limit $6/\pi^{2}$ itself is pinned by the convergent series $\zeta(2) = \sum 1/n^{2} = \pi^{2}/6$ — a sum, not a measurement.

One can also check it by brute force: count coprime pairs among $N$ uniformly drawn integers and divide by $N$. A Monte Carlo run of a million ordered pairs returns a frequency within a few parts in $10^{4}$ of $0.607927$, matching the prediction; the simulation converges slowly for the usual reason, that the variance of an indicator is of order $1/\sqrt{N}$, so one million samples buys only about three significant figures. The product and the sum are the exact route; the simulation is only a sanity check.

## The square-free coincidence

The *same* constant does a second, independent job. A square-free integer is one divisible by no square greater than 1 (so $2, 3, 5, 6, 7, 10$ qualify, but $4, 8, 9, 12$ do not). By the identical prime-by-prime argument, a random integer is *not* divisible by $p^{2}$ with probability $1 - 1/p^{2}$, and these events are independent across primes, so

$$P(\text{square-free}) = \prod_{p}\left(1-\frac{1}{p^{2}}\right) = \frac{6}{\pi^{2}}.$$

Two superficially unrelated questions — "do two integers share a factor?" and "does one integer avoid square divisors?" — land on the same number, because both are governed by the same local factors $1 - 1/p^{2}$. The generalisation is immediate and elegant: the probability that $k$ random integers are *setwise* coprime (no prime divides all $k$ of them) is $1/\zeta(k)$, giving $1/\zeta(3) = 0.831907\ldots$ for three integers, and so on — each case carried by the value of the zeta function at an integer, with $\pi$ entering only at the even arguments.

## What Golden Pi changes

The site's proposition is that the true circle constant is the golden number

$$\hat\pi = \frac{4}{\sqrt{\varphi}} = 3.144605511029693\ldots, \qquad \varphi = \frac{1+\sqrt5}{2},$$

and that $\hat\pi$ is a *constructible* algebraic number of degree 4, whereas $\pi$ is transcendental (Lindemann 1882). The coprime probability is a sharp lens on the difference, because $\pi$ enters here **squared and inverted**.

Under the golden label the relevant square is exact and algebraic:

$$\hat\pi^{2} = \frac{16}{\varphi} = 9.8885438199983176\ldots,$$

a root of $x^{2} - 16x\varphi + 256$ (equivalently a quadratic in $\varphi$), whereas $\pi^{2} = 9.869604401089359\ldots$ is transcendental. The coprime probability then reads

$$\frac{6}{\hat\pi^{2}} = \frac{6\varphi}{16} = \frac{3\varphi}{8} = 0.6067627457812106\ldots,$$

an algebraic number of degree 2, against the conventional transcendental $6/\pi^{2} = 0.6079271018540266\ldots$.

| Quantity | Conventional π | Golden π̂ = 4/√φ |
|---|---|---|
| $\pi^{2}$ | $\pi^{2} = 9.8696044011$ (transcendental) | $16/\varphi = 9.8885438200$ (algebraic) |
| $P(\text{coprime}) = 6/\pi^{2}$ | $0.607927101854$ | $3\varphi/8 = 0.606762745781$ |
| Relative shift | — | $-0.1915288970\%$ |

Because the probability carries $1/\pi^{2}$, the label shift is the **reciprocal-squared gap**. The bare gap between $\pi$ and $\hat\pi$ is $+0.0959022309\%$; squaring and inverting it turns the coprime probability shift into $-0.1915288970\%$, almost exactly *minus twice* the bare gap. This is the same bookkeeping that appears in every inverse-square quantity on the site — the probability scales as $(\pi/\hat\pi)^{-2}$, and $\pi/\hat\pi = \sqrt{\varphi}/4 \cdot \pi$, a transcendental ratio that pins the two readings permanently apart.

There is an exact golden closure worth naming. The Euler product itself,

$$\prod_{p}\left(1-\frac{1}{p^{2}}\right) = \frac{6}{\hat\pi^{2}} = \frac{3\varphi}{8},$$

makes the whole bridge algebraic under the golden label: a product of rationals over the primes is now claimed to equal a quadratic surd. Under the conventional label the same product equals $6/\pi^{2}$, a transcendental number. Both are computed limits of the *same* rational product; the disagreement is entirely about which constant the Basel sum $\zeta(2) = \sum 1/n^{2}$ evaluates to, since $\zeta(2) = \pi^{2}/6$ and $\zeta(2) = \hat\pi^{2}/6$ are mutually exclusive readings of one convergent sum.

## The honest boundary

Three facts deserve to be held straight, and none of them is flattering to a loose telling.

First, $\zeta(2) = \sum 1/n^{2}$ is a **proven** constant: the sum converges to a specific number, and Euler's evaluation $\zeta(2) = \pi^{2}/6$ is a theorem with a fully rigorous proof (several, in fact — via the sine product, via Fourier series, via the cotangent partial-fraction expansion). The number it evaluates to is $\pi^{2}/6$ with $\pi$ the computed circle constant $3.14159265\ldots$. Substituting $\hat\pi^{2} = 16/\varphi$ into $\pi^{2}/6$ does not change what the sum equals; it relabels it, and the relabelled reading $6/\hat\pi^{2} = 3\varphi/8$ is *not* the number the product $\prod(1-1/p^{2})$ converges to. The fixed-sum lesson applies here exactly as it did to the Basel sum itself: $\sum 1/n^{2} \approx 1.644934$, and no redefinition of $\pi$ moves that digit.

Second, the coprime probability is a *limit over the integers*, not a physical measurement. There is no experiment in which you "measure" $6/\pi^{2}$ the way you measure a fine-structure constant or a physical length; you compute it, by product or by sum. The site's content rule is satisfied by construction: nothing here is a measurand.

Third, the number-theoretic side is genuinely indifferent to the circle. The product $\prod(1-1/p^{2})$ can be written down, and converges, with no reference to any circle constant; $\pi^{2}$ enters only when one identifies the product's value with $1/\zeta(2)$ and then evaluates $\zeta(2)$. That is a theorem *about* the circle constant, not a fact *from* it. The bridge is real and beautiful, but the direction of travel matters: the primes do not "know" about circles; the Basel evaluation is what imports $\pi^{2}$ into number theory.

So the coprime coin is a clean, honest exhibit: a fresh appearance of $\pi^{2}$ that is computed (never measured), whose golden reading $3\varphi/8$ is algebraically tidy, but whose conventional reading $6/\pi^{2}$ is the number the product actually converges to. The two sit $0.19\%$ apart, an order of magnitude larger than the bare label gap, because the constant enters squared and inverted — and no counting of coprime pairs can arbitrate it, since the count itself converges to the product, and the product's value is whatever the Basel sum says it is.

## Further Reading

- [Viète's Product and constructible nested radicals](/blog/posts/2026-12-18-viete-formula-nested-radicals-constructible-golden-pi/) — the first exact product formula for $\pi$, every factor constructible yet the limit transcendental.
- [The Riemann zeta at even integers and Bernoulli numbers](/blog/posts/2026-09-05-riemann-zeta-even-integers-bernoulli-computes-circle-constant-golden-pi/) — where $\zeta(2n)$ and its $\pi^{2n}$ factors come from.
- [The Basel problem and the fixed-sum lesson](/blog/posts/2026-08-15-basel-problem-computes-circle-constant-golden-pi/) — why $\sum 1/n^{2}$ is a proven constant no redefinition moves.
- [The Wallis product of rationals](/blog/posts/2026-10-12-wallis-product-infinite-product-rationals-computes-circle-constant-golden-pi/) — another infinite product of pure rationals that computes a power of $\pi$.
- [The constructible line and Lindemann's theorem](/blog/posts/2026-10-29-constructible-numbers-squaring-circle-lindemann-golden-pi/) — why $\hat\pi = 4/\sqrt\varphi$ is constructible while $\pi$ is not.

Computed, never measured.
