# __The Feynman Rules of the Model__

----> <a href="../articles_physics_simplified/the-feynman-rules-of-the-model_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**What this article is.** The complete Feynman rules of the model in one table: three propagators, four vertices, four sign rules and three symmetry factors. Every line cites the article that owns it, and every rule is a consequence of the functional of 1.1 and the promotion of 2.3. The article is the tool a reader needs before §5's calculations, and it is the checklist a reader needs after them.

**Why the rules need an article.** Because the model's four vertices are not the Standard Model's, and a reader who applies the Standard Model's rules will get the scalar's seagull wrong, the fermion's closed-loop sign wrong, and the abelian absence of photon self-couplings wrong. The three errors are the three places this model differs, and the table marks all three.

**What is standard and what is not.** The propagators are standard. The fermion–fermion–photon vertex is standard. The scalar–scalar–photon vertex, the seagull, the four-scalar vertex and the absence of photon self-couplings are the model's, and they are the article's content.

**What the article does not do.** It does not derive the rules from the functional in full — 3.8 and 4.1 do — and it does not compute a diagram. It states the rules, derives the symmetry factors, and gives the procedure and its check.

**Standing.** The free theory of §3, the vertices of 4.1, and the promotion of 2.3.

## The Propagators

**The table.**

| line | rule |
|---|---|
| photon | $\dfrac{-i g_{\mu\nu}}{k^{2}+i0}+(\xi-1)\dfrac{i k_\mu k_\nu}{(k^{2}+i0)^{2}}$ |
| fermion | $\dfrac{i(\slashed p+m_{1/2}c)}{p^{2}-m_{1/2}^{2}c^{2}+i0}$ |
| scalar | $\dfrac{i}{k^{2}-4\pi^{2}\nu_0^{2}+i0}$ |

**Why the photon's has the gauge part.** Because the gauge is not fixed by the functional; the parameter $\xi$ labels the choice, and 3.8 proves it cancels. A calculation may set $\xi=1$ at the start, and the theorem guarantees the result is the same.

**Why the fermion's numerator is $\slashed p+m$ and not $\slashed p-m$.** The propagator is the inverse of $\slashed p-m$, and $(\slashed p-m)(\slashed p+m)=p^{2}-m^{2}$. The sign of the mass in the numerator is the inverse's, and it is the same sign that makes the pole at $p^{2}=m^{2}$.

## The Vertices

**The table.**

