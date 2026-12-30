# __Biquaternion Material Exponential Weights and the Laplace Half-Plane__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

The scalar weight $\theta\mapsto\tau(e^{-\theta X})$ for a traceless congruence generator is the biquaternion instance of the general weight. This article computes its two asymptotics and the half-plane of the Laplace transform.

## Elliptic and hyperbolic weights

For a rotation generator the eigenvalues are $\pm i\lambda$ and $\tau(e^{-\theta X})\sim\cos(\theta\lambda)$; for a boost generator the eigenvalues are real, $\pm\lambda$, and $\tau(e^{-\theta X})\sim\cosh(\theta\lambda)$.

## Laplace transform

$$
Z(\beta)=\int_0^\infty e^{-\beta\theta}\cosh(\theta\lambda)\,d\theta
$$
converges exactly for $\mathrm{Re}\,\beta>\lambda$, a half-plane. For elliptic generators the half-plane is $\mathrm{Re}\,\beta>0$. The Legendre transform $\sup_\theta(\beta\theta-\log\tau(e^{-\theta X}))$ is the would-be material potential. It is not the free energy of a state.

## No strip

A strip occurs only after complexifying the flow parameter and only when a KMS condition for a state is imposed. There is no positive cone on $\mathbb B_\Phi$, hence no state and no KMS condition; the complexified parameter is a formal device whose width is set by the rapidity.

## Propositions

**Proposition.** The hyperbolic weight has Laplace transform convergent on the half-plane $\mathrm{Re}\,\beta>\lambda$ and no strip.

**Proposition.** No Gibbs weight is forced because no positive cone exists in $\mathbb B_\Phi$.

## Boundary

No state, no partition function of a state and no entropy are defined.
