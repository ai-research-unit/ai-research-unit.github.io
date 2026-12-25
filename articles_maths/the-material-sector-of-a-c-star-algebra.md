# __The Material Sector of a C*-Algebra__

## Introduction

Let $A$ be a $\mathrm{C}^{*}$-algebra, not necessarily finite-dimensional and not necessarily unital. This article treats the anti-fixed sector $A^{-}=\{a\in A:a^{*}=-a\}$ of its involution, the structure it carries, the positivity and idempotent statements, the borrowed states and spectrum, and the limits of the finite-dimensional package. The general algebra is [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html); the involution algebra is [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html) and [The Self-Adjoint Part of an Algebra](the-self-adjoint-part-of-an-algebra.html); the unrestricted table is [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html).

**Conventions.** $A$ is a $\mathrm{C}^{*}$-algebra with isometric involution ${}^{*}$, $A^{+}=\{a:a^{*}=a\}$, $A^{-}=\{a:a^{*}=-a\}$, $C_+=\{a\in A^{+}:a=b^{*}b\ \text{for some }b\}=\{a\in A^{+}:\sigma(a)\subseteq[0,\infty)\}$, and the symmetrized product is $a\bullet b=\tfrac12(ab+ba)$. Where a unit is needed, $A$ is replaced by its unitization.

## The Decomposition

**Proposition.** $A=A^{+}\oplus A^{-}$ as real Banach spaces; $A^{+}$ and $A^{-}$ are closed real subspaces; the projections $a\mapsto\tfrac12(a+a^{*})$ and $a\mapsto\tfrac12(a-a^{*})$ are real-linear of norm $1$.

*Proof.* The involution is isometric and of order two, so its eigenspaces are closed; the averaging formula gives the decomposition and $\|a^{*}\|=\|a\|$ gives the norm of the projections.

The decomposition holds in every dimension. The finite-dimensional real and complex cases are specialisations; in the complex case the involution is conjugate-linear and $A^{\pm}$ are real, not complex, subspaces.

## The Two Structures

**Proposition.** $A^{-}$ is a real Banach Lie algebra under the commutator. $A^{+}$ is a real JB-algebra under $a\bullet b=\tfrac12(ab+ba)$ and the restriction of the $\mathrm{C}^{*}$-norm; if $A$ is a von Neumann algebra, $A^{+}$ is a JBW-algebra.

*Proof.* The commutator closure and the symmetrized closure are the closure table of the involution algebra; the norm is complete and closed on the subspaces; the JB-algebra axioms are those of the self-adjoint part of a $\mathrm{C}^{*}$-algebra.

**The tangent space.** $A^{-}=T_1U(A)$, the tangent space at the identity of the unitary group $U(A)=\{u\in A:u^{*}u=uu^{*}=1\}$. The group and its exponential map are treated in [The Material Sector and the Unitary Group](the-material-sector-and-the-unitary-group.html).

## The Banach Lie Algebra

**Theorem (the Banach Lie algebra).** For a $\mathrm{C}^{*}$-algebra $A$ the space $A^{-}$ with the norm of $A$ and the bracket $[x,y]=xy-yx$ is a real Banach Lie algebra. The bracket is bounded, $\|[x,y]\|\le2\|x\|\,\|y\|$, and every inner derivation $\operatorname{ad}_x:y\mapsto[x,y]$ is bounded with $\|\operatorname{ad}_x\|\le2\|x\|$.

*Proof.* $A^{-}$ is a closed real subspace of the Banach space $A$ by the decomposition, hence complete. The closure under the bracket is the commutator closure of the involution algebra, and the norm estimate is the triangle inequality $\|xy-yx\|\le\|x\|\|y\|+\|y\|\|x\|$. The bound for $\operatorname{ad}_x$ is the same estimate with $y$ variable.

