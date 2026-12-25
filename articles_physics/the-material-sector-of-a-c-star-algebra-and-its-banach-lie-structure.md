# __The Material Sector of a $\mathrm{C}^{*}$-Algebra: The Banach Lie Algebra and the Infinite-Dimensional Boundary__

----> <a href="../articles_physics_simplified/the-material-sector-of-a-c-star-algebra-and-its-banach-lie-structure_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion material sector $\mathbb{B}_{\Phi}\cong\mathfrak u(2)$ is the finite-dimensional case of a construction that survives in every dimension. For a $\mathrm{C}^{*}$-algebra $A$ with involution ${}^{*}$ the anti-Hermitian part $A^{-}=\{x\in A:x^{*}=-x\}$ is a real Banach Lie algebra under the commutator $[x,y]=xy-yx$ and the $\mathrm{C}^{*}$-norm; its exponential is the unitary group $U(A)$, and $A^{-}$ is the tangent Lie algebra of $U(A)$ at the identity. The finite-dimensional $\mathfrak u(2)$ is the case $A=M_2(\mathbb C)$.

This article states what passes to the infinite-dimensional case and what fails. The bracket, the Jacobi identity, the inner derivations, the closed ideals and the exponential survive; the Killing form, the trace form, Cartan's criteria, the Levi decomposition, the root theory, the finite-dimensional classification of representations and the surjectivity of the exponential do not. The infinite-dimensional carrier is the algebra of observables of a state, and the derivation $\operatorname{ad}_x$ is the infinitesimal version of the inner automorphism $a\mapsto e^{tx}ae^{-tx}$, which is the same conjugation the framework uses for the rotation action.

**Conventions.** $A$ is a unital $\mathrm{C}^{*}$-algebra with involution ${}^{*}$, $A^{+}=\{x:x^{*}=x\}$ and $A^{-}=\{x:x^{*}=-x\}$, so $A=A^{+}\oplus A^{-}$ by the averaging formula. The norm is the $\mathrm{C}^{*}$-norm. A derivation of $A^{-}$ is a bounded linear map $D:A^{-}\to A^{-}$ with $D([x,y])=[Dx,y]+[x,Dy]$; the inner derivations are $\operatorname{ad}_x$, $x\in A^{-}$. The finite-dimensional biquaternion case is $A=\mathbb B\cong M_2(\mathbb C)$ with the star conjugation, $A^{-}=\mathbb{B}_{\Phi}\cong\mathfrak u(2)$.

## The Banach Lie Algebra

**Theorem (the Banach Lie algebra).** For a $\mathrm{C}^{*}$-algebra $A$ the space $A^{-}$ with the $\mathrm{C}^{*}$-norm and the bracket $[x,y]=xy-yx$ is a real Banach Lie algebra. The bracket is bounded, $\|[x,y]\|\le2\|x\|\,\|y\|$, and every inner derivation $\operatorname{ad}_x:y\mapsto[x,y]$ is bounded with $\|\operatorname{ad}_x\|\le2\|x\|$.

*Proof.* $A^{-}$ is a closed real subspace of the Banach space $A$ (the kernel of $x\mapsto x^{*}+x$), hence complete. It is closed under the commutator because $\sigma([x,y])=-[\sigma x,\sigma y]=-[x,y]$ for the involution $\sigma$ and $x,y$ anti-fixed; Jacobi follows from associativity. The norm estimate is the triangle inequality. The bound for $\operatorname{ad}_x$ is the same estimate with $y$ variable.

**Proposition (closed Lie ideals and associative ideals).** Let $\mathfrak i$ be a closed two-sided associative ideal of $A$. Then $\mathfrak i\cap A^{-}$ is a closed Lie ideal of $A^{-}$. The converse fails: the centre $i\mathbb R I$ is a Lie ideal of $\mathfrak u(n)$ but not an associative ideal of $M_n(\mathbb C)$, and for a commutative $\mathrm{C}^{*}$-algebra the bracket vanishes, so every closed real subspace of $A^{-}$ is a Lie ideal.

*Proof.* If $x\in\mathfrak i\cap A^{-}$ and $y\in A^{-}$ then $[x,y]=xy-yx\in\mathfrak i$ and $[x,y]\in A^{-}$; closedness is inherited. The centre is a Lie ideal because the algebra is reductive and it is not an ideal of the full matrix algebra. In the commutative case the bracket is zero and the Lie ideal condition is vacuous.

