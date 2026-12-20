# __The Lie Algebra of the Endomorphisms of $\mathbb{C}^{3}$__

## Introduction

This article treats the Lie algebra $\mathfrak{gl}_{3}(\mathbb{C})$ of the endomorphisms of $\mathbb{C}^{3}$, its subalgebras $\mathfrak{sl}_{3}(\mathbb{C})$, $\mathfrak{u}(3)$, $\mathfrak{su}(3)$, the commutator, the trace form and the Killing form. The space is *The Complex Three-Dimensional Space*; the endomorphisms are *The Endomorphisms of $\mathbb{C}^{3}$*; the groups are *The Classical Groups of $\mathbb{C}^{3}$*. The general theory is *Lie Algebras* and *The Classical Lie Algebras*.

**The endomorphisms of $\mathbb{C}^{3}$ form the complex Lie algebra $\mathfrak{gl}_{3}(\mathbb{C})$ of complex dimension $9$; the traceless part is $\mathfrak{sl}_{3}(\mathbb{C})$ of dimension $8$, the unitary part is the real Lie algebra $\mathfrak{u}(3)$ of real dimension $9$, and its traceless part is $\mathfrak{su}(3)$ of real dimension $8$.**

## The Lie Algebras

**The Lie bracket is the commutator; trace and conjugate transpose cut out the classical subalgebras.**

**Definition.** On $\operatorname{End}_{\mathbb C}(\mathbb C^{3})=\mathsf M_{3}(\mathbb C)$ the Lie bracket is $[A,B]=AB-BA$. The subalgebras are
$$
\mathfrak{gl}_{3}(\mathbb C)=\mathsf M_{3}(\mathbb C),\quad
\mathfrak{sl}_{3}(\mathbb C)=\{A:\operatorname{tr}A=0\},\quad
\mathfrak{u}(3)=\{A:A^{*}=-A\},\quad
\mathfrak{su}(3)=\{A\in\mathfrak u(3):\operatorname{tr}A=0\}.
$$

**Proposition (dimensions).** Over $\mathbb C$, $\dim\mathfrak{gl}_{3}=9$ and $\dim\mathfrak{sl}_{3}=8$; over $\mathbb R$, $\dim\mathfrak u(3)=9$ and $\dim\mathfrak{su}(3)=8$. These are the Lie algebras of $\mathrm{GL}_{3}(\mathbb C)$, $\mathrm{SL}_{3}(\mathbb C)$, $\mathrm{U}(3)$ and $\mathrm{SU}(3)$.

*Proof.* Matrices in $\mathsf M_{3}(\mathbb C)$ form a $9$-dimensional complex space; the trace is one linear condition, giving $8$. The condition $A^{*}=-A$ fixes the diagonal to be purely imaginary and the off-diagonal entries in pairs, giving $3+3=6$ real off-diagonal parameters plus $3$ imaginary diagonal parameters $=9$; the trace adds one real condition, giving $8$.

## Trace Form and Killing Form

**The trace form $\operatorname{tr}(AB)$ is nondegenerate on $\mathfrak{gl}_{3}$ and on $\mathfrak{sl}_{3}$; the Killing form is a nonzero multiple of the trace form on $\mathfrak{sl}_{3}$.**

**Proposition.** The bilinear form $(A,B)\mapsto\operatorname{tr}(AB)$ is symmetric, invariant and nondegenerate on $\mathfrak{gl}_{3}(\mathbb C)$ and on $\mathfrak{sl}_{3}(\mathbb C)$. On the real forms $\mathfrak u(3)$ and $\mathfrak{su}(3)$ the form $(A,B)\mapsto-\operatorname{tr}(AB)$ is positive definite, so $\mathfrak u(3)$ and $\mathfrak{su}(3)$ are compact real forms.

*Proof.* Nondegeneracy follows because $\operatorname{tr}(AB)=0$ for all $B$ implies $A=0$, choosing $B=E_{ji}$; positivity on $\mathfrak u(3)$ follows by writing $A=-A^{*}$ and computing $-\operatorname{tr}(A^{2})=\operatorname{tr}(A^{*}A)=\sum_{i,j}\lvert A_{ij}\rvert^{2}>0$ for $A\neq0$. On the simple algebra $\mathfrak{sl}_{3}$ the Killing form is proportional to the trace form by Cartan's criterion, and $\mathfrak u(3)=\mathfrak{su}(3)\oplus\mathbb R\,iI_{3}$.

## Summary

- $\mathfrak{gl}_{3}(\mathbb C)$ has complex dimension $9$; $\mathfrak{sl}_{3}(\mathbb C)$ has dimension $8$; they are the Lie algebras of $\mathrm{GL}_{3}$ and $\mathrm{SL}_{3}$.
- $\mathfrak u(3)$ has real dimension $9$ and $\mathfrak{su}(3)$ has real dimension $8$; they are compact real forms.
- The trace form is nondegenerate and invariant; $-\operatorname{tr}(AB)$ is positive definite on $\mathfrak u(3)$ and $\mathfrak{su}(3)$.

## Further Reading

- [The Endomorphisms of $\mathbb{C}^{3}$](the-endomorphisms-of-c3.html), for the algebra.
- [The Classical Groups of $\mathbb{C}^{3}$](the-classical-groups-of-c3.html), for the groups.
- [$\mathbb{C}^{3}$ as the Defining Representation of $\mathsf{M}_{3}(\mathbb{C})$](c3-as-the-defining-representation-of-m3c.html), for the representation.
- *Lie Algebras*, for the general theory.
