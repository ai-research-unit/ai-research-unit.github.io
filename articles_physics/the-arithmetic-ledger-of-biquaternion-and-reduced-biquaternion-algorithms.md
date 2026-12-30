# __The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms__

----> <a href="../articles_physics_simplified/the-arithmetic-ledger-of-biquaternion-and-reduced-biquaternion-algorithms_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Every technological article in this corpus that uses the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ or the reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ compares its algorithm against a standard baseline. This article fixes the ledger of the comparison: what is counted (real multiplications, real additions, real storage), what the baselines are, and what the counts are for one product, one inverse and one transform step in each algebra and in each baseline.

The two isomorphisms are the baselines and they cannot be avoided. $\mathbb{B}\cong M_2(\mathbb{C})$ (the complex $2\times2$ matrices), and $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\oplus\mathbb{C}$ (the pairs of complex numbers in the idempotent coordinates, *Introduction to the Algebra of the Reduced Biquaternions*; *The Peirce Basis of the Reduced Biquaternion Algebra*). A biquaternion product is a $2\times2$ complex matrix product; a reduced-biquaternion product is a pair of complex products. **The algebra can therefore buy a smaller working array, a shared parametrisation or a packing. It cannot buy an asymptotic speedup of a general algorithm**, because a general algorithm in the algebra is the general algorithm of the complex image.

The biquaternion row of the ledger is quoted from *The Computational Cost of Biquaternion Arithmetic* (the naive $64$ real multiplications, the bilinear reduction to $24$, the matrix-valued case, the block structure of the complex image); the reduced-biquaternion row, the storage row and the zero-divisor row are computed here.

## What Is Counted, and the Two Baselines

**Definition.** The **count** of an algorithm is the triple $(M,A,S)$ of the numbers of real multiplications, real additions and real scalars stored, for one execution on one data record, with the constant terms dropped and the complex multiplications counted in both of their standard forms:

- **naive**: $(a+bi)(c+di) = (ac-bd) + (ad+bc)i$, $4$ real multiplications, $2$ real additions;
- **Gauss**: $ac$, $bd$, $(a+b)(c+d)$ give $3$ real multiplications and $5$ real additions.

Every count below is one of the two; an article that claims an advantage quotes which.

**The two baselines.** By the two isomorphisms, the cheapest standard carrier of the same data is

| algebra | carrier | real storage | product |
|---|---|---|---|
| $\mathbb{B}$ | $M_2(\mathbb{C})$: four complex entries | $8$ | $2\times2$ complex matrix product |
| $\mathbb{B}_{\mathrm{red}}$ | $\mathbb{C}\times\mathbb{C}$: two complex entries | $4$ | two complex products, componentwise |
| $\mathbb{H}$ | four real coordinates | $4$ | eight products, quaternion rule |

The idempotent coordinates are the map $\breve Q = Q_t+Q_r\vec u_{\mathrm r}\mapsto(Q_+,Q_-)=(Q_t-iQ_r,\;Q_t+iQ_r)$, of cost $2$ complex additions (in the real form, $4$ additions and no multiplication) and its inverse $Q_t=\tfrac12(Q_++Q_-)$, $Q_r=\tfrac1{2i}(Q_+-Q_-)$, of cost $4$ real additions and two shifts by one bit; neither introduces a multiplication into the ledger.

## The Ledger of One Product

**Proposition (the product counts).**

| algebra and representation | multiplications | additions | note |
|---|---|---|---|
| $\mathbb{H}$, four real coordinates | $16$ | $12$ | the naive quaternion rule |
| $\mathbb{B}$, eight real coordinates | $64$ | $56$ | $8$ outputs, $8$ products each |
| $\mathbb{B}$, as $M_2(\mathbb{C})$, complex naive | $32$ | $24$ | $8$ complex products, $4$ complex additions |
| $\mathbb{B}$, as $M_2(\mathbb{C})$, Gauss | $24$ | $48$ | the bilinear reduction of the cost article |
| $\mathbb{B}_{\mathrm{red}}$, four real coordinates, naive | $16$ | $12$ | $(Q_t+Q_r\vec u_{\mathrm r})(S_t+S_r\vec u_{\mathrm r})$: four complex products, two complex sums |
| $\mathbb{B}_{\mathrm{red}}$, Karatsuba in $(Q_t,Q_r)$ | $12$ | $16$ | three complex products, $4+2+4$ complex adds ($8+4+8$ real) |
| $\mathbb{B}_{\mathrm{red}}$, idempotent coordinates, naive | $8$ | $4$ | two complex products |
| $\mathbb{B}_{\mathrm{red}}$, idempotent coordinates, Gauss | $6$ | $10$ | two complex products with Gauss's rule |

