---
title: "Legislating Pi: The 1897 Indiana Bill, What Its Own Numbers Actually Imply, and Why Golden Pi Is Derived Rather Than Decreed"
date: 2027-01-01
description: "In 1897 the Indiana House passed a bill that implied pi = 3.2, and the Senate killed it days later. This article sets the bill's own claims against arithmetic: chord over arc 7/8, diagonal over side 10/7, three different circle areas, and why no choice of pi, including 4/sqrt(phi) = 3.1446055110, repairs them."
---

# Legislating Pi: The 1897 Indiana Bill, What Its Own Numbers Actually Imply, and Why Golden Pi Is Derived Rather Than Decreed

!!! note "AI-handled content"

    This site is generated and maintained by AI and may be prone to errors. Please verify any claim independently before relying on it.

In February 1897 the Indiana House of Representatives passed, 67 to 0, a bill that would have made a physician's arithmetic the state's official mathematics. The bill never uses the word π. It does not mention a ratio of circumference to diameter at all. What it does is assert a circle — diameter ten, circumference thirty-two — and then build a chain of "facts" out of that assertion, in the belief that the chain proves the circle. The Senate postponed it indefinitely eleven days later, after a Purdue mathematics professor who happened to be in the Capitol advised his colleagues that the thing was not sound.

The episode is usually told as a joke about how far a legislature will go. It is more useful than that, because the bill contains a small, complete audit trail, and the audit trail is the interesting part. Take its own numbers, ignore its rhetoric, and see what they actually imply. They imply three different areas for one circle. They imply a square diagonal of 10/7. They imply a chord-to-arc ratio of 7/8. And none of those errors is caused by the value of the circle constant: two are pure geometry (the diagonal is √2 times the side; the chord of 90° is 5√2), and the third is the area discrepancy, which appears only when the bill's own rules are set against one another. The one quantity that does depend on π — the chord-to-arc ratio — is the one the bill gets wrong by a different margin, and no relabeling fixes it. So the question "what would Golden Pi change here?" has a sharp answer: nothing, because the bill fails before the constant is ever consulted.

This article is that audit, with the legislative record kept separate from the arithmetic.

## What the bill actually says

The text is short — three sections — and it is quoted at length in the scholarly literature, most fully by W. E. Edington in a 1935 paper in the *Proceedings of the Indiana Academy of Science* (vol. 45, pp. 206–210), which reproduced the bill in full. The operative sentences, in the bill's own order, are these:

> It has been found that a circular area is to the square on a line equal to the quadrant of the circumference, as the area of an equilateral rectangle is to the square on one side. The diameter employed as the linear unit according to the present rule in computing the circle's area is entirely wrong, as it represents the circle's area one and one-fifth times the area of a square whose perimeter is equal to the circumference of the circle. This is because one fifth of the diameter fails to be represented four times in the circle's circumference.

> It is impossible to compute the area of a circle on the diameter as the linear unit without trespassing upon the area outside of the circle to the extent of including one-fifth more area than is contained within the circle's circumference, because the square of the diameter produces the side of a square which equals nine when the arc of ninety degrees equals eight. By taking the quadrant of the circle's circumference for the linear unit, we fulfill the requirements of both quadrature and rectification of the circle's circumference. Furthermore, it has revealed the ratio of the chord and arc of ninety degrees, which is as seven to eight, and also the ratio of the diagonal and one side of a square which is as ten to seven, disclosing the fourth important fact, that the ratio of the diameter and circumference is as five-fourths to four.

Read those paragraphs as a mathematician rather than as a historian, and three assumptions stand out immediately. First, that a circle can be assigned a diameter and a circumference independently, as two counts. Second, that the chord of a quadrant and the arc of a quadrant are commensurable in a fixed ratio, the way two sides of a square are. Third, that replacing the diameter by the quadrant of the circumference is a repair rather than a change of units. Each assumption is testable, and each fails.

The bill's own numbers are visible in its examples. Its diameter is 10. Its quadrant of the circumference is 8, so its circumference is 32. Its chord of ninety degrees is 7. Its square has side 7 and diagonal 10. From those it extracts "the ratio of the diameter and circumference is as five-fourths to four," which is just 10:32 reduced, and therefore π = 16/5 = 3.2. That is the only place the bill produces a value for the circle constant, and it produces it by definition: it wrote down a circumference and divided it by a diameter.

