# __The Background-Field Gauge: $11C_A/3$ in One Self-Energy and the $2C_A$ the Vertex Supplies__

----> <a href="../articles_physics_simplified/the-background-field-gauge-eleven-thirds-of-c-a-in-one-self-energy_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** In the background-field method the renormalisation constant of the coupling is the wavefunction constant of the background field and nothing else: $Z_{g}=Z_{A}^{-1/2}$. One self-energy therefore gives the whole coefficient, and it gives $\frac{11}{3}C_A$ directly, with no vertex constant, no $2C_A$ gap and no gauge-parameter dependence. This article states the identity, explains why it removes the gap that the ordinary quantisation has to fill with a vertex computation, and reconciles the two computations: the ordinary self-energy's $\frac53C_A$ plus $2C_A$ is the background field's $\frac{11}{3}C_A$.

**Why the article exists.** [The beta-function article](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html) states $b_0=2C_A-\pi$ and says the $2C_A$ is the vertex's and the field strength's share. [The gluon-and-ghost article](the-gluon-and-ghost-loops-the-transverse-projection-and-five-thirds-of-c-a.html) computes $\pi=-\frac53C_A$ and names the gap without closing it. [The NSVZ article](the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem.html) closes the *number* by a different route, and leaves the question this article answers: why should a self-energy be the coefficient in one quantisation and not in another, when the coefficient is a property of the theory and not of the quantisation?

**The standing.** Standard quantum field theory: the background-field method of DeWitt and 't Hooft, and its one-loop application to Yang–Mills. The article's contribution is to state the reconciliation explicitly, because the corpus publishes both computations and a reader is entitled to know why they differ by exactly $2C_A$.

## The Identity

**What the method does.** Split the gauge field into a background $B$ and a quantum fluctuation $A$, $A_{\imath}=B_{\imath}+a_{\imath}$, and fix the gauge of the *fluctuation* with a term $\frac{1}{2\xi}\left(D_{\imath}(B)a_{\imath}\right)^{2}$ that is covariant with respect to the background. The gauge-fixing term then breaks the quantum gauge symmetry but preserves the background one, and the consequence is that the effective action $\Gamma[B]$ is a gauge-invariant functional of $B$ alone.

**The consequence for the coupling.** Because $\Gamma[B]$ is invariant under $B\to B+\delta B$ with the background transformation, the coefficient of $\frac{1}{4}F_{\imath\jmath,a}(B)F_{a,\imath\jmath}(B)$ in $\Gamma$ is renormalised by a single constant, and the coupling that multiplies it is the same $g$ that multiplies the quantum vertices. Writing $B_{0}=Z_{B}^{1/2}B$ and $g_{0}=Z_{g}g$, background gauge invariance forces

$$
Z_{g}\,Z_{B}=\text{the constant that normalises}\ F^{2}\ \text{once},
\qquad\text{hence}\qquad Z_{g}=Z_{B}^{-1/2}.
$$

There is no separate vertex constant because the vertex is fixed by the same invariance: the Ward identity of the background field *is* the statement that the three-point function's renormalisation is the wavefunction's.

**Compare the ordinary quantisation.** There, $Z_{g}=Z_{1}Z_{3}^{-3/2}$ with $Z_{1}$ the triple-gluon vertex's constant and $Z_{3}$ the gluon's. Three constants, one relation to the ghost sector from the Slavnov–Taylor identity, and a $\beta$ function assembled from a combination. The background field trades the vertex constant for a gauge-fixing term that respects the symmetry — a better trade, and the reason the one-loop coefficient is a single number there.

## The Single Diagram, and the Number

**What the background self-energy contains.** The one-loop $BB$ two-point function has the same diagram topology as the ordinary one — a quantum-gluon loop with two $B$-$a$-$a$ vertices, an $a$-$a$-$B$-$B$ seagull, and a ghost loop with two $B$-$\bar{c}$-$c$ vertices — but the vertices are the background ones, and the sum is transverse with respect to $B$ and independent of $\xi$.

**The value.** For pure Yang–Mills,

$$
\Pi_{BB}\Big|_{\text{pole}}=\frac{11}{3}C_A\,\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon},
\qquad\text{hence}\qquad
Z_{B}=1-\frac{11}{3}C_A\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon},
\qquad
b_{0}=\frac{11}{3}C_A .
$$

The ghost's share of it is $\frac13C_A$ — the background ghost's vertex and projection differ from the ordinary ones, where [the gluon-and-ghost article](the-gluon-and-ghost-loops-the-transverse-projection-and-five-thirds-of-c-a.html) computes $-\frac16C_A$ — and the remaining $\frac{10}{3}C_A$ is the quantum-gluon loops' and the vertex's. As there, the split is bookkeeping while the total is not. The two numbers are the same $\frac{11}{3}$ that [the NSVZ article](the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem.html) derives from the exact supersymmetric beta function, obtained now by a second, independent route.

**No gauge parameter.** The $\xi$-dependence cancels between the quantum-gluon and ghost loops by the background Ward identity, which is why the background computation can be done in any gauge and why the result is manifestly the invariant object. In the ordinary quantisation the same cancellation happens but only in the combination $Z_{1}Z_{3}^{-3/2}$, after the vertex is included.

