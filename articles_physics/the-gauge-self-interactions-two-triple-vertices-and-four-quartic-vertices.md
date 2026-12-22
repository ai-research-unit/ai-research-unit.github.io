# __The Gauge Self-Interactions: Two Triple Vertices and Four Quartic Vertices Inside Four Field Strengths__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-gauge-self-interactions-two-triple-vertices-and-four-quartic-vertices_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The four field strengths contain six interaction structures in the electroweak sector — two triple vertices and four quartic — and the gluon field strength contains the colour analogues of two of them. No new constant appears. Every coefficient is a product of couplings that the quadratic pieces already carry.

**The answer.**

$$
\boxed{\;\{3g,4g\}\subset-\tfrac14GG,\qquad\{\gamma WW,ZWW,W^4,WWAA,WWZZ,WWAZ\}\subset-\tfrac12W_{+}W_{-}\;}
$$

Why eight and not six. A count that begins at the electroweak sector finds six: two triple and four quartic. The gluon piece contributes two more, the three-gluon and four-gluon vertices, and they are the colour analogues of the first two. The census of [The Census Rule](the-census-rule-dimension-four-residual-invariance-and-one-canonical-term-per-field.html) separates the six electroweak structures, which is why the piece count is forty-seven, the family count four and the vertex count fifty-three.

**The standing.** All eight are standard, and the corpus's own derivations are [The Lagrangian and Quantum Chromodynamics](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html) for the gluon pair and [The Lagrangian and the W and Z Bosons](the-lagrangian-and-the-w-and-z-bosons.html) for the electroweak six. What this article adds is the statement that the eight are one family, with one tensor structure for the triples and one for the quartics, and that no coefficient is free.

**The block.** These structures are the gauge self-interactions inside $\mathcal L_1$: they are vertices within the four curvatures, not rows of their own, in [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html).

## The Gluon Pair

**Three gluons, one constant.**

$$
\Gamma_{abc,\imath\jmath\rho}(k_1,k_2,k_3)=-\,g_s f_{abc}\bigl[\delta_{\imath\jmath}(k_1-k_2)_\rho+(g^{-1})_{\jmath\rho}(k_2-k_3)_{\imath}+(g^{-1})_{\rho\imath}(k_3-k_1)_{\jmath}\bigr],
$$

with all momenta incoming. The colour factor is the structure constant and nothing else; the Lorentz structure is antisymmetric under the exchange of two legs, as the colour factor is.

**Four gluons.**

$$
\Gamma_{abcd,\imath\jmath\rho\sigma}=-\,i\,g_s^2\bigl[f_{abe}f_{cde}((g^{-1})_{\imath\rho}(g^{-1})_{\jmath\sigma}-(g^{-1})_{\imath\sigma}(g^{-1})_{\jmath\rho})+\text{two permutations}\bigr].
$$

The two coefficients are one number squared and one number. The four-gluon vertex is the square of the three-gluon vertex's colour factor, because both come from the same commutator term. A theory with a three-gluon vertex of strength $\kappa g_s$ would have a four-gluon vertex of strength $\kappa^2g_s^2$, and the equality is the statement that the curvature is the commutator of one covariant derivative and not an independent object.

## The Electroweak Triples

The photon and the $Z$, each with the charged pair.

$$
\Gamma_{\gamma WW,\imath\jmath\rho}=i\hat e \bigl[\delta_{\imath\jmath}(k_1-k_2)_\rho+(g^{-1})_{\jmath\rho}(k_2-k_3)_{\imath}+(g^{-1})_{\rho\imath}(k_3-k_1)_{\jmath}\bigr],
$$

and the $Z$ rule is the same with $\hat e$ replaced by $\hat g\cos\theta_W$.

One tensor structure, two coefficients, and one ratio.

$$
\frac{g_{ZWW}}{g_{\gamma WW}}=\frac{\hat g\cos\theta_W}{\hat e}=\frac{\cos\theta_W}{\sin\theta_W}=\cot\theta_W .
$$

Why there is no three-$W$ vertex. Charge conservation. Three $W$ fields carry charges $\pm1$ and cannot sum to zero unless one is neutral, and the neutral member of the triplet is $W_{3}$, whose couplings are the $\gamma$ and $Z$ rules above. The absence is not an accident of the normalisation; it is the $U(1)_{\mathrm{em}}$ selection rule.

