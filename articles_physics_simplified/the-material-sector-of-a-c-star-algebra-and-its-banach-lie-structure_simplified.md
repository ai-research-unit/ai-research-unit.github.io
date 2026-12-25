# __The Material Sector of a $\mathrm{C}^{*}$-Algebra: The Banach Lie Algebra and the Infinite-Dimensional Boundary (simplified)__

----> <a href="../articles_physics/the-material-sector-of-a-c-star-algebra-and-its-banach-lie-structure.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For a $\mathrm{C}^{*}$-algebra $A$ the anti-Hermitian part $A^{-}=\{x\in A:x^{*}=-x\}$ is a real Banach Lie algebra under the commutator and the $\mathrm{C}^{*}$-norm, with $\|[x,y]\|\le2\|x\|\,\|y\|$; its exponential is the unitary group $U(A)$ and $A^{-}=T_1U(A)$. The bracket, the closed Lie ideals, the bounded inner derivations, the exponential and the Cayley chart survive; the Killing form, the trace form, Cartan's criteria, the Levi decomposition, the root theory, the finite-dimensional representation classification and the surjectivity of the exponential do not.

**Symbols:** $A$ is a unital $\mathrm{C}^{*}$-algebra with involution ${}^{*}$; $A^{+}=\{x:x^{*}=x\}$, $A^{-}=\{x:x^{*}=-x\}$, $A=A^{+}\oplus A^{-}$; a derivation of $A^{-}$ is a bounded linear $D$ with $D([x,y])=[Dx,y]+[x,Dy]$; inner derivations are $\operatorname{ad}_x$, $x\in A^{-}$. The finite-dimensional case is $A=M_2(\mathbb C)$, $A^{-}=\mathfrak u(2)=\mathbb{B}_{\Phi}$.

## The Load-Bearing Ideas

### 1. The Banach Lie algebra

$A^{-}$ is the kernel of $x\mapsto x^{*}+x$, a closed real subspace of the Banach space $A$, hence complete. It is closed under the commutator because $\sigma([x,y])=-[\sigma x,\sigma y]=-[x,y]$ for $x,y$ anti-fixed, and Jacobi is inherited from associativity. The norm estimate is the triangle inequality, and every inner derivation $\operatorname{ad}_x:y\mapsto[x,y]$ is bounded with $\|\operatorname{ad}_x\|\le2\|x\|$.

A closed two-sided associative ideal $\mathfrak i$ cuts out a closed Lie ideal $\mathfrak i\cap A^{-}$, but the converse fails: the centre $i\mathbb R I$ of $\mathfrak u(n)$ is a Lie ideal and not an associative ideal, and for a commutative $\mathrm{C}^{*}$-algebra the bracket is zero so every closed real subspace is a Lie ideal. In finite dimension $\operatorname{Der}(\mathfrak g^{-})=\operatorname{ad}(\mathfrak s)\oplus\operatorname{End}(\mathfrak z)$ and $\operatorname{Inn}(\mathfrak g^{-})=\operatorname{ad}(\mathfrak s)$, so $\mathfrak u(2)$ has a one-dimensional space of outer derivations (scaling of the central generator) and every derivation of $\mathfrak{su}(2)$ is inner. The bounded associative derivations of a von Neumann algebra are inner (Sakai), but the Lie derivations of $A^{-}$ are a separate space and a Lie derivation of $A^{-}$ need not extend to an associative derivation of $A$.

### 2. The exponential and the Cayley chart

$\exp:A^{-}\to U(A)$ is the Lie exponential of the Banach Lie algebra, a local diffeomorphism at $0$, with values in $U(A)$ because $\exp(x)^{*}=\exp(x^{*})=\exp(-x)=\exp(x)^{-1}$; $U(A)$ is a real Banach Lie group with Lie algebra $A^{-}$. For $1+x$ invertible,
$$
\operatorname{Cay}(x)=(1-x)(1+x)^{-1}=(1+x)^{-1}(1-x)
$$
lies in $U(A)$ and is a homeomorphism from $\{x:1+x\ \text{invertible}\}$ onto $\{u\in U(A):1+u\ \text{invertible}\}$; the two expressions agree because the factors are polynomials in $x$.

The exponential is not surjective in infinite dimension: for $A=C(S^{1})$ the unitary group is the continuous maps $S^{1}\to U(1)$, an exponential $\exp(if)$ has a continuous argument and winding number zero, while $z\mapsto z$ has winding number one and is not an exponential. In finite dimension $\exp:\mathfrak u(n)\to U(n)$ is surjective by the spectral theorem; the failure is tied to the topology of the unitary group.

### 3. What survives and what fails

