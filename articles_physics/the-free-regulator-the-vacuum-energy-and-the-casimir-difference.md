# __The Free Regulator: The Vacuum Energy and the Casimir Difference__

----> <a href="../articles_physics_simplified/the-free-regulator-the-vacuum-energy-and-the-casimir-difference_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The free layer has no vertex and no loop, so it has no ultraviolet divergence from a diagram. It has
one divergence nevertheless: the zero-point energy of the vacuum. What is that divergence, how is it regulated, what
is subtracted, and what finite remainder survives?

**The answer.**

$$
\boxed{\;
E_0=\frac12\sum_k\omega_k\ \text{diverges};\qquad
E_0^{\mathrm{reg}}\ \text{is finite};\qquad
E_{\mathrm{Casimir}}(d)=E_0(d)-E_0(\infty)\ \text{is finite and measurable}.\;}
$$

The vacuum energy diverges quartically; the regulator makes it finite; normal ordering subtracts it; the Casimir
difference is the finite remainder. The free layer's one divergence is the vacuum's, and its one finite quantum
effect is the Casimir force.

**Where the result sits.**
This is the ninth rung. [The Empty Diagram
rung](the-empty-diagram-the-free-s-matrix-and-why-there-is-no-cross-section.html) states that there is no
scattering; this rung states the one place the free vacuum is not empty. The regulator rung is the free layer's
entire ultraviolet content.

**What the article does not do.** It does not regulate a loop; there is no loop. It does not renormalise a coupling;
there is no coupling. It regulates the zero-point sum and computes the finite difference.

## The Vacuum Energy

Each free mode is a harmonic oscillator with frequency $\omega_k$. The vacuum energy is the sum of the zero-point
energies:

$$
E_0=\frac12\sum_k\omega_k .
$$

The sum over $k$ diverges. In a box of volume $V$ the density of modes is $V\mathrm d^3k/(2\pi)^3$, and the sum
becomes

$$
E_0=\frac{V}{2}\int\frac{\mathrm d^3k}{(2\pi)^3}\omega_k .
$$

For large $k$, $\omega_k\approx c|k|$, and the integral is quartically divergent:

$$
E_0\sim Vc\int^{\Lambda}\frac{\mathrm d^3k}{(2\pi)^3}|k|
\sim Vc\frac{\Lambda^4}{8\pi^2}.
$$

The divergence is the free layer's one ultraviolet problem. It is not a loop divergence, because there is no loop;
it is the sum over the infinitely many modes of the free field.

## The Regulator

A regulator makes the sum finite. Three are standard.

**The cutoff.** Restrict the momentum to $|k|<\Lambda$. The integral becomes finite and depends on $\Lambda$:

$$
E_0(\Lambda)=Vc\frac{\Lambda^4}{8\pi^2}.
$$

**Dimensional regularisation.** Continue the momentum integral to $d=4-\epsilon$ dimensions. The integral becomes a
pole in $\epsilon$:

$$
E_0\propto Vc\frac{1}{\epsilon}.
$$

**Pauli–Villars.** Subtract the contribution of a heavy ghost field of mass $M$. The difference is finite and depends
on $M$:

$$
E_0(M)-E_0(\infty)\propto Vc\,M^4 .
$$

The three regulators agree on the divergent part and differ on the finite part. The difference is the scheme
dependence, and it is removed by the subtraction.

## The Subtraction

The divergence is removed by normal ordering. The normal-ordered Hamiltonian is

$$
{:}H{:}=H-E_0 ,
$$

and the subtraction is exact for the free theory. The statement is that the vacuum has zero energy by definition;
the definition is a choice, and the choice is the same in every free field.

The subtraction is not a counterterm in the usual sense. A counterterm cancels a divergence in a coupling; the free
layer has no coupling. The subtraction cancels the vacuum energy, and the cancellation is a choice of the zero of
energy.

The scheme dependence is the finite part's. A cutoff, dimensional regularisation and Pauli–Villars differ by a finite
constant, and the constant is removed by the same subtraction. The physical quantities are the differences, and the
differences are scheme-independent.

## The Casimir Difference

The Casimir effect is the difference between the vacuum energy with a boundary and without:

$$
E_{\mathrm{Casimir}}(d)=E_0(d)-E_0(\infty).
$$

For two conducting plates of area $A$ separated by $d$, the modes between the plates are quantised in the transverse
direction:

