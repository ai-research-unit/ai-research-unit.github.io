# __Shearer's Inequality and the Entropy Method__

## Introduction

Shearer's inequality bounds the entropy of a random vector by the sum of the entropies of its restrictions to a covering family of coordinate subsets. Applied to a random independent set or colouring, it turns local degree estimates into global counting bounds, and it replaces the union bound by an entropy inequality. The container method, which iterates the entropy estimate, remains in *The Probabilistic Method*; this article isolates the entropy method itself.

Throughout, $X=(X_1,\dots,X_n)$ is a random vector with values in a finite product, $H$ is Shannon entropy in bits unless stated otherwise, and $\mathcal F$ is a family of subsets of $\{1,\dots,n\}$ covering every coordinate.

## The Entropy Method

**Theorem (Shearer's inequality; Kahn).** Let $X = (X_1,\dots,X_n)$ be a random vector with values in a finite product and, for a family $\mathcal{F}$ of subsets of $\{1,\dots,n\}$ covering every coordinate, let $X_F$ be the restriction to $F$. Then

$$
H(X) \leq \sum_{F\in\mathcal{F}}H(X_F),
$$

where $H$ is the Shannon entropy. In particular the number of independent sets of a graph can be bounded by the entropy of a random independent set conditioned on its restriction to the vertices of higher degree, and the bound is asymptotically sharp for regular graphs.

The entropy method replaces the union bound by an entropy inequality, and it is the quantitative refinement of the first moment method: the logarithm of the number of configurations is bounded by the sum of the entropies of the local restrictions, and the local entropies are computed from the degrees. For a graph on $n$ vertices with maximum degree $d$, applying the inequality to the covering family of the closed neighbourhoods of the vertices bounds the number of independent sets by $2^{n(1+o(1))\log_2(d+1)/d}$; the method was introduced by Kahn to determine the asymptotic number of independent sets and proper colourings of a graph, and it is the discrete form of the counting arguments of statistical mechanics.


## Summary

Shearer's inequality states $H(X)\le\sum_{F\in\mathcal F}H(X_F)$ whenever the sets $F$ cover all coordinates. Choosing the covering family to be the closed neighbourhoods of a graph bounds the entropy of a random independent set by the sum of the local entropies, and hence bounds the number of independent sets. The method is the discrete counterpart of the entropy inequalities used in information theory.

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
