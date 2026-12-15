# __The Partial Trace Is a Sum of Corners: What a Multi-Qubit Reduction Discards__

## Introduction

**What this article is.** One identity, its count, and the reason it is blind. *The Register Is a Peirce Family* reads a complete family of idempotents as a register; *The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy* uses the partial trace as the reduction and states that it forgets the sign of a sector. This article states the reduction *in the language of the family*, which is where the blindness becomes visible as a property of a sum and not as a property of an operator.

**The claim, in three parts.**

1. **The reduction is a sum of diagonal corners.** With families $\{P_k\}$ on $A$ and $\{Q_l\}$ on $B$, the joint family is $\{P_k\otimes Q_l\}$ and the corners are $A_{kl,mn}=\delta_{km}\delta_{ln}\mathbb{C}\,P_k\otimes Q_l$. The partial trace over $B$ is the sum of the diagonal corners in the second index,
$$
\operatorname{Tr}_B(\rho)=\sum_l (1\otimes Q_l)\,\rho\,(1\otimes Q_l),
$$
with the labels $l$ discarded after the sum.
2. **The count is $d_A^{2}(d_B^{2}-1)$.** A joint state carries $d_A^{2}d_B^{2}-1$ real parameters and its reduction $d_A^{2}-1$; the difference is what the sum throws away, and at two qubits it is twelve.
3. **The blindness is the reason the sum has no inverse.** The sum over $l$ is invariant under $Q_l\mapsto -Q_l$ and under any permutation of the labels, so no information about *which* corner was which survives. That is the algebraic content of the corpus's statement that a reduction carries no record of the sector.

**What is used and what is new.** The families are the corpus's; the partial trace is the corpus's. New here: the identity as a sum of corners, the parameter count, and the observation that the blindness is a permutation invariance of a finite sum rather than an analytic fact about a linear map.

**The order.** *The Identity* proves the formula. *The Count* computes what is discarded. *Why the Sum Is Blind* isolates the invariance. *What It Buys* lists the two consequences the corpus uses.

## The Identity

**The setup.** Let $A=\mathsf M_{d_A}(\mathbb{C})$ and $B=\mathsf M_{d_B}(\mathbb{C})$ act on $S_A$ and $S_B$. Choose complete families $\{P_k\}_{k=1}^{d_A}$ and $\{Q_l\}_{l=1}^{d_B}$ of rank-one idempotents, so that $\sum_kP_k=1_A$ and $\sum_lQ_l=1_B$. The joint algebra is $\mathsf M_{d_Ad_B}(\mathbb{C})$ and the joint family is $\{P_k\otimes Q_l\}$: $d_Ad_B$ idempotents, as many as the degree.

**The expansion.** Every element is the sum of its corners, $\rho=\sum_{k,m}\sum_{l,n}(P_k\otimes Q_l)\,\rho\,(P_m\otimes Q_n)$, and each corner is one-dimensional: $(P_k\otimes Q_l)\,\rho\,(P_m\otimes Q_n)=c_{kl,mn}\,P_k\otimes Q_l$ for a complex number $c_{kl,mn}$. The partial trace removes the second factor:

$$
\operatorname{Tr}_B\bigl(P_k\otimes Q_l\bigr)=P_k\,\operatorname{Tr}(Q_l)=P_k .
$$

**The sum of corners.** Applying $\operatorname{Tr}_B$ to the expansion and using the displayed value,

$$
\operatorname{Tr}_B(\rho)=\sum_{k,m}\Bigl(\sum_l\rho_{kl,ml}\Bigr)P_k ,
$$

which is the same element as $\sum_l(1\otimes Q_l)\rho(1\otimes Q_l)$, since that sum kills every term with $l\ne n$ and leaves the diagonal ones with coefficient one. **The two expressions are the same map written twice**: once as a trace and once as a finite sum of conjugations.

**Why this is worth writing.** The trace is basis-free and says nothing about a family. The sum is a statement about the register: *the reduction is what remains when one family's labels are summed over and forgotten.* The second form is the one that generalises — to a subsystem that is a summand of a coarse idempotent, to a chain in which the discarded part is a block of sites, and to the sector question below.

## The Count

**The parameters.** A joint state has $d_A^{2}d_B^{2}-1$ real parameters; its reduction has $d_A^{2}-1$; the discarded set therefore has

$$
\bigl(d_A^{2}d_B^{2}-1\bigr)-\bigl(d_A^{2}-1\bigr)=d_A^{2}\bigl(d_B^{2}-1\bigr)
$$

