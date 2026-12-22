# __Material Theory on Biquaternions: The Material Sector, Forms and Strata__

## Introduction

This is the lead article of the **Material Theory on Biquaternions** series. It fixes the object every later article uses: the anti-Hermitian subspace of the biquaternion algebra, its real form and its Lie algebra structure, the two quadratic forms that survive there, the null cone and the four strata, and the congruence action. Everything is stated inside the algebra; no physical model, no state, no channel and no entropy enters the definitions.

The general theory of the material sector is the Part V category **Material Theory**, whose lead is [Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html); the present series is its biquaternion instance. The counterpart series is [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html), which works on the Hermitian subspace. The comparison series is [Informational-Material Synthesis on Biquaternions: The Two Sectors, Comparison and Relations](synthesis-on-biquaternions-the-two-sectors-comparison-and-relations.html), the third series under the same parent. The vocabulary is the one of the reserved-letters conventions: the biquaternion algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t=1$ and $\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$, $\vec e_x\vec e_y=\vec e_z$ cyclically, and with the central scalar $i$, $i^2=-1$.

**Definition (the material sector).** The anti-Hermitian subspace of the biquaternion algebra,
$$
\mathbb{B}_\Phi=\{Q\in\mathbb{B}:Q^{*}=-Q\}=\{i p_0e_t+\vec p: p_0\in\mathbb{R},\ \vec p\in\mathbb{R}^3\},
$$
the fixed space of the anti-Hermitian involution, is also named the **material sector**. Its complementary Hermitian subspace is the informational sector, treated in [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html).

The sector names are fixed by [Reserved Letters Conventions](reserved-letters-conventions.html). The material sector carries no positive cone, no non-zero idempotent and no non-zero square-zero element; these absences, not a physical reading, are what make it a separate theory.

| convention | fixed usage |
|---|---|
| algebra | $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, $e_t=1$, $\vec e_k$ the basis of the vector block |
| material sector | $\mathbb{B}_\Phi=\{Q:Q^*=-Q\}=\{ip_0e_t+\vec p\}$ |
| informational sector | $\mathbb{B}_\Psi=\{Q:Q^*=Q\}=\{t e_t+i\vec s\}$ |
| forms | $H(Q)=\mathrm{Sc}(QQ^*)$, $P(Q)=\mathrm{Sc}(QQ)=-H(Q)$ on $\mathbb{B}_\Phi$, $N(Q)=\mathrm{Sc}(Q^{\natural}Q)$ |
| scalar convention | $\mathrm{Sc}$ is the coefficient of $e_t$; the matrix trace $2\,\mathrm{Sc}$ belongs to the named matrix image |
| congruence | $\mathrm{Sd}_Q(X)=QXQ^*$ |
| null cone | $\mathcal{N}_\Phi=\{X\in\mathbb{B}_\Phi\setminus\{0\}:N(X)=0\}$ |

## The Element and the Real Form

Write
$$
X=i p_0e_t+\vec p,\qquad p_0\in\mathbb{R},\qquad \vec p=p_x\vec e_x+p_y\vec e_y+p_z\vec e_z\in\mathbb{R}^3 .
$$
The real basis is $(ie_t,\vec e_x,\vec e_y,\vec e_z)$ and $\dim_{\mathbb{R}}\mathbb{B}_\Phi=4$. The star ${}^{*}$ is the Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$; on the flat element it sends $ip_0e_t+\vec p\mapsto-ip_0e_t-\vec p$. The slice splits as $A_2\oplus B_1$ with $A_2=i\mathbb{R}e_t$ and $B_1=\mathbb{R}\vec e_x\oplus\mathbb{R}\vec e_y\oplus\mathbb{R}\vec e_z$.

The four conjugations of $\mathbb{B}$ preserve the slice and act by the four sign patterns $(+,+)$, $(+,-)$, $(-,+)$, $(-,-)$ on the two blocks; they are listed in [The Element, the Conjugations and the Lie Algebra in the Material Sector](material-theory-element-conjugations-and-the-lie-algebra.html).

## The Lie Algebra