## The Reconciliation

**The two computations, side by side.** Ordinary quantisation: $Z_{3}=1-\pi a/\bar\epsilon$ with $\pi=-\frac53C_A$, and $Z_{g}=Z_{1}Z_{3}^{-3/2}$, giving $b_{0}=2C_{A}-\pi=\frac{11}{3}C_A$. Background field: $Z_{B}=1-\frac{11}{3}C_Aa/\bar\epsilon$ and $Z_{g}=Z_{B}^{-1/2}$, giving $b_{0}=\frac{11}{3}C_A$ directly.

**Where the $2C_A$ goes.** The difference between the two self-energies is $\frac{11}{3}-\frac53=2$ in units of $C_A$, and it is exactly the vertex plus the field-strength renormalisation that the ordinary quantisation must add and the background method absorbs: $Z_{1}Z_{3}^{-3/2}$ against $Z_{B}^{-1/2}$. In the ordinary quantisation the gluon's own two-point function is not gauge invariant — only the combination of the two-point and three-point functions is — so a self-energy cannot be the coefficient there. In the background field the two-point function of the *background* field is gauge invariant, so it is.

**Why this is not a paradox.** The coefficient $b_0$ is one number. The two computations are two routes to it, differing in where they put the vertex: one adds it explicitly and one builds it into the gauge-fixing. Neither is more fundamental, and the corpus uses the ordinary one for the algebra (because $\frac53$ is where the ghost's sign lives) and the background one for the interpretation (because $\frac{11}{3}$ is manifest).

**The check on both.** $\frac53+2=\frac{11}{3}$ ✓, and $\frac{11}{3}$ is also what NSVZ gives ✓. Three routes — ordinary quantisation with the vertex, background field, exact supersymmetry — and one number.

## What the Background Field Does Not Do

**It does not remove the need for the matter computation.** The background self-energy's matter loops are the ordinary vacuum polarization's, with the same $\frac43T_RN_f$ and $\frac16T_Sn_s$; the method changes the gauge sector's bookkeeping, not the matter's. [The fermion](the-fermion-loop-a-dirac-trace-one-parameter-integral-and-the-four-thirds.html) and [scalar](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html) articles stand unchanged.

**It does not give the two-loop coefficient**, which requires the background-field two-loop computation and is not attempted anywhere in the section.

**It does not make the algebra host the scheme.** The background field is a device inside dimensional regularisation; the algebra $\mathbb{B}$ still does not host the regulator, as [the one-loop coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html) says at its start.

## Checks

1. **The identity.** $Z_{g}=Z_{B}^{-1/2}$ from background gauge invariance, with no vertex constant ✓.
2. **The number.** $\frac{11}{3}C_A$ from one self-energy, against $\frac53C_A$ in the ordinary quantisation ✓.
3. **The gap.** $\frac{11}{3}-\frac53=2$ in units of $C_A$: the vertex and field-strength share ✓.
4. **The attribution.** $\frac{10}{3}+\frac13=\frac{11}{3}$ in the background scheme's bookkeeping ✓.
5. **The gauge parameter.** Cancels between the quantum-gluon and ghost loops by the background Ward identity ✓.
6. **The third route.** The same $\frac{11}{3}$ from NSVZ, independently ✓.
7. **The matter sector.** Unchanged: $\frac43T_RN_f$ and $\frac16T_Sn_s$ as computed ✓.

## Summary

In the background-field gauge $Z_{g}=Z_{B}^{-1/2}$, so one self-energy gives the whole coefficient: $\frac{11}{3}C_A$, gauge-parameter independent, with no vertex constant to compute. In the ordinary quantisation the same coefficient is $Z_{1}Z_{3}^{-3/2}$, and the self-energy alone gives $-\frac53C_A$; the difference is exactly $2C_A$, the vertex and field-strength share, and it is a bookkeeping difference and not a physical term.

That reconciliation is the section's answer to the question a careful reader will ask: the coefficient is one number, the two computations are two routes, and they differ by the vertex because in one of them the two-point function is gauge invariant and in the other it is not.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $B_{\imath}$, $a_{\imath}$ | background and quantum gauge fields |
| $Z_{B}$ | the background field's wavefunction constant |
| $Z_{g}=Z_{B}^{-1/2}$ | the identity that makes one diagram sufficient |
| $2C_A$ | the vertex-plus-field-strength gap between the two quantisations |

## Further Reading

- [The Gluon and Ghost Loops](the-gluon-and-ghost-loops-the-transverse-projection-and-five-thirds-of-c-a.html). The ordinary quantisation's $-\frac53C_A$.
- [The Gauge Coefficient from NSVZ](the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem.html). The third route to $\frac{11}{3}$.
- [The Beta Function as the Residue of a Counterterm](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html). $b_{0}=2C_{A}-\pi$, and where the gap comes from.
- [The Vacuum Polarization](the-vacuum-polarization-transversality-and-the-four-diagrams.html). Transversality and the four diagrams.
- [The One-Loop Coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html). The formula these five articles assemble.
