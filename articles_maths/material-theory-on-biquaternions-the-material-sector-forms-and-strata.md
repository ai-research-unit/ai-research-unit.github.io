# __Material Theory on Biquaternions: The Material Sector, Forms and Strata__

## Introduction

This is the lead article of the **Material Theory on Biquaternions** series. It fixes the object every later article uses: the anti-Hermitian subspace of the biquaternion algebra, its real form and its Lie algebra structure, the two quadratic forms that survive there, the N-null cone and the four strata, and the congruence action. Everything is stated inside the algebra; no physical model, no state, no channel and no entropy enters the definitions.

The general theory of the material sector is the Part V category **Material Theory** ([Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html)); the biquaternion series is the instance of its finite-dimensional wing, whose lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html). The parent lead is [Informational-Material Theory on Biquaternions: The Common Setting](informational-material-theory-on-biquaternions.html), the common object is [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html), and the comparison series is [The Two Sectors and Informational-Material Relations on Biquaternions](the-two-sectors-and-informational-material-relations-on-biquaternions.html). The counterpart series is [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html), which works on the Hermitian subspace. The vocabulary is the one of the reserved-letters conventions: the biquaternion algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t=1$ and $\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$, $\vec e_x\vec e_y=\vec e_z$ cyclically, and with the central scalar $i$, $i^2=-1$.

**Definition (the material sector).** The anti-Hermitian subspace of the biquaternion algebra,
$$
\mathbb{B}_\Phi=\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=-\tilde Q\}=\{i q'_te_t+\vec q: q'_t\in\mathbb{R},\ \vec q\in\mathbb{R}^3\},
$$
the fixed space of the anti-Hermitian involution, is also named the **material sector**. Its complementary Hermitian subspace is the informational sector, treated in [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html).

The sector names are fixed by [Reserved Letters Conventions](reserved-letters-conventions.html). The material sector carries no positive cone, no non-zero idempotent and no non-zero square-zero element; these absences, not a physical reading, are what make it a separate theory.

| convention | fixed usage |
|---|---|
| algebra | $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, $e_t=1$, $\vec e_k$ the basis of the vector block |
| material sector | $\mathbb{B}_\Phi=\{\tilde Q:\tilde Q^*=-\tilde Q\}=\{iq'_te_t+\vec q\}$ |
| informational sector | $\mathbb{B}_\Psi=\{\tilde Q:\tilde Q^*=\tilde Q\}=\{q_te_t+i\vec q'\}$ |
| forms | $H(\tilde Q)=\mathrm{Sc}(\tilde Q\tilde Q^*)$, $P(\tilde Q)=\mathrm{Sc}(\tilde Q\tilde Q)=-H(\tilde Q)$ on $\mathbb{B}_\Phi$, $N(\tilde Q)=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)$ |
| scalar convention | $\mathrm{Sc}$ is the coefficient of $e_t$; the matrix trace $2\,\mathrm{Sc}$ belongs to the named matrix image |
| congruence | $\mathrm{Sd}_{\tilde Q}(\tilde Q_1)=\tilde Q\tilde Q_1\tilde Q^*$ |
| N-null cone | $\mathcal{N}_\Phi=\{\tilde Q\in\mathbb{B}_\Phi\setminus\{0\}:N(\tilde Q)=0\}$ |

## The Element and the Real Form

Write
$$
\tilde Q=iq'_te_t+\vec q,\qquad q'_t\in\mathbb{R},\qquad \vec q=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z\in\mathbb{R}^3 .
$$
The real basis is $(ie_t,\vec e_x,\vec e_y,\vec e_z)$ and $\dim_{\mathbb{R}}\mathbb{B}_\Phi=4$. The star ${}^{*}$ is the Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$; on the slice it sends $iq'_te_t+\vec q\mapsto-iq'_te_t-\vec q$. The slice splits as $A_2\oplus B_1$ with $A_2=i\mathbb{R}e_t$ and $B_1=\mathbb{R}\vec e_x\oplus\mathbb{R}\vec e_y\oplus\mathbb{R}\vec e_z$.

The four conjugations of $\mathbb{B}$ preserve the slice and act by the four sign patterns $(+,+)$, $(+,-)$, $(-,+)$, $(-,-)$ on the two blocks; they are listed in [The Element, the Conjugations, the Lie Algebra and the Adjoint Action in the Material Sector](material-theory-element-conjugations-and-the-lie-algebra.html).

## The Lie Algebra

A product of two elements of the slice has the symmetric and the alternating parts
$$
\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1=2\,\vec q_1\times\vec q_2\in\mathbb{B}_\Phi,
\qquad
\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1=-2(q'_{1t}q'_{2t}+\vec q_1\cdot\vec q_2)e_t+2i(q'_{1t}\vec q_2+q'_{2t}\vec q_1)\in\mathbb{B}_\Psi .
$$
So the product leaves $\mathbb{B}_\Phi$; the commutator closes in $\mathbb{B}_\Phi$ and the anticommutator closes in $\mathbb{B}_\Psi$. Under the commutator, with centre $i\mathbb{R}e_t$ and derived algebra the vector block $\mathbb{R}^3$ with bracket $2\vec q_1\times\vec q_2$,
$$
\mathbb{B}_\Phi\cong\mathfrak{u}(2)\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2).
$$
It is closed under no symmetric plain product. It has no non-zero idempotent and no non-zero square-zero element, and the six remarkable subspaces of the algebra meet it in $0$, $A_2$, $B_1$ or the whole slice; the account is in article 1. The general axioms of a Lie algebra and of a Jordan algebra, and the admissibility conditions on the two halves of a product, are [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html).

