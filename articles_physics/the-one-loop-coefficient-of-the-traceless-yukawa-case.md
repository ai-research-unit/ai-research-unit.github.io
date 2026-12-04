# __The One-Loop Coefficient of the Traceless-Yukawa Case__

----> <a href="../articles_physics_simplified/the-one-loop-coefficient-of-the-traceless-yukawa-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The gauge coupling's one-loop coefficient counts the content. The case deletes a row and keeps every field. What is $b_{0}$ here, and where does the surviving Yukawa enter?

**The answer.**

$$
\boxed{\;b_{0}=\frac{34}{3},\ \text{the parent's, unchanged: }\frac{11}{3}C_{A}-\frac43T_{R}N_{f}-\frac16T_{S}n_{s}=\frac{44}{3}-\frac83-\frac23 .\ \text{The Yukawa enters at two loops, and there the case has one structure.}\;}
$$

**Why it cannot move.** $b_{0}$ is computed from the multiplets' representations: the adjoint's Casimir, the fermions' Dynkin index and number, the scalars' index and weight. The case deletes a *row*, and a row is not a representation. Every field stays, every representation stays, so every term of $b_{0}$ stays.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$, one loop, in the parent's scheme. The derivation is the parent's.

**Position.** The coefficient stage of *Biquaternion Universe Primordial Model Traceless-Yukawa*. A carry, and its content is a non-change with one two-loop remark.

## The Three Terms, Printed Once

$$
b_{0}=\frac{11}{3}C_{A}-\frac{4}{3}T_{R}N_{f}-\frac{1}{6}T_{S}n_{s}
=\frac{11}{3}\cdot4-\frac{4}{3}\cdot\frac12\cdot4-\frac16\cdot4
=\frac{44}{3}-\frac{8}{3}-\frac{2}{3}=\frac{34}{3}=11.3\overline{3}.
$$

**The connection's term.** $+\tfrac{44}{3}$: antiscreening, with $C_{A}=4$ for the adjoint of $\mathrm{SU}(4)$. This is the term that makes the coupling fall.

**The fermions' term.** $-\tfrac{8}{3}$: screening, with $T_{R}=\tfrac12$ for the fundamental and $N_{f}=4$ Dirac fields from the eight Weyl fields. The factor four is the helicity doubling, and it is why the count is four and not eight.

**The scalar's term.** $-\tfrac23$: screening, with $T_{S}=4$ and the real-scalar weight $\tfrac16$, the scalar being one Hermitian matrix. This is the term a reader most often gets wrong, and it is printed here in full because the case's whole coefficient is the parent's and the reader should see what "the parent's" means.

**The sum.** $34/3$. It is scheme-independent at one loop, and it is positive, so the coupling is asymptotically free.

## Why the Deletion Cannot Move It

**The argument from representations.** Each term is a function of a representation's data and of the number of fields in it. The case changes neither. A Yukawa coefficient is not a representation label; it is a number multiplying a singlet contraction.

**The argument from the diagram.** The vacuum polarization's three contributions are the gauge loop, the fermion loop and the scalar loop. Each exists in the case, with the same fields in the same representations, so each contributes the same number.

**The argument from the counterterm.** The gauge field's wave-function renormalization is fixed by the divergences of the two-point function, and those divergences do not know about the Yukawa block. The subtraction is the parent's, as [the regulator article](the-regulator-and-the-subtraction-of-the-traceless-yukawa-case.html) states.

**A reader's likely error.** To set $y'=0$ in a formula and expect $b_{0}$ to change, or to delete the scalar's term because "the trace direction no longer couples to fermions". The scalar's term counts the scalar's representation, not the scalar's couplings. Screening is a property of the vacuum polarization's field content, and the scalar's loop exists whether or not the scalar has a Yukawa vertex.

## Where the Yukawa Does Enter

**Not at one loop.** The gauge beta function's one-loop coefficient contains no Yukawa coupling. So nothing about the case's Yukawa sector can appear at one loop in the gauge running.

**At two loops.** The two-loop coefficient contains a term proportional to the fermion mass matrix's invariant, schematically $\operatorname{tr}\bigl(Y^{\dagger}Y\bigr)$ for the Yukawa matrices $Y$. In the parent, $Y=y\,\Xi_{0}\text{-structure}+y'(\operatorname{tr}\Xi)\mathbb 1\text{-structure}$, and the invariant receives contributions from both. In the case only the traceless structure is present, so the term is the traceless one's alone.

**What the case can and cannot say about it.** It can say the coefficient is the traceless structure's and not the sum of two. It cannot say the number without the parent's two-loop computation, and it does not attempt one.

**The scalar running.** The quartic and the Yukawa couplings' own running is the parent's one-loop potential's: the scalar coefficient $\mathcal C=9\lambda_{1}^{2}/16\pi^{2}$ and the fermion loop's $-\tfrac14y^{4}/16\pi^{2}$, with the sign competition decided by $y^{4}<36\lambda_{1}^{2}$, that is $y<2.449\sqrt{\lambda_{1}}$. The case's Yukawa term is one structure's, so the competition is between $\lambda_{1}$ and one $y$, not between $\lambda_{1}$ and a two-structured block.

## The Three Loops of the Vacuum Polarization

**Each term of $b_{0}$ is one diagram, and the diagram is a loop of one species.** Writing the coefficient as a sum over the fields that can circulate,

| circulating field | representation | weight | contribution |
| --- | --- | --- | --- |
| the connection | adjoint, $\dim 15$ | $+\tfrac{11}{3}C_{A}$ | $+\tfrac{44}{3}$ |
| the eight Weyl fields | $\mathbf4\oplus\bar{\mathbf4}$, four Dirac | $-\tfrac43T_{R}$ per Dirac | $-\tfrac83$ |
| the scalar matrix | sixteen real scalars | $-\tfrac16T_{S}$ | $-\tfrac23$ |

**Why the scalar's weight is $\tfrac16$ and not $\tfrac13$.** The $\tfrac13$ is a complex scalar's; a real scalar contributes half of it. The Hermitian matrix is sixteen real scalars, so the weight is $\tfrac16$, and the representation's index $T_{S}=4$ multiplies it — two numbers that are easy to confuse, and the product is $-\tfrac23$ only with the pair as stated. A reader who uses $\tfrac13$ with $T_{S}=4$ gets $-4/3$ and a total of $32/3$, which is wrong by exactly the factor that the real-scalar rule supplies.

**Why the fermion's weight is $\tfrac43$ and not $\tfrac23$.** The $\tfrac23$ is a complex scalar's screening and $\tfrac43$ a Dirac fermion's: a fermion screens twice as much as a scalar in the same representation, because of the minus sign from the closed fermion loop. The factor of two between the two weights is the spin-statistics sign, and it is the reason a theory with many fermions is not asymptotically free.

**The cancellation, seen directly.** $44/3$ against $10/3$: the antiscreening wins by $34/3$, a ratio of about four and a half. A reader who wants to know what the case's content does to the running has the answer in this ratio — and the answer does not involve the Yukawa sector at all.

## The Coefficient in the Case Tree

**The number is the tree's invariant.** The primordial category's descendants differ in their row lists, their constants and their values; they do not differ in their field content, and $b_{0}$ counts content.

| category | rows | constants | $b_{0}$ |
| --- | --- | --- | --- |
| Primordial Model | $11$ | $10$ | $34/3$ |
| Primordial Model Force-Free | $11$ | $9$ | $34/3$ |
| Primordial Model Traceless-Yukawa | $10$ | $8$ | $34/3$ |
| Primordial Model, no Yukawa | $9$ | $7$ | $34/3$ |

**What the table is for.** It is a check on the article's thesis and a warning about a way of reading the case tree. The tree's branches are *values*, and a value can change a row, a constant and a spectrum while leaving every representation untouched. $b_{0}$ is the cheapest diagnostic of that: if a proposed branch moved $b_{0}$, the branch would not be a value — it would be a truncation, and the census would have to admit it as such.

**What the table does not say.** It does not say the branches are physically identical. They differ in their spectra, their ratios and their forces; the table says only that they share their content, and content is what a one-loop gauge coefficient measures.

## The Threshold, and Why the Case Has None of Its Own

**A threshold needs a mass, and the case's masses are the parent's.** When a field becomes heavy and is integrated out, its contribution to the running stops, and the coefficient steps. Above $M_{\mathrm{VR}}$ every field in the table is light, so no step occurs and the coefficient is a constant of the phase.

**What happens below.** The scalar acquires a condensate, the connections acquire masses, and the coefficient changes to the below-VR one — but that is the parent's transition and not the case's. The case is defined above $M_{\mathrm{VR}}$ and has no transition of its own.

**The one place a mass could enter.** The fermion's mass matrix $y\Xi_{0}$ gives the fermions masses of order $yv$, which is below the phase's scale but not zero. If $yv$ were comparable to the running scale, the fermion's contribution would be suppressed by a decoupling function. It is not: the phase's whole content is light at the scales where $\alpha_{4}$ is perturbative, which is the parent's nine e-folds.

**Why this matters for the case's claim.** The claim is that $b_{0}=34/3$ exactly, in the phase's regime, and the claim is safe only because the fermion masses are small compared with the running scale. A reader who pushes the running down to $yv$ sees a step; the step is where the phase ends, not where the case's coefficient fails.

## The Two-Loop Term, Written

**The coefficient's next order, schematically.** The two-loop gauge coefficient has the form

$$
b_{1}=c_{1}C_{A}^{2}+c_{2}C_{A}T_{R}N_{f}+c_{3}C_{F}T_{R}N_{f}+c_{4}C_{A}T_{S}n_{s}+c_{5}\,\operatorname{tr}\bigl(Y^{\dagger}Y\bigr)+\dots,
$$

and the case's only change is in the last term, which is the Yukawa's. In the parent $\operatorname{tr}(Y^{\dagger}Y)$ receives the traceless structure's contribution and the trace structure's; in the case only the traceless one's.

**What the last term is, written out.** For the mass matrix $\mathbb M=y\Xi_{0}$,

$$
\operatorname{tr}\bigl(Y^{\dagger}Y\bigr)\;\propto\;\operatorname{tr}\mathbb M^{2}=y^{2}\operatorname{tr}\Xi_{0}^{2},
$$

which is the invariant the chain article computes: $12y^{2}v^{2}$ on $D$. In the parent the same object is $y^{2}\operatorname{tr}\Xi_{0}^{2}+4y'^{2}(\operatorname{tr}\Xi)^{2}$ — the cross term vanishes because $\operatorname{tr}\Xi_{0}=0$ — and the case keeps the first term alone.

**Why the article does not evaluate $b_{1}$.** Because the phase's statements do not need it: the nine e-folds and the coupling's perturbativity are one-loop statements in the parent's treatment, and the case changes no one-loop coefficient. Printing a schematic two-loop formula is enough to show where the Yukawa lives and why the case's version of it is shorter.

**What would need $b_{1}$.** A precision statement about the running over a long interval, or a comparison of two cases at the same order in a quantity that the one-loop running does not fix. The case has no such quantity — its number is scale-free — and that is why the omission is not a gap.

## What the Coefficient Is Not

**It is not a mass.** $b_{0}$ is a number in a differential equation for a coupling. The case's mass statement is the ratio of [the solutions article](the-traceless-yukawa-the-mass-matrix-the-factor-three-and-the-trace-that-does-not-enter.html), and the two are not related by any formula.

**It is not a measure of the deletion.** The deletion does not change $b_{0}$ by a small amount; it changes it by nothing. A reader looking for the case's signature in $b_{0}$ will not find one, and that absence is the statement.

**It is not the whole beta function.** The beta function is $-\frac{b_{0}}{16\pi^{2}}g_{4}^{3}$ plus higher orders, and the higher orders are where the Yukawa lives.

## Checks

1. $C_{A}=4$ for the adjoint of $\mathrm{SU}(4)$, and the connection's term is $+44/3$.
2. $T_{R}=\tfrac12$, $N_{f}=4$ Dirac fields from eight Weyl fields, and the fermions' term is $-8/3$.
3. $T_{S}=4$ with the real-scalar weight $\tfrac16$, and the scalar's term is $-2/3$.
4. The sum is $34/3=11.3\overline{3}$, positive, and the coupling is asymptotically free.
5. The deletion changes no representation and no field count, so no term of $b_{0}$ moves.
6. No Yukawa coupling appears in the one-loop coefficient.
7. The two-loop coefficient's Yukawa term is the traceless structure's alone in the case.
8. The scalar running's sign threshold is $y<2.449\sqrt{\lambda_{1}}$, with one $y$.

## Summary

The case's one-loop gauge coefficient is the parent's, $b_{0}=34/3$, from $44/3$ of antiscreening, $-8/3$ of fermion screening and $-2/3$ of scalar screening. It cannot move, because each term counts a representation and the case changes no representation: it deletes a row, not a field. The Yukawa enters at two loops, where the case's contribution is the traceless structure's alone; the one-loop coefficient is where the deletion is invisible, and that invisibility is the result.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $b_{0}$ | the one-loop coefficient, $34/3$ |
| $C_{A}$ | the adjoint Casimir, $4$ for $\mathrm{SU}(4)$ |
| $T_{R}$, $N_{f}$ | the fundamental index $\tfrac12$ and four Dirac fields |
| $T_{S}$, $n_{s}$ | the scalar index $4$ and the Hermitian-scalar weight |
| $\mathcal C$ | the scalar's one-loop coefficient, $9\lambda_{1}^{2}/16\pi^{2}$ |

## Further Reading

- [What the Coefficient Is For in the Traceless-Yukawa Case](what-the-coefficient-is-for-in-the-traceless-yukawa-case.html). The running it drives.
- [The Regulator and the Subtraction of the Traceless-Yukawa Case](the-regulator-and-the-subtraction-of-the-traceless-yukawa-case.html). The counterterms behind the coefficient.
- [Biquaternion Universe Primordial Model Traceless-Yukawa](../physics.html). The category.
