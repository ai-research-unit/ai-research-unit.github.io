# __Multi-Factor Registers: The Three Obstructions and the Composition Counts__

## Introduction

A register of $n$ factors is the tensor product
$$
A=A_1\otimes_{\mathbb C}\cdots\otimes_{\mathbb C}A_n
$$
of finite-dimensional unital complex $\mathrm C^{*}$-algebras with their canonical traces. The algebra, the partial trace and the definitions of product, separable and entangled states are in [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html); the corner form of the reduction is in [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). This article collects the obstructions that appear when a factor-by-factor sector structure is sought on the tensor product, the frozen central bit of the real splitting, the parameter counts of the composite, and the obstruction to a three-level carrier for a two-level factor.

The guiding case is $M_d(\mathbb C)$. For $M_d(\mathbb C)^{\otimes n}\cong M_{d^n}(\mathbb C)$:
- only the **total** star $(a_1\otimes\cdots\otimes a_n)^*=a_1^*\otimes\cdots\otimes a_n^*$ descends to the complex tensor product; a partial star does not;
- the $2^n$ corners built from the Hermitian and anti-Hermitian subspaces collapse to the two eigenspaces of the total star (the Hermitian and anti-Hermitian parts of $M_{d^n}(\mathbb C)$);
- the positivity of a signed sum of tensor products of a basis is a matrix positivity condition; for $d=2$ in the Pauli basis it reduces to the sign-product condition $\epsilon_1\epsilon_2\epsilon_3=+1$, and for $d>2$ no scalar sign-product criterion is available;
- over $\mathbb R$ the tensor product splits into $2^{n-1}$ copies of $M_{d^n}(\mathbb C)$, and the complex tensor product is one summand: the central bits are not hidden but frozen at the values forced by identifying the central scalars;
- the parameter count of the state space is $d^{2n}-1$ real parameters, the reduced state of a block of $m$ two-level factors has $4^m-1$ parameters, and the discarded count is $4^m(4^{n-m}-1)$;
- a single factor $M_2(\mathbb C)$ has no odd-dimensional module, so a qutrit cannot be a module of a single two-level factor.

The biquaternion instance of these statements is [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html) and [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html); the physics reading of the multi-qubit composition is [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html).

## The Register Algebra and the Total Star

**The algebra.** For $A_i=M_{d_i}(\mathbb C)$ the tensor product is
$$
M_{d_1}(\mathbb C)\otimes_{\mathbb C}\cdots\otimes_{\mathbb C}M_{d_n}(\mathbb C)
 \cong M_{D}(\mathbb C),\qquad D=d_1\cdots d_n,
$$
through the Kronecker product. If $A_i=\bigoplus_jM_{d_{ij}}(\mathbb C)$, the tensor product is the direct sum of the matrix algebras of the products of the block sizes. In the equal two-level case $d_i=2$ and $D=2^n$.

**The total star.** On $A_1\otimes\cdots\otimes A_n$ the involution is
$$
(a_1\otimes\cdots\otimes a_n)^* = a_1^*\otimes\cdots\otimes a_n^*,
$$
and the canonical trace is $\tau=\tau_1\otimes\cdots\otimes\tau_n$. The fixed space is the Hermitian slice $\mathrm{Herm}(M_D(\mathbb C))$ of real dimension $D^2$; the state space is the positive trace-one part of that slice, of real dimension $D^2-1$. For $D=2^n$ these are $4^n$ and $4^n-1$.

**Remark (where the star acts).** The total star is the only involution of the complex tensor product that acts by the star on every factor. The next section shows that the partial star, acting as the star on one factor and as the identity on the others, does not exist as a map of $A_1\otimes_{\mathbb C}\cdots\otimes_{\mathbb C}A_n$.

## The Antilinear Obstruction: No Partial Star

**Proposition (non-descent of the partial star).** Let $A,B$ be complex unital algebras with conjugate-linear involutions $*$. Then the formula
$$
*_1(a\otimes b)=a^*\otimes b
$$
does not define a map on $A\otimes_{\mathbb C}B$.