$$
k_z=\frac{n\pi}{d},\qquad n=1,2,\dots
$$

The energy is

$$
E_0(d)=\frac{cA}{2}\int\frac{\mathrm d^2k_\parallel}{(2\pi)^2}
\sum_{n=1}^{\infty}\sqrt{k_\parallel^2+\left(\frac{n\pi}{d}\right)^2}.
$$

The sum diverges, and the difference is finite. The standard result is

$$
E_{\mathrm{Casimir}}(d)=-\frac{\pi^2cA}{720d^3}.
$$

The negative sign is the attraction. The force is the derivative:

$$
F=-\frac{\partial E}{\partial d}
=-\frac{\pi^2cA}{240d^4}.
$$

The force is measurable, and it has been measured. It is the free layer's one finite quantum effect, and it needs no
vertex.

The derivation uses a regulator and a subtraction. The regulator makes the sum finite; the subtraction removes the
free-space part; the difference is finite and universal. The universality is the statement that the Casimir energy
depends on the boundary and not on the regulator.

## The Vacuum Energy and Gravity

The absolute vacuum energy matters for gravity, because gravity couples to the stress tensor's trace. The free layer
is flat, so the absolute value does not matter for its own dynamics; it matters only if the layer is coupled to
gravity.

The Casimir difference is measurable because it is a difference. The absolute value is not measurable in the flat
layer, and the free layer does not predict it. The distinction is the same one the radius section draws: inside the
radius are the differences; outside are the absolute values and the gravity coupling.

## The Free Regulator's Ledger

| column | the free layer |
|---|---|
| divergences | one: the zero-point sum, quartic |
| regulators | cutoff, dimensional, Pauli–Villars |
| subtractions | one: normal ordering |
| finite remainder | the Casimir difference |
| measurable effect | the Casimir force |

The ledger is the case's ultraviolet content. One divergence, one subtraction, one finite remainder. There is no
coupling to renormalise and no anomalous dimension to compute.

## Five Checks

**The divergence check.** The zero-point sum is quartically divergent. The check is the power count.

**The regulator check.** The three regulators agree on the divergent part and differ on the finite part. The check is
the scheme dependence.

**The subtraction check.** Normal ordering removes the divergence. The check is the zero vacuum energy.

**The Casimir check.** The difference is finite and negative. The check is the $-1/d^3$ law.

**The force check.** The force is $-1/d^4$ and measurable. The check is the experiment.

## The Finite Part's Scheme

The finite part depends on the regulator, and the dependence is removed by the subtraction. The statement is the
same as the display's scheme dependence, with one difference: the free layer has no coupling to absorb the finite
part, so the finite part is entirely in the vacuum energy. The Casimir difference is scheme-independent because it is
a difference of two vacuum energies in the same scheme.

## The Regulator's Radius

The regulator's radius is the difference between a divergence and a measurement.

**Inside the radius.** The Casimir difference, the force and the boundary dependence. These are finite, universal and
measurable.

**Outside the radius.** The absolute vacuum energy, its gravitational coupling and the cosmological constant. These
are not predicted by the flat free layer, and their infinity is not removed by normal ordering alone.

**The boundary.** The boundary is the difference. A quantity that is a difference is inside; a quantity that is an
absolute value is outside. The Casimir effect is the case's one inside quantity.

## Summary

The free vacuum energy diverges quartically; the regulator makes it finite; normal ordering subtracts it; the Casimir
difference is the finite remainder and the free layer's one measurable quantum effect. The absolute value matters
only for gravity, and the free layer is flat.

## Summary of Notation

| symbol | meaning |
|---|---|
| $E_0$ | the vacuum energy |
| $\Lambda$ | the cutoff |
| $d$ | the plate separation |
| $A$ | the plate area |
| $E_{\mathrm{Casimir}}$ | the Casimir energy |

## Further Reading

- Hendrik B. G. Casimir, “On the Attraction Between Two Perfectly Conducting Plates,” *Proceedings of the Koninklijke Nederlandse Akademie van Wetenschappen* 51 (1948), for the original effect.
- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the vacuum energy and normal ordering.
- Steven Weinberg, *The Quantum Theory of Fields*, vol. I (Cambridge University Press, 1995), for the zero-point sum and the cosmological constant.
- Matthew D. Schwartz, *Quantum Field Theory and the Standard Model* (Cambridge University Press, 2014), for the Casimir computation and the regulator.
