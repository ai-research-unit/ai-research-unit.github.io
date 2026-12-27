# __Biquaternion Information Protocols: No-Cloning, Teleportation and Error Correction__

## Introduction

This article treats four protocols in the biquaternion register: the no-cloning theorem, teleportation, superdense coding and the three-factor bit-flip code. They use only the objects fixed in the preceding articles: states in $\mathbb B_\Psi$ (the Hermitian slice, also named the informational sector), channels in Kraus form, projective and POVM measurements, the four Bell idempotents of $\mathbb B\otimes_{\mathbb C}\mathbb B$, and the partial trace.

All registers are complex tensor powers $\mathbb B^{\otimes_{\mathbb C}n}\cong M_{2^n}(\mathbb C)$. States are elements of the Hermitian slice of the register algebra, not vectors in an auxiliary module. The module $S=\mathbb C^2$ appears only through a basis $(f_0,f_1)$ and coefficient matrices; its vectors are auxiliary amplitude representatives, and the state itself is the rank-one Hermitian idempotent $vv^*/(v^*v)$ in the algebra, unchanged by a central phase. The two computational idempotents are written $\widetilde\Pi_{\mathrm{id},--},\widetilde\Pi_{\mathrm{id},++}$; the Bell idempotents are the four positive sign elements $\widetilde\Pi_{\mathrm{id},\epsilon}$ (written $\tilde Q_{\mathrm{id},\epsilon}$ below) of *Biquaternion Registers: Tensor Products, Partial Trace and Entanglement*. For readability, the four Bell members are abbreviated $\tilde Q_{\mathrm{bell}}^{(+)}$, $\tilde Q_{\mathrm{bell}}^{(-)}$, $\tilde Q_{\mathrm{bell}}^{(\mathrm{flip})}$ and $\tilde Q_{\mathrm{bell}}^{(\mathrm{flip\,ph})}$ according to the correction they require: explicitly,
$$
\tilde Q_{\mathrm{bell}}^{(+)}=\tilde Q_{\mathrm{id},(+,-,-)},\quad
\tilde Q_{\mathrm{bell}}^{(-)}=\tilde Q_{\mathrm{id},(-,+,-)},\quad
\tilde Q_{\mathrm{bell}}^{(\mathrm{flip})}=\tilde Q_{\mathrm{id},(+,+,+)},\quad
\tilde Q_{\mathrm{bell}}^{(\mathrm{flip\,ph})}=\tilde Q_{\mathrm{id},(-,-,+)},
$$
with a site pair in the subscript when the idempotent is embedded in a register.

## No-Cloning

**Theorem (no-cloning).** There is no channel
$$
\mathcal C:\mathbb B\otimes\mathbb B\longrightarrow\mathbb B\otimes\mathbb B
$$
such that for every pure state $\tilde\rho$ of $\mathbb B$,
$$
\mathcal C\bigl(\tilde\rho\otimes\widetilde\Pi_{\mathrm{id},++}\bigr)
 =\tilde\rho\otimes\tilde\rho.
$$

*Proof.* Suppose such a channel exists. By Stinespring dilation, it is implemented by an isometry $V$ on the input module together with an environment in a fixed pure state. For two pure states with module representatives $v_0,v_1$, preservation of inner products gives
$$
\langle v_0,v_1\rangle
 =\langle v_0,v_1\rangle^{\,2}\langle e_{v_0},e_{v_1}\rangle,
$$
where $e_{v_0},e_{v_1}$ are unit environment representatives. Let $c=\langle v_0,v_1\rangle$. Since the environment representatives are unit vectors, $|c|=|c|^2|\langle e_{v_0},e_{v_1}\rangle|\le|c|^2$. Thus $|c|\in\{0,1\}$: either the states are orthogonal or they are identical. Two distinct nonorthogonal pure states cannot both be cloned.

**Remark (what is not forbidden).** Unknown orthogonal states can be distinguished and copied, and an unknown state can be encoded into a larger entangled register by a linear isometry, as in the bit-flip code below. The theorem forbids a single map that produces two identical factors for every pure state.

## Unitary Gates

**Definition.** A **biquaternion gate** on $n$ factors is a $*$-unitary conjugation
$$
\tilde\rho\longmapsto \widetilde U\tilde\rho\widetilde U^*,
\qquad \widetilde U^*\widetilde U=\widetilde U\widetilde U^*=e_t^{\otimes n}.
$$
On one factor the gate is determined by its action on the coefficient pair $(\alpha,\beta)$ of a pure-state representative in the basis $(f_0,f_1)$. The basic gates are
$$
\widetilde U_{\mathrm{flip}}:(\alpha,\beta)\mapsto(\beta,\alpha),\qquad
\widetilde U_{\mathrm{ph}}:(\alpha,\beta)\mapsto(\alpha,-\beta),
$$
and
$$
\widetilde U_{\mathrm{mix}}:(\alpha,\beta)\longmapsto
\left(\frac{\alpha+\beta}{\sqrt2},\frac{\alpha-\beta}{\sqrt2}\right).
$$
The induced map on rank-one idempotents is conjugation by the corresponding $*$-unitary element. Thus $\widetilde U_{\mathrm{flip}},\widetilde U_{\mathrm{ph}},\widetilde U_{\mathrm{mix}}$ are elements of the unitary group of $\mathbb B$; no separate matrix display is needed.

