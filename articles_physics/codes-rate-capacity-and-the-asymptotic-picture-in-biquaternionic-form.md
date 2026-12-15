# __Codes: Rate, Capacity and the Asymptotic Picture in Biquaternionic Form__

----> <a href="../articles_physics_simplified/codes-rate-capacity-and-the-asymptotic-picture-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Coding theory asks how many messages can be sent through a noisy channel with vanishing error. Its finite-dimensional objects are block codes and their rate; its asymptotic statement is the capacity theorem. In the biquaternion framework the classical code lives in the diagonal Peirce outcomes of the register $\mathbb{B}^{\otimes n}$, while the state-valued channel is a completely positive trace-preserving map with a Holevo capacity. This is the third asymptotic lift; it adapts *Biquaternion Codes: Rate, Capacity and the Asymptotic Picture* and the Part III rate–capacity article.

**Statement.** A block code of length $n$ is a subset $\mathcal C\subseteq\{0,1\}^n$ (the Peirce outcomes) of size $M$, with rate $R=\frac1n\log M$. For the binary symmetric channel with crossover probability $p$, the capacity is $C=1-h(p)$ in bits; the Shannon coding theorem states that reliable transmission at rate $R<C$ is possible and at $R>C$ impossible. For a quantum channel $\Phi$ the Holevo capacity is

$$
\chi(\Phi)=\max_{\{p_x,\tilde\rho_x\}}\Bigl[S\Bigl(\Phi\bigl(\sum_x p_x\tilde\rho_x\bigr)\Bigr)-\sum_x p_x S(\Phi(\tilde\rho_x))\Bigr],
$$

an upper bound on the accessible information, saturated by the Holevo–Schumacher–Westmoreland theorem for the classical capacity of a memoryless channel.

**Status.** Standard coding and channel theory, transcribed. The biquaternion adaptation is the identification of the register with $M_{2^n}(\mathbb{C})$ and of the entropy with twice the scalar part; the four capacities are cited from the mathematics article.

## Block Codes in the Peirce Basis

**Hamming distance.** Two Peirce words differ in the number of factors whose outcomes differ; a code corrects $t$ errors if minimum distance $\ge 2t+1$. The Hamming bound $M\sum_{j=0}^t\binom nj\le 2^n$, the Singleton bound $M\le 2^{n-d+1}$ and the Gilbert–Varshamov lower bound give the finite-rate estimates; their asymptotic forms give the rate interval that the capacity theorem closes.

**Repetition and parity.** The repetition code of length three corrects one error at rate $1/3$; the parity-check code detects one error at rate $(n-1)/n$. Both are exact finite checks of the distance definitions.

## Capacities

**The classical binary symmetric channel.** Capacity $C=1-h(p)$, achieved by the uniform input and random coding with typical sequences; the converse is Fano's inequality. The biquaternion diagonal case is this channel.

**The quantum channel and the Holevo bound.** For an ensemble $\{p_x,\tilde\rho_x\}$ the accessible information is bounded by $\chi$; equality for a single use is not guaranteed, and the HSW theorem gives the regularised classical capacity $\lim_n \frac1n\chi(\Phi^{\otimes n})$. The four rates — classical, quantum, entanglement-assisted and private — are the capacities of the channel in the four information-processing tasks; the mathematics article states them and their relations and this adaptation cites them.

**Schumacher compression.** A source of states with average density $\tilde\rho$ compresses to a qubit register of rate $S(\tilde\rho)$ qubits per signal, with fidelity tending to one. This is the quantum source-coding statement and uses the typical subspace, the object of the entropy-rate article.

## The Asymptotic Picture

The finite-$n$ statements converge to the asymptotic ones: the rate of a code is the exponent of its size, the capacity is the supremum of achievable rates, and the converse is the statement that above capacity the error cannot vanish. In the biquaternion register the asymptotic limit is the same limit as the entropy rate's Fekete limit; the three lifts share the register and the trace.

**What the framework adds.** Only the transcription: the scalar-part trace, the Peirce alphabet and the identification of the register with $M_{2^n}(\mathbb{C})$. No new capacity is predicted.

## Status Ledger

| Statement | Status |
|---|---|
| Block codes, distance, Hamming/Singleton/GV bounds | standard classical coding theory |
| BSC capacity $1-h(p)$ | standard |
| Holevo capacity and the accessible-information bound | standard |
| HSW theorem; four capacities | standard; cited from mathematics |
| Schumacher compression | standard |
| Framework reading | transcription and check |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal C\subseteq\{0,1\}^n$ | block code in Peirce outcomes |
| $R=\frac1n\log M$ | code rate |
| $C$ | channel capacity |
| $\chi(\Phi)$ | Holevo capacity |
| $h(p)$ | binary entropy |

## Further Reading

- [Biquaternion Codes: Rate, Capacity and the Asymptotic Picture](../articles_maths/biquaternion-codes-rate-capacity-and-the-asymptotic-picture.html), the proof primary.
- [Rate, Capacity and the Asymptotics of Codes](../articles_maths/rate-capacity-and-the-asymptotics-of-codes.html), the Part III primary.
- [Entropy Rates and Tensor Powers in Biquaternionic Form](entropy-rates-and-tensor-powers-in-biquaternionic-form.html), the source-coding rate.
- [The Holevo Bound and Accessible Information in Biquaternionic Form](the-holevo-bound-and-accessible-information-in-biquaternionic-form.html), the accessible-information bound.
