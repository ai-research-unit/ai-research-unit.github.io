# __Material Theory: The Material Sector of a General Algebra__

## Introduction

This is the lead of the General Theory wing of **Material Theory**. Let $A$ be an associative algebra over a field $k$ with $\operatorname{char}k\neq2$ and let ${}^{*}$ be an involution of $A$ (an anti-automorphism of order two). The fixed space $A^{+}=\{a:a^{*}=a\}$ is the informational sector and the anti-fixed space $A^{-}=\{a:a^{*}=-a\}$ is the material sector; the involution is $k$-linear of order two, so $A=A^{+}\oplus A^{-}$ with no dimension hypothesis.

The wing treats the general algebra, the $\mathrm{C}^{*}$-algebra case, the unitary group, the borrowed spectrum and the limits in infinite dimension. It is the general companion of [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html) and of [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html), and the wing of the parent lead [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html). The mirror in [Informational Theory](informational-theory-general-and-finite-dimensional.html) is architectural: this wing is algebra and analysis, not a Shannon/asymptotic theory. The Lie algebra of $A^{-}$ in any dimension is [The Commutator Lie Algebra of a Material Sector](the-commutator-lie-algebra-of-a-material-sector.html); in the $\mathrm{C}^{*}$-case its Banach structure, closed ideals, derivations and exponential are in [The Material Sector of a C*-Algebra](the-material-sector-of-a-c-star-algebra.html), §*The Banach Lie Algebra*.

**Standing hypothesis.** $(A,{}^{*})$ is an associative algebra over a field $k$ of characteristic not two with an involution; $A$ need not be finite-dimensional, unital, normed or topological. Where a $\mathrm{C}^{*}$-algebra is assumed, it is stated explicitly. The common setting of the algebraic categories of Part V, with the hypotheses that use the forms and the positive cone, is [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html); the orthogonality and the form lemmas are [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html) and [The Standing Hypotheses](the-standing-hypotheses.html).

## The Decomposition

**Proposition (eigenspace decomposition).** $A=A^{+}\oplus A^{-}$ and
$$
a=\tfrac12(a+a^{*})+\tfrac12(a-a^{*}),
$$
with the first summand in $A^{+}$ and the second in $A^{-}$.

*Proof.* The involution is $k$-linear of order two; its eigenvalues are $+1$ and $-1$; the displayed formula is the projection onto the eigenspaces; an element in both satisfies $a=-a$, so $a=0$ (characteristic not two).

The proof belongs to [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html); the article states the sector consequence. In a complex $*$-algebra the involution is conjugate-linear and the decomposition is real-linear; in a real $*$-algebra it is real-linear. The formulas are the same. In characteristic two the decomposition fails.

## Products and the Lie Algebra

The closure table is purely algebraic:
$$
[A^{-},A^{-}]\subseteq A^{-},\qquad
[A^{+},A^{+}]\subseteq A^{-},\qquad
[A^{+},A^{-}]\subseteq A^{+},
$$
and, for the symmetrized product $a\bullet b=\tfrac12(ab+ba)$,
$$
A^{-}\bullet A^{-}\subseteq A^{+},\qquad
A^{+}\bullet A^{+}\subseteq A^{+},\qquad
A^{+}\bullet A^{-}\subseteq A^{-}.
$$
Thus $A^{-}$ is a Lie algebra under the commutator in every dimension and $A^{+}$ is a Jordan algebra under the symmetrized product in every dimension. The sector consequence is the article [The Commutator Lie Algebra of a Material Sector](the-commutator-lie-algebra-of-a-material-sector.html) and [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html); both articles belong to [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html).

**No idempotents, no positivity.** If $e\in A^{-}$ and $e^{2}=e$, then applying ${}^{*}$ to $e^{2}=e$ gives $(e^{*})^{2}=e^{*}$, that is $(-e)^{2}=-e$; since $(-e)^{2}=e^{2}=e$, we get $e=-e$ and $e=0$. In a $\mathrm{C}^{*}$-algebra the positive cone lies in $A^{+}$, so $A^{-}\cap C_+=\{0\}$; no nonzero positive element, no order unit and no nonzero idempotent lies in $A^{-}$.

## The Central Exchange

In a complex $*$-algebra, scalar multiplication by $i$ exchanges the sectors:
$$
iA^{+}=A^{-},\qquad iA^{-}=A^{+}
$$
as real vector spaces. The exchange uses the scalar $i$ of the complex base field and requires no distinguished internal element $j\in A$ with $j^{2}=-1$. In the real case the exchange is available only after complexification; the internal exchange by a central $j$ with $j^{2}=-1$ and $\sigma(j)=-j$ is [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html), in [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html).

## The C*-Algebra Case

