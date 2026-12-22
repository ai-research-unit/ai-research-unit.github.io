# __The Material Sector of a C*-Algebra__

## Introduction

Let $A$ be a $\mathrm{C}^{*}$-algebra, not necessarily finite-dimensional and not necessarily unital. This article treats the anti-fixed sector $A^{-}=\{a\in A:a^{*}=-a\}$ of its involution, the structure it carries, the positivity and idempotent statements, the borrowed states and spectrum, and the limits of the finite-dimensional package. The general algebra is [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html); the involution algebra is [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html) and [The Self-Adjoint Part of an Algebra](the-self-adjoint-part-of-an-algebra.html); the unrestricted table is [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html).

**Conventions.** $A$ is a $\mathrm{C}^{*}$-algebra with isometric involution ${}^{*}$, $A^{+}=\{a:a^{*}=a\}$, $A^{-}=\{a:a^{*}=-a\}$, $C_+=\{a\in A^{+}:a=b^{*}b\ \text{for some }b\}=\{a\in A^{+}:\sigma(a)\subseteq[0,\infty)\}$, and the symmetrized product is $a\bullet b=\tfrac12(ab+ba)$. Where a unit is needed, $A$ is replaced by its unitization.

## The Decomposition

**Proposition.** $A=A^{+}\oplus A^{-}$ as real Banach spaces; $A^{+}$ and $A^{-}$ are closed real subspaces; the projections $a\mapsto\tfrac12(a+a^{*})$ and $a\mapsto\tfrac12(a-a^{*})$ are real-linear of norm $1$.

*Proof.* The involution is isometric and of order two, so its eigenspaces are closed; the averaging formula gives the decomposition and $\|a^{*}\|=\|a\|$ gives the norm of the projections. $\square$

The decomposition holds in every dimension. The finite-dimensional real and complex cases are specialisations; in the complex case the involution is conjugate-linear and $A^{\pm}$ are real, not complex, subspaces.

## The Two Structures

**Proposition.** $A^{-}$ is a real Banach Lie algebra under the commutator. $A^{+}$ is a real JB-algebra under $a\bullet b=\tfrac12(ab+ba)$ and the restriction of the $\mathrm{C}^{*}$-norm; if $A$ is a von Neumann algebra, $A^{+}$ is a JBW-algebra.

*Proof.* The commutator closure and the symmetrized closure are the closure table of the involution algebra; the norm is complete and closed on the subspaces; the JB-algebra axioms are those of the self-adjoint part of a $\mathrm{C}^{*}$-algebra. $\square$

**The tangent space.** $A^{-}=T_1U(A)$, the tangent space at the identity of the unitary group $U(A)=\{u\in A:u^{*}u=uu^{*}=1\}$. The group and its exponential map are treated in [The Material Sector and the Unitary Group](the-material-sector-and-the-unitary-group.html).

## Positivity and the Absence of Idempotents

**Proposition.** $A^{-}\cap C_+=\{0\}$. For $x\in A^{-}$, $x^{2}=-x^{*}x\in -C_+$; if $x^{2}=0$ then $x=0$. There is no nonzero idempotent in $A^{-}$ and no order unit in $A^{-}$.

*Proof.* If $x\in A^{-}\cap A^{+}$ then $x=-x$, so $x=0$; $C_+\subseteq A^{+}$ gives the first claim. For $x\in A^{-}$, $x^{*}=-x$, so $x^{*}x=-x^{2}\in C_+$ and $x^{2}=-x^{*}x\in -C_+$; $x^{2}=0$ gives $x^{*}x=0$ and $x=0$ in a $\mathrm{C}^{*}$-algebra. If $e\in A^{-}$ and $e^{2}=e$, then $e^{2}\in A^{+}$ gives $e\in A^{+}\cap A^{-}=\{0\}$. The order unit $1$ (or the unitisation unit) lies in $A^{+}$. $\square$

## The Central Exchange

For a complex $\mathrm{C}^{*}$-algebra, $A^{-}=iA^{+}$ and $A^{+}=iA^{-}$ as real vector spaces: if $h\in A^{+}$ then $(ih)^{*}=-ih$, and if $x\in A^{-}$ then $ix\in A^{+}$. This is a real-linear bijection $A^{+}\to A^{-}$. There is no distinguished internal element required: the scalar $i$ is the scalar of the complex base field.

## States

**Proposition.** A state $\omega$ of a unital $\mathrm{C}^{*}$-algebra $A$ is a positive linear functional $A\to\mathbb C$ with $\omega(1)=1$. For $h\in A^{+}$, $\omega(h)\in\mathbb R$. For $x\in A^{-}$, $x=ih$ with $h=-ix\in A^{+}$ and $\omega(x)=i\omega(h)$. Hence $\omega$ is determined by its restriction to $A^{+}$.

*Proof.* Positivity gives $\omega(a^{*}a)\ge0$; $A^{+}$ is spanned by squares, so $\omega$ is real on $A^{+}$; the complex-linearity of $\omega$ fixes $\omega$ on $iA^{+}=A^{-}$. $\square$

The state space of a unital $\mathrm{C}^{*}$-algebra is convex and weak*-compact; for a nonunital $A$ one passes to the state space of the unitization. For $B(H)$, a normal state is a density matrix $\rho$ (trace-class, positive, trace $1$); a general state of $B(H)$ need not be normal (a state factoring through the Calkin algebra $B(H)/K(H)$ vanishes on the compact operators). A pure state need not be a vector state in a fixed representation. The GNS construction gives a cyclic representation. These are the general substitutes for the finite-dimensional statement that states are density matrices; the detailed list is in [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html).

