# __Codes on an Informational Sector: Rate, Capacity and the Asymptotic Picture__

## Introduction

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with canonical positive trace $\tau$. A finite projective measurement of a diagonal state of $A$ produces a finite alphabet, the classical shadow of the projections. Block codes over that alphabet have a rate, a minimum distance and the classical Hamming, Singleton and Gilbert–Varshamov bounds. Passing to noisy transmission gives the classical capacity of a discrete memoryless channel and, in the state-valued layer, the Holevo quantity and Holevo capacity of a channel indexed by a classical input. This article proves the coding bounds, states the noisy-channel coding theorem, defines the Holevo bound and its finite-dimensional specialization, and distinguishes code rate, classical capacity and the state-transmission capacities.

The measurement and accessible-information conventions are those of [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html) and [Accessible Information: The Holevo Bound and Discord](accessible-information-the-holevo-bound-and-discord.html). Entropies are in bits when logarithms are base $2$, and in nats when they are natural.

## Block Codes over a Finite Alphabet

**Definition.** Let $\mathsf A$ be a finite alphabet of size $q$. A block code of length $n$ is a subset $\mathcal C\subseteq\mathsf A^n$ of size $M=|\mathcal C|$. Its **rate** is
$$
R=\frac{\log_qM}{n}\quad\text{symbols per site}
\qquad\text{or}\qquad
R_2=\frac{\log_2M}{n}\quad\text{bits per site}.
$$
Its **minimum distance** is
$$
d_{\min}=\min_{\substack{x\ne y\\x,y\in\mathcal C}}d_H(x,y),
$$
where $d_H$ is Hamming distance. A code is an $(n,M,d)_q$ code if its minimum distance is at least $d$.

The alphabet is identified with the outcomes of a finite orthogonal family of projections $\{e_a\}_{a=1}^q$ with $\sum_a e_a=1$: a codeword $x\in\mathsf A^n$ is the outcome string of the diagonal projection
$$
e_{x_1}\otimes\cdots\otimes e_{x_n}.
$$

**Definition (relative distance).** The **relative distance** is $\delta=d/n$; the asymptotic rate is $R_2=\log_2M/n$ in the limit $n\to\infty$ with $\delta$ fixed.

## The Classical Bounds

**Theorem (Hamming bound).** Let $\mathcal C$ be an $(n,M,d)_q$ code and let $t=\lfloor(d-1)/2\rfloor$. Then
$$
M\sum_{i=0}^t\binom ni(q-1)^i\le q^n,
$$
hence for $q=2$
$$
R_2\le1-\frac1n\log_2\sum_{i=0}^t\binom ni.
$$
Asymptotically for $q=2$ and $d=\delta n$ with $0<\delta<1$,
$$
R_2\le1-H_2\!\left(\frac{\delta}{2}\right)+o(1).
$$

*Proof.* The Hamming balls of radius $t$ around distinct codewords are disjoint: if a word lay in two balls, the two codewords would be at distance at most $2t\le d-1$, contradicting minimum distance $d$. Each ball has $\sum_{i=0}^t\binom ni(q-1)^i$ words, and the ambient space has $q^n$ words. The asymptotic statement uses $\frac1n\log_2\sum_{i=0}^{t}\binom ni\to H_2(t/n)$ for $t/n=\delta/2+o(1)$.

**Theorem (Singleton bound).** Let $\mathcal C$ be an $(n,M,d)_q$ code. Then
$$
M\le q^{\,n-d+1},
$$
so for binary codes
$$
R_2\le1-\delta+\frac1n.
$$

*Proof.* Puncture (delete) any $d-1$ coordinates. If two distinct codewords became equal after puncturing, they could differ only in the deleted $d-1$ positions, so their Hamming distance would be at most $d-1$, contradicting minimum distance $d$. Thus the punctured code has $M$ distinct words of length $n-d+1$ over $q$ symbols.

**Theorem (Gilbert–Varshamov bound).** If $q=2$, $d\ge2$ and
$$
\sum_{i=0}^{d-1}\binom ni<2^n,
$$
then there exists a binary code of length $n$, minimum distance at least $d$, and size
$$
M\ge\frac{2^n}{\sum_{i=0}^{d-1}\binom ni}.
$$
Asymptotically, for $d=\delta n$ with $0<\delta<1/2$,
$$
R_2\ge1-H_2(\delta)-o(1).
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
4. **Asymptotic entropy values.** For $\delta=0.1$, $H_2(0.05)\approx0.2864$ so Hamming gives $R_2\le0.7136$; Singleton gives $R_2\le0.9$; GV gives $R_2\ge1-H_2(0.1)\approx0.5310$.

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

