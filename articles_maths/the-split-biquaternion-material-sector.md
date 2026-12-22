# __The Split-Biquaternion Material Sector__

## Introduction

The split-biquaternion algebra $\mathbb B_{\mathrm{spl}}=\mathbb C_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb H$ is the tensor product of the split complex algebra with the quaternions; equivalently it is $\mathbb H\oplus\mathbb H$ via the idempotents of $\mathbb C_{\mathrm{spl}}$. With the involution combining split conjugation and quaternion conjugation, both the material and the informational sectors have real dimension four and their algebra norm restricts to the same positive definite quadratic form. The four strata are therefore controlled entirely by the discriminant: the regular-radial and regular-non-radial strata are non-empty, the non-regular-radial stratum is empty, and the non-regular-non-radial stratum is the origin. This is the contrast with the biquaternion case, where $N$ is indefinite on the material sector and all four strata occur.

**Conventions.** $\mathbb C_{\mathrm{spl}}=\mathbb R\cdot1+\mathbb R\cdot j$ with $j^{2}=+1$; the split idempotents are $e_{\pm}=\tfrac12(1\pm j)$, $e_+^{2}=e_+$, $e_-^{2}=e_-$, $e_+e_-=0$, $e_++e_-=1$. The algebra is $\mathbb B_{\mathrm{spl}}=\mathbb C_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb H$, with quaternion units $e_t=1,\vec e_x,\vec e_y,\vec e_z$ satisfying $\vec e_x^{2}=\vec e_y^{2}=\vec e_z^{2}=-e_t$ and commuting with $j$. The quaternion conjugation ${}^{\natural}$ flips the quaternion vector part and fixes the scalar part and the split coefficients; the split conjugation flips $j$ and fixes the quaternion units. The involution is
$$
\sigma={}^{\natural}\circ\overline{\ \cdot\ }:\qquad \sigma(\tilde Q_1\tilde Q_2)=\sigma(\tilde Q_2)\sigma(\tilde Q_1),
$$
the tensor product of quaternion conjugation and split conjugation. The algebra norm is the quaternionic norm with split complex coefficients,
$$
N(\tilde Q)=\tilde Q\,\tilde Q^{\natural}=\sum_{\mu\in\{t,x,y,z\}}Q_\mu^{2},\qquad Q_\mu\in\mathbb C_{\mathrm{spl}}.
$$

## The Two Sectors

Writing $\tilde Q=Q_te_t+\vec Q$, the anti-fixed condition $\sigma(\tilde Q)=-\tilde Q$ forces the scalar coefficient $Q_t$ to be pure split, $Q_t=a j$ with $a\in\mathbb R$, and the vector coefficients $Q_x,Q_y,Q_z$ to be real. Hence
$$
A^{-}=\{aj e_t+\vec q:a\in\mathbb R,\ \vec q\in\mathbb R^3\}.
$$
The fixed condition $\sigma(\tilde Q)=\tilde Q$ forces $Q_t$ to be real and the vector coefficients to be pure split: $Q_i=j q'_i$ with $q'_i\in\mathbb R$. Hence
$$
A^{+}=\{ae_t+j\vec q':a\in\mathbb R,\ \vec q'\in\mathbb R^3\}.
$$
Both sectors have dimension four. The split idempotent basis gives the isomorphism $\mathbb B_{\mathrm{spl}}\cong\mathbb H\oplus\mathbb H$. An element of $A^{-}$ corresponds to $(Q_+,Q_-)=(a+u,-a+u)$ with $u$ the imaginary quaternion of components $\vec q$; equivalently $Q_-=-\bar Q_+$.

## The Norm on the Sectors