| finite-dimensional structure | survives in the Banach case? |
|---|---|
| commutator bracket, Jacobi, alternation | yes |
| closed Lie ideals, derived algebra, nilpotency and solvability | yes |
| bounded inner derivations $\operatorname{ad}_x$ | yes |
| exponential and Cayley chart, local diffeomorphism | yes |
| $A^{-}=T_1U(A)$ and the unitary group | yes |
| Killing form and trace form | no: no finite operator trace in general |
| Cartan's criteria, Killing radical, Levi decomposition | no: finite-dimensional theorems |
| root theory and Cartan subalgebras | no: finite-dimensional algebraic theory |
| finite-dimensional representation classification | no: the algebra is infinite-dimensional |
| surjectivity of the exponential | no: fails for $C(S^{1})$ |

The Killing form does not pass: $K(x,y)=\operatorname{tr}(\operatorname{ad}_x\operatorname{ad}_y)$ uses a trace of an operator on an infinite-dimensional space, and for $A=B(H)$ the operator trace is not finite on all of $B(H)$. An invariant bilinear form needs a trace functional or a state; a $\mathrm{C}^{*}$-algebra has states but no canonical finite trace. The radical and nilradical still make sense, but $\operatorname{rad}\mathfrak g=\ker K$, Cartan's criterion, the Levi decomposition and the Wedderburn reduction are finite-dimensional theorems without a general Banach substitute: the Banach Lie algebra can be simple, have closed Lie ideals not coming from associative ideals, and have non-inner derivations.

### 4. The physical reading

In the finite-dimensional framework the field is valued in $\mathbb{B}_{\Phi}$ and the symmetry algebra is $\mathfrak u(2)$; in the infinite-dimensional framework the carrier is a $\mathrm{C}^{*}$-algebra of observables and the symmetry algebra is $A^{-}$ with the $\mathrm{C}^{*}$-norm, the uniform bound on the field operator. The derivation $\operatorname{ad}_x$ is the derivative at $t=0$ of the inner automorphism $a\mapsto e^{tx}ae^{-tx}$; in the biquaternion case the same conjugation by a unit-norm rotor is the Lorentz action and $\operatorname{ad}_{i\vec e_k}$ is the rotation generator of the adjoint action. The Cayley transform is the chart that avoids the failure points of the exponential, so the unitary symmetry group remains a Banach Lie group with tangent algebra $A^{-}$. The exact stopping point of the finite-dimensional bookkeeping is the Casimir: the bracket survives, but the quadratic Casimir needs an invariant form or a trace functional and a $\mathrm{C}^{*}$-algebra supplies neither canonically.

## Five-Sentence Summary

1. For a $\mathrm{C}^{*}$-algebra $A$ the anti-Hermitian part $A^{-}$ is a real Banach Lie algebra with the commutator and the $\mathrm{C}^{*}$-norm, $\|[x,y]\|\le2\|x\|\,\|y\|$, and its exponential is the unitary group $U(A)$ with $A^{-}=T_1U(A)$.
2. Closed associative ideals cut out closed Lie ideals but not conversely, and the centre of $\mathfrak u(n)$ is a Lie ideal that is not an associative ideal.
3. Inner derivations are bounded with $\|\operatorname{ad}_x\|\le2\|x\|$; in finite dimension $\operatorname{Der}(\mathfrak g^{-})=\operatorname{ad}(\mathfrak s)\oplus\operatorname{End}(\mathfrak z)$, and for a von Neumann algebra bounded associative derivations are inner by Sakai's theorem.
4. The exponential is a local diffeomorphism and the Cayley transform a chart, but the exponential is not surjective for $C(S^{1})$, where the winding number is the obstruction.
5. The Killing form, trace form, Cartan criteria, Levi decomposition, root theory and finite-dimensional representation classification do not pass, while the bracket, ideals, inner derivations, exponential and local group structure do.

## One-Sentence Version

The material sector of a $\mathrm{C}^{*}$-algebra is a real Banach Lie algebra whose bracket, ideals, inner derivations and local exponential structure survive every dimension, while the Killing form, Cartan criteria, root theory and surjectivity of the exponential belong to the finite-dimensional theory.

## What This Simplification Omits

- The full introductions and companion lists, the detailed proofs of the associativity and Jacobi steps, the discussion of outer derivations for a general $\mathrm{C}^{*}$-algebra, the GNS and modular-flow paragraphs, the failure-loci section, the summary, the notation table and the further reading.

Kept: all norm estimates and the derivation bound; the closed-ideal statement and its converse failure; the outer-derivation computation for reductive algebras; the Sakai and Lie-derivation caveat; the exponential, Cayley formula and winding-number failure; the full survives/fails table; the unavailability of the Killing and trace forms; and the physical carrier and inner-automorphism reading.