**Proposition (closed Lie ideals and associative ideals).** Let $\mathfrak i$ be a closed two-sided associative ideal of $A$. Then $\mathfrak i\cap A^{-}$ is a closed Lie ideal of $A^{-}$. The converse fails: a closed Lie ideal of $A^{-}$ need not be of this form. For $A=M_n(\mathbb C)$ the centre $i\mathbb R I$ is a Lie ideal of $\mathfrak u(n)$ but not an associative ideal of $M_n(\mathbb C)$. For a commutative $\mathrm{C}^{*}$-algebra $A$ the bracket of $A^{-}$ is zero, so every closed real subspace of $A^{-}$ is a Lie ideal, while the associative ideals are of the form $\mathfrak i\cap A^{-}$ with $\mathfrak i$ an ideal of $A$.

*Proof.* If $\mathfrak i$ is an associative two-sided ideal and $x\in\mathfrak i\cap A^{-}$, $y\in A^{-}$, then $[x,y]=xy-yx\in\mathfrak i$ and $[x,y]\in A^{-}$ because $A^{-}$ is a Lie subalgebra; closedness is the closedness of $\mathfrak i$. The centre of $\mathfrak u(n)$ is a Lie ideal because the algebra is reductive, and it is not an ideal of $M_n(\mathbb C)$ because $iI\cdot E_{12}=iE_{12}$ is not a scalar matrix. In the commutative case the bracket vanishes identically, so the Lie ideal condition is vacuous.

**Proposition (derivations).** A **derivation** of $A^{-}$ is a bounded linear map $D:A^{-}\to A^{-}$ with $D([x,y])=[Dx,y]+[x,Dy]$. The inner derivations are the maps $\operatorname{ad}_x$ with $x\in A^{-}$; in general they are not all the derivations. For a commutative $\mathrm{C}^{*}$-algebra every bounded linear endomorphism of $A^{-}$ is a derivation and the inner derivations vanish. For a finite-dimensional reductive material algebra $\mathfrak g^{-}=\mathfrak s\oplus\mathfrak z$ with $\mathfrak s$ semisimple and $\mathfrak z$ abelian,
$$
\operatorname{Der}(\mathfrak g^{-})=\operatorname{ad}(\mathfrak s)\oplus\operatorname{End}(\mathfrak z),
\qquad
\operatorname{Inn}(\mathfrak g^{-})=\operatorname{ad}(\mathfrak s),
$$
so the outer derivations are $\operatorname{End}(\mathfrak z)$ of dimension $(\dim\mathfrak z)^{2}$. In particular $\mathfrak u(2)$ has a one-dimensional space of outer derivations, the scaling of the central generator, while every derivation of $\mathfrak{su}(2)$ is inner.

*Proof.* For a commutative algebra the bracket is zero, so the derivation identity is $0=0$; every $\operatorname{ad}_x$ is zero. For the finite-dimensional reductive case let $D$ be a derivation and write $D(s)$ and $D(z)$ for the images. Since $[\mathfrak z,\mathfrak g]=0$ one has $[Dz,x]=0$ for all $x$, hence $Dz\in\mathfrak z$; since $\mathfrak s=[\mathfrak s,\mathfrak s]$ one has $D(\mathfrak s)\subseteq[\mathfrak s,\mathfrak s]=\mathfrak s$; the restriction to $\mathfrak s$ is a derivation of a finite-dimensional semisimple Lie algebra of characteristic zero, hence inner, $D|_{\mathfrak s}=\operatorname{ad}_a$ with $a\in\mathfrak s$; the restriction to $\mathfrak z$ is an arbitrary linear endomorphism. Conversely every pair of an inner derivation on $\mathfrak s$ and an arbitrary linear map on $\mathfrak z$ defines a derivation of the direct sum, and $\operatorname{ad}_x$ for $x\in\mathfrak g^{-}$ vanishes on $\mathfrak z$ and acts as $\operatorname{ad}_{x_{\mathfrak s}}$ on $\mathfrak s$, so the inner derivations are exactly $\operatorname{ad}(\mathfrak s)$.

