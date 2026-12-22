# __The Strong Force on a Trajectory: The Chromatic Wong Equation and the Precession of Colour__

----> <a href="../articles_physics_simplified/the-strong-force-on-a-trajectory-the-chromatic-wong-equation-and-the-precession-of-colour_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The weak force has a trajectory article. What is the strong force on a trajectory?

**The answer.** A coloured probe in a gluon background obeys Wong's equations: a force built from the curvature, the colour charge and the velocity, and a precession that parallel-transports the colour charge. The equations are standard classical colour dynamics, transcribed. The framework supplies the connection and the guidance equation's commutator term; the derivation of that term is [The Primordial Force Law](the-primordial-force-law-and-the-two-wong-terms.html)'s, and this article is the $SU(3)_c$ instance.

**The boundary.** The probe is a test particle. The background is prescribed, the backreaction is neglected, and the trajectory is classical. The equations do not solve QCD, do not confine, and do not replace the Wilson line. They are the classical limit that the quantum colour dynamics reduces to when the probe is heavy and the background is weak.

## The Two Equations

For a probe of mass $m$, position $x_{\imath}(\tau)$, velocity $u_{\imath}=dx_{\imath}/d\tau$, and colour charge $Q_{a}$ in the adjoint of $SU(3)_c$,

$$
\boxed{\;m\frac{du_{\imath}}{d\tau}=g_{s}\sum_{a}\sum_{\jmath}\varepsilon_{\jmath}F_{a,\imath\jmath}Q_{a}u_{\jmath},
\qquad
\frac{dQ_{a}}{d\tau}=-g_{s}\sum_{b,c}f_{abc}\sum_{\imath}\varepsilon_{\imath}u_{\imath}A_{b,\imath}Q_{c}.\;}
$$

The convention is the one [The Primordial Force Law](the-primordial-force-law-and-the-two-wong-terms.html) fixes: $F_{\imath\jmath a}=\partial_{\imath}A_{\jmath a}-\partial_{\jmath}A_{\imath a}+g_{s}f_{abc}A_{\imath b}A_{\jmath c}$, and the covariant derivative is $\partial_{\imath}-ig_{s}A_{\imath}$. The relative sign of the two equations is convention-independent once $F$ and $D$ are fixed this way; the overall sign of the force is not.

**The first equation is a force.** It is the colour analogue of the Lorentz force: curvature times charge times velocity. The charge is a vector in the adjoint, the curvature is adjoint-valued, and the contraction $\sum_a F_a Q_{a}$ is the colour field the probe sees. In the Abelian limit $f_{abc}=0$, the charge is a number and the equation is the ordinary Lorentz force.

**The second equation is a precession.** It says the colour charge is parallel-transported along the trajectory. The charge does not change its Casimir; it changes its direction in the adjoint. That is the statement that colour is a frame-dependent label: a probe that moves through a gluon field carries its colour along the connection, and two probes at the same point with different histories have different colour orientations.

## What the Equations Say

**The Casimir is conserved.** Contracting the precession equation with $Q_{a}$,

$$
\frac{d}{d\tau}\bigl(Q_{a}Q_{a}\bigr)=2Q_{a}\frac{dQ_{a}}{d\tau}
=-2g_{s}f_{abc}Q_{a}Q_{c}A_{b,\imath}u_{\imath}=0,
$$

because $f_{abc}$ is antisymmetric in $a,c$. The colour charge rotates, but its length in the adjoint is fixed. For a quark in the fundamental, the conserved quantity is the quadratic Casimir $C_F=\tfrac43$; for a gluon in the adjoint, $C_A=3$. The precession is a rotation, not a change of representation.

**The force is a contraction, not a commutator.** The probe's charge is a vector, so the force is the pairing $F_a Q_{a}$. This is the difference from the primordial fluid, where the charge is a matrix and the only canonical bilinear is the commutator. The Wong equation is the vector-charge limit; the matrix-valued charge's force is [The Primordial Force Law](the-primordial-force-law-and-the-two-wong-terms.html)'s commutator. The two are not the same equation, and the corpus keeps them apart.

**The trajectory is a probe's.** The background $A_{\imath}$ is not evolved. The probe's current is not the source of the background; the backreaction is dropped. That is the definition of a test particle, and it is the reason the equations are solvable: the force is a prescribed field, and the precession is a prescribed connection.

## The Probe Approximation

The Wong equations are the classical limit of the quantum colour dynamics. In the quantum theory, the probe is a Wilson line,

$$
W_{\mathcal C}=\mathcal P\exp\!\left(ig_{s}\int_{\mathcal C}A_{\imath,a}T_{a}\,dx_{\imath}\right),
$$

and the classical precession is the statement that the Wilson line's colour orientation is parallel-transported. The eikonal approximation makes the correspondence explicit: a fast probe's scattering amplitude is the Wilson line's expectation value, and the classical trajectory is the stationary phase.

