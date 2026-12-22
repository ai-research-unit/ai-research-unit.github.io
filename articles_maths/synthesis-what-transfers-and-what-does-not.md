# __What Transfers Between the Two Theories and What Does Not__

## Introduction

The informational and material series use one algebra and two complementary slices. This closing article classifies the comparison: which statements hold on both slices verbatim, which change a sign, and which structures exist on only one side. It is a summary of the synthesis and introduces no new object.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the two sectors | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the forms and norms compared | [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html) |
| the spectrum | [The Spectrum and the Symmetric Functions on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html) |
| the invariant identity | [One Identity and Four Sector Invariants](synthesis-one-identity-and-four-sector-invariants.html) |
| the two group actions | [Similarity and Congruence on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html) |
| the cones and the squaring map | [The Null Cones, the Idempotents and the Squaring Map](synthesis-the-null-cones-idempotents-and-the-squaring-map.html) |

## Transfers Verbatim

The following statements are algebraic identities on $\mathbb{B}$ and hold on both sectors without a change of sign or hypothesis:

- the decomposition $\mathbb{B}=\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$ and the central exchange $J(\mathbb{B}_\Phi)=\mathbb{B}_\Psi$, $J(\mathbb{B}_\Psi)=\mathbb{B}_\Phi$, $J^2=-\mathrm{id}$;
- the characteristic quadratic $\eta^2-2Q_t\eta+N(\tilde Q)=0$ with roots $\eta_\pm=Q_t\pm iB$;
- the symmetric functions $\eta_++\eta_-=2\,\mathrm{Sc}\,\tilde Q$ and $\eta_+\eta_-=N(\tilde Q)$;
- the Cayley–Hamilton identity $\tilde Q^2-2(\mathrm{Sc}\,\tilde Q)\tilde Q+N(\tilde Q)e_t=0$;
- multiplicativity $N(AB)=N(A)N(B)$, and invertibility as $N(\tilde Q)\ne0$;
- the norm identity $N(\mathrm{Sd}_{\tilde Q}(\tilde Q_1))=\lvert N(\tilde Q)\rvert^2N(\tilde Q_1)$ for every $\tilde Q\in\mathbb{B}$;
- the identity $2\,\mathrm{Sc}(\tilde U\tilde Q_1\tilde U^{*})=2\,\mathrm{Sc}\,\tilde Q_1$, $N(\tilde U\tilde Q_1\tilde U^{*})=N(\tilde Q_1)$ for $\tilde U\tilde U^{*}=e_t$;
- the pair of maps $J$ and $\tilde Q_1\mapsto \tilde Q_1^2$, with their degrees, signs and images as stated in the synthesis.

## Transfers with a Sign

The following change a sign or a type when the sectors are exchanged:

| statement | on $\mathbb{B}_\Psi$ | on $\mathbb{B}_\Phi$ |
|---|---|---|
| plain form | $P=H$ | $P=-H$ |
| Krein form | $\mathrm{Kr}=N$ | $\mathrm{Kr}=-N$ |
| inertia of $N$ | $(1,3)$ | $(3,1)$ |
| spectrum | real, $q_t\mp\lvert\vec q'\rvert$ | purely imaginary, $i(q'_t\pm\lvert\vec q\rvert)$ |
| central exchange | $N(J\tilde Q_1)=-N(\tilde Q_1)$ | $N(J\tilde Q_1)=-N(\tilde Q_1)$ |
| squaring image | positive Lorentz cone $C$ | negative Lorentz cone $-C$ |

The sign is not a symmetry of the algebra; it is the effect of the central factor $i$ and of the anti-Hermitian grading.

## Present on One Side

The following structures exist on one sector and have no counterpart on the other:

- **Positive cone and order.** $\mathbb{B}_\Psi$ carries the cone $C=\{q_t\ge\lvert\vec q'\rvert\}$, an order unit and a state space. $\mathbb{B}_\Phi$ carries no such positive cone; the square of an anti-Hermitian element leaves the sector.
- **States and entropy.** The informational series defines positive Hermitian states and their entropy on $\mathbb{B}_\Psi$. There is no corresponding state or entropy on $\mathbb{B}_\Phi$ in this corpus.
- **Non-zero idempotents.** $\mathbb{B}_\Psi$ has rank-one Hermitian idempotents $\tilde\Pi_{\mathrm{id},\pm\pm}(\vec n)$ and the material null cone is their imaginary-scaled set. $\mathbb{B}_\Phi$ has no non-zero idempotent: if $\tilde Q_1^2=\tilde Q_1$ and $\tilde Q_1^{*}=-\tilde Q_1$, then $\tilde Q_1=-\tilde Q_1$ and $\tilde Q_1=0$.
- **Commutator Lie algebra.** $\mathbb{B}_\Phi$ is closed under the commutator and is the real Lie algebra $\mathfrak{u}(2)$; $\mathbb{B}_\Psi$ is not closed under the commutator. The plain symmetrized product closes on $\mathbb{B}_\Psi$ (Jordan structure) and not on $\mathbb{B}_\Phi$.
- **The forms on each side.** Both sectors have the definite form $H$; only $\mathbb{B}_\Psi$ has $P$ positive definite and $N$ with a positive cone. The material sector has the indefinite $N$ of inertia $(3,1)$ and the Krein form $-N$.

## Absent from Both Sides

**Non-zero square-zero elements.** Neither slice has a non-zero square-zero element; the pure nilpotent stratum of the full algebra meets each slice only at $0$.

## Does Not Transfer

No physical conservation law, no dynamics, no Hamiltonian, no spacetime metric and no probability interpretation transfers between the two series. The synthesis states algebraic invariance under named group actions only. The names *energy*, *mass*, *information* and *normalization* occur in the physics corpus, not as definitions in the pure synthesis.

## Limits

The article is a classification of algebraic transfers. It states no physical hypothesis and no physical conservation theorem.

## Summary

The algebra, the characteristic quadratic, the norm identities and the invariant identity transfer verbatim to both sectors. The plain and Krein forms, the inertia of $N$ and the type of the spectrum change sign or type across the sectors. The positive cone, states, entropy and non-zero idempotents exist only on the Hermitian side, while the commutator Lie algebra and the opposite-sign material forms $P=-H$, $\mathrm{Kr}=-N$ belong to the anti-Hermitian side. Physical conservation laws and dynamics do not transfer.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}_\Psi,\mathbb{B}_\Phi$ | the two sectors |
| $C$ | the positive cone in $\mathbb{B}_\Psi$ |
| $N$ | quaternionic norm |
| $\mathrm{Ad}_{\tilde U},\mathrm{Sd}_{\tilde Q}$ | similarity and congruence |

## Further Reading

- [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html). The sign table in full.
- [The Spectrum and the Symmetric Functions on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html). The spectral comparison.
- [The Null Cones, the Idempotents and the Squaring Map](synthesis-the-null-cones-idempotents-and-the-squaring-map.html). The cone bridge and the idempotents.
- [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). The material series.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The informational series.