## The State-Valued Layer

**Definition (state-valued channel).** A **state-valued channel** with input $x\in\mathcal X$ is a map
$$
x\longmapsto\rho_x\in A^+,\qquad \rho_x\ge0,\quad \tau(\rho_x)=1.
$$
For an input distribution $p$ on $\mathcal X$, the average state is
$$
\rho_{\mathrm{avg}}=\sum_xp_x\rho_x.
$$
The **Holevo quantity** is
$$
\chi(\{p_x,\rho_x\})
 =S(\rho_{\mathrm{avg}})-\sum_xp_xS(\rho_x),
$$
where $S$ is the finite-dimensional entropy (in nats or bits, consistently).

**Theorem (Holevo bound).** For any ensemble $\{p_x,\rho_x\}$ and any POVM on the output, the mutual information between the input $X$ and the measurement outcome $Y$ satisfies
$$
I(X:Y)\le\chi(\{p_x,\rho_x\}).
$$
Hence the accessible information is at most the Holevo quantity.

This is the statement of [Accessible Information: The Holevo Bound and Discord](accessible-information-the-holevo-bound-and-discord.html); its proof uses the concavity of the conditional entropy and the definitions.

**Definition (Holevo capacity).** The **Holevo capacity** of the cq channel $x\mapsto\rho_x$ is
$$
C_H=\max_p\chi(\{p_x,\rho_x\}).
$$
It is an upper bound on the classical capacity of the channel: any coding protocol that transmits classical messages through the cq channel has rate at most $C_H$. For a cq channel the Holevo–Schumacher–Westmoreland theorem identifies the classical capacity with $C_H$ under the standard finite-dimensional conditions; that achievability theorem is stated here and not proved.

**Orthogonal ensemble check.** Let $\mathcal X=\{0,1\}$ and let $\rho_0,\rho_1$ be orthogonal pure states, $\rho_0=e$, $\rho_1=1-e$ for a projection $e$. Take $p_0=p_1=1/2$. Then $S(\rho_x)=0$, $\rho_{\mathrm{avg}}=\frac12 1$, and
$$
\chi=S(1/2)=\ln2\ \text{nats}=1\ \text{bit}
$$
in the block $M_2(\mathbb C)$ (and $S(1/2)=\ln(\dim A)$ on a completely mixed matrix factor). A projective measurement in the $\{e,1-e\}$ basis distinguishes the two states perfectly, so the accessible information equals $\chi=1$ bit and the Holevo bound is tight for this orthogonal ensemble.

## Four Different Rates

1. **Code rate.** $R=\log_2M/n$ is a property of a particular block code.
2. **Classical channel capacity.** $C=\max_pI(X:Y)$ is the asymptotic supremum of achievable code rates for a classical channel.
3. **Holevo quantity.** $\chi(\{p_x,\rho_x\})$ is a single-letter upper bound for a fixed ensemble of states.
4. **Holevo capacity.** $C_H=\max_p\chi$ is the supremum of the Holevo quantity over input distributions; it equals the classical capacity in the finite-dimensional cq setting under the Holevo–Schumacher–Westmoreland theorem.

A code rate is not a capacity, and a Holevo quantity is not an entropy of a single state unless the ensemble is orthogonal and the average state is completely mixed on its support. These distinctions are the same as in the classical theory and are not removed by passing to a finite-dimensional algebra.

## Summary

| object | definition | role |
|---|---|---|
| code rate | $\log_2M/n$ | rate of one block code |
| Hamming bound | $M\sum_{i\le t}\binom ni(q-1)^i\le q^n$ | sphere-packing upper bound |
| Singleton bound | $M\le q^{n-d+1}$ | puncturing upper bound |
| Gilbert–Varshamov | greedy lower bound | existence of codes |
| capacity | $\max_pI(X:Y)$ | achievable asymptotic rate |
| Holevo quantity | $S(\rho_{\mathrm{avg}})-\sum p_xS(\rho_x)$ | upper bound on accessible information |
| Holevo capacity | $\max_p\chi$ | classical capacity of a cq channel |

## Further Reading

- [Accessible Information: The Holevo Bound and Discord](accessible-information-the-holevo-bound-and-discord.html). The Holevo bound and accessible information.
- [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html). Channels between finite-dimensional algebras.
- [Rate, Capacity and the Asymptotics of Codes](rate-capacity-and-the-asymptotics-of-codes.html). The classical Part III treatment of codes and capacity.
- [The Finite-Dimensional Lifts of the Classical Asymptotic Theorems](finite-dimensional-lifts-of-the-classical-asymptotic-theorems.html). The overview of the lifts.
