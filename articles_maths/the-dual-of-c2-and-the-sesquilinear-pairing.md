# __The Dual of $\mathbb{C}^{2}$ and the Sesquilinear Pairing__

## Introduction

This article treats the dual space $(\mathbb C^{2})^{\ast}$, the dual basis, the natural pairing, the conjugate dual, the Hermitian identification of the space with its dual, and the transpose and adjoint of a linear map. The space is *The Complex Two-Dimensional Space*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{2}$*; the endomorphisms are *The Endomorphisms of $\mathbb{C}^{2}$*. The general theory is *Duality of Vector Spaces* and *Hermitian Forms*.

**The dual $(\mathbb C^{2})^{\ast}$ has complex dimension $2$, with dual basis $e^{1},e^{2}$; the Hermitian form identifies $\mathbb C^{2}$ with its conjugate dual and gives an adjoint on $\operatorname{End}_{\mathbb C}(\mathbb C^{2})$.**

## The Dual Space and the Pairing

**The dual consists of the complex-linear functionals; the evaluation pairing is nondegenerate.**

**Definition.** The **dual space** is $(\mathbb C^{2})^{\ast}=\operatorname{Hom}_{\mathbb C}(\mathbb C^{2},\mathbb C)$. The **dual basis** $e^{1},e^{2}$ is defined by $e^{j}(e_{k})=\delta_{j}^{k}$; the **natural pairing** is $\langle f,Q\rangle=f(Q)$.

**Proposition.** $(\mathbb C^{2})^{\ast}$ has complex dimension $2$; every functional is
$$
f=a_{1}e^{1}+a_{2}e^{2},\qquad f(Q)=a_{1}Q_{1}+a_{2}Q_{2}.
$$
The pairing is nondegenerate: if $f(Q)=0$ for all $Q$ then $f=0$.

*Proof.* A linear map from a vector space with basis $e_{1},e_{2}$ to $\mathbb C$ is determined by its values on the basis, and these two values can be prescribed arbitrarily; hence the dimension is $2$ and the formula follows. Nondegeneracy is clear by evaluating at $e_{1},e_{2}$.

**Definition (the conjugate dual).** The **conjugate dual** $\overline{(\mathbb C^{2})^{\ast}}$ is the space of conjugate-linear functionals $g:\mathbb C^{2}\to\mathbb C$; every such $g$ has the form $g(Q)=b_{1}\bar Q_{1}+b_{2}\bar Q_{2}$.

## The Hermitian Identification and the Adjoint

**The Hermitian form identifies $\mathbb C^{2}$ with the conjugate dual, and the adjoint is defined by $H(TQ,R)=H(Q,T^{\ast}R)$.**

**Theorem (the Hermitian identification).** The map
$$
\iota:\mathbb C^{2}\longrightarrow\overline{(\mathbb C^{2})^{\ast}},\qquad
\iota(V)(Q)=H(Q,V)
$$
is a conjugate-linear isomorphism; equivalently $Q\mapsto H(\cdot,Q)$ identifies $\mathbb C^{2}$ with its conjugate dual, and $Q\mapsto H(Q,\cdot)$ identifies the conjugate dual with $\mathbb C^{2}$.

*Proof.* $H(Q,V)=\sum Q_{j}\bar V_{j}$ is conjugate-linear in $V$, so $\iota$ is conjugate-linear; it is injective because $H(Q,V)=0$ for all $Q$ implies $V=0$ (take $Q=V$), and both spaces have complex dimension $2$.

**Definition (transpose and adjoint).** For $T\in\operatorname{End}_{\mathbb C}(\mathbb C^{2})$ the **transpose** $T^{\mathsf T}$ acts on $(\mathbb C^{2})^{\ast}$ by $(T^{\mathsf T}f)(Q)=f(TQ)$. The **adjoint** $T^{\ast}$ is the unique endomorphism with
$$
H(TQ,R)=H(Q,T^{\ast}R)\qquad(Q,R\in\mathbb C^{2}).
$$
In the standard basis, if $T$ has matrix $A$, then $T^{\ast}$ has matrix $A^{*}=\overline{A}^{\mathsf T}$.

*Proof.* For the transpose the displayed formula defines a linear functional; in the dual basis the matrix is the transpose. For the adjoint, the Hermitian form is nondegenerate so the map $R\mapsto H(TQ,R)$ is represented by a unique vector; solving $H(Q,S)=H(TQ,R)$ with $H$ the standard form gives $S=A^{*}R$, since $H(AQ,R)=(AQ)^{\mathsf T}\bar R=Q^{\mathsf T}A^{\mathsf T}\bar R=H(Q,\bar A^{\mathsf T}R)$. Uniqueness follows from nondegeneracy.

## Summary

- $(\mathbb C^{2})^{\ast}$ has complex dimension $2$ with dual basis $e^{1},e^{2}$; the evaluation pairing is nondegenerate.
- The Hermitian form identifies $\mathbb C^{2}$ with the conjugate dual via $V\mapsto H(\cdot,V)$.
- The transpose acts on the dual by $(T^{\mathsf T}f)(Q)=f(TQ)$; the adjoint is defined by $H(TQ,R)=H(Q,T^{\ast}R)$ and has matrix $A^{*}=\overline{A}^{\mathsf T}$.

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the space.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{2}$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c2.html), for $H$.
- [The Adjoint and the Spectral Theorem on $\mathbb{C}^{2}$](the-adjoint-and-the-spectral-theorem-on-c2.html), for the spectral theorem.
- *Duality of Vector Spaces*, for the general theory.
