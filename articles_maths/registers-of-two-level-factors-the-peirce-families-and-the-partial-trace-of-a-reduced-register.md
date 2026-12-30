# __Registers of Two-Level Factors: the Peirce Families and the Partial Trace of a Reduced Register__

## Introduction

A **register** of $n$ two-level factors is a complete family of $2^{n}$ rank-one idempotents of the algebra $A^{\otimes n}\cong\mathbb C^{2^{n}}$, together with a grouping of the family into $n$ binary digits. The reduced biquaternion algebra is $A=\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$ with its two idempotents $e_+,e_-$; the tensor power $A^{\otimes n}\cong\mathbb C^{2^{n}}$ carries the corner frame $f_\sigma=e_{\sigma_1}\otimes\dots\otimes e_{\sigma_n}$, $\sigma\in\{0,1\}^{n}$, which is the register. This article develops the register: the frame and its counts, the binary refinement of the frame, the Boolean cube, the **partial trace as a sum of corners**, and the diagonal character of the theory.

**The results.**
1. **The family.** A complete family of $A^{\otimes n}\cong\mathbb C^{2^{n}}$ is a set $\{P_k\}_{k\in\{0,1\}^{n}}$ of idempotents with $P_kP_l=\delta_{kl}P_k$, $\sum_kP_k=\mathrm I$, $\operatorname{rank}P_k=1$; the frame $f_\sigma$ is the canonical one; every complete family is a permutation of it.
2. **The counts.** In $A^{\otimes n}$ a complete family has $2^{n}$ rank-one idempotents; as an unordered set the complete family is unique (the $2^{n}$ corners); the labellings of the frame number $(2^{n})!$; the number of idempotents of the algebra is $2^{2^{n}}$.
3. **The binary refinement.** The frame of $A^{\otimes n}$ is refined from the frame of $A^{\otimes(n-1)}$ by the binary digit: $f_\sigma=f_{\sigma'}\otimes e_{\sigma_n}$, $\sigma=(\sigma',\sigma_n)$; the two-level factor is a bit $\sigma_n\in\{0,1\}$; the refinement of the family is the tensor product with $\{e_+,e_-\}$.
4. **The Boolean cube.** The labels of the register form the cube $\{0,1\}^{n}$: the corners are the points; a **face** is a subcube $\{\sigma:\sigma_i=\varepsilon_i,\ i\in S\}$; the number of faces is $3^{n}$; the Hamming weight gives the grading; the cube has $2^{n-1}-1$ unordered bipartitions (the cuts).
5. **The diagonal character.** Every $x\in A^{\otimes n}$ is diagonal: $x=\sum_\sigma x_\sigma f_\sigma$; the spectrum of the multiplication by $x$ is $\{x_\sigma\}$; **a state is a probability distribution on the cube**: $p_\sigma\ge0$ with $\sum_\sigma p_\sigma=1$, or more generally a weight vector $w_\sigma=x_\sigma\ge0$ (unnormalised); the diagonal character is the whole theory: no superposition, no off-diagonal corner.
6. **The partial trace.** Along a cut $S\sqcup S^{c}$: $\operatorname{tr}_{S^{c}}(x)_{\sigma_S}=\sum_{\tau\epsilon S^{c}}x_{(\sigma_S,\tau)}$; on distributions: the marginal; the partial trace discards the $|S^{c}|$ bits (the count of the discarded parameters: $2^{n}-2^{|S|}$).
7. **The invariant content.** $\operatorname{tr}_{S^{c}}(f_{\sigma_S}\otimes f_\tau)=f_{\sigma_S}$ for all $\tau$: the partial trace as a **sum of corners** — the sum of the $2^{|S^{c}|}$ corners over the forgotten factor; irreversibility: many corners sum to the same corner, the fibre has $2^{|S^{c}|}$ points.
8. **The count of the cuts and the tractability.** $\operatorname{tr}_{S^{c}}$ maps a state of $2^{n}$ probabilities to a state of $2^{|S|}$; the reduction is the sum of $2^{|S^{c}|}$ corners per corner of the kept factor; the data discarded has the size $2^{n}-2^{|S|}$ in the coordinates.
9. **The limits of the family reading.** A register is not a family of matrices in general: in $A^{\otimes n}=\mathbb C^{2^{n}}$ all the frames are equivalent (the algebra is commutative and the simple modules are one-dimensional); no noncommutativity, no MUB, no entanglement in the state algebra; the diagonal character of the whole theory.
10. **The hermitian case.** The involutions of the reduced biquaternion algebra (the conjugation $z\mapsto\bar z$ and the star) induce the real forms: the frame $f_\sigma$ is real (the corners are self-adjoint), the states are real nonnegative; the dual of the diagonal theory is the classical probability on the cube.

