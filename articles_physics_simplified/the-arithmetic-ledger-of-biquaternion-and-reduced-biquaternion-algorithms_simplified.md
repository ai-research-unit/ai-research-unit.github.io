# __The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms (simplified)__

----> <a href="../articles_physics/the-arithmetic-ledger-of-biquaternion-and-reduced-biquaternion-algorithms.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every comparison against a baseline is a triple $(M,A,S)$ of real multiplications, real additions and real storage, and the baselines are forced by the two isomorphisms: $\mathbb{B}\cong M_2(\mathbb{C})$ and $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\times\mathbb{C}$. One product costs $16$ real multiplications in the quaternion algebra, $24$ in the biquaternion Gauss form and $6$ in the reduced-biquaternion idempotent Gauss form; the algebra therefore buys storage and packing, never an asymptotic speedup.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ the biquaternion algebra ($8$ real dimensions); $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ the reduced biquaternion algebra ($4$ real dimensions); $\breve Q=Q_t+Q_r\vec u_{\mathrm r}$ the reduced element in $(Q_t,Q_r)$ coordinates; $Q_+=Q_t-iQ_r$, $Q_-=Q_t+iQ_r$ the idempotent coordinates; $(M,A,S)$ the count triple; $\mathbb{H}$ the quaternion algebra.

## The Load-Bearing Ideas

### 1. What is counted

Real multiplications, real additions, real storage for one execution, with complex products counted in the naive form ($4$ mults, $2$ adds) or Gauss's form ($3$ mults, $5$ adds). The complex $2\times2$ matrix product is $8$ complex products and $4$ complex additions; the pair of complex numbers is $2$ complex products and no output sum; the quaternion product in four real coordinates is $16$ real mults and $12$ adds; $8$ real coordinates give $64$ mults and $56$ adds.

### 2. The product ledger

| algebra, representation | multiplications | additions |
|---|---|---|
| $\mathbb{H}$, four real coordinates | $16$ | $12$ |
| $\mathbb{B}$, eight real coordinates | $64$ | $56$ |
| $\mathbb{B}$, $M_2(\mathbb{C})$, complex naive | $32$ | $24$ |
| $\mathbb{B}$, $M_2(\mathbb{C})$, Gauss | $24$ | $48$ |
| $\mathbb{B}_{\mathrm{red}}$, four real coordinates | $16$ | $12$ |
| $\mathbb{B}_{\mathrm{red}}$, Karatsuba in $(Q_t,Q_r)$ | $12$ | $16$ |
| $\mathbb{B}_{\mathrm{red}}$, idempotent coordinates, naive | $8$ | $4$ |
| $\mathbb{B}_{\mathrm{red}}$, idempotent coordinates, Gauss | $6$ | $10$ |

Order in multiplications: $6<12<16<24<32<64$. The biquaternion product is at best $4$ times the reduced product ($24$ against $6$); the reduced product is at best $6/16$ of the quaternion product. The idempotent coordinate change is $4$ additions and a shift, no multiplication.

### 3. The inverse and the zero-divisor guard

The inverse in $\mathbb{B}_{\mathrm{red}}$ is $(Q_+^{-1},Q_-^{-1})$: $6$ multiplications, $3$ additions, two divisions; in $\mathbb{B}$ it is the $2\times2$ complex inverse ($\det$: $2$ complex products, $8$ complex products in the determinant-and-adjugate step in the complex naive form). The non-invertible elements are the two punctured complex lines $\{(0,Q_-)\}\cup\{(Q_+,0)\}$ of real dimension $2$ in $\mathbb{B}_{\mathrm{red}}$, and the singular complex matrices ($\det=0$, real dimension $4$) in $\mathbb{B}$. The guard: $Q_+\neq0$ and $Q_-\neq0$ for the reduced case, $\det M\neq0$ for the biquaternion case.

### 4. The transform and the worked ledger

A transform step is a sum of kernel-times-element terms: $8$ terms of length $8$ cost $128$, $48$, $192$ multiplications in $\mathbb{H}$, $\mathbb{B}_{\mathrm{red}}$ (idempotent, Gauss) and $\mathbb{B}$ ($M_2(\mathbb{C})$, Gauss) respectively; a reduced-biquaternion FFT is two complex FFTs and no more.

| operation | $\mathbb{H}$ | $\mathbb{B}_{\mathrm{red}}$ | $\mathbb{B}$ |
|---|---|---|---|
| product (mults) | $16$ | $6$ | $24$ |
| product (adds) | $12$ | $10$ | $48$ |
| inverse (mults) | $4+1$ div | $6+2$ div | $8+1$ div |
| transform length $8$ (mults) | $128$ | $48$ | $192$ |
| storage | $4$ | $4$ | $8$ |

### 5. The rule for a claim

A storage claim, a packing claim and a cost claim with the triple are legitimate; a complexity claim is not, because the algebra is isomorphic to a complex matrix algebra; a hardness claim is not, because an isomorphism carries no hardness assumption; a division by an untested element is not, because of the zero-divisor guard.

## What the Article Does Not Claim

It does not claim the algebra is useless: the packing claim is a real claim. It does not claim all costs are equal: the multiplication column varies by $64/6$ and the additions by $48/10$. It does not claim to compare instruction sets: the real counts are the portable comparison. It does not claim a speedup beyond the ledger: a claim beyond it must exhibit the complex image and its count.

## Five-Sentence Summary

1. The ledger is the triple $(M,A,S)$ of real multiplications, additions and storage, with the baselines $\mathbb{B}\cong M_2(\mathbb{C})$ and $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\times\mathbb{C}$ forced by the isomorphisms.
2. One product costs $16$ multiplications in $\mathbb{H}$, $24$ in $\mathbb{B}$ (Gauss, $M_2(\mathbb{C})$), $6$ in $\mathbb{B}_{\mathrm{red}}$ (Gauss, idempotent coordinates), and the order is $6<12<16<24<32<64$.
3. One inverse costs $6$ multiplications and two divisions in $\mathbb{B}_{\mathrm{red}}$ and a $2\times2$ complex inverse in $\mathbb{B}$; the zero-divisor sets are the two punctured complex lines ($\mathbb{B}_{\mathrm{red}}$) and the singular complex matrices ($\mathbb{B}$).
4. One transform step of length $8$ costs $128$, $48$, $192$ multiplications in $\mathbb{H}$, $\mathbb{B}_{\mathrm{red}}$, $\mathbb{B}$; a reduced transform is two complex transforms.
5. The algebra buys storage and packing, not an asymptotic speedup, and no hardness assumption comes with it.

## One-Sentence Version

The real-multiplication ledger is $6<\tfrac{12}{16}<24<32<64$ for the reduced idempotent, Karatsuba, quaternion, biquaternion Gauss, biquaternion naive and biquaternion real-coordinate products, with the inverses and zero-divisor guard stated, and the algebra buys storage and packing only.

## What This Simplification Omits

- The proofs of the product counts, of the Karatsuba form, of the inverse counts and of the zero-divisor dimensions; the notation table, the further reading and the list of legitimate claims with its reasoning.

Kept: the claim; the symbols; the product and transform tables; the guards; the five sentences with every number.