## The Forms and the Two Quadratics

The four forms of the algebra restrict to the slice as follows:

$$
H(\tilde Q)=q'_t{}^2+|\vec q|^2,\qquad P(\tilde Q)=-H(\tilde Q),\qquad
N(\tilde Q)=-q'_t{}^2+|\vec q|^2,\qquad \mathrm{Kr}(\tilde Q)=-N(\tilde Q),
$$
where $H=\mathrm{Sc}(\tilde Q_1\tilde Q_2^*)$, $P=\mathrm{Sc}(\tilde Q_1\tilde Q_2)$, $N=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$ and $\mathrm{Kr}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^*)$ are the Euclidean, the plain, the quaternionic and the Krein forms. The two independent quadratics recover the coordinates:
$$
H+N=2|\vec q|^2,\qquad H-N=2q'_t{}^2,\qquad P+N=2(\mathrm{Sc}\,\tilde Q)^2 .
$$
$N$ is multiplicative, $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$, and its zero set defines the zero divisors; $H$ is positive definite but not multiplicative. The polarizations and the inertias $(4,0),(0,4),(3,1),(1,3)$ are in [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html).

## The N-Null Cone and the Four Strata

The material N-null cone is
$$
\mathcal{N}_\Phi=\{\tilde Q\in\mathbb{B}_\Phi\setminus\{0\}:N(\tilde Q)=0\}=\{iq'_te_t+\vec q:q'_t{}^2=|\vec q|^2\},
$$
the punctured part of a double cone of real dimension three with apex at the origin. With the regularity predicate $N$ and the radiality predicate $B^2=Q_x^2+Q_y^2+Q_z^2$, which on the slice equals $|\vec q|^2$, the slice splits into four strata:

| stratum | condition | real dimension | components |
|---|---|---:|---|
| $\Sigma_{11}$ N-regular radial | $N\neq0,\ \vec q\neq0$ | $4$ | $N<0$ with $q'_t>0$, $N<0$ with $q'_t<0$, and $N>0$ |
| $\Sigma_{10}$ N-regular non-radial | $q'_t\neq0,\ \vec q=0$ | $1$ | the two half-lines of $i\mathbb{R}e_t$ |
| $\Sigma_{01}$ N-null radial | $q'_t{}^2=\lvert\vec q\rvert^2,\ \vec q\neq0$ | $3$ | the two sheets of $\mathcal{N}_\Phi$ |
| $\Sigma_{00}$ N-null non-radial | $q'_t=0,\ \vec q=0$ | $0$ | the origin |

Multiplication by the central $i$ maps $\mathbb{B}_\Phi$ onto $\mathbb{B}_\Psi$ and carries each stratum to the stratum of the same indices, because it negates both $N$ and $B^2$. On the cone the bridge identity is
$$
\tilde Q=2iq'_t\,\tilde\Pi_{\mathrm{id},--}(\vec n),\qquad \tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n),\qquad q'_t=\pm|\vec q|,\qquad \vec n=\vec q/q'_t,
$$
so the non-zero lightlike material elements are exactly the imaginary multiples of the rank-one Hermitian idempotents. The strata and this identity are the content of [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html).

## The Congruence Action

Every $\tilde Q\in\mathbb{B}$ defines $\mathrm{Sd}_{\tilde Q}(\tilde Q_1)=\tilde Q\tilde Q_1\tilde Q^*$, which maps $\mathbb{B}_\Phi$ into itself; on invertible $\tilde Q$ the action factors through the effective group $\mathrm{PSL}_2(\mathbb{C})$, the proper orthochronous Lorentz group of the quadratic $q'_t{}^2-|\vec q|^2$. Its norm identity is
$$
N(\mathrm{Sd}_{\tilde Q}(\tilde Q_1))=|N(\tilde Q)|^2N(\tilde Q_1),
$$
so $N$ is preserved exactly when $|N(\tilde Q)|=1$; on a real slice this is $N(\tilde Q)=\pm1$. The unitary subgroup $\tilde Q^*\tilde Q=e_t$ preserves $H$. Off the zero-divisor cone the congruence is invertible; at a non-zero null parameter it drops to rank one. The orbits and the operator theory are in [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html).

