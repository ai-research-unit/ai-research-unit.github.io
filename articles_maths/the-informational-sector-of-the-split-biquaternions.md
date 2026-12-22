# __The Informational Sector of the Split Biquaternions__

## Introduction

This article computes the informational sector of the split-biquaternion algebra $\mathbb B_{\mathrm{spl}}=\mathbb C_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb H\cong\mathbb H\oplus\mathbb H$ with its tensor-product involution. It is the instance of the informational sector at the split-biquaternion algebra and the companion of [The Split-Biquaternion Material Sector](the-split-biquaternion-material-sector.html). The algebra is [Split-Biquaternion Algebra](split-biquaternion-algebra.html); the sector is the Hermitian subspace of [Split-Biquaternion Hermitian Subspace](split-biquaternion-hermitian-subspace.html); the involutions are [Split-Biquaternion Involution Lattice](split-biquaternion-involution-lattice.html). The general definitions are in [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html); the comparison instances are [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html) and [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html).

## The Algebra and Its Involution

Let $\mathbb C_{\mathrm{spl}}=\mathbb R\cdot1+\mathbb R\cdot j$ with $j^{2}=+1$ and split idempotents $e_{\pm}=\tfrac12(1\pm j)$. The split-biquaternion algebra is
$$
\mathbb B_{\mathrm{spl}}=\mathbb C_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb H\cong\mathbb H\oplus\mathbb H,\qquad \dim_{\mathbb R}\mathbb B_{\mathrm{spl}}=8,
$$
with quaternion units $e_t=1,\vec e_x,\vec e_y,\vec e_z$ commuting with $j$. The involution is the composite $\sigma={}^{\natural}\circ\overline{\ \cdot\ }$ of quaternion conjugation and split complex conjugation; it is a real-linear antiautomorphism with $\sigma^{2}=\mathrm{id}$. In the idempotent basis $\mathbb B_{\mathrm{spl}}\cong\mathbb H\oplus\mathbb H$, an element $x=x_{+}e_{+}+x_{-}e_{-}$ has
$$
\sigma(x_{+},x_{-})=(x_{-}^{\natural},x_{+}^{\natural}).
$$
The algebra carries zero divisors: $\sigma(x)x=0$ for $x=(0,x_{-})$, so $(\mathbb B_{\mathrm{spl}},\sigma)$ is not a real $\mathrm{C}^{*}$-algebra.

## The Informational Sector

Writing $\tilde Q=Q_te_t+\vec Q$ with $Q_\mu\in\mathbb C_{\mathrm{spl}}$, the fixed condition $\sigma(\tilde Q)=\tilde Q$ forces $Q_t$ real and $Q_x,Q_y,Q_z$ pure split imaginary. Hence
$$
\mathbb B_{\mathrm{spl}}^{+}=\{a e_t+j\vec q':a\in\mathbb R,\ \vec q'\in\mathbb R^{3}\},\qquad \dim_{\mathbb R}\mathbb B_{\mathrm{spl}}^{+}=4,
$$
with basis $e_t,j\vec e_x,j\vec e_y,j\vec e_z$. This is the Hermitian subspace $\mathbb B_{\Psi}$ of [Split-Biquaternion Hermitian Subspace](split-biquaternion-hermitian-subspace.html). Its complement is the material sector
$$
\mathbb B_{\mathrm{spl}}^{-}=\{a j e_t+\vec q:a\in\mathbb R,\ \vec q\in\mathbb R^{3}\},\qquad \dim_{\mathbb R}\mathbb B_{\mathrm{spl}}^{-}=4,
$$
treated in [The Split-Biquaternion Material Sector](the-split-biquaternion-material-sector.html). Under $\mathbb B_{\mathrm{spl}}\cong\mathbb H\oplus\mathbb H$, the sector is the set of conjugate pairs
$$
\mathbb B_{\mathrm{spl}}^{+}=\{(h,h^{\natural}):h=a+\vec q'\in\mathbb H\}.
$$

**It is not a subalgebra.** $(j\vec e_x)(j\vec e_y)=j^{2}\vec e_x\vec e_y=\vec e_z\notin\mathbb B_{\mathrm{spl}}^{+}$; the alternating product closes on $\mathbb B_{\mathrm{spl}}^{-}$:
$$
[\tilde Q_1,\tilde Q_2]=2\,\vec q_1\times\vec q_2\in\mathbb B_{\mathrm{spl}}^{-}\qquad(\tilde Q_i=a_i e_t+j\vec q_i).
$$

## The Jordan Algebra

The symmetrized product makes $\mathbb B_{\mathrm{spl}}^{+}$ a Jordan algebra. Under $\tilde Q=a e_t+j\vec q\ \leftrightarrow\ h=a+\vec q\in\mathbb H$ it is isomorphic, as a real Jordan algebra, to $\mathbb H$ with the symmetrized product $h\circ k=\tfrac12(hk+kh)$:
$$
(a+\vec q)\circ(b+\vec k)=(ab-\vec q\cdot\vec k)+(a\vec k+b\vec q).
$$
In particular the square is
$$
\tilde Q^{2}=(a^{2}-|\vec q|^{2})e_t+2a\,j\vec q,
$$
whose scalar part $a^{2}-|\vec q|^{2}$ takes either sign; the only idempotents of the sector are $0$ and $e_t$. The algebra is not formally real: $(a+\vec u)^{2}+(a-\vec u)^{2}=0$ whenever $a=|\vec u|$. The split-biquaternion norm restricts to the positive definite form $a^{2}+|\vec q|^{2}$ on $\mathbb B_{\mathrm{spl}}^{+}$; the indefinite form of signature $(1,3)$ is the Hermitian form $a^{2}-|\vec q|^{2}$.

## Positivity and the Absence of States

The finite-dimensional informational theory uses the positive cone $C_+=\{\sum_i y_i^{*}y_i\}$. For the split-biquaternion involution this cone is **all of the sector**: every $x=(h,h^{\natural})\in\mathbb B_{\mathrm{spl}}^{+}$ is a single square $y^{*}y$, with $y=(1,h^{\natural})\in\mathbb H\oplus\mathbb H$,
$$
y^{*}y=\sigma(y)y=(h,h^{\natural}).
$$
Consequently $C_+$ is not a proper cone ($C_+\cap(-C_+)=\mathbb B_{\mathrm{spl}}^{+}$), and every linear functional $f$ on $\mathbb B_{\mathrm{spl}}^{+}$ with $f(y^{*}y)\ge0$ for all $y$ satisfies $f(x)\ge0$ for all $x$ and therefore $f=0$. There is no nonzero positive functional, no state and no entropy on the split-biquaternion informational sector. The canonical trace $\tau(x)=4\,\operatorname{Re}h$ ($\tau(1)=4$) is not positive: $\tau(a e_t+j\vec q)=4a$ takes either sign on the sector. In particular $\mathbb B_{\mathrm{spl}}$ with this involution is not a real $\mathrm{C}^{*}$-algebra; the pair of sectors is a Jordan pair without a positivity structure.

## Comparison with the Biquaternion Sector

This is the split counterpart of the biquaternion case. The biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ has informational sector $\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$ with the positive semidefinite cone, trace $2\,\mathrm{Sc}$, Bloch-ball state space and entropy $S(\tilde\rho)=-2\,\mathrm{Sc}(\tilde\rho\log\tilde\rho)$; see [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). Replacing $\mathbb C$ by $\mathbb C_{\mathrm{spl}}$ changes the central scalar from imaginary ($i^{2}=-1$) to split ($j^{2}=+1$) and the invariant bilinear form from the Hermitian one to the split one; the sector keeps its dimension $4$ and its Jordan structure but loses the positive cone. The split-biquaternion *material* sector, by contrast, carries the positive definite norm $a^{2}+|\vec q|^{2}$ and a nontrivial stratification; see [The Split-Biquaternion Material Sector](the-split-biquaternion-material-sector.html). The two split-biquaternion sector theories thus meet: the informational sector is positive-cone-free, the material sector is norm-positive, and the split scalar is responsible for both.

## Complexification

$\mathbb B_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb C\cong(\mathbb C\oplus\mathbb C)\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)\oplus M_2(\mathbb C)$. The two quaternion halves complexify to two copies of the biquaternion algebra; the positivity of the biquaternion Hermitian sector belongs to the complexification, not to the split-biquaternion informational sector itself.

