# __Biquaternion Codes: Rate, Capacity and the Asymptotic Picture__

## Introduction

A binary Peirce alphabet is the classical shadow of the two primitive idempotents of a biquaternion Peirce basis. Block codes over that alphabet have a rate, a minimum distance and the classical Hamming, Singleton and Gilbert–Varshamov bounds. Passing to noisy transmission gives the classical capacity of a discrete memoryless channel and, in the biquaternion layer, the Holevo quantity and Holevo capacity of a state-valued channel indexed by a classical input. This article proves the coding bounds, states the noisy-channel coding theorem for the binary symmetric channel, defines the Holevo bound and its biquaternion specialization, and distinguishes code rate, classical capacity and the state-transmission capacities.

The measurement and accessible-information conventions are those of *Biquaternion Measurements* and *Biquaternion Accessible Information*. Entropies are in bits when logarithms are base $2$, and in nats when they are natural.

The general finite-dimensional counterpart is [Codes on an Informational Sector: Rate, Capacity and the Asymptotic Picture](codes-on-an-informational-sector-rate-capacity-and-the-asymptotic-picture.html).

## Block Codes over the Peirce Alphabet

**Definition.** A binary block code of length $n$ is a subset $\mathcal C\subseteq\{0,1\}^n$ of size $M=|\mathcal C|$. Its **rate** is
$$
R=\frac{\log_2M}{n}\quad\text{bits per channel use or per site}.
$$
Its **minimum distance** is
$$
d_{\min}=\min_{\substack{x\ne y\\x,y\in\mathcal C}}d_H(x,y),
$$
where $d_H$ is Hamming distance. A code is an $(n,M,d)$ code if its minimum distance is at least $d$.

The alphabet is identified with the Peirce idempotent outcomes $\widetilde\Pi_{\mathrm{id},--},\widetilde\Pi_{\mathrm{id},++}$: a codeword $x\in\{0,1\}^n$ is the outcome string of the diagonal idempotent
$$
\widetilde\Pi_{\mathrm{id},\sigma(x_1)}\otimes\cdots\otimes\widetilde\Pi_{\mathrm{id},\sigma(x_n)},\qquad \sigma(0)=--,\quad \sigma(1)=++.
$$

**Definition (relative distance).** The **relative distance** is $\delta=d/n$; the asymptotic rate is $R=\log_2M/n$ in the limit $n\to\infty$ with $\delta$ fixed.

## The Classical Bounds

**Theorem (Hamming bound).** Let $\mathcal C$ be an $(n,M,d)$ binary code and let $t=\lfloor(d-1)/2\rfloor$. Then
$$
M\sum_{i=0}^t\binom ni\le2^n,
$$
hence
$$
R\le1-\frac1n\log_2\sum_{i=0}^t\binom ni.
$$
Asymptotically, for $d=\delta n$ with $0<\delta<1$,
$$
R\le1-H_2\!\left(\frac{\delta}{2}\right)+o(1).
$$

*Proof.* The Hamming balls of radius $t$ around distinct codewords are disjoint: if a word lay in two balls, the two codewords would be at distance at most $2t\le d-1$, contradicting minimum distance $d$. Each ball has $\sum_{i=0}^t\binom ni$ words, and the ambient space has $2^n$ words. The asymptotic statement uses $\frac1n\log_2\sum_{i=0}^{t}\binom ni\to H_2(t/n)$ for $t/n=\delta/2+o(1)$.

**Theorem (Singleton bound).** Let $\mathcal C$ be an $(n,M,d)$ code over an alphabet of size $q$. Then
$$
M\le q^{\,n-d+1},
$$
so for binary codes
$$
R\le1-\delta+\frac1n.
$$

*Proof.* Puncture (delete) any $d-1$ coordinates. If two distinct codewords became equal after puncturing, they could differ only in the deleted $d-1$ positions, so their Hamming distance would be at most $d-1$, contradicting minimum distance $d$. Thus the punctured code has $M$ distinct words of length $n-d+1$ over $q$ symbols.

**Theorem (Gilbert–Varshamov bound).** If $d\ge2$ and
$$
\sum_{i=0}^{d-1}\binom ni<2^n,
$$
then there exists a binary code of length $n$, minimum distance at least $d$, and size
$$
M\ge\frac{2^n}{\sum_{i=0}^{d-1}\binom ni}.
$$
Asymptotically, for $d=\delta n$ with $0<\delta<1/2$,
$$
R\ge1-H_2(\delta)-o(1).
$$

*Proof.* Greedily choose codewords. Start with any word; at each step add a word at distance at least $d$ from all previously chosen words. When no more can be added, every word lies within distance at most $d-1$ of a chosen codeword, so the radius-$(d-1)$ Hamming balls around the chosen words cover $\{0,1\}^n$. Therefore
$$
2^n\le M\sum_{i=0}^{d-1}\binom ni,
$$
which yields the displayed lower bound.

