# __Shearer's Inequality and the Entropy Method__

## Introduction

Shearer's inequality bounds the entropy of a random vector by the sum of the entropies of its restrictions to a covering family of coordinate subsets. Applied to a random independent set or colouring, it turns local degree estimates into global counting bounds, and it replaces the union bound by an entropy inequality. The container method, which iterates the entropy estimate, remains in *The Probabilistic Method*; this article isolates the entropy method itself.

Throughout, $X=(X_1,\dots,X_n)$ is a random vector with values in a finite product, $H$ is Shannon entropy in bits unless stated otherwise, and $\mathcal F$ is a family of subsets of $\{1,\dots,n\}$ covering every coordinate.

## The Entropy Method

**Theorem (Shearer's inequality; Kahn).** Let $X = (X_1,\dots,X_n)$ be a random vector with values in a finite product and, for a family $\mathcal{F}$ of subsets of $\{1,\dots,n\}$ covering every coordinate, let $X_F$ be the restriction to $F$. Then

$$
H(X) \leq \sum_{F\in\mathcal{F}}H(X_F),
$$

where $H$ is the Shannon entropy. For the independent-set application, $X$ is the indicator vector of a random independent set and $\mathcal F$ is chosen as a covering family of edges or neighbourhoods; for a $d$-regular graph this yields Kahn's upper bound below.

The entropy method replaces the union bound by an entropy inequality, and it is the quantitative refinement of the first moment method: the logarithm of the number of configurations is bounded by the sum of the entropies of the local restrictions, and the local entropies are computed from the degrees. For a $d$-regular graph on $n$ vertices, the entropy argument gives the upper bound

$$
\#\{\text{independent sets}\}\le (2^{d+1}-1)^{n/(2d)}=2^{n(1/2+o_d(1))}
$$

as $d\to\infty$, with equality for a disjoint union of copies of $K_{d,d}$. The method was introduced by Kahn to determine the asymptotic number of independent sets and proper colourings of a graph, and it is a discrete counting analogue of the entropy method in combinatorics.


## Summary

Shearer's inequality states $H(X)\le\sum_{F\in\mathcal F}H(X_F)$ whenever the sets $F$ cover all coordinates. Choosing a suitable covering family of a $d$-regular graph bounds the entropy of a random independent set by the sum of the local entropies, yielding Kahn's bound $(2^{d+1}-1)^{n/(2d)}$ on the number of independent sets. The method is the discrete counterpart of the entropy inequalities used in information theory.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $X=(X_1,\dots,X_n)$ | Random vector with finite coordinate alphabet |
| $X_F$ | Restriction of $X$ to $F$ |
| $\mathcal F$ | Covering family of coordinate subsets |
| $H(X)$ | Shannon entropy in bits |
| $H(X\mid Y)$ | Conditional entropy |
| closed neighbourhood | A vertex together with its neighbours |
| independent set | A set containing no edge |

## Further Reading

- Jeff Kahn, "An entropy approach to the hard-core model on bipartite graphs", *Combinatorics, Probability and Computing* 10 (2001), 219–237.
- Imre Leader and Eoin Long, "Shearer's inequality and the entropy method", in *Recent Trends in Combinatorics* (Springer, 2016).
- J. Balogh, R. Morris and W. Samotij, "The method of containers for the enumeration of independent sets", *Annals of Mathematics* 181 (2015), 1–74.
- [Biquaternion Shearer's Inequality and the Entropy Method](biquaternion-shearers-inequality-and-the-entropy-method.html). The lift to register states over the biquaternion tensor powers.