**Remark (Sakai's theorem and the Lie derivations).** For a $\mathrm{C}^{*}$-algebra the derivations of the associative algebra $A$ are bounded (Sakai) and the bounded derivations of a von Neumann algebra are inner (Sakai); these are theorems about the associative algebra and its weak closure, not statements about the Lie derivations of the Banach Lie algebra $A^{-}$. The two derivation spaces are different: a Lie derivation of $A^{-}$ need not extend to an associative derivation of $A$, and the outer derivations of $A^{-}$ are not controlled by the associative derivations. The finite-dimensional computation of this section and the commuting case show two extremes: inner derivations only on the semisimple part, and all bounded linear maps on the abelian quotient.

### The Exponential and the Cayley Transform

**Proposition (the exponential).** The operator exponential $\exp:A^{-}\to U(A)$, $\exp(x)=\sum_{n\ge0}x^{n}/n!$, is the Lie exponential of the Banach Lie algebra $A^{-}$ and takes values in the unitary group. It is a local diffeomorphism near $0$: for $\|u-1\|<1$ the logarithm $\log u=\sum_{n\ge1}(-1)^{n+1}(u-1)^{n}/n$ converges and lies in $A^{-}$ with $\exp(\log u)=u$. The group $U(A)$ is a real Banach Lie group with Lie algebra $A^{-}$.

*Proof.* For $x\in A^{-}$ the series converges in the Banach algebra $A$; $\exp(x)^{*}=\exp(x^{*})=\exp(-x)=\exp(x)^{-1}$, so $\exp(x)\in U(A)$. For $u$ near $1$ the logarithm series converges; $(\log u)^{*}=\log(u^{*})=\log(u^{-1})=-\log u$, so $\log u\in A^{-}$, and the formal identity $\exp(\log u)=u$ holds by the usual power-series manipulation. The chart $u\mapsto\log u$ is a local inverse of $\exp$, so $\exp$ is a local diffeomorphism; the group operations are analytic in this chart because the product and the inverse are algebraic in the Banach algebra.

**Proposition (the Cayley transform).** For $x\in A^{-}$ with $1+x$ invertible,
$$
\operatorname{Cay}(x)=(1-x)(1+x)^{-1}=(1+x)^{-1}(1-x)\in U(A),
$$
and for $u\in U(A)$ with $1+u$ invertible,
$$
\operatorname{Cay}^{-1}(u)=(1-u)(1+u)^{-1}\in A^{-}.
$$
The map $\operatorname{Cay}$ is a homeomorphism from $\{x\in A^{-}:1+x\ \text{invertible}\}$ onto $\{u\in U(A):1+u\ \text{invertible}\}$.

*Proof.* The two expressions for $\operatorname{Cay}(x)$ agree because $(1-x)$ and $(1+x)$ commute as polynomials in $x$; the unitarity is $(1-x)(1+x)^{-1}((1+x)^{-1})^{*}(1-x)^{*}=(1-x)(1+x)^{-1}(1-x)^{-1}(1+x)=1$ using $(1+x)^{*}=1-x$ and the commutativity of the factors as polynomials in $x$. The inverse formula is verified by the same algebra with $x$ and $u$ interchanged, and the inverse is continuous for the norm topology.

**Remark (the exponential is not surjective in infinite dimension).** For $A=C(S^{1})$ the unitary group is $U(A)=C(S^{1},U(1))$, the group of continuous maps from the circle to the unit circle. A map of the form $\exp(i f)$ with $f\in C(S^{1},\mathbb R)$ has a continuous argument and therefore winding number zero; the map $z\mapsto z$ has winding number one and is not an exponential. Its class in the group of components is nontrivial: the identity component of $U(A)$ consists of the maps of winding number zero, and $\exp(A^{-})$ is contained in the identity component. In finite dimension the exponential of a compact connected Lie group is surjective (the torus and the compact semisimple groups), and for $A=M_n(\mathbb C)$ the map $\exp:\mathfrak u(n)\to U(n)$ is surjective; the failure is an infinite-dimensional phenomenon tied to the topology of the unitary group.

**Remark (products of exponentials and the identity component).** In a unital $\mathrm{C}^{*}$-algebra every unitary in the identity component of $U(A)$ is a finite product of exponentials of elements of $A^{-}$; this is the infinite-dimensional replacement of the finite-dimensional statement that a connected compact Lie group is generated by $\exp(\mathfrak g)$. The Cayley transform gives, for $u$ with $-1\notin\sigma(u)$, a single element $x\in A^{-}$ with $u=\operatorname{Cay}(x)$, and the logarithm gives the local chart near $1$; the two together describe the identity component without any finite-dimensional spectral resolution.

### What Fails in the Banach Case

**Remark (the finite-dimensional package).** The following finite-dimensional structures do not pass to the Banach Lie algebra $A^{-}$ in general: the Killing form and the trace form, which require a finite trace or an operator trace; Cartan's criteria, the radical of the Killing form and the Levi decomposition; the classification of derivations as inner and the finite-dimensional Wedderburn reduction; the surjectivity of the exponential; the finite-dimensional algebraic classification of closed ideals and of the irreducible representations. What passes is the banachic structure: the closed Lie subalgebra $A^{-}$, the bounded bracket and inner derivations, the equivalence of the closed subspaces with the tangent spaces of the unitary group, the local diffeomorphism of the exponential, the Cayley chart, the bracket rules of the symmetric pair and the decomposition $A=A^{+}\oplus A^{-}$. The general Banach Lie theory is in [Hilbert's Fifth Problem and Infinite-Dimensional Lie Theory](hilberts-fifth-problem-and-infinite-dimensional-lie-theory.html) and [Banach and Fréchet Lie Groups](involutive-banach-algebras-and-the-gelfand-naimark-theorem.html).