For $\tilde Q=Q_te_t+\vec Q$, the norm is the split complex number
$$
N(\tilde Q)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}.
$$
On $A^{-}$ one has $Q_t=aj$ and $Q_i\in\mathbb R$, so $Q_t^{2}=a^{2}j^{2}=a^{2}$ and
$$
N(aj e_t+\vec q)=a^{2}+|\vec q|^{2},
$$
which is real, positive definite, and vanishes only at $0$. On $A^{+}$ one has $Q_t=a\in\mathbb R$ and $Q_i=js_i$, so $Q_i^{2}=s_i^{2}$ and
$$
N(ae_t+j\vec q')=a^{2}+|\vec q'|^{2},
$$
again positive definite. Thus the split-biquaternion norm is anisotropic on each sector even though, on the full algebra, it takes split-complex values and is not positive definite in the real sense.

**The norm in the idempotent basis.** If $\tilde Q=\tilde Q_+e_+ + \tilde Q_-e_-$, then $N(\tilde Q)=|\tilde Q_+|^{2}e_+ + |\tilde Q_-|^{2}e_-$ where $|\cdot|$ is the quaternion norm. On $A^{-}$ one has $|\tilde Q_+|^{2}=|\tilde Q_-|^{2}=a^{2}+|\vec q|^{2}$, so the two coefficients of the split complex norm are equal and $N$ is the real scalar $a^{2}+|\vec q|^{2}$.

## The Reduced Polynomial and the Discriminant

The algebra is $\mathbb H\oplus\mathbb H$, so the reduced polynomial of an element is the product of the reduced polynomials of its two quaternion components. For $\tilde Q\in A^{-}$ with $\tilde Q_+=a+u$ and $\tilde Q_-=-a+u$, where $a\in\mathbb R$ and $u$ is an imaginary quaternion of norm $r=|\vec q|$, the two quaternion norms are both $N=a^{2}+r^{2}$, and
$$
\chi_{\tilde Q}(\eta)
=(\eta^{2}-2a\eta+N)(\eta^{2}+2a\eta+N)
=\eta^{4}+2(r^{2}-a^{2})\eta^{2}+(a^{2}+r^{2})^{2}.
$$
Its roots are $a\pm ir$ and $-a\pm ir$. The discriminant is
$$
\Delta(\tilde Q)=\prod_{i<j}(r_i-r_j)^{2}=4096\,a^{4}r^{4}(a^{2}+r^{2})^{2}.
$$
Hence $\Delta(\tilde Q)=0$ if and only if $a=0$ or $r=0$ (the factor $a^{2}+r^{2}$ vanishes only at $\tilde Q=0$).

## The Strata

Combining $N=a^{2}+r^{2}$ and $\Delta=4096\,a^{4}r^{4}(a^{2}+r^{2})^{2}$, we obtain:

| stratum | conditions on $(a,r)$ | geometric description |
| --- | --- | --- |
| $\Sigma_{11}^{-}$ | $a\neq0$, $r\neq0$ | the generic open set |
| $\Sigma_{10}^{-}$ | $(a,r)\neq(0,0)$ and $a=0$ or $r=0$ | union of the split line $\mathbb R\,je_t\setminus\{0\}$ and the vector space $\mathbb R^3\setminus\{0\}$ |
| $\Sigma_{01}^{-}$ | $N=0$, $\Delta\neq0$ | empty |
| $\Sigma_{00}^{-}$ | $N=0$, $\Delta=0$ | $\{0\}$ |

Thus the material sector has non-zero regular-non-radial elements (the pure split scalar $aje_t$ and the pure vectors $\vec q$), but no non-regular radial elements; the only non-regular non-radial element is $0$. The four potency classes of the degree-two theorem do not apply here because the reduced polynomial is quartic; the strata are still defined by the same two predicates $N\neq0$ and $\Delta\neq0$.

## Products and the Lie Structure

The product of two elements $\tilde Q_1=aj e_t+\vec q_1$, $\tilde Q_2=bj e_t+\vec q_2$ of $A^{-}$ is
$$
\tilde Q_1\tilde Q_2=(aj e_t)(bj e_t)+(aj e_t)\vec q_2+\vec q_1(bj e_t)+\vec q_1\vec q_2
=ab e_t+j(a\vec q_2+b\vec q_1)+\vec q_1\vec q_2.
$$
Since $\vec q_1\vec q_2=-\vec q_1\cdot\vec q_2+\vec q_1\times\vec q_2$, this is
$$
\tilde Q_1\tilde Q_2=(ab-\vec q_1\cdot\vec q_2)e_t+j(a\vec q_2+b\vec q_1)+\vec q_1\times\vec q_2.
$$
The scalar part $(ab-\vec q_1\cdot\vec q_2)e_t$ is real and lies in $A^{+}$; the term $j(a\vec q_2+b\vec q_1)$ is pure split in the vector coefficient and also lies in $A^{+}$; the term $\vec q_1\times\vec q_2$ is a real vector and lies in $A^{-}$. Thus $A^{-}$ is not a subalgebra. For $\tilde Q_1=aj e_t+\vec q_1$ and $\tilde Q_2=bj e_t+\vec q_2$ one has $[\tilde Q_1,\tilde Q_2]=2\vec q_1\times\vec q_2$; the split scalar $je_t$ is central, and the material Lie algebra is $\mathbb R\,je_t\oplus\mathfrak{so}(3)$ with the cross-product bracket on the vector part.

## Summary

For $\mathbb B_{\mathrm{spl}}=\mathbb C_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb H$ with the tensor-product involution, $A^{-}=\{aj e_t+\vec q\}$ and $A^{+}=\{ae_t+j\vec q'\}$ are both four-dimensional. The algebra norm restricts on either sector to the positive definite quadratic form $a^{2}+|\vec q|^{2}$ (respectively $a^{2}+|\vec q'|^{2}$). On $A^{-}$ the reduced polynomial is $\eta^{4}+2(r^{2}-a^{2})\eta^{2}+(a^{2}+r^{2})^{2}$ with discriminant $4096\,a^{4}r^{4}(a^{2}+r^{2})^{2}$, so $\Delta=0$ exactly when $a=0$ or $r=0$. The strata are $\Sigma_{11}^{-}=\{a\neq0,r\neq0\}$, $\Sigma_{10}^{-}=\{a=0\text{ or }r=0,\ (a,r)\neq(0,0)\}$, $\Sigma_{01}^{-}=\varnothing$, $\Sigma_{00}^{-}=\{0\}$. The product of two material elements has components in both sectors; the commutator of the vector parts closes as the cross product.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb C_{\mathrm{spl}}$ | split complex algebra, $j^{2}=+1$ |
| $e_{\pm}=\tfrac12(1\pm j)$ | split idempotents |
| $A^{-}$ | $\{aj e_t+\vec q\}$ |
| $A^{+}$ | $\{ae_t+j\vec q'\}$ |
| $N$ | quaternionic norm with split complex coefficients |
| $\Delta$ | discriminant of the reduced quartic polynomial |

## Further Reading
- [The Informational Sector of the Split Biquaternions](the-informational-sector-of-the-split-biquaternions.html). The complementary informational sector.
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The derivation of $A^{-}$ from $A^{+}$.

- [Split-Biquaternion Algebra](split-biquaternion-algebra.html). The algebra, idempotents and isomorphism $\mathbb H\oplus\mathbb H$.
- [Split-Biquaternion Norm and Invertibility](split-biquaternion-norm-and-invertibility.html). The four forms and norms.
- [The Biquaternion Material Sector](the-biquaternion-material-sector.html). The complex companion.
- [The Matrix Algebras Material Sector](the-matrix-algebras-material-sector.html). The matrix family.
- [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html). The general definitions.
