# __Two-Sided Operators on the Dual-Quaternion Algebra__

## Introduction

The left and right multiplications by an element carry adjoints with respect to the Hermitian form, and their combinations give the two-sided action by conjugation. This article records the adjoints, the two-sided action and the kernels on the radical.

## The Operators and Their Adjoints

**Definition.** For $p\in\mathbb{C}_{\mathrm{dln}}\mathbb{H}$, the operators are
$$
L_p(q)=pq,\qquad R_p(q)=qp.
$$

**Proposition.** With respect to the Hermitian form $\mathcal{B}(q,r)=\operatorname{Sc}(q^c r)$, the adjoints are
$$
L_p^\ast=L_{p^c},\qquad R_p^\ast=R_{p^c}.
$$

*Proof.* $\mathcal{B}(L_pq,r)=\operatorname{Sc}((pq)^c r)=\operatorname{Sc}(q^c p^c r)=\mathcal{B}(q,L_{p^c}r)$. Similarly $\mathcal{B}(R_pq,r)=\operatorname{Sc}((qp)^c r)=\operatorname{Sc}(p^c q^c r)=\operatorname{Sc}(q^c p^c r)=\mathcal{B}(q,R_{p^c}r)$.

**Corollary.** $L_p$ and $R_p$ are self-adjoint when $p^c=p$, and they commute:
$$
L_pR_q=R_qL_p.
$$

*Proof.* Both sides send $r$ to $prq$.

## The Two-Sided Action

**Definition.** For invertible $p$, the **two-sided action** is
$$
\Phi_p(q)=pqp^{-1}.
$$

**Proposition.** $\Phi_p$ is an $\mathbb{R}$-algebra automorphism with inverse $\Phi_{p^{-1}}$; the map $p\mapsto\Phi_p$ is a group homomorphism from $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ to $\operatorname{Aut}_{\mathbb{R}}(\mathbb{C}_{\mathrm{dln}}\mathbb{H})$.

*Proof.* Conjugation by $p$ preserves products and the unit and is invertible; composition is multiplication.

**Proposition (the Lie algebra).** The infinitesimal two-sided action is the inner derivation
$$
\operatorname{ad}_x(q)=xq-qx,\qquad x\in \mathbb{C}_{\mathrm{dln}}\mathbb{H};
$$
the kernel of $\operatorname{ad}$ is the center $\mathbb{R}[\varepsilon]$.

*Proof.* Differentiate $p(t)qp(t)^{-1}$ at $t=0$ with $p(0)=1$ and $\dot p(0)=x$: the derivative is $xq-qx$. An element commutes with every $q$ exactly when it lies in the center, which is $\mathbb{R}[\varepsilon]$ because the center of $\mathbb{H}$ is $\mathbb{R}$.

## Kernels on the Radical

**Proposition.** For $p=p_0+\varepsilon p_1$ and $x=\varepsilon q_1\in\varepsilon\mathbb{H}$,
$$
L_p(x)=\varepsilon p_0q_1,\qquad R_p(x)=\varepsilon q_1p_0.
$$
If $p_0\neq0$, both maps are invertible on $\varepsilon\mathbb{H}$. If $p_0=0$, both vanish on $\varepsilon\mathbb{H}$.

*Proof.* $\varepsilon^2=0$ gives the formulas; multiplication by $p_0$ on the left and right of $\mathbb{H}$ is invertible exactly when $p_0\neq0$.

**Corollary.** For invertible $p$, the two-sided action $\Phi_p$ preserves the radical $\varepsilon\mathbb{H}$ and acts on it by the quaternion conjugation $q_1\mapsto p_0q_1p_0^{-1}$.

*Proof.* $\Phi_p(\varepsilon q_1)=p(\varepsilon q_1)p^{-1}=\varepsilon p_0q_1p_0^{-1}$.

## Summary

The left and right multiplications satisfy $L_p^\ast=L_{p^c}$ and $R_p^\ast=R_{p^c}$ for the Hermitian form, and they commute. The two-sided action $\Phi_p(q)=pqp^{-1}$ has Lie algebra the inner derivations $\operatorname{ad}_x$ with kernel the center $\mathbb{R}[\varepsilon]$; on the radical it acts by $p_0q_1p_0^{-1}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $L_p$, $R_p$ | Left and right multiplication |
| $\mathcal{B}(q,r)=\operatorname{Sc}(q^c r)$ | Hermitian form |
| $\Phi_p(q)=pqp^{-1}$ | Two-sided action |
| $\operatorname{ad}_x(q)=xq-qx$ | Inner derivation |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