## The Electroweak Quartics

Four structures, one tensor bracket, four coefficients.

$$
\Gamma_{4V,\imath\jmath\rho\sigma}=-\,i\,c_{4V}\bigl[2\delta_{\imath\jmath}g_{\rho\sigma}-(g^{-1})_{\imath\rho}(g^{-1})_{\jmath\sigma}-(g^{-1})_{\imath\sigma}(g^{-1})_{\jmath\rho}\bigr],
$$

with $c_{4V}$ one of the four entries of the table and the indices $\imath\jmath$ on one $W$ pair and $\rho\sigma$ on the other.

| Structure | $c_{4V}$ | Written with $e$ and $\theta_W$ |
|---|---|---|
| $W_{+}W_{-}W_{+}W_{-}$ | $\hat g^2$ | $\hat e^2/\sin^4\theta_W$ is not the useful form; the coefficient is $\hat g^2$ |
| $W_{+}W_{-}AA$ | $\hat e^2$ | $\hat g^2\sin^2\theta_W$ |
| $W_{+}W_{-}ZZ$ | $\hat g^2\cos^2\theta_W$ | $\hat e^2\cot^2\theta_W$ |
| $W_{+}W_{-}AZ$ | $\hat e\hat g\cos\theta_W$ | $\hat e^2\cot\theta_W$ |

The four coefficients are one product. Each is the product of the two couplings that the corresponding pair of legs carries: the charged pair carries $g$ twice, through its two $W_{3}$ couplings, and the neutral pair carries whichever of $\hat e$ and $\hat g\cos\theta_W$ its two legs have. The $W_{+}W_{-}AZ$ entry is the cross term and carries one of each.

**The ratio test.** The four coefficients satisfy $c_{WWAA}c_{WWZZ}=c_{WWWZ}^2$, because the middle entry is a geometric mean. That identity is a one-line check that the four come from one square and not from four independent parameters.

## Four Families and Eight Monomials

The two counts, and which one the census uses. The eight monomials of this article group by tensor structure: one triple-gluon monomial, one quartic-gluon monomial, two triple electroweak monomials sharing one structure, and four quartic electroweak monomials sharing one structure. That is four families, and it is the six electroweak structures that the census adds to the piece count, giving $47+6=53$. The finer count that separates all eight monomials, gluon pair included, gives $47+8=55$ on the invariant rows, and it is the count used below whenever a single coefficient is being discussed.

Why the family is the useful unit. A family is the object that one gauge invariance constrains: the two triple electroweak couplings are tied by the same rotation angle, and the four quartic ones by the same two couplings. Counting families counts constraints, and counting monomials counts measurement channels.

## Why No New Constant

Gauge invariance is the reason, and it is a counting statement. The eight coefficients are functions of three numbers: $g_s$ for the gluon pair, and $e$ and $\theta_W$ for the six electroweak structures. A theory with independent triple and quartic couplings would fail the Ward identities that the gauge invariance of the four kinetic pieces enforces.

The precise form of the constraint. If the triple coupling is written $\kappa\,\hat g\cos\theta_W$ and the quartic $\hat g^2\cos^2\theta_W$, then $\kappa\ne1$ is a theory in which the curvature is not the commutator of the covariant derivative that couples to the fermions. The deviation is measurable — it changes the $W$ pair production cross section — and the measurement is a measurement of $\kappa=1$ and not of a new parameter.

What the corpus's framework adds. Nothing. The eight coefficients are imported with the rest, and the algebra's role is exhausted at the $\mathrm{U}(2)$ ceiling of [The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$](the-compact-subalgebra-of-the-biquaternions-is-u2.html). The one structural statement the corpus makes is that the gluon pair has no algebra element to live in, and its colour factor is therefore written with indices external to $\mathbb{B}$.

## What the Structures Cost

One row of the list, eight vertices. The pieces do not change: the four kinetic pieces are four rows of the forty-seven. The vertex count does change, which is why the census prints both numbers and states which rule produces which.

| Count | Value | What it counts |
|---|---|---|
| pieces | $4$ | the four squared curvatures |
| structures inside them | $8$ | the eight of this article |
| vertices of the list | $53=47+6$ | pieces plus the six electroweak structures |

