# __The Field Equation of the Free Layer: Proca, Maxwell, Dirac and Klein–Gordon__

----> <a href="../articles_physics_simplified/the-field-equation-of-the-free-layer-proca-maxwell-dirac-and-klein-gordon_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Density article gives the action and names the four equations the variation produces. What are
those equations, what are their solutions, what do their limits look like, and why does each carry exactly one mass
as its only parameter? The question has a structural answer: the four equations are the four block types of the case,
and the one mass is the block's only parameter.

**The answer.**

$$
\boxed{\;
\partial_\mu F_{\mu\nu}+m^2A_\nu=0,\qquad
\partial_\mu F_{\mu\nu}=0,\qquad
(i\gamma_\mu\partial_\mu-m)\psi=0,\qquad
(\Box-m^2)h=0 .\;}
$$

The four equations are Proca, Maxwell, Dirac and Klein–Gordon. Each has one mass; each has the shell
\(E^2=p^2c^2+m^2c^4\) (with \(m=0\) for Maxwell); each has a massless, a non-relativistic and a static limit.

**Where the result sits.**
This is the fourth rung. [The Density article](the-density-and-the-action-of-the-free-layer.html) assembles the
action; this article varies it and solves the result; [the Force
article](the-force-free-trajectory-the-guidance-equation-with-no-connection.html) reads the solutions as
trajectories; [the Promotion
article](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html) quantises them.
The four equations are the four leaves of the case tree written as equations.

**What the article does not do.** It does not add a source, a vertex or a self-interaction. The equations are linear
because the density is quadratic, and the linearity is exact.

## Proca

The massive vector equation is

$$
\partial_\mu F_{\mu\nu}+m^2A_\nu=0,
\qquad
F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu .
$$

It follows from the variation of the gauge line with the mass term. Taking the divergence gives

$$
\partial_\nu\partial_\mu F_{\mu\nu}+m^2\partial_\nu A_\nu=0 .
$$

The first term vanishes because $F_{\mu\nu}$ is antisymmetric and the partial derivatives commute:
$\partial_\nu\partial_\mu F_{\mu\nu}=0$. Therefore

$$
m^2\partial_\nu A_\nu=0,
$$

and for \(m\neq0\) the divergence condition $\partial_\mu A_\mu=0$ is a consequence of the equation, not an
independent choice. The condition removes one of the four components, leaving three.

The three components are the two transverse polarisations and one longitudinal polarisation. The longitudinal one is
the direction the mass adds; in the massless limit it is the direction the gauge invariance removes. The counting is
the reason the massive vector has three polarisations and the massless one has two, and it is the same counting as the
Goldstone mechanism read backwards: the Goldstone that the display eats becomes the longitudinal polarisation that
the free layer keeps.

The plane-wave solutions are

$$
A_\mu(x)=\epsilon_\mu(k)e^{ikx},
\qquad
k^2=m^2,
\qquad
k_\mu\epsilon_\mu=0 .
$$

The polarisation vector is transverse to the momentum, and the three solutions are the two transverse polarisations
and the longitudinal one. The dispersion is

$$
E^2=p^2c^2+m^2c^4 .
$$

The static limit is the Yukawa potential. For a static source, the equation becomes
$(\nabla^2-m^2)A_0=0$, and the solution is

$$
A_0(r)\propto\frac{e^{-mr}}{r},
$$

with range \(1/m\). The range is the mass's inverse, and it is the reason the weak force is short-ranged.

## Maxwell

The massless limit of Proca is Maxwell:

$$
\partial_\mu F_{\mu\nu}=0 .
$$

The divergence condition is no longer a consequence; it is a gauge choice. The gauge invariance is

$$
A_\mu\to A_\mu+\partial_\mu\alpha,
$$

and it removes the longitudinal polarisation. The field has two transverse polarisations.

The plane-wave solutions are

$$
A_\mu(x)=\epsilon_\mu(k)e^{ikx},
\qquad
k^2=0,
\qquad
k_\mu\epsilon_\mu=0,
$$

with the two transverse polarisations. The dispersion is \(E=|p|c\). The static limit is the Coulomb potential,
$A_0(r)\propto1/r$.

Maxwell is the spin-1 leaf of the free layer and the photon-kinetic part of Electrodynamics. The same row is
reached from two directions, and the two ledgers agree: the photon kinetic term is one row in both.

## Dirac

The fermion equation is

$$
(i\gamma_\mu\partial_\mu-m)\psi=0 .
$$

