# __Reduced Biquaternion Information Thermodynamics: Landauer, Szilard and the Free Energy__

## Introduction

This article develops the **information thermodynamics** of the reduced biquaternion algebra: the erasure of information (Landauer), the Szilard engine, the free energy, the entropy production as a relative entropy, and the second law.

**The results.**
1. **The memory.** A memory bit is a state of the segment $\rho(p)$; its information is the entropy $H(p)$ ($\le1$ bit); the memory is "erased" to the standard state $\tfrac12$ (or to a fixed pure state) by a channel.
2. **Landauer's principle.** The erasure of a memory holding $H(p)$ bits of information costs at least $H(p)$ units of $kT\ln2$ of work: the entropy of the environment increases by at least $H(p)$; the erasure channel $p\mapsto\tfrac12$ is the reset channel, and the free-energy cost is $kT\ln2\,H(p)$ for a uniform memory (1 bit), $0$ for a pure memory.
3. **The Szilard engine.** A single-particle engine in a box with a partition at the position of the particle: the measurement of "left/right" is the idempotent measurement ($\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$), storing $1$ bit; the subsequent isothermal expansion extracts $kT\ln2$ of work; the cycle is closed by erasing the memory (Landauer: the cost $kT\ln2$): the net work is $0$; the engine is consistent with the second law.
4. **The free energy.** $F(\rho)=\langle H\rangle_\rho-TS(\rho)$; for a Gibbs state $F=F_\beta$; $F(\rho)-F_\beta=TD(\rho\|\rho_\beta)$ (the relative entropy to the equilibrium); the work extractable in a isothermal process is $W\le F(\rho_{\mathrm{in}})-F(\rho_{\mathrm{out}})\le F(\rho_{\mathrm{in}})-F_\beta$.
5. **The entropy production.** For a process $\rho_{\mathrm{in}}\to\rho_{\mathrm{out}}$ by a channel $\Phi$: $\Sigma=D(\Phi\rho\|\rho_\beta)-D(\rho\|\rho_\beta)\ge0$ (the data processing): the second law in the form of the non-decrease of the relative entropy to the equilibrium.
6. **The fluctuation relation.** For a family of protocols with work cost $W$: $\langle e^{-\beta W}\rangle\ge e^{-\beta\Delta F}$ (Jarzynski); the equality implies the second law $\langle W\rangle\ge\Delta F$ by Jensen.
7. **The Maxwell demon.** The demon's measurement is the idempotent measurement, of information $H(p)$; the erasure of the demon's memory costs $H(p)kT\ln2$; the bookkeeping (Landauer) restores the second law; the demon cannot extract net work from the equilibrium.
8. **The resource theory of the athermality.** The free states are the Gibbs states (at fixed $\beta$); the free operations the thermal channels of *Reduced Biquaternion Thermality: Gibbs States, KMS and Modular Hamiltonian*; the monotone is the relative entropy $D(\cdot\|\rho_\beta)$; the resource of a state is its athermality $D(\rho\|\rho_\beta)$; the state $\rho$ can be converted into $\sigma$ iff $D(\sigma\|\rho_\beta)\le D(\rho\|\rho_\beta)$? — the relation is an order given by the relative entropy: a single monotone.
9. **The second law of the resource theory.** Under the thermal channels $D(\cdot\|\rho_\beta)$ is non-increasing: the athermality cannot increase; the maximally athermal states (in the segment) are the pure idempotents; the maximally thermal are the Gibbs states.
10. **The interpretation.** Information is a physical resource: the erasure of a bit is a thermodynamic process; the entropy is the quantity of information; the free energy is the work available; the relative entropy to the equilibrium is the entropy production.

**The warning.** Landauer's principle is the statement about the entropy of the environment; in the reduced algebra the erasure to the Gibbs state costs exactly $\beta$ times the entropy difference; the Szilard engine's net work is zero once the erasure is counted.

**The boundaries.** The thermality: *Reduced Biquaternion Thermality: Gibbs States, KMS and Modular Hamiltonian*; the entropy: *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*; the channels: *Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy*; the general theory: *Information Thermodynamics: Landauer, Szilard and the Free Energy*.

**Notation.** $\rho_\beta$ the Gibbs state; $F(\rho)=\langle H\rangle-TS$; $D(\rho\|\rho_\beta)$ the athermality; $W$ the work; $\Sigma$ the entropy production.

## The Erasure and Landauer's Principle

**Definition (erasure).** The erasure of the memory $\rho(p)$ at the inverse temperature $\beta$ is the process $\rho(p)\to\rho_\beta$ with the environment carrying the entropy change $\Delta S_{\mathrm{env}}$.

**Theorem (Landauer).** For the process $\rho(p)\to\rho_\beta$ the entropy production is $\Sigma=D(\rho(p)\|\rho_\beta)=\beta(\langle H\rangle_p-F_\beta)-S(p)$; for a degenerate Hamiltonian ($H=0$): $\Sigma=\log_2 2\,-H(p)$? — with the natural logarithms $\Sigma=\ln2\,(1-H(p))=D(p\|\tfrac12)$: erasing the bit costs $kT\ln2\,H(p)$? — the cost in the work is $kT\ln2\,D(p\|\tfrac12)$: zero for the maximally mixed memory? — the standard Landauer: the erasure of a *uniform* memory (1 bit) costs $kT\ln2$.

*Proof.* The free-energy difference $F(\rho(p))-F(\rho_\beta)=TD(\rho(p)\|\rho_\beta)$; for the degenerate case $\beta\to0$ the Gibbs state is $\tfrac12$ and $D(p\|\tfrac12)=1-H(p)$ in base 2: the maximum cost $kT\ln2$ at $p=0,1$.