```text
diameter        d = 10
quadrant arc    8        (a quarter of the claimed circumference)
circumference   C = 4 x 8 = 32
chord, 90 deg           = 7
square side 7, diagonal = 10

implied constant   C/d = 32/10 = 16/5 = 3.2
```

The bill's preamble is equally revealing: it offers the result "as a contribution to education to be used only by the state of Indiana free of cost by paying any royalties whatever on the same." That is a licensing claim attached to a mathematical assertion, which is a category error, but it explains the politics. Goodwin was not asking to be published. He was asking to be adopted.

## The audit: what the bill's own numbers imply

Now the arithmetic. Take a circle of diameter 10, as the bill does. Compute the quantities the bill names, first under the conventional constant and then under Golden Pi, and compare with what the bill asserts.

| Quantity | Bill asserts | True value, conventional π | True value, Golden Pi 4/√φ | Bill's error vs conventional |
|---|---|---|---|---|
| Diameter | 10 | 10 | 10 | 0 |
| Circumference | 32 | 31.4159265359 | 31.4460551103 | +1.8592% |
| Quadrant of circumference | 8 | 7.8539816340 | 7.8615137776 | +1.8592% |
| Chord of 90° | 7 | 7.0710678119 | 7.0710678119 | −1.0051% |
| Chord / arc of 90° | 7/8 = 0.875 | 0.9003163162 | 0.8994537200 | −2.8119% |
| Diagonal / side of square | 10/7 = 1.428571 | 1.4142135624 | 1.4142135624 | +1.0153% |
| Area of circle | 64 or 76.8 or 81 | 78.5398163397 | 78.6151377757 | see below |

Three things jump out. The chord is a geometric length: for a circle of diameter 10 it is 5√2 = 7.0710678119, and it does not move when the constant changes, because the chord of a right angle depends only on the radius and the angle. The bill's 7 is 1.0051% too small. The diagonal of a square is even more independent: it is √2 times the side, full stop, so the bill's 10/7 is wrong by 1.0153% whether π is 3.14159, 3.14461, or 3.2. And the chord-to-arc ratio is the one quantity in the table that does depend on the constant, because the arc is a length along the curve: for a quarter circle it is 2√2/π = 0.9003163162 under the conventional constant and 2√2/π̂ = 0.8994537200 under Golden Pi. The bill's 7/8 = 0.875 is 2.8119% below the conventional value and 2.7187% below the Golden Pi value.

That last row matters for the article's central question. The bill's chord ratio is not a π-free fact that a different π would repair. It is a π-dependent ratio that the bill got wrong, and getting it wrong by 2.8% is roughly twenty-nine times the label gap of 0.0959%. A relabeling of π moves that ratio by 0.0959%, from 0.900316 to 0.899454. It cannot move it to 0.875.

The area row is the messiest, because the bill contains at least three incompatible area rules. The first, in Section 1, says the circle's area equals the square on the quadrant of the circumference: A = 8² = 64. The second, also in Section 1, says the diameter rule overstates the area by one-fifth relative to a square whose perimeter equals the circumference, so A = 1.2 × 64 = 76.8. The third, in Section 2, says "the square of the diameter produces the side of the square which equals nine when the arc of ninety degrees equals eight," which, read as an area of 81 with side 9, gives a third number. The true area of the circle with diameter 10 is 25π = 78.5398163397 under the conventional constant, or 25π̂ = 78.6151377757 under Golden Pi.

| Area rule in the bill | Value for d = 10 | vs 25π | vs 25π̂ |
|---|---|---|---|
| Square on the quadrant (A = 8²) | 64 | −18.5127% | −18.5907% |
| 1.2 × square on the quadrant | 76.8 | −2.2152% | −2.3089% |
| "Side ... equals nine" (A = 9²) | 81 | +3.1324% | +3.0336% |
| True area, conventional π | 78.5398163397 | — | −0.0959% |
| True area, Golden Pi | 78.6151377757 | +0.0959% | — |

