---
title: "Wallis's Product: How an Infinite Ratio of Integers Computes the Circle Constant"
date: 2026-12-29
description: "John Wallis's 1655 product writes π/2 as an infinite product of rational factors, each one constructible, converging monotonically from below — with the partial products, the 1/(4n) deficit law, and the reciprocal trap that turns the same factors into 4/π."
---

# Wallis's Product: How an Infinite Ratio of Integers Computes the Circle Constant

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

In 1655 John Wallis published *Arithmetica Infinitorum*, and with it a product that looks like a curiosity and behaves like a theorem. Written in the interleaved form Wallis usually prints it, it begins:

π/2 = 2/1 · 2/3 · 4/3 · 4/5 · 6/5 · 6/7 · 8/7 · …

Grouped in pairs, the same product is

π/2 = ∏_{k=1}^{∞} 4k² / ((2k−1)(2k+1))

Every grouped factor is a ratio of integers, and every one is greater than 1, decreasing toward 1: 4/3, 16/15, 36/35, 64/63, and so on. That is the first thing worth noticing, because it kills a common reading. The product does not converge by its terms shrinking toward zero; it converges by its factors creeping toward 1 while their product climbs to a fixed finite value. The terms are all greater than 1. The limit is smaller than the first one.

## Where it comes from

Wallis did not find the product by pattern-matching decimals. He was working with integrals of powers of sine over the first quarter of the circle, and the product falls out of the ratio between successive such integrals. Let

Iₙ = ∫₀^{π/2} sinⁿx dx

The integrand obeys a reduction that relates Iₙ to Iₙ₋₂, and the values are bounded above and below by expressions built from the same successive ratios. Wallis bracketed the ratio of one integral to the next between two quantities that both tend to the same limit, and when the bracket collapses, the product of those ratios is what remains. That is the whole derivation: a squeeze, not a guess. The identity is analytic — it follows from the integral, not from any measurement of a circle.

## The partial products

Taking the grouped factors one at a time gives a monotone sequence, and the first few values are easy to check by hand:

| n | Pₙ |
|---|---|
| 1 | 1.3333333333 |
| 10 | 1.5338519033 |
| 100 | 1.5668937453 |
| 1,000 | 1.5704038730 |
| 10,000 | 1.5707570593 |

The limit is π/2 = 1.5707963268. Every value in that table is below it, and the sequence rises toward it. That is the second thing worth noticing: the product never reaches its limit from above, so no partial product may be drawn or described as overshooting. At n = 10⁴ the fifth decimal is not yet settled, which is why a table that stops at ten thousand terms is a table of a good approximation, not of the constant.

## Why the factors are grouped

The interleaved form Wallis printed is not wrong, but it does not behave as nicely. Its partial products oscillate: after an even-numbered factor they sit on one side of the limit, after an odd-numbered factor on the other, and neither subsequence is monotone. The grouped form removes the alternation, because each pair is a single factor greater than 1, and the resulting sequence rises from below without exception. That is why the table above uses the grouped form: it is the form in which "every partial product is below the limit" is actually true, and it is the form in which the deficit law is clean.

The price of grouping is that the factors no longer look like the alternating fractions Wallis wrote. They are the same product, recombined: (2k/(2k−1)) · (2k/(2k+1)) = 4k²/((2k−1)(2k+1)). Nothing is lost by the recombination, and what is gained is a sequence whose behaviour can be described in one line.

## How many factors for how many decimals

Because the absolute shortfall is about π/(8n), the number of factors needed for a given number of decimals grows in inverse proportion to that target. For six decimal places the shortfall must fall below 5×10⁻⁷, which needs n above roughly 8×10⁵ — about eight hundred thousand factors. For four decimal places, n above roughly 8×10³ does it. The product is exact in the limit and practical only as an approximation, and the approximation is slow in a way that the first few rows of a table can hide: ten factors get you to about 1.53, ten thousand to about 1.570757, and the last few digits are a long climb.

That slowness is not a defect of the formula. It is what a product of factors each within a fraction of 1 of 1 looks like when there are infinitely many of them, and it is the same reason the Viète product needs many nested radicals to pin down a decimal: the information accumulates slowly, one factor at a time.

## Why every partial product is rational — and the limit is not

Each factor is a ratio of integers, so every partial product is rational. Rational numbers are constructible with straightedge and compass in a trivially small number of steps: a fraction is a ratio of two lengths, and both lengths are constructible. The constructible numbers form a field, closed under addition, subtraction, multiplication and division, so a finite product of them is constructible for the same reason a single one is — the product is just another element of the field. That is why every partial product here is constructible, and it is the same reason the Viète factors are.

The limit is not. π/2 is irrational and transcendental, so it lies outside every finite stage of the product. The structure is the same one the Viète product shows from the other direction: each factor of that product is constructible by straightedge and compass, and the limit is not constructible at all. In both cases the finite approximations live inside the field of constructible numbers and the limit does not. That is not a coincidence of the two formulas; it is what happens whenever an infinite product or infinite process is built from constructible pieces.

## The trap that prints 4/π

There is a way to write the same factors that produces the wrong constant, and it is worth stating because a snippet can do it without any error in the arithmetic.

If you invert the product, you get

∏_{k=1}^{∞} (4k²−1)/(4k²) = 2/π ≈ 0.6366197724

and if you then double that, you get 4/π ≈ 1.2732395447. So a snippet that returns approximately 1.2732 has not reordered the factors — it has inverted the product and doubled the result. The two are easy to confuse because the reciprocals are close in form: multiplying by (4k²−1)/(4k²) instead of (4k²)/(4k²−1) is one line of code, and it changes the answer from π/2 to 2/π, and doubling that gives 4/π.

This post therefore does not blame the order of the factors. Consuming them in the interleaved order as complete pairs multiplies out to exactly the grouped factor at every stage, so the interleaved and grouped forms are the same product and converge to the same limit. If a snippet prints ≈1.2732, the cause is a doubled reciprocal, and the fix is one line, not a rewrite of the explanation.

## How fast it closes

The approach is slow and it is predictable. Writing Pₙ for the partial product to n grouped factors, the shortfall is

π/2 − Pₙ ≈ π/(8n)

so the relative shortfall is about 1/(4n). That is an asymptotic statement, not an exact one, and the difference matters at small n. The two-term form

1/(4n) − 5/(32n²)

is much closer: at n = 10 the relative shortfall is 0.02351955, while 1/(4n) gives 0.025 and the two-term form gives 0.0234375. The simple form agrees to eight decimal places only from n ≈ 5,590; at n = 1,000 it agrees to four (0.0002498438 against 0.0002500000).

The table in the previous section is the practical answer. If the post prints a small-n shortfall, it should print the computed value, not the expansion; the expansion belongs in the prose as the large-n description.

## What this post does not claim

The product is an identity, not a measurement. Nothing here was measured, and nothing here establishes anything about a particular stone, a particular building, or a particular artefact. It says that a specific infinite product of rational numbers converges to π/2, and it says how fast. That is all.

Nor does it make the circle constant constructible. The finite partial products are constructible, the limit is not, and no rearrangement of the product changes that. If a reader comes away thinking the product is a construction, the post has failed at the first paragraph.

## Further Reading

- John Wallis, *Arithmetica Infinitorum* (Oxford, 1655).
- "Wallis product", *Wikipedia*, https://en.wikipedia.org/wiki/Wallis_product
- John Wallis, *MacTutor History of Mathematics Archive*, https://mathshistory.st-andrews.ac.uk/Biographies/Wallis/