# __The Spectral Bases as Peirce Bases__

## Introduction

**The question.** The spectral theory of a biquaternion uses two bases. The eigenbasis of a Radial element is constructed in *The Eigenbasis of a Radial Biquaternion* on the pair $B^2\neq0$; the Jordan basis of a Non-Radial element is constructed in *The Jordan Basis of a Non-Radial Biquaternion* on $B^2=0$ with $\vec Q\neq0$. Each comes with a complete orthogonal pair of idempotents, four corner lines and two nilpotent generators. This article asks what the two constructions have in common.

**The answer.** Both are **Peirce bases**. A Peirce basis is defined for any nondegenerate complete orthogonal pair of idempotents of $\mathbb B$ (*The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*): the two idempotents together with two nonzero elements in the mixed corners, normalised so that their products are the idempotents. A complete orthogonal pair is the same datum as a root of $+1$: every pair is $((e_t+\tilde\zeta)/2,(e_t-\tilde\zeta)/2)$ for a unique $\tilde\zeta$ with $\tilde\zeta^2=e_t$, and a pair is nondegenerate exactly when $\tilde\zeta\neq\pm e_t$ (*The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra*). The two spectral bases differ only in where the pair comes from.

- **Eigenbasis.** The root $\vec{Ζ}=-i\vec Q/B$ of the element defines a pair in $\mathbb C[\tilde Q]$; the eigenbasis is the Peirce basis of that pair, normalised by the chart or by the frame choice.
- **Jordan basis.** When $B^2=0$ and $\vec Q\neq0$ the centraliser is the dual numbers and has no non-trivial idempotent. A pair is chosen instead, adapted so that $\vec Q\in\mathbb B_{+-}$; the Jordan basis is the Peirce basis of that chosen pair, normalised by $\vec\Pi_{\mathrm{nil},+-}=\vec Q$ and selected by the canonical frame.

On the central elements ($\vec Q=0$ in $\Sigma_{10}$, the origin in $\Sigma_{00}$) every basis is admissible and none is selected. In Peirce terms the pair attached to the scalar element is the trivial one $(e_t,0)$ or $(0,e_t)$, which is degenerate and admits no Peirce basis; this is the general failure at the two trivial roots $\pm e_t$.

**Notation.** The algebra is $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ on the basis $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_x\vec e_y=\vec e_z$ and $\vec e_k^2=-e_t$. An element is $\tilde Q=Q_te_t+\vec Q$, with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ and $\vec Q^2=-B^2e_t$, $B^2=Q_x^2+Q_y^2+Q_z^2$. The quaternion conjugation is $\tilde Q^{\natural}=Q_t-\vec Q$, the Hermitian conjugation is $\tilde Q^*=\overline{Q_t}-\overline{\vec Q}$, and the product is the plain product with unit $e_t$. A complete orthogonal pair is written $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$, with corners $\mathbb B_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb B\tilde\Pi_{\mathrm{id},t}$.

## The Peirce Basis in General

**Definition.** Let $\{\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}\}$ be a complete orthogonal pair: idempotents with

$$
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0,\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t.
$$

When the pair is nondegenerate the four corners are complex lines, the diagonal ones spanned by the idempotents, and a **Peirce basis** is a pair of nonzero elements

$$
\vec\Pi_{\mathrm{nil},+-}\in\mathbb B_{+-},\qquad \vec\Pi_{\mathrm{nil},-+}\in\mathbb B_{-+},
$$

with

$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}.
$$

The four basis vectors are $\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--}$; the mixed elements are square-zero, and the four multiply as the four matrix units.

**Existence.** Every nondegenerate complete orthogonal pair of $\mathbb B$ admits a Peirce basis. The diagonal elements are forced to be the idempotents, and for every nonzero $u\in\mathbb B_{+-}$ there is a unique $v\in\mathbb B_{-+}$ with $uv=\tilde\Pi_{\mathrm{id},++}$ and $vu=\tilde\Pi_{\mathrm{id},--}$. The Peirce bases of a fixed pair form a torsor under the reciprocal rescaling

$$
\vec\Pi_{\mathrm{nil},+-}\longmapsto\mu\vec\Pi_{\mathrm{nil},+-},\qquad
\vec\Pi_{\mathrm{nil},-+}\longmapsto\mu^{-1}\vec\Pi_{\mathrm{nil},-+},\qquad
\mu\in\mathbb C^\times.
$$

This is the frame group of the pair.

**The pair is a root of one.** Put $\tilde\zeta=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$. Then

$$
\tilde\zeta^2=e_t,\qquad
\tilde\Pi_{\mathrm{id},++}=\frac{e_t+\tilde\zeta}{2},\qquad
\tilde\Pi_{\mathrm{id},--}=\frac{e_t-\tilde\zeta}{2}.
$$

The map $\tilde\zeta\mapsto(\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--})$ is a bijection from the roots of $+1$ onto the ordered complete orthogonal pairs. The pair is nondegenerate exactly when $\tilde\zeta\neq\pm e_t$. At $\tilde\zeta=\pm e_t$ one idempotent is zero, two corners vanish, and no Peirce basis exists.

## The Eigenbasis as a Peirce Basis

Let $\tilde Q$ be Radial, $B^2\neq0$. Its spectral root is

$$
\vec{Ζ}=-i\frac{\vec Q}{B},\qquad \vec{Ζ}^2=e_t,
$$

and the spectral pair is

$$
\tilde\Pi_{\mathrm{id},++}=\frac{e_t+\vec{Ζ}}{2},\qquad
\tilde\Pi_{\mathrm{id},--}=\frac{e_t-\vec{Ζ}}{2}.
$$

**The pair is nondegenerate.** $B^2\neq0$ gives $\vec Q\neq0$; the root $\vec{Ζ}$ is pure with nonzero vector part, so $\vec{Ζ}\neq\pm e_t$. The four corners are the spectral corners of *The Eigenbasis of a Radial Biquaternion*.

**The eigenbasis is a Peirce basis of this pair.** Its two diagonal elements are the idempotents, and its two mixed elements satisfy the product normalisation of a Peirce basis. Conversely every Peirce basis of the pair is an eigenbasis of $L_{\tilde Q}$: the idempotents give the left and right eigenvalues, and the two square-zero mixed elements are eigenvectors because $\tilde Q$ commutes with the pair. The normalised representative is unique once the chart of *The Eigenbasis of a Radial Biquaternion*, §*The Transverse-Vector Construction*, or the frame choice of §*The Frame Choice from the Antisymmetric Part* is fixed; the remaining freedom is the frame group of the pair.

**The pair is read on the element.** Since $\tilde Q=Q_te_t+\vec Q$ and $\vec{Ζ}$ is proportional to $\vec Q$, the root and the pair commute with $\tilde Q$ and lie in $\mathbb C[\tilde Q]$. The element is diagonal in the Peirce basis: the coefficient matrix is

$$
\mathsf M_2(\tilde Q)=\operatorname{diag}(\lambda_+,\lambda_-),\qquad \lambda_\pm=Q_t\pm iB.
$$

**At $B^2=0$ the construction stops.** If $B^2=0$ and $\vec Q\neq0$, the root $\vec{Ζ}=-i\vec Q/B$ is undefined and the centraliser is the dual numbers, whose only idempotents are $0$ and $e_t$; no nondegenerate pair commutes with $\tilde Q$. The eigenbasis has no limit at the Non-Radial pair.

## The Jordan Basis as a Peirce Basis

Let $B^2=0$ and $\vec Q\neq0$. Then $\tilde Q=Q_te_t+\vec Q$ with $\vec Q^2=0$. The pair used by the Jordan basis is defined ad hoc: it is a complete orthogonal pair with

$$
\vec Q\in\mathbb B_{+-},\qquad\text{equivalently}\qquad
\tilde\Pi_{\mathrm{id},++}\vec Q=\vec Q,\quad \vec Q\tilde\Pi_{\mathrm{id},--}=\vec Q,\quad
\tilde\Pi_{\mathrm{id},--}\vec Q=\vec Q\tilde\Pi_{\mathrm{id},++}=0.
$$

In terms of the root $\tilde\zeta=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$ the condition is

$$
\tilde\zeta^2=e_t,\qquad \tilde\zeta\vec Q=\vec Q,\qquad \vec Q\tilde\zeta=-\vec Q.
$$

**The pair is nondegenerate.** $\tilde\Pi_{\mathrm{id},++}\vec Q=\vec Q\neq0$ forces $\tilde\Pi_{\mathrm{id},++}\neq0$, and $\vec Q\tilde\Pi_{\mathrm{id},--}=\vec Q\neq0$ forces $\tilde\Pi_{\mathrm{id},--}\neq0$. The four corners are complex lines. The pair therefore carries a Peirce basis.

**The Jordan basis is that Peirce basis.** With the normalisation $\vec\Pi_{\mathrm{nil},+-}=\vec Q$ and with the canonical frame that selects the Hermitian pair of *The Jordan Basis of a Non-Radial Biquaternion*, §*The Canonical Frame*, the Peirce basis is the Jordan basis

$$
\mathcal J(\tilde Q)=(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--},\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}).
$$

The element reads

$$
\tilde Q=Q_t\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-}+Q_t\tilde\Pi_{\mathrm{id},--},
$$

so its coefficient matrix in the corner order is $J_2(Q_t)=\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}$.

**The freedom of the pair and of the frame.** The adapted pairs form the affine family

$$
\tilde\Pi_{\mathrm{id},++}(b)=\tilde\Pi_{\mathrm{id},++}(0)+b\vec Q,\qquad
\tilde\Pi_{\mathrm{id},--}(b)=\tilde\Pi_{\mathrm{id},--}(0)-b\vec Q,\qquad b\in\mathbb C,
$$

with roots $\tilde\zeta(b)=\tilde\zeta(0)+2b\vec Q$. All satisfy the compatibility conditions above. The Hermitian condition selects $b=0$ (*The Jordan Basis of a Non-Radial Biquaternion*, §*The Canonical Frame*). For a fixed pair the Peirce bases differ by the frame group; under a reciprocal rescaling by $\mu$ the coefficient matrix becomes $\begin{pmatrix}Q_t&\mu^{-1}\\0&Q_t\end{pmatrix}$, similar to $J_2(Q_t)$ by the diagonal similarity $\operatorname{diag}(1,\mu)$. The parameter $b$ leaves the coefficient matrix $J_2(Q_t)$ unchanged in the normalisation $\vec\Pi_{\mathrm{nil},+-}=\vec Q$. Neither choice changes the Jordan form.

## The Two Specialisations Compared

| aspect | Eigenbasis | Jordan basis |
|---|---|---|
| domain | $B^2\neq0$ | $B^2=0$, $\vec Q\neq0$ |
| pair | spectral pair of $\vec{Ζ}=-i\vec Q/B$ | an adapted pair, chosen |
| root | $\vec{Ζ}$, determined by $\tilde Q$ | $\tilde\zeta$ with $\tilde\zeta\vec Q=\vec Q$, $\vec Q\tilde\zeta=-\vec Q$, chosen |
| pair in $\mathbb C[\tilde Q]$ | yes | no; the centraliser is the dual numbers |
| Peirce matrix | $\operatorname{diag}(\lambda_+,\lambda_-)$ | $J_2(Q_t)$ |
| normalisation | chart or frame choice | canonical frame ($b=0$) and $\vec\Pi_{\mathrm{nil},+-}=\vec Q$ |
| remaining freedom | frame group $\mathbb C^\times$ | pair parameter $b\in\mathbb C$ and frame group |
| failure | $B^2=0$ | $\vec Q=0$: trivial pair, no Peirce basis |

**One theorem, two readings.** The Peirce basis theorem needs only a nondegenerate complete orthogonal pair. The eigenbasis and the Jordan basis are its two instances: the eigenvalues of the two idempotents are the two spectral readings, and the mixed generators are the same two nilpotents of the corner. The difference is that the Radial pair is determined by the element (through its root, a polynomial in $\tilde Q$), while the Non-Radial pair is not determined by the element and must be supplied as part of the data.

## The Central Elements and the Trivial Roots

At a central element ($\vec Q=0$ in $\Sigma_{10}$, the origin in $\Sigma_{00}$) the element is $Q_te_t$ and commutes with every idempotent. Every basis is admissible and none is selected. In Peirce terms the pair attached to the scalar element is the trivial one $(e_t,0)$ or $(0,e_t)$, with root $\pm e_t$; it is degenerate, one idempotent vanishes, two corners vanish, and no Peirce basis exists. Nondegenerate pairs exist (the algebra is not a division algebra), but the element distinguishes none of them. This is the same failure as at the two trivial roots $\pm e_t$ in *The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra*, §*The Degenerate Pair at $\pm e_t$*.

## Relation to the Peirce Basis at a Root and to the Special Decomposition

- **The closed forms at a root.** *The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra* gives explicit Peirce bases at every nontrivial root, in the two pure families. At the spectral root $\vec{Ζ}$ these closed forms give one representative of the Peirce torsor of the spectral pair; the eigenbasis is another representative in the normalisation of *The Eigenbasis of a Radial Biquaternion*. The two differ by the reciprocal rescaling and the normalisation.
- **The special decomposition.** *The Special Decomposition of a Biquaternion under a Peirce Basis* uses an arbitrary Hermitian root and its Peirce data to factorise every biquaternion with two unitaries and real non-negative coefficients. It is not a second construction of a spectral basis: it fixes no relation between the root and the element. The eigenbasis is the Peirce basis of the one root selected by the element, the spectral root. The two meet on the Hermitian positive semidefinite elements with $B^2\neq0$, as stated in that article's §*Relation to the Eigenbasis*.

## Summary

The eigenbasis and the Jordan basis are Peirce bases of two complete orthogonal pairs of idempotents. The pair is the root of $+1$; a pair is nondegenerate exactly when the root is not $\pm e_t$. The Radial pair is the spectral pair of $\vec{Ζ}=-i\vec Q/B$, lies in $\mathbb C[\tilde Q]$, commutes with $\tilde Q$, and yields the diagonal Peirce matrix $\operatorname{diag}(\lambda_+,\lambda_-)$. The Non-Radial pair is chosen adapted so that $\vec Q\in\mathbb B_{+-}$, equivalently $\tilde\zeta\vec Q=\vec Q$ and $\vec Q\tilde\zeta=-\vec Q$; with the normalisation $\vec\Pi_{\mathrm{nil},+-}=\vec Q$ it yields the single Peirce matrix $J_2(Q_t)$. The Peirce frame group accounts for the reciprocal rescaling in both cases; in the Jordan case the adapted pairs also form the affine family $\tilde\Pi_{\mathrm{id},++}(b)=\tilde\Pi_{\mathrm{id},++}(0)+b\vec Q$, selected at $b=0$ by the Hermitian condition. At the central elements the pair is the trivial one and no Peirce basis exists; every basis is admissible and none is selected.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ | a complete orthogonal pair of idempotents |
| $\mathbb B_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb B\tilde\Pi_{\mathrm{id},t}$ | the four Peirce corners |
| $\tilde\zeta=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$ | the root of $+1$ of the pair |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | the two mixed generators of a Peirce basis |
| $\vec{Ζ}=-i\vec Q/B$ | the spectral root of a Radial element |
| $b$ | the parameter of the affine family of adapted pairs |

## Further Reading

- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the complete pair, the corners and the corner rule.
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the definition, the existence theorem, the frame group and the matrix-unit reading.
- [The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra](the-peirce-basis-at-a-root-of-one-in-the-biquaternion-algebra.html), for the closed forms, the degeneracy at $\pm e_t$ and the transport.
- [The Special Decomposition of a Biquaternion under a Peirce Basis](the-special-decomposition-of-a-biquaternion-under-a-peirce-basis.html), for the arbitrary Hermitian root and the unitary factorisation.
- [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), for the eigenbasis, the normalisation and the spectral corners.
- [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), for the adapted frame, the canonical frame and the Jordan basis.
- [The Spectrum of a Biquaternion](the-spectrum-of-a-biquaternion.html), for the eigenvalues, the four strata and the spectral criterion.
- [The Centraliser in the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html), for the dual numbers on the defective part and the double centraliser.
- [The Semisimple–Nilpotent Split of a Biquaternion](the-semisimple-nilpotent-split-of-a-biquaternion.html), for the split read in the corner form.
- [Worked Examples of an Eigenbasis of a Biquaternion](worked-examples-of-an-eigenbasis-of-a-biquaternion.html), for the Radial computations.
- [Worked Examples of the Jordan Basis of a Non-Radial Biquaternion](worked-examples-of-the-jordan-basis-of-a-non-radial-biquaternion.html), for the Non-Radial computations.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the four strata and the two cones.
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995), for the identification of the biquaternion algebra with $M_2(\mathbb C)$.