The eight are not eight parameters. They are eight functions of three. A reader who counts vertices and calls them parameters will overcount the theory by five, and the parameter count of [The Coefficients the List Carries](the-coefficients-the-list-carries-eighteen-constants-and-the-one-that-multiplies-no-piece.html) is the correction.

## Checks

1. The count. Two gluon structures plus six electroweak structures is eight, and they group into four families: one triple-gluon, one quartic-gluon, one triple electroweak with two members and one quartic electroweak with four.
2. The tensor structures. One for the triples (three terms, each with one momentum difference) and one for the quartics (three terms, each a product of two metrics).
3. The ratio of triples. $\hat g\cos\theta_W/e=\cot\theta_W$.
4. The geometric-mean identity. $c_{WWAA}c_{WWZZ}=\hat e^2\hat g^2\cos^2\theta_W=(\hat e\hat g\cos\theta_W)^2=c_{WWWZ}^2$.
5. The no-three-$W$ rule. Charge conservation on three charged fields.
6. The colour factor. $f_{abc}$ for the triple and $f_{abe}f_{cde}$ for the quartic, so the second is the square of the first in the same sense that the electroweak quartic is the square of the electroweak triple.
7. The vertex total. $47+6=53$, and the finer monomial total over all eight structures is $47+8=55$.
8. The parameter total. Three couplings for the eight structures, and no nineteenth.
9. The corpus's ceiling. No element of $\mathbb{B}$ carries three colour lines, so the gluon pair is written with external indices and the electroweak six are not.
10. The measurement statement. $\kappa=1$ is a prediction of the four kinetic pieces and not a parameter of the list.

## Summary

The four kinetic pieces contain eight interaction structures. The gluon piece contains the three-gluon and four-gluon vertices, with coefficients $g_s$ and $g_s^2$. The electroweak pieces contain the $\gamma W_{+}W_{-}$ and $ZW_{+}W_{-}$ triples, with $\hat e$ and $\hat g\cos\theta_W$, and the four quartics $W^4$, $WWAA$, $WWZZ$ and $WWAZ$, with $\hat g^2$, $\hat e^2$, $\hat g^2\cos^2\theta_W$ and $\hat e\hat g\cos\theta_W$.

The eight are one family. The triples share a tensor structure and differ only in the coupling of the neutral leg; the quartics share a tensor structure and differ only in the product of the couplings of the two pairs. The four quartic coefficients satisfy a geometric-mean identity, which is the algebraic trace of their common origin in one square.

No coefficient is free. The eight are functions of $g_s$, $e$ and $\theta_W$, and a deviation in any of them is a deviation from the statement that the curvature is the commutator of the covariant derivative. There is no three-$W$ vertex, by charge conservation.

The eight structures do not add rows to the list. They group into four families, one per tensor structure with its couplings, and the four families are what the census adds, which is why the vertex count is fifty-three and the piece count is forty-nine.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $f_{abc}$, $\varepsilon_{abc}$ | Structure constants |
| $g_s$, $e$, $g$, $\theta_W$ | Couplings and mixing angle |
| $\Gamma_{\gamma WW}$, $\Gamma_{ZWW}$ | Triple gauge vertices |
| $c_{4V}$ | The quartic coefficient, one of $\hat g^2$, $\hat e^2$, $\hat g^2\cos^2\theta_W$, $\hat e\hat g\cos\theta_W$ |
| $55$ | The monomial count, $47+8$ |
| $\kappa$ | A deviation of the triple coupling from one, excluded |

## Further Reading

- [The Lagrangian and Quantum Chromodynamics: The Triplet, the Octet and the Feynman Rules](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html). The gluon pair, derived.
- [The Lagrangian and the W and Z Bosons](the-lagrangian-and-the-w-and-z-bosons.html). The electroweak triple and quartic, derived.
- [The Four Field Strengths](the-four-field-strengths-one-kinetic-piece-per-gauge-field.html). The pieces these structures live in.
- [The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$: No $\mathfrak{su}(3)$ Among the Operators](the-compact-subalgebra-of-the-biquaternions-is-u2.html). Why the colour factor is written externally.
- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html). The counts, with the rule that produces each.
