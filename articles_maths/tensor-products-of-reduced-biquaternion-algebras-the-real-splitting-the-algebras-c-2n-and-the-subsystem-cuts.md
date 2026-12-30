# __Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras C^{2^n} and the Subsystem Cuts__

## Introduction

The reduced biquaternion algebra is $A=\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$, of complex dimension $2$ and of real dimension $4$; as an $\mathbb R$-algebra it is $\mathbb C[t]/(t^{2}-1)\cong\mathbb C\oplus\mathbb C$, split by the two idempotents $e_\pm$. The tensor product of $n$ copies of $A$ over $\mathbb C$ is the algebra of a **register** of $n$ two-level factors:
$$
A^{\otimes_{\mathbb C} n}\cong\mathbb C^{2^{n}},
$$
the algebra of all functions on the $n$-cube $\{0,1\}^{n}$ (the Boolean cube). This article develops the tensor algebra: the splitting, the corners, the cuts, and the **subsystem structure** attached to the tensor decomposition.

**The results.**
1. **The square of the algebra.** $A\otimes_{\mathbb C}A\cong\mathbb C^{4}$: the four idempotents $f_{\sigma\tau}=e_\sigma\otimes e_\tau$ ($\sigma,\tau\in\{+,-\}$) are orthogonal, $f_{\sigma\tau}f_{\sigma'\tau'}=\delta_{\sigma\sigma'}\delta_{\tau\tau'}f_{\sigma\tau}$, and sum to $1$.
2. **The $n$-fold power.** $A^{\otimes n}\cong\mathbb C^{2^{n}}$: the $2^{n}$ idempotents $f_{\sigma}=e_{\sigma_1}\otimes\dots\otimes e_{\sigma_n}$, $\sigma\in\{0,1\}^{n}$, form the **corner frame**; the algebra is the algebra of functions on the $n$-cube; its dimension is $2^{n}$.
3. **The corners.** A **corner** is an idempotent $f_S$ of the frame (equivalently a subset $S\subset\{1,\dots,n\}$ of factors on which $e_+$ is chosen); the corner $f_\sigma$ has rank $1$ as a linear operator $A^{\otimes n}\to A^{\otimes n}$; the corner algebra $f_\sigma A^{\otimes n}$ is one-dimensional, spanned by $f_\sigma$.
4. **The cuts.** A **cut** is a tensor decomposition $A^{\otimes n}=A^{\otimes S}\otimes A^{\otimes S^{c}}$ along a bipartition $S\sqcup S^{c}=\{1,\dots,n\}$; the cut identifies the algebra of functions on the cube $\{0,1\}^{n}=\{0,1\}^{S}\times\{0,1\}^{S^{c}}$; the number of **unordered** bipartitions with both parts nonempty is $2^{n-1}-1$; the number of ordered bipartitions is $2^{n}-2$.
5. **The trace and the partial trace.** The trace $\operatorname{tr}$ of the regular action on $A^{\otimes n}$ is $2^{n}$ on the identity and $1$ on each corner; the **partial trace** along a cut $S\sqcup S^{c}$ is the linear map $\operatorname{tr}_{S^{c}}\colon A^{\otimes n}\to A^{\otimes S}$ given in the corner coordinates by the sum over the forgotten coordinates:
$$
(\operatorname{tr}_{S^{c}}x)_{\sigma_S}=\sum_{\tau\in\{0,1\}^{S^{c}}}x_{(\sigma_S,\tau)} ;
$$
equivalently $\operatorname{tr}_{S^{c}}(f_{\sigma_S}\otimes f_\tau)=f_{\sigma_S}$ for every $\tau$, and $\operatorname{tr}_{S^{c}}(\mathrm I)=2^{|S^{c}|}\mathrm I_S$.
6. **The diagonal character.** Every element of $A^{\otimes n}$ is diagonal in the corner frame: $x=\sum_\sigma c_\sigma(x)f_\sigma$ with $c_\sigma\colon A^{\otimes n}\to\mathbb C$ the character at the corner; the spectrum of the multiplication by $x$ is $\{c_\sigma(x):\sigma\in\{0,1\}^{n}\}$; $x$ is invertible iff $c_\sigma(x)\neq0$ for all $\sigma$.
7. **The tensor product of the real algebras.** Over $\mathbb R$: $A=\mathbb C\oplus\mathbb C$ has real dimension $4$; $A\otimes_{\mathbb R}A\cong\mathbb C^{8}$ (real dimension $16$); in general $A^{\otimes_{\mathbb R} n}\cong\mathbb C^{2^{2n-1}}$, of real dimension $4^{n}$.
8. **The tensor product is data, not a product.** The isomorphism $A^{\otimes n}\cong\mathbb C^{2^{n}}$ is not canonical: it depends on the choice of the corner frame, i.e. on the $n$ chosen idempotent splittings of the factors; two frames are related by a permutation of the cube, and the automorphism group of the tensor product as a tensor product is the wreath product $\mathbb Z/2\wr S_n$ (the hyperoctahedral group $B_n$).
9. **The cuts and the idempotents.** For each cut $S$ and each corner $t$ of $S^{c}$, the corner $f_{(\sigma_S,t)}$ is a corner of the cut algebra; the cut lattice is the Boolean lattice of subsets of $\{1,\dots,n\}$ modulo complementation.
10. **The comparison with the operator level.** $A^{\otimes n}$ is a commutative semisimple algebra (dimension $2^{n}$); its operator algebra $\operatorname{End}(A^{\otimes n})=M_{2^{n}}(\mathbb C)$ is the operator algebra of an $n$-factor register; the tensor algebra sits in it as the diagonal algebra of dimension $2^{n}$.

