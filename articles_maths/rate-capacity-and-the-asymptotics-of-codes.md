# __Rate, Capacity and the Asymptotics of Codes__

## Introduction

A block code of length $n$ over an alphabet of size $q$ encodes messages into words of length $n$; its rate is $R=(\log_q M)/n$, or $R=k/n$ when the code has $q^k$ codewords. The minimum distance governs error correction, and the asymptotic comparison of the classical bounds — Hamming, Singleton and Gilbert–Varshamov — leads to the notion of capacity. This article supplies the asymptotic rate and capacity statements deferred by *Linear Codes over Finite Fields*; the algebraic constructions of codes remain in Part I.

Throughout, $C\subseteq\{0,1\}^n$ is a binary code of size $M$ and minimum distance $d$, and $q$ is the alphabet size when the alphabet is not binary.

## Bounds

**Theorem (Hamming bound).** If $C$ has minimum distance $d=2t+1$ then the radius-$t$ balls around the codewords are disjoint, so

$$
M\sum_{\imath=0}^{t}\binom{n}{\imath}\le 2^n.
$$

**Theorem (Singleton bound).** If $|C|=q^k$ and minimum distance $d$, then puncturing $d-1$ coordinates leaves an injective projection, so $k\le n-d+1$; equivalently $M\le q^{n-d+1}$.

**Theorem (Gilbert–Varshamov bound).** There exists a binary code of minimum distance at least $d$ and size

$$
M\ge \frac{2^n}{\sum_{\imath=0}^{d-1}\binom{n}{\imath}}.
$$

*Proof.* Choose codewords greedily; each chosen word excludes at most $\sum_{\imath<d}\binom{n}{\imath}$ words from the ball of radius $d-1$, giving the stated lower bound.

In terms of the relative distance $\delta=d/n$ and the binary entropy $H(\delta)$, the Hamming bound gives $R\le1-H(\delta/2)$ for correction radius $\delta n/2$, the Singleton bound gives $R\le1-\delta$, and the Gilbert–Varshamov bound gives $R\ge1-H(\delta)$ for some code with relative distance $\delta$. The asymptotic rate of a code family is the limit of $k_n/n$; capacity is the largest rate at which reliable transmission is possible in the information-theoretic model.

## Capacity and the asymptotic picture

For the binary symmetric channel with crossover probability $p$ the capacity is $C=1-H(p)$ bits per channel use. The block-code rate of a sequence of codes correcting a fraction $p$ of errors cannot exceed the sphere-packing bound $1-H(p)$, and for $p<1/4$ the random-coding/Gilbert–Varshamov argument achieves rates approaching $1-H(2p)$; the exact threshold is the subject of the coding theorems of *Information Theory: Entropy, Rate and Capacity*.

**Definition.** A rate $R$ is **achievable** for a channel if for every $\epsilon>0$ and all sufficiently large $n$ there are codes of length $n$ with $2^{nR}$ codewords and average error probability at most $\epsilon$. The **capacity** is the supremum of achievable rates.

For algebraic geometry codes the asymptotic comparison with the Gilbert–Varshamov bound — the statement deferred by *Linear Codes over Finite Fields* — is that the Tsfasman–Vladut–Zink bound can exceed the Gilbert–Varshamov bound for suitable alphabets and function fields. The algebraic construction and the parameters are in Part I; here the bound is recorded as the comparison of rates.

**Proposition (entropy-type bound).** For a binary code of rate $R$ and relative distance $\delta$, the sphere-packing argument gives

$$
R\le 1-H(\delta/2),
$$

and for $\delta>1/2$ the Plotkin bound gives
$$
M\le\frac{2d}{2d-n},\qquad
R\le\frac1n\log_2\frac{2\delta}{2\delta-1},
$$
so a family with limiting relative distance $\delta>1/2$ has rate tending to $0$. These are the entropy-type bounds on the rate that the information-theoretic capacity gives in asymptotic form.

## Summary

The Hamming, Singleton and Gilbert–Varshamov bounds relate the size, length and minimum distance of a code. Writing $R=k/n$ and $\delta=d/n$, the Hamming and Singleton bounds are upper bounds on the rate, while Gilbert–Varshamov is a lower bound and leads to the asymptotic rate picture. Capacity is the largest reliable rate of a channel, and the coding theorems identify it with $\max I(X;Y)$ from *Information Theory: Entropy, Rate and Capacity*.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $n$, $M$, $d$ | Length, size, minimum distance |
| $R=k/n$ | Rate |
| $\delta=d/n$ | Relative distance |
| $H(\delta)$ | Binary entropy |
| $q$ | Alphabet size |
| $C$ | Capacity |

## Further Reading

- F. J. MacWilliams and N. J. A. Sloane, *The Theory of Error-Correcting Codes* (North-Holland, 1977).
- Michael A. Tsfasman and Serge G. Vlăduţ, *Algebraic-Geometric Codes* (Kluwer, 1991).
- Thomas M. Cover and Joy A. Thomas, *Elements of Information Theory* (Wiley, 2nd ed. 2006).
- J. H. van Lint, *Introduction to Coding Theory* (Springer, 3rd ed. 1999).
- [Biquaternion Codes: Rate, Capacity and the Asymptotic Picture](biquaternion-codes-rate-capacity-and-the-asymptotic-picture.html). The lift of the coding asymptotics to biquaternion registers, with natural logarithms and explicit bit conversion.
