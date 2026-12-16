# __Several Factors: One Coefficient Per Group, and No Mixing at One Loop__

----> <a href="../articles_physics_simplified/several-factors-one-coefficient-per-group-and-no-mixing-at-one-loop_simplified.html">Simplified version of this article</a>
<!-- link back to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** "Any non-Abelian gauge group" means a *simple* group, or a product with one coefficient per simple factor and no coefficient between two of them. This article states why, states the one exception — two Abelian factors can mix, by a kinetic term and not by a coefficient — and states what the corpus's position is, which is that it has one factor and needs none of this.

**Why the article exists.** The formula $b_0=\frac{11}{3}C_A-\frac43T_RN_f-\frac16T_Sn_s$ is stated for one group with one coupling. Every group with more than one factor has more than one coupling, and a reader who applies the formula to a product as though it were a simple group obtains one number where there are several. The Standard Model is the case that makes this concrete: three factors, three coefficients, and no fourth.

**The standing.** Standard theory. The article's only original content is the placement of the boundary: after it, "any non-Abelian gauge group" has been read precisely.

## The Structures a Product Admits

**What a product has.** For $G=G_{1}\times G_{2}\times\cdots$ with simple or Abelian factors, the gauge sector has

- one coupling $g_{i}$ per factor, and one $b_{0}^{(i)}$ per factor — there is no other option, because each factor's field strength is separately gauge invariant and must be normalised separately;
- matter multiplets in representations $(R_{1},R_{2},\dots)$, one representation per factor, each contributing its index to each factor's coefficient;
- if two factors are both Abelian, one extra parameter: a kinetic mixing $\varepsilon F_{1,\imath\jmath}F_{2,\imath\jmath}$, which is dimension four, gauge invariant, and therefore allowed.

**What it does not have, when the factors are simple.** No invariant tensor joining an index of $G_{1}$ to an index of $G_{2}$: the two factors rotate independently, so the only invariant tensors are $\delta_{ab}$ within a factor and $\delta_{a'b'}$ within the other. There is no $\delta_{ab'}$ and no $f_{ab'c}$ to build a mixed two-point function from.

**The consequence for the coefficients.** Three coefficients, no fourth, and no off-diagonal entries in the matrix of beta functions. The matrix is diagonal because gauge invariance removes the off-diagonal entries, not because the loop integrals happen to vanish — a distinction that matters below.

## Why Simple Factors Do Not Mix