| vertex | rule | source |
|---|---|---|
| fermion–fermion–photon | $-iq\gamma^{\mu}$ | 4.1 |
| scalar–scalar–photon | $-iq(p+p')^{\mu}$ | 4.1, 4.6 |
| seagull, photon–photon–scalar–scalar | $+2iq^{2}g^{\mu\nu}$ | 4.1, 4.6 |
| four-scalar | $-i\varpi_{\mathrm{cpl}}$ (with symmetry factor) | 1.1 |

**Why the seagull's coefficient is $2iq^{2}$.** The expansion of the covariant derivative's square gives $(2\pi q/h)^{2}\tilde A^{2}\tilde\Xi^{2}$, and the $2$ is the binomial coefficient of the two cross terms. The factor is fixed by the gauge invariance of 4.6, and a different factor would make the tree amplitude non-invariant.

**Why the four-scalar vertex has no momentum dependence.** It comes from the quartic, which contains no derivative. Its rule is a constant, and its symmetry factor is the interesting part (below).

**Why there is no three-photon and no four-photon vertex.** The group is abelian: the field strength is $c\,\mathrm{Vect}((\tilde\nabla)^{\natural}\tilde A)$ and contains no $\tilde A^{3}$ or $\tilde A^{4}$ term. The absence is 1.1's abelian absence, and its consequence for diagrams is stated next.

## The Signs and the Symmetry Factors

**The four sign rules.**

*Closed fermion loop:* a factor $(-1)$, from the anticommutation needed to close the loop.

*Closed scalar loop:* a factor $(+1)$, because the scalar's fields commute.

*Fermion loop with a trace:* the $-1$ and the trace's $-4$ multiply to $+4$, which is why the fermion and scalar loops *add* in 5.1 rather than cancel.

*Fermion exchange:* a relative minus between diagrams differing by the exchange of two identical fermions, which is the Pauli principle at the level of amplitudes.

**The three symmetry factors.**

*The scalar bubble:* $\tfrac12$, because the two propagators in the loop are identical and exchanging them gives the same diagram.

*The fermion bubble:* $1$, because the two propagators are distinguished by their spinor indices and the exchange is not a symmetry.

*The four-scalar vertex:* the factor is $4!$ divided by the number of ways the external legs attach, which for four distinct legs is $1$ and for two pairs is $\tfrac12$. The rule is stated as "divide by the automorphism group of the diagram", which is the general and correct form.

**Why the symmetry factors are not optional.** A bubble without its $\tfrac12$ is wrong by a factor of two, and the error propagates into 5.1's coefficient and 6.2's beta function. The factors are the diagram's automorphisms, and counting them is part of the calculation.

## The Abelian Absence and Its Consequence

**The absence.** No three-photon and no four-photon vertices. Every photon in a diagram is attached to a matter line or to a seagull, and no photon couples to a photon.

**The consequence.** Every diagram has at most **one closed matter loop**. A two-loop diagram would need either a photon self-coupling (absent) or a second matter loop attached by a photon (which would need a photon–photon–matter coupling, also absent). So the model's loop expansion is a single-loop expansion in the matter sector, and the two-loop corrections are the diagrams with one loop and one extra exchange.

**Why the consequence is a simplification.** QCD's richness is largely the three-gluon vertex's. Its absence here means the model's loop structure is much simpler, and the simplification is the abelian move's consequence and not an approximation.

**What the consequence does not forbid.** It does not forbid multi-loop diagrams; it forbids multi-loop diagrams with more than one closed matter loop. A diagram with one matter loop and two photon exchanges is allowed, and it is a two-loop diagram.

## The Procedure

**The steps.**

1. Draw the diagrams at the desired order in $q$ and $\varpi_{\mathrm{cpl}}$.
2. Assign a propagator to each internal line and a vertex rule to each vertex.
3. Impose momentum conservation at each vertex.
4. Integrate over each undetermined loop momentum.
5. Apply the sign rules and the symmetry factors.
6. Multiply by the external-leg spinors or polarisations and strip them to get $\mathcal{M}$.

**Why the order is a double expansion.** The model has two couplings, $q$ and $\varpi_{\mathrm{cpl}}$, and a diagram's order is a pair. §5's calculations are order $q^{2}$; §6's are order $q^{4}$; the four-scalar diagrams are order $\varpi_{\mathrm{cpl}}^{2}$ and are not computed in this category because they do not affect the charge's running at one loop.

**What the procedure does not fix.** The renormalisation scheme. The rules give the bare amplitudes; 6.1's counterterms subtract the divergences, and the scheme is the choice of what to subtract. The rules and the scheme are separate, and 6.1 is where the separation is stated.

## The Check

**The tree-level check.** Apply the rules to Compton scattering (4.3) and to Møller scattering (4.4), and compare with the corpus's articles. The rules must reproduce both, and the check is that the scalar's seagull and the fermion's $-1$ do not appear in those processes — they have one photon and no closed loop — so the check tests the propagators and the fermion vertex only.

**The one-loop check.** Apply the rules to vacuum polarisation (5.1) and compare with the coefficient $-\tfrac53$. The check tests the signs, the symmetry factors and the seagull's role in the scalar's contribution, and it is the first place all four sign rules are used at once.

**What a failed check would mean.** A wrong sign in the fermion loop would give $+\tfrac43-\tfrac13$ instead of $-\tfrac43-\tfrac13$, and the coefficient would be wrong by a factor of two at the fermion's term. The check's sensitivity is the reason 5.1 is written out in full.

## Worked Example: the Electron's Compton Scattering

**The diagrams.** Two, the $s$- and $u$-channel, each with two fermion propagators and two vertices. The rules give the amplitude directly, and 4.3's article is the calculation.

**The spin sum.** The amplitude's square is summed over the final and averaged over the initial spins, and the sum uses the completeness relation $\sum u\bar u=\slashed p+m$. The relation is the propagator's numerator's origin, and the two are the same object.

**The cross section.** The Klein–Nishina formula follows, and its low-energy limit is the Thomson cross section. The limit is the check that the rules reproduce the classical result.

**The rule that does not appear.** No seagull, because the fermion's kinetic term is first order. The absence is the article's contrast with the scalar's Compton scattering, and 4.6 is where the seagull appears.

**The trace's role.** The spin sum's trace produces the $\cos\theta$ dependence, and the trace's four-dimensionality is the reason the cross section has the form it does. The trace is the Dirac algebra's, and the rules' fermion line is its carrier.

**The check's value.** Reproducing the Klein–Nishina formula from the rules is the check that the propagators, the vertex and the spin sum are mutually consistent. A sign error in any of the three would break the formula, and the formula's agreement is the rules' validation.

## Worked Example: Vacuum Polarisation's Signs

**The rules' use.** Two vertices, two propagators, one loop, one symmetry factor of one. The trace's $-4$, the loop's $-1$, and the vertices' $(-iq)^{2}=-q^{2}$ give the overall sign, and the sign is the article's subject.

**The scalar's comparison.** The same diagram with the scalar's vertex and one symmetry factor of $\tfrac12$ gives $-\tfrac13$, and the comparison is the sign product's.

**The seagull's absence in the fermion's case.** The fermion's loop is transverse without a contact term, and the scalar's is not. The rules' difference is the vertices' momentum dependence, and the difference's consequence is 5.4's.

**The renormalisation's entry.** The rules give the bare amplitude; the counterterm's rule is the $-i\delta Z_A(k^{2}g^{\mu\nu}-k^{\mu}k^{\nu})$ insertion, and its coefficient is 6.1's. The rules and the counterterms are separate tables, and the article's procedure is the first table only.

**The check's value.** The $\tfrac53$ from the rules must equal 6.2's coefficient's source, and the equality is the two articles' consistency. A reader who computes the rules' result and 6.2's coefficient and finds them inconsistent has made an error in one of them, and the article's cross-reference is the diagnosis.

**The rules' completeness.** Three propagators, four vertices, four signs, three symmetry factors. Every diagram in §5 uses a subset, and no diagram uses a rule outside the table. The completeness is the article's claim.

## Why There Is No Two-Loop Diagram

**The counting.** A two-loop diagram needs two closed loops. Each closed loop needs a photon to close it, and the photon's only self-coupling would be a three-photon vertex — which the abelian group forbids.

**The consequence.** A diagram can have one matter loop and any number of tree-level exchanges, or one loop inside another through a matter line. It cannot have two photon loops sharing a photon line.

**The example.** The two-loop vacuum polarisation is a fermion loop with a photon exchange inside it. It has one closed matter loop and no closed photon loop, and its divergence is captured by the same counterterms.

**Why the display differs.** QCD's three-gluon vertex closes photon-like loops, which is why its diagram count explodes and its colour factors are needed. The model's abelian absence keeps the counting linear.

**The practical effect.** The model's two-loop calculations are one-loop calculations with a dressed propagator. That is why the category can go as far as it does with only one-loop results.

**The check.** The degree-of-divergence counting must confirm the absence, and it does: a closed photon loop would need a vertex with three photons, and there is none.

## Summary

Three propagators, four vertices, four signs, three symmetry factors, one abelian absence. The rules are the functional's expansion plus the promotion's normalisation, and every rule is a consequence of one of them. The procedure is six steps, the order is a double expansion, and the check is vacuum polarisation at one loop.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal{M}$ | the invariant amplitude |
| $g_{\mu\nu}$ | the metric |
| $\xi$ | the gauge parameter |
| $\varpi_{\mathrm{cpl}}$ | the quartic coupling |
| $(-1)$ | the closed-fermion-loop sign |
| $\tfrac12$ | the scalar-bubble symmetry factor |

## Further Reading

- *One Charge, Two Matter Carriers: The Vertex and Why It Is Universal*, the vertices' derivation.
- *The Propagator Table and the Gauge Parameter*, the propagators' derivation.
- *Vacuum Polarisation for One Abelian Charge*, the check.
- *Scalar Electrodynamics at Tree Level: The Seagull and the Charge Sign*, the seagull in use.
