# __What Survives and What Fails in Infinite Dimension__

## Introduction

The decomposition $A=A^{+}\oplus A^{-}$ is dimension-free. This article records which statements of the finite-dimensional material theory survive in the general and $\mathrm{C}^{*}$-algebraic setting, which fail or need new hypotheses, and what replaces them. The sector itself is [The Material Sector of a C*-Algebra](the-material-sector-of-a-c-star-algebra.html) and [The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html); the finite-dimensional wing is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Standing hypothesis.** $A$ is a complex $\mathrm{C}^{*}$-algebra (not necessarily finite-dimensional, not necessarily unital; unitised when a unit is needed), with its isometric involution ${}^{*}$; the algebraic statements also hold for any associative algebra over a field of characteristic not two.

## What Survives

- The decomposition $A=A^{+}\oplus A^{-}$ and the closure table $[A^{-},A^{-}]\subseteq A^{-}$, $[A^{+},A^{+}]\subseteq A^{-}$, $[A^{+},A^{-}]\subseteq A^{+}$, $A^{-}\bullet A^{-}\subseteq A^{+}$, $A^{+}\bullet A^{+}\subseteq A^{+}$, $A^{+}\bullet A^{-}\subseteq A^{-}$.
- $A^{-}\cap C_+=\{0\}$; $x^{2}=-x^{*}x\in -C_+$; $x^{2}=0\Rightarrow x=0$; no nonzero idempotent in $A^{-}$; no order unit in $A^{-}$; the order unit $1$ lies in $A^{+}$.
- The central exchange $iA^{+}=A^{-}$, $iA^{-}=A^{+}$ in the complex case (real-linear bijection, no internal element required).
- The tangent-space identification $A^{-}=T_1U(A)$; $A^{-}$ is a real Banach Lie algebra.
- $A^{+}$ is a JB-algebra (a JBW-algebra for a von Neumann algebra); $A^{+}$ and $A^{-}$ are closed real subspaces.
- States on $A$ are determined by their restrictions to $A^{+}$; for $x\in A^{-}$ with $x=ih$, $h=-ix\in A^{+}$, $\omega(x)=i\omega(h)$.
- The congruence action $x\mapsto gxg^{*}$ for invertible $g$, and the squaring map $A^{-}\to -C_+\subseteq A^{+}$.
- The borrowed spectrum: for $x\in A^{-}$, $h=-ix\in A^{+}$ is Hermitian, $\sigma(x)\subseteq i\mathbb R$, and the spectral projections lie in $A^{+}$.

## The Table

| finite-dimensional | general / infinite-dimensional |
|---|---|
| $A\cong\bigoplus_i M_{n_i}(\mathbb C)$, unital complex $\mathrm{C}^{*}$-algebra | a complex $\mathrm{C}^{*}$-algebra $A$ (not finite-dimensional, not necessarily unital) |
| involution ${}^{*}$, $A^{+}$, $A^{-}$ | involution ${}^{*}$ (isometric); $A^{+}=\{a:a^{*}=a\}$, $A^{-}=\{a:a^{*}=-a\}$ |
| $A=A^{+}\oplus A^{-}$ | $A=A^{+}\oplus A^{-}$ as real Banach spaces; the projections are real-linear |
| $A^{+}$ Hermitian, positive cone $C_+$, order unit | $A^{+}$ a JB-algebra (JBW for a von Neumann algebra); $C_+\subseteq A^{+}$; the unit is in $A^{+}$ |
| $A^{-}$ anti-Hermitian, Lie algebra, tangent to $U(A)$ | $A^{-}$ a real Banach Lie algebra, the Lie algebra of the unitary group $U(A)$; for $B(H)$ the bounded skew-adjoint operators |
| $A^{-}\cap C_+=\{0\}$, $x^{2}=-x^{*}x\in -C_+$ | same in every $\mathrm{C}^{*}$-algebra; $x^{2}=0\Rightarrow x=0$ |
| $x\in A^{-}$ has no idempotents | same; $A^{-}$ has no nonzero idempotent |
| $iA^{+}=A^{-}$, $iA^{-}=A^{+}$ | same for every complex $*$-algebra (real-linear bijection) |
| spectral resolution by finitely many projections in $A^{+}$ | continuous functional calculus; projection-valued measure in a von Neumann algebra; continuous spectrum possible; no finite resolution |
| trace $\tau$ finite, faithful, $\tau(1)=n$ | no automatic trace; $B(H)$ semifinite trace; type $\mathrm{II}_1$ finite normal trace; type $\mathrm{III}$ no tracial state; trace-class ideal not unital |
| states = density matrices, compact convex, pure = rank-one projections | states = positive norm-one functionals, weak*-compact convex; normal states = density matrices in $B(H)$; pure states need not be normal; type $\mathrm{II}$/$\mathrm{III}$: no minimal projections |
| $S(\rho)=-\tau(\rho\log\rho)$, $0\le S\le\log n$ | von Neumann entropy for density matrices, possibly infinite; no universal entropy on a $\mathrm{C}^{*}$-algebra; relative entropy (Umegaki/Araki) for normal states; no maximally mixed state without a finite trace |
| CPTP maps, finite Choi rank, Kraus, Stinespring | CP maps and Stinespring for $\mathrm{C}^{*}$-algebras; normal CP maps and Kraus (possibly infinite) for von Neumann algebras; Choi matrix/rank need finite dimension or extra normal/duality structure |
| tensor product unique | $\mathrm{C}^{*}$-tensor norms min/max differ; nuclearity; spatial tensor product for von Neumann algebras; algebraic sector identity persists, completion needs care |
| Wedderburn–Artin, minimal $M_2(\mathbb C)$ | no finite classification; no minimal infinite-dimensional object; many $\mathrm{C}^{*}$-algebras; noncommutativity present without minimal projections |
| primitive idempotent, two-dimensional carrier | Peirce decomposition for any idempotent; primitive idempotents may not exist; type $\mathrm{III}$ no finite (minimal) projections; carrier = corner / Hilbert module |
| bounded finite matrices | unbounded case: O*-algebras; domain issues; symmetric vs self-adjoint; commutators of unbounded skew-adjoint operators not always defined |
| positivity from the $\mathrm{C}^{*}$-norm | general $*$-algebra: cone of squares may not be pointed; reducedness needed for the informational cone |
| forms $N$ and $H$ on $A$ | no canonical pair; the norm, GNS inner products, Hilbert–Schmidt forms on ideals |

