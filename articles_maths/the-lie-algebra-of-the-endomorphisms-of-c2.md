# __The Lie Algebra of the Endomorphisms of $\mathbb{C}^{2}$__

## Introduction

This article treats the Lie algebra $\mathfrak{gl}_{2}(\mathbb C)$ of the endomorphisms of $\mathbb C^{2}$, the subalgebras $\mathfrak{sl}_{2}(\mathbb C)$, $\mathfrak u(2)$ and $\mathfrak{su}(2)$, the commutator, the trace form, the Killing form, and the basis $E,F,H$ of $\mathfrak{sl}_{2}$. The space is *The Complex Two-Dimensional Space*; the endomorphisms are *The Endomorphisms of $\mathbb{C}^{2}$*; the groups are *The Classical Groups of $\mathbb{C}^{2}$*. The general theory is *Lie Algebras* and *The Classical Lie Algebras*.

**$\mathfrak{gl}_{2}(\mathbb C)$ has complex dimension $4$; $\mathfrak{sl}_{2}(\mathbb C)$ has dimension $3$ and is simple; $\mathfrak u(2)$ has real dimension $4$ and $\mathfrak{su}(2)$ real dimension $3$. The trace form is nondegenerate, and $-\operatorname{tr}(AB)$ is positive definite on $\mathfrak u(2)$ and $\mathfrak{su}(2)$.**

## The Lie Algebras and Their Dimensions

**The bracket is the commutator; trace and conjugate transpose cut out the classical subalgebras.**

**Definition.** On $\operatorname{End}_{\mathbb C}(\mathbb C^{2})=\mathsf M_{2}(\mathbb C)$ the Lie bracket is $[A,B]=AB-BA$. The subalgebras are
$$
\mathfrak{gl}_{2}(\mathbb C)=\mathsf M_{2}(\mathbb C),\quad
\mathfrak{sl}_{2}(\mathbb C)=\{A:\operatorname{tr}A=0\},\quad
\mathfrak u(2)=\{A:A^{*}=-A\},\quad
\mathfrak{su}(2)=\{A\in\mathfrak u(2):\operatorname{tr}A=0\}.
$$

**Proposition (dimensions).** Over $\mathbb C$, $\dim\mathfrak{gl}_{2}=4$ and $\dim\mathfrak{sl}_{2}=3$; over $\mathbb R$, $\dim\mathfrak u(2)=4$ and $\dim\mathfrak{su}(2)=3$. These are the Lie algebras of $\mathrm{GL}_{2}(\mathbb C)$, $\mathrm{SL}_{2}(\mathbb C)$, $\mathrm U(2)$ and $\mathrm{SU}(2)$.

*Proof.* $\mathsf M_{2}(\mathbb C)$ has complex dimension $4$, and the trace condition cuts it to $3$. In $\mathfrak u(2)$ the diagonal is purely imaginary ($2$ parameters) and the off-diagonal pair gives $2$ real parameters, so the real dimension is $4$; the trace condition cuts one, giving $3$.

## The Basis of $\mathfrak{sl}_{2}$ and the Trace Form

**The algebra $\mathfrak{sl}_{2}$ has the standard basis $E,F,H$ with $[H,E]=2E$, $[H,F]=-2F$, $[E,F]=H$; the trace form is nondegenerate and the Killing form is a multiple of it.**

**Proposition (the standard basis).** The matrices
$$
E=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
F=\begin{pmatrix}0&0\\1&0\end{pmatrix},\qquad
H=\begin{pmatrix}1&0\\0&-1\end{pmatrix}
$$
form a basis of $\mathfrak{sl}_{2}(\mathbb C)$ and satisfy
$$
[H,E]=2E,\qquad [H,F]=-2F,\qquad [E,F]=H.
$$

*Proof.* Direct matrix multiplication.

**Proposition (trace form and compact real forms).** The form $(A,B)\mapsto\operatorname{tr}(AB)$ is symmetric, invariant and nondegenerate on $\mathfrak{gl}_{2}(\mathbb C)$ and $\mathfrak{sl}_{2}(\mathbb C)$. On $\mathfrak u(2)$ and $\mathfrak{su}(2)$ the form $(A,B)\mapsto-\operatorname{tr}(AB)$ is positive definite; hence $\mathfrak u(2)$ and $\mathfrak{su}(2)$ are compact real forms. The Killing form of $\mathfrak{sl}_{2}$ is $4\operatorname{tr}(AB)$.

*Proof.* Nondegeneracy follows by testing against matrix units $E_{ji}$; for $A\in\mathfrak u(2)$ we have $A^{*}=-A$ and $-\operatorname{tr}(A^{2})=\operatorname{tr}(A^{*}A)=\sum\lvert A_{ij}\rvert^{2}>0$ for $A\neq0$. The Killing form computation is standard in dimension $2$ and gives the factor $4$.

## Summary

- $\mathfrak{gl}_{2}(\mathbb C)$ has complex dimension $4$, $\mathfrak{sl}_{2}(\mathbb C)$ dimension $3$, $\mathfrak u(2)$ real dimension $4$, $\mathfrak{su}(2)$ real dimension $3$.
- $\mathfrak{sl}_{2}$ has basis $E,F,H$ with $[H,E]=2E$, $[H,F]=-2F$, $[E,F]=H$.
- The trace form is nondegenerate and invariant; $-\operatorname{tr}(AB)$ is positive definite on the compact forms $\mathfrak u(2)$ and $\mathfrak{su}(2)$.

## Further Reading

- [The Endomorphisms of $\mathbb{C}^{2}$](the-endomorphisms-of-c2.html), for the algebra.
- [The Classical Groups of $\mathbb{C}^{2}$](the-classical-groups-of-c2.html), for the groups.
- [$\mathbb{C}^{2}$ as the Defining Representation of $\mathsf{M}_{2}(\mathbb{C})$](c2-as-the-defining-representation-of-m2c.html), for the representation.
- *Lie Algebras*, for the general theory.
