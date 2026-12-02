# __The Gauge Coefficient from NSVZ: $11C_A/3$ from an Exact Theorem__

----> <a href="../articles_physics_simplified/the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** $\frac{11}{3}C_A$ — the gauge sector's coefficient, the largest of the three numbers and the one that carries asymptotic freedom — can be *proved* without integrating a single gluon diagram. The proof has three inputs: the exact all-orders beta function of $\mathcal{N}=1$ super-Yang–Mills, which gives $3C_A$; the fact that the one-loop coefficient is additive over the content, so that super-Yang–Mills decomposes into pure Yang–Mills plus one adjoint Weyl field; and the fermion coefficient $\frac43$, computed in [the preceding article](the-fermion-loop-a-dirac-trace-one-parameter-integral-and-the-four-thirds.html). Subtracting the one from the other leaves $\frac{11}{3}C_A$.

**Why this is a proof and not a fit.** The NSVZ result is exact: it is the statement that the beta function of $\mathcal{N}=1$ super-Yang–Mills is $\beta_{g}=-\frac{g^{3}}{16\pi^{2}}\frac{3C_A}{1-g^{2}C_A/8\pi^{2}}$, to all orders in perturbation theory and beyond. Its one-loop term, $3C_A$, is therefore not an approximation but the first term of a known closed form. Additivity at one loop is a property of the coefficient, not a dynamical assumption: $b_0$ is linear in $C_A$, $T_RN_f$ and $T_Sn_s$, so a content that is the union of two contents has the sum of their coefficients — this is the same statement [the assembly article](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html) uses to test seven contents against one formula. And the fermion's $\frac43$ is an integral, performed. Three inputs, one subtraction, and the answer is forced.

**The standing.** Standard theory, with one exact theorem taken as an input. The article's contribution is the *use* of the theorem: the corpus's gauge coefficient has, until now, been the hardest of the three to justify, because it is the one that cannot be reached by a single four-line integral.

## The Decomposition

**What super-Yang–Mills contains.** The $\mathcal{N}=1$ vector multiplet is one gauge field and one Weyl fermion, both in the adjoint. As content, therefore,

$$
\mathcal{N}=1\ \text{SYM}\;=\;\text{pure Yang--Mills}\;\oplus\;\text{one adjoint Weyl field},
$$

and at one loop the coefficients add:

$$
b_{0}^{\mathcal{N}=1}=b_{0}^{\text{YM}}+b_{0}^{\text{adjoint Weyl}} .
$$

**The adjoint Weyl's coefficient.** A Weyl field is half a Dirac field — this is the corpus's counting convention, stated in [the matter article](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html) and verified there against super-Yang–Mills's own value. In the adjoint, $T_R=C_A$, and the index of the adjoint is $C_A$ by the identity $T(\text{adjoint})=C_A$ of [the group-theory article](the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace.html). So

$$
b_{0}^{\text{adjoint Weyl}}=-\frac43\,T_RN_f\Big|_{N_f=1/2,\ T_R=C_A}=-\frac43\cdot\frac12\,C_A=-\frac23\,C_A .
$$

**The gauge sector.** With $b_{0}^{\mathcal{N}=1}=3C_A$ from NSVZ,

$$
\boxed{\;b_{0}^{\text{YM}}=3C_A+\frac23C_A=\frac{11}{3}C_A\;}
$$

The subtraction is the whole derivation: the exact supersymmetric value *minus* the computed matter value is the gauge value, and no gluon loop was integrated to obtain it.

## Why the Argument Is Sound

**It uses the weakest part of the exact result.** The NSVZ beta function is scheme-dependent beyond one loop — its closed form holds in a specific class of schemes — and the corpus uses none of that structure. It uses only the one-loop term of an exact statement, and the one-loop coefficient is scheme-independent, as [the second-coefficient article](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) proves. The argument therefore borrows no scheme dependence from the theorem it borrows the number from.

**Additivity is not an assumption about dynamics.** $b_0$ is a sum of group-theoretic indices weighted by three universal numbers. Splitting a content into two pieces splits the sum, exactly and at one loop, with no remainder. The two-loop coefficient does not have this property in the same simple form, which is why the argument is a one-loop argument and is stated as one.

**The subtraction is not circular.** The fermion's $\frac43$ was obtained from a Dirac trace and one parameter integral, in a computation that never mentions supersymmetry. The exact theorem was obtained from the holomorphy of the $\mathcal{N}=1$ gauge kinetic term and the Adler–Bardeen anomaly, in an argument that never mentions a Feynman diagram. The two are independent, and their difference is the gauge sector.

## The Second Anchor: $\mathcal{N}=2$

**The multiplet.** The $\mathcal{N}=2$ vector multiplet is one $\mathcal{N}=1$ vector plus one $\mathcal{N}=1$ chiral multiplet in the adjoint: one gauge field, **two** adjoint Weyl fermions, and one complex adjoint scalar. Its coefficient is known exactly, from the Seiberg–Witten solution's one-loop prepotential, to be $2C_A$.