## The Spectrum

For $x\in A^{-}$, $h=-ix\in A^{+}$ and $\sigma(x)\subseteq i\mathbb R$. The continuous functional calculus gives $f(h)\in A$ for continuous $f$ on $\sigma(h)$; in a von Neumann algebra (or $B(H)$) the spectral theorem gives a projection-valued measure $E$ with $h=\int\lambda\,dE(\lambda)$. The projections $E(\Delta)$ lie in $A^{+}$, not in $A^{-}$. A self-adjoint element may have continuous spectrum and no eigenvectors; a finite sum of projections is the finite-dimensional special case, not the general one.

## Trace, Entropy and Tensor Products

A unital $\mathrm{C}^{*}$-algebra need not have a trace. $B(H)$ for infinite-dimensional $H$ has the semifinite canonical trace, which is infinite on infinite-rank projections and whose trace-class ideal is not unital; a type $\mathrm{II}_1$ factor has a faithful normal finite trace but no minimal projections; a type $\mathrm{II}_\infty$ factor has a semifinite trace; a type $\mathrm{III}$ factor has no tracial state (no nonzero normal trace). Von Neumann entropy $S(\rho)=-\operatorname{Tr}(\rho\log\rho)$ is defined for a density matrix and may be infinite; on a general $\mathrm{C}^{*}$-algebra there is no canonical entropy of a state; relative entropy of normal states is defined on a von Neumann algebra (Umegaki for density matrices, Araki in general). There is no maximally mixed state without a finite trace. Tensor products of $\mathrm{C}^{*}$-algebras carry the minimal and maximal $\mathrm{C}^{*}$-tensor norms, which differ unless one is nuclear; the algebraic identity $(A\otimes B)^{+}=A^{+}\otimes_{\mathbb R}B^{+}$ holds for the algebraic tensor product and is not automatic after completion.

## Minimal Projections, Carriers and the Unbounded Case

The Peirce decomposition $A=eAe\oplus eA(1-e)\oplus(1-e)Ae\oplus(1-e)A(1-e)$ exists for every idempotent $e$ in any ring. Primitive idempotents and minimal projections need not exist: $C([0,1])$ has only $0$ and $1$ as projections; a type $\mathrm{II}_1$ factor has no minimal projections; a type $\mathrm{III}$ factor has no finite projections and hence no minimal projections. The finite-dimensional carrier $eA\cong\mathbb C^{2}$ of a primitive idempotent has no general analogue; $eA$ is a corner or a Hilbert $\mathrm{C}^{*}$-module. For unbounded operators the algebra of all unbounded operators is not an algebra; an O*-algebra carries the decomposition algebraically, but symmetric versus self-adjoint, domain conditions for sums and the commutator of unbounded skew-adjoint operators require separate treatment. For a general *-algebra the cone of sums of squares may not be pointed ($a^{*}a=0$ with $a\neq0$); reducedness is needed for the informational cone but not for the decomposition.

## Limits

The material sector exists in the same generality as $A^{+}$: the decomposition, the closure table, the no-idempotent/no-positive-element/no-order-unit statements, the central exchange, the tangent-space identification and the congruence action all survive. What does not survive is the rich finite-dimensional informational theory: finite spectral resolutions, an automatic finite faithful trace, a compact state space of density matrices, a universal entropy, finite Choi rank, unique tensor products, the Wedderburn–Artin classification, primitive idempotents and the canonical forms $N,H$. No state, channel, measurement or entropy is defined on $A^{-}$.

## Summary

For a $\mathrm{C}^{*}$-algebra $A$, $A^{+}$ and $A^{-}$ are closed real subspaces with $A=A^{+}\oplus A^{-}$. $A^{+}$ is a JB-algebra (JBW for a von Neumann algebra) and contains the positive cone; $A^{-}$ is a real Banach Lie algebra, the tangent space of $U(A)$, with $A^{-}\cap C_+=0$, no nonzero idempotent and no order unit. In the complex case $A^{-}=iA^{+}$. States on $A$ are determined by their restrictions to $A^{+}$, the spectrum of $A^{-}$ is borrowed from the projections of $A^{+}$, a trace is not automatic, entropy is a density-matrix or relative-entropy notion, and minimal projections need not exist.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A$ | $\mathrm{C}^{*}$-algebra (unitised when a unit is needed) |
| $A^{+},A^{-}$ | fixed and anti-fixed real subspaces |
| $C_+$ | positive cone, $\{b^{*}b\}\subseteq A^{+}$ |
| $U(A)$ | unitary group |
| $a\bullet b$ | symmetrized product $\tfrac12(ab+ba)$ |
| $\sigma(x)$ | the spectrum of $x$ |
| $E$ | projection-valued measure of $h=-ix$ |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general algebra.
- [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html), [The Self-Adjoint Part of an Algebra](the-self-adjoint-part-of-an-algebra.html). The involution algebra.
- [Involutive Banach Algebras and the Gelfand–Naimark Theorem](involutive-banach-algebras-and-the-gelfand-naimark-theorem.html). The $\mathrm{C}^{*}$-axioms.
- [Operators on a C\*-Algebra](operators-on-a-c-star-algebra.html). Operators in the $\mathrm{C}^{*}$-setting.
- [JB\*-Algebras and the Gelfand–Naimark Theorem](jb-star-algebras-and-the-gelfand-naimark-theorem.html). The Jordan structure of $A^{+}$.
- [The Material Sector and the Unitary Group](the-material-sector-and-the-unitary-group.html). The tangent space.
- [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html). The limits table.
