# __The Quantum Apparatus of Classical Mechanics: The Action Without an Amplitude__

----> <a href="../articles_physics_simplified/the-quantum-apparatus-of-classical-mechanics-the-action-without-an-amplitude_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The non-relativistic non-quantum scalar band is classical mechanics. **What apparatus does a classical particle have?**

**The answer.**

$$
\boxed{\;\text{an action, a Hamilton--Jacobi equation and a flow; no propagator, no path integral and no interference.}\;}
$$

**Two statements.** **The action is the classical functional, and its variation is the equation of motion**, so the apparatus-shaped object is the flow that the action generates. **And the action is not exponentiated into an amplitude**: the only place $e^{2\pi iS/h}$ appears in the band is the stationary-phase lemma that derives the classical path from a sum over histories, and that lemma is used to remove the sum, not to keep it.

**The scope.** Non-relativistic, non-quantum, spin-zero origin: the classical free particle, the harmonic oscillator, the central-force problem and the classical Coulomb problem. **The carrier is a worldline, not a field.**

**Position.** The apparatus article of the spin-zero block of *Biquaternion Universe Non Relativistic Non Quantum Approximation*. The content and the applications are the companion articles'; this one states why the apparatus slot is an action and a flow rather than a propagator.

**The received letters, recorded once.** The literature writes the classical flow Φ with a t subscript; this article writes $\digamma_{\mathrm{evl},t}$.

## The Action and Its Variation

**The classical action is**

$$
S[q]=\int_{t_1}^{t_2}dt\;L(q,\dot q,t),
$$

**and its variation gives the Euler--Lagrange equation.** The action is a functional on paths, and the physical path is the stationary point; **that is the whole apparatus of the band.**

**The Hamilton--Jacobi equation is the same statement in phase space.** With $p=\partial L/\partial\dot q$ and $H=p\dot q-L$, the action $S(q,t)$ satisfies

$$
\frac{\partial S}{\partial t}+H\left(q,\frac{\partial S}{\partial q},t\right)=0,
$$

**and the flow is $\dot q=\partial H/\partial p$.** The action is a generating function, not a phase.

**The action is not exponentiated into an amplitude.** A quantum apparatus uses $e^{2\pi iS/h}$ and sums over paths; the band uses the same phase once, in the stationary-phase lemma, and what the lemma leaves is the stationary path and its flow. **$h$ enters there as the inverse scale of the phase and nowhere in the equation of motion.**

## The Flow as the Propagator-Shaped Object

**The classical flow $\digamma_{\mathrm{evl},t}$ carries an initial point to a final point.** For a free particle,

$$
q(t)=q_0+v_0t,
\qquad
v_0=\frac{q(t)-q_0}{t},
$$

**and for the harmonic oscillator the flow is a rotation in $(q,p)$.** The flow is the classical analogue of a propagator, and it is a map on phase space rather than a kernel on configuration space.

**The Van Vleck determinant is the shadow of a quantum propagator.** The classical action's second variation,

$$
\det\left(-\frac{\partial^{2}S}{\partial q\,\partial q'}\right),
$$

**is the factor that would appear in a semiclassical propagator**, but the band has no quantum propagator for it to correct. **It is a classical object**, and its singularities are caustics of the flow.

**The flow has no interference.** Two paths can reach the same point, and classically the stationary path is selected by the initial data; **there is no sum over the non-stationary ones**, so there is no interference term. **The absence of interference is the absence of a sum of amplitudes.**

## What the Apparatus Does Not Contain

**No propagator.** The flow is a map, not the inverse of a differential operator; there is no momentum-space denominator and no pole.

**No path integral.** A path integral is a sum over histories with a phase; the band has a single stationary history and no sum.

**No interference.** Two classical paths do not add amplitudes; **the superposition principle is a quantum statement**, and the band has no amplitudes to superpose.

**No action quantum.** $h$ appears once, as the inverse scale of the phase in the stationary-phase derivation, and no equation of motion carries it; **the classical limit is not a limit here, it is the theory.**

**No state space.** A classical particle has a phase-space point, not a wave function; **the band has no Hilbert space and no Born rule.**

## What the Band Does Supply

**The action and the equations of motion.** The free particle, the oscillator, the central-force problem and the Coulomb problem. **The action is the band's central object**, and its variation is the equation of motion.

**The Hamilton--Jacobi equation.** The generating function of the flow, with the action as its solution. **That is the band's nearest object to a propagator**, and it is a classical partial differential equation.

**The symmetries and conservation laws.** The central-force problem's angular momentum, the Coulomb problem's hidden $\mathrm{SO}(4)$, and the Runge--Lenz vector. **They are classical consequences of the action**, and they do not need a quantum apparatus.

## Checks

1. The action is a functional on paths, and its variation gives the equation of motion.
2. The Hamilton--Jacobi equation is the phase-space form of the same statement.
3. The flow is the classical analogue of a propagator.
4. The Van Vleck determinant is a classical second variation, not a quantum correction.
5. The phase $e^{2\pi iS/h}$ appears only in the stationary-phase lemma, and there is no sum over paths and no interference.
6. There is no state space and no Born rule, and $h$ enters only as the phase's inverse scale.
7. The central-force and Coulomb symmetries are classical consequences of the action.

## Summary

**Classical mechanics has an action, a Hamilton--Jacobi equation and a flow, and no quantum apparatus.** The action is not exponentiated, the flow is a map on phase space, and the Van Vleck determinant is a classical second variation. **There is no propagator, no path integral, no interference and no state space**, the phase appears only as the weight the stationary-phase lemma removes, and the band's nearest object to a propagator is the Hamilton--Jacobi generating function.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $S[q]$ | the classical action functional |
| $H(q,p,t)$ | the Hamiltonian |
| $\digamma_{\mathrm{evl},t}$ | the classical flow |
| $\det(-\partial^{2}S/\partial q\,\partial q')$ | the Van Vleck determinant |

## Further Reading

- [The Non-Quantum Limit of the Action Principle and the Lagrangian](the-non-quantum-limit-of-the-action-principle-and-the-lagrangian.html). The action and the Hamilton--Jacobi equation.
- [The Classical Free Particle and Inertial Frames](the-classical-free-particle-and-inertial-frames-in-biquaternionic-form.html). The free flow.
- [The Classical Harmonic Oscillator and the Two-Sector Structure](the-classical-harmonic-oscillator-and-the-two-sector-structure-in-biquaternionic-form.html). The oscillator flow.
- [Biquaternion Universe Non Relativistic Non Quantum Approximation](../physics.html). The category.