**Remark on the constants.** The Hamming bound is an upper bound (sphere-packing), the Singleton bound is an upper bound (puncturing), and Gilbert–Varshamov is a lower bound (greedy existence). They do not coincide in general; the exact tradeoff between $R$ and $\delta$ is the content of coding theory beyond these bounds.

## Small Numerical Checks

1. **$n=3$, $d=3$.** The repetition code $\{000,111\}$ has $M=2$.
   - Hamming: $t=1$, $\sum_{i=0}^1\binom3i=4$, so $M\le8/4=2$; attained.
   - Singleton: $M\le2^{3-3+1}=2$; attained.
   - GV: $\sum_{i=0}^{2}\binom3i=1+3+3=7<8$, so $M\ge8/7$, hence $M\ge2$; attained.
2. **$n=5$, $d=3$.** $t=1$.
   - Hamming: $1+5=6$, so $M\le32/6=5.333$, hence $M\le5$.
   - Singleton: $M\le2^{5-3+1}=8$.
   - GV: $\sum_{i=0}^{2}\binom5i=1+5+10=16$, so $M\ge32/16=2$.
   Thus $2\le M\le5$; the bounds do not pin down $M$.
3. **$n=7$, $d=3$.** $t=1$.
   - Hamming: $1+7=8$, so $M\le128/8=16$. The binary Hamming $[7,4,3]$ code has $M=2^4=16$ and attains it.
   - Singleton: $M\le2^{7-3+1}=32$.
   - GV: $\sum_{i=0}^{2}\binom7i=1+7+21=29$, so $M\ge128/29\approx4.41$, hence $M\ge5$. Rate lower bound $\log_2 5/7\approx0.322$; the Hamming code has rate $4/7\approx0.571$.
4. **Asymptotic entropy values.** For $\delta=0.1$, $H_2(0.05)\approx0.2864$ so Hamming gives $R\le0.7136$; Singleton gives $R\le0.9$; GV gives $R\ge1-H_2(0.1)\approx0.5310$.

## Channels and Capacity

**Definition (discrete memoryless channel).** A classical channel with input alphabet $\mathcal X$ and output alphabet $\mathcal Y$ is specified by transition probabilities $W(y|x)$. It is **memoryless** if $W(y^n|x^n)=\prod_iW(y_i|x_i)$. Its **mutual information** for input distribution $p$ is
$$
I(X:Y)=H(X)-H(X|Y)=H(Y)-H(Y|X).
$$
The **capacity** is
$$
C=\max_p I(X:Y).
$$

**Theorem (noisy-channel coding, statement).** For a memoryless channel, for every rate $R<C$ there exist block codes of rate at least $R$ whose maximal error probability tends to $0$ as $n\to\infty$; for every rate $R>C$ the error probability cannot tend to $0$. The capacity is the supremum of achievable rates.

**Binary symmetric channel.** Let $\mathcal X=\mathcal Y=\{0,1\}$ and let each bit be flipped independently with probability $p$:
$$
W(0|0)=W(1|1)=1-p,\qquad W(1|0)=W(0|1)=p.
$$
Its mutual information for uniform input is
$$
I(X:Y)=1-H_2(p),
$$
and this is the maximum, so
$$
C_{\mathrm{BSC}}=1-H_2(p)\quad\text{bits per use}.
$$
At $p=0$, $C=1$; at $p=1/2$, $C=0$; at $p=1$, $C=1$ (the channel is deterministic in the complement); at $p=0.1$, $C\approx1-0.468996=0.531004$ bits; at $p=1/4$, $C\approx1-0.811278=0.188722$ bits.

**Proof of the BSC formula.** For uniform input, $H(X)=1$ and $H(Y|X)=H_2(p)$ because given $X$ the output is $X$ with probability $1-p$ and $1-X$ with probability $p$; hence $I(X:Y)=1-H_2(p)$. For nonuniform input the output is a binary channel whose conditional entropies are still $H_2(p)$ (each row is a permutation of $(1-p,p)$), so $H(Y|X)=H_2(p)$ and $I(X:Y)=H(Y)-H_2(p)\le1-H_2(p)$, with equality at uniform input.

## The Biquaternion State-Valued Layer

**Definition (state-valued channel).** A **state-valued channel** with input $x\in\mathcal X$ is a map
$$
x\longmapsto\tilde\rho_x\in\mathbb B_\Psi,\qquad \tilde\rho_x\ge0,\quad 2\,\mathrm{Sc}(\tilde\rho_x)=1.
$$
For an input distribution $p$ on $\mathcal X$, the average state is
$$
\tilde\rho_{\mathrm{avg}}=\sum_xp_x\tilde\rho_x.
$$
The **Holevo quantity** is
$$
\chi(\{p_x,\tilde\rho_x\})
 =S(\tilde\rho_{\mathrm{avg}})-\sum_xp_xS(\tilde\rho_x),
$$
where $S$ is the biquaternion entropy (in nats or bits, consistently).

**Theorem (Holevo bound).** For any ensemble $\{p_x,\tilde\rho_x\}$ and any POVM on the output, the mutual information between the input $X$ and the measurement outcome $Y$ satisfies
$$
I(X:Y)\le\chi(\{p_x,\tilde\rho_x\}).
$$
Hence the accessible information is at most the Holevo quantity.