A product of two elements of the slice has the symmetric and the alternating parts
$$
XY-YX=2\,\vec p\times\vec q\in\mathbb{B}_\Phi,
\qquad
XY+YX=-2(p_0q_0+\vec p\cdot\vec q)e_t+2i(p_0\vec q+q_0\vec p)\in\mathbb{B}_\Psi .
$$
So the product leaves $\mathbb{B}_\Phi$; the commutator closes in $\mathbb{B}_\Phi$ and the anticommutator closes in $\mathbb{B}_\Psi$. Under the commutator, with centre $i\mathbb{R}e_t$ and derived algebra the vector block $\mathbb{R}^3$ with bracket $2\vec p\times\vec q$,
$$
\mathbb{B}_\Phi\cong\mathfrak{u}(2)\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2).
$$
It is closed under no symmetric plain product. It has no non-zero idempotent and no non-zero square-zero element, and the six remarkable subspaces of the algebra meet it in $0$, $A_2$, $B_1$ or the whole slice; the account is in article 1.

## The Forms and the Two Quadratics

The four forms of the algebra restrict to the slice as follows:

$$
H(X)=p_0^2+|\vec p|^2,\qquad P(X)=-H(X),\qquad
N(X)=-p_0^2+|\vec p|^2,\qquad \mathrm{Kr}(X)=-N(X),
$$
where $H=\mathrm{Sc}(Q_1Q_2^*)$, $P=\mathrm{Sc}(Q_1Q_2)$, $N=\mathrm{Sc}(Q_1^{\natural}Q_2)$ and $\mathrm{Kr}=\mathrm{Sc}(Q_1^{\natural}Q_2^*)$ are the Euclidean, the plain, the quaternionic and the Krein forms. The two independent quadratics recover the coordinates:
$$
H+N=2|\vec p|^2,\qquad H-N=2p_0^2,\qquad P+N=2(\mathrm{Sc}\,X)^2 .
$$
$N$ is multiplicative, $N(XY)=N(X)N(Y)$, and its zero set defines the zero divisors; $H$ is positive definite but not multiplicative. The polarizations and the inertias $(4,0),(0,4),(3,1),(1,3)$ are in [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html).

## The Null Cone and the Four Strata

The material null cone is
$$
\mathcal{N}_\Phi=\{X\in\mathbb{B}_\Phi\setminus\{0\}:N(X)=0\}=\{ip_0e_t+\vec p:p_0^2=|\vec p|^2\},
$$
the punctured part of a double cone of real dimension three with apex at the origin. With the regularity predicate $N$ and the radiality predicate $B^2=Q_x^2+Q_y^2+Q_z^2$, which on the slice equals $|\vec p|^2$, the slice splits into four strata:

| stratum | condition | real dimension | components |
|---|---|---:|---|
| $\Sigma_{11}$ regular radial | $N\neq0,\ \vec p\neq0$ | $4$ | $N<0$ with $p_0>0$, $N<0$ with $p_0<0$, and $N>0$ |
| $\Sigma_{10}$ regular non-radial | $p_0\neq0,\ \vec p=0$ | $1$ | the two half-lines of $i\mathbb{R}e_t$ |
| $\Sigma_{01}$ non-regular radial | $p_0^2=\lvert\vec p\rvert^2,\ \vec p\neq0$ | $3$ | the two sheets of $\mathcal{N}_\Phi$ |
| $\Sigma_{00}$ non-regular non-radial | $p_0=0,\ \vec p=0$ | $0$ | the origin |

Multiplication by the central $i$ maps $\mathbb{B}_\Phi$ onto $\mathbb{B}_\Psi$ and carries each stratum to the stratum of the same indices, because it negates both $N$ and $B^2$. On the cone the bridge identity is
$$
X=2ip_0\,\tilde\Pi_{\mathrm{id},--}(\vec n),\qquad \tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n),\qquad p_0=\pm|\vec p|,\qquad \vec n=\vec p/p_0,
$$
so the non-zero lightlike material elements are exactly the imaginary multiples of the rank-one Hermitian idempotents. The strata and this identity are the content of [The Four Strata of Regularity and Radiality in the Material Sector](material-theory-four-strata-of-regularity-and-radiality.html).