**Proposition.** Every gate is reversible: its inverse is $\widetilde U^*$.

**Circuits.** A circuit on $n$ factors is a finite product of gates in $\mathbb B^{\otimes n}$, each a $*$-unitary conjugation. Since the product of $*$-unitary elements is $*$-unitary, a circuit containing gates alone is again a single reversible gate, of Kraus rank one. A circuit containing a measurement is an instrument rather than a gate: the measurement outcomes apply CP maps, and classical feed-forward composes channels. The one-factor gates generate $\mathrm U(2)$; on several factors the local gates are tensor products, while an entangling gate is a $*$-unitary element that is not a product of one-factor gates. This is the algebraic content of gates and circuits on the register.

## Teleportation

**Protocol.** Alice holds an unknown pure state $\tilde\rho_{\mathrm{in}}$ of the first factor and shares a Bell idempotent on factors two and three, for instance $\tilde Q_{\mathrm{id},(+,-,-)}$ in a chosen sign ordering. The initial three-factor state is
$$
\tilde\rho_{123}=\tilde\rho_{\mathrm{in},1}\otimes\tilde Q_{\mathrm{bell},23}^{(+)}.
$$
Alice performs the four-outcome Bell measurement on factors $1$ and $2$ in the complete family of Bell idempotents. She sends the two classical bits naming the outcome to Bob. Bob applies the corresponding unitary to factor $3$.

**Conditional recovery.** For each of the four Bell idempotents on factors $1$ and $2$, the conditional reduced state on Bob's factor before correction is one of the four unitary conjugates
$$
\tilde\rho_{\mathrm{in},3},\qquad
\widetilde U_{\mathrm{ph}}\tilde\rho_{\mathrm{in},3}\widetilde U_{\mathrm{ph}}^*,\qquad
\widetilde U_{\mathrm{flip}}\tilde\rho_{\mathrm{in},3}\widetilde U_{\mathrm{flip}}^*,\qquad
\widetilde U_{\mathrm{flip}}\widetilde U_{\mathrm{ph}}\tilde\rho_{\mathrm{in},3}\widetilde U_{\mathrm{ph}}^*\widetilde U_{\mathrm{flip}}^*.
$$
Each Bell outcome occurs with probability $1/4$, independent of the coefficients of $\tilde\rho_{\mathrm{in}}$. The algebraic reason is that the four Bell idempotents form a complete orthogonal idempotent family, and each paired with the corresponding correction conjugates to the same pure state under the partial trace over factors $1,2$.

**Correction table.**

| Alice outcome | Bob's correction | state on factor 3 |
| --- | --- | --- |
| $\tilde Q_{\mathrm{bell}}^{(+)}$ | $e_t$ | $\tilde\rho_{\mathrm{in}}$ |
| $\tilde Q_{\mathrm{bell}}^{(-)}$ | $\widetilde U_{\mathrm{ph}}$ | $\tilde\rho_{\mathrm{in}}$ |
| $\tilde Q_{\mathrm{bell}}^{(\mathrm{flip})}$ | $\widetilde U_{\mathrm{flip}}$ | $\tilde\rho_{\mathrm{in}}$ |
| $\tilde Q_{\mathrm{bell}}^{(\mathrm{flip\,ph})}$ | $\widetilde U_{\mathrm{flip}}\widetilde U_{\mathrm{ph}}$ (up to central sign) | $\tilde\rho_{\mathrm{in}}$ |

**Proposition (perfect transmission).** For every pure input state and every Bell outcome, after the correction Bob's state is exactly $\tilde\rho_{\mathrm{in}}$. Before correction, each unconditional reduced state of Bob is the maximally mixed state $e_t/2$.

*Proof.* The four Bell effects have equal probability because the maximally mixed reduction of a Bell idempotent is $e_t/2$, and the conditional states are the displayed unitary conjugates; applying the listed unitaries returns $\tilde\rho_{\mathrm{in}}$. The pre-correction reduction follows directly from the partial trace of each Bell idempotent over Alice's factors, which is $e_t/2$.

**Entanglement and classical communication.** Teleportation consumes one Bell idempotent and uses two classical bits. It does not transmit information faster than light: the outcomes are uniformly random, so Alice's message is required for Bob to know the correction. The classical message is two bits, matching the four outcomes.

## Superdense Coding

**Protocol.** Alice and Bob share a Bell idempotent. Alice wishes to send two classical bits $(b_1,b_2)\in\{0,1\}^2$. She encodes them by applying one of the four unitaries
$$
e_t,\quad \widetilde U_{\mathrm{flip}},\quad \widetilde U_{\mathrm{ph}},\quad \widetilde U_{\mathrm{flip}}\widetilde U_{\mathrm{ph}}
$$
to her factor of the Bell idempotent, then sends that factor to Bob. Bob now holds both factors and performs the Bell measurement.