The mass couples the two chiralities. At \(m=0\) the equation splits into two Weyl equations,

$$
i\bar\sigma_\mu\partial_\mu\psi_R=0,
\qquad
i\sigma_\mu\partial_\mu\psi_L=0,
$$

and the two chiralities decouple. The split is the massless limit of the Dirac equation, and it is the reason the
Weyl fields are the massless leaves of the spin-1/2 block.

The plane-wave solutions are

$$
\psi(x)=u(p,s)e^{ipx},
\qquad
(\gamma p-m)u=0,
$$

with two spin states for the particle and two for the antiparticle. The dispersion is again
\(E^2=p^2c^2+m^2c^4\).

The non-relativistic limit is the Pauli equation. Write $\psi=e^{-\frac{2\pi imc^2t}{h}}(\varphi,\chi)$ and keep the large
component $\varphi$; the Dirac equation becomes

$$
i\frac{h}{2\pi}\partial_t\varphi=\frac{(\sigma\cdot p)^2}{2m}\varphi,
$$

which is the free Pauli equation. The coupling terms of the full Pauli equation, $eA_0$ and $-e\sigma\cdot B/2m$, are
vertices, and the free layer has none; the layer keeps the magnetic moment's operator and drops its coupling. The
further limit, replacing $(\sigma\cdot p)^2$ by $p^2$, is the Schrödinger equation.

## Klein–Gordon

The scalar equation is

$$
(\Box-m^2)h=0 .
$$

It follows from the variation of the scalar line. The plane-wave solutions are

$$
h(x)=e^{ikx},
\qquad
k^2=m^2,
$$

and the dispersion has two frequency branches:

$$
E=\pm\sqrt{p^2c^2+m^2c^4}.
$$

The negative branch is the antiparticle's. For a complex scalar the two branches are independent, because there is no
vertex that could pair them. The free layer's scalar is real, so the two branches are the two halves of one real
field: the *same* operator multiplies $e^{ikx}$ and $e^{-ikx}$, and the count of degrees of freedom stays one.

The static limit is the Yukawa potential, with range \(1/m\). The non-relativistic limit is the Schrödinger
equation: writing $h=e^{-\frac{2\pi imc^2t}{h}}\eta$ and keeping the slowly varying $\eta$ gives

$$
i\frac{h}{2\pi}\partial_t\eta=-\frac{h^{2}}{8\pi^{2}m}\nabla^2\eta .
$$

The scalar is the radial mode of the display's doublet. The three Goldstones are not separate fields in the free
layer; they are the longitudinal polarisations of \(W^\pm\) and \(Z\). The counting is

$$
4=1+3,
$$

and it is the same counting as the Proca polarisation count, read from the scalar side.

## The Biquaternion Forms

In the biquaternion notation of the corpus the four equations are

