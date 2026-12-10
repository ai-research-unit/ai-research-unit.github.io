# __The Spin-$\tfrac32$ Carrier and the Rank Strata at $n=4$__

## Introduction

**The subject.** The rank of an operator is the rank of the corresponding matrix, and the five possible values define five strata of the operator space. The article computes the strata, identifies the pure operators with the rank-one stratum, and locates the strata of the ideals.

**The order of the article.** The first section fixes the rank of an operator. The second describes the five strata and their dimensions. The third treats the pure stratum and the Segre cone. The fourth locates the strata of the ideals and of the carriers. The fifth draws the boundary.

**It assumes** *The Fierz–Kofink Identities and the Classification of the Operators at $n=4$* and *The Left Ideals and the Image of a Left Multiplication at $n=4$*. The row at order two is *The Spin-Half Biquaternion Space and the Sectors of N and Spectral Regularity*.

**The result in one line.** The operator space has five rank strata, of ranks $0,1,2,3,4$, and the rank-one stratum is the Segre cone of the pair of carrier spaces, of dimension seven.

**Boundaries.** The article treats the rank stratification of the whole operator space; the rank strata inside a single carrier are the subjects of the carrier articles.

## The Rank of an Operator

**Proposition.** The rank of the operator $X$ is the dimension of its image, and it is invariant under the conjugation action and unchanged by multiplying $X$ on either side by invertible operators.

*Proof.* The rank of a matrix is the dimension of its image; conjugation by invertible matrices preserves the dimension of the image.

**Corollary.** The rank takes the five values $0,1,2,3,4$, and the value four is an open condition.

*Proof.* The rank is at most four; the invertible matrices form an open set.

**Corollary.** The rank of a rank-one operator $Ξ_{\mathrm{wfn}}\bar\chi^{\dagger}$ is one for nonzero factors and zero otherwise.

*Proof.* A nonzero product of a column and a row has a one-dimensional image.

**The reading.** The rank is the first invariant of an operator, coarser than the Jordan type and finer than the vanishing of the determinant.

## The Five Strata

**Proposition.** The stratum of rank $r$ has dimension $16-(4-r)^{2}$: the values are $0$, $7$, $12$, $15$ and $16$ for $r=0,1,2,3,4$.

*Proof.* A matrix of rank $r$ is the product of a $4\times r$ matrix of full column rank and an $r\times4$ matrix of full row rank, which gives $4r+r4-r^{2}=8r-r^{2}$ parameters; $8-1=7$, $16-4=12$, $24-9=15$, $32-16=16$.

**Corollary.** The strata have dimensions $0,7,12,15,16$, and each stratum is the closure of the next.

*Proof.* The dimension formula and the semicontinuity of the rank.

**Corollary.** The stratum of rank at most one has dimension seven, and it is the determinantal variety of the algebra.

*Proof.* The rank-one stratum has dimension seven and its closure adds the origin.

**The reading.** The dimensions $0,7,12,15,16$ are the sizes of the determinantal varieties, and the rank-one variety is the smallest nontrivial one.

## The Pure Stratum

**Proposition.** The rank-one stratum is the image of the Segre map $\mathbb{P}^{3}\times\mathbb{P}^{3}\to\mathbb{P}^{15}$, of dimension six in projective space, and it is the union of the minimal left ideals.

*Proof.* A rank-one matrix is $Ξ_{\mathrm{wfn}}\bar\chi^{\dagger}$ with both factors nonzero, and the pair is determined up to a common scalar; the image of the Segre map has dimension $3+3=6$.

**Corollary.** The pure operators are the intersections of a minimal left ideal with a minimal right ideal, and each is a single point of the Segre variety.

*Proof.* The intersection of the ideal and the coideal is the line spanned by the operator.

**Corollary.** The rank-one stratum is not invariant under the copy, but it is a union of orbits.

*Proof.* The group acts on both factors, so it preserves the Segre variety and moves points along it.

**The reading.** The pure operators form the smallest stratum and the one closest to the carrier description.

## The Ideals and the Carriers

**Proposition.** Every minimal left ideal consists of operators of rank at most one, so it lies in the closure of the pure stratum.

*Proof.* The elements of the ideal are $Ξ_{\mathrm{wfn}}\bar\chi^{\dagger}$ for fixed $\bar\chi$, of rank one or zero.

**Corollary.** The intersection of a carrier with the rank-one stratum is nonempty for $V_3$ and empty for $V_0$.

