# __Information Protocols: No-Cloning, Teleportation and Error Correction__

## Introduction

Throughout, $A$ is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with the canonical positive trace $\tau$; for the no-cloning and teleportation statements $A$ contains a block $M_n(\mathbb C)$ with $n\ge2$. This article states the algebraic protocols of the finite-dimensional theory: the no-cloning and no-deleting obstructions, teleportation and superdense coding, and the Knill–Laflamme condition for error correction. The channels are [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html), the registers are [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html), and the biquaternion instance is [Biquaternion Information Protocols: No-Cloning, Teleportation and Error Correction](biquaternion-information-protocols-no-cloning-teleportation-and-error-correction.html). The general-dimension theorem articles (Schmidt decomposition, MUB/Kochen–Specker, no-cloning/no-deleting, Bell operator bounds) are physics-owned and are cited only.

## No-Cloning

**Theorem (no-cloning).** Let $A$ contain a matrix block $M_n(\mathbb C)$ with $n\ge2$, let $B$ be a finite-dimensional $\mathrm{C}^{*}$-algebra and let $\sigma$ be a fixed state of $B$. There is no channel
$$
\mathcal E:A\otimes B\to A\otimes A
$$
such that $\mathcal E(\rho\otimes\sigma)=\rho\otimes\rho$ for every state $\rho$ of $A$.