The bill's own two area rules disagree by 12.8, which is 16.6667% of 76.8. It offers three areas, and only the middle one is within 2.3% of the truth. The quadrant rule is off by 18.5%, and the "nine" rule by 3.1%. A bill that cannot decide whether its circle has area 64, 76.8, or 81 has not squared the circle; it has described three different circles.

There is a cleaner way to see the structural error. Under the bill's own constant, π = 3.2, the area of a circle of diameter 10 is 25 × 3.2 = 80. The bill's quadrant rule gives 64, which is exactly 0.8 of 80. So the bill's area rule understates the area of its own circle by 20%, and the discrepancy is not rounding: it is the difference between squaring the quadrant (8²) and using πr² (3.2 × 25). The bill's first section asserts that the diameter rule is wrong by one-fifth, and then its quadrant rule produces precisely that one-fifth error in the opposite direction. The correction it proposes is the size of the mistake it claims to be fixing.

```text
bill's own circle:  d = 10, pi = 16/5
area by pi r^2:     25 x 16/5 = 80
area by quadrant:   (C/4)^2 = 8^2 = 64
ratio:              64/80 = 4/5 = 0.8     (the bill's own "one-fifth")
area by 1.2 rule:   1.2 x 64 = 76.8        (0.96 of 80)
area by 9^2:        81                     (1.0125 of 80)
true area, pi:      25 x pi = 78.5398163397
```

So the bill's numbers do not merely approximate the wrong constant; they fail to close on any constant at all. If you force the quadrant rule to be right, you get A = C²/16, and equating that to πr² gives π = 4, not 3.2. If you force the bill's π = 3.2 to be right, you get A = 80, not 64. The bill is caught between two equations that cannot both hold, and it never notices.

## Why the arguments fail

The bill's method is not a construction. Squaring the circle means, in the classical sense, constructing a square with the same area as a given circle using straightedge and compass. That was proved impossible for the ordinary plane by Lindemann in 1882, when he showed that π is transcendental, and the site has covered that result and the constructible-number argument elsewhere; the point here is only that the bill does not attempt a construction. It proposes numbers. A number, once asserted, cannot be tested by being asserted again.

The bill's specific move is to replace the diameter with the quadrant of the circumference as the linear unit. That is a change of unit, not a discovery. If you measure lengths in quarters of the circumference, then the radius is 2 units and the diameter is 4 units, and the area of the unit circle is π/4 in those units. The constant does not disappear; it is rescaled. Choosing a unit that makes a formula look simpler is legitimate, but it cannot change the value of the ratio C/d, which is invariant under unit change. The bill's claim that the diameter "fails to be represented four times in the circle's circumference" is a statement about its chosen numbers (32 is four times 8), not about the circle.

The chord relation is where the bill's geometry actually breaks. For a circle of radius r, the chord subtending a central angle θ has length 2r sin(θ/2), and the arc has length rθ. For θ = π/2 the ratio is

```text
chord / arc = 2r sin(pi/4) / (r pi/2) = (2r)(sqrt(2)/2) / (r pi/2)
            = sqrt(2) r / (r pi/2) = 2 sqrt(2) / pi
```

which is 0.9003163162 for π = 3.1415926536 and 0.8994537200 for π̂ = 3.1446055110. The bill's 7/8 = 0.875 would require 2√2/π = 7/8, i.e. π = 16√2/7 = 3.232488... That is yet another value, not 3.2. So the bill's two "facts" do not even imply its own conclusion: the chord ratio implies π ≈ 3.2325, while the diameter-to-circumference ratio implies 3.2. A 1% inconsistency between the bill's two central claims.

The diagonal relation has no constant in it at all. For a square of side s the diagonal is s√2, so 10/7 is a claim that √2 = 10/7 = 1.428571, and the true √2 = 1.4142135624. That error is 1.0153% and is entirely independent of π. It is the kind of error that comes from measuring a diagonal to the nearest integer on a drawing: 7 and 10 are round numbers a sketch would produce, and 10/7 is a ratio of rough measurements, not a rounding of √2 to any standard precision.

That is the honest diagnosis. The bill is not a rival theory of π. It is a set of rounded measurements from a sketch, promoted to exact truths by a legislative process that did not check them. The constant 3.2 is a symptom, not the disease.

