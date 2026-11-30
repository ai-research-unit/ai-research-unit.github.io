# __The Quantum Apparatus of a Non-Quantum Vector Field: The Green's Function Without a Loop__

----> <a href="../articles_physics_simplified/the-quantum-apparatus-of-a-non-quantum-vector-field-the-greens-function-without-a-loop_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The relativistic non-quantum band keeps the Proca equation and removes the loop. **What apparatus does a classical vector field have?**

**The answer.**

$$
\boxed{\;\text{a classical Green's function and a Lorenz constraint; no Feynman propagator, no ghost, no path integral and no loop.}\;}
$$

**Two statements.** **The mass term makes the Proca operator invertible**, so there is no Faddeev--Popov fixing and no ghost; the Lorenz condition survives as a constraint on the solutions, not as a choice of representative. **And a Green's function is not a propagator in the quantum sense**: it has a contour and a source, not a particle content.

**The scope.** Relativistic, non-quantum, spin one: the Proca equation in the non-quantum limit, with the real field's word carrying a scale and a boost and **no phase**. **The limit is patchwise**, near the extrema of the scale, and it reads as a constraint on the frame rather than as a mass shell on a momentum.

**Position.** The apparatus article of the spin-one block of *Biquaternion Universe Relativistic Non Quantum Approximation*. The action and the equation are the two companion articles'; this one states what the apparatus slot can and cannot contain.

## The Classical Green's Function

**The Proca equation is**

$$
\partial_{\imath}F_{\imath\jmath}-k_m^{2}A_{\jmath}=j_{\jmath},
\qquad
F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath},
$$

**and its Green's function is the inverse of the operator**

$$
D_{\imath\jmath}(k)=\frac{1}{k^{2}-k_m^{2}}\left(\delta_{\imath\jmath}-\frac{k_{\imath}k_{\jmath}}{k_m^{2}}\right)
$$

**in momentum space, with a contour chosen by the boundary condition.** The pole at $k^{2}=k_m^{2}$ is the mass shell; the residue is the Proca numerator, transverse plus longitudinal.

**The mass term makes the operator invertible.** For $k_m=0$ the operator has the four-dimensional kernel of pure gradients and no inverse; for $k_m\neq0$ the massless kernel's longitudinal vector $k_{\imath}$ gives $-k_m^{2}k_{\imath}$, which is not zero. **That is why the Proca field needs no Faddeev--Popov fixing and no ghost**, and why the Green's function is the whole apparatus. **The Lorenz condition is still a constraint on the solutions**, but it is not a choice of representative and it introduces no determinant.

**On the Lorenz surface the operator is four scalar Klein--Gordon operators with one constraint.** The componentwise inverse is the scalar Green's function times the projector $\delta_{\imath\jmath}-k_{\imath}k_{\jmath}/k_m^{2}$, and the constraint removes the fourth component. **The two statements are consistent**: the inverse exists on the four components, and the physical solutions are the constrained ones.

**The contour is the boundary condition, not a particle.** A retarded contour gives the classical response to a source; an advanced contour gives the time-reversed response; a Feynman contour would give a time-ordered correlation, but there is no quantum state to order. **The $i\epsilon$ is a choice of contour and not a statement about particles.**

## The Constraint, Not a Phase

**The real field has no phase.** Its word is a scale $\varrho$ and a boost $U_{\Psi,\mathrm b}$, with no phase bracket at all. **The oscillation is carried by the scale**, which is why the uniform slow ordering fails and why the limit exists only patchwise, near the extrema of $\varrho$.

**At an extremum the limit reads as a constraint on the frame.**

$$
\sum_{\imath}\mathrm{Sc}\left(\Gamma_{\imath}^{2}\right)=4\pi^{2}\nu_m^{2},
$$

**with $\Gamma_{\imath}=A^{-1}\partial_{\imath}A$ the frame's connection.** This is not a mass shell on a momentum; it is a condition on the frame, and it is the band's substitute for an eikonal relation.

**The classical solutions still Fourier-decompose.** A real massive vector has three polarisations on the Lorenz surface, and the decomposition is

$$
A_{\imath}(x)=\sum_{\lambda=1}^{3}\int\frac{d^{3}k}{(2\pi)^{3}2\omega_k}\,
a_{\lambda}(k)\,\epsilon_{\lambda,\imath}(k)\,e^{ikx}+\text{c.c.},
$$

**with classical amplitudes and no creation or annihilation operators.** The decomposition is a Fourier decomposition, not a quantisation, and the count of three is a count of solution branches rather than of particles.

**There is no spin in this chart.** The word has no rotor bracket, so the spin transport of the Dirac chart has no counterpart here. **The three polarisations are not a spin variable**, and the band says so: no rays, no current and no spin.

**There is no ghost because there is no gauge orbit to remove.** The Faddeev--Popov construction is a quantum measure for a degenerate quadratic form; the Proca form is not degenerate, so the construction has nothing to do. **The Lorenz condition is a constraint, not a gauge fixing.**

## What the Apparatus Does Not Contain

**No Feynman propagator.** A Feynman propagator is the inverse of a quantum operator with a time-ordering prescription; the classical Green's function is the inverse of a differential operator with a boundary condition. **The two have the same denominator and different meanings.**

**No loop.** A loop needs a quantum field and a phase; the band has neither. **The classical Green's function can be used to solve a source problem, and it cannot be used to close a loop.**

**No vertex.** The Proca equation is linear in the free case; the non-quantum limit's interaction terms are the coupling to a current, and that is a source rather than a Feynman rule.

**No particle content.** The mode expansion has amplitudes, not occupation numbers; the classical field has no vacuum, no statistics and no spin-statistics theorem. **A reader who counts three polarisations has counted degrees of freedom, not particles.**

## What the Band Does Supply

**The action and the equation.** The Proca action in the non-quantum limit, with the mass term's cost $\tfrac12k_m^{2}|A|^{2}$. **The equation is the variation**, and the Green's function is its inverse on the Lorenz surface.

**The constraint structure.** The word has two brackets and two equations: the amplitude's equation and the frame's transport. **The limit exists patchwise near the extrema of the scale**, and there it reads $\sum_{\imath}\mathrm{Sc}(\Gamma_{\imath}^{2})=4\pi^{2}\nu_m^{2}$, a constraint on the frame. **The count of three polarisations before the limit and three after** is the band's structural statement, and it is not a quantisation.

**The classical fluid.** The Proca chart is a fluid with a stiff equation of state, and the third polarisation is a constraint. **That is the band's nearest object to a quantum apparatus**, and it is a fluid rather than a propagator.

## Checks

1. The Proca operator is invertible for $k_m\neq0$, so no Faddeev--Popov fixing and no ghost are needed.
2. The Lorenz condition is a constraint on the solutions, not a choice of representative.
3. The Green's function is the inverse of the classical operator with a contour.
4. The real field has no phase; the limit is patchwise and gives a frame constraint.
5. The Fourier decomposition has three polarisations and classical amplitudes.
6. There is no Feynman propagator, ghost, loop, vertex, particle content or spin.
7. The classical fluid is the nearest apparatus-like object.

## Summary

**The non-quantum vector field has a Green's function and no apparatus in the quantum sense.** The mass term makes the Proca operator invertible, so there is no ghost; the Green's function is its classical inverse, and the Lorenz condition is a constraint rather than a gauge fixing. **The real field has no phase**, the limit is patchwise and reads as a frame constraint, and the Fourier decomposition has three polarisations with classical amplitudes. **There is no Feynman propagator, no ghost, no loop and no particle content**, and the band's nearest object is the classical Proca fluid.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $k_m$ | the mass wave number |
| $D_{\imath\jmath}(k)$ | the classical Green's function |
| $\varrho$ | the scale of the real field |
| $\Gamma_{\imath}$ | the frame's connection |
| $\nu_m$ | the mass frequency |

## Further Reading

- [The Proca Equation in the Non-Quantum Limit](the-proca-equation-in-the-non-quantum-limit.html). The equation and the obstruction.
- [The Lagrangian and the Proca Equation in the Non-Quantum Limit](the-lagrangian-and-the-proca-equation-in-the-non-quantum-limit.html). The action and the constraint.
- [The Classical Spin-One Fluid](the-classical-spin-one-fluid-the-proca-current-the-stiff-equation-of-state-and-the-constraint.html). The fluid chart.
- [Biquaternion Universe Relativistic Non Quantum Approximation](../physics.html). The category.