*Proof.* Restrict to a pure state $\rho$ of the block. The map $\Phi(\rho)=\mathcal E(\rho\otimes\sigma)$ is completely positive and trace preserving and sends every pure state to the pure state $\rho\otimes\rho$. A completely positive map sending every pure state to a pure state has Kraus rank one (Choi's theorem: the purity condition forces $K_\alpha^{*}K_\beta=0$ for $\alpha\ne\beta$), hence $\Phi(\rho)=V\rho V^{*}$ for an isometry $V$. The cloning condition forces $Vv=e^{i\theta_{\mathrm{pha}}}v\otimes v$ for every unit vector representative $v$. For an orthonormal pair $v_0,v_1$ and $v_+=(v_0+v_1)/\sqrt2$, linearity gives
$$
Vv_+=\frac{v_0\otimes v_0+v_1\otimes v_1}{\sqrt2},
\qquad\text{while}\qquad
v_+\otimes v_+=\frac{v_0\otimes v_0+v_0\otimes v_1+v_1\otimes v_0+v_1\otimes v_1}{2};
$$
the two differ, a contradiction.

**Theorem (no-deleting).** Under the same hypotheses there is no channel $\mathcal E:A\otimes A\to A\otimes B$ with $\mathcal E(\rho\otimes\rho)=\rho\otimes\sigma$ for all states $\rho$.

*Proof.* The same argument with the map $\rho\mapsto\rho\otimes\rho$ read backwards; linearity on superpositions again gives a contradiction.

**Remark.** Both statements are algebraic consequences of linearity and complete positivity on the matrix block. The general-dimension versions are in the physics-owned [No-Cloning, No-Deleting and Quantum Teleportation](../articles_physics/no-cloning-no-deleting-and-quantum-teleportation.html), cited only.

## Teleportation and Superdense Coding

Let $A=M_d(\mathbb C)$ with $d\ge2$, let $H=\mathbb C^{d}$ and let $v_1,\dots,v_d$ be the standard basis vectors of $H$. Put
$$
w=\frac{1}{\sqrt d}\sum_{i=1}^{d}v_i\otimes v_i\in H\otimes H,
$$
so that the rank-one Hermitian idempotent $ww^{*}$ is the maximally entangled pure state.
Choose an orthonormal basis $\{U_k\}_{k=1}^{d^{2}}$ of $M_d(\mathbb C)$ with respect to the Hilbert–Schmidt inner product, $\operatorname{tr}(U_l^{*}U_k)=d\,\delta_{lk}$; for instance the $d^{2}$ Weyl operators. The vectors
$$
w_k=(1\otimes U_k)w
$$
form an orthonormal basis of $H\otimes H$.

**Theorem (teleportation).** The following protocol realises the identity channel on all states of $A$: prepare the maximally entangled pair in the state $ww^{*}$ on a pair of copies $A'\otimes B$, perform on the unknown system $A$ together with $A'$ the sharp measurement with idempotents $\{w_kw_k^{*}\}$, and, conditional on outcome $k$, apply the unitary conjugation $U_k$ on $B$.

*Proof.* For the outcome $k$, the unnormalised post-measurement state on $B$ is
$$
\sigma_k=\operatorname{tr}_{A'A}\Bigl((w_kw_k^{*}\otimes1_B)(\rho_A\otimes ww^{*})\Bigr)
=\frac{1}{d^{2}}\,U_k^{*}\rho U_k .
$$
Its trace is $1/d^{2}$, so every outcome has probability $1/d^{2}$. The correction $U_k\sigma_kU_k^{*}=\rho/d^{2}$ is the same for every $k$, and summing over the $d^{2}$ outcomes gives $\rho$.

**Proposition (superdense coding).** A maximally entangled pair on two copies of $A=M_d(\mathbb C)$ carries $2\log d$ bits: applying one of the $d^{2}$ unitaries $U_k$ to one half and sending that half to the receiver allows the receiver to identify $k$ by the sharp measurement with idempotents $\{w_kw_k^{*}\}$.

*Proof.* The vectors $(U_k\otimes1)w$ are mutually orthogonal by the orthonormality of the $U_k$, so the measurement distinguishes all $d^{2}$ messages with probability one.

**Remark.** For $A=\mathbb B\cong M_2(\mathbb C)$ one has $d^{2}=4$, the four Bell idempotents, and the explicit biquaternion protocol is in [Biquaternion Information Protocols: No-Cloning, Teleportation and Error Correction](biquaternion-information-protocols-no-cloning-teleportation-and-error-correction.html).

## Error Correction

**Definition.** Let $\mathcal E:A\to A$ be a channel with Kraus operators $\{K_\alpha\}$, and let $P$ be a projection of $A=M_n(\mathbb C)$. The channel is **correctable on the code $P$** if there is a recovery channel $\mathcal R:A\to A$ such that
$$
\mathcal R\bigl(\mathcal E(\rho)\bigr)=\rho
$$
for every state $\rho$ supported on $P$ (that is $P\rho P=\rho$).

**Theorem (Knill–Laflamme).** The channel $\mathcal E$ is correctable on $P$ if and only if there are scalars $c_{\alpha\beta}$ with
$$
P K_\alpha^{*}K_\beta P=c_{\alpha\beta}P
$$
for all Kraus operators $K_\alpha,K_\beta$.

*Proof.* If the condition holds, the operators $K_\alpha P$ are mutually orthogonal up to the scalar matrix $c$; a recovery channel built from the partial isometries mapping the ranges of $K_\alpha P$ back to the range of $P$ inverts the channel on states supported on $P$. Conversely, the existence of a recovery channel forces the pairwise products on the code to be scalar multiples of $P$, by composing the Kraus forms of $\mathcal E$ and $\mathcal R$ and using that the composition is the identity on the code.

**Remark.** The condition is the algebraic statement of quantum error correction; the worked three-factor code in the biquaternion series is in [Biquaternion Information Protocols: No-Cloning, Teleportation and Error Correction](biquaternion-information-protocols-no-cloning-teleportation-and-error-correction.html).

## Summary

No channel can clone or delete all pure states of a block $M_n(\mathbb C)$ with $n\ge2$; the obstruction is linearity and complete positivity. A maximally entangled pair on two copies of $A=M_d(\mathbb C)$, measured in the orthonormal basis of the $d^{2}$ vectors $w_k$ with idempotents $w_kw_k^{*}$, teleports an unknown state with unit fidelity and carries $2\log d$ bits. A channel with Kraus operators $K_\alpha$ is correctable on a code projection $P$ exactly when $PK_\alpha^{*}K_\beta P=c_{\alpha\beta}P$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $w$, $ww^{*}$ | unit vector representative, maximally entangled pure state |
| $\{U_k\}$ | Hilbert–Schmidt orthonormal basis of $M_d(\mathbb C)$ |
| $w_k$, $w_kw_k^{*}$ | Bell-like basis vectors and their idempotents |
| $P$ | code projection |
| $K_\alpha$ | Kraus operators |
| $c_{\alpha\beta}$ | Knill–Laflamme scalar matrix |

## Further Reading

- [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html). The channels and Kraus forms.
- [No-Cloning, No-Deleting and Quantum Teleportation](../articles_physics/no-cloning-no-deleting-and-quantum-teleportation.html). The general-dimension theorem article, physics-owned and cited only.
- [Biquaternion Information Protocols: No-Cloning, Teleportation and Error Correction](biquaternion-information-protocols-no-cloning-teleportation-and-error-correction.html). The instance.
