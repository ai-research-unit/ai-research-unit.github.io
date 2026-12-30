# __What the Material Congruence Flow Transfers and What It Refuses__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

This bridge article lists what the material congruence flow shares with informational thermality and what it cannot carry. The lists are not a dictionary identifying the two theories; they separate the part of the thermal formalism that is algebraic and group-theoretic from the part that requires a positive cone, a state and an entropy. The material congruence transfers the group action, the invariant, the additive parameter, a formal analytic identity and a continuous heat semigroup. It refuses the positive cone, the state, the Gibbs weight, the entropy, the thermal circle and the Matsubara ladder.

**Conventions.** $(A,\sigma)$ is a finite-dimensional complex algebra with involution, $A^{\pm}$ its sectors, $N$ the norm, $C_{+}\subseteq A^{+}$ the positive cone, and $C_g(x)=gx\sigma(g)$ the congruence. The material sector $A^{-}$ carries the commutator Lie algebra; the congruence group is $G_N=\{g:\lvert N(g)\rvert=1\}$ in the complex case. In the biquaternion instance $A=\mathbb B$, $A^{-}=\mathbb B_{\Phi}$, $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$ of signature $(3,1)$, and the effective congruence Lie algebra is $\mathfrak{sl}(2,\mathbb C)_{\mathbb R}=A^{-}_{\mathrm{tr}}\oplus A^{+}_{\mathrm{tr}}$. The biquaternion details are in [Biquaternion: What the Material Congruence Flow Transfers and Refuses](biquaternion-what-the-material-congruence-flow-transfers-and-refuses.html).

## What Transfers

**1. The norm and its level sets.** The congruence preserves the material sector for every $g\in A$, and
$$
N(C_g x)=N(g)N(x)N(\sigma(g)).
$$
On the unit-norm subgroup $G_N$ the factor is one, so $N(C_g x)=N(x)$: the norm, its level sets and the null cone transfer. The same identity holds on $A^{+}$; the invariant is shared by both sectors.

**2. The generator decomposition and the four classes in the matrix case.** The derivative of $C_{e^{tZ}}$ is $Zx+x\sigma(Z)$; for $Z\in A^{-}$ it is the adjoint action $[Z,x]$, for $Z\in A^{+}$ it is the Jordan action $Zx+xZ$. In the biquaternion (and more generally the $\mathfrak{sl}(2,\mathbb C)$ simple factor) the traceless effective algebra splits as $A^{-}_{\mathrm{tr}}\oplus A^{+}_{\mathrm{tr}}$, and a non-zero generator falls into one of four classes according to $\Delta=-\det X$: elliptic, hyperbolic, parabolic or loxodromic. The classification of generator classes transfers; the identification of the hyperbolic class with the boost direction transfers. The four-class statement is a statement about the matrix/simple factor, not a theorem about every associative algebra.

**3. The additive parameter.** Every one-parameter subgroup has an additive real parameter. On the informational side a compact modular subgroup yields a period $\beta$ (addition modulo $\beta$); on the material side a hyperbolic subgroup yields a rapidity $\theta$ (ordinary addition on $\mathbb R$). Additivity is the common algebraic property. Periodicity is not: it is the extra property of the compact informational circle.

**4. The formal analytic identity.** For a linear functional $\varphi$ and the holomorphic continuation $\alpha_z$ of the congruence, the boundary relation
$$
\varphi\bigl(a\alpha_{t+i\chi}(b)\bigr)=\psi\bigl(\alpha_t(b)a\bigr)
$$
can be stated and can hold (for a central flow and trace, or for a non-positive Gibbs-like weight built from an invertible factor). This is the KMS-type identity of [KMS-type Analytic Identities without Positivity](kms-type-analytic-identities-without-positivity.html). It transfers as a formal analytic condition on functionals, not as a state condition.

**5. The Wick rotation and heat semigroup.** Where a material coordinate chart exists, the complex change of coordinates turns an indefinite norm into a Euclidean one, the Lorentzian d'Alembertian into an elliptic operator, and yields a heat semigroup with continuous spectrum. In the biquaternion chart $q'_t=ic\tau$ gives the Euclidean Laplacian on $\mathbb R^4$ and the Gaussian heat kernel. The semigroup transfers as an analytic semigroup on a coordinate space; it does not transfer a state interpretation.

**6. The sector exchange as an anti-homomorphism.** If a central $j$ with $j^{2}=-1$ and $\sigma(j)=-j$ exists, then $J(x)=jx$ exchanges $A^{+}$ and $A^{-}$ and satisfies $J(xy)=-J(x)J(y)$; it exchanges generator classes (rotation ↔ boost in the biquaternion algebra) but not the exponentials of the flows. This statement transfers whenever the central exchange exists.

## What Is Refused

**1. No positive cone on the material sector.** The positive cone $C_{+}$ lies in $A^{+}$ and
$$
C_{+}\cap A^{-}=\{0\}.
$$
For $x\in A^{-}$, $x^{2}=-x\sigma(x)\in -C_{+}$; material squares point into the negative of the informational cone. There is no order unit and no cone of sums of squares inside $A^{-}$.

**2. No state and no density matrix.** A state is a positive normalized functional; without a positive cone on $A^{-}$ there is no state on $A^{-}$, no density matrix, no trace-class positive element and no state space.