real parameters. The formula is exact and it is the one the corpus quotes case by case.

| $d_A$ | $d_B$ | corners | kept | discarded |
| ---:|---:|---:|---:|---:|
| $2$ | $2$ | $4$ | $3$ | $12$ |
| $2$ | $4$ | $8$ | $3$ | $30$ |
| $4$ | $4$ | $16$ | $15$ | $240$ |

**The reading.** At two qubits the reduction keeps three numbers and discards twelve: three for the marginal of $B$ and nine correlations, which is the decomposition of the parent article. The count says that the discarded part is not "noise" but a structured object of dimension $d_A^{2}(d_B^{2}-1)$, and at $d_A=d_B=4$ it is larger than the kept part by a factor of sixteen.

**The limiting case.** At $d_B=1$ the formula gives zero, and correctly: a reduction over a one-dimensional factor is the identity.

## Why the Sum Is Blind

**Three invariances of the sum.** The map $\rho\mapsto\sum_l(1\otimes Q_l)\rho(1\otimes Q_l)$ is unchanged if

- the labels are permuted, $Q_l\mapsto Q_{\pi(l)}$ for any $\pi$;
- the idempotents are replaced by $Q_l'=UQ_lU^{-1}$ for $U$ unitary on $B$ — because $\{Q_l'\}$ is another complete family and the sum over a complete family is the same map;
- the family is replaced by any other complete family, since the sum is the trace.

**The consequence for the sector.** A per-subsystem sector label would have to be a function of the corner *and* of its sign. The sum is a sum over the second index, so it is constant on the orbits of the permutation group and blind to any sign attached to a corner separately. This is the mechanism behind the corpus's statement that the reduction is insensitive to the sector structure: the blindness is not an accident of the trace, it is the symmetry of a sum over a family.

**What is not blind.** The *first* family is not summed. Any question asked with the $A$-family — a measurement of $A$ in that basis, a conditional state, a probability — sees the corner labels $k$ and is not blind. The asymmetry of the reduction is exactly the asymmetry between the kept and the discarded factor, written as "sum over the second index and not the first".

## What It Buys

**Two consequences, each used in the corpus.**

1. **Composition without elements.** Because the reduction is a sum of corners, it is defined by the algebra and the families alone: no vector, no inner product, no choice of representative. This is what allows the parent article to state the reduction inside $\mathbb{B}^{\otimes n}$ and to read it as a Peirce operation.
2. **The chain.** For a chain of $N$ sites the discarded part is a block of sites and the reduction is the sum of the corners of that block's family. The count of the discarded parameters is $d_A^{2}(d_B^{2}-1)$ with $d_A=2^{m}$ and $d_B=2^{N-m}$ for a block of $m$ sites in a chain of $N$. This is a count of the *partition*: it depends on the dimensions of both sides, and it grows like $4^{N}$ while the boundary is fixed. It is not the area law, whose object is the entropy and whose bound is $S_A\le\lvert\partial A\rvert\ln2$; the two counts must not be conflated.

## Limits

The article is an identity and a count. It does not treat the conditional states, the measurement postulates, or the entropy; those are statements about the reduced element and belong to the articles that use them. It also does not claim that the sum form is more fundamental than the trace: the trace is the invariant definition, and the sum is the same map read in a family.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\{P_k\}$, $\{Q_l\}$ | complete families of rank-one idempotents on $A$, $B$ |
| $d_A,d_B$ | the degrees, so $d_Ad_B$ is the degree of the joint algebra |
| $\operatorname{Tr}_B$ | the partial trace over the second factor |
| $\sum_l(1\otimes Q_l)\rho(1\otimes Q_l)$ | the reduction as a sum of corners |
| $d_A^{2}(d_B^{2}-1)$ | the number of real parameters the reduction discards |

## Further Reading

- [The Register Is a Peirce Family](the-register-is-a-peirce-family.html). The family, its values and its lines.
- [The Index Is the Tensor Factor](the-index-is-the-tensor-factor.html). Why the joint algebra has degree $d_Ad_B$.
- [The Peirce Decomposition in $n$ Dimensions](the-peirce-decomposition-in-n-dimensions.html). The corners and their multiplication.
- [Bipartite Entanglement: Schmidt Decomposition, Reduced States and the Cut Bound](bipartite-entanglement-schmidt-decomposition-and-reduced-states.html). The arbitrary-dimension partial trace, the Schmidt decomposition and the spectra of the two reductions.