**The warning.** "Tensor product" has two meanings here: the tensor product of the algebras $A^{\otimes n}$ (the **state algebra** of the register, commutative, diagonal in the corner frame) and the tensor product of the operator spaces $M_{2^{n}}=M_2^{\otimes n}$ (noncommutative). The cuts exist in both; the corner frame exists only in the first.

**The boundaries.** The algebra: *Reduced Biquaternion Space*; the idempotents: *Complementary Idempotents and the Peirce Decomposition*; the modules: *The Category of Modules over the Reduced Biquaternion Algebra*; the tensor algebra in the states: *Informational-Material Theory on Reduced Biquaternions: The Common Setting*; the registers: *Registers of Two-Level Factors: the Peirce Families and the Partial Trace of a Reduced Register*; the tensor products of the operator spaces: *Tensor Products of the Operator Algebras of the Reduced Biquaternion Algebra*.

**Notation.** $A=\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$; $e_\pm=\Pi_{\mathrm{id},\pm\pm}$ the two idempotents of $A$ (*Reduced Biquaternion Space*); $f_\sigma=e_{\sigma_1}\otimes\dots\otimes e_{\sigma_n}$ for $\sigma\in\{0,1\}^{n}$ ($e_0=e_+$, $e_1=e_-$); $f_\sigma$ orthogonal idempotents, $\sum_\sigma f_\sigma=1$; $S\subset\{1,\dots,n\}$; $\operatorname{tr}_{S^{c}}$ the partial trace; $c_\sigma$ the corner characters.

## The Square of the Algebra

**Theorem ($A\otimes_{\mathbb C}A\cong\mathbb C^{4}$).** The four elements $f_{\sigma\tau}=e_\sigma\otimes e_\tau$ satisfy $f_{\sigma\tau}f_{\sigma'\tau'}=\delta_{\sigma\sigma'}\delta_{\tau\tau'}f_{\sigma\tau}$, $f_{\sigma\tau}^{2}=f_{\sigma\tau}$, and $\sum_{\sigma,\tau}f_{\sigma\tau}=1$; $A\otimes_{\mathbb C}A\cong\mathbb C^{4}$ as a complex algebra, of dimension $4$.