$$
\tilde\nabla_\Phi\tilde F=4\pi^2\nu_m^2\tilde A_\Phi,
\qquad
\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L,
\qquad
(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi=0 .
$$

The first is Proca, the second is the first-order Dirac form and the third is Klein–Gordon. The mass enters as the
wave number

$$
\nu_m=\frac{mc}{h},
$$

and the factor \(4\pi^2\nu_m^2\) is the mass squared in the units of the algebra. The factor is not a new parameter;
it is the same mass written as a wave number.

The forms are the same equations in the algebra's language. They are printed because the later rungs use them, not
because they add a term. The algebra's derivative is the same derivative; the mass term is the same mass term; the
only change is the notation.

## The Shells

Each equation has one shell:

| equation | the shell |
|---|---|
| Proca | $k^2=m^2$ |
| Maxwell | $k^2=0$ |
| Dirac | $\gamma p=m$ |
| Klein–Gordon | $k^2=m^2$ |

The shell is the support of the propagator. The next rung inverts the equations, and the inverse is the propagator
with the shell as its pole. The pole is the on-shell condition; the residue is the polarisation sum.

The shells are the same for Proca and Klein–Gordon, because both have the same dispersion. The Dirac shell is the
matrix equation $\gamma p=m$, whose square is $k^2=m^2$; the matrix structure is the spin, and the scalar shell is the
dispersion.

## A Mass Can Be Topological

**The claim.** A massive spin-one field can acquire its mass in two ways. The **Proca** mass is second order and scalar: a term $\mu^{2}\sum_{\imath}\varepsilon_{\imath}A_{\imath}A_{\imath}$ in the Lagrangian and a Klein–Gordon factor in the propagator. A **topological** mass is first order: one derivative, one power of $m$, and a Levi-Civita symbol. The two are dual descriptions of one set of propagating modes, and a single parent action contains both.

**The parent.** Written in the s-vector variables, a first-order action has two reductions. Eliminating the auxiliary potential returns the Dirac Lagrangian; eliminating the Dirac field returns a second-order Lagrangian whose mass term is first order. In four dimensions that term is the cubic form; on the three-dimensional spin manifold, sliced by the embedding vector $j$, it is exactly Maxwell plus Chern–Simons — the topologically massive connection of Deser, Jackiw and Templeton.

**Why the mass is topological.** Because the term carrying it has one derivative and no metric. A Proca mass needs a metric to contract $A$ with itself; a Chern–Simons mass does not, so it survives on any manifold. The self-dual field strength is where the difference shows: the topological branch propagates a *self-dual* field, the Proca branch a field with both helicities.

**What the duality does and does not say.** It says the two Lagrangians describe the same modes classically and that the map between them is an elimination, not an approximation. It does not say they are the same quantum theory: the measures differ, and the quantum statement carries the usual caveats about the determinant's sign.

**Why it belongs in this layer.** It is the first place where the claim that a mass is a term in an action and not a property of a field becomes checkable. Two masses, one parent action, two eliminations: the mass's location is a choice of variable, and what the choice leaves behind is the field's degrees of freedom.

## The Limits

| limit | from | to | the deleted term |
|---|---|---|---|
| massless | Proca | Maxwell | the mass |
| massless | Dirac | Weyl | the mass coupling |
| non-relativistic | Dirac | Pauli, then Schrödinger | the small component |
| non-relativistic | Klein–Gordon | Schrödinger | the antiparticle branch |
| static | Proca | Yukawa | the retardation |
| static | Maxwell | Coulomb | the retardation |

The limits are the case tree's lower branches. Each deletes one term, and each is exact in its own regime. The
massless limit of Proca is not the massless limit of the display: the display's massless limit sends the mass to zero
by sending the coupling to zero, and the free layer's massless limit deletes the mass term while keeping the field.
The distinction is the ray's, and it is why the free layer's Maxwell leaf is a leaf of the free layer and not the
display's massless limit.

## Five Checks

**The dispersion check.** Every equation has the shell \(E^2=p^2c^2+m^2c^4\), with \(m=0\) for Maxwell. The check
is the plane-wave solution.

**The polarisation check.** Proca has three, Maxwell two, Dirac four states and Klein–Gordon two branches. The counts
are the degrees of freedom the fields carry.

**The limit check.** Each limit deletes one term and is exact in its regime. The massless, non-relativistic and static
limits are the ones the case tree uses.

**The gauge check.** Maxwell is invariant under \(A_\mu\to A_\mu+\partial_\mu\alpha\); Proca is not, because the mass
term breaks the invariance. The check is the divergence condition.

**The biquaternion check.** The three biquaternion forms reproduce the three equations, with the mass as the wave
number \(\nu_m=mc/h\). The check is the factor \(4\pi^2\nu_m^2\).

## Summary

The free layer has four equations. Proca carries a mass and three polarisations; Maxwell is its massless limit and
carries two; Dirac carries a mass and two chiralities; Klein–Gordon carries a mass and two branches. Each has the
shell \(E^2=p^2c^2+m^2c^4\), and each has a massless, a non-relativistic and a static limit. The biquaternion forms
are the same equations in the algebra's notation.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A_\mu$ | the vector potential |
| $F_{\mu\nu}$ | the field strength |
| $\psi$ | the Dirac field |
| $h$ | the scalar |
| $m$ | the mass |
| $\nu_m$ | the mass wave number, $mc/h$ |
| $\tilde\nabla_\Phi,\Box_\Phi$ | the biquaternion gradient and d'Alembertian |

## Further Reading

- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the Proca, Dirac and Klein–Gordon equations.
- Steven Weinberg, *The Quantum Theory of Fields*, vol. I (Cambridge University Press, 1995), for the Proca equation and the Goldstone mechanism.
- Matthew D. Schwartz, *Quantum Field Theory and the Standard Model* (Cambridge University Press, 2014), for the free equations and their non-relativistic limits.
- Alexandre Proca, “Sur la théorie ondulatoire des électrons positifs et négatifs,” *Journal de Physique et le Radium* 7 (1936), for the massive vector equation.