*Proof.* The relation $a\lambda\otimes b=a\otimes\lambda b$ holds for every $\lambda\in\mathbb C$ by the definition of the tensor product over $\mathbb C$. Applying $*_1$ would give
$$
\bar\lambda\,a^*\otimes b=a^*\otimes\lambda b ,
$$
which is not the same relation when $\lambda=i$: the left side is $-i\,a^*\otimes b$, the right side is $i\,a^*\otimes b$, and their difference is $-2i\,a^*\otimes b\ne0$ for $a\ne0$. Equivalently, in the quotient presentation of the tensor product the relation $\lambda\otimes1-1\otimes\lambda=0$ is sent by $*_1$ to $\bar\lambda\otimes1-1\otimes\lambda$, which for $\lambda=i$ is $-2i\otimes1\ne0$. $\square$

**Corollary.** For $n\ge2$ factors and any nonempty proper subset $I\subset\{1,\dots,n\}$, the partial star $*_I$ acting by the star on the factors in $I$ and the identity on the others does not descend to $A_1\otimes_{\mathbb C}\cdots\otimes_{\mathbb C}A_n$. Only the total star $*_{\{1,\dots,n\}}$ descends.

**The biquaternion form.** For $\mathbb B=M_2(\mathbb C)$ with the star that fixes the Hermitian slice and negates the anti-Hermitian slice, the quotient relation in $\mathbb B\otimes_{\mathbb C}\mathbb B$ is $i\otimes e_t=e_t\otimes i$; applying the partial star on the first factor sends it to $-i\otimes e_t=e_t\otimes i$, whose class is $-2i\,\mathrm I_4\ne0$. This is the two-factor computation of [Tensor Products of Biquaternion Algebras](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html).

**What survives.** The total star survives and gives one global Hermitian/anti-Hermitian grading. There is no per-factor Hermitian labeling on the complex tensor product. The real tensor product $A_1\otimes_{\mathbb R}\cdots\otimes_{\mathbb R}A_n$ does admit stars applied factor by factor, because the tensor product is over $\mathbb R$ and the scalar relation does not identify $i$ across factors; the passage to the complex tensor product identifies those scalars and kills the partial stars.

## The Corner Collapse and the Parity Rule

**The real decomposition of one factor.** Write $H_d=\{x\in M_d(\mathbb C):x^*=x\}$ for the Hermitian matrices and $iH_d$ for the anti-Hermitian matrices. As real vector spaces
$$
M_d(\mathbb C)=H_d\oplus iH_d,
\qquad \dim_{\mathbb R}H_d=\dim_{\mathbb R}iH_d=d^2 .
$$
The first summand is the fixed space of the star, the second the $(-1)$-eigenspace.

**Four corners for two factors.** In $M_d(\mathbb C)\otimes_{\mathbb C}M_e(\mathbb C)$ the four real subspaces
$$
H_d\otimes H_e,\quad H_d\otimes iH_e,\quad iH_d\otimes H_e,\quad iH_d\otimes iH_e
$$
are the corners that a per-factor sector decomposition would separate. In the complex tensor product the scalar $i$ of the first factor equals the scalar $i$ of the second, so
$$
iH_d\otimes iH_e = H_d\otimes H_e,\qquad
iH_d\otimes H_e = H_d\otimes iH_e = i(H_d\otimes H_e).
$$
Hence the four corners collapse to two real spaces: the Hermitian part and the anti-Hermitian part of $M_{de}(\mathbb C)$.

**The parity rule for $n$ factors.** Let $x_1\otimes\cdots\otimes x_n$ be a decomposable tensor with $x_j\in H_{d_j}$ or $x_j\in iH_{d_j}$, and let $k$ be the number of factors in the second class. The total star gives
$$
(x_1\otimes\cdots\otimes x_n)^* = (-1)^k\,x_1\otimes\cdots\otimes x_n .
$$
Therefore the $2^n$ corner patterns collapse to the two eigenspaces
$$
\bigoplus_{k\ \mathrm{even}} C_k = H_{D},
\qquad
\bigoplus_{k\ \mathrm{odd}} C_k = iH_{D},
\qquad D=\prod_{j=1}^n d_j,
$$
each of real dimension $D^2$. The surviving distinction is the parity of $k$, not the individual factor labels.

