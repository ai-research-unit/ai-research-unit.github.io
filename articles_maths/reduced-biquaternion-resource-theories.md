# __Reduced Biquaternion Resource Theories__

## Introduction

A **resource theory** on the reduced biquaternion algebra is specified by a set of **free states** and a set of **free operations**; the resource is measured by monotones non-increasing under the free operations. This article develops the resource theory of the two-level reduced algebra: the athermality, the purity, the reversibility, and the general structure of the monotones.

**The results.**
1. **The general schema.** A resource theory is a pair (free states, free operations); a monotone is a function $M:\Delta\to\mathbb R$ with $M(\Phi\rho)\le M(\rho)$ for the free $\Phi$; a free state has $M=0$ for all monotones; the resource of $\rho$ is its distance to the free set.
2. **The athermality (the thermodynamic resource).** Free states: the Gibbs state $\rho_\beta$; free operations: the thermal channels; the monotone: $A(\rho)=D(\rho\|\rho_\beta)$; complete: $\rho\to\sigma$ iff $A(\sigma)\le A(\rho)$ (*Reduced Biquaternion Information Thermodynamics: Landauer, Szilard and the Free Energy*).
3. **The purity (the information resource).** Free states: the uniform state $\tfrac12$; free operations: the doubly stochastic channels (the unital ones); the monotone: the negative entropy $-H(p)$; the pure states are the maximally resourceful ($-H=0$); the unital channels cannot increase $-H$? — the unital channels increase the entropy, hence $-H$ decreases: the negative entropy is a monotone.
4. **The reversibility.** The resource theory of the purity on the segment is reversible: $\rho\to\sigma$ iff $-H(\sigma)\le-H(\rho)$? — the unital channels can spread any state to any state with larger entropy; the order is the order of the entropy: total order on the segment, so the purity is a complete monotone.
5. **The coherence (the sector resource).** Free states: the symmetric slice $A^{+}$; free operations: the star-invariant operations; the monotone: the "sector weight" $\tfrac12|q_+ - q_-|$ (the asymmetry of the state): it vanishes iff $p=\tfrac12$? — in the segment the star exchanges $p\leftrightarrow1-p$, so the star-invariant states are the fixed point $u=\tfrac12$; the asymmetry $|p-\tfrac12|$ is a monotone.
6. **The entanglement (the register resource).** On the register the free operations are the local channels; the monotone: the entanglement vanishes identically (all states are separable); the resource theory is trivial: no resource.
7. **The asymmetry (the reference frame resource).** The star as a "reference frame": free states star-invariant (the uniform state $u$); free operations the star-covariant channels; the monotone $|p-\tfrac12|$; the resource is the breaking of the star symmetry.
8. **The conversion order.** The athermality orders the states by the distance to $\rho_\beta$; the purity by the entropy; the asymmetry by $|p-\tfrac12|$; the three orders differ unless the states coincide; each is complete for its own resource theory.
9. **The joint constraints.** The three monotones $(A,-H,|p-\tfrac12|)$ satisfy the relation $A(\rho)=?$ — for the degenerate Hamiltonian ($\beta\to0$) the Gibbs state is $u$ and $A=D(p\|u)=1-H(p)$ (base $2$): the athermality and the purity are the same monotone; in general they differ by the Hamiltonian term.
10. **The interpretation.** The resource theories of the reduced algebra are the resource theories of a classical bit: the thermodynamic resource (distance to the equilibrium), the information resource (distance to the uniform), the asymmetry resource (distance to the symmetric state).

**The warning.** On the segment all the resource theories are classical, single-bit, and complete with a single monotone: there is no analogue of the quantum resource theories where the monotones fail to be complete.

**The boundaries.** The athermality: *Reduced Biquaternion Information Thermodynamics: Landauer, Szilard and the Free Energy*; the entropy: *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*; the sectors: *The Two Sectors and the Exchange on the Reduced Biquaternion Algebra*; the general theory: *Resource Theories: Entanglement, Asymmetry and Thermodynamics*.

**Notation.** $\rho_\beta$ the Gibbs state; $u=\tfrac12$; $A(\rho)=D(\rho\|\rho_\beta)$; $|p-\tfrac12|$ the asymmetry; $H$ the entropy.

## The General Schema

**Definition.** A resource theory is a pair $(\mathcal F,\mathcal O)$ with $\mathcal F\subset\Delta$ the free states and $\mathcal O$ the free operations; a monotone is $M$ with $M(\Phi\rho)\le M(\rho)$ for $\Phi\in\mathcal O$; $M$ is complete if $M(\sigma)\le M(\rho)$ implies $\rho\to\sigma$ by the free operations.

**Theorem (the distance is a monotone).** For the free set a single point $\rho_*$ and the free operations the channels fixing $\rho_*$: $D(\rho\|\rho_*)$ is a monotone, vanishes iff $\rho=\rho_*$, and is complete.

*Proof.* The data processing; the equality case; the interpolation on the segment.

## The Three Resource Theories

**Theorem (athermality).** Free states $\{\rho_\beta\}$; free operations the thermal channels; $A=D(\rho\|\rho_\beta)$ complete.

*Proof.* The previous theorem with $\rho_*=\rho_\beta$.

**Theorem (purity).** Free states $\{u\}$; free operations the doubly stochastic channels; $M=-H$ (or equivalently $D(p\|u)=1-H(p)$) is a monotone and complete: the states are totally ordered by the entropy.

*Proof.* The doubly stochastic channels map $p\mapsto$ toward $u$; the entropy increases; the interpolation is available.

**Theorem (asymmetry).** Free states $\{u\}$; free operations the star-invariant channels; the monotone $|p-\tfrac12|$ is complete.

*Proof.* The star acts as $p\mapsto1-p$; the invariant channels fix the midpoint; the distance to the midpoint decreases.

## The Trivial and the Register Cases

**Theorem (the entanglement resource is trivial).** On the register the local channels cannot create entanglement; since every state is separable (the whole state set is separable), the entanglement vanishes identically: $E(\rho)=0$ for all $\rho$.

*Proof.* *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*.

**Theorem (the relations).** For $H=0$ and $\beta\to0$: $A=D(p\|u)=1-H(p)$: the athermality and the purity coincide; in general $A(\rho)=\beta(\langle H\rangle_\rho-F_\beta)-H(\rho)$, the sum of the energy term and the purity.

*Proof.* The relative entropy formula.

## Summary

| resource theory | free state | monotone | complete |
|---|---|---|---|
| athermality | $\rho_\beta$ | $D(\rho\|\rho_\beta)$ | yes |
| purity | $u$ | $1-H(p)$ | yes |
| asymmetry | $u$ | $|p-\frac12|$ | yes |
| entanglement | — | $0$ | trivial |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $A(\rho)$ | athermality | this article |
| $u=\frac12$ | uniform state | *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy* |

## Further Reading

- [Reduced Biquaternion Information Thermodynamics: Landauer, Szilard and the Free Energy](reduced-biquaternion-information-thermodynamics-landauer-szilard-and-the-free-energy.html), for the athermality.
- [The Two Sectors and the Exchange on the Reduced Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-reduced-biquaternion-algebra.html), for the sectors.
- [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html).