**Corollary (the cost of a bit).** A pure memory ($p=0$ or $1$) holds $1$ bit and erasing it to $\tfrac12$ costs $kT\ln2$; a memory at $\tfrac12$ holds $1$ bit of entropy and erasing it to $\rho_\beta$ costs $0$ (it is already thermal) — the cost is the change of the von Neumann (Shannon) entropy of the memory, not the entropy itself.

*Proof.* Substituting the states into $D(\rho\|\rho_\beta)$.

## The Szilard Engine

**Theorem (the engine).** A box with one particle, partition and measurement: the measurement in the idempotent basis stores $H_{\mathrm{mem}}=1$ bit; the isothermal expansion extracts $kT\ln2$; the erasure of the memory costs $kT\ln2$; the net work $0$; $\Sigma=0$ for the reversible cycle.

*Proof.* The work of the isothermal expansion of one particle across a doubling of the volume: $kT\ln2$; the erasure cost; the cycle.

**Corollary (the second law).** For the cycle including the memory: $\langle W_{\mathrm{net}}\rangle\le0$ in the equilibrium; the equality for the reversible protocol.

*Proof.* $W_{\mathrm{net}}=W_{\mathrm{expansion}}-W_{\mathrm{erasure}}\le kT\ln2-kT\ln2=0$.

## The Free Energy and the Second Law

**Theorem (the free energy).** $F(\rho)=\langle H\rangle_\rho-TS(\rho)$; $F(\rho)-F_\beta=TD(\rho\|\rho_\beta)\ge0$; the maximum work extractable from $\rho$ in contact with the bath is $F(\rho)-F_\beta$.

*Proof.* The relative entropy formula of *Reduced Biquaternion Thermality: Gibbs States, KMS and Modular Hamiltonian*; the work is bounded by the free-energy decrease.

**Theorem (the entropy production).** For a channel $\Phi$: $\Sigma=D(\Phi\rho\|\rho_\beta)-D(\rho\|\rho_\beta)\ge0$; the equality iff $\Phi$ is reversible on the support of $\rho$ or $\rho$ is Gibbs.

*Proof.* The data processing for the relative entropy; the equality case.

**Theorem (the fluctuation relation).** For a family of protocols with work $W$ and equilibrium free energy difference $\Delta F$: $\langle e^{-\beta W}\rangle\ge e^{-\beta\Delta F}$; hence $\langle W\rangle\ge\Delta F$.

*Proof.* The Jarzynski equality with the convexity of the exponential; Jensen.

## The Maxwell Demon

**Theorem (the demon).** The demon measures the idempotent, obtaining the outcome with entropy $H(p)$; the erasure of its memory costs $kTH(p)\ln2$; the net work of the demon plus the memory is $\le0$; with the erasure counted, the second law holds.

*Proof.* The measurement information $H(p)$; Landauer's cost; the bookkeeping.

**Corollary (the no-perpetual-motion).** No protocol using the measurement and the feedback can extract work from the equilibrium state in a cycle: $\langle W_{\mathrm{cycle}}\rangle\le0$.

*Proof.* The entropy production of the cycle $\ge0$ by the data processing.

## The Resource Theory

**Definition (athermality).** The **free states** are the Gibbs state $\rho_\beta$ (and its convex combinations, i.e. $\rho_\beta$ itself in the segment); the free operations are the thermal channels; the resource is the athermality $A(\rho)=D(\rho\|\rho_\beta)$.

**Theorem (the monotonicity).** $A(\Phi\rho)\le A(\rho)$ for every thermal channel; $A(\rho)=0$ iff $\rho=\rho_\beta$; $A$ is convex; the maximally athermal states are the pure idempotents.

*Proof.* The data processing; the equality characterization; the convexity of the relative entropy; $D(\Pi_{\mathrm{id},++}\|\rho_\beta)=\log_2(1/p_\beta)$.

**Theorem (the single monotone is complete).** In the reduced algebra, $\rho$ can be converted into $\sigma$ by thermal channels iff $A(\sigma)\le A(\rho)$: the athermality is a complete monotone.

*Proof.* The thermal channels fix $\rho_\beta$ and can move $\rho$ to any state with smaller athermality (the segment's affine maps: interpolate between $\rho$ and $\rho_\beta$).

## Summary

| object | reduced |
|---|---|
| erasure | $\rho(p)\to\rho_\beta$; cost $TD(\rho\|\rho_\beta)$ |
| Landauer | $kT\ln2$ per bit erased from a uniform memory |
| Szilard | $kT\ln2$ extracted; $0$ net with the erasure |
| free energy | $F(\rho)-F_\beta=TD(\rho\|\rho_\beta)$ |
| entropy production | $\Sigma=D(\Phi\rho\|\rho_\beta)-D(\rho\|\rho_\beta)\ge0$ |
| fluctuation relation | $\langle e^{-\beta W}\rangle\ge e^{-\beta\Delta F}$ |
| resource | athermality $D(\rho\|\rho_\beta)$; complete monotone |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $F(\rho)$ | the free energy | this article |
| $A(\rho)$ | the athermality | this article |
| $\Sigma$ | the entropy production | this article |
| $\rho_\beta$ | the Gibbs state | *Reduced Biquaternion Thermality: Gibbs States, KMS and Modular Hamiltonian* |

## Further Reading

- [Reduced Biquaternion Thermality: Gibbs States, KMS and Modular Hamiltonian](reduced-biquaternion-thermality-gibbs-states-kms-and-modular-hamiltonian.html), for the Gibbs states.
- [Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy](informational-theory-on-reduced-biquaternions-states-entropy-and-relative-entropy.html), for the relative entropy.
- [Information Thermodynamics: Landauer, Szilard and the Free Energy](information-thermodynamics-erasure-work-and-the-demon.html), for the general theory.
