# __Forms on the Dual-Quaternion Algebra__

## Introduction

The quaternion inner product extends to a dual-number-valued bilinear form on the dual quaternion algebra. This article defines the bilinear and Hermitian forms, computes their radicals, and identifies the induced form on the quotient $\mathbb{H}$.

## Bilinear Forms

**Definition.** For $p=p_0+\varepsilon p_1$ and $q=q_0+\varepsilon q_1$, the **dual-number bilinear form** is
$$
\mathcal{B}(p,q)=B(p_0,q_0)+\varepsilon\bigl(B(p_1,q_0)+B(p_0,q_1)\bigr),
\qquad B(p,q)=\operatorname{Sc}(\bar p q).
$$

**Proposition.** $\mathcal{B}$ is a symmetric $\mathbb{R}$-bilinear form with values in $\mathbb{C}_{\mathrm{dln}}$. Its scalar part is $\mathcal{B}_0(p,q)=B(p_0,q_0)$, with radical $\varepsilon\mathbb{H}$; the full form $\mathcal{B}$ has no radical.

*Proof.* Symmetry and bilinearity follow from those of $B$. The scalar part vanishes for all $q$ iff $p_0=0$, i.e. $p\in\varepsilon\mathbb{H}$. For the full form, if $p=\varepsilon p_1\neq0$, choose $q_0$ with $B(p_1,q_0)\neq0$; then $\mathcal{B}(p,q)=\varepsilon B(p_1,q_0)\neq0$ because $\varepsilon c=0$ in $\mathbb{C}_{\mathrm{dln}}$ implies $c=0$. Hence the radical is zero.

**Proposition (the quotient form).** The form $\mathcal{B}$ induces on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon\mathbb{H}\cong\mathbb{H}$ the quaternion inner product $B$.

*Proof.* The induced form is the scalar part evaluated on representatives, which is $B(p_0,q_0)$.

## Hermitian Forms

**Definition.** With respect to the quaternion conjugation $c$, the **Hermitian form** is the dual-number-valued form
$$
H(p,q)=\tfrac12\bigl(p q^c+q p^c\bigr),
$$
which is symmetric and coincides with $\mathcal{B}$.

**Proposition.** The scalar part of $H(p,p)$ is $\langle p_0\rangle\ge0$, and $H(p,p)=0$ implies $p_0=0$. The radical of the scalar part is $\varepsilon\mathbb{H}$.

*Proof.* The diagonal is $H(p,p)=p p^c=\langle p_0\rangle+\varepsilon(p_1\bar p_0+p_0\bar p_1)$; its scalar part is $\langle p_0\rangle\ge0$, vanishing iff $p_0=0$.

## The Polar Form of the Norm

**Proposition.** The norm $\langle q\rangle=q q^c=H(q,q)$ is a quadratic form with values in $\mathbb{C}_{\mathrm{dln}}$; its polarisation is
$$
H(p,q)=\tfrac12\bigl(\langle p+q\rangle-\langle p\rangle-\langle q\rangle\bigr),
$$
and the scalar part of the associated bilinear form is the quaternion inner product.

*Proof.* Expand $\langle p+q\rangle=(p+q)(p+q)^c$; the cross terms are $pq^c+qp^c=2H(p,q)$.

## Summary

The bilinear form $\mathcal{B}(p,q)=B(p_0,q_0)+\varepsilon(B(p_1,q_0)+B(p_0,q_1))$ is symmetric with values in the dual numbers; its scalar part has radical $\varepsilon\mathbb{H}$ and the full form has no radical. The Hermitian form $H(p,q)=\tfrac12(pq^c+qp^c)$ has diagonal $\langle q\rangle$ with scalar part the quaternion norm, and is the polar form of the norm.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{B}(p,q)$ | Dual-number bilinear form |
| $\mathcal{B}_0(p,q)=B(p_0,q_0)$ | Scalar part, radical $\varepsilon\mathbb{H}$ |
| $H(p,q)=\tfrac12(pq^c+qp^c)$ | Hermitian form |
| $\langle q\rangle=H(q,q)$ | Norm |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- Max-Albert Knus, *Quadratic and Hermitian Forms over Rings* (Springer, 1991).