**What the collapse does not give.** The two spaces are real subspaces, not ideals: they are not closed under multiplication and they are exchanged by multiplication by $i$, so they are not a decomposition of the algebra into two-sided ideals. The complex tensor product $M_D(\mathbb C)$ is simple and has no nontrivial central idempotent; there is no sector decomposition at any level. The corner collapse is the residue of the sector picture on the vector-space level, not a decomposition of the algebra.

**The $\mathbb B^{\otimes n}$ instance.** For $\mathbb B_\Psi=H_2$ of real dimension $4$ and $\mathbb B^{\otimes_{\mathbb C}n}\cong M_{2^n}(\mathbb C)$, the same count gives $2^{2n}$ in each eigenspace and $2^{2n+1}$ in the whole algebra; the two spaces are $\mathrm{Herm}(M_{2^n}(\mathbb C))$ and $\operatorname{anti\text{-}Herm}(M_{2^n}(\mathbb C))$. The biquaternion computation in [Tensor Products of Biquaternion Algebras](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html) is this general parity rule at $d=2$.

## The Sign Condition

**The general positivity condition.** Let $B_0=I$ and $B_1,\dots,B_{d^2-1}$ be a real basis of the Hermitian matrices of $M_d(\mathbb C)$ with $\tau(B_\alpha B_\beta)=\delta_{\alpha\beta}$ (after scaling $B_0=I/\sqrt d$). For signs $\epsilon_\alpha=\pm1$, the Hermitian element
$$
\rho_\epsilon=\frac1{d}\left(I+\sum_{\alpha=1}^{d^2-1}\epsilon_\alpha B_\alpha\right)
$$
is a state exactly when its eigenvalues are nonnegative and its trace is one. Positivity is a matrix eigenvalue condition; for $d>2$ there is no scalar criterion of the form "a product of signs equals a fixed sign".

**The $d=2$ sign condition.** For $d=2$ use the Pauli basis
$$
e_t=I_2,\qquad \vec e_x=i\sigma_x,\qquad \vec e_y=i\sigma_y,\qquad \vec e_z=i\sigma_z,
$$
where $\sigma_x,\sigma_y,\sigma_z$ are the Pauli matrices. The operators $\vec e_x\otimes\vec e_x$, $\vec e_y\otimes\vec e_y$, $\vec e_z\otimes\vec e_z$ commute on $\mathbb C^2\otimes\mathbb C^2$ (each pair anticommutes in both factors), and on their common eigenvectors the eigenvalues $(s_1,s_2,s_3)\in\{\pm1\}^3$ satisfy $s_1s_2s_3=1$ because $\vec e_x\vec e_y\vec e_z=e_t$.

**Proposition.** The element
$$
\widetilde\Pi_\epsilon=\frac14\left(e_t\otimes e_t+\sum_{\iota\in\{x,y,z\}}\epsilon_\iota\,\vec e_\iota\otimes\vec e_\iota\right)
$$
is a state if and only if $\epsilon_x\epsilon_y\epsilon_z=+1$.

*Proof.* On a common eigenvector with eigenvalues $s=(s_1,s_2,s_3)$ of product $+1$, the eigenvalue of $\widetilde\Pi_\epsilon$ is
$$
\lambda_s=\frac14\left(1+\sum_{\iota}\epsilon_\iota s_\iota\right).
$$
If $\epsilon_1\epsilon_2\epsilon_3=+1$, then $\epsilon s$ is one of the four sign triples of product $+1$; the sum $1+\sum \epsilon_\iota s_\iota$ is $4$ when $\epsilon s=(1,1,1)$ and $0$ otherwise, so all eigenvalues are $0$ or $1$. If $\epsilon_1\epsilon_2\epsilon_3=-1$, choose $s=-\epsilon$; then $s$ has product $+1$ and $\lambda_s=\frac14(1-3)=-\frac12<0$. The eigenvalues sum to one in both cases, so in the positive case the element is a state. $\square$

**The four Bell idempotents.** The four positive sign patterns are $(+,+,+),(+,-,-),(-,+,-),(-,-,+)$, the four characters of $\mathbb Z_2\times\mathbb Z_2$; they are mutually orthogonal rank-one idempotents summing to $e_t\otimes e_t$. They are the Bell basis of [Biquaternion Registers](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). The four negative patterns give elements with one eigenvalue $-\frac12$ and are not states.