**Proposition.** The four encoded states are the four orthogonal Bell idempotents, so the Bell measurement identifies $(b_1,b_2)$ with probability one.

*Proof.* Applying $e_t,\widetilde U_{\mathrm{flip}},\widetilde U_{\mathrm{ph}},\widetilde U_{\mathrm{flip}}\widetilde U_{\mathrm{ph}}$ to the first factor of $\tilde Q_{\mathrm{bell}}^{(+)}$ produces, in some order, the four mutually orthogonal Bell idempotents. A projective measurement in that complete family distinguishes them perfectly.

**Accounting.** One factor is sent and two classical bits are received, but the protocol uses one pre-shared Bell idempotent. The two bits are not extracted from a single unassisted factor: the Holevo bound for a single factor without prior entanglement limits accessible classical information to one bit. The extra bit is supplied by the shared entangled element and the prior communication that established it. This is the resource statement behind superdense coding.

## The Three-Factor Bit-Flip Code

**Encoding.** The code maps a single-factor pure state with coefficients $(\alpha,\beta)$ to a pure state of three factors by the isometry
$$
(\alpha,\beta)\longmapsto
\frac{\alpha\,f_0^{\otimes3}+\beta\,f_1^{\otimes3}}{\sqrt{|\alpha|^2+|\beta|^2}},
$$
with the corresponding rank-one Hermitian idempotent. It is an isometry, hence allowed by no-cloning: the basis states are sent to two orthogonal codewords and superpositions are preserved linearly.

**Error model.** Suppose at most one of the three factors suffers the bit flip given by conjugation with $\widetilde U_{\mathrm{flip}}$. The possible pure states are the four orthogonal rank-one idempotents represented in the computational basis by
$$
\alpha\,000+\beta\,111,
\quad
\alpha\,100+\beta\,011,
\quad
\alpha\,010+\beta\,101,
\quad
\alpha\,001+\beta\,110
$$
for no error, error on factor $1$, error on factor $2$, error on factor $3$, respectively, with normalisation understood.

**Syndrome measurement.** Measure the two observables $\widetilde O_{\mathrm{par},12}=\widetilde U_{\mathrm{ph},1}\widetilde U_{\mathrm{ph},2}$ and $\widetilde O_{\mathrm{par},23}=\widetilde U_{\mathrm{ph},2}\widetilde U_{\mathrm{ph},3}$, which commute and preserve each of the four orthogonal two-dimensional error subspaces. On those subspaces their eigenvalues are:
$$
\begin{array}{c|cccc}
\text{error} & \mathrm{none} & \text{factor }1 & \text{factor }2 & \text{factor }3\\
\hline
\widetilde O_{\mathrm{par},12} & +1 & -1 & -1 & +1\\
\widetilde O_{\mathrm{par},23} & +1 & +1 & -1 & -1
\end{array}
$$
The syndrome distinguishes the four cases without revealing $\alpha$ or $\beta$.

**Recovery.** Apply $\widetilde U_{\mathrm{flip}}$ to the factor indicated by the syndrome, or $e_t$ for the no-error syndrome. The original codeword is recovered.

**Proposition.** The code corrects any single bit-flip error with unit fidelity.

*Proof.* Each error state is orthogonal to the others under the syndrome measurement, and within each syndrome space the recovery unitary returns the codeword. The encoded state has the correct coefficients after recovery.

**The code does not correct phase errors.** The two pure states with computational-coefficient pairs $(\alpha,\beta)$ and $(\alpha,-\beta)$ on $000,111$ are not distinguished by the bit-flip syndrome, and a phase flip induced by $\widetilde U_{\mathrm{ph}}$ on one factor is not corrected. The five-factor code and the general stabilizer formalism are outside this article; only the bit-flip example is asserted here.

## Summary of Checks

1. No-cloning: two nonorthogonal pure states cannot both satisfy the cloning identity; the proof forces their overlap to be $0$ or $1$.
2. Teleportation: four equally likely Bell outcomes, each corrected to $\tilde\rho_{\mathrm{in}}$; each pre-correction reduction is $e_t/2$.
3. Superdense coding: four encoded Bell idempotents are orthogonal; two classical bits are decoded from one transmitted factor plus one shared Bell idempotent.
4. Bit-flip code: the syndrome table has four distinct rows and recovery returns the codeword for every single bit flip.

## Further Reading

- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). The Bell idempotents and the sign condition.
- [Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html). Channels and Stinespring dilation.
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](biquaternion-measurements-povms-effects-and-the-positive-cone.html). Bell measurements and projective families.
- [Biquaternion Accessible Information: The Holevo Bound and Discord](biquaternion-accessible-information-the-holevo-bound-and-discord.html). The Holevo accounting for superdense coding.
- [Information Protocols: No-Cloning, Teleportation and Error Correction](information-protocols-no-cloning-teleportation-and-error-correction.html). The general finite-dimensional upstream.
