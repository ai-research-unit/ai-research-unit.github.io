# __Reduced Biquaternion Decoherence and the Pointer States__

## Introduction

**Decoherence** is the suppression of the off-diagonal (non-classical) part of a state by the interaction with an environment. In the reduced biquaternion algebra the state is already diagonal in the idempotent basis, so decoherence acts as the selection of the **pointer** coordinates: the channels fix the idempotent basis and damp the "sector" coordinates. This article develops the decoherence in the reduced algebra.

**The results.**
1. **The pointer basis.** The idempotents $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$: the basis in which every state is diagonal; the pointer observables are the elements of the symmetric slice $A^{+}=\mathbb R\Pi_{++}\oplus\mathbb R\Pi_{--}$.
2. **The sector coordinates.** The "off-diagonal" part of an element is the material sector $A^{-}=iA^{+}$; the decoherence map $\delta$ sets the sector coordinates to zero: $\delta(q_+,q_-)$? — $\delta(Q_+,Q_-)=(\mathrm{Re}\,Q_+,\mathrm{Re}\,Q_-)$: the bar-to-self projection.
3. **The decoherence map.** $\delta(\breve Q)=\tfrac12(\breve Q+\bar{\breve Q})$: the projection onto the symmetric slice, an idempotent channel; $\delta^{2}=\delta$; $\delta$ is trace-preserving and positivity-preserving; it is the **complete dephasing** in the idempotent basis.
4. **The pointer states.** The states fixed by $\delta$: all the states of the segment (they are symmetric); the symmetric slice is the fixed algebra.
5. **The decoherence dynamics.** The channel $\Phi_t=\delta$ for all $t>0$: the decoherence is instantaneous in the reduced algebra (there is no coherent evolution: the algebra is commutative); the pointer states are stable.
6. **The classicality.** Every state is classical: the decoherence map fixes every state; the off-diagonal information is zero (the sector part of a state is zero).
7. **The environment.** The environment is modeled by the tensor register $A^{\otimes m}$; the channel $\operatorname{id}\otimes\operatorname{tr}_{E}$ (the partial trace) is the decoherence; the pointer states are the product states with the atomic idempotents.
8. **The entanglement-free decoherence.** In the reduced register there is no entanglement to destroy: the "decoherence" is the marginalization (the partial trace), and the loss of information is the loss of correlations.
9. **The timescale.** The decoherence time is $0$ (instantaneous) or the time of the marginalization channel; the classicality is structural, not dynamical.
10. **The interpretation.** The pointer basis is the idempotent basis; the classicality is a consequence of the commutativity; the "einselection" selects nothing because every state is already diagonal.

**The warning.** There is no superposition to decohere: the reduced algebra is commutative, and the coherences are absent from the start. The decoherence map $\delta$ is the identity on the states and the projection on the algebra.

**The boundaries.** The states: *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*; the sectors: *The Two Sectors and the Exchange on the Reduced Biquaternion Algebra*; the registers: *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*; the general theory: *Decoherence and the Pointer States*.

**Notation.** $\delta$ the dephasing map; $A^{+}$, $A^{-}$ the sectors; $\Pi_{\mathrm{id},\pm\pm}$ the pointer idempotents.

## The Dephasing Map

**Definition.** $\delta(\breve Q)=\tfrac12(\breve Q+\bar{\breve Q})$: the projection onto the symmetric slice.

**Theorem (the properties).** $\delta$ is $\mathbb R$-linear, idempotent, trace-preserving ($\tau(\delta\breve Q)=\tau(\breve Q)$), positivity-preserving ($\delta(C_+)\subset C_+$), and it fixes the symmetric slice pointwise.

*Proof.* The bar is an involution; the trace is bar-invariant; the coordinates of $\delta\breve Q$ are $\tfrac12(Q_++\overline{Q_+})=\operatorname{Re}Q_+\in[-|Q_+|,|Q_+|]$; for $q_\pm\ge0$ the real parts remain $\ge0$.

**Theorem (the fixed points).** $\delta\breve Q=\breve Q$ iff $\breve Q\in A^{+}$; the states of the segment are fixed; the material sector $A^{-}$ is annihilated.

*Proof.* $\delta$ is the projection with image $A^{+}$ and kernel $A^{-}$.

## The Pointer States and the Classicality

**Theorem (all states are pointer states).** Every state $\rho(p)$ is symmetric: $\delta\rho(p)=\rho(p)$; the decoherence map is the identity on the state segment.

*Proof.* The state is a real idempotent combination.

**Theorem (the einselection is trivial).** The stable states of the decoherence map are all the states; there is no preferred pointer basis besides the idempotent basis of the algebra; the pointer observable is the element $P=\Pi_{\mathrm{id},++}$ (the indicator).

*Proof.* The fixed algebra is the symmetric slice; its minimal idempotents are the two pointer states.

## The Environment and the Partial Trace

**Theorem (the environmental decoherence).** For the register $A\otimes A_E$ and the environment in a state $\rho_E$: the channel $\breve Q\mapsto\operatorname{tr}_E(\breve Q\otimes\rho_E)$ is a channel; in the reduced algebra it is the identity on the diagonal and the dephasing on the sector part? — $\operatorname{tr}_E$ is the marginal sum; on the atomic coordinates it is the marginal.

*Proof.* The partial trace of *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*.

**Theorem (no entanglement loss).** The environmental decoherence destroys no entanglement, since there is none: the register is separable; the "decoherence" is the loss of correlations of a classical distribution.

*Proof.* Every state is separable.

## Summary

| object | reduced |
|---|---|
| dephasing map | $\delta(\breve Q)=\frac12(\breve Q+\bar{\breve Q})$ |
| fixed algebra | $A^{+}=\mathbb R\Pi_{++}\oplus\mathbb R\Pi_{--}$ |
| pointer states | all the states of the segment |
| kernel | the material sector $A^{-}$ |
| decoherence time | $0$ (structural) |
| environment | the partial trace; no entanglement loss |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\delta$ | the dephasing map | this article |
| $A^{+},A^{-}$ | the sectors | *The Two Sectors and the Exchange on the Reduced Biquaternion Algebra* |

## Further Reading

- [The Two Sectors and the Exchange on the Reduced Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-reduced-biquaternion-algebra.html), for the sectors.
- [Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy](informational-theory-on-reduced-biquaternions-states-entropy-and-relative-entropy.html), for the states.
- [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html).