*Proof.* $V_0$ consists of scalars, of rank four or zero; $V_3$ contains a rank-one matrix, as the weight basis shows.

**Corollary.** The rank strata cut each carrier into pieces, and the pieces are not invariant.

*Proof.* The rank is preserved by conjugation, so the pieces are unions of orbits, and a carrier is a union of orbits of different ranks.

**The reading.** The rank stratification and the carrier decomposition are transverse: the ideals are fibres of the first, the carriers are pieces of the second.

## The Boundary

**Against the classification article.** That article gives the five types; this one gives their dimensions and their geometry.

**Against the carrier rank articles.** Those articles compute the ranks inside a single carrier; this one treats the whole space.

**Against the ideal article.** The ideals are entirely inside the rank-one closure, which is why they are the natural home of the pure operators.

## The Rank and the Squaring

**Proposition.** The rank of an operator is one and its square is a nonzero multiple of itself, so the rank-one operators are exactly the nonzero elements whose square lies in their own line.

*Proof.* An operator is $Ξ_{\mathrm{wfn}}\bar\chi^{\dagger}$; its square is $Ξ_{\mathrm{wfn}}(\bar\chi^{\dagger}Ξ_{\mathrm{wfn}})\bar\chi^{\dagger}$, which is the pairing times the operator, and the pairing is nonzero for a pair of nonzero carrier elements.

**Corollary.** The nonzero operators form a single orbit under the product of the two special linear actions, and the orbit is the complement of the zero operator.

*Proof.* The two carrier elements may be brought to any prescribed pair of vectors by the two actions.

**Corollary.** The zero operator is the only operator of rank zero, and it is the only one whose square vanishes.

*Proof.* The square of a nonzero operator does not vanish.

**The reading.** The operator space is the set of rank-one matrices, and the rank strata of the whole algebra meet it only in the ranks zero and one; the elements of the intermediate ranks are sums of several operators.

## The Rank and the Fierz Identity

**The identity for the square.** The square of a rank-one operator is the operator times the pairing of its factors, and the identity is the Fierz identity at this order; it shows that the rank-one elements are the idempotents up to scale, and that the scale is the pairing.

**The trace of the square.** The trace of the square of a rank-one operator is the square of the pairing, and the trace is also the sum of the squared eigenvalues, which are the pairing and three zeros; the two computations agree, and the agreement is a check of the Fierz identity.

**The rank and the pairing.** An operator is zero exactly when one of its factors is zero, because the factors are nonzero carrier elements and their product cannot vanish; the rank therefore drops to zero only at the origin, and the pairing vanishes exactly when the two factors are orthogonal.

**The reading.** The Fierz identity is the algebraic form of the rank-one condition, and the pairing is the scalar that the identity produces.

## Summary

The rank of an operator takes the five values zero to four, and the stratum of rank $r$ has dimension $16-(4-r)^{2}$, that is $0,7,12,15,16$. The stratum of rank at most one is the determinantal variety, of dimension seven, and the pure stratum is the Segre variety of dimension six in projective space.

The minimal left ideals consist of rank-one operators and lie in the closure of the pure stratum; the carriers meet the strata in pieces that are not invariant.


**The place in the corpus.** The rank-one elements of the operator space are the meeting point of the left and right structures: they are the pure operators of the module, the rank-one matrices of the algebra, and the elements of the minimal left ideals, and the three descriptions coincide exactly at rank one.
## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\operatorname{rank}X$ | the rank of an operator |
| $16-(4-r)^{2}$ | the dimension of the stratum of rank $r$ |
| $\mathbb{P}^{3}\times\mathbb{P}^{3}$ | the Segre parametrisation |
| $7$ | the dimension of the rank-one variety |

## Further Reading

- [The Fierz–Kofink Identities and the Classification of the Operators at $n=4$](the-fierz-kofink-identities-and-the-classification-of-the-operators-at-n-4.html), for the classification.
- [The Spin-$\tfrac32$ Carrier and the Minimal Left Ideals](the-spin-three-halves-carrier-and-the-minimal-left-ideals-at-n-4.html), for the ideals.
- [The Spin-$\tfrac32$ Carrier and the Spectral Strata at $n=4$](the-spin-three-halves-carrier-and-the-spectral-strata-at-n-4.html), for the spectrum.
- The Spin-Half Biquaternion Space and the Sectors of N and Spectral Regularity, for the row at order two.
- [The Left Ideals and the Image of a Left Multiplication at $n=4$](the-left-ideals-and-the-image-of-a-left-multiplication-at-n-4.html), for the rank law.
