# __Reduced Biquaternion Information Protocols: No-Cloning, Teleportation and Error Correction__

## Introduction

This article develops the three basic **information protocols** for the reduced biquaternion register: cloning, teleportation and error correction. The register is the tensor product of the two-level factors (*Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*), the states are the distributions on the atomic basis, the channels are the stochastic matrices.

**The results.**
1. **The no-cloning question.** In the matrix case the no-cloning theorem forbids the copying of an unknown state; in the reduced register the **classical copy** exists: the atom copy $\delta_\sigma\mapsto\delta_\sigma\otimes\delta_\sigma$, extended linearly to the mixtures as $\rho\mapsto\sum_\sigma p_\sigma\delta_\sigma\otimes\delta_\sigma$ (the copy of the *distribution's* atoms), is a channel; the product $\rho\otimes\rho$ is not linear in $\rho$, so the statistical state cannot be duplicated.
2. **The cloning of the atomic states.** The cloning channel $C(\rho)=\sum_\sigma p_\sigma\delta_\sigma\otimes\delta_\sigma$ maps the state to the perfectly correlated copy state; $C$ is a channel, positive and trace-preserving; the correlation $\langle\sigma_z\otimes\sigma_z\rangle=1$.
3. **The no-cloning fails.** The map $\rho\mapsto\rho\otimes\rho$ is not a channel (it is quadratic); the *cloning of the unknown state* means the latter; the reduced register admits the atom-copying but not the duplication of the statistical state: the copying is possible only in the atomic basis (the classical cloning).
4. **The teleportation.** With the shared copy state $\Phi^{+}=\tfrac12(\delta_{00}+\delta_{11})$ and the idempotent measurement ($\sigma_z$ on the source pair), the outcome $(\sigma_z,\sigma_z)$ is obtained; the correction is the $F$ (flip) or the identity; the teleported state is the marginal, which equals the original state: **teleportation works**.
5. **The teleportation of the classical bit.** The cost: 1 shared copy state (1 bit of mutual information) + 1 measurement (2 outcomes) + the classical message (1 bit) to send 1 bit of state: the teleportation conveys the $z$-statistics and no more; there is no advantage over the classical message.
6. **The no-cloning and teleportation relationship.** The reduced (classical) teleportation does not violate the no-cloning: the classical "cloning" is possible, the teleportation is the classical private-channel protocol.
7. **The error correction.** The three-bit repetition code: the logical states $0_L=000$, $1_L=111$; the majority measurement; the code corrects one bit-flip ($d=3$, $t=1$); the rate $1/3$; the bit-flip channel $X$ is a permutation.
8. **The error correction in the reduced register.** The code is a subspace of the register $\{0,1\}^{3}$; the encoding is a channel; the correction is the majority channel; the transmissivity of the channel is the majority of the errors: the code corrects one error.
9. **The no-error-correction-cloning duality.** The classical (reduced) error correction and the classical cloning are compatible: the quantum no-cloning/no-broadcast tension does not arise.
10. **The interpretation.** The reduced register is classical: copying (of the atoms) is possible, teleportation reduces to the classical correlation, error correction is the classical repetition code.

**The warning.** The "cloning" in the reduced register is the copying of the atomic idempotent labels; the statistical state cannot be duplicated (the map $\rho\otimes\rho$ is not linear), so the no-cloning theorem has the reduced analogue: the **statistical** cloning is impossible, the atomic copying is possible.

**The boundaries.** The channels: *Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy*; the registers: *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*; the general theory: *Information Protocols: No-Cloning, Teleportation and Error Correction*.

**Notation.** $C$ the copy channel; $\Phi^{+}$ the copy state; $X$ the flip; $L$ the logical code state; $d$ the distance.

## The Cloning

**Definition (the atom copy).** $C(\rho(p))=p\,\delta_{11}+(1-p)\,\delta_{00}$ on the two-factor register: the distribution copied to the correlated pair.

**Theorem (the copy is a channel).** $C$ is a stochastic map, positive and trace-preserving; its image is the diagonal of the two-factor cube; the copy probability is exact: for every atomic state $\delta_\sigma$, $C(\delta_\sigma)=\delta_{\sigma\sigma}$.

*Proof.* The stochastic matrix of $C$ maps $p$ to $(p,0,0,1-p)$; the sum $1$.

**Theorem (the statistical cloning is impossible).** The map $\rho\mapsto\rho\otimes\rho$ is not affine in $\rho$: it is the quadratic map $p\mapsto(p^2,p(1-p),\dots)$; it is not a channel.

*Proof.* The product of the distributions; the nonlinearity.

**Corollary (the reduced no-cloning).** No channel $\Phi$ satisfies $\Phi(\rho)=\rho\otimes\rho$ for all $\rho$; the no-cloning theorem holds in the reduced register in the sense of the statistical state.

*Proof.* The previous theorem.

## Teleportation

**Theorem (teleportation works in the reduced register).** For the copy state $\Phi^{+}$ on the pair (2,3) and an unknown state $\rho(p)$ on the factor 1: the idempotent measurement of $\sigma_z$ on the pair (1,2) yields two equal outcomes; the classical message of 1 bit and the controlled flip recover $\rho(p)$ on the factor 3.

*Proof.* The measurement collapses the pair to the same label; the correction $F$ if the outcome is $1$ copies the label to the third factor.

**Theorem (the correlation cost).** The teleportation uses 1 bit of pre-shared correlation (the copy state) + 1 bit of the classical message; the recovered state is exact.

*Proof.* The copy state's entropy $1$ bit; the message.

**Theorem (no advantage).** The classical message of 1 bit already conveys the state's label; the teleportation's shared correlation is the resource, not the message; the reduced teleportation is the one-time-pad-like protocol.

*Proof.* The state is a distribution over two labels; the label is the message.

## Error Correction

**Theorem (the three-bit code).** The code $\mathcal C=\{000,111\}\subset\{0,1\}^{3}$ has distance $3$ and corrects $1$ bit-flip; the majority channel corrects the error; the rate $1/3$.

*Proof.* The distance $3$; the majority of three labels recovers the transmitted one under one error.

**Theorem (the encoding and the decoding).** The encoding $0\mapsto000$, $1\mapsto111$ is a channel (an isometry on the atoms); the decoding is the majority channel; the composition is the identity up to one error.

*Proof.* The stochastic maps.

**Theorem (compatibility).** The classically cloned state is error-correctible; the copying and the correction coexist; the reduced register admits both the broadcast (of the labels) and the error correction (the repetition code).

*Proof.* The previous theorems.

## Summary

| object | reduced |
|---|---|
| atom copy | $C(\rho)=p\delta_{11}+(1-p)\delta_{00}$: a channel |
| statistical cloning | $\rho\otimes\rho$: quadratic, not a channel; no-cloning |
| teleportation | works; 1 shared bit + 1 message + flip control |
| three-bit code | $000,111$; $d=3$, $t=1$, rate $1/3$ |
| compatibility | cloning and correction coexist |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $C$ | the atom copy channel | this article |
| $\Phi^{+}$ | the copy state $\frac12(\delta_{00}+\delta_{11})$ | this article |
| $X$ | the flip | this article |

## Further Reading

- [Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](reduced-biquaternion-channels-kraus-operators-choi-rank-and-the-reversible-irreversible-dichotomy.html), for the channels.
- [Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement](reduced-biquaternion-registers-tensor-products-partial-trace-and-the-absence-of-entanglement.html), for the register.
- [Information Protocols: No-Cloning, Teleportation and Error Correction](information-protocols-no-cloning-teleportation-and-error-correction.html), for the general theory.
