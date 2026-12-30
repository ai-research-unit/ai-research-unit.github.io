# __What Transfers Between the Two Theories and What Does Not__

## Introduction

The informational and material series use one algebra and two complementary slices. This closing article classifies the comparison: which statements hold on both slices verbatim, which change a sign, and which structures exist on only one side. It is a summary of the synthesis and introduces no new object.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the two sectors | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the forms and norms compared | [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html) |
| the spectrum | [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html) |
| the invariant identity | [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html) |
| the two group actions | [Similarity, Congruence and the Orbits on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html) |
| the cones and the squaring map | [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html) |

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
- **Non-zero idempotents.** $\mathbb{B}_\Psi$ has rank-one Hermitian idempotents $\tilde\Pi_{\mathrm{id},\pm\pm}(\vec n)$ and the material N-null cone is their imaginary-scaled set. $\mathbb{B}_\Phi$ has no non-zero idempotent: if $\tilde Q_1^2=\tilde Q_1$ and $\tilde Q_1^{*}=-\tilde Q_1$, then $\tilde Q_1=-\tilde Q_1$ and $\tilde Q_1=0$.
- **Commutator Lie algebra.** $\mathbb{B}_\Phi$ is closed under the commutator and is the real Lie algebra $\mathfrak{u}(2)$; $\mathbb{B}_\Psi$ is not closed under the commutator. The plain symmetrized product closes on $\mathbb{B}_\Psi$ (Jordan structure) and not on $\mathbb{B}_\Phi$.
- **The forms on each side.** Both sectors have the definite form $H$; only $\mathbb{B}_\Psi$ has $P$ positive definite and $N$ with a positive cone. The material sector has the indefinite $N$ of inertia $(3,1)$ and the Krein form $-N$.

## Absent from Both Sides

**Non-zero square-zero elements.** Neither slice has a non-zero square-zero element; the pure nilpotent stratum of the full algebra meets each slice only at $0$.

## Does Not Transfer

No physical conservation law, no dynamics, no Hamiltonian, no spacetime metric and no probability interpretation transfers between the two series. The synthesis states algebraic invariance under named group actions only. The names *energy*, *mass*, *information* and *normalization* occur in the physics corpus, not as definitions in the pure synthesis.

## Derivations of the Transfer Table

The verbatim identities are not separate axioms; each is a computation in the biquaternion algebra that does not distinguish the two sectors.

**Characteristic quadratic and Cayley–Hamilton.** The reduced trace is $\tau(\tilde Q)=2\,\mathrm{Sc}(\tilde Q)$ and the reduced norm is $N(\tilde Q)$. In the matrix model $\mathbb{B}\cong M_2(\mathbb{C})$, Cayley–Hamilton reads
$$
\tilde Q^2-\operatorname{tr}(\tilde Q)\tilde Q+\det(\tilde Q)I_2=0,
$$
and $\operatorname{tr}=2\,\mathrm{Sc}$, $\det=N$. In the quaternion coordinates the same identity follows by expanding $\tilde Q^2$ and using $N(\tilde Q)=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)=Q_t^2+Q_x^2+Q_y^2+Q_z^2$; the expansion does not use the sign of the Hermitian sector, so it is an identity in $\mathbb{B}$ and restricts to both sectors. The roots are $\eta_\pm=\mathrm{Sc}(\tilde Q)\pm\sqrt{\mathrm{Sc}(\tilde Q)^2-N(\tilde Q)}$; on $\mathbb{B}_\Psi$ the radicand is $\lvert\vec q'\rvert^2$ and on $\mathbb{B}_\Phi$ it is $-\lvert\vec q\rvert^2$, which gives the two spectral types in the table.

**Multiplicativity and invertibility.** From $N(\tilde Q)=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)$ and the identity $(AB)^{\natural}=B^{\natural}A^{\natural}$, one has $N(AB)=N(A)N(B)$; hence $\tilde Q$ is invertible exactly when $N(\tilde Q)\ne0$, with $\tilde Q^{-1}=\tilde Q^{\natural}/N(\tilde Q)$. The statement is an identity in the full algebra and therefore holds on both sectors.