**Higher $d$.** For $d>2$ the analogue of $\widetilde\Pi_\epsilon$ is a signed average of a basis of $M_d$ tensored with itself, and positivity is checked by the eigenvalues of a $d^2\times d^2$ matrix; the sign-product simplification is a property of the two-level Pauli basis and does not persist. This is why the theorem statements about states in this corpus are stated with the positivity condition and only the $d=2$ instance is reduced to signs.

## The Real Splitting and the Frozen Central Involution

**The centre.** For $A=M_d(\mathbb C)$ read over $\mathbb R$, the centre is $\mathbb C$. The centre of the real tensor product $A^{\otimes_{\mathbb R}n}$ is
$$
\mathbb C\otimes_{\mathbb R}\cdots\otimes_{\mathbb R}\mathbb C\cong\mathbb C^{2^{n-1}},
$$
of real dimension $2^n$. Hence
$$
A^{\otimes_{\mathbb R}n}\cong \prod_{2^{n-1}} M_{d^n}(\mathbb C),
$$
as real algebras, each summand of real dimension $2d^{2n}$.

**The central involution at two factors.** Let $i$ denote the central element $iI$ of $A$. In $A\otimes_{\mathbb R}A$ the element
$$
\mathsf J=i\otimes i
$$
is central and satisfies $\mathsf J^2=-1\otimes-1=e_t\otimes e_t$. Its idempotents
$$
u=\tfrac12(e_t\otimes e_t+\mathsf J),\qquad
v=\tfrac12(e_t\otimes e_t-\mathsf J)
$$
cut the real algebra into the two summands. On the complex tensor product, where $i\otimes e_t=e_t\otimes i$ is the single central scalar, $\mathsf J=i^2=-1$; so the summand with $v=1$, where $\mathsf J=-1$, is the complex tensor product, and the other summand has $\mathsf J=+1$. This is exactly the biquaternion computation of [Tensor Products of Biquaternion Algebras](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html), now for general $d$.

**The frozen bit.** For $n$ factors the complex tensor product identifies all central scalars with one scalar, so every central involution $i\otimes i\otimes e_t\otimes\cdots$ takes the value $-1$ on it. The complex tensor product is one of the $2^{n-1}$ summands of the real tensor product; the remaining $n-1$ central bits are not hidden and not variable—they are frozen at the values imposed by the identifications. The phrase "frozen central bit" is the precise statement: a real tensor product carries $2^{n-1}$ summands, the complex tensor product is one of them, and the central idempotents distinguishing the others are evaluated at the fixed values on that summand.

**What survives from the real picture.** On the complex tensor product only the total star survives; on the real tensor product the factor stars and the central idempotents survive. The two objects are related by scalar extension; neither is a tensor product of sectors of the complex algebra.

## Composition Counts and Parameter Counts

**The state-space count.** For $A=M_D(\mathbb C)$:
- $\dim_{\mathbb C}A=D^2$ and $\dim_{\mathbb R}A=2D^2$;
- the Hermitian slice $H_D$ has real dimension $D^2$;
- the state space (positive trace-one elements) has real dimension $D^2-1$.

For $n$ two-level factors $D=2^n$:
- the algebra is $M_{2^n}(\mathbb C)$, of complex dimension $4^n$ and real dimension $2\cdot4^n$;
- the Hermitian slice has real dimension $4^n$;
- the state space has real dimension $4^n-1$;
- the number of pure rank-one states is the complex projective space $\mathbb{CP}^{2^n-1}$, of real dimension $2^{n+1}-2$.

**A block and its complement.** Let $S$ be a block of $m$ two-level factors and let $S^c$ be the complement of $n-m$ factors. The reduced state $\rho_S$ is a state of $M_{2^m}(\mathbb C)$, of real dimension $4^m-1$. The reduction map from states of $M_{2^n}$ to states of $M_{2^m}$ discards
$$
(4^n-1)-(4^m-1)=4^n-4^m=4^m(4^{n-m}-1)
$$
real parameters. The count is the dimension drop; it is not an entropy and not a bound on correlation.