For a $\mathrm{C}^{*}$-algebra $A$: $A^{+}$ and $A^{-}$ are closed real subspaces; $A^{+}$ is a JB-algebra with the symmetrized product and the restriction of the $\mathrm{C}^{*}$-norm (a JBW-algebra for a von Neumann algebra); $A^{-}$ is a real Banach Lie algebra, the tangent space at $1$ of the unitary group $U(A)=\{u:u^{*}u=1\}$; the decomposition, the closure table, the no-idempotent and no-positive-element statements, the central exchange and the congruence action $x\mapsto gxg^{*}$ for invertible $g$ all survive. The one-article development is [The Material Sector of a C*-Algebra](the-material-sector-of-a-c-star-algebra.html) and [The Material Sector and the Unitary Group](the-material-sector-and-the-unitary-group.html).

## The Borrowed Spectrum

For $x\in A^{-}$, $h=-ix\in A^{+}$ is Hermitian (in the complex case) and $\sigma(x)\subseteq i\mathbb R$; equivalently $x=ih$ with $h=-ix\in A^{+}$. In a $\mathrm{C}^{*}$-algebra the continuous functional calculus of $h$ gives $f(h)\in A$ for continuous $f$; in a von Neumann algebra the spectral theorem gives a projection-valued measure whose projections lie in $A^{+}$, not in $A^{-}$. The spectral theory of $A^{-}$ is borrowed from the idempotents of the informational sector: $A^{-}$ itself has no nonzero idempotent.

## What Survives and What Fails

In infinite dimension the algebraic decomposition persists, as do the closure table, the no-idempotent/no-positive-element/no-order-unit statements, the central exchange, the tangent-space identification and the congruence action. What does not survive verbatim: finite spectral resolutions, a finite faithful trace, compactness of the state space of density matrices, a universal entropy, finite Choi rank, unique tensor products, the Wedderburn–Artin classification, primitive idempotents and the canonical forms $N,H$. The full table is [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html).

## The Real and Real-Type Cases

For a finite-dimensional real $\mathrm{C}^{*}$-algebra with a positive real-linear involution the decomposition, the no-idempotent statement, the commutator statement and the no-positive-element statement hold; there is no scalar exchange inside $A$ (it requires complexification). The minimal real-type example with a nontrivial material sector is $M_2(\mathbb R)$ with the transpose, $A^{+}=\mathrm{Sym}_2(\mathbb R)$ of real dimension $3$ and $A^{-}=\mathfrak{so}(2)$; the minimal complex example is $M_2(\mathbb C)$ with the conjugate transpose, the biquaternion instance $\mathbb B\cong M_2(\mathbb C)$.

## Limits

No state, channel, measurement, entropy or probability is defined on $A^{-}$. The category imports no physics: no matter, energy, momentum, mass shell, spacetime or dynamics. "Material" is a label of the anti-fixed sector. The general wing states the dimension-free sector consequences; the proofs of the involution algebra are in Part I.

## Summary

For an associative algebra $(A,{}^{*})$ over a field of characteristic not two, the involution splits $A=A^{+}\oplus A^{-}$ with no dimension hypothesis. $A^{-}$ is a Lie algebra under the commutator and $A^{+}$ a Jordan algebra under the symmetrized product; $A^{-}$ contains no nonzero idempotent; in the complex case scalar $i$ exchanges the sectors. For a $\mathrm{C}^{*}$-algebra, $A^{-}$ is a real Banach Lie algebra tangent to $U(A)$, $A^{+}$ is a JB-algebra, and the spectrum of $A^{-}$ is borrowed from the projections of $A^{+}$. What fails in infinite dimension is the finite-dimensional informational package, not the decomposition.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $(A,{}^{*})$ | associative algebra with involution over a field of characteristic not two |
| $A^{+}$ | informational sector, the fixed space |
| $A^{-}$ | material sector, the anti-fixed space |
| $a\bullet b$ | symmetrized product $\tfrac12(ab+ba)$ |
| $U(A)$ | unitary group |
| $C_+$ | positive cone of a $\mathrm{C}^{*}$-algebra, contained in $A^{+}$ |
| $N,H$ | the forms of the finite-dimensional wing only |

## Further Reading

- [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html). The common setting of the algebraic categories of Part V.

- [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html). The parent lead.
- [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html), [The Self-Adjoint Part of an Algebra](the-self-adjoint-part-of-an-algebra.html). The involution algebra.
- [The Material Sector of a C*-Algebra](the-material-sector-of-a-c-star-algebra.html). The $\mathrm{C}^{*}$-algebra case.
- [The Material Sector and the Unitary Group](the-material-sector-and-the-unitary-group.html). The unitary group and its Lie algebra.
- [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html). The limits table.
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The finite-dimensional derivation.