## Positivity and the Absence of Idempotents

**Proposition.** $A^{-}\cap C_+=\{0\}$. For $x\in A^{-}$, $x^{2}=-x^{*}x\in -C_+$; if $x^{2}=0$ then $x=0$. There is no nonzero idempotent in $A^{-}$ and no order unit in $A^{-}$.

*Proof.* If $x\in A^{-}\cap A^{+}$ then $x=-x$, so $x=0$; $C_+\subseteq A^{+}$ gives the first claim. For $x\in A^{-}$, $x^{*}=-x$, so $x^{*}x=-x^{2}\in C_+$ and $x^{2}=-x^{*}x\in -C_+$; $x^{2}=0$ gives $x^{*}x=0$ and $x=0$ in a $\mathrm{C}^{*}$-algebra. If $e\in A^{-}$ and $e^{2}=e$, then $e^{2}\in A^{+}$ gives $e\in A^{+}\cap A^{-}=\{0\}$. The order unit $1$ (or the unitisation unit) lies in $A^{+}$.

## The Central Exchange

For a complex $\mathrm{C}^{*}$-algebra, $A^{-}=iA^{+}$ and $A^{+}=iA^{-}$ as real vector spaces: if $h\in A^{+}$ then $(ih)^{*}=-ih$, and if $x\in A^{-}$ then $ix\in A^{+}$. This is a real-linear bijection $A^{+}\to A^{-}$. There is no distinguished internal element required: the scalar $i$ is the scalar of the complex base field.

## States

**Proposition.** A state $\omega$ of a unital $\mathrm{C}^{*}$-algebra $A$ is a positive linear functional $A\to\mathbb C$ with $\omega(1)=1$. For $h\in A^{+}$, $\omega(h)\in\mathbb R$. For $x\in A^{-}$, $x=ih$ with $h=-ix\in A^{+}$ and $\omega(x)=i\omega(h)$. Hence $\omega$ is determined by its restriction to $A^{+}$.

*Proof.* Positivity gives $\omega(a^{*}a)\ge0$; $A^{+}$ is spanned by squares, so $\omega$ is real on $A^{+}$; the complex-linearity of $\omega$ fixes $\omega$ on $iA^{+}=A^{-}$.

The state space of a unital $\mathrm{C}^{*}$-algebra is convex and weak*-compact; for a nonunital $A$ one passes to the state space of the unitization. For $B(H)$, a normal state is a density matrix $\rho$ (trace-class, positive, trace $1$); a general state of $B(H)$ need not be normal (a state factoring through the Calkin algebra $B(H)/K(H)$ vanishes on the compact operators). A pure state need not be a vector state in a fixed representation. The GNS construction gives a cyclic representation. These are the general substitutes for the finite-dimensional statement that states are density matrices; the detailed list is in [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html).