**What the approximation does not contain.** It does not contain confinement. A single probe in a prescribed background can be followed while the coupling is small; at long distances the background is not weak, the probe is not heavy enough, and the trajectory language fails. It does not contain the backreaction, the gluon self-interaction, or the formation of flux tubes. Those are the strong-force articles' subjects, not this one's.

**Why the article is still useful.** It is the classical limit that every strong-force calculation must reproduce. The force and the precession are the two structures a quantum calculation is compared against; the Casimir conservation is the first check; the Abelian limit is the second. An article that skipped the probe would have no classical correspondence to state.

## The Framework's Part

The $SU(3)_c$ connection is the kernel of the primordial $SU(4)$ connection at the restructuring: $iD=\operatorname{diag}(-3i,i,i,i)$ leaves nine generators fixed and moves six, and the fixed part is $\mathfrak{u}(3)=\mathfrak{su}(3)_c\oplus\mathfrak{u}(1)_{B-L}$. The strong force is that kernel, with the primordial coupling at the matching. The derivation of the force from the guidance equation is [The Primordial Force Law](the-primordial-force-law-and-the-two-wong-terms.html)'s; the connection and the curvature are [The Covariant Derivative and Connection in Biquaternionic Form](the-covariant-derivative-and-connection-in-biquaternionic-form.html)'s; the action and the currents are [The Lagrangian and Quantum Chromodynamics](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html)'s.

**What the framework supplies.** The connection, the curvature, the commutator term and the parallel transport. **What it imports.** The probe approximation, the classical limit, the background field and the coupling's value. The Wong equation is not a framework result; it is the standard classical colour dynamics read on the framework's connection.

## The Contrast with the Weak Force

The weak force's trajectory article is [The Weak Force in Biquaternionic Form](the-weak-force-in-biquaternionic-form.html). The contrast is structural.

- **The strong force is long-range in the probe limit; the weak force is a contact interaction.** The $W$ and $Z$ are heavy, so the weak force is a four-fermion contact at low energy; the gluon is massless, so the colour force has a long-range classical limit, and the probe approximation is meaningful over distances where the coupling is small.
- **The strong charge precesses; the weak charge changes flavour.** Colour is conserved and parallel-transported; the weak charged current changes the fermion's flavour and the $W$ carries the charge away. The strong force's precession is a rotation in the adjoint; the weak force's vertex is a transition.
- **The strong force confines; the weak force does not.** The Wong equation does not confine, and the weak contact does not either; confinement is the strong sector's long-distance statement, and it is outside both trajectory articles.

## The Checks

- **The Casimir.** $Q_{a}Q_{a}$ is conserved by the antisymmetry of $f_{abc}$.
- **The Abelian limit.** $f_{abc}=0$ gives the ordinary Lorentz force and a constant charge.
- **The sign.** The convention is the corpus's; the relative sign of force and precession is fixed once $F$ and $D$ are.
- **The classical limit.** The Wilson line's stationary phase reproduces the precession; the eikonal amplitude reproduces the force.
- **The count.** Eight gluons, eight adjoint charges; the probe carries one colour vector, not eight independent numbers.

## Summary

A coloured probe in a gluon background obeys Wong's equations: the force is $g_{s}F_{a,\imath\jmath}Q_{a}u_{\jmath}$, and the colour charge precesses by $-g_{s}f_{abc}A_{b,\imath}Q_{c}u_{\imath}$. The Casimir is conserved, the charge rotates in the adjoint, and the Abelian limit is the Lorentz force. The equations are a probe approximation: the background is prescribed, the backreaction is dropped, and confinement is outside. The framework supplies the $SU(3)_c$ connection as the kernel of the primordial $SU(4)$ connection and the guidance equation's commutator term; the Wong equation is the vector-charge limit of that term, and the derivation is the Primordial Force Law's. The weak force's trajectory is a contact interaction; the strong force's is a long-range colour precession.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A_{\imath,a}$ | the gluon connection, $a=1,\dots,8$ |
| $F_{\imath\jmath,a}$ | the gluon curvature |
| $Q_{a}$ | the probe's colour charge in the adjoint |
| $f_{abc}$ | the $SU(3)$ structure constants |
| $g_{s}$ | the strong coupling |
| $u_{\imath}$ | the probe's four-velocity |
| $C_{F},C_{A}$ | the fundamental and adjoint Casimirs, $\tfrac43$ and $3$ |
| $W_{\mathcal C}$ | the Wilson line along the trajectory |

## Further Reading

- [The Primordial Force Law](the-primordial-force-law-and-the-two-wong-terms.html). The derivation of the force and the two Wong terms.
- [The Lagrangian and Quantum Chromodynamics](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html). The action, the currents and the eight gluons.
- [The Covariant Derivative and Connection in Biquaternionic Form](the-covariant-derivative-and-connection-in-biquaternionic-form.html). The connection and the curvature the force uses.
- [The Force Content of the Primordial Model](the-force-content-of-the-primordial-model-one-connection-a-nine-dimensional-kernel-and-rank-five.html). The $SU(3)$ kernel and the matching.
- [The Weak Force in Biquaternionic Form](the-weak-force-in-biquaternionic-form.html). The contact-interaction contrast.
