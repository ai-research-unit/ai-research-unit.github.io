# __The Free Entropy Current: Local Thermal Equilibrium Without Collisions__

----> <a href="../articles_physics_simplified/the-free-entropy-current-local-thermal-equilibrium-without-collisions_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** A fluid out of equilibrium produces entropy. The free layer has no collisions, so it cannot produce
entropy. What is its entropy current, what is its local thermal state, and why is the production zero?

**The answer.**

$$
\boxed{\;
s_{\imath}=s\,u_{\imath},\qquad
\partial_{\imath} s_{\imath}=0,\qquad
\sigma=0.\;}
$$

The entropy current is the entropy density times the velocity; it is conserved; the entropy production is zero. The
zero is exact, because there is no collision term.

**Where the result sits.**
This is the thermodynamic rung's third band. The rung's first two articles give the equilibrium entropy and its
mode-by-mode computation; this one gives the current and the local state. The entropy current is the free layer's
hydrodynamic thermodynamics. The general statements are
[*The Local Entropy Current*](the-local-entropy-current.html) for the current and its second law and
[*The Local Thermal State of a Fluid*](the-local-thermal-state-of-a-fluid.html) for the state; this article states
the case in which the collision term is absent, so the production is zero by that absence and not by cancellation.

**What the article does not do.** It does not add a collision term, a viscosity or a heat conduction; the free layer
has none. It states the current, the local state and the zero production.

## The Entropy Current

The entropy current is

$$
s_{\imath}=s\,u_{\imath},
$$

where $s$ is the entropy density and $u_{\imath}$ is the velocity. The density is the Gases rung's entropy per volume; the
current is the density times the flow.

The current's divergence is the entropy production:

$$
\partial_{\imath} s_{\imath}=\sigma .
$$

In the free layer the production is zero, so the current is conserved.

The current is the fluid's, and it is the gas's. The two descriptions agree: the entropy density is the same, and the
velocity is the same.

## The Local Thermal State

The local thermal state is the density matrix

$$
\rho(x)=\frac{1}{Z(x)}\exp\left[-\beta_{\imath}(x)P_{\imath}+\alpha(x)Q\right],
$$

with the inverse temperature four-vector $\beta_{\imath}=\beta u_{\imath}$ and the chemical potential $\alpha=\beta\mu$. The
state is local, because the parameters depend on $x$.

The local state satisfies the KMS condition at each point:

$$
\langle A(x)B(y)\rangle=\langle B(y)A(x+i\beta)\rangle,
$$

with the local $\beta$. The condition is the thermal field's, applied locally.

The local state is the free layer's. The interactions would add a collision term; the free layer has none.

## The Conservation

The entropy current is conserved:

$$
\partial_{\imath} s_{\imath}=\partial_{\imath}(su_{\imath})=0 .
$$

The conservation follows from the continuity equation and the Euler equation. The continuity equation gives

$$
\partial_{\imath}(\rho u_{\imath})=0,
$$

and the Euler equation gives

$$
u_{\imath}\partial_{\imath} s=0,
$$

because the flow is free. The two together give the current's conservation.

The conservation is the ideal fluid's. The entropy density is advected by the flow, and the flow does not change it.

## No Collisions

The collision term is zero:

$$
C[f]=0 .
$$

The Boltzmann equation is

$$
u_{\imath}\partial_{\imath} f=C[f],
$$

and the free layer's right-hand side is zero. The distribution is the equilibrium one, and it is not driven.

The collision term is the interaction's. The free layer has no interaction, so the term is zero. The zero is exact,
like the source's in the Fluids rung.

## The Entropy Production

The entropy production is

$$
\sigma=-\int\frac{\mathrm d^3p}{(2\pi)^3}\,C[f]\ln f .
$$

In the free layer $C[f]=0$, so

$$
\sigma=0 .
$$

The zero is the H-theorem's trivial case. The H-theorem says that the production is non-negative and vanishes at
equilibrium; the free layer is at equilibrium, and the production vanishes identically.

The production is zero even when the local state has gradients. The gradients do not produce entropy, because there is
no collision term to convert them. The free layer's local thermal state is not driven.

## The Case Tree

The entropy current is one branch of the case tree, and its position is fixed by the collision term.

**The parent.** The display's entropy current has the collision term and the production; the free current has neither.

**The children.** The four leaves have their own entropy currents, with the leaf's degrees of freedom. The bosonic and
fermionic gases have their own entropies.

**The siblings.** The interacting fluids have the production, the viscosity and the heat conduction; the free fluid
has none. The difference is the vertex.

## Five Checks

**The current check.** $s_{\imath}=su_{\imath}$. The check is the density and the velocity.

**The conservation check.** $\partial_{\imath} s_{\imath}=0$. The check is the divergence.

**The collision check.** $C[f]=0$. The check is the Boltzmann equation.

**The production check.** $\sigma=0$. The check is the H-theorem.

**The local-state check.** The KMS condition holds locally. The check is the density matrix.

## The Entropy Current's Ledger

| column | the free entropy current |
|---|---|
| current | $s_{\imath}=su_{\imath}$ |
| conservation | exact |
| collision term | zero |
| production | zero |
| local state | KMS |
| transport | zero |

## The Entropy Current's Radius

The radius is the collision term. Inside are the current, the conservation, the local state and the zero production;
outside are the production, the viscosity and the heat conduction. The boundary is the vertex.

## Summary

The free layer's entropy current is the entropy density times the velocity; it is conserved; the collision term is
zero; the entropy production is zero. The zero is exact, because there is no interaction. The local thermal state
satisfies the KMS condition, and the gradients do not produce entropy.

## Summary of Notation

| symbol | meaning |
|---|---|
| $s_{\imath}$ | the entropy current |
| $s$ | the entropy density |
| $u_{\imath}$ | the velocity |
| $C[f]$ | the collision term |
| $\sigma$ | the entropy production |

## Further Reading

- Lev D. Landau and Evgeny M. Lifshitz, *Fluid Mechanics* (Pergamon, 2nd ed. 1987), for the ideal fluid's entropy current.
- Sybren R. de Groot, Willem A. van Leeuwen and Ch. G. van Weert, *Relativistic Kinetic Theory* (North-Holland, 1980), for the Boltzmann equation and the entropy production.
- Joseph I. Kapusta and Charles Gale, *Finite-Temperature Field Theory* (Cambridge University Press, 2nd ed. 2006), for the local thermal state and the KMS condition.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the free-layer entropy branch.