## The Spectrum

For $x\in A^{-}$, $h=-ix\in A^{+}$ and $\sigma(x)\subseteq i\mathbb R$. The continuous functional calculus gives $f(h)\in A$ for continuous $f$ on $\sigma(h)$; in a von Neumann algebra (or $B(H)$) the spectral theorem gives a projection-valued measure $E$ with $h=\int\lambda\,dE(\lambda)$. The projections $E(\Delta)$ lie in $A^{+}$, not in $A^{-}$. A self-adjoint element may have continuous spectrum and no eigenvectors; a finite sum of projections is the finite-dimensional special case, not the general one.

## Trace, Entropy and Tensor Products

A unital $\mathrm{C}^{*}$-algebra need not have a trace. $B(H)$ for infinite-dimensional $H$ has the semifinite canonical trace, which is infinite on infinite-rank projections and whose trace-class ideal is not unital; a type $\mathrm{II}_1$ factor has a faithful normal finite trace but no minimal projections; a type $\mathrm{II}_\infty$ factor has a semifinite trace; a type $\mathrm{III}$ factor has no tracial state (no nonzero normal trace). Von Neumann entropy $S(\rho)=-\operatorname{tr}(\rho\log\rho)$ is defined for a density matrix and may be infinite; on a general $\mathrm{C}^{*}$-algebra there is no canonical entropy of a state; relative entropy of normal states is defined on a von Neumann algebra (Umegaki for density matrices, Araki in general). There is no maximally mixed state without a finite trace. Tensor products of $\mathrm{C}^{*}$-algebras carry the minimal and maximal $\mathrm{C}^{*}$-tensor norms, which differ unless one is nuclear; the algebraic identity $(A\otimes B)^{+}=A^{+}\otimes_{\mathbb R}B^{+}$ holds for the algebraic tensor product and is not automatic after completion.

## Minimal Projections, Carriers and the Unbounded Case

The Peirce decomposition $A=eAe\oplus eA(1-e)\oplus(1-e)Ae\oplus(1-e)A(1-e)$ exists for every idempotent $e$ in any ring. Primitive idempotents and minimal projections need not exist: $C([0,1])$ has only $0$ and $1$ as projections; a type $\mathrm{II}_1$ factor has no minimal projections; a type $\mathrm{III}$ factor has no finite projections and hence no minimal projections. The finite-dimensional carrier $eA\cong\mathbb C^{2}$ of a primitive idempotent has no general analogue; $eA$ is a corner or a Hilbert $\mathrm{C}^{*}$-module. For unbounded operators the algebra of all unbounded operators is not an algebra; an O*-algebra carries the decomposition algebraically, but symmetric versus self-adjoint, domain conditions for sums and the commutator of unbounded skew-adjoint operators require separate treatment. For a general *-algebra the cone of sums of squares may not be pointed ($a^{*}a=0$ with $a\neq0$); reducedness is needed for the informational cone but not for the decomposition.

## Limits

The material sector exists in the same generality as $A^{+}$: the decomposition, the closure table, the no-idempotent/no-positive-element/no-order-unit statements, the central exchange, the tangent-space identification, the congruence action and the Banach Lie algebra structure with its exponential and Cayley chart all survive. What does not survive is the rich finite-dimensional informational theory: finite spectral resolutions, an automatic finite faithful trace, a compact state space of density matrices, a universal entropy, finite Choi rank, unique tensor products, the Wedderburn–Artin classification, primitive idempotents and the canonical forms $N,H$. No state, channel, measurement or entropy is defined on $A^{-}$.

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
- [The Material Sector of a $\mathrm{C}^{*}$-Algebra: The Banach Lie Algebra and the Infinite-Dimensional Boundary](../articles_physics/the-material-sector-of-a-c-star-algebra-and-its-banach-lie-structure.html). The physics companion.
- [The Material Sector and the Unitary Group](the-material-sector-and-the-unitary-group.html). The tangent space.
- [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html). The limits table.