## What Fails and What Replaces It

- **No finite spectral resolution.** $C([0,1])$ has only $0$ and $1$ as projections; a type $\mathrm{II}_1$ factor has no minimal projections; a type $\mathrm{III}$ factor has no finite projections. Replaced by the continuous functional calculus and, in a von Neumann algebra, the projection-valued measure of $h=-ix$.
- **No finite-dimensional classification.** UHF algebras, Cuntz algebras, group $\mathrm{C}^{*}$-algebras, type $\mathrm{II}$ and $\mathrm{III}$ factors, and $C(X)$ are not finite sums of matrix algebras.
- **No automatic finite faithful trace.** $B(H)$ for infinite-dimensional $H$ has only the semifinite canonical trace; the trace-class ideal is not unital; a type $\mathrm{III}$ factor has no tracial state.
- **States and density matrices differ.** A general state of $B(H)$ need not be normal; a state of a general $\mathrm{C}^{*}$-algebra need not come from a density matrix; the state space is weak*-compact but not norm-compact.
- **Entropy is not universal.** The von Neumann entropy of a density matrix may be infinite; there is no canonical entropy of a state on a $\mathrm{C}^{*}$-algebra; relative entropy (Umegaki/Araki) is defined for normal states on a von Neumann algebra; no maximally mixed state without a finite trace.
- **Channels and the Choi matrix.** Stinespring and CP maps exist in every dimension; the Choi matrix is not a trace-class operator on $H\otimes K$ in infinite dimension and the Choi rank needs extra normality or duality hypotheses.
- **Tensor products are not unique.** Minimal and maximal $\mathrm{C}^{*}$-tensor norms differ unless one is nuclear; the algebraic identity $(A\otimes B)^{+}=A^{+}\otimes_{\mathbb R}B^{+}$ is not automatic after completion.
- **Minimal projections and carriers.** Peirce decomposition exists for every idempotent, but primitive idempotents may not exist; the carrier is a corner or a Hilbert $\mathrm{C}^{*}$-module.
- **Unbounded operators.** The decomposition is algebraic on an O*-algebra; symmetric, essentially self-adjoint and self-adjoint differ; sums and commutators need domain conditions.
- **Positivity in a general $*$-algebra.** The cone of squares may not be pointed ($A=\mathbb C[x]/(x^{2})$ with $x^{*}=x$ gives $x^{*}x=0$ with $x\neq0$); reducedness is needed for the informational cone but not for the decomposition.
- **No canonical forms $N$ and $H$.** On a general $\mathrm{C}^{*}$-algebra there is only the norm, GNS inner products and Hilbert–Schmidt forms on ideals; the quadratic-form and stratas layer is finite-dimensional or sesquialgebraic.

## Limits

No state, channel, measurement or entropy is defined on $A^{-}$; the informational objects live on $A^{+}$. No physics: no matter, energy, momentum, spacetime or dynamics. The article records the boundary of the finite-dimensional theory; it does not weaken the dimension-free decomposition.

## Summary

The decomposition, the closure table, the no-idempotent/no-positive-element/no-order-unit statements, the central exchange, the tangent-space identification, the congruence action, the squaring map, the determination of states by $A^{+}$ and the borrowed spectrum survive in every dimension. The finite spectral resolutions, the finite classification, an automatic finite faithful trace, the density-matrix state space of finite dimension, a universal entropy, finite Choi rank, unique tensor products, primitive idempotents and the canonical forms $N,H$ do not survive; each has a named general substitute.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A$ | $\mathrm{C}^{*}$-algebra |
| $A^{+},A^{-}$ | fixed and anti-fixed subspaces |
| $C_+$ | positive cone |
| $U(A)$ | unitary group |
| $h=-ix$ | the Hermitian element of $x\in A^{-}$ |
| $\sigma(x)$ | the spectrum |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing lead.
- [The Material Sector of a C*-Algebra](the-material-sector-of-a-c-star-algebra.html). The $\mathrm{C}^{*}$-algebra case.
- [The Material Sector and the Unitary Group](the-material-sector-and-the-unitary-group.html). The unitary group.
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The finite-dimensional derivation.
- [Involutive Banach Algebras and the Gelfand–Naimark Theorem](involutive-banach-algebras-and-the-gelfand-naimark-theorem.html), [JB\*-Algebras and the Gelfand–Naimark Theorem](jb-star-algebras-and-the-gelfand-naimark-theorem.html). The prerequisites.