## Order of the Series

The series has fourteen articles: this lead and thirteen entries. It has no `Instances` group: the whole series is the biquaternion instance, and its Part V summary pointer is [The Biquaternion Material Sector](the-biquaternion-material-sector.html).

1. [The Element, the Conjugations, the Lie Algebra and the Adjoint Action in the Material Sector](material-theory-element-conjugations-and-the-lie-algebra.html)
2. [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html)
3. [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html)
4. [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html)
5. [The N-Regular Radial Stratum in the Material Sector: Apotent Elements](the-n-regular-radial-stratum-in-the-material-sector-apotent-elements.html)
6. [The N-Regular Non-Radial Stratum in the Material Sector: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-in-the-material-sector-scaled-unipotent-elements.html)
7. [The N-Null Radial Stratum in the Material Sector: Scaled Idempotent Elements](the-n-null-radial-stratum-in-the-material-sector-scaled-idempotent-elements.html)
8. [The N-Null Non-Radial Stratum in the Material Sector: Nilpotent Elements](the-n-null-non-radial-stratum-in-the-material-sector-nilpotent-elements.html)
9. [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html)
10. [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html)
11. [The Derivative, Regularity and the d'Alembertian in the Material Sector](material-theory-derivative-regularity-and-the-dalembertian.html)
12. [The Fourier Transform and Plancherel in the Material Sector](material-theory-fourier-transform-and-plancherel.html)
13. [The Symplectic Structure and the Exterior Square of the Material Sector](material-theory-symplectic-structure-and-exterior-square.html)

## Limits

The series does not define a physical model, a four-momentum, an energy, a mass shell, a spacetime, a wave equation or a gauge field; those readings belong to the physics *Material Sector* articles and are not used here. It does not define a state, a positive cone, a channel, a measurement, a POVM, a register, an entropy, a relative entropy, a thermal state, a protocol or a code; those objects have no material counterpart and belong to the informational series. The sector name is a name: no article claims that one sector is more fundamental than the other, and the only passage from one type of object to the other is the stratum map by the central $i$ and the idempotent identity above.

## Summary

The material sector is the anti-Hermitian slice $\mathbb{B}_\Phi=\{iq'_te_t+\vec q\}$, a four-real-dimensional real form whose commutator algebra is $\mathfrak{u}(2)$ and which is closed under no symmetric plain product. Its four forms collapse to $H$, $P=-H$, $N$ and the Krein form $-N$; the identities $H\pm N$ recover $q'_t{}^2$ and $|\vec q|^2$; the multiplicative form $N$ defines the N-null cone and the four strata; and the congruence $\mathrm{Sd}_{\tilde Q}$ acts on the slice with norm multiplier $|N(\tilde Q)|^2$. The Hermitian counterpart is the informational sector, reached by multiplication by the central $i$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}$ | $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ |
| $\mathbb{B}_\Phi,\mathbb{B}_\Psi$ | material sector and informational sector |
| $\tilde Q=iq'_te_t+\vec q$ | material element with $q'_t\in\mathbb{R}$, $\vec q\in\mathbb{R}^3$ |
| $H,P,N,\mathrm{Kr}$ | $\mathrm{Sc}(\tilde Q_1\tilde Q_2^*)$, $\mathrm{Sc}(\tilde Q_1\tilde Q_2)$, $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$, $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^*)$ |
| $B^2$ | $Q_x^2+Q_y^2+Q_z^2$; equals $\lvert\vec q\rvert^2$ on $\mathbb{B}_\Phi$ |
| $\mathcal{N}_\Phi$ | the material N-null cone $\{N=0\}\setminus\{0\}$ |
| $\mathrm{Sd}_{\tilde Q}$ | $\tilde Q_1\mapsto\tilde Q\tilde Q_1\tilde Q^*$ |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The General Theory wing whose finite-dimensional wing this series instantiates.
- [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html). The lead of the Finite-Dimensional wing.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The two slices and the star that cuts them.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The four forms and their Gram matrices.
- [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html). The Lie and Jordan axioms and the admissibility conditions on the two halves.
- [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html). The norm table including the Krein form.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html). The strata predicate in the full algebra.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The counterpart series on $\mathbb{B}_\Psi$.
