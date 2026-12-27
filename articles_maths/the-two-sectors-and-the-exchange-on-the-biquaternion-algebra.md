# __The Two Sectors and the Exchange on the Biquaternion Algebra__

## Introduction

This is the biquaternion counterpart of the Part V Foundations groups The Two Sectors and the Exchange. It is a common-setting article: it fixes the pair $(\mathbb B_\Psi,\mathbb B_\Phi)$, the product split, the orthogonality and the central exchange $J=L_{ie_t}$. The comparison of the spectra and forms of the two sectors is the subject of The Two Sectors series, not of this article.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the two sectors and their bases | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the four coordinate blocks and their intersections | [Relations Between the Subspaces of the Biquaternion Algebra](relations-between-the-subspaces-of-the-biquaternion-algebra.html) |
| the four products and their halves | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the Jordan and Lie identities | [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html) |
| the complex structure of the carrier | [The Complex Structure $J$ of the Biquaternion Carrier](the-complex-structure-j-of-the-biquaternion-carrier.html) |
| the exchange in general | [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html) and [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html) |

## The Pair and the Decomposition

Write the eight real coordinates in the four blocks
$$
A_1=\mathbb Re_t,\quad A_2=i\mathbb Re_t,\quad
B_1=\operatorname{span}_{\mathbb R}\{\vec e_x,\vec e_y,\vec e_z\},\quad
B_2=\operatorname{span}_{\mathbb R}\{i\vec e_x,i\vec e_y,i\vec e_z\}.
$$
The star ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ fixes $A_1\oplus B_2$ and negates $A_2\oplus B_1$; the sectors are
$$
\mathbb B_\Psi=A_1\oplus B_2=\{q_te_t+i\vec q'\},\qquad
\mathbb B_\Phi=A_2\oplus B_1=\{iq'_te_t+\vec q\}.
$$
Both have real dimension four, and the averaging formula
$$
\tilde Q=\tfrac12(\tilde Q+\tilde Q^{*})+\tfrac12(\tilde Q-\tilde Q^{*})
$$
gives $\mathbb B=\mathbb B_\Psi\oplus\mathbb B_\Phi$. The star acts as $+\mathrm{id}$ on $\mathbb B_\Psi$ and $-\mathrm{id}$ on $\mathbb B_\Phi$.

**Orthogonality.** The two sectors are orthogonal for the forms $H$ and $\operatorname{Re}N$. In the real basis, $\mathbb B_\Psi$ is spanned by $e_t$ and $i\vec e_k$, $\mathbb B_\Phi$ by $ie_t$ and $\vec e_k$. The Euclidean form $H$ is diagonal in the eight real coordinates, so every $H$-inner product of a $\mathbb B_\Psi$ vector with a $\mathbb B_\Phi$ vector is $0$. The realification $\operatorname{Re}N$ is diagonal in the same coordinates with signs $(+,+,+,+,-,-,-,-)$ for $(q_t,\vec q,q'_t,\vec q')$, and the same argument gives $\operatorname{Re}N(\mathbb B_\Psi,\mathbb B_\Phi)=0$. The complex form $N$ itself is not orthogonal across the sectors: its cross values are purely imaginary, for example $b_N(e_t,ie_t)=i\ne0$, as in [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html). Orthogonality does not mean that the sectors are orthogonal for every bilinear form: $H$, $\mathrm{Kr}$ and the real parts of $P$ and $N$ vanish across the sectors, while the complex-valued forms $P$ and $N$ have purely imaginary cross values, for example $b_P(e_t,ie_t)=b_N(e_t,ie_t)=i$; the restrictions to the sectors are those of [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html).

## The Product Split

For $\tilde Q_1,\tilde Q_2\in\mathbb B$ write $\tilde Q_1\bullet\tilde Q_2=\tfrac12(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1)$ and $[\tilde Q_1,\tilde Q_2]=\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1$. The star reverses products, so the commutator and the symmetrized product land in the sectors according to the parity of the inputs:

| inputs | commutator $[\cdot,\cdot]$ | symmetrized product $\bullet$ |
|---|---|---|
| $\mathbb B_\Psi,\mathbb B_\Psi$ | $\mathbb B_\Phi$ | $\mathbb B_\Psi$ |
| $\mathbb B_\Phi,\mathbb B_\Phi$ | $\mathbb B_\Phi$ | $\mathbb B_\Psi$ |
| $\mathbb B_\Psi,\mathbb B_\Phi$ | $\mathbb B_\Psi$ | $\mathbb B_\Phi$ |

For example, for $\tilde Q_1,\tilde Q_2\in\mathbb B_\Psi$,
$$
[\tilde Q_1,\tilde Q_2]^{*}=[\tilde Q_2^{*},\tilde Q_1^{*}]=[\tilde Q_2,\tilde Q_1]=-[\tilde Q_1,\tilde Q_2],
$$
using $\sigma(\tilde Q_1\tilde Q_2)=\sigma(\tilde Q_2)\sigma(\tilde Q_1)$ and $\sigma=+\mathrm{id}$ on $\mathbb B_\Psi$. For $\tilde Q_1,\tilde Q_2\in\mathbb B_\Phi$ one gets $[\tilde Q_1,\tilde Q_2]^{*}=-[\tilde Q_1,\tilde Q_2]$, and for $\tilde Q_1\in\mathbb B_\Psi$, $\tilde Q_2\in\mathbb B_\Phi$ one gets $[\tilde Q_1,\tilde Q_2]^{*}=+[\tilde Q_1,\tilde Q_2]$. The same computation with the plus sign gives the symmetrized product.

The consequence is the structural statement of [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html):

- $\mathbb B_\Phi\cong\mathfrak u(2)$ is closed under the commutator; it is a real Lie algebra and is not closed under the symmetrized product (the symmetrized product of two material elements is informational).
- $\mathbb B_\Psi\cong\mathrm{Herm}_2(\mathbb C)$ is closed under the symmetrized product; it is a Euclidean Jordan algebra and is not closed under the commutator.
- Neither sector is closed under the plain product. For $\tilde Q_1,\tilde Q_2\in\mathbb B_\Phi$,
  $$
  \tilde Q_1\tilde Q_2=\tilde Q_1\bullet\tilde Q_2+\tfrac12[\tilde Q_1,\tilde Q_2],
  $$
  with the first term in $\mathbb B_\Psi$ and the second in $\mathbb B_\Phi$. In the vector coordinates, for pure vector elements $\tilde Q_k=\vec q_k$, the product is $\vec q_1\vec q_2=-\vec q_1\cdot\vec q_2+\vec q_1\times\vec q_2$, with the scalar part in $\mathbb B_\Psi$ and the cross product in $\mathbb B_\Phi$.
- The material square is purely informational,
  $$
  \tilde Q^2=-(q'_t{}^2+|\vec q|^2)e_t+2iq'_t\vec q\in\mathbb B_\Psi,
  $$
  for $\tilde Q=iq'_te_t+\vec q\in\mathbb B_\Phi$. This is the extreme case of the split in which only the symmetrized part is present for the one-variable product.

## The Exchange $J=L_{ie_t}$

Multiplication by the central imaginary is the canonical multiplicative exchange:
$$
J(\tilde Q)=i\tilde Q,\qquad J=L_{ie_t}.
$$
Since $i$ is central and $i^2=-1$,
$$
J(\mathbb B_\Phi)=\mathbb B_\Psi,\qquad
J(\mathbb B_\Psi)=\mathbb B_\Phi,\qquad
J^2=-\mathrm{id}.
$$
Thus $J$ is an invertible real-linear (indeed complex-linear) map with $J^{-1}=-J$. It is not an algebra automorphism: $J(\tilde Q_1)J(\tilde Q_2)=-\tilde Q_1\tilde Q_2$ and $J(e_t)=ie_t\ne e_t$; it is a complex-linear automorphism of the underlying complex vector space, the complex structure of the carrier [The Complex Structure $J$ of the Biquaternion Carrier](the-complex-structure-j-of-the-biquaternion-carrier.html).

For the star, using $\bar{i}=-i$ and ${}^{*}=\bar{\cdot}\circ{}^{\natural}$,
$$
(J\tilde Q)^{*}=(i\tilde Q)^{*}=-i\tilde Q^{*}=-J(\tilde Q^{*}).
$$
Hence $J$ exchanges the fixed and anti-fixed spaces: if $\tilde Q^{*}=\tilde Q$, then $(J\tilde Q)^{*}=-J\tilde Q$; if $\tilde Q^{*}=-\tilde Q$, then $(J\tilde Q)^{*}=J\tilde Q$.

**Coordinate dictionary.** Write $\tilde Q=iq'_te_t+\vec q\in\mathbb B_\Phi$. Then
$$
J(\tilde Q)=i(iq'_te_t+\vec q)=-q'_te_t+i\vec q\in\mathbb B_\Psi,
$$
so $(q'_t,\vec q)\mapsto(q_t,\vec q')=(-q'_t,\vec q)$. Conversely, for $\tilde Q=q_te_t+i\vec q'\in\mathbb B_\Psi$,
$$
J(\tilde Q)=iq_te_t-\vec q'\in\mathbb B_\Phi,
$$
which sends $(q_t,\vec q')$ to $(q'_t,\vec q)=(q_t,-\vec q')$ in the convention $\tilde Q=iq'_te_t+\vec q$.

**Action on the forms.** The scalar part is real-linear, so from $J(\tilde Q)=-q'_te_t+i\vec q$,
$$
\mathrm{Sc}(J\tilde Q)=-q'_t,\qquad 2\,\mathrm{Sc}(J\tilde Q)=-2q'_t.
$$
On the four quadratic values, with $P=H$ on $\mathbb B_\Psi$ and $P=-H$ on $\mathbb B_\Phi$,
$$
H(J\tilde Q)=H(\tilde Q),\qquad
\mathrm{Kr}(J\tilde Q)=\mathrm{Kr}(\tilde Q),\qquad
P(J\tilde Q)=-P(\tilde Q),\qquad
N(J\tilde Q)=-N(\tilde Q).
$$
The signs come from the central factor: $H$ and $\mathrm{Kr}$ are insensitive to it, while $P$ and $N$ are quadratic in a complex-linear slot and change sign under $i^2=-1$. The map $J$ preserves the N-null sets of $N$ and of $\mathrm{Kr}$; on the sectors, where $P$ and $N$ are real, it interchanges their positive and negative values. The same computation on the polarizations gives, for $\tilde Q_1,\tilde Q_2\in\mathbb B$,
$$
H(J\tilde Q_1,J\tilde Q_2)=H(\tilde Q_1,\tilde Q_2),\qquad
\mathrm{Kr}(J\tilde Q_1,J\tilde Q_2)=\mathrm{Kr}(\tilde Q_1,\tilde Q_2),
$$
$$
P(J\tilde Q_1,J\tilde Q_2)=-P(\tilde Q_1,\tilde Q_2),\qquad
N(J\tilde Q_1,J\tilde Q_2)=-N(\tilde Q_1,\tilde Q_2).
$$

**The exchange on the centre.** The centre is $\mathbb B_C=A_1\oplus A_2$, with coordinate $z=q_t+iq'_t$. The map $J$ is multiplication by $i$ on this plane, the quarter turn $z\mapsto iz$; its fourth power is the identity and its square is the antipodal map. The general definition and the existence criterion are [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html) and [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html); the biquaternion case is the central exchange $j=ie_t$.

## The Six Remarkable Subspaces

The six remarkable subspaces are the pairwise sums of one scalar block and one vector block:

| subspace | blocks | real dimension | relation to the sectors |
|---|---|---|---|
| $\mathbb B_C$ | $A_1\oplus A_2$ | $2$ | centre; intersects $\mathbb B_\Psi$ in $A_1$, $\mathbb B_\Phi$ in $A_2$ |
| $\mathbb B_V$ | $B_1\oplus B_2$ | $6$ | vector subspace; intersects $\mathbb B_\Psi$ in $B_2$, $\mathbb B_\Phi$ in $B_1$ |
| $\mathbb B_H$ | $A_1\oplus B_1$ | $4$ | quaternion subspace; fixed by the coefficient conjugation $\bar{\cdot}$ |
| $\mathbb B_{iH}$ | $A_2\oplus B_2$ | $4$ | anti-quaternion subspace; anti-fixed by $\bar{\cdot}$ |
| $\mathbb B_\Psi$ | $A_1\oplus B_2$ | $4$ | informational sector; fixed by ${}^{*}$ |
| $\mathbb B_\Phi$ | $A_2\oplus B_1$ | $4$ | material sector; anti-fixed by ${}^{*}$ |

The four blocks are the four Clifford grades under $\mathbb B\cong\mathrm{Cl}_{3,0}(\mathbb R)$, and the full intersection and sum tables are in [Relations Between the Subspaces of the Biquaternion Algebra](relations-between-the-subspaces-of-the-biquaternion-algebra.html). The exchange $J$ fixes the centre blockwise as the quarter turn and interchanges the two diagonal decompositions $A_1\oplus B_2$ and $A_2\oplus B_1$.

## The Idempotent Bridge

The null cone of $\mathbb B_\Phi$ meets the rank-one idempotents of $\mathbb B_\Psi$ through the parametrisation
$$
\tilde Q=2iq'_t\,\tilde\Pi_{\mathrm{id},--}(\vec n),\qquad |\vec n|=1,
$$
where $\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n\cdot\mathbf e)$ is the rank-one Hermitian idempotent of the opposite orientation. The identity is proved in the material and synthesis articles; this common-setting article only records it and points to [The Null Cones, Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html) and to [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html). The squaring map sends $\mathbb B_\Phi$ to $\mathbb B_\Psi$ with image the negative cone, and the null cone is precisely the set where the square vanishes; the full computation is not repeated here.

## Limits

The article is pure algebra. It introduces no physical frame, no state, no probability and no dynamics. The exchange $J$ is a real-linear map on the algebra, not a time evolution; the complex structure it defines is an algebraic complex structure on the real vector space $\mathbb B$. The words *informational* and *material* name the two sectors and assert no hierarchy between them.

## Summary

The star splits $\mathbb B$ into $\mathbb B_\Psi=\{q_te_t+i\vec q'\}$ and $\mathbb B_\Phi=\{iq'_te_t+\vec q\}$, of real dimension four each, orthogonal for $H$ and $\operatorname{Re}N$ (the complex form $N$ has purely imaginary cross values). The product split puts the commutator of two informational elements in $\mathbb B_\Phi$ and the symmetrized product in $\mathbb B_\Psi$; $\mathbb B_\Phi$ is a Lie algebra under the commutator and $\mathbb B_\Psi$ a Jordan algebra under the symmetrized product, and neither is closed under the plain product. The central map $J=L_{ie_t}$ exchanges the sectors, satisfies $J^2=-\mathrm{id}$ and $(J\tilde Q)^{*}=-J(\tilde Q^{*})$, sends $(q'_t,\vec q)$ to $(-q'_t,\vec q)$, preserves $H$ and $\mathrm{Kr}$, and negates $P$ and $N$. The six remarkable subspaces are the sums of one scalar block and one vector block.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A_1,A_2,B_1,B_2$ | the four real coordinate blocks |
| $\mathbb B_\Psi,\mathbb B_\Phi$ | informational and material sectors |
| $J=L_{ie_t}$ | the central exchange |
| $(q_t,\vec q')$, $(q'_t,\vec q)$ | coordinates on $\mathbb B_\Psi$ and $\mathbb B_\Phi$ |
| $H,P,N,\mathrm{Kr}$ | the four forms |
| $\mathbb B_C,\mathbb B_V,\mathbb B_H,\mathbb B_{iH}$ | centre, vector, quaternion and anti-quaternion subspaces |

## Further Reading

- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The two sectors and their bases.
- [Relations Between the Subspaces of the Biquaternion Algebra](relations-between-the-subspaces-of-the-biquaternion-algebra.html). The six subspaces and the four blocks.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The four products.
- [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html). The Jordan and Lie structures of the sectors.
- [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html). The general linear exchange.
- [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). The general multiplicative exchange.
- [The Null Cones, Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html). The idempotent bridge.
- [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html). The material strata.