**The warning.** The register lives in the **algebra** $A^{\otimes n}\cong\mathbb C^{2^{n}}$; its operator algebra is $M_{2^{n}}(\mathbb C)=M_2^{\otimes n}$ and carries the tensor-product spin content (see *Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras C^{2^n} and the Subsystem Cuts*); the diagonal reading is the whole theory only for statements about the frame.

**The boundaries.** The tensor algebra: *Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras C^{2^n} and the Subsystem Cuts*; the idempotents: *Complementary Idempotents and the Peirce Decomposition*; the information theory: *Informational-Material Theory on Reduced Biquaternions: the Common Setting*; the tensor products of the operator spaces: *The Endomorphisms of the Reduced Biquaternion Algebra*.

**Notation.** $A=\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$; $e_\pm$ its idempotents; $f_\sigma=e_{\sigma_1}\otimes\dots\otimes e_{\sigma_n}$, $\sigma\in\{0,1\}^{n}$; $S\sqcup S^{c}$ a cut; $\operatorname{tr}_{S^{c}}$ the partial trace; $p_\sigma$ a state.

## The Family and Its Counts

**Definition (complete family).** A complete family of $A^{\otimes n}$ is a set $\{P_k\}$ of idempotents of $A^{\otimes n}$ with $P_kP_l=\delta_{kl}P_k$, $\sum_kP_k=\mathrm I$, $\operatorname{rank}P_k=1$ (rank as multiplication operators).

**Theorem (the frame is a complete family).** The corner frame $f_\sigma$, $\sigma\in\{0,1\}^{n}$, is a complete family of $2^{n}$ idempotents; the algebra $A^{\otimes n}\cong\mathbb C^{2^{n}}$ has $2^{n}$ corner elements, and every complete family of rank-one idempotents is a permutation of the frame.

*Proof.* The orthogonality and sum are the statements of the corner frame; in $\mathbb C^{m}$ a rank-one idempotent is a minimal idempotent of the form $f_\sigma$ (a point of the $m$-point set), and a complete family is a listing of all $m$ points.

**Theorem (the counts).** The number of ordering of the frame is $(2^{n})!$; the number of complete families as **sets** is $1$; the number of binary refinements (choices of one bit) is $n$; the number of ordered cuts is $2^{n}-2$, unordered $2^{n-1}-1$.

*Proof.* The frame is a set of $2^{n}$ elements; the label set $\{0,1\}^{n}$ can be attached in $(2^{n})!$ ways; the cuts: the subsets of the $n$ bits.

