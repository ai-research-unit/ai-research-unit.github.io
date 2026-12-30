# __The Informational Sector in Electrodynamics: The Relativistic Qubit, the Non-Copy Reduction, and Frame Dependence__

----> <a href="../articles_physics_simplified/the-informational-sector-in-electrodynamics-the-relativistic-qubit-the-non-copy-reduction-and-frame-dependence_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**What this article is.** This category's instance of *The Informational Sector*. The construction is stated once, in *Biquaternion Universe Material Physics*, §*The Informational Sector*: the tensor product, the partial trace, the three obstructions, the count from three parameters to fifteen. None of it is repeated. What this category adds is the only instance in the series whose two sides are **different carriers**, and everything below follows from that.

**The three claims.**

1. **The qubit is not postulated and it is not non-relativistic.** The elementary carrier of information is the defining module $S=\mathbb{C}^2$ of $\mathbb{B}\cong M_2(\mathbb{C})$, and the Lorentz group acts on it **not** by $*$-unitaries: $SL(2,\mathbb{C})$ preserves the biquaternion norm and not the Hilbert-space norm of a spinor, so the state space is invariant only under the compact $SU(2)$. The pure states are the rays of $S$, which are the celestial sphere.
2. **The two sides of a joint state here are not copies.** The electron's factor is the spinor module; the photon's is the two-dimensional transverse polarisation space, which is a **quotient of the vector carrier by the gauge direction**. Both are $\mathbb{C}^2$, and they are not the same object: one is a spin index, the other a helicity index. So the reduction is over a factor that is not a copy of the first, and the count $3+3+9$ has a different meaning than it does for two electrons.
3. **Frame dependence is the little group and nothing else.** At sharp momenta a boost acts on the spin factor by the two little-group rotations $\tilde U_{\mathrm{Wig},1}\otimes\tilde U_{\mathrm{Wig},2}$, which are local unitaries, so the Schmidt coefficients, the concurrence and the entanglement entropy are **invariant**. With momentum superposition the reduced entropy is **frame-dependent**, and the Wigner angle's momentum dependence is the whole of the effect.

**What is used.** The qubit as the defining module is the corpus's; the $*$-unitarity failure of the Lorentz action on $S$ is *The Informational Sector in Electrodynamics: The Relativistic Qubit, the Non-Copy Reduction, and Frame Dependence*; the boost action and the Wigner angle are *The Informational Sector in Electrodynamics: The Relativistic Qubit, the Non-Copy Reduction, and Frame Dependence*; the entropy of a spin state is *Spin Entropy and the Lorentz Group in Biquaternionic Form*. The construction is the general slot's.

## The Relativistic Qubit

**The carrier.** An algebra isomorphic to $M_2(\mathbb{C})$ has exactly one simple left module, $S=\mathbb{C}^2$; the rank-one projectors on $S$ correspond exactly to the unit-weight idempotents of $\mathbb{B}_\Psi$. Module vectors are elements of $S$; states in the statistical sense are positive elements of $\mathbb{B}_\Psi$; the Born weight is one scalar part. **The qubit is the algebra's module, not an extra postulate.**

**The action is not unitary, and that is a fact with consequences.** The left action of $SL(2,\mathbb{C})$ on $S$ preserves the biquaternion norm and not the Hilbert-space norm of a spinor. So:

- the **state space** of the qubit is invariant only under $SU(2)$, the compact subgroup;
- the **pure states** — the rays of $S$ — are the **celestial sphere**, since the ratio of the two spinor components is a complex number and hence a point of the Riemann sphere;
- the **null-vector map** intertwines the spinor action with the four-vector action, which is why a ray of $S$ is a null direction and not merely a point of a sphere.

**Mixed states and the little group.** A mixed state is a positive element of $\mathbb{B}_\Psi$, a point of the Bloch ball. A boost does not map a Bloch ball to itself; it maps the ball at one four-velocity to the ball at another, and the stabiliser of the four-velocity is the **little group**, whose element is the **Wigner rotation**. So the relativistic content of the qubit is the statement: *the ball is attached to a four-velocity, and only the little group rotates it within itself*.

**Why this matters for the slot.** The Generic construction computes with two copies of one ball. Here the two balls are attached to two different four-velocities, and a change of frame moves both attachments. Everything in §*Frame Dependence* is the bookkeeping of that sentence.

## Why the Reduction Is Over a Non-Copy Factor

**The two factors.** The electron's carrier is the spinor module $S=\mathbb{C}^2$, with the spin index. The photon's carrier is the vector carrier modulo the gauge direction: of the four components of $\tilde A$, one is removed by the gauge condition and one by the constraint, leaving **two transverse polarisations**. The two spaces have the same dimension and they are not the same object.

**What that changes, and what it does not.** The joint state is an element of $\operatorname{End}(S\otimes P)$ with $P$ the polarisation space, and the count is the same as for two qubits — three parameters for the electron's ball, three for the photon's Poincaré sphere, nine correlations. What changes is the meaning of the three operations:

| operation | two electrons | electron and photon |
|---|---|---|
| reduction over the second factor | partial trace over a spin index | partial trace over a **helicity** index |
| the reduced state | a spin state | a spin state, obtained by averaging over polarisation |
| the invariance group of the second factor | $SU(2)$ | $U(1)$ (the polarisation phase) |
| what a boost does to the second factor | little-group rotation | little-group rotation **plus** the polarisation phase |

**The consequence for the reconstruction.** A two-qubit state is reconstructed from its marginals and its correlation matrix; here the same reconstruction holds, but the correlation matrix's nine entries mix a spin direction with a helicity direction, so **no entry of it is a spin-spin correlation**. That is the precise sense in which the joint object is not two copies of one thing, and it is why the general construction is cited rather than applied verbatim.

## Frame Dependence

**At sharp momenta, nothing happens.** A boost acts on a definite-momentum product state by $\tilde U_{\mathrm{Wig},1}\otimes\tilde U_{\mathrm{Wig},2}$, a tensor product of two unitaries. Local unitaries preserve the Schmidt coefficients, hence the concurrence, the tangle and the entanglement entropy, and the marginals are unchanged up to a rotation. **The spin entanglement of two sharp-momentum particles is Lorentz invariant**, and this is exact.

**With momentum superposition, the entropy moves.** When the momentum is uncertain, the boost's little-group rotation depends on the momentum through the Wigner angle, so the two factors are rotated by **momentum-dependent** unitaries and the rotation does not factor out of the state. The reduced state of the spin therefore changes with the frame, and the change is a **decoherence in the momentum superselection sector** rather than a change of the spin state alone.

**The one-qubit case, in closed form.** The entropy of a spin state is the binary entropy of the Bloch radius,

$$
S(\tilde{Ϛ}_\Psi)=h\!\left(\frac{1+|\vec s_\Psi|}{2}\right),
$$

and this is what makes the two regimes legible. The entropy is a function of the **radius** alone, and a boost rotates the Bloch vector without changing its length — so for a definite-momentum state the entropy is exactly invariant, whatever the direction. What a superposition of momenta adds is a **mixture of directions**: the reduced state averages the momentum-dependent Wigner rotations, the averaged Bloch vector is shorter than the original, and the entropy is larger. **The radius is what a boost preserves and what a momentum average reduces, and that is the whole mechanism of the frame dependence.** The two regimes are therefore not two behaviours of one state; they are the two cases of whether the momentum is sharp, and the boundary between them is the purity of the momentum factor.

## What This Instance Does Not Do

- **No construction is repeated.** The tensor product, the count, the three obstructions and the entropy chain are the general slot's.
- **No field-theoretic entanglement.** The reduction here is over a finite-dimensional polarisation index, not over a region of space; the type-III statement, where the reduced state does not exist as a density matrix, is not in this category.
- **No claim that entanglement is frame-dependent at sharp momentum.** It is not, and the invariance is the exact statement.
- **No claim that the QED vacuum's entanglement is computed here.** That is the slot's open work; what is written is the two-carrier kinematics on which it would rest.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

- The qubit is the defining module, and $SL(2,\mathbb{C})$ acts on it non-$*$-unitarily: only $SU(2)$ preserves the state space, and the pure states are the celestial sphere.
- A mixed state is a Bloch ball attached to a four-velocity, rotated within itself only by the little group, with the Wigner rotation as the element.
- The joint state here is electron $\otimes$ photon: two spaces of dimension two that are not copies, so the nine correlations mix spin with helicity and none is a spin-spin correlation.
- At sharp momenta the boost is a local unitary and the entanglement is invariant; with momentum superposition the reduced entropy is frame-dependent through the Wigner angle.
- The spin entropy is $h((1+|\vec s|)/2)$, a function of the Bloch radius, and the radius is what the boost preserves.

## Further Reading

- [The Informational Sector in Electrodynamics: The Relativistic Qubit, the Non-Copy Reduction, and Frame Dependence](the-informational-sector-in-electrodynamics-the-relativistic-qubit-the-non-copy-reduction-and-frame-dependence.html). The module, the non-unitary action, the celestial sphere and the little group.
- [The Informational Sector in Electrodynamics: The Relativistic Qubit, the Non-Copy Reduction, and Frame Dependence](the-informational-sector-in-electrodynamics-the-relativistic-qubit-the-non-copy-reduction-and-frame-dependence.html). The boost action and the Wigner angle.
- [Spin Entropy and the Lorentz Group in Biquaternionic Form](the-wigner-rotation-and-the-information-content-of-a-boost-in-biquaternionic-form.html). The entropy as a function of the Bloch radius.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The construction this category instantiates.
- [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html). The carrier whose gauge quotient is the polarisation space.
