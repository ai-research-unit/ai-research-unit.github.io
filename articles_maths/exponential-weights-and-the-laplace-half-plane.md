# __Exponential Weights and the Laplace Half-Plane__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

The scalar weight $\theta\mapsto\tau(e^{-\theta X})$ is the algebraic shadow of a partition function. This article computes it for a generator of the congruence Lie algebra and shows that the Laplace transform converges on a half-plane, not on a strip.

## Elliptic and hyperbolic weights

Let $X$ be traceless and $\pm\lambda$ its eigenvalues. For a rotation (elliptic) generator the eigenvalues are $\pm i\lambda$ and $\tau(e^{-\theta X})\sim\cos(\theta\lambda)$, bounded and oscillatory. For a boost (hyperbolic) generator the eigenvalues are real, $\pm\lambda$, and $\tau(e^{-\theta X})\sim\cosh(\theta\lambda)$, exponentially growing.

## The Laplace transform

For a hyperbolic generator
$$
Z(\beta)=\int_0^\infty e^{-\beta\theta}\cosh(\theta\lambda)\,d\theta
$$
converges exactly for $\mathrm{Re}\,\beta>\lambda$, a half-plane. For an elliptic generator it converges for $\mathrm{Re}\,\beta>0$, again a half-plane. No strip occurs: this is a one-sided Laplace transform of a real-one-parameter flow.

## Where a strip would come from

A strip arises only after complexifying $\theta\mapsto\theta+i\phi$. In the positive-cone theory the width is the KMS period and produces a thermal state. Here there is no state and no KMS condition. The complexified parameter may be used formally, but its width is set by the rapidity spectrum, not by a temperature. The Legendre transform $\sup_\theta(\beta\theta-\log\tau(e^{-\theta X}))$ is the would-be potential: a convex function on the half-plane, not the free energy of a state.

## Propositions

**Proposition.** The Laplace transform of the hyperbolic weight converges on $\mathrm{Re}\,\beta>\lambda$ and diverges on the complementary closed half-plane.

**Proposition.** No strip of convergence is associated with a thermal state because no state and no KMS condition are defined.

## Boundary

No partition function of a state is claimed. The integral is an analytic transform of a weight, not a trace over a positive cone.