**The arithmetic, which tests the scalar.** Assembling from the pieces,

$$
b_{0}^{\mathcal{N}=2}=\frac{11}{3}C_A-\frac43C_A-\frac13C_A=\frac63C_A=2C_A\ \checkmark
$$

where the $-\frac13C_A$ is the complex adjoint scalar's: $T_Sn_s=2C_A$, entry $-\frac16\cdot2C_A$. The check is not a check of $\frac{11}{3}$ alone — it uses all three numbers, and it fails if any one of them is wrong. Given $\frac{11}{3}$ from the $\mathcal{N}=1$ argument and $\frac43$ from the fermion integral, it *predicts* the scalar's $\frac13$, which [the scalar article](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html) then obtains by an independent integral. Two exact theorems and two integrals over-determine three numbers, and the redundancy closes.

**What over-determination buys.** With three unknowns and four independent determinations — two integrals, two exact theorems — a single arithmetic error anywhere would break at least one of the four equations. The system is consistent, and its consistency is the strongest evidence the section can offer that the coefficients are right: not a fit to data, and not a single derivation that could hide a sign, but four routes to three numbers with no slack.

## What This Article Does Not Give

**It does not give the two-loop coefficient** of the primordial content. $\mathcal{N}=1$ supersymmetry relates $b_0$ and $b_1$ in a specific way; the corpus's content is not supersymmetric, and [the second-coefficient article](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) is where the corpus says so and declines to quote a primordial $b_1$.

**It does not give the per-diagram split.** The attribution of $\frac{11}{3}$ among the gluon, seagull and ghost diagrams of the ordinary quantisation is gauge- and scheme-dependent, as [the gluon-and-ghost article](the-gluon-and-ghost-loops-the-transverse-projection-and-five-thirds-of-c-a.html) states. The theorem gives the total, which is the invariant object, and the next article gives the one identity that relates the total to the ordinary quantisation's self-energy.

**It does not make the coefficient a framework result.** The exact theorem is a theorem of quantum field theory, not of the algebra $\mathbb{B}$. The gauge coefficient is standard physics, proved by standard means, and [the one-loop coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html) says so first.

## Checks

1. **The subtraction.** $3C_A+\frac23C_A=\frac{11}{3}C_A$ ✓.
2. **The adjoint Weyl.** $-\frac43\cdot\frac12C_A=-\frac23C_A$ ✓, and half a Dirac is the corpus's convention, verified against SYM.
3. **$\mathcal{N}=2$.** $\frac{11}{3}-\frac43-\frac13=\frac63=2C_A$ ✓, with the $-\frac43$ the two adjoint Weyls' and the $-\frac13$ the complex adjoint scalar's.
4. **The pure-glue limit.** $C_A\to$ large makes the coefficient large and the phase more asymptotically free, as the formula says ✓.
5. **The scheme.** Only the one-loop term of NSVZ is used, and one-loop coefficients are scheme-independent ✓.
6. **Independence.** The fermion's $\frac43$ never mentions supersymmetry; the theorem never mentions a diagram ✓.
7. **The QED limit.** $C_A\to0$: $\frac{11}{3}C_A\to0$ and only the matter terms survive ✓.

## Summary

$\frac{11}{3}C_A$ is the exact $\mathcal{N}=1$ value $3C_A$ minus the computed adjoint-Weyl term $\frac23C_A$. The theorem supplies one number, the fermion integral supplies the other, and additivity at one loop makes the subtraction exact. No gluon diagram is integrated, no scheme dependence is borrowed, and the $\mathcal{N}=2$ value $2C_A$ closes the system by predicting the scalar's $\frac13$, which an independent integral confirms.

This is the article in which the corpus's hardest coefficient stops being quoted and starts being proved — and the proof is not a diagram but a decomposition, which is the strongest form the argument can take.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| NSVZ | the exact beta function of $\mathcal{N}=1$ super-Yang–Mills, $\beta=-g^{3}(3C_A/16\pi^{2})/(1-g^{2}C_A/8\pi^{2})$ |
| $3C_A$ | its one-loop coefficient |
| $\frac23C_A$ | the adjoint Weyl field's contribution |
| $2C_A$ | the $\mathcal{N}=2$ vector multiplet's exact coefficient |

## Further Reading

- [The Fermion Loop](the-fermion-loop-a-dirac-trace-one-parameter-integral-and-the-four-thirds.html). The $\frac43$ this subtraction consumes.
- [The Scalar Loop and Its Seagull](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html). The $\frac13$ the $\mathcal{N}=2$ check predicts.
- [The Gluon and Ghost Loops](the-gluon-and-ghost-loops-the-transverse-projection-and-five-thirds-of-c-a.html). The ordinary quantisation's $-\frac53C_A$, and the gap.
- [The Background Field](the-background-field-gauge-eleven-thirds-of-c-a-in-one-self-energy.html). Where the gap goes.
- [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html). Why only the one-loop term of an exact theorem may be borrowed.