## The legislative record: how 67 to 0 happened

The arithmetic is the stable part; the politics is the part that needs care, because the popular story is tidier than the record.

Goodwin was a physician from Posey County, Indiana, with no mathematical training that anyone has documented. He circulated his claims in 1894, and they appeared in the *American Mathematical Monthly* in its "Queries and Information" section, without peer review, under a disclaimer that they were published by request. The bill was introduced in the Indiana House on 18 January 1897 by Representative Taylor I. Record of Posey County, who, by several accounts, knew nothing about the bill's contents and introduced it at Goodwin's request. It was referred first to the Committee on Canals — the swamp-land committee, which is where the bill's practical ambitions, if any, were thought to lie — and then to the Committee on Education, which reported it favorably.

The bill passed the House on 6 February 1897 by 67 to 0, after a motion to suspend the rules. That detail matters: the normal cloture and reading procedures were set aside, so the vote was not a test of the bill's merits but a vote to consider it at all. It was sent to the Senate on 10 February. The Senate Committee on Temperance reported it favorably, which is one of the stranger facts in the episode and probably reflects the bill's ambiguity rather than any interest in temperance. On 12 February 1897 Senator Bozeman called the bill up; it was read a second time by title; Senator Hogate moved to amend; and the Senate then postponed it indefinitely. It was not defeated. Indefinite postponement kills a bill by inaction, and the bill remained technically alive in the sense that it never received a final vote.

Purdue professor Clarence A. Waldo was in the Capitol during the Senate proceedings and later described advising the senators, "properly coaching" them, so that the bill would not pass. His account is the standard source for the intervention, and it is worth quoting with care: Waldo said he had "properly coached" the senators, and that he believed the Indiana Academy of Science was the only body that might have opposed the bill effectively. The intervention was therefore personal and late, not institutional. The House had already voted 67 to 0.

The press turned on the bill quickly. The *Indianapolis News* of 13 February 1897 ran a headnote calling the Senate's behaviour "Fun-Making in the Senate," and the Chicago papers were mocking it within days. Goodwin died in 1902, five years after the bill, and the obituaries described his discovery as unreceived. The bill is often said to have "almost passed"; more precisely, it passed one chamber unanimously and died in the other by indefinite postponement, which is a different thing and a more interesting one.

| Date (1897) | Event |
|---|---|
| 18 January | Bill introduced in the House by Rep. Taylor I. Record at Goodwin's request |
| February | Referred to Committee on Canals, then Committee on Education; favorable reports |
| 6 February | Passed the House, 67–0, on a motion to suspend the rules |
| 10 February | Engrossed bill sent to the Senate |
| 11–12 February | Senate committee action; bill read a second time by title |
| 12 February | Indefinite postponement carried in the Senate; no final vote |

The lesson students usually take away is that legislatures cannot do mathematics. That is true but too easy. The more precise lesson is that a mathematical claim needs a check that is independent of the claim's source, and the 1897 bill had none: its author was not a mathematician, its issuer was not a committee of mathematicians, and its only referee was a newspaper. The 67–0 vote measured agreement with a bill's text, not agreement with a proposition.

## What Golden Pi changes, and what it does not

The site's position is that the circle constant is 4/√φ = 3.144605511029693…, not 3.141592653589793…. That claim is itself a computed claim: it is a value of a construction, checked by series and by geometry, and this site treats it as a hypothesis about which constant is the true one, not as a decree. So the Indiana bill is a useful test case for the difference between derivation and declaration.

Golden Pi changes the bill's arithmetic in exactly one place, and only slightly. The circumference of the bill's diameter-10 circle becomes 31.4460551103 instead of 31.4159265359, a shift of 0.0301285744, or 0.0959%. The quadrant becomes 7.8615137776 instead of 7.8539816340. The chord-to-arc ratio becomes 0.8994537200 instead of 0.9003163162. The true area becomes 78.6151377757 instead of 78.5398163397. Every one of those shifts is 0.0959%, and every one of them leaves the bill's assertions further away than before, because the bill's 7, 8, 32 and 64 were fixed integers.

