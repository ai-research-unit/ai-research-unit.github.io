# __The Material Sector and the Unitary Group__

## Introduction

For a unital $\mathrm{C}^{*}$-algebra $A$, the unitary group is $U(A)=\{u\in A:u^{*}u=uu^{*}=1\}$. The material sector $A^{-}$ is the tangent space of $U(A)$ at the identity, and $U(A)$ acts on $A^{-}$ by inner conjugation. This article treats the group, its Lie algebra, the exponential map and its failures, the Cayley transform, one-parameter groups, and the standard examples. The sector itself is [The Material Sector of a C*-Algebra](the-material-sector-of-a-c-star-algebra.html); the general algebra is [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html).

**Conventions.** $A$ is a unital $\mathrm{C}^{*}$-algebra, $A^{-}=\{x\in A:x^{*}=-x\}$, $U(A)=\{u\in A:u^{*}u=uu^{*}=1\}$. For a von Neumann algebra the same definitions hold in the weak operator topology when normality is required.

## The Group and Its Lie Algebra

**Proposition.** $U(A)$ is a real Banach Lie group under the $\mathrm{C}^{*}$-norm; its Lie algebra is $A^{-}$ with the commutator, and $A^{-}=T_1U(A)$.

*Proof.* $U(A)$ is a closed subgroup of the Banach algebra $A$, hence a Banach Lie group; the tangent space at $1$ is $\{x:(1+tx)^{*}(1+tx)=1\ \text{to first order}\}=\{x:x^{*}=-x\}=A^{-}$; the bracket of a matrix Lie group is the commutator.

## The Exponential Map

**Proposition.** The exponential map $\exp:A^{-}\to U(A)$, $\exp(x)=e^{x}$, is well defined and is a local homeomorphism at $0$; it is not surjective in general.

*Proof.* For $x\in A^{-}$, $(e^{x})^{*}=e^{x^{*}}=e^{-x}=(e^{x})^{-1}$, so $e^{x}\in U(A)$; the differential at $0$ is the identity, so it is a local homeomorphism. For non-surjectivity, take $A=C(S^{1})$ and the unitary $u(z)=z$: a global logarithm would be a continuous function $f$ on $S^{1}$ with $e^{if(z)}=z$, i.e. a continuous angle, which does not exist.

**Proposition.** For $A=B(H)$ with $H$ infinite-dimensional, every unitary is an exponential of a bounded skew-adjoint operator.

*Proof.* By the spectral theorem $U=\int_{S^{1}}\lambda\,dE(\lambda)$; lift the angle to a bounded Borel function $\theta:S^{1}\to\mathbb R$ and set $X=i\int_{S^{1}}\theta\,dE(\lambda)$. Then $X$ is bounded, $X^{*}=-X$, and $e^{X}=U$.

## The Cayley Transform

If $-1\notin\sigma(u)$ for a unitary $u$, the Cayley transform
$$
X=(u-1)(u+1)^{-1}\in A^{-}
$$
is skew-adjoint and $u=(1+X)(1-X)^{-1}$; the map is a bijection between the unitaries with $-1\notin\sigma(u)$ and the skew-adjoint elements. The condition $-1\in\sigma(u)$ is the obstruction (the unitary $-1$ itself is the limit). With the factor $i$ included, $H=i(u-1)(u+1)^{-1}=iX$ is self-adjoint, hence in $A^{+}$, not in $A^{-}$.

## One-Parameter Groups and Stone's Theorem

A strongly continuous one-parameter group of unitaries $t\mapsto u_t$ on a Hilbert space has the form $u_t=e^{itH}$ with $H$ self-adjoint (Stone's theorem). In the bounded case $H$ is a self-adjoint element of $A^{+}$ up to sign and $iH\in A^{-}$; the generator of $u_t$ is skew-adjoint. This is the analytic source of the exponential; the correspondence with $A^{-}$ holds for bounded generators with no domain caveat.

## Inner Actions

For $u\in U(A)$ the inner automorphism $\alpha_u(a)=uau^{*}$ preserves $A^{+}$ and $A^{-}$ and acts on $A^{-}$ by the adjoint action $\operatorname{Ad}_u(x)=uxu^{*}$. The differential at $1$ is $\operatorname{ad}_x(y)=[x,y]$, the adjoint action of the Lie algebra $A^{-}$ on itself; the orbit of $x$ is the unitary conjugacy class. The congruence action $x\mapsto gxg^{*}$ for $g\in A^{\times}$ generalises this to the invertible group; it is treated in the finite-dimensional article [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html).

## Examples

- $A=M_n(\mathbb C)$: $U(A)=U(n)$, $A^{-}=\mathfrak u(n)$.
- $A=M_n(\mathbb C)$: the trace-zero part of $A^{-}=\mathfrak u(n)$ is $\mathfrak{su}(n)$, the Lie algebra of $SU(n)$; trace-zero matrices are not closed under multiplication, so this is a subspace of the sector, not the sector of another involution.
- $A=M_n(\mathbb R)$ with transpose: $U(A)=O(n)$, $A^{-}=\mathfrak{so}(n)$.
- $A=B(H)$: $U(A)$ the unitaries, $A^{-}$ the bounded skew-adjoint operators $\mathrm{Skew}(B(H))$.
- A von Neumann algebra: normal unitaries and the normal skew-adjoint part.
- The biquaternion instance $\mathbb B\cong M_2(\mathbb C)$: $A^{-}=\mathbb B_\Phi\cong\mathfrak u(2)$, $U(A)=U(2)$.

## Limits

The unitary group is an analytic object of the general wing; no state, channel or entropy is defined on $A^{-}$. The exponential map is not surjective for a general $\mathrm{C}^{*}$-algebra, and for unbounded generators Stone's theorem requires domains. The finite-dimensional statements about $U(n)$ are the matrix specialisations.

## Summary

For a unital $\mathrm{C}^{*}$-algebra $A$, $U(A)$ is a real Banach Lie group with Lie algebra $A^{-}$, the material sector; $A^{-}=T_1U(A)$. The exponential map is a local homeomorphism at $0$ and is not surjective in general ($C(S^{1})$, $u(z)=z$), but it is surjective for $B(H)$. The Cayley transform covers the unitaries with $-1\notin\sigma(u)$; Stone's theorem gives one-parameter groups from bounded skew-adjoint generators; $U(A)$ acts on $A^{-}$ by inner conjugation with differential $\operatorname{ad}$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $U(A)$ | unitary group $\{u:u^{*}u=1\}$ |
| $A^{-}$ | material sector, the Lie algebra of $U(A)$ |
| $\exp$ | $x\mapsto e^{x}$ from $A^{-}$ to $U(A)$ |
| $\alpha_u,\operatorname{Ad}_u$ | inner automorphism $uau^{*}$ and its action on $A^{-}$ |
| $\operatorname{ad}_x$ | $y\mapsto[x,y]$ |

## Further Reading

- [The Material Sector of a C*-Algebra](the-material-sector-of-a-c-star-algebra.html). The sector.
- [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html). The tangent space of the unitary group.
- [The Commutator Lie Algebra of a Material Sector](the-commutator-lie-algebra-of-a-material-sector.html). The bracket.
- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing lead.
- [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html). The limits.
