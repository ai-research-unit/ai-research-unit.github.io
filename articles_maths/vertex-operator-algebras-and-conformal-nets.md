# __Vertex Operator Algebras and Conformal Nets__

## Introduction

A vertex operator algebra is the algebraic axiomatisation of a chiral conformal field theory: fields, their locality, the Jacobi identity, the operator product expansion, the modules and the Zhu algebra. A conformal net is the operator-algebraic axiomatisation of the same theory: a family of von Neumann algebras indexed by the intervals of the circle, with isotony, locality and conformal covariance. The two axiomatisations are related, and this article writes the net, the dictionary between the two, the representation category and the rationality hypothesis. The vertex-algebra side is the corpus's *Vertex Algebras*; the modular side is *Krein–Tomita–Takesaki Theory*; the conformal-invariance side is *Conformal Invariance and the Massless Limit in Biquaternionic Form*. The net itself is new in the corpus, and the compactness of the axioms below is the standard literature's.

## The Conformal Net

Let $\mathcal I$ be the set of open intervals of the circle $S^1$. A **conformal net** is a family $\mathcal A$ assigning to each $I\in\mathcal I$ a von Neumann algebra $\mathcal A(I)\subset\mathcal B(\mathcal H)$ on a Hilbert space $\mathcal H$, together with a strongly continuous projective representation $U$ of the Möbius group $\mathrm{PSL}_2(\mathbb R)$ on $\mathcal H$, subject to:

- **Isotony.** $I\subseteq J\Rightarrow\mathcal A(I)\subseteq\mathcal A(J)$.
- **Locality.** If $I\cap J=\varnothing$, then $\mathcal A(I)$ commutes with $\mathcal A(J)$.
- **Conformal covariance.** $U(g)\mathcal A(I)U(g)^{-1}=\mathcal A(gI)$ for the Möbius transformations $g$.
- **Vacuum.** $\mathcal A(I)$ is in the vacuum representation, and there is a vacuum vector $\Omega$ with $U(g)\Omega=\Omega$.
- **Cyclicity.** $\Omega$ is cyclic for $\mathcal A(I)$.

The net is the standard object of the operator-algebraic approach (Kawahigashi–Longo; standard literature, cited). Its interval structure is the analogue of the local algebras of algebraic quantum field theory in one chiral dimension.

## From the Vertex Algebra to the Net

The passage from a vertex operator algebra $V$ to a conformal net uses the vacuum module: a vertex algebra with a conformal vector determines a representation of the Virasoro algebra, and a strongly rational vertex operator algebra determines a net by exponentiating the smeared fields $Y(a,z)$ over the intervals of the circle. The dictionary is: the vector space of fields is the net's algebra of observables; the modes $a_{(n)}$ are the unbounded generators; the Jacobi identity of *Vertex Algebras* is the locality of the net. Constructing the net from a given $V$ requires assumptions on the conformal weights and the modular invariance of the characters (standard literature, cited). The direction is not proved in this article: the construction is quoted from the literature.

The reverse direction — a net from a VOA — is the standard comparison of the two axiomatisations; the correspondence is one-to-one for the known family (strongly rational VOA and completely rational net). The comparisons and the cases where the two classes are known to differ are the questions recorded here.

## The Representation Category and the Rationality Hypothesis

The representations of a conformal net form a category, and when the net is **completely rational** the category is a modular tensor category (Kawahigashi–Longo; standard literature, cited). The objects are the superselection sectors (the irreducible representations that are local with respect to the net), the tensor product is induced by composition, and the modularity gives the braiding and the twist.

**Rationality hypothesis.** A vertex operator algebra is rational when the module category is semisimple with finitely many simple modules. The rationality of $V$ and the complete rationality of the net are the hypotheses on which the modular tensor category statement rests. The hypothesis is not a theorem for an arbitrary $V$; it is an assumption, and the cases where it is known are the standard literature's (cited). This article states the hypothesis and does not aim to verify it.

## The KMS Reading

The modular theory of *Krein–Tomita–Takesaki Theory* associates with a cyclic separating vector for a von Neumann algebra a modular group and a modular conjugation. For a local net, the modular group of the region algebra $\mathcal A(I)$ with respect to the vacuum is geometric: it is the one-parameter group of the Möbius transformation fixing the endpoints of $I$ (standard literature, Bisognano–Wichmann; cited). The KMS and modular-flow article of the physics corpus carries the same modular group in the biquaternion letters; the net's geometric modular action is the operator-algebraic version of that reading.

## Questions

- Is the correspondence between vertex operator algebras and conformal nets one-to-one for the known classes, and where does it fail?
- Which strongly rational vertex operator algebras give completely rational nets?
- What is the modular tensor category for a net whose rationality is not known?
- Does the geometric modular group of the net extend to the full conformal group in the non-vacuum representations?

## Summary

A conformal net is a local net of von Neumann algebras indexed by the intervals of the circle. The vacuum module of a vertex operator algebra and the net are two axiomatisations of chiral conformal field theory; the dictionary is the state-field correspondence on one side and locality on the other. Complete rationality makes the representation category modular. The rationality hypothesis and the correspondence are stated as questions where the literature leaves them open.

## Summary of Notation

| symbol | meaning |
|---|---|
| $I$, $J$ | intervals of the circle |
| $\mathcal A(I)$ | von Neumann algebra attached to $I$ |
| $U$ | projective representation of $\mathrm{PSL}_2(\mathbb R)$ |
| $\Omega$ | vacuum vector |
| $V$, $Y(a,z)$ | vertex operator algebra and its state-field map |
| $\mathcal C$ | representation category of the net |

## Further Reading

- James Lepowsky and Haisheng Li, *Introduction to Vertex Operator Algebras and Their Representations* (Kluwer, 2004), for the vertex-algebra axioms.
- Henning Rehren, *Locality and Modular Invariance in OPE of Chiral Algebras*, and the conformal-net literature, for the net axioms.
- Yasuyuki Kawahigashi and Roberto Longo, *Classification of Local Conformal Nets*, for the representation category and complete rationality.