What Golden Pi does not change is anything structural. The chord of 90° is still 5√2, still 7.0710678119. The diagonal of a square of side 7 is still 7√2, still 9.8994949366, so the bill's 10/7 is still off by 1.0153%. The quadrant rule still gives 64. The 1.2 rule still gives 76.8. The bill's three areas are still 64, 76.8 and 81, and the true area is still between 78.54 and 78.62. Relabeling the constant moves the target by 0.0959% and leaves the errors at 18.5%, 2.2% and 3.1%. The quadrant rule is off by 18.5%, about 193 times the label gap, and no choice of π, including the site's, repairs an error that large.

That is the honest comparison the site can make. The gap between the conventional constant and Golden Pi is 0.0959022309%. The bill's error is 1.8591635788% against the conventional constant, which is 19.386 times the label gap; measured against Golden Pi the circumference error is 1.7616%, or 18.370 times. Its chord error is 2.8119%, or 29.3 times the label gap. Its diagonal error is 1.0153%, or 10.6 times. So the bill's numbers are not a crude version of Golden Pi; they are a different kind of object, an approximation with a 1% to 18% error, and the site's constant is a value whose entire claim is that it is known to seventeen digits.

There is a deeper point too. The bill's Section 3 argues that the trisection of the angle, the duplication of the cube and the quadrature of the circle had "already been accepted as contributions to science by the *American Mathematical Monthly*." That is the same error in a different key: appealing to an authority for a result rather than producing a check. The Monthly had printed the claims in a queries column, without review, and the three problems are impossible in the straightedge-and-compass plane — trisection and duplication by Wantzel in 1837, quadrature by Lindemann in 1882. A citation is not a proof, and a newspaper is not a referee.

## What the episode still teaches

The Indiana bill is a good test of any claim about π, including this site's. It shows that a number can be attached to a circle by decree and still be wrong, and that the wrongness can be located without knowing the true constant: the chord of 90° is 5√2 by geometry alone, the diagonal of a square is s√2 by geometry alone, and the quarter-circle ratio is 2√2/π by geometry alone. You can find the bill's errors with a ruler, a square, and the definition of an arc, before you ever consult a table of π. That is what computation means here: not the measurement of a symbol, but the evaluation of a limit or a construction by steps that can be checked one at a time.

It also shows why the site's rule is "computed, never measured." No one measured the ratio of a circumference to a diameter in 1897 and got 3.2; Goodwin assigned it. The value 3.141592653589793… is the limit of series and integrals; 4/√φ = 3.144605511029693… is the value of a geometric construction; both are computed. A legislature can pass either one by vote, but a vote does not promote a number to a constant. The bill is a reminder that the authority of a mathematical claim comes from its check, not its passage, and that the check can be as simple as substituting the bill's own numbers into its own formulas and seeing that they do not agree.

The bill's most durable contribution is not a value of π. It is a cautionary example of what happens when a number is adopted before it is derived, and of how rarely that example is checked against the arithmetic. The Senate postponed it. The arithmetic would have postponed it sooner.

## Further Reading

- [The Constructible Numbers and the Squaring of the Circle: Lindemann, 1882, and Why the Classical Problem Is Closed](/blog/posts/2026-10-29-constructible-numbers-squaring-circle-lindemann-golden-pi/)
- [Archimedes and the Exhaustion Method: How the Polygon Limit Computes the Circle Constant, and What Golden Pi Changes](/blog/posts/2026-07-25-archimedes-golden-pi-exhaustion/)
- [The Quadratrix of Hippias: How a Classical Curve Rectifies the Circle, and What Golden Pi Changes](/blog/posts/2026-11-18-quadratrix-hippias-rectifies-circle-golden-pi/)
- [Hippocrates' Lunes: Why the First Curved Figure Was Squared With No Circle Constant Left Over, and What Golden Pi Changes](/blog/posts/2026-10-02-hippocrates-lunes-quadrature-computes-circle-constant-golden-pi/)
- [Al-Kashi and the Sexagesimal Polygon: How a 15th-Century Computation Set a Record, and What Golden Pi Changes](/blog/posts/2026-11-03-al-kashi-sexagesimal-polygon-cube-scaling-golden-pi/)