*Proof.* The counts are the definitions: a complex product is $4$ real products and $2$ sums $(ac-bd,\;ad+bc)$ or $3$ real products and $5$ sums $(ac,\;bd,\;(a+b)(c+d))$; a complex sum is two real sums. For the $2\times2$ matrix product, each of the four entries is the sum of two complex products: $8$ complex products and $4$ complex additions. For $\mathbb{B}_{\mathrm{red}}$ in $(Q_t,Q_r)$, the product is $(Q_tS_t-Q_rS_r)+(Q_tS_r+Q_rS_t)\vec u_{\mathrm r}$: four complex products and two complex sums; the Karatsuba form computes $A=Q_tS_t$, $B=Q_rS_r$, $C=(Q_t+Q_r)(S_t+S_r)$ and assembles $A-B$ and $C-A-B$: three complex products, two complex sums for the inputs, three for the outputs. In the idempotent coordinates the product is componentwise, $(Q_+,Q_-)(S_+,S_-)=(Q_+S_+,Q_-S_-)$: two complex products and no output sum.

**Corollary (the multiplication order).** One product costs, in real multiplications: $6$ (reduced, idempotent, Gauss) $< 12$ (reduced, Karatsuba) $< 16$ (quaternion, naive) $< 24$ (biquaternion, Gauss) $< 32$ (biquaternion, naive) $< 64$ (biquaternion, real coordinates). The biquaternion product is at best $4$ times the reduced-biquaternion product ($24$ against $6$), and the reduced product in the idempotent coordinates is at best $6/16$ of the quaternion product.

**Remark (the packing, and the absence of more).** In the idempotent coordinates the reduced biquaternion is a pair of complex numbers and the product is the product of the pair; in the matrix coordinates the biquaternion is a complex $2\times2$ matrix and the product is the matrix product. **The algebra leaves no further factor on the table.** An article that claims a speedup beyond the ledger must exhibit the complex image of its algorithm and the count of the image; if the counts agree, the claim is a storage or a packing claim and must be stated as one.

## The Ledger of One Inverse

**Proposition.** If $\breve Q$ is invertible, its inverse in the idempotent coordinates is the pair $(Q_+^{-1},Q_-^{-1})$: two complex inversions, each a modulus squared ($2$ multiplications, $1$ addition), two multiplications by the conjugate and one real division: $6$ real multiplications, $3$ additions and two divisions per inverse, plus the coordinate changes of $8$ additions. For the biquaternion, the inverse is $64$ real multiplications if written in the eight real coordinates (the $8\times8$ solve) or the inverse of a $2\times2$ complex matrix: determinant $2$ complex products and $1$ complex subtraction, adjugate $4$ sign changes, one complex division per entry.

*Proof.* In $\mathbb{C}$, $z^{-1}=\bar z/|z|^2$: $|z|^2$ is $2$ products and $1$ sum, $\bar z$ is a sign change, the division is one real division. In $M_2(\mathbb{C})$, the inverse is $\operatorname{adj}(A)/\det(A)$ by Cramer. The $8\times8$ real solve is the same map in the real coordinates; the cost article quotes it.

**Proposition (the zero-divisor price).** The non-invertible elements of $\mathbb{B}_{\mathrm{red}}$ are the two punctured complex lines $\{(0,Q_-)\}\cup\{(Q_+,0)\}$ of real dimension $2$ each; the non-invertible elements of $\mathbb{B}$ are the singular $2\times2$ complex matrices, $\det=0$, of real dimension $4$ inside the real dimension $8$. **A division, an inversion, or a step that divides by a computed element must test the criterion first**: the reduced criterion is $Q_+\neq0$ and $Q_-\neq0$ ($4$ real comparisons), the biquaternion criterion is $\det M\neq0$ ($2$ complex products, $1$ subtraction, $1$ comparison).

*Proof.* Invertibility in $\mathbb{C}\times\mathbb{C}$ is the non-vanishing of both components; in $M_2(\mathbb{C})$ it is the non-vanishing of the determinant. The dimensions are the dimensions of the zero sets of the defining functions in the real vector spaces of the given dimensions.

## The Ledger of One Transform Step

**Proposition (the transform).** A hypercomplex transform step is a linear combination $\sum_k \omega_k x_k$ with the kernel $\omega_k$ in the algebra. One term costs one algebra product: $6$ multiplications in the reduced case (idempotent, Gauss), $24$ in the biquaternion matrix form (Gauss). Representing the transform as a complex matrix and applying it in the complex image costs one complex matrix-vector product and gives the same real count; the algebra form carries the same product as its algebra product. In the reduced case the transform splits into two complex transforms on the two idempotent channels: **a reduced-biquaternion FFT is two complex FFTs and no more**, and the idempotent coordinate change is $4$ additions per element.

*Proof.* The transform is linear over the base field, and the isomorphism $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\oplus\mathbb{C}$ is an algebra isomorphism, so it intertwines the convolution defined by the transform with the componentwise convolution of the two complex channels; the counts are the product counts above multiplied by the number of terms.

## The Worked Ledger

For one product, one inverse and one transform step of length $8$, with the multiplications counted and the Gauss and naive forms labelled:

| operation | $\mathbb{H}$ | $\mathbb{B}_{\mathrm{red}}$ (idempotent, Gauss) | $\mathbb{B}$ ($M_2(\mathbb{C})$, Gauss) |
|---|---|---|---|
| one product (mults) | $16$ | $6$ | $24$ |
| one product (adds) | $12$ | $10$ | $48$ |
| one inverse (mults) | $4+1$ div | $6+2$ div | $8+1$ div |
| one transform step, length $8$ (mults) | $128$ | $48$ | $192$ |
| storage | $4$ | $4$ | $8$ |

The transform row is the product row times eight. The inverse row counts the multiplication part only and states the divisions; in the biquaternion case the inverse is the $2\times2$ matrix inverse ($8$ complex multiplications in the determinant and adjugate step with the Gauss rule: $2\times3+2\times1 = 8$). Every number in the table is reproduced by the arithmetic above; none is a measurement.

## The Rule for a Technological Article

**The claims a technological article may make from this ledger.**

1. A **storage claim**: an object of $8$ real numbers in $\mathbb{B}$ is a $2\times2$ complex matrix; an object of $4$ real numbers in $\mathbb{B}_{\mathrm{red}}$ is a pair of complex numbers. Quoting the storage is always legitimate.
2. A **packing claim**: one slot of a tensor or one channel of a signal carries the four or eight components coherently; the data enters and leaves the algebra through one object and not through four or eight arrays.
3. A **cost claim**, only with the count quoted in the $(M,A,S)$ triple and the baseline named.
4. **Not a complexity claim.** The algebra is isomorphic to a complex matrix algebra; no algorithm over it can beat the complex algorithm by more than the ledger shows.
5. **Not a hardness claim.** An isomorphism carries no hardness assumption; the cryptography of *Quaternion and Reduced-Biquaternion Cryptography* is the case in point.
6. **Not a division whose denominator may be a zero divisor.** The guard is stated with the criterion of the proposition above.

**The non-claims.** The ledger does not say that the algebra is useless: it says exactly what it is worth, and a packing claim is a real claim. It does not say that all costs are equal: the multiplication column varies by a factor $64/6$, and the additions by a factor $48/10$. It does not compare against a computer's instruction set: the real counts are the portability-free comparison, and the block structure of the complex image is the form in which the cost article makes the same statement.

## Summary

The ledger counts real multiplications, additions and storage. The baselines are $\mathbb{B}\cong M_2(\mathbb{C})$ and $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\oplus\mathbb{C}$. One product: $16$ multiplications ($12$ additions) in the quaternion algebra; $64$ ($56$) in the biquaternion in real coordinates, $32$ ($24$) in the complex naive form and $24$ ($48$) in the Gauss form; $16$ ($12$) in the reduced algebra in real coordinates, $12$ ($16$) by Karatsuba and $6$ ($10$) in the idempotent coordinates with Gauss's rule. One inverse: $6$ multiplications and two divisions for $\mathbb{B}_{\mathrm{red}}$, a $2\times2$ complex inverse for $\mathbb{B}$; the zero-divisor sets are the two punctured complex lines for $\mathbb{B}_{\mathrm{red}}$ and the singular complex matrices for $\mathbb{B}$. One transform step of length $8$: $128$, $48$, $192$ multiplications. **The algebra buys storage and packing, not an asymptotic speedup.**

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The biquaternion algebra, eight real dimensions, $\cong M_2(\mathbb{C})$ |
| $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ | The reduced biquaternion algebra, four real dimensions, $\cong\mathbb{C}\times\mathbb{C}$ |
| $\breve Q=Q_t+Q_r\vec u_{\mathrm r}$ | The reduced biquaternion in $(Q_t,Q_r)$ coordinates |
| $Q_+=Q_t-iQ_r$, $Q_-=Q_t+iQ_r$ | The idempotent coordinates |
| $(M,A,S)$ | The count: real multiplications, additions, storage |
| $\mathbb{H}$ | The quaternion algebra, four real dimensions |

## Further Reading

- *The Computational Cost of Biquaternion Arithmetic* (this corpus): the naive $64$-multiplication biquaternion product, the bilinear reduction to $24$, the block structure of the complex image and the benchmarks.
- *Introduction to the Algebra of the Reduced Biquaternions* and *The Peirce Basis of the Reduced Biquaternion Algebra* (this corpus): the reduced algebra and its idempotent coordinates.
- D. E. Knuth, *The Art of Computer Programming*, vol. 2: *Seminumerical Algorithms*, 3rd ed., Addison-Wesley, 1997, §4.3.3 and §4.6.4: the multiplication counts of arithmetic and the bilinear and Karatsuba forms.
- R. E. Blahut, *Fast Algorithms for Signal Processing*, Cambridge University Press, 2010: the transform counts and the complex-FFT baseline.
- S. G. Johnson and M. Frigo, "A modified split-radix FFT with fewer arithmetic operations", *IEEE Transactions on Signal Processing* **55** (2007) 111–119: the reference count for the complex transform.