*Proof.* In $A\otimes A$: $(e_\sigma\otimes e_\tau)(e_{\sigma'}\otimes e_{\tau'})=e_\sigma e_{\sigma'}\otimes e_\tau e_{\tau'}=\delta_{\sigma\sigma'}e_\sigma\otimes\delta_{\tau\tau'}e_\tau$; the $f_{\sigma\tau}$ span the $4$-dimensional tensor product (the basis $e_\sigma\otimes e_\tau$ is a basis), and an algebra spanned by orthogonal idempotents summing to $1$ is $\mathbb C^{4}$.

**Corollary (the corner frame of the square).** The four corners of $A\otimes A$ are the four points $(+,+),(+,-),(-,+),(-,-)$; the algebra is the algebra of functions on the two-point cube; the characters are the four evaluations.

*Proof.* An element $x=\sum c_{\sigma\tau}f_{\sigma\tau}$ is determined by the four numbers $c_{\sigma\tau}$ (the values at the corners); the characters $c_{\sigma\tau}$ are algebra homomorphisms.

**Theorem (the idempotents of the tensor product are sums of corners).** An idempotent of $A^{\otimes n}$ is a sum of corners: $p=\sum_{\sigma\in E}f_\sigma$ with $E\subset\{0,1\}^{n}$; the rank of $p$ as an operator is $|E|$; the idempotents are in bijection with the subsets of the cube, hence there are $2^{2^{n}}$ idempotents.

*Proof.* In the corner frame the algebra is $\mathbb C^{2^{n}}$; an idempotent of $\mathbb C^{m}$ is a $0$-$1$ vector, i.e. a subset of the $m$ points; the operator of multiplication by $f_\sigma$ has rank $1$ (the corner is one-dimensional).

## The n-Fold Power

**Theorem ($A^{\otimes n}\cong\mathbb C^{2^{n}}$).** The $2^{n}$ elements $f_\sigma=e_{\sigma_1}\otimes\dots\otimes e_{\sigma_n}$, $\sigma\in\{0,1\}^{n}$, are mutually orthogonal idempotents with sum $1$ and form a basis of $A^{\otimes n}$; hence $A^{\otimes n}\cong\mathbb C^{2^{n}}$, of complex dimension $2^{n}$.