## Summary

The split-biquaternion algebra $\mathbb B_{\mathrm{spl}}=\mathbb C_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb H\cong\mathbb H\oplus\mathbb H$ with the tensor-product involution has informational sector $\mathbb B_{\mathrm{spl}}^{+}=\{a e_t+j\vec q'\}$ of real dimension $4$, basis $e_t,j\vec e_x,j\vec e_y,j\vec e_z$, image $\{(h,h^{\natural}):h\in\mathbb H\}$ in $\mathbb H\oplus\mathbb H$. It is a Jordan algebra isomorphic to $\mathbb H$ with the symmetrized product, has only the idempotents $0$ and $e_t$, is not formally real, and is not a subalgebra. The cone of sums $y^{*}y$ equals the whole sector, so the sector has no proper positive cone, no nonzero positive functional and no states; the canonical trace is not positive. The algebra is not a real $\mathrm{C}^{*}$-algebra. In contrast, the biquaternion informational sector has the positive semidefinite cone and the Bloch ball, and the split-biquaternion material sector carries the positive definite norm.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb C_{\mathrm{spl}}$ | split complex algebra, $j^{2}=+1$ |
| $\mathbb B_{\mathrm{spl}}=\mathbb C_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb H$ | split-biquaternion algebra, $\cong\mathbb H\oplus\mathbb H$ |
| $\sigma={}^{\natural}\circ\overline{\ \cdot\ }$ | the tensor-product involution |
| $\mathbb B_{\mathrm{spl}}^{+}=\mathbb B_{\Psi}$ | informational sector, $\{a e_t+j\vec q'\}$ |
| $\mathbb B_{\mathrm{spl}}^{-}=\mathbb B_{\Phi}$ | material sector, $\{a j e_t+\vec q\}$ |
| $C_+=\{\sum y^{*}y\}$ | not a proper cone; $C_+=\mathbb B_{\mathrm{spl}}^{+}$ |
| $\tau=4\,\operatorname{Re}$ | not positive on the sector |

## Further Reading

- [Split-Biquaternion Algebra](split-biquaternion-algebra.html). The algebra, idempotents and isomorphism $\mathbb H\oplus\mathbb H$.
- [Split-Biquaternion Hermitian Subspace](split-biquaternion-hermitian-subspace.html). The fixed space, its Jordan structure, idempotents and norm.
- [Split-Biquaternion Involution Lattice](split-biquaternion-involution-lattice.html). The four conjugations and their fixed spaces.
- [Split-Biquaternion Norm and Invertibility](split-biquaternion-norm-and-invertibility.html). The four forms and norms.
- [The Split-Biquaternion Material Sector](the-split-biquaternion-material-sector.html). The complementary sector, its positive definite norm and strata.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The complex companion with the positive semidefinite cone.
- [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html). The real-type split companion.
- [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). The general definitions.
