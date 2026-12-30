# __Biquaternion: What the Material Congruence Flow Transfers and Refuses__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

This is the biquaternion instance of the general transfer and refusal lists. On $\mathbb B_{\Phi}$ the boost congruence transfers the indefinite norm, the generator classes, the additive rapidity, a formal analytic identity and a heat semigroup of continuous spectrum. It refuses the positive cone, the state, the Gibbs weight, the entropy, the KMS condition, the thermal circle and the Matsubara ladder. The refusals are structural, not gaps to be repaired by a different weight.

**Conventions.** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$, central $i$, $i^{2}=-1$, $(\lambda\otimes q)^{*}=\overline\lambda\otimes\bar q$. The sectors are
$$
\mathbb B_{\Psi}=\{q_t e_t+i\vec q\},\qquad
\mathbb B_{\Phi}=\{iq'_te_t+\vec q\},
$$
with $N(iq'_te_t+\vec q)=-q_t'^{2}+\lvert\vec q\rvert^{2}$ of signature $(3,1)$. The central exchange is $j=ie_t$, $j^{2}=-e_t$, $j^{*}=-j$. The normalized trace is $\tau$ with $\tau(e_t)=1$.

## What Transfers

**1. The norm, its signature and the null cone.** The congruence $C_g(x)=gx g^{*}$ preserves both sectors and
$$
N(C_gx)=\lvert N(g)\rvert^{2}N(x).
$$
For $g\in G_N=\{g:\lvert N(g)\rvert=1\}$ the norm is preserved. The signature $(3,1)$ on $\mathbb B_{\Phi}$, the level sets (two-sheeted hyperboloids for $N<0$, the null double cone for $N=0$, one-sheeted hyperboloids for $N>0$) and the null cone transfer as algebraic data. They carry no positive cone.

**2. The congruence group and the four classes.** The norm-preserving group is $G_N$ with central phase kernel $K=\{e^{i\theta}e_t\}$ and effective group
$$
G_N/K\cong\mathrm{PSL}_2(\mathbb C)\cong\mathrm{SO}^{+}(1,3).
$$
The effective traceless algebra is $\mathfrak{sl}(2,\mathbb C)_{\mathbb R}=\mathbb B_{\Phi,\mathrm{tr}}\oplus\mathbb B_{\Psi,\mathrm{tr}}$ as a vector space (rotations $\vec q$ and boosts $i\vec q$). For a traceless generator $X$ with eigenvalues $\pm\mu$, $\mu^{2}=\Delta=-\det X$ classifies it as elliptic ($\Delta<0$), hyperbolic ($\Delta>0$), parabolic ($\Delta=0$) or loxodromic ($\Delta\notin\mathbb R$), with representatives $\vec e_x$, $i\vec e_x$, $\vec e_x+i\vec e_y$ and $(1+i)\vec e_x$. The four classes transfer; the hyperbolic class is the boost class.

**3. The additive parameter.** Every one-parameter subgroup has an additive parameter. On $\mathbb B_{\Phi}$ the hyperbolic congruence has rapidity $\theta\in\mathbb R$ with $g_{\theta_1}g_{\theta_2}=g_{\theta_1+\theta_2}$; on $\mathbb B_{\Psi}$ a Gibbs state has the period $\beta$ of its KMS circle. Additivity transfers; periodicity does not.

**4. The formal analytic identity.** For linear functionals $\varphi,\psi$ on the finite-dimensional algebra and the holomorphic continuation $\alpha_z$ of the congruence, the boundary relation
$$
\varphi\bigl(a\alpha_{t+i\chi}(b)\bigr)=\psi\bigl(\alpha_t(b)a\bigr)
$$
transfers as a formal KMS-type identity on functionals; it is not a state condition. In finite dimensions analyticity is automatic; the boundary relation is the content. It holds trivially for a central flow and the trace and can hold for non-positive Gibbs-like weights; for generic functionals it fails. The general construction is in [KMS-type Analytic Identities without Positivity](kms-type-analytic-identities-without-positivity.html).

**5. Wick rotation and the heat semigroup.** The complex change $q'_t=ic\tau$ turns $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$ into $c^{2}\tau^{2}+\lvert\vec q\rvert^{2}$ and the material d'Alembertian into the Euclidean Laplacian on $\mathbb R^4$ (up to the positive constant). The heat semigroup $P_s=e^{s\Delta_{\mathrm E}}$ has Gaussian kernel $(4\pi s)^{-2}e^{-\lvert x-y\rvert^{2}/(4s)}$ and continuous spectrum. It transfers as an analytic semigroup on a coordinate space; it carries no state interpretation.

**6. The central exchange as an anti-homomorphism.** $J(x)=jx$ exchanges $\mathbb B_{\Psi}$ and $\mathbb B_{\Phi}$ and satisfies $J(xy)=-J(x)J(y)$ and $J^{2}=-\mathrm{id}$. On generators $J(\vec u)=i\vec u$ (rotation to boost) and $J(i\vec u)=-\vec u$ (boost to rotation). It transfers the generator-class exchange, not the flows: $J(e^{t\vec u})=i\cos t\,e_t+i\sin t\,\vec u$ while $e^{tJ(\vec u)}=\cosh t+i\sinh t\,\vec u$.

## What Is Refused

**1. No positive cone on $\mathbb B_{\Phi}$.** The positive cone $C_{+}=\{\sum a_j a_j^{*}\}$ lies in $\mathbb B_{\Psi}$ and
$$
C_{+}\cap\mathbb B_{\Phi}=\{0\}.
$$
For $x\in\mathbb B_{\Phi}$, $x^{2}=-x x^{*}\in -C_{+}$; material squares point into the negative of the informational cone. There are no non-zero idempotents in $\mathbb B_{\Phi}$.

**2. No state, density matrix or order unit.** Without a positive cone there is no positive normalized functional on $\mathbb B_{\Phi}$, no density matrix and no order unit.

**3. No Gibbs state, partition function or entropy.** There is no positive cone to form $\rho=e^{-\beta H}/Z$; the scalar weight $\tau(e^{-\theta X})$ is not a partition function of a state, and no entropy functional exists on $\mathbb B_{\Phi}$.

**4. No KMS condition and no modular operator.** The KMS condition is a condition on a state and a modular flow; without positivity and a state there is no Tomita–Takesaki modular operator, no modular conjugation and no KMS strip on $\mathbb B_{\Phi}$. The formal analytic identity of the transfer list is not a KMS condition.

**5. No thermal circle and no Matsubara ladder.** The hyperbolic boost is non-compact with rapidity $\theta\in\mathbb R$; it has no period. The heat semigroup has continuous spectrum. The internal rotations of $\mathbb B_{\Phi}\cong\mathfrak u(2)$ are periodic in their real angle, but they carry no state, no KMS condition and no imaginary-time identification.

**6. No identification of rapidity with a temperature.** The displacement formula $\beta\mapsto\beta-\theta/\lvert\vec h_\Psi\rvert$ is an identity for the projective action of the boost on a Gibbs state in $\mathbb B_{\Psi}$; it uses the positive cone and trace normalization of the informational sector. It does not define a temperature on $\mathbb B_{\Phi}$.

## Why the Refusals Are Structural

- **The cone is on the other sector.** $C_{+}\subseteq\mathbb B_{\Psi}$ and $C_{+}\cap\mathbb B_{\Phi}=\{0\}$; $J$ does not preserve the cone.
- **The boost generator is Hermitian.** The compact internal Lie algebra $\mathbb B_{\Phi}$ contains the centre $i\mathbb R e_t$ and rotations $\mathfrak{su}(2)$; the boost generator $i\vec u$ lies in $\mathbb B_{\Psi,\mathrm{tr}}$ and acts on $\mathbb B_{\Phi}$ from outside.
- **The exchange is an anti-homomorphism.** $J$ swaps sectors and generator classes but not exponentials, and $J^{2}=-\mathrm{id}$; it cannot identify a state on $\mathbb B_{\Psi}$ with a positive object on $\mathbb B_{\Phi}$.

## Comparison Table

| item | informational $\mathbb B_{\Psi}$ | material $\mathbb B_{\Phi}$ |
|---|---|---|
| cone | positive cone $C_{+}$, Bloch ball $\lvert\vec s\rvert\le1$ | none; $C_{+}\cap\mathbb B_{\Phi}=\{0\}$ |
| norm | positive-definite Hermitian form | $N$ of signature $(3,1)$, null cone |
| object | Gibbs state / density matrix | hyperbolic congruence orbit |
| parameter | period $\beta>0$ | rapidity $\theta\in\mathbb R$ |
| group | modular circle / positive state | hyperbolic subgroup of $G_N$ |
| generator | modular Hamiltonian | boost $i\vec u\in\mathbb B_{\Psi,\mathrm{tr}}$ |
| analytic identity | KMS condition for a state | formal identity for linear functionals |
| imaginary time | thermal circle, Matsubara ladder | continuous heat semigroup |
| entropy | defined on states | not defined |

## Boundary

No state, positive cone, Gibbs state, partition function or entropy is defined on $\mathbb B_{\Phi}$. The transfer list lists the algebraic structures that survive without positivity; the refusal list is the boundary of the biquaternion material thermal series.

## Summary

The biquaternion material congruence transfers the norm $N$ of signature $(3,1)$ and its null cone, the congruence group $G_N/K\cong\mathrm{PSL}_2(\mathbb C)$ and the four generator classes ($\vec e_x$, $i\vec e_x$, $\vec e_x+i\vec e_y$, $(1+i)\vec e_x$), the additive rapidity, a formal KMS-type analytic identity for linear functionals, the Wick rotation and heat semigroup on $\mathbb R^4$, and the central exchange anti-homomorphism $J$. It refuses the positive cone (since $C_{+}\cap\mathbb B_{\Phi}=\{0\}$ and material squares lie in $-C_{+}$), the state, density matrix, Gibbs state, partition function and entropy, the KMS condition and modular operator, the thermal circle and Matsubara ladder, and any identification of rapidity with a temperature. The refusals are structural: the cone lies in $\mathbb B_{\Psi}$, the boost generator lies in $\mathbb B_{\Psi,\mathrm{tr}}$, and $J$ is an anti-homomorphism.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb B_{\Psi},\mathbb B_{\Phi}$ | informational and material sectors |
| $C_{+}\subseteq\mathbb B_{\Psi}$ | positive cone |
| $C_{+}\cap\mathbb B_{\Phi}=\{0\}$ | no cone on the material sector |
| $x^{2}=-x x^{*}\in -C_{+}$ | material squares point into the negative cone |
| $G_N/K\cong\mathrm{PSL}_2(\mathbb C)$ | effective congruence group |
| $\beta,\theta$ | period and rapidity |
| $J(x)=jx$ | central exchange anti-homomorphism |

## Further Reading

- [What the Material Congruence Flow Transfers and What It Refuses](what-the-material-congruence-flow-transfers-and-what-it-refuses.html). The general version.
- [Biquaternion: The Circle and the Hyperbola in the Two Sectors](biquaternion-the-circle-and-the-hyperbola-in-the-two-sectors.html). The two readings.
- [Biquaternion Material: The Congruence Group and Generator Classes](biquaternion-material-congruence-group-and-generator-classes.html). The group and the four classes.
- [Biquaternion Material: The Signature Obstruction to a Thermal Circle](biquaternion-material-signature-obstruction-to-a-thermal-circle.html). The signature and the absence of a cone.
- [Biquaternion Material: Rapidity and the Thermal Parameter](biquaternion-material-rapidity-and-the-thermal-parameter.html). The rapidity and the displacement formula.
- [Biquaternion: The Circle and the Hyperbola in the Two Sectors](biquaternion-the-circle-and-the-hyperbola-in-the-two-sectors.html). The Bloch ball and the hyperbola.
