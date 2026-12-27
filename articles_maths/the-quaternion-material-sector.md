# __The Quaternion Material Sector__

## Introduction

The quaternion algebra $\mathbb H$ with quaternion conjugation is the smallest case of the material-sector theory. Its material sector is the imaginary quaternions, a three-dimensional space on which the algebra norm is positive definite and the reduced polynomial has no non-zero real root; consequently the four strata collapse to two, with no non-zero nilpotents and no non-trivial idempotents. This article records the instance and the explicit products.

**Conventions.** $\mathbb H=\mathbb R e_t+\mathbb R\vec e_x+\mathbb R\vec e_y+\mathbb R\vec e_z$ with $\vec e_x^{2}=\vec e_y^{2}=\vec e_z^{2}=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically. The involution $\sigma$ is quaternion conjugation $\tilde q\mapsto\tilde q^{\natural}=q_te_t-q_x\vec e_x-q_y\vec e_y-q_z\vec e_z$. The algebra norm is $N(\tilde q)=q_t^{2}+q_x^{2}+q_y^{2}+q_z^{2}$.

## The Two Sectors

The fixed and anti-fixed subspaces of $\sigma$ are
$$
\mathbb H^{+}=\mathbb R e_t,\qquad \mathbb H^{-}=\mathbb R\vec e_x+\mathbb R\vec e_y+\mathbb R\vec e_z=\operatorname{Im}\mathbb H.
$$
Thus $A^{+}$ is the scalar line and $A^{-}$ the imaginary vectors, each of dimension $1$ and $3$. The plain product of two imaginary quaternions is
$$
xy=-\langle x,y\rangle e_t+x\times y,
$$
with scalar part $-\langle x,y\rangle$ and vector part the cross product $x\times y$. For $x\in A^{-}$ the square is
$$
x^{2}=-|x|^{2}e_t.
$$

## The Forms and the Strata

On $A^{-}$ one has
$$
N(x)=|x|^{2}>0\quad(x\neq0),\qquad P(x)=-|x|^{2}=-N(x),\qquad \tau(x)=0,\qquad \Delta(x)=-4|x|^{2}.
$$
Hence the strata are
$$
\Sigma_{11}^{-}=\operatorname{Im}\mathbb H\setminus\{0\},\qquad
\Sigma_{00}^{-}=\{0\},\qquad
\Sigma_{10}^{-}=\Sigma_{01}^{-}=\varnothing.
$$
Every non-zero element of $A^{-}$ is apotent: no central scalar multiple can be nilpotent, idempotent or unipotent, because the roots of $\eta^{2}+|x|^{2}$ are $\pm i|x|$ with non-zero imaginary part. There are no non-zero nilpotents and no non-zero idempotents in $A^{-}$. Since $\mathbb H$ is a division algebra, its only idempotents are $0$ and $e_t$, both fixed by $\sigma$ and hence in $A^{+}$; no scalar multiple of a non-trivial idempotent is anti-fixed, so there are no scaled idempotents in $A^{-}$ either.

The definite form $H$ restricted to $\operatorname{Im}\mathbb H$ is the Euclidean square $|x|^{2}=N(x)$; the two forms $H$ and $N$ coincide on this sector, and the opposite form is $P=-H=-N$. The Krein companion of $H$ and quaternion conjugation exists already on $\mathbb H$ and has signature $(1,3)$ on the full algebra, but on the material sector it restricts to $-H=-N$ and adds no independent geometry; the biquaternion case of the same construction is [The Krein Form and the Fundamental Symmetry](the-krein-form-and-the-fundamental-symmetry.html).

## Comparison with the Biquaternion Material Sector

| feature | quaternion $\mathbb H^{-}$ | biquaternion $\mathbb B_\Phi$ |
| --- | --- | --- |
| real dimension | $3$ | $4$ |
| $N$ | positive definite | indefinite signature $(3,1)$ |
| $\Delta$ | $-4|x|^{2}$ | $-4|\vec q|^{2}$ |
| $\Sigma_{11}$ | $\operatorname{Im}\mathbb H\setminus\{0\}$ | generic open set |
| $\Sigma_{10}$ | empty | punctured line $\mathbb R\,ie_t$ |
| $\Sigma_{01}$ | empty | punctured light cone |
| $\Sigma_{00}$ | $\{0\}$ | $\{0\}$ |

The quaternion case is the definite instance of the general definitions; the biquaternion case is the indefinite one with all four strata. The detailed biquaternion table is [The Four Strata in the Biquaternion Algebra](material-theory-four-strata-of-n-regularity-and-radiality.html).

## Summary

For $\mathbb H$ with quaternion conjugation, $A^{+}=\mathbb R e_t$ and $A^{-}=\operatorname{Im}\mathbb H$. On $A^{-}$, $N=|x|^{2}$, $\Delta=-4|x|^{2}$, and the strata are $\Sigma_{11}^{-}=\operatorname{Im}\mathbb H\setminus\{0\}$, $\Sigma_{00}^{-}=\{0\}$, with the other two empty. The product of two imaginary quaternions is $-\langle x,y\rangle+x\times y$; there are no non-zero idempotents, no non-zero nilpotents, and every non-zero element is apotent.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb H$ | quaternion algebra |
| $\mathbb H^{-}$ | imaginary quaternions |
| $N$ | quaternion norm |
| $\Delta=-4|x|^{2}$ | discriminant on the material sector |

## Further Reading
- [The Informational Sector of the Quaternions](the-informational-sector-of-the-quaternions.html). The complementary informational sector.
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The derivation of $A^{-}$ from $A^{+}$.

- [Quaternion Algebra](quaternion-algebra.html). The algebra and its product.
- [The Four Strata of N-Regularity and Radiality](the-four-strata-of-n-regularity-and-radiality.html). The general definitions.
- [The Strata on a Material Sector](the-strata-on-a-material-sector.html). Restrictions and non-emptiness.
- [The Biquaternion Material Sector](the-biquaternion-material-sector.html). The indefinite companion.
