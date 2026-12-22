# __The Empty Diagram: The Free S-Matrix and Why There Is No Cross Section__

----> <a href="../articles_physics_simplified/the-empty-diagram-the-free-s-matrix-and-why-there-is-no-cross-section_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Chain article gives the Gaussian generating functional and the four propagators. What is the
S-matrix of the free layer, what is its cross section, and why is the answer "the identity" rather than "one"? The
question is the diagrammatic face of the case: the S-matrix is the connected amputated correlator, and the free layer
has no connected part beyond the propagator.

**The answer.**

$$
\boxed{\;
S=\mathbb 1,\qquad
\mathcal M=0,\qquad
\sigma=0\ \text{or undefined},\qquad
\Gamma=0 .\;}
$$

The free S-matrix is the identity; the scattering amplitude is zero; the cross section is zero for a process with
external particles and undefined for a process with none; the decay rate is zero. The diagram is empty because there
is no vertex to draw.

**Where the result sits.**
This is the eighth rung. [The Chain
rung](the-chain-of-the-free-layer-the-gaussian-functional-and-the-four-propagators.html) gives the generating
functional; this rung reads its connected part; [the Regulator
rung](the-free-regulator-the-vacuum-energy-and-the-casimir-difference.html) states the vacuum divergence. The
empty diagram is the case's scattering statement, and it is exact.

**What the article does not do.** It does not compute a process; there is no process. It does not add a vertex or a
loop. It writes the S-matrix, states the LSZ reduction, defines the cross section and shows why the free layer has
none.

## The S-Matrix

The S-matrix is the operator that maps the incoming state to the outgoing state:

$$
S_{\mathrm{fi}}=\langle v_f,Sv_i\rangle .
$$

In the free layer the states are the Fock states of the free fields, and the operator is the identity:

$$
S=\mathbb 1 .
$$

The identity is the statement that the outgoing state is the incoming state. There is no transition, because there is
no interaction.

The S-matrix is related to the connected amputated correlator by the LSZ reduction. In the free layer the correlator
is the product of propagators, and the amputation removes the external legs, leaving the identity. The reduction is
the next section's subject.

## The LSZ Reduction

The LSZ formula expresses the S-matrix element as the residue of the connected amputated correlator:

$$
\langle v_f,Sv_i\rangle
=\left(\prod_{\text{external}}\lim_{p^2\to m^2}(p^2-m^2)\right)
G_{\mathrm{conn,amp}}(p_1,\dots,p_n).
$$

For the free layer the connected correlator is the product of propagators, and each external leg's factor cancels the
propagator's pole. The residue is one for the identity and zero for every transition. The formula gives

$$
S_{\mathrm{fi}}=\delta_{\mathrm{fi}} .
$$

The delta is the identity's matrix element. There is no connected part with more than two external legs, so there is
no transition amplitude.

The LSZ reduction is the formal statement of the no-vertex theorem. The theorem is the diagrammatic statement; the
reduction is the analytic statement; the two agree.

## The Cross Section

The cross section is the transition probability per unit flux:

$$
\mathrm d\sigma=\frac{|\mathcal M|^2}{64\pi^2s}\mathrm d\Omega
$$

for a $2\to2$ process, with the amplitude $\mathcal M$ the connected amputated correlator. In the free layer
\(\mathcal M=0\), so

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}=0 .
$$

The zero is exact. It is not the statement that the cross section is small; it is the statement that there is no
transition to have a cross section for.

For a process with no external particles the cross section is not zero but undefined: the flux is zero and the ratio
is $0/0$. The distinction is the next section's subject.

## The Decay Rate

The decay rate is the transition probability per unit time:

$$
\Gamma=\frac{|\mathcal M|^2}{2m}\Phi_n,
$$

where $\Phi_n$ is the $n$-body phase space. In the free layer \(\mathcal M=0\), so

$$
\Gamma=0 .
$$

A free particle does not decay. The statement is exact: the particle is stable because there is no vertex through
which it could decay.

## The Optical Theorem

The optical theorem relates the imaginary part of the forward amplitude to the total cross section:

$$
2\,\mathrm{Im}\,\mathcal M(s,0)=s\,\sigma_{\mathrm{tot}} .
$$

In the free layer both sides are zero: the amplitude is zero and the cross section is zero. The theorem is satisfied
trivially, and the triviality is the case's consistency check.

The theorem is the statement that the S-matrix is unitary. The free S-matrix is the identity, and the identity is
unitary. The unitarity is exact, and it is the reason the free layer can be quantised without a ghost.

## The Empty Diagram

A diagram is a graph whose edges are propagators and whose vertices are interactions. The free layer has propagators
and no interactions, so its only diagram is a single edge with two external legs. That edge is the propagator, and it
is not a scattering diagram: it has no vertex, no loop and no internal line.

The empty diagram is the statement that the diagram set is empty. The perturbative expansion of the S-matrix is

$$
S=\mathbb 1+\sum_{\text{diagrams}}\frac{1}{n!}\cdots,
$$

and the sum is empty. The identity is the whole S-matrix, and the sum is zero.

## Why "Undefined" Not "Zero"

The cross section for a process with external particles is zero, because the amplitude is zero and the flux is
nonzero. The cross section for a process with no external particles is undefined, because the flux is zero and the
ratio is $0/0$. The distinction is not pedantic: it is the difference between a process that exists and has zero
probability and a process that does not exist.

The free layer has no scattering process. The cross section is therefore undefined for the case as a whole and zero
for every process with external particles. The two statements are consistent, and the article prints both so that a
reader who checks one is not surprised by the other.

## Five Checks

**The S-matrix check.** The free S-matrix is the identity. The check is the LSZ residue.

**The amplitude check.** The connected amputated correlator is zero beyond the propagator. The check is the diagram
count.

**The cross-section check.** Every process with external particles has zero cross section. The check is the flux
factor.

**The decay check.** The decay rate is zero. The check is the phase space.

**The unitarity check.** The optical theorem is satisfied trivially. The check is the identity's unitarity.

## The Four Leaves

Each leaf has the same empty diagram, with its own propagator.

| leaf | the S-matrix | the propagator |
|---|---|---|
| Maxwell | $\mathbb 1$ | transverse part divided by $k^2$ |
| Proca | $\mathbb 1$ | transverse part divided by $k^2-m^2$ |
| Dirac | $\mathbb 1$ | $i/(\mathbf{g}_{\imath} p_{\imath}-m+i\epsilon)$ |
| Klein–Gordon | $\mathbb 1$ | $i/(k^2-m^2+i\epsilon)$ |

The four identities are the four leaves' scattering content. None has a transition, because none has a vertex.

## Summary

The free S-matrix is the identity, the scattering amplitude is zero, and the cross section is zero for every process
with external particles and undefined for the case as a whole. The decay rate is zero, the optical theorem is
satisfied trivially, and the diagram set is empty because there is no vertex.

## Summary of Notation

| symbol | meaning |
|---|---|
| $S$ | the S-matrix |
| $\mathcal M$ | the scattering amplitude |
| $\sigma$ | the cross section |
| $\Gamma$ | the decay rate |
| $G_{\mathrm{conn,amp}}$ | the connected amputated correlator |

## Further Reading

- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the S-matrix, the LSZ reduction and the cross section.
- Steven Weinberg, *The Quantum Theory of Fields*, vol. I (Cambridge University Press, 1995), for the LSZ formula and the optical theorem.
- Matthew D. Schwartz, *Quantum Field Theory and the Standard Model* (Cambridge University Press, 2014), for the free S-matrix and the empty diagram.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the free-layer branch.