**The two-point function across factors.** Consider $\Pi_{\imath\jmath,ab'}(q)$ with $a$ an adjoint index of $G_{1}$ and $b'$ an adjoint index of $G_{2}$. The only tensors available are $\delta_{ab'}$ and structures built from the two groups' invariant tensors with mixed indices; none exists, because an invariant tensor with one index in each factor would be a map between the two groups' adjoint spaces commuting with both actions, and Schur's lemma allows one only if the two representations are equivalent — which for distinct simple factors they are not.

**So the correlator vanishes identically.** Not perturbatively, not at one loop: the mixed two-point function is zero at every order, because the symmetry forbids the operator it would renormalise. This is stronger than the statement "the one-loop diagram happens to cancel", and it is enough for the one-loop result: $b_0^{(i)}$ can receive only the $i$-th factor's own self-coupling and the index of matter in that factor, so the one-loop matrix is diagonal. It is not enough for the matrix at every order, and the article's title is careful about the range: at two loops a vertex correction to $g_i$ can contain a $j$-boson loop whenever a field carries both charges, and the matrix then has off-diagonal entries. The Standard Model's two-loop coefficients are quoted as a non-diagonal matrix for exactly that reason.

**What would break it.** Two factors that are the same group — then indices can be contracted across the two — or a factor that is a subgroup of another, a breaking pattern rather than a product: there the contraction runs through the embedding. Neither is a product of distinct simple factors, and the corpus's phase — one simple $\mathrm{SU}(4)$ — is not one either.

**Matter charged under both, and why it does not mix them at one loop.** A complex scalar in $(\mathbf{2},\mathbf{3})$ of $\mathrm{SU}(2)\times\mathrm{SU}(3)$ contributes to *both* coefficients — the factor of two for a complex scalar included: $-\frac16\cdot2T(\mathbf{2})=-\frac16$ to $b_{0}^{(2)}$ and $-\frac16\cdot2T(\mathbf{3})=-\frac16$ to $b_{0}^{(3)}$. It does not create a mixed coefficient, because it renormalises the two field strengths separately. This is the sense in which matter "sees" both factors while the coefficients stay separate: the same loop contributes twice, once to each diagonal entry.

**The counting rule.** For each factor $i$, $b_{0}^{(i)}$ uses the index of the matter in that factor's representation and the multiplicity from everything else:

$$
b_{0}^{(i)}=\frac{11}{3}C_{A}^{(i)}-\frac{4}{3}\sum_{\text{Dirac }f}T_{R_{i}}(f)-\frac{1}{6}\sum_{\text{real scalars }s}T_{R_{i}}(s),
$$

with the sums running over all matter, whatever else it is charged under.

## The Abelian Factor, Which Is Not of This Form

**The coefficient.** For a $\mathrm{U}(1)$ with charges $Q_{f}$ and $Q_{s}$,

$$
b_{0}=-\frac{4}{3}\sum_{\text{Dirac}}Q_{f}^{2}-\frac{1}{3}\sum_{\text{complex scalars}}Q_{s}^{2}
=-\frac{4}{3}\sum_{\text{Dirac}}Q_{f}^{2}-\frac{1}{6}\sum_{\text{real}}Q_{s}^{2},
$$

with $C_A=0$: an Abelian factor has no self-coupling and therefore no antiscreening, which is why every $\mathrm{U}(1)$ in nature is non-asymptotically-free.

**The normalisation is not a convention here, and this is the difference.** Rescaling $g\to\lambda g$ rescales every charge by $1/\lambda$ and the coefficient by $1/\lambda^{2}$:

$$
b_{0}\to\frac{b_{0}}{\lambda^{2}},\qquad
\beta_{g}=-\frac{g^{3}}{16\pi^{2}}b_{0}\to-\frac{\lambda^{3}g^{3}}{16\pi^{2}}\frac{b_{0}}{\lambda^{2}}=\lambda\,\beta_{g},
$$

so the *physical* running is unchanged — $\beta_{g}$ scales with $g$ as it must — but the *number* $b_0$ is meaningless without its normalisation. For a simple group no such freedom exists, because Schur's lemma fixes the trace up to one overall scale that is itself absorbed into the coupling's definition. This is the sharpest difference between the two cases, and it is why a table of Standard Model coefficients always states its normalisation.

**Hypercharge, both ways.** With ordinary hypercharge, $\sum_{\text{Weyl}}Y^{2}=10$ over three generations and $\sum_{\text{real}}Y^{2}=1$ for the Higgs, so

$$
b_{0}^{(Y)}=-\frac{2}{3}\cdot10-\frac{1}{6}\cdot1=-\frac{41}{6}=-6.8333 .
$$

With the grand-unified normalisation $g_{1}=\sqrt{5/3}\,g_{Y}$ — so $\lambda=\sqrt{5/3}$ and $1/\lambda^{2}=\frac35$ — the coefficient is $b_{0}^{(1)}=\frac{3}{5}b_{0}^{(Y)}=-\frac{41}{10}=-4.1$. The two numbers are the same physics in two normalisations, and the ratio is exactly $\frac35$.

**The Standard Model's three.** In the corpus's convention, $\beta_{i}=-g_{i}^{3}b_{0}^{(i)}/16\pi^{2}$:

| factor | $b_{0}^{(i)}$ |
| --- | --- |
| $\mathrm{U}(1)_{Y}$, grand-unified | $-\frac{41}{10}=-4.1$ |
| $\mathrm{SU}(2)_{L}$ | $+\frac{19}{6}=3.1667$ |
| $\mathrm{SU}(3)_{c}$ | $+7$ |

Three factors, three numbers, no fourth. The signs are the Standard Model's story in one line: the strong and weak sectors are asymptotically free or nearly so, and the hypercharge sector is not.

## The One Exception: Kinetic Mixing Between Two Abelian Factors

**What it is.** With two $\mathrm{U}(1)$'s, the term $\varepsilon F_{1,\imath\jmath}F_{2,\imath\jmath}$ is gauge invariant and dimension four, so it is a legitimate parameter of the theory and is not forbidden by any symmetry. It can be generated at one loop by any field charged under both, with a coefficient $\propto g_{1}g_{2}\sum Q_{1}Q_{2}$, and once generated it must be kept.

**Why it is not a $b_0$.** Kinetic mixing renormalises the *off-diagonal* field-strength term; the beta functions remain the two diagonal coefficients. A theory with kinetic mixing has three parameters in its gauge kinetic sector — two normalisations and one mixing angle — and three is not the number of $b_0$'s, which is two. The mixing is therefore a separate object, and [the renormalization-group article](the-renormalization-group-in-biquaternionic-form.html)'s flow is a flow in a larger space than the two couplings alone.

**Why a non-Abelian product cannot do this.** $F_{a,\imath\jmath}F_{a',\imath\jmath}$ with $a$ in one factor and $a'$ in another is not invariant, since the two indices rotate independently: the only invariant contraction is within a factor, and that is the term whose coefficient is $b_0$. The one qualification is two *isomorphic* simple factors, where the two adjoints can be identified index by index and $\sum_{a}F_{a}F'_{a}$ is invariant — but that term is removable by a rotation of the two gauge fields, so it is a choice of basis rather than a new parameter, and the corpus has no such pair. The exception proper is therefore Abelian, and it is the precise sense in which "any non-Abelian gauge group" is a smaller class than "any gauge group".

**Does the corpus need this?** No. One simple factor: no second factor to mix with, no kinetic mixing, no matrix of coefficients. The article exists so that a reader coming from the Standard Model — where all three features are present — does not import them into a phase that has none.

## Where the Corpus Stands

**One factor, one coupling, one coefficient.** The phase's group is $\mathrm{SU}(4)$; the coefficient is $\frac{34}{3}$; there is no second factor, so there is no second coefficient and nothing to mix. The count of couplings in the phase is one, and [the Lagrangian article](the-lagrangian-and-the-primordial-model.html) states it as one coupling on fifteen generators.

**What changes below $M_{\mathrm{VR}}$.** The broken phase's group is not a product either, but it is a *different* group, and the coefficient changes with it: the running across the boundary is a matching, not a mixing. [The heavy-sector article](the-heavy-sector-below-its-threshold-decoupling-matching-and-the-one-loop.html) treats the matching; this article's point is that a change of group is not a product structure and must not be modelled as one.

**The general lesson.** The formula's scope sentence — "any non-Abelian gauge group" — has three clauses: one simple factor gives one coefficient; a product gives one per factor and none between at one loop; and an Abelian factor is not of this form at all, needing a normalisation to be stated and admitting a mixing that is not a coefficient.

## Checks

1. **The Standard Model's count.** Three factors, three one-loop coefficients: $\left(-\frac{41}{10},\frac{19}{6},7\right)$, the matrix diagonal at this order.
2. **The diagonal statement's reason.** No invariant tensor joins two distinct simple factors' adjoint indices; the mixed correlator vanishes identically rather than order by order, which is a statement about the two-point function and about one loop, not about the matrix at every order.
3. **The double-charged scalar.** A complex $(\mathbf{2},\mathbf{3})$: $-\frac16$ to each of the two coefficients — the factor of two for complexity included — and no third number.
4. **The normalisation.** $b_0\to b_0/\lambda^{2}$ under $g\to\lambda g$, with $\beta_{g}\to\lambda\beta_{g}$: the running invariant, the number not.
5. **Hypercharge.** $-\frac{41}{6}$ in ordinary normalisation, $-\frac{41}{10}$ in grand-unified, ratio $\frac35$.
6. **The Abelian exception.** Kinetic mixing is dimension four and gauge invariant for two $\mathrm{U}(1)$'s, forbidden for a simple factor's pair, and generated at one loop with coefficient $\propto\sum Q_{1}Q_{2}$.
7. **The corpus.** One factor: the article changes no number in it.

## Summary

A product of simple groups has one coefficient per factor and none between at one loop: gauge invariance forbids the mixed two-point function at every order, so nothing mixes the two field strengths, and the one-loop beta matrix is diagonal. Matter charged under several factors contributes its index to each diagonal entry and creates no off-diagonal one.

An Abelian factor is the exception in two ways: its coefficient depends on the charge normalisation and is meaningless without it, and two Abelian factors admit a kinetic mixing which is a parameter of the theory and not a coefficient. The corpus's phase has one simple factor, so all of this is boundary: it says what the formula's scope sentence excludes, and nothing in $\frac{34}{3}$ depends on it.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $b_{0}^{(i)}$ | the coefficient of the $i$-th factor |
| $T_{R_i}(f)$ | the index of matter $f$ in the $i$-th factor's representation |
| $\lambda$ | a rescaling of an Abelian coupling, $g\to\lambda g$ |
| $\varepsilon$ | the kinetic-mixing parameter of two Abelian factors |
| $\frac35$ | the ratio of grand-unified to ordinary hypercharge coefficients |

## Further Reading

- [The One-Loop Coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html). The formula whose scope this article fixes.
- [The Group Theory the Coefficient Needs](the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace.html). Where the indices come from.
- [Assembling the Coefficient](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html). The Standard Model's three rows in their place.
- [The Electroweak Symmetry Group and the Hypercharge Assignment](the-electroweak-symmetry-group-and-the-hypercharge-assignment.html). The $\frac35$ in its own context.
- [The Heavy Sector Below Its Threshold](the-heavy-sector-below-its-threshold-decoupling-matching-and-the-one-loop.html). A change of group, which is a matching and not a product.