This is the statement of *Biquaternion Accessible Information: The Holevo Bound and Discord*; its proof uses the concavity of the conditional entropy and the definitions.

**Definition (Holevo capacity).** The **Holevo capacity** of the cq channel $x\mapsto\tilde\rho_x$ is
$$
C_H=\max_p\chi(\{p_x,\tilde\rho_x\}).
$$
It is an upper bound on the classical capacity of the channel: any coding protocol that transmits classical messages through the cq channel has rate at most $C_H$. For a cq channel the Holevo–Schumacher–Westmoreland theorem identifies the classical capacity with $C_H$ under the standard finite-dimensional conditions; that achievability theorem is stated here and not proved.

**Orthogonal ensemble check.** Let $\mathcal X=\{0,1\}$ and let $\tilde\rho_0,\tilde\rho_1$ be orthogonal pure states, $\tilde\rho_0=\widetilde\Pi_{\mathrm{id},--}$, $\tilde\rho_1=\widetilde\Pi_{\mathrm{id},++}$ in a Peirce basis. Take $p_0=p_1=1/2$. Then $S(\tilde\rho_x)=0$, $\tilde\rho_{\mathrm{avg}}=\frac12 e_t$, and
$$
\chi=S(e_t/2)=\ln2\ \text{nats}=1\ \text{bit}.
$$
A projective measurement in the Peirce basis distinguishes the two states perfectly, so the accessible information equals $\chi=1$ bit and the Holevo bound is tight for this orthogonal ensemble.

**Nonorthogonal check.** Take $\tilde\rho_0=\widetilde\Pi_{\mathrm{id},++}$ and $\tilde\rho_1=\tilde Q_{\mathrm{plus}}$ with $\tilde Q_{\mathrm{plus}}=\frac12(e_t+i\vec e_x)$, equally likely. Then $\tilde\rho_{\mathrm{avg}}=\frac12(\widetilde\Pi_{\mathrm{id},++}+\tilde Q_{\mathrm{plus}})$ has matrix $\begin{pmatrix}3/4&1/4\\1/4&1/4\end{pmatrix}$ with entropy $0.600876$ bits (using eigenvalues $(1\pm1/\sqrt2)/2$). Both states are pure, so
$$
\chi=0.600876\ \text{bits}.
$$
The accessible information is strictly smaller than $\chi$; the Holevo bound is then not tight. The numerical value of the entropy is $h_{\mathrm{nats}}((1+1/\sqrt2)/2)/\ln2\approx0.416496/0.693147\approx0.600876$ bits.

## Four Different Rates

| notion | definition | status in this article |
| --- | --- | --- |
| code rate | $R=(\log_2M)/n$ | defined; classical bounds proved |
| classical capacity | max achievable rate of a classical channel | BSC formula proved; general coding theorem stated |
| classical capacity of a cq channel | $C_H=\max_p\chi$ | Holevo upper bound proved; HSW achievability stated |
| state-transmission capacity | max rate of reliable state transmission | not treated; no assertion |
| entanglement-assisted capacity | max classical rate with shared entanglement | not treated; no assertion |

A code rate is a property of a fixed block code; a capacity is an asymptotic optimisation over all codes and input distributions. The Holevo quantity bounds accessible information for a single ensemble, while $C_H$ is its maximum over ensembles. The state-transmission capacities require further theorems (coherent information, shared-resource coding) and are outside the scope of this article.

## Summary

The binary Peirce alphabet supports block codes with rate $R=(\log_2M)/n$ and minimum distance $d$. Hamming, Singleton and Gilbert–Varshamov give the classical bounds $R\le1-H_2(\delta/2)+o(1)$, $R\le1-\delta+1/n$ and $R\ge1-H_2(\delta)-o(1)$. The binary symmetric channel has capacity $1-H_2(p)$ bits per use. For a biquaternion state-valued channel $x\mapsto\tilde\rho_x$, the Holevo quantity $\chi=S(\tilde\rho_{\mathrm{avg}})-\sum p_xS(\tilde\rho_x)$ upper bounds accessible information and its maximum $C_H$ bounds the classical capacity; orthogonal ensembles attain one bit with orthogonal pure states. Code rate, classical capacity and the state-transmission capacities are distinct notions.

## Further Reading

- [Biquaternion Accessible Information: The Holevo Bound and Discord](biquaternion-accessible-information-the-holevo-bound-and-discord.html). The Holevo bound and accessible information.
- [Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html). Channels in Kraus and Stinespring form.
- [Rate, Capacity and the Asymptotics of Codes](rate-capacity-and-the-asymptotics-of-codes.html). The general Part III treatment.
- [Biquaternion Method of Types and the Counting of Errors](biquaternion-method-of-types-and-the-counting-of-errors.html). Type counting and error exponents.
- [The Finite-Dimensional Lifts of the Classical Asymptotic Theorems](finite-dimensional-lifts-of-the-classical-asymptotic-theorems.html). The general finite-dimensional upstream.