**Proposition (derivations).** The bounded associative derivations of a von Neumann algebra are inner (Sakai's theorem); the Lie derivations of $A^{-}$ are a separate space and are not controlled by that theorem in general. For a general $\mathrm{C}^{*}$-algebra the bounded associative derivations are inner only under additional hypotheses, and a Lie derivation of $A^{-}$ need not extend to an associative derivation of $A$. In the finite-dimensional reductive case $\mathfrak g^{-}=\mathfrak s\oplus\mathfrak z$ one has $\operatorname{Der}(\mathfrak g^{-})=\operatorname{ad}(\mathfrak s)\oplus\operatorname{End}(\mathfrak z)$ and $\operatorname{Inn}(\mathfrak g^{-})=\operatorname{ad}(\mathfrak s)$, so $\mathfrak u(2)$ has a one-dimensional space of outer derivations, the scaling of the central generator, and every derivation of $\mathfrak{su}(2)$ is inner.

*Proof.* For the finite-dimensional case: a derivation sends the commutator algebra $\mathfrak s=[\mathfrak s,\mathfrak s]$ into itself and the centre $\mathfrak z$ into itself; its restriction to $\mathfrak s$ is a derivation of a finite-dimensional semisimple algebra in characteristic zero, hence inner; its restriction to $\mathfrak z$ is an arbitrary linear endomorphism. The inner derivation $\operatorname{ad}_x$ vanishes on the centre; the remaining $\operatorname{End}(\mathfrak z)$ is the outer part.

## The Exponential and the Cayley Chart

**Proposition (the exponential and the Cayley transform).** The exponential $\exp:A^{-}\to U(A)$ is the Lie exponential of the Banach Lie algebra, is a local diffeomorphism at $0$, and takes values in the unitary group $U(A)$; $U(A)$ is a real Banach Lie group with Lie algebra $A^{-}$. For $x\in A^{-}$ with $1+x$ invertible the Cayley transform
$$
\operatorname{Cay}(x)=(1-x)(1+x)^{-1}=(1+x)^{-1}(1-x)
$$
lies in $U(A)$ and is a homeomorphism from $\{x:1+x\ \text{invertible}\}$ onto $\{u\in U(A):1+u\ \text{invertible}\}$.

*Proof.* $\exp(x)^{*}=\exp(x^{*})=\exp(-x)=\exp(x)^{-1}$, so the values are unitary; the logarithm series converges near the identity and is the local inverse. The two factors commute as polynomials in $x$, so the two expressions for the Cayley transform agree; the unitarity and the inverse formula are the finite-dimensional algebra with $x$ and $u$ interchanged.

**Proposition (the exponential is not surjective in infinite dimension).** For $A=C(S^{1})$ the unitary group is the group of continuous maps $S^{1}\to U(1)$; an exponential $\exp(if)$ has a continuous argument and winding number zero, while $z\mapsto z$ has winding number one and is not an exponential. In finite dimension $\exp:\mathfrak u(n)\to U(n)$ is surjective; the failure is an infinite-dimensional phenomenon tied to the topology of the unitary group.

*Proof.* A continuous logarithm of a map of winding number one would give a continuous argument, hence a homotopy of the winding number to zero, a contradiction. The finite-dimensional surjectivity uses the spectral theorem for a unitary matrix.

## What Survives and What Fails

| finite-dimensional structure | survives in the Banach case? |
|---|---|
| commutator bracket, Jacobi, alternation | yes |
| closed Lie ideals, derived algebra, nilpotency and solvability | yes |
| bounded inner derivations $\operatorname{ad}_x$ | yes |
| exponential and Cayley chart, local diffeomorphism | yes |
| equivalence $A^{-}=T_1U(A)$ and the unitary group | yes |
| Killing form and trace form | no: no finite operator trace on $A^{-}$ in general |
| Cartan's criteria, Killing radical, Levi decomposition | no: finite-dimensional theorems |
| root theory and Cartan subalgebras | no: finite-dimensional algebraic theory |
| finite-dimensional representation classification | no: the algebra is infinite-dimensional |
| surjectivity of the exponential | no: fails for $C(S^{1})$ |

**The Killing form does not pass.** The definition $K(x,y)=\operatorname{tr}(\operatorname{ad}_x\operatorname{ad}_y)$ uses a trace of an operator on an infinite-dimensional space; no such trace is defined for a general Banach Lie algebra, and for $A=B(H)$ the usual operator trace is not finite on all of $B(H)$. An invariant bilinear form requires a trace functional or a state, and the $\mathrm{C}^{*}$-algebra has states but no canonical finite trace. A quadratic Casimir built from the Killing form therefore has no infinite-dimensional analogue; a Casimir may be built from a chosen trace or from a chosen invariant bilinear form, and the choice is extra data.

**The finite-dimensional classification does not pass.** The radical and nilradical still make sense as subspaces of $A^{-}$, but the theorem that the radical is the kernel of the Killing form ($\operatorname{rad}\mathfrak g=\ker K$), Cartan's criterion for semisimplicity, the Levi decomposition and the Wedderburn reduction of $A$ are finite-dimensional theorems without a general Banach substitute. The Banach Lie algebra can be simple, can have closed Lie ideals not coming from associative ideals, and can have derivations that are not inner.

## The Physical Reading

**The carrier.** In the finite-dimensional framework the field is valued in $\mathbb B_{\Phi}$ and the symmetry algebra is $\mathfrak u(2)$. In the infinite-dimensional framework the carrier is a $\mathrm{C}^{*}$-algebra of observables and the symmetry algebra is $A^{-}$ with the $\mathrm{C}^{*}$-norm; the norm is the uniform bound on the field operator, and the norm estimate $\|[x,y]\|\le2\|x\|\|y\|$ is the statement that the commutator is a bounded operator. The algebra of observables of the GNS construction of a state is the concrete $\mathrm{C}^{*}$-algebra in which the states, the Born weights and the representations live ([The Hermitian GNS Construction in the Biquaternion Framework](the-hermitian-gns-construction-in-the-biquaternion-framework.html)). The biquaternion algebra is the finite-dimensional case of the same construction.

**The derivation is the infinitesimal inner automorphism.** The map $\operatorname{ad}_x$ is the derivative at $t=0$ of $a\mapsto e^{tx}ae^{-tx}$. In the biquaternion case the same conjugation by a unit-norm rotor is the Lorentz action on the algebra, and $\operatorname{ad}_{i\vec e_k}$ is the rotation generator of the adjoint action ([Integer-Spin Quantization and the Adjoint Action on the Material Sector in Biquaternionic Form](integer-spin-quantization-and-the-adjoint-action-on-the-material-sector-in-biquaternionic-form.html)). The finite-dimensional statement is exactly this: the inner derivations are the infinitesimal rotations, they preserve the material sector, and the Lie bracket of derivations is the derivation of the bracket. In infinite dimension the same formula holds with $A^{-}$ replacing $\mathfrak u(2)$ and the $\operatorname{ad}$ still bounded.

**The exponential and the Cayley transform.** The passage from the algebra to the group is the exponential, and the Cayley transform is a chart that avoids the failure points of the exponential. In the finite-dimensional biquaternion case every unitary of the connected compact group is an exponential; in the infinite-dimensional case the identity component is not covered by the exponential alone, and the Cayley transform is the coordinate chart on the open dense set where the exponential's formula can fail. The physical statement is that the group of the algebra's unitary symmetries is a Banach Lie group with the algebra $A^{-}$ as its tangent at the identity, exactly as the compact group $\mathrm U(2)$ has tangent algebra $\mathfrak u(2)$.

**The missing quadratic Casimir.** In the finite-dimensional reductive case the quadratic Casimir is built from a nondegenerate invariant form, and on $\mathfrak u(2)$ the Killing form does not see the central generator ([Invariant Forms and the Casimir of a Material Lie Algebra](../articles_maths/invariant-forms-and-the-casimir-of-a-material-lie-algebra.html)). In infinite dimension the trace form is unavailable, so a quadratic Casimir requires a trace functional or a state; there is no canonical one. This is the exact point at which the finite-dimensional symmetry bookkeeping stops: the bracket survives, the Casimir does not.

## Failure Loci

The Banach Lie algebra is not a finite-dimensional algebra, and it has no Killing form, no operator trace of an adjoint composition in general, no Cartan criteria, no Levi decomposition and no finite-dimensional representation classification; the exponential is not surjective for $C(S^{1})$; the derivation space is not controlled by the associative derivations of $A$ except in the von Neumann case of Sakai's theorem. The algebra $A^{-}$ is a real Banach Lie algebra but not a Lie algebra over the complex field unless $A$ is complex with a conjugate-linear involution, in which case $A^{-}$ is a real form of the complex-to-real structure and not a complex Lie algebra. The root theory, Cartan subalgebras, real forms and finite-dimensional representation theory of the first sections do not pass; they belong to the finite-dimensional reductive theory.

## Summary

- For a $\mathrm{C}^{*}$-algebra $A$ the anti-Hermitian part $A^{-}$ is a real Banach Lie algebra with the $\mathrm{C}^{*}$-norm and the commutator, and $\|[x,y]\|\le2\|x\|\,\|y\|$; its exponential is the unitary group $U(A)$ and $A^{-}=T_1U(A)$.
- The closed associative ideals cut out closed Lie ideals, but not conversely; the centre of $\mathfrak u(n)$ is a Lie ideal and not an associative ideal.
- Inner derivations are bounded with $\|\operatorname{ad}_x\|\le2\|x\|$; in finite dimension $\operatorname{Der}(\mathfrak g^{-})=\operatorname{ad}(\mathfrak s)\oplus\operatorname{End}(\mathfrak z)$, so $\mathfrak u(2)$ has a one-dimensional outer derivation space, and in the von Neumann case bounded associative derivations are inner by Sakai's theorem.
- The exponential is a local diffeomorphism and the Cayley transform is a chart; the exponential is not surjective for $C(S^{1})$, where the winding number is the obstruction.
- The Killing form, the trace form, Cartan's criteria, the Levi decomposition, the root theory and the finite-dimensional representation classification do not pass; the bracket, the ideals, the inner derivations, the exponential and the local group structure do.
- **Failure case.** No finite trace is available in general and no canonical quadratic Casimir exists; the exponential fails to be surjective in infinite dimension.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $A$ | $\mathrm{C}^{*}$-algebra with involution ${}^{*}$ |
| $A^{+},A^{-}$ | Hermitian and anti-Hermitian parts; $A^{-}$ is the material sector |
| $[x,y]=xy-yx$ | Commutator; bounded with $\|[x,y]\|\le2\|x\|\|y\|$ |
| $\operatorname{ad}_x$ | Inner derivation $y\mapsto[x,y]$ |
| $U(A)$ | Unitary group; real Banach Lie group with Lie algebra $A^{-}$ |
| $\operatorname{Cay}(x)=(1-x)(1+x)^{-1}$ | Cayley transform; chart into $U(A)$ |
| $A=M_2(\mathbb C)$ | Finite-dimensional case; $A^{-}=\mathfrak u(2)=\mathbb{B}_{\Phi}$ |

## Further Reading

- [The Material Sector of a C*-Algebra](../articles_maths/the-material-sector-of-a-c-star-algebra.html), for the Banach Lie algebra, the exponential and the failures.
- [Material Theory: The Material Sector of a General Algebra](../articles_maths/material-theory-the-material-sector-of-a-general-algebra.html), for the dimension-free wing.
- [Hilbert's Fifth Problem and Infinite-Dimensional Lie Theory](../articles_maths/hilberts-fifth-problem-and-infinite-dimensional-lie-theory.html), for the general Banach and Fréchet Lie theory.
- [The Unitary Lie Algebra](../articles_maths/the-unitary-lie-algebra.html), for the sesquilinear statement and the inner derivations.
- [Invariant Forms and the Casimir of a Material Lie Algebra](../articles_maths/invariant-forms-and-the-casimir-of-a-material-lie-algebra.html), for the finite-dimensional Casimir and the degeneracy on the centre.
- [The Hermitian GNS Construction in the Biquaternion Framework](the-hermitian-gns-construction-in-the-biquaternion-framework.html), for the states and representations on the algebra of observables.
- Shôichirô Sakai, "Derivations of $W^{*}$-algebras", *Annals of Mathematics* 83 (1966) 273–279, for inner derivations of von Neumann algebras.
- John B. Conway, *A Course in Functional Analysis* (Springer, 2nd ed. 1990), for the $\mathrm{C}^{*}$-algebra and unitary group background.
- Wilhelm Magnus, *On the Exponential Solution of Differential Equations for a Linear Operator* (1954), and the Baker–Campbell–Hausdorff series in a Banach Lie algebra.