*Proof.* Induction from $n=2$: $(A^{\otimes n-1})\otimes A=\mathbb C^{2^{n-1}}\otimes\mathbb C^{2}=\mathbb C^{2^{n}}$, the basis being the products $f_{\sigma'}e_\sigma$; the products compute by the orthogonality of the factors.

**Corollary (the diagonal form).** Every $x\in A^{\otimes n}$ is $x=\sum_\sigma c_\sigma(x)f_\sigma$ with $c_\sigma(x)\in\mathbb C$; the multiplication is $(xy)_\sigma=c_\sigma(x)c_\sigma(y)$; the spectrum of the multiplication operator $L_x$ is $\{c_\sigma(x)\}$ with multiplicity one each; $x$ is invertible iff all $c_\sigma(x)\neq0$.

*Proof.* The isomorphism $\mathbb C^{2^{n}}$ in the corner basis; the multiplication in $\mathbb C^{m}$ is componentwise.

**Theorem (the trace).** $\operatorname{tr}(\mathrm I)=2^{n}$ and $\operatorname{tr}(f_\sigma)=1$ for every corner; the trace form $\operatorname{tr}(xy)$ is nondegenerate with $\operatorname{tr}(f_\sigma f_\sigma')=\delta_{\sigma\sigma'}$.

*Proof.* Multiplication by $f_\sigma$ is the projection onto the one-dimensional corner, of trace $1$; the identity is the sum of $2^{n}$ corners.

## The Corners and the Cuts

**Definition (corner).** A corner of $A^{\otimes n}$ is an idempotent $f_\sigma$ of the corner frame; the **corner value** of $x$ at $\sigma$ is $c_\sigma(x)$.

**Definition (cut).** A cut is a bipartition $S\sqcup S^{c}=\{1,\dots,n\}$ with $S\neq\emptyset,S^{c}\neq\emptyset$; it identifies $A^{\otimes n}=A^{\otimes S}\otimes A^{\otimes S^{c}}$ and the cube $\{0,1\}^{n}=\{0,1\}^{S}\times\{0,1\}^{S^{c}}$.

**Theorem (the count of cuts).** The number of ordered cuts is $2^{n}-2$; the number of unordered cuts is $2^{n-1}-1$; for $n=1$: none; for $n=2$: one unordered cut; for $n=3$: three.

*Proof.* The subsets $S$ of $\{1,\dots,n\}$ number $2^{n}$; the two trivial ones $S=\emptyset$ and $S=\{1,\dots,n\}$ are excluded ($2^{n}-2$ ordered); the pairs $\{S,S^{c}\}$ are identified (division by $2$: $2^{n-1}-1$).

**Theorem (the cut algebra is the tensor product of the two parts).** For a cut $S\sqcup S^{c}$: $A^{\otimes n}\cong A^{\otimes S}\otimes A^{\otimes S^{c}}\cong\mathbb C^{2^{|S|}}\otimes\mathbb C^{2^{|S^{c}|}}=\mathbb C^{2^{n}}$; the corner frame of the cut is the product frame $f_{\sigma_S}\otimes f_{\sigma_{S^{c}}}$.

*Proof.* The associativity of the tensor product and the computation of the powers.

**Theorem (the partial trace).** For a cut $S\sqcup S^{c}$ the **partial trace** is the linear map $\operatorname{tr}_{S^{c}}\colon A^{\otimes n}\to A^{\otimes S}$ defined on the frame by $\operatorname{tr}_{S^{c}}(f_{\sigma_S}\otimes f_\tau)=f_{\sigma_S}$ for every $\tau\in\{0,1\}^{S^{c}}$, i.e. by the **sum over the forgotten corners**:
$$
(\operatorname{tr}_{S^{c}}x)_{\sigma_S}=\sum_{\tau\in\{0,1\}^{S^{c}}}x_{(\sigma_S,\tau)} .
$$

*Proof.* In the corner coordinates, $x=\sum_{(\sigma,\tau)}x_{(\sigma,\tau)}f_\sigma\otimes f_\tau$; the definition of the partial trace in the algebra $\mathbb C^{2^{|S|}}\otimes\mathbb C^{2^{|S^{c}|}}$ is the contraction of the second factor, i.e. the sum over $\tau$; it is a linear map onto $A^{\otimes S}$ and $\operatorname{tr}_{S^{c}}(\mathrm I)=\operatorname{tr}_{S^{c}}(\sum_{\sigma,\tau}f_\sigma\otimes f_\tau)=2^{|S^{c}|}\sum_\sigma f_\sigma=2^{|S^{c}|}\mathrm I_{S}$ (the trace of the identity of the forgotten factor).

**Corollary (the partial trace is a conditional sum).** In the diagonal picture the partial trace is the **marginal**: if $x$ is a probability distribution $p_\sigma$ on the cube, $\operatorname{tr}_{S^{c}}x$ is the marginal distribution on $\{0,1\}^{S}$; the iterated partial trace $\operatorname{tr}_{T^{c}}\operatorname{tr}_{S^{c}}=\operatorname{tr}_{(S\cup T)^{c}}$ for disjoint $S,T$ with $S\cup T\subset\{1,\dots,n\}$.

*Proof.* The sums over the forgotten variables compose: summing over $\tau$ and then over $\upsilon$ is summing over $(\tau,\upsilon)$.

## The Real Tensor Product

**Theorem (the real tensor product).** Over $\mathbb R$: $A\otimes_{\mathbb R}A\cong\mathbb C^{8}$, of real dimension $16$; $A=\mathbb C[t]/(t^{2}-1)$ with $t^{2}=1$; in general $A^{\otimes_{\mathbb R} n}\cong\mathbb C^{2^{2n-1}}$ of real dimension $4^{n}$.

*Proof.* $A\cong\mathbb C\oplus\mathbb C$; $\mathbb C\otimes_{\mathbb R}\mathbb C\cong\mathbb C\oplus\mathbb C$ (by $\mathbb C\otimes_{\mathbb R}\mathbb C\cong\mathbb R[t]/(t^{2}+1)\otimes\mathbb C\cong\mathbb C[t]/(t^{2}+1)\cong\mathbb C\oplus\mathbb C$); hence $A\otimes_{\mathbb R}A\cong(\mathbb C\otimes_{\mathbb R}\mathbb C)^{4}\cong\mathbb C^{8}$; in general $(\mathbb C^{2})^{\otimes_{\mathbb R} n}=(\mathbb C^{\otimes_{\mathbb R} n})^{2^{n}}\cong\mathbb C^{2^{n-1}\cdot2^{n}}=\mathbb C^{2^{2n-1}}$ (using $\mathbb C^{\otimes_{\mathbb R} n}\cong\mathbb C^{2^{n-1}}$), of real dimension $2\cdot2^{2n-1}=2^{2n}=4^{n}$.

**Theorem (the complexification and the comparison).** $(A^{\otimes_{\mathbb R} n})\otimes_{\mathbb R}\mathbb C\cong\mathbb C^{4^{n}}$, whereas $A^{\otimes_{\mathbb C} n}\cong\mathbb C^{2^{n}}$; for $n=1$: $A\otimes_{\mathbb R}\mathbb C\cong\mathbb C^{4}$ and $A\cong\mathbb C^{2}$. The real tensor product is not the complex tensor product: $A\otimes_{\mathbb R}A\cong\mathbb C^{8}$ while $A\otimes_{\mathbb C}A\cong\mathbb C^{4}$.
*Proof.* $A=\mathbb C^{2}$ as a real algebra; $A\otimes_{\mathbb R}\mathbb C=(\mathbb C\otimes_{\mathbb R}\mathbb C)^{2}\cong(\mathbb C^{2})^{2}=\mathbb C^{4}$ (using $\mathbb C\otimes_{\mathbb R}\mathbb C\cong\mathbb C\oplus\mathbb C$); hence $(A^{\otimes_{\mathbb R} n})\otimes_{\mathbb R}\mathbb C\cong(A\otimes_{\mathbb R}\mathbb C)^{\otimes_{\mathbb C} n}\cong(\mathbb C^{4})^{\otimes n}=\mathbb C^{4^{n}}$. For $n=2$: the real tensor has real dimension $16$ and the complex tensor complex dimension $4$, so they are not the same algebra.

## The Tensor Product Is Data

**Theorem (the frame is not canonical).** The isomorphism $A^{\otimes n}\cong\mathbb C^{2^{n}}$ depends on the chosen factoring of each $A$ into $\mathbb Ce_+\oplus\mathbb Ce_-$; the two idempotents $e_+,e_-$ and the frame $f_\sigma$ are a **choice**, and the data of the tensor product is the data of the frame.

*Proof.* $A=\mathbb C\oplus\mathbb C$ has no other idempotent splitting (the only idempotents are $0,1,e_+,e_-$), but the labelling of the two factors and the ordering of the $n$ factors are choices; the idempotents of each factor are the two corners $e_+,e_-$ and the frame of the product is $f_\sigma$; a permutation of the factors permutes the cube's coordinates.

**Theorem (the automorphisms of the tensor algebra).** The automorphisms of $A^{\otimes n}\cong\mathbb C^{2^{n}}$ as a complex algebra form the symmetric group $S_{2^{n}}$ (all permutations of the $2^{n}$ corners); the **tensor-product** automorphisms (those permuting the factors and the two idempotents of each factor) form the wreath product $\mathbb Z/2\wr S_n$, of order $2^{n}n!$, the hyperoctahedral group $B_n$.

*Proof.* $\operatorname{Aut}_{\mathbb C-alg}(\mathbb C^{m})=S_{m}$ (permutations of the $m$ characters); the tensor-product automorphisms: the group preserving the cut lattice is the signed permutation group $B_n$ (permutations of the $n$ factors and the flip $e_+\leftrightarrow e_-$ of each factor), of order $2^{n}n!$.

## The Operator Level

**Theorem (the operator algebra of the register).** $\operatorname{End}_{\mathbb C}(A^{\otimes n})=M_{2^{n}}(\mathbb C)$; the tensor product of the operator spaces $M_2^{\otimes n}\cong M_{2^{n}}$; the algebra $A^{\otimes n}$ sits in it as the diagonal algebra of dimension $2^{n}$.

*Proof.* $\operatorname{End}(\mathbb C^{2^{n}})=M_{2^{n}}$; the tensor product of the endomorphism algebras is $\operatorname{End}(A^{\otimes n})$; the multiplication by $f_\sigma$ is the rank-one projection onto the corner, diagonal in the corner basis.

**Corollary (the comparison of dimensions).** The register algebra of $n$ factors has dimension $2^{n}$ (complex), its operator algebra $4^{n}$; the cuts of the algebra number $2^{n-1}-1$ unordered; the spin content of $M_{2^{n}}$ is $\left(\tfrac12\right)^{\otimes n}$ (the $n$-fold tensor power of the fundamental spin $1/2$).

*Proof.* The dimensions $2^{n}$ and $(2^{n})^{2}=4^{n}$; the spin decomposition of $(\mathbb C^{2})^{\otimes n}=V_{n/2}\oplus\dots$ (the symmetric powers of the $n$-fold tensor product).

## Summary

| object | value |
|---|---|
| $A\otimes_{\mathbb C}A$ | $\mathbb C^{4}$, corners $f_{\sigma\tau}$, dim $4$ |
| $A^{\otimes n}$ | $\mathbb C^{2^{n}}$, frame $f_\sigma$ ($\sigma\in\{0,1\}^{n}$), dim $2^{n}$ |
| corners | the $2^{n}$ idempotents $f_\sigma$, rank one each |
| idempotents | sums of corners: $2^{2^{n}}$ of them |
| cuts | $2^{n}-2$ ordered, $2^{n-1}-1$ unordered |
| trace | $\operatorname{tr}(f_\sigma)=1$, $\operatorname{tr}(\mathrm I)=2^{n}$ |
| partial trace | $\operatorname{tr}_{S^{c}}(x)_{\sigma_S}=\sum_\tau x_{(\sigma_S,\tau)}$; $\operatorname{tr}_{S^{c}}(\mathrm I)=2^{|S^{c}|}\mathrm I_S$ |
| real tensor | $A^{\otimes_{\mathbb R} n}\cong\mathbb C^{2^{2n-1}}$, real dim $4^{n}$ |
| automorphisms | $S_{2^{n}}$ (all), $\mathbb Z/2\wr S_n$ (tensor), order $2^{n}n!$ |
| operator algebra | $\operatorname{End}(A^{\otimes n})=M_{2^{n}}$, dim $4^{n}$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $f_\sigma$ | the corner idempotents of $A^{\otimes n}$ | this article |
| $c_\sigma$ | the corner characters | this article |
| $\operatorname{tr}_{S^{c}}$ | the partial trace along a cut | this article |
| $\mathbb Z/2\wr S_n$ | the group of tensor-product automorphisms | this article |

## Further Reading

- Bruce E. Sagan, *The Symmetric Group* (Springer, second edition, 2001), for the wreath products and the hyperoctahedral group.
- Roger A. Horn and Charles R. Johnson, *Topics in Matrix Analysis* (Cambridge University Press, 1991), for the tensor products of algebras and the partial trace.
- [Reduced Biquaternion Space](reduced-biquaternion-space.html), for the algebra $A=\mathbb C\oplus\mathbb C$.
- [The Peirce Decomposition of the Reduced Biquaternion Algebra](complementary-idempotents-and-the-peirce-decomposition.html), for the idempotents $e_\pm$.
- [Registers of Two-Level Factors: the Peirce Families and the Partial Trace of a Reduced Register](registers-of-two-level-factors-the-peirce-families-and-the-partial-trace-of-a-reduced-register.html), for the registers and the partial trace.
- [The Category of Modules over the Reduced Biquaternion Algebra](the-category-of-modules-over-the-reduced-biquaternion-algebra.html), for the modules over $A$.
- [The Sylvester Operator and the Kronecker Sum in the Reduced Biquaternion Algebra](the-sylvester-operator-and-the-kronecker-sum-in-the-reduced-biquaternion-algebra.html), for the Kronecker sum at the algebra level.