**3. No Gibbs state, no partition function of a state, no entropy.** There is no positive cone to form $\rho=e^{-\beta H}/Z$ (or to normalize a weight), and there is no entropy functional on states of $A^{-}$. The scalar weight $\tau(e^{-\theta X})$ is not a partition function of a state; it is an analytic transform of a linear functional.

**4. No KMS condition and no modular operator.** The KMS condition is a condition on a state and a modular flow; without a state and positivity, the formal analytic identity of the previous list is not a KMS condition, there is no Tomita–Takesaki modular operator and no modular conjugation. The indefinite Krein replacement also requires a self-dual cone, absent here.

**5. No thermal circle, no period and no Matsubara ladder.** The hyperbolic congruence is non-compact; its parameter is a rapidity on $\mathbb R$, not a period. The heat semigroup has continuous spectrum. Internal elliptic rotations are periodic in real time but carry no state, no KMS condition and no imaginary-time identification.

**6. No identification of the parameter with a temperature.** The rapidity $\theta$ is a hyperbolic orbit coordinate, not an inverse temperature. The displacement formula $\beta\mapsto\beta-\theta/\lvert\vec h_\Psi\rvert$ belongs to the informational sector and uses its positive cone and trace normalization; it does not define a temperature on $A^{-}$.

## Why the Refusals Are Structural

The refusals are not technical gaps that a better choice of weight could repair. They follow from three structural facts:

1. **The cone is on the other sector.** $C_{+}\subseteq A^{+}$; positivity is an informational-sector property. A cone cannot be moved to $A^{-}$ by the congruence because $C_{+}\cap A^{-}=\{0\}$, and the central exchange $J$ does not preserve the cone: $J(C_{+})\subseteq A^{-}$ is not a cone of squares.
2. **The boost generator is Hermitian.** The compact internal Lie algebra $A^{-}$ contains only rotations; the hyperbolic congruence is generated by $H\in A^{+}$. The material sector internal flows are compact; the hyperbolic flow acts from outside.
3. **The exchange is an anti-homomorphism.** $J$ exchanges the sectors and the generator classes but not the exponentials; it does not identify a state on $A^{+}$ with any positive object on $A^{-}$.

## The Comparison Table

| item | informational sector $A^{+}$ | material sector $A^{-}$ |
|---|---|---|
| cone | positive cone $C_{+}$ | none; $C_{+}\cap A^{-}=\{0\}$; signature $(3,1)$ in $\mathbb B$ |
| object | Gibbs state / density matrix | congruence orbit |
| parameter | period $\beta>0$ | rapidity $\theta\in\mathbb R$ |
| group | compact modular subgroup on the state | hyperbolic congruence, non-compact |
| generator | modular Hamiltonian | boost in $A^{+}_{\mathrm{tr}}$, not in $A^{-}$ |
| analytic identity | KMS condition for a state | formal identity for linear functionals |
| imaginary time | thermal circle, discrete ladder | continuous heat semigroup |
| entropy | defined on states | not defined |

## Boundary

No state, positive cone, Gibbs state, partition function or entropy is defined on the material sector. The transfer list does not assert that the material sector is a thermal system; it lists the algebraic structures that survive without positivity. The refusal list is the boundary of the material thermal series.

## Summary

The material congruence flow transfers the norm and its level sets, the generator decomposition (and the four generator classes in the matrix case), the additive parameter, a formal KMS-type analytic identity for linear functionals, the Wick rotation and heat semigroup, and the sector-exchange anti-homomorphism. It refuses the positive cone (since $C_{+}\cap A^{-}=\{0\}$ and material squares lie in $-C_{+}$), the state and density matrix, the Gibbs state, partition function and entropy, the KMS condition and modular operator, the thermal circle and Matsubara ladder, and any identification of rapidity with a temperature. The refusals are structural: positivity lies in $A^{+}$, the boost generator lies in $A^{+}_{\mathrm{tr}}$, and the exchange $J$ is an anti-homomorphism.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $C_g(x)=gx\sigma(g)$ | congruence |
| $G_N$ | norm-preserving congruence subgroup |
| $C_{+}\cap A^{-}=\{0\}$ | no cone on the material sector |
| $x^{2}=-x\sigma(x)\in -C_{+}$ | material squares point into the negative cone |
| $\theta,\beta$ | rapidity and period, the two readings of a parameter |
| $J(x)=jx$ | central exchange anti-homomorphism |

## Further Reading

- [What Transfers Between the Two Sector Theories](what-transfers-between-the-two-sector-theories.html). The general transfer classification for the two sectors.
- [The Circle and the Hyperbola: Two Readings of the Congruence Parameter](the-circle-and-the-hyperbola-two-readings-of-the-congruence-parameter.html). The bridge between the two readings.
- [The Absence of a Thermal Circle: Signature and Positive Cone](the-absence-of-a-thermal-circle-signature-and-positive-cone.html). The obstruction chain in detail.
- [The Congruence Group and Its Four Parameter Classes](the-congruence-group-and-its-four-parameter-classes.html). The generator classes.
- [KMS-type Analytic Identities without Positivity](kms-type-analytic-identities-without-positivity.html). The formal identity.
- [Biquaternion: What the Material Congruence Flow Transfers and Refuses](biquaternion-what-the-material-congruence-flow-transfers-and-refuses.html). The biquaternion instance.
