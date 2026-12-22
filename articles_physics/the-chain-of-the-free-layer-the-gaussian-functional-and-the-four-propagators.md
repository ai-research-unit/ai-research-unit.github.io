# __The Chain of the Free Layer: The Gaussian Functional and the Four Propagators__

----> <a href="../articles_physics_simplified/the-chain-of-the-free-layer-the-gaussian-functional-and-the-four-propagators_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Promotion article gives the operators and the Fock space; the Diagram article states that there
is no diagram. What is the object that computes the correlators between the two? The object is the generating
functional, and for the free layer it is a Gaussian. The question is why the Gaussian is exact, what its inverse is,
and why the chain stops at the propagator.

**The answer.**

$$
\boxed{\;
Z[J]=Z[0]\exp\left(-i\pi\int J\Delta J\right),
\qquad
\Delta=K^{-1},
\qquad
G_n=\text{the Gaussian moments}.\;}
$$

The free generating functional is a Gaussian; the propagators are its four inverses; the correlators are the Gaussian
moments; and the connected part beyond the propagator is zero, because there is no vertex.

**Where the result sits.**
This is the seventh rung. [The Promotion
rung](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html) gives the
operators; this rung builds the functional and inverts it; [the Diagram
rung](the-empty-diagram-the-free-s-matrix-and-why-there-is-no-cross-section.html) states that there is no
diagram. The chain is short because the layer has no interaction.

**What the article does not do.** It does not compute a scattering amplitude; there is none. It does not add a
vertex or a loop. It writes the Gaussian, derives the four inverses, states Wick's theorem and proves the no-vertex
statement.

## The Generating Functional

The generating functional is the integral of the exponential of the action with a source:

$$
Z[J]=\int\mathcal D\xi\,\exp\left(2\pi i\int\left(\mathcal L_0+J\xi\right)\right).
$$

For a quadratic action, the integral is Gaussian. Completing the square gives

$$
Z[J]=Z[0]\exp\left(-i\pi\int J\Delta J\right),
\qquad
\Delta=K^{-1},
$$

where $K$ is the kinetic operator. The integral is exact because the action is quadratic; no loop expansion and no
approximation is involved.

For the fermion, the source is Grassmann and the integral gives the determinant and the inverse Dirac operator:

$$
Z[\bar\eta,\eta]=\int\mathcal D\bar{\tilde{Ξ}}\mathcal D\tilde{Ξ}\,
\exp\left(2\pi i\int\left(\bar{\tilde{Ξ}}(\mathbf{D}_{\partial}-m)\tilde{Ξ}+\bar\eta\tilde{Ξ}+\bar{\tilde{Ξ}}\eta\right)\right)
=\det(\mathbf{D}_{\partial}-m)\exp\left(-2\pi i\bar\eta\Delta_D\eta\right).
$$

For the vector, the source is a conserved current and the integral gives the inverse Maxwell or Proca operator.

The generating functional is the chain's first object. The correlators are its functional derivatives:

$$
G_n(x_1,\dots,x_n)=\frac{1}{Z[0]}\frac{\delta^nZ[J]}{\delta J(x_1)\cdots\delta J(x_n)}\bigg|_{J=0}.
$$

## The Four Inverses

Each propagator is the inverse of a kinetic operator.

**The Klein–Gordon.** The operator is $m^2-\Box$, whose symbol is $m^2-k^2$, and the inverse in momentum space is

$$
\Delta_{\mathrm{KG}}(k)=\frac{i}{k^2-m^2+i\epsilon}.
$$

**The Dirac.** The operator is $\mathbf{D}_{\partial}-m$, and the inverse is

$$
\Delta_{\mathrm{D}}(p)=\frac{i}{\mathbf{g}_{\imath} p_{\imath}-m+i\epsilon}.
$$

**The Maxwell.** The operator is the transverse projector times $-\Box$, and the inverse is the transverse part
divided by $k^2$:

$$
\Delta_{\mathrm{M},\imath\jmath}(k)=\frac{-i}{k^2+i\epsilon}\left(\eta_{\imath\jmath}-\frac{k_{\imath} k_{\jmath}}{k^2}\right).
$$

**The Proca.** The operator is the transverse projector times $m^2-\Box$, and the inverse is the transverse part
divided by $k^2-m^2$:

$$
\Delta_{\mathrm{P},\imath\jmath}(k)=\frac{-i}{k^2-m^2+i\epsilon}\left(\eta_{\imath\jmath}-\frac{k_{\imath} k_{\jmath}}{m^2}\right).
$$

The four inverses are the chain's output. They are the free layer's only amplitudes: every correlator is a product
of propagators, and there is no other object.

## Wick's Theorem

The correlators are the Gaussian moments. The theorem is the statement that every correlator is the sum over
pairings of propagators:

$$
\langle\xi(x_1)\cdots\xi(x_{2n})\rangle
=\sum_{\text{pairings}}\Delta(x_{i_1}-x_{j_1})\cdots\Delta(x_{i_n}-x_{j_n}).
$$

**The two-point function.** $\langle\xi(x)\xi(y)\rangle=\Delta(x-y)$.

**The four-point function.** The sum of the three pairings.

**The odd correlators.** Zero, because the Gaussian is even.

The theorem is the free layer's whole diagrammatic content. There is no vertex, so there is no connected part beyond
the propagator. A connected diagram with more than two external legs would need a vertex, and the free layer has none.

## No Vertex

The connected part of the correlator is the sum of the connected diagrams. A connected diagram beyond the propagator
needs a vertex, and the free layer has none. The connected part is therefore zero.

The statement is exact, not an approximation. It is the diagrammatic face of the deletion that defines the case. In
the display the connected part is the sum of the tree and loop diagrams; in the free layer the sum has one term, the
propagator, and the term is the whole.

The no-vertex statement also fixes the S-matrix. The S-matrix is the identity plus the connected amputated
correlator; the connected part is zero; the S-matrix is the identity. The next rung states the consequence: there is
no cross section.

## The Effective Action

The effective action is the Legendre transform of the generating functional:

$$
\Gamma[\xi]=\int J\xi-\ln Z[J],
\qquad
\xi=\frac{\delta\ln Z}{\delta J}.
$$

For the free layer the effective action is the classical action:

$$
\Gamma[\xi]=S_0[\xi].
$$

The equality is exact because the Gaussian integral has no quantum correction beyond the determinant, and the
determinant is a constant that the normalisation removes. The one-loop correction is the logarithm of the
determinant; in the free layer it is the vacuum energy, and it is removed by normal ordering.

The effective action is the chain's last object. It is the classical action, and the statement that it is the
classical action is the statement that the free layer has no quantum correction to its dynamics.

## Five Checks

**The Gaussian check.** The generating functional is a Gaussian; the integral is exact because the action is
quadratic. The check is the exponent.

**The inverse check.** Each propagator inverts its kinetic operator. The check is $K\Delta=1$.

**The pole check.** Each propagator's pole is the mass shell. The check is the dispersion.

**The moment check.** The correlators are the Gaussian moments; Wick's theorem holds. The check is the pairing sum.

**The no-vertex check.** The connected part beyond the propagator is zero; the effective action is the classical
action. The check is the diagram count.

## The Determinant and the Vacuum Energy

The Gaussian integral gives a determinant:

$$
Z[0]=\det(K)^{-1/2}
$$

for a boson and $\det(K)$ for a fermion. The determinant is the product of the eigenvalues, and its logarithm is the
vacuum energy:

$$
E_0=-\frac{1}{2}\sum_k\ln\omega_k^2 .
$$

The sum diverges, and normal ordering removes it. The finite remainder is the Casimir difference.

The determinant is the chain's one quantum correction. It is a constant, so it does not affect the correlators; it
affects the vacuum energy. The next rung states the divergence and the subtraction.

## Summary

The free generating functional is a Gaussian, the propagators are its four inverses, and the correlators are the
Gaussian moments. There is no vertex, so the connected part beyond the propagator is zero, the S-matrix is the
identity and the effective action is the classical action.

## Summary of Notation

| symbol | meaning |
|---|---|
| $Z[J]$ | the generating functional |
| $J$ | the source |
| $\Delta$ | the propagator |
| $K$ | the kinetic operator |
| $\Gamma[\xi]$ | the effective action |

## Further Reading

- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the Gaussian functional and the propagators.
- Steven Weinberg, *The Quantum Theory of Fields*, vol. II (Cambridge University Press, 1996), for the generating functional and Wick's theorem.
- Matthew D. Schwartz, *Quantum Field Theory and the Standard Model* (Cambridge University Press, 2014), for the free correlators and the four propagators.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the free-layer density that the functional inverts.