**Theorem (the refinement).** For the frame of $A^{\otimes n}$: $f_\sigma=f_{\sigma'}\otimes e_{\sigma_n}$ with $\sigma'=(\sigma_1,\dots,\sigma_{n-1})$; the refinement of the register of $n-1$ bits by one bit is the tensor product with the two idempotents $e_+,e_-$; a complete family of $A^{\otimes n}$ refining a given family of $A^{\otimes(n-1)}$ is $\{P_k\otimes e_+,P_k\otimes e_-\}$.

*Proof.* The associativity of the tensor product; the products $(P_k\otimes e_\varepsilon)(P_l\otimes e_{\varepsilon'})=\delta_{kl}\delta_{\varepsilon\varepsilon'}P_k\otimes e_\varepsilon$.

## The Boolean Cube

**Theorem (the cube).** The set of corners of $A^{\otimes n}$ is the cube $\{0,1\}^{n}$; the faces are the subcubes $\{\sigma:\sigma_i=\varepsilon_i\ (i\in S)\}$; the number of faces is $3^{n}$ (each coordinate is $0$, $1$, or free); the number of faces of codimension $k$ is $\binom{n}{k}2^{n-k}$.

*Proof.* A face is given by a pair $(S,\varepsilon)$ with $S\subset\{1,\dots,n\}$ and $\varepsilon\in\{0,1\}^{S}$; the count $\sum_S2^{|S|}=\sum_k\binom{n}{k}2^{k}=3^{n}$; the codimension $k$ faces: choose the free coordinates ($k$ of them) and fix the rest: $\binom{n}{k}2^{n-k}$.

**Theorem (the grading).** The Hamming weight $|\sigma|$ grades the cube: $A^{\otimes n}=\bigoplus_{k=0}^{n}A_k$ with $A_k=\operatorname{span}\{f_\sigma:|\sigma|=k\}$, $\dim A_k=\binom{n}{k}$; the total $\sum_k\binom{n}{k}=2^{n}$.

*Proof.* The corners of weight $k$ number $\binom{n}{k}$; the sum of the dimensions is the binomial theorem.

**Corollary (the Hamming symmetries).** The coordinate permutations $S_n$ and the bit flips $(\mathbb Z/2)^{n}$ act on the cube; the group of the cube is $B_n=\mathbb Z/2\wr S_n$, of order $2^{n}n!$; the orbits of $B_n$ on the corners are the spheres $\{|\sigma|=k\}$, $n+1$ of them.

*Proof.* The hyperoctahedral group acts by signed permutations; the Hamming weight is the invariant, and it separates the orbits.

## The Diagonal Character

**Theorem (the diagonal form).** $A^{\otimes n}\cong\mathbb C^{2^{n}}$: every element is $x=\sum_\sigma x_\sigma f_\sigma$; the multiplication is componentwise; the spectrum of the multiplication by $x$ is $\{x_\sigma\}$ with multiplicity one each.

*Proof.* The corner frame is a basis of orthogonal idempotents; $\mathbb C^{m}$ with the componentwise product.

**Definition (state).** A **state** of the register is a vector $p=(p_\sigma)\in\mathbb R_{\ge0}^{2^{n}}$ with $\sum_\sigma p_\sigma=1$; the set of states is the standard simplex $\Delta^{2^{n}-1}$; a **weight** is a vector $w\in\mathbb R_{\ge0}^{2^{n}}$ (not normalised).

**Theorem (the diagonal character).** For a state $p$, the operator $\rho=\sum_\sigma p_\sigma f_\sigma$ has $\operatorname{tr}\rho=1$, $\rho\ge0$ and is diagonal in the frame; conversely every such operator is a state. The set of diagonal states is the whole of the state space of the algebra $A^{\otimes n}$: the algebra has no off-diagonal corners.

*Proof.* $\operatorname{tr}(\sum p_\sigma f_\sigma)=\sum p_\sigma\operatorname{tr}(f_\sigma)=\sum p_\sigma=1$; in the commutative algebra $\mathbb C^{2^{n}}$ the Haar-type state functional is the sum of the corner values, and positivity is the positivity of the probabilities.

**Theorem (the tensor product of states).** For a cut $S\sqcup S^{c}$ and states $p$ on the cube of $S$, $q$ on the cube of $S^{c}$: the product state $r_{(\sigma,\tau)}=p_\sigma q_\tau$ is the state of the product operator $(\sum_\sigma p_\sigma f_\sigma)\otimes(\sum_\tau q_\tau f_\tau)$; a state is a product iff $r_{(\sigma,\tau)}=p_\sigma q_\tau$; the general state is a **convex combination of product states** (the cubes of the simplex: any distribution is a mixture of point masses).

*Proof.* The tensor product of the diagonal algebras: $\mathbb C^{2^{|S|}}\otimes\mathbb C^{2^{|S^{c}|}}=\mathbb C^{2^{n}}$ with componentwise product; the point mass $f_\sigma\otimes f_\tau$ is a product state, and any state is $\sum r_{(\sigma,\tau)}f_\sigma\otimes f_\tau$, a convex combination of the point masses (which are product states) with weights $r$.

**Corollary (no entanglement in the state algebra).** Every state of $A^{\otimes n}$ is a convex combination of product states; the algebra of the register is the classical probability on the cube; the entanglement is a property of the operator space $M_{2^{n}}$ (the tensor product of the operator algebras), not of the state algebra.

*Proof.* The point masses are product states, and the state simplex is their convex hull by the theorem above.

## The Partial Trace as a Sum of Corners

**Theorem (the partial trace).** For a cut $S\sqcup S^{c}$ the **partial trace** is
$$
\operatorname{tr}_{S^{c}}\Big(\sum_\sigma x_\sigma f_\sigma\Big)=\sum_{\sigma_S}\Big(\sum_{\tau\in\{0,1\}^{S^{c}}}x_{(\sigma_S,\tau)}\Big)f_{\sigma_S},
$$
i.e. the sum over the corners of the forgotten factor; in terms of the idempotents: $\operatorname{tr}_{S^{c}}(f_{\sigma_S}\otimes f_\tau)=f_{\sigma_S}$ for every $\tau$.

*Proof.* The contraction of the corner frame along $S^{c}$: the idempotent $f_\tau$ of the forgotten factor is sent to its trace $1$; linearity.

**Theorem (the marginal).** For a state $p$ on the cube $\{0,1\}^{n}$: $\operatorname{tr}_{S^{c}}(\sum p_\sigma f_\sigma)=\sum_{\sigma_S}(\sum_\tau p_{(\sigma_S,\tau)})f_{\sigma_S}$, the marginal distribution on the cube of $S$; it is a state; the sum $\sum_\tau p_{(\sigma_S,\tau)}$ is the probability of the event that the bits $S^{c}$ take any value.

*Proof.* The sum of the probabilities over the forgotten coordinates.

**Theorem (the fibre and the irreversibility).** The fibre of $\operatorname{tr}_{S^{c}}$ over a given corner $f_{\sigma_S}$ is the set of $2^{|S^{c}|}$ corners $f_{\sigma_S}\otimes f_\tau$; hence the partial trace is $2^{|S^{c}|}$-to-$1$ on the corners and has no inverse; the data of the discarded corners is the difference $2^{n}-2^{|S|}$ of the counts of the corners of the two levels.

*Proof.* The forgotten coordinates range freely; the count of the corners of the kept level: $2^{|S|}$; the count of the corners of the full register: $2^{n}$.

**Corollary (the iterated partial trace).** For disjoint $S,T$ with $S\cup T\subset\{1,\dots,n\}$: $\operatorname{tr}_{T^{c}}\operatorname{tr}_{S^{c}}=\operatorname{tr}_{(S\cup T)^{c}}$; the partial trace is the sum over the union of the forgotten coordinates.

*Proof.* Summing over $\tau$ and then over $\upsilon$ is summing over the pairs $(\tau,\upsilon)$.

**Corollary (the identity).** $\operatorname{tr}_{S^{c}}(\mathrm I)=\operatorname{tr}_{S^{c}}(\sum_{\sigma_S,\tau}f_{\sigma_S}\otimes f_\tau)=2^{|S^{c}|}\sum_{\sigma_S}f_{\sigma_S}=2^{|S^{c}|}\mathrm I_S$: the partial trace of the identity is $2^{|S^{c}|}$ times the identity of the kept factor.

*Proof.* The sum over the $\tau$ of the frame of the forgotten factor is the identity of that factor, whose trace is $2^{|S^{c}|}$.

## Limits of the Family Reading

**Theorem (the frame is unique).** In $A^{\otimes n}\cong\mathbb C^{2^{n}}$ the complete family is unique as a set ((the $2^{n}$ corners)); all the frames are related by permutations of the labels; there is no noncommutative family and no pair of complementary frames.

*Proof.* The idempotents of $\mathbb C^{m}$ are the $0$-$1$ vectors, and the rank-one ones are the point idempotents; a complete family is the set of all of them.

**Theorem (the real case).** The corners $f_\sigma$ are real and self-adjoint for the involutions of the reduced biquaternion algebra; the involution $\Pi_{\mathrm{id},++}\leftrightarrow\Pi_{\mathrm{id},--}$ (the reflection of the declared axis) permutes the corners of the cube by the complement $\sigma\mapsto\bar\sigma$; the invariant state space is the simplex of the real probabilities on the cube.

*Proof.* The corners are products of the idempotents $\Pi_{\mathrm{id},\pm\pm}\in A$, which are real elements of $A$; the $j$-conjugation fixes them ($\Pi_{\mathrm{id},\pm\pm}$ are fixed by the complex conjugation since their coordinates are real) while the reflection $j\mapsto-j$ exchanges $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$, hence acts on $f_\sigma$ by the complement; the state functionals are the evaluations at the corners, whose convex hull is the simplex.

**Theorem (the counts of the register of $n$ factors).** The register has $2^{n}$ corners, $3^{n}$ faces, $2^{n}-2$ ordered cuts, $2^{n-1}-1$ unordered cuts; the number of states (as a simplex) is $2^{n}-1$-dimensional; the number of diagonal states up to the cube symmetries is the count of the orbits of $B_n$ on the simplex.

*Proof.* The counts of the cube and the cuts; the simplex dimension $2^{n}-1$.

## Summary

| object | value |
|---|---|
| algebra | $A^{\otimes n}\cong\mathbb C^{2^{n}}$ |
| complete family | the $2^{n}$ corners $f_\sigma$ |
| labels | the cube $\{0,1\}^{n}$ |
| faces | $3^{n}$; codimension $k$: $\binom{n}{k}2^{n-k}$ |
| refinement by one bit | $\{P_k\otimes e_+,P_k\otimes e_-\}$ |
| states | probability distributions on the cube: the simplex $\Delta^{2^{n}-1}$ |
| partial trace | $(\operatorname{tr}_{S^{c}}x)_{\sigma_S}=\sum_\tau x_{(\sigma_S,\tau)}$; $2^{|S^{c}|}$-to-$1$ |
| identity | $\operatorname{tr}_{S^{c}}(\mathrm I)=2^{|S^{c}|}\mathrm I_S$ |
| entanglement | none in the state algebra: every state is a mixture of product states |
| symmetries | $B_n=\mathbb Z/2\wr S_n$, order $2^{n}n!$; orbits by Hamming weight |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $f_\sigma$ | the corner frame of the register | this article |
| $p_\sigma$ | a state (a probability on the cube) | this article |
| $\operatorname{tr}_{S^{c}}$ | the partial trace along a cut | this article |
| $B_n$ | the hyperoctahedral group of the cube | this article |

## Further Reading

- Gerald B. Folland, *Real Analysis* (Wiley, second edition, 1999), for the probability on finite spaces and the marginals.
- Roger A. Horn and Charles R. Johnson, *Topics in Matrix Analysis* (Cambridge University Press, 1991), for the partial trace of matrices.
- [Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras C^{2^n} and the Subsystem Cuts](tensor-products-of-reduced-biquaternion-algebras-the-real-splitting-the-algebras-c-2n-and-the-subsystem-cuts.html), for the tensor algebra and the cuts.
- [Complementary Idempotents and the Peirce Decomposition](complementary-idempotents-and-the-peirce-decomposition.html), for the idempotents $e_\pm$.
- [Reduced Biquaternion Space](reduced-biquaternion-space.html), for the algebra $A=\mathbb C\oplus\mathbb C$.
- [The Endomorphisms of the Reduced Biquaternion Algebra](the-endomorphisms-of-the-reduced-biquaternion-algebra.html), for $M_2(\mathbb C)$ and the operator level.
- [The Category of Modules over the Reduced Biquaternion Algebra](the-category-of-modules-over-the-reduced-biquaternion-algebra.html), for the modules over $A$.