**The factor and subsystem counts.** A **subsystem** is a factor of a chosen tensor decomposition of $M_{2^n}(\mathbb C)$. For $n$ sites there are $2^n$ subsets of sites and $2^{n-1}-1$ nontrivial cuts (identifying a cut with its complement); for a chain of $n$ sites there are $n-1$ bonds. The number of idempotents in a complete rank-one family is $2^n$, the number of Peirce lines is $4^n$, and the number of transitions is $4^n-2^n$; these three numbers are values, lines and transitions, not subsystems. The table in [Registers of Two-Level Factors](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html) separates them; the present count separates them from the state-space dimension $4^n-1$.

**General factors.** For $A_1=M_{d_1},\dots,A_n=M_{d_n}$ with $D=\prod d_i$, the same formulas read $D^2$ for the real dimension of the Hermitian slice, $D^2-1$ for the state space, $D_S^2-1$ for a block with $D_S=\prod_{i\in S}d_i$, and $D^2-D_S^2$ discarded.

**The two-error comparison.** The parameters counted here are state-space dimensions; the fractional parameters $\alpha,\beta,\gamma$ and the counting entropy of [The Two-Error Bound on an Informational Sector](the-two-error-bound-on-an-informational-sector.html) are different quantities. The counts above do not bound the entropy and the entropy does not count the parameters.

## The Qutrit Obstruction

**Proposition.** Let $A=M_d(\mathbb C)$. Every finite-dimensional left $A$-module is a direct sum of copies of the unique irreducible module $\mathbb C^d$; hence its complex dimension is a multiple of $d$. In particular $M_2(\mathbb C)$ has no odd-dimensional module and no three-dimensional module.

*Proof.* $A$ is simple and $\mathbb C^d$ is its unique simple module; a finite-dimensional module has a composition series whose factors are copies of $\mathbb C^d$ (the semisimplicity of $M_d(\mathbb C)$ gives the direct-sum statement), so its dimension is a multiple of $d$. $\square$

**Consequence.** A qutrit cannot be the defining carrier of a single two-level factor. A three-level system appears as a factor $M_3(\mathbb C)$, or as a subalgebra or projected sector of a larger matrix algebra such as $M_2\otimes M_2\cong M_4$, and not as a module of $M_2$. The two-level informational theory is therefore a theory of two-level factors and multi-factor registers, not a theory of arbitrary $d$-level carriers.

**General form.** For $M_d(\mathbb C)$ the levels of a carrier of a single factor occur in multiples of $d$; a $d'$-level factor requires a module whose dimension is divisible by $d$, so a factor $M_3$ cannot be realized inside a single $M_2$ factor, and conversely.

## Summary

For $A=M_d(\mathbb C)^{\otimes n}\cong M_{d^n}(\mathbb C)$:

| object | statement |
|---|---|
| register algebra | $M_{d^n}(\mathbb C)$, complex dimension $d^{2n}$, real dimension $2d^{2n}$ |
| total star | $(a_1\otimes\cdots\otimes a_n)^*=a_1^*\otimes\cdots\otimes a_n^*$; Hermitian slice real dimension $d^{2n}$ |
| partial star | does not descend; only the total star survives |
| corner collapse | $2^n$ corner patterns collapse to $H_{d^n}$ and $iH_{d^n}$ by the parity $(-1)^k$ |
| sign condition | for $d=2$, $\epsilon_x\epsilon_y\epsilon_z=+1$; for $d>2$, matrix positivity |
| real splitting | $A^{\otimes_{\mathbb R}n}\cong\prod_{2^{n-1}}M_{d^n}(\mathbb C)$; complex tensor product is one summand, central involutions $i\otimes i\otimes\cdots$ frozen at $-1$ |
| state space | real dimension $d^{2n}-1$; for $d=2$, $4^n-1$ |
| block of $m$ two-level factors | reduced state dimension $4^m-1$; discarded $4^m(4^{n-m}-1)$ |
| qutrit | no three-dimensional module of $M_2(\mathbb C)$ |

## Further Reading

- [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html). The register algebra, partial trace, separability and purification.
- [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The corner form of the reduction and the counts of values, lines and subsystems.
- [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html). The biquaternion instance of the non-descent, the corner collapse and the central bit.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). The two-factor biquaternion states and the sign condition.
- [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The entropy inequalities on the general register.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The physical reading of the multi-qubit register.