**Norm under congruence.** For $\mathrm{Sd}_{\tilde Q}(\tilde Q_1)=\tilde Q\tilde Q_1\tilde Q^{*}$,
$$
N(\mathrm{Sd}_{\tilde Q}(\tilde Q_1))
=N(\tilde Q)N(\tilde Q_1)N(\tilde Q^{*})
=\lvert N(\tilde Q)\rvert^2N(\tilde Q_1),
$$
because $N(\tilde Q^{*})=\overline{N(\tilde Q)}$. No sector hypothesis enters; the identity is stated for all $\tilde Q\in\mathbb{B}$.

**Invariance under the unitary similarity.** If $\tilde U\tilde U^{*}=e_t$, then $N(\tilde U)=1$ and
$$
2\,\mathrm{Sc}(\tilde U\tilde Q_1\tilde U^{*})
=2\,\mathrm{Sc}(\tilde Q_1\tilde U^{*}\tilde U)
=2\,\mathrm{Sc}(\tilde Q_1),\qquad
N(\tilde U\tilde Q_1\tilde U^{*})=N(\tilde U)N(\tilde Q_1)N(\tilde U^{*})=N(\tilde Q_1),
$$
using cyclicity of $\mathrm{Sc}$ and multiplicativity of $N$; this is the one identity in [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html).

**Sign changes.** The sign table is a restriction computation: on $\mathbb{B}_\Psi$ the coordinates $(q_t,\vec q')$ give $P=q_t^2+\lvert\vec q'\rvert^2=H$ and $N=q_t^2-\lvert\vec q'\rvert^2=\mathrm{Kr}$; on $\mathbb{B}_\Phi$ the coordinates $(q'_t,\vec q)$ give $P=-q_t'^2-\lvert\vec q\rvert^2=-H$ and $\mathrm{Kr}=q_t'^2-\lvert\vec q\rvert^2=-N$. The inertias are the numbers of positive and negative squares in these expressions: $(1,3)$ for $N$ on $\mathbb{B}_\Psi$ and $(3,1)$ on $\mathbb{B}_\Phi$.

**Idempotents and the cone.** If $\tilde Q_1\in\mathbb{B}_\Phi$ satisfies $\tilde Q_1^2=\tilde Q_1$, then applying the involution gives $\tilde Q_1=-\tilde Q_1$, so $\tilde Q_1=0$; hence the material sector has no non-zero idempotent. In $\mathbb{B}_\Psi$ the rank-one idempotents exist and are the boundary of the state slice; their imaginary multiples are exactly the non-zero elements of the material N-null cone, as shown in [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html). The positive cone $C$ consists of the Hermitian elements with $q_t\ge\lvert\vec q'\rvert$; the square of an element of $\mathbb{B}_\Phi$ lies in $\mathbb{B}_\Psi$ and is negative semidefinite, so it cannot stay in $\mathbb{B}_\Phi$ and no cone of squares exists there.

**Squaring image.** For $\tilde Q=iq'_te_t+\vec q\in\mathbb{B}_\Phi$,
$$
\tilde Q^2=-(q_t'^2+\lvert\vec q\rvert^2)e_t+2iq'_t\vec q\in\mathbb{B}_\Psi,
$$
whose scalar part is $-(q_t'^2+\lvert\vec q\rvert^2)\le0$ and whose $N$-value is $N(\tilde Q)^2\ge0$; hence the image is the negative Lorentz cone $-C$, while on $\mathbb{B}_\Psi$ the square has non-negative scalar part and lies in $C$. The image, fibres and critical set are the subject of [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html).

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
- [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html). The spectral comparison.
- [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html). The cone bridge and the idempotents.
- [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). The material series.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The informational series.
- [What Transfers Between the Two Theories and What Does Not](what-transfers-between-the-two-theories-and-what-does-not.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
