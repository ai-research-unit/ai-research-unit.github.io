# __What the Material Congruence Flow Transfers and What It Refuses__

----> <a href="../articles_physics_simplified/what-the-material-congruence-flow-transfers-and-what-it-refuses_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

<!-- Informational-Material Relations: what the material congruence flow shares with informational thermality and what it cannot carry; no state is claimed on the material sector. -->

## Introduction

This bridge article lists what the material congruence flow shares with informational thermality and what it cannot carry. The lists are not a dictionary identifying the two theories; they separate the part of the thermal formalism that is algebraic and group-theoretic from the part that requires a positive cone, a state and an entropy. The material congruence transfers the group action, the invariant, the additive parameter, a formal analytic identity and a continuous heat semigroup. It refuses the positive cone, the state, the Gibbs weight, the entropy, the thermal circle and the Matsubara ladder.

## What Transfers

**1. The norm and its level sets.** The congruence preserves the material sector for every $g\in A$, and
$$
N(C_g x)=N(g)N(x)N(\sigma(g)).
$$
On the unit-norm subgroup $G_N$ the factor is one, so $N(C_gx)=N(x)$: the norm, its level sets and the null cone transfer.

**2. The generator decomposition and the four classes.** The derivative of $C_{e^{tZ}}$ is $Zx+x\sigma(Z)$; for $Z\in A^{-}$ it is the adjoint action $[Z,x]$, for $Z\in A^{+}$ it is the Jordan action $Zx+xZ$. In the biquaternion algebra the traceless effective algebra splits as $A^{-}_{\mathrm{tr}}\oplus A^{+}_{\mathrm{tr}}$, and a non-zero generator falls into one of four classes according to $\Delta=-\det X$: elliptic, hyperbolic, parabolic or loxodromic. The classification and the identification of the hyperbolic class with the boost direction transfer.

**3. The additive parameter.** Every one-parameter subgroup has an additive real parameter. On the informational side a compact modular subgroup yields a period $\beta$ (addition modulo $\beta$); on the material side a hyperbolic subgroup yields a rapidity $\theta$ (ordinary addition on $\mathbb R$). Additivity is the common algebraic property; periodicity is not.

**4. The formal analytic identity.** For a linear functional $\varphi$ and the holomorphic continuation $\alpha_z$ of the congruence, the boundary relation
$$
\varphi\bigl(a\alpha_{t+i\chi}(b)\bigr)=\psi\bigl(\alpha_t(b)a\bigr)
$$
is a formal analytic identity for functionals. It transfers as a KMS-type shape, not as a KMS condition.

**5. The Wick rotation and the heat semigroup.** The central imaginary direction $j=ie_t$ and the map $J(x)=jx$ transfer; the Wick-rotated material operator has a heat semigroup with continuous spectrum. It transfers as an elliptic semigroup on an auxiliary coordinate space, not as a state-updating map.

**6. The sector-exchange anti-homomorphism.** The map $J$ exchanges $A^{+}$ and $A^{-}$, satisfies $J^{2}=-1$ and $J(xy)=-J(x)J(y)$, and exchanges rotation and boost generator classes.

## What Is Refused

**1. No positive cone on the material sector.** The positive cone $C_{+}$ lies in $A^{+}$ and
$$
C_{+}\cap A^{-}=\{0\}.
$$
For $x\in A^{-}$, $x^{2}=-x\sigma(x)\in -C_{+}$; there is no order unit and no cone of sums of squares inside $A^{-}$.

**2. No state and no density matrix.** A state is a positive normalized functional; without a positive cone on $A^{-}$ there is no state on $A^{-}$, no density matrix and no state space.

**3. No Gibbs state, partition function of a state or entropy.** There is no positive cone to form $\rho=e^{-\beta H}/Z$, and no entropy functional on states of $A^{-}$. The scalar weight $\tau(e^{-\theta X})$ is not a partition function of a state.

**4. No KMS condition and no modular operator.** Without a state and positivity the formal analytic identity is not a KMS condition; there is no Tomita–Takesaki modular operator and no modular conjugation.

**5. No thermal circle, no period and no Matsubara ladder.** The hyperbolic congruence is non-compact; its parameter is a rapidity on $\mathbb R$, not a period. The heat semigroup has continuous spectrum. Internal elliptic rotations are periodic in real time but carry no state and no KMS condition.

**6. No identification of the parameter with a temperature.** The rapidity $\theta$ is a hyperbolic orbit coordinate, not an inverse temperature. The displacement law $\beta\mapsto\beta-\theta/\lvert\vec h_\Psi\rvert$ belongs to the informational sector and uses its positive cone and trace normalization.

## Why the Refusals Are Structural

1. **The cone is on the other sector.** $C_{+}\subseteq A^{+}$; positivity is an informational-sector property. A cone cannot be moved to $A^{-}$ by the congruence because $C_{+}\cap A^{-}=\{0\}$, and the central exchange $J$ does not preserve the cone.
2. **The boost generator is Hermitian.** The compact internal Lie algebra $A^{-}$ contains only rotations; the hyperbolic congruence is generated by $H\in A^{+}$. The material sector internal flows are compact; the hyperbolic flow acts from outside.
3. **The exchange is an anti-homomorphism.** $J$ exchanges the sectors and generator classes but not the exponentials; it does not identify a state on $A^{+}$ with a positive object on $A^{-}$.

| item | informational sector $A^{+}$ | material sector $A^{-}$ |
|---|---|---|
| cone | positive cone $C_{+}$ | none; $C_{+}\cap A^{-}=\{0\}$; signature $(3,1)$ in $\mathbb B$ |
| object | Gibbs state / density matrix | congruence orbit |
| parameter | period $\beta>0$ | rapidity $\theta\in\mathbb R$ |
| analytic identity | KMS condition for a state | formal identity for linear functionals |
| imaginary time | thermal circle, discrete ladder | continuous heat semigroup |
| entropy | defined on states | not defined |

## Boundary

No state, positive cone, Gibbs state, partition function or entropy is defined on the material sector. The transfer list does not assert that the material sector is a thermal system; it lists the algebraic structures that survive without positivity, and the refusal list is the boundary of the material thermal series.

## Further Reading

- Mathematics source: [What the Material Congruence Flow Transfers and What It Refuses](../articles_maths/what-the-material-congruence-flow-transfers-and-what-it-refuses.html).
- [The Circle and the Hyperbola: Two Readings of the Congruence Parameter](the-circle-and-the-hyperbola-two-readings-of-the-congruence-parameter.html).
- [The Absence of a Thermal Circle: Signature and Positive Cone](the-absence-of-a-thermal-circle-signature-and-positive-cone.html).