## The Congruence Action

Every $Q\in\mathbb{B}$ defines $\mathrm{Sd}_Q(X)=QXQ^*$, which maps $\mathbb{B}_\Phi$ into itself; on invertible $Q$ the action factors through the effective group $\mathrm{PSL}_2(\mathbb{C})$, the proper orthochronous Lorentz group of the quadratic $p_0^2-|\vec p|^2$. Its norm identity is
$$
N(\mathrm{Sd}_Q(X))=|N(Q)|^2N(X),
$$
so $N$ is preserved exactly when $|N(Q)|=1$; on a real slice this is $N(Q)=\pm1$. The unitary subgroup $Q^*Q=e_t$ preserves $H$. Off the zero-divisor cone the congruence is invertible; at a non-zero null parameter it drops to rank one. The orbits and the operator theory are in [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html).

## Order of the Series

The core is the lead and nine articles.

1. [The Element, the Conjugations and the Lie Algebra in the Material Sector](material-theory-element-conjugations-and-the-lie-algebra.html)
2. [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html)
3. [The Squaring Map and the Level Sets of $N$ in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html)
4. [The Four Strata of Regularity and Radiality in the Material Sector](material-theory-four-strata-of-regularity-and-radiality.html)
5. [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html)
6. [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html)
7. [The Derivative, the Regular Functions and the Wave Operator in the Material Sector](material-theory-derivative-regularity-and-the-dalembertian.html)
8. [The Transform, the Roots and the Singular Sets in the Material Sector](material-theory-fourier-transform-and-plancherel.html)
9. [The Symplectic Form, the Norm Cone and the Lagrangian Material Slice](material-theory-symplectic-structure-and-exterior-square.html)

## Limits

The series does not define a physical model, a four-momentum, an energy, a mass shell, a spacetime, a wave equation or a gauge field; those readings belong to the physics *Material Sector* articles and are not used here. It does not define a state, a positive cone, a channel, a measurement, a POVM, a register, an entropy, a relative entropy, a thermal state, a protocol or a code; those objects have no material counterpart and belong to the informational series. The sector name is a name: no article claims that one sector is more fundamental than the other, and the only passage from one type of object to the other is the stratum map by the central $i$ and the idempotent identity above.

## Summary

The material sector is the anti-Hermitian slice $\mathbb{B}_\Phi=\{ip_0e_t+\vec p\}$, a four-real-dimensional real form whose commutator algebra is $\mathfrak{u}(2)$ and which is closed under no symmetric plain product. Its four forms collapse to $H$, $P=-H$, $N$ and the Krein form $-N$; the identities $H\pm N$ recover $p_0^2$ and $|\vec p|^2$; the multiplicative form $N$ defines the null cone and the four strata; and the congruence $\mathrm{Sd}_Q$ acts on the slice with norm multiplier $|N(Q)|^2$. The Hermitian counterpart is the informational sector, reached by multiplication by the central $i$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}$ | $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ |
| $\mathbb{B}_\Phi,\mathbb{B}_\Psi$ | material sector and informational sector |
| $X=ip_0e_t+\vec p$ | material element with $p_0\in\mathbb{R}$, $\vec p\in\mathbb{R}^3$ |
| $H,P,N,\mathrm{Kr}$ | $\mathrm{Sc}(Q_1Q_2^*)$, $\mathrm{Sc}(Q_1Q_2)$, $\mathrm{Sc}(Q_1^{\natural}Q_2)$, $\mathrm{Sc}(Q_1^{\natural}Q_2^*)$ |
| $B^2$ | $Q_x^2+Q_y^2+Q_z^2$; equals $\lvert\vec p\rvert^2$ on $\mathbb{B}_\Phi$ |
| $\mathcal{N}_\Phi$ | the material null cone $\{N=0\}\setminus\{0\}$ |
| $\mathrm{Sd}_Q$ | $X\mapsto QXQ^*$ |

## Further Reading

- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The two slices and the star that cuts them.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The four forms and their Gram matrices.
- [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html). The norm table including the Krein form.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html). The strata predicate in the full algebra.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The counterpart series on $\mathbb{B}_\Psi$.
