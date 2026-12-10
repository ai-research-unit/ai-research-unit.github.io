# __Five Quartics and Three Cubics Above $M_{\mathrm{VR}}$: What a $4\times4$ Matrix Admits and a Doublet Does Not (simplified)__

----> <a href="../articles_physics/five-quartics-and-three-cubics-above-m-c-what-a-four-by-four-matrix-admits.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A Hermitian $4\times4$ scalar has eleven invariant monomials at degree four or below — $1,2,3,5$ at degrees $1$ to $4$, summing to $11$ — where a doublet has two, and that factor of five and a half is the whole reason this phase's census is not shorter than the broken phase's.

## The Load-Bearing Ideas

### 1. The partition count, which is a theorem and not a choice

| degree | partitions into $\le4$ parts | count |
|---|---|---|
| $1$ | $1$ | $1$ |
| $2$ | $2$; $1+1$ | $2$ |
| $3$ | $3$; $2+1$; $1+1+1$ | $3$ |
| $4$ | $4$; $3+1$; $2+2$; $2+1+1$; $1+1+1+1$ | $5$ |

An invariant is a product of traces, $\operatorname{tr}(\Xi^{k_1})\cdots\operatorname{tr}(\Xi^{k_r})$ with $k_1+\dots+k_r=d$; Cayley–Hamilton makes $\operatorname{tr}\Xi^k$ independent only for $k\le4$, so each part is at most $4$, and since $d\le4$ no part exceeds $d$ anyway — the monomials are the partitions of $d$ into at most four parts, and the count is the table. The count is the Hilbert series of the invariant ring of a $4\times4$ Hermitian matrix under $\mathrm{U}(4)$ conjugation, and $1,2,3,5$ is its coefficient sequence up to degree four.

### 2. The eleven, named: four written and seven zeros

| degree | monomials | coefficient |
|---|---|---|
| $1$ | $\operatorname{tr}\Xi$ | $c$ (declared zero) |
| $2$ | $\operatorname{tr}\Xi^2$; $(\operatorname{tr}\Xi)^2$ | $\mu_{\Xi}$; $\mu_s$ |
| $3$ | $\operatorname{tr}\Xi^3$; $\operatorname{tr}\Xi^2\operatorname{tr}\Xi$; $(\operatorname{tr}\Xi)^3$ | $c_1,c_2,c_3$ (declared zero) |
| $4$ | $\operatorname{tr}\Xi^4$; $\operatorname{tr}\Xi^3\operatorname{tr}\Xi$; $(\operatorname{tr}\Xi^2)^2$; $\operatorname{tr}\Xi^2(\operatorname{tr}\Xi)^2$; $(\operatorname{tr}\Xi)^4$ | $\lambda_1$–$\lambda_4$ and $\lambda_5$ (the fifth declared zero) |

The four quartics are $\operatorname{tr}\Xi^4$, $(\operatorname{tr}\Xi^2)^2$, $\operatorname{tr}\Xi^2(\operatorname{tr}\Xi)^2$ and $(\operatorname{tr}\Xi)^4$; the fifth, $\operatorname{tr}\Xi^3\operatorname{tr}\Xi$, is row $17$ with a zero coefficient.

The linear term is forced to zero and not declared: a symmetric vacuum at $\Xi=0$ requires the gradient to vanish there, and $\partial_{\Xi}\operatorname{tr}\Xi=\mathbb{1}\ne0$, so $c=0$ follows from the vacuum and not from a convention — which is why row $13$'s warrant reads "forced" and rows $14$–$17$'s read "declared".

### 3. Why the cubics are declared zero: evenness

$$
\Xi\to-\Xi:\qquad \operatorname{tr}\Xi^3\to-\operatorname{tr}\Xi^3,\qquad \operatorname{tr}\Xi^3\operatorname{tr}\Xi\to-\operatorname{tr}\Xi^3\operatorname{tr}\Xi .
$$

A potential even under $\Xi\to-\Xi$ excludes all three cubics and the fifth quartic at once, and the reason is not aesthetic: a $\mathbb{Z}_2$ on the scalar is what keeps the symmetric point a minimum with no cubic instability, and it is the same discrete symmetry that leaves the scalar sector with no cubic counterterm. "A potential with only quartics" is therefore a potential with a discrete symmetry, and the census says so rather than presenting the zeros as a minimality principle. The fifth quartic is a separate declaration: evenness does remove $\operatorname{tr}\Xi^3\operatorname{tr}\Xi$ because $\operatorname{tr}\Xi^3$ is odd, but the corpus declares it zero separately because a reader might restore the even symmetry and keep it.

### 4. What a doublet admits and this does not

| object | degree $2$ | degree $4$ | total to degree $4$ |
|---|---|---|---|
| doublet | $1$ | $1$ | $2$ |
| $4\times4$ Hermitian | $2$ | $5$ | $7$ (plus $1$ and $3$ at degrees $1$ and $3$) |

The difference is the number of independent traces: a doublet's invariant is one real number $\Xi_{\mathrm{Hig}}^{\dagger}\Xi_{\mathrm{Hig}}$, while a matrix's invariants are traces of powers and there are as many as there are partitions. This is why eleven of the nineteen candidates are scalar monomials: the scalar is not a bigger version of a doublet but a different kind of object with a richer invariant ring, and the census's size follows from that and not from adding fields.

### 5. Boundedness is a condition on values, not on admissibility

$$
\lambda_1+\lambda_2\ge0,\qquad \lambda_1+4\lambda_2\ge0,
$$

from $\tfrac14x^2\le s_2\le x^2$, where $s_2=\operatorname{tr}\Xi^2$ and $x=\operatorname{tr}\Xi$, the two binding directions being the identity and a single entry. A structure is admissible whether or not its coefficient keeps the potential bounded, so boundedness is checked on the values and not on the list.

## Five-Sentence Summary

1. The invariant monomials are products of traces indexed by partitions of the degree into at most four parts, giving $1,2,3,5$ and eleven in all.
2. The eleven are one linear, two quadratic, three cubic and five quartic, of which four quartics are written and seven coefficients are zero.
3. The linear term is forced to zero because $\partial_{\Xi}\operatorname{tr}\Xi=\mathbb{1}\ne0$ at a symmetric vacuum, while the cubics and the fifth quartic are declared zero.
4. Evenness under $\Xi\to-\Xi$ is the discrete symmetry behind those declarations, keeping the symmetric point a minimum and the scalar sector free of cubic counterterms.
5. A doublet has two monomials to this matrix's eleven because a doublet has one invariant and a matrix has as many traces as there are partitions, and boundedness is a condition on the values rather than on the list.

## One-Sentence Version

Eleven monomials, four written quartics and seven zeros: the invariant ring of a $4\times4$ Hermitian matrix has partition counts $1,2,3,5$, and a doublet's two monomials are five and a half times fewer for exactly that reason.

## What This Simplification Omits

- The checks list of seven items, the summary, and the notation table and further reading.

Kept: the partition table with all parts; the Cayley–Hamilton bound; the Hilbert-series remark; the named eleven with every coefficient; the forced linear term; the evenness argument with its $\mathbb{Z}_2$ reading and the fifth-quartic remark; the doublet comparison table; and both boundedness inequalities with their derivation range.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
