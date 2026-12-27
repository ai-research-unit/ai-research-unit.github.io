# __Structured-Read Matrix-Product Circuits: The Model and the Hypotheses__

## Introduction

The matrix-product criterion of [Spectral Bounds for Matrix Products](spectral-bounds-for-matrix-products.html) is stated for a circuit whose memory has a product basis, whose coordinates split into two controllers $C,D$, two followers $E,F$ and an auxiliary factor with a slot coordinate, whose reads have two forms (phase A and phase B), and whose steps carry a correction of bounded relative rank. The same article gives the slice formula and the hypothesis list of Lemma 17.1, but not the elementary matrices of a read. This article fixes a formal definition of such a circuit: the memory and its coordinate split, the two read forms, the step operator and its correction, the read-out projectors and the slice formula, the two phase budgets, and the parameter list with the inequalities of Lemma 17.1.

The status is that of a specification. Where the recorded statement names an object without a formula, the definition here is a corpus choice, marked (S1)–(S7); it is chosen so that the slice formula and the hypothesis list are well typed. Nothing in this article asserts that a circuit meeting the hypotheses exists, constructs a matrix-multiplication algorithm, or proves or refutes a number-theoretic conjecture. The existence question is recorded in [Arithmetic Tensor Geometry and the Number-Theoretic Conjectures: What the Corpus Holds and What Is Open](arithmetic-tensor-geometry-and-the-number-theoretic-conjectures-what-the-corpus-holds-and-what-is-open.html); the lower-bound theorems are in their own articles.

## The memory and the coordinate split

**Memory.** Let $N\ge1$ be the number of memory bits. The memory is the complex vector space
$$
H=(\mathbb C^2)^{\otimes N},\qquad \dim_{\mathbb C}H=2^N,
$$
with product basis $B=\{0,1\}^{N}$; the basis vector at $x\in B$ is written $e_x$.

**The split.** The coordinate bits split into five blocks of lengths $n_C,n_D,n_E,n_F,n_{\mathrm{aux}}\ge0$ with
$$
N=n_C+n_D+n_E+n_F+n_{\mathrm{aux}} .
$$
A basis index is written $x=(C,D,E,F,k,a)$ in the coordinates below; the letter of a block is also used for its value.

**Controllers.** $C\in\{0,1\}^{n_C}$ and $D\in\{0,1\}^{n_D}$ are bit strings.

**Followers.** $E\in G_E$ and $F\in G_F$, where $G_E$ and $G_F$ are finite abelian groups written as finite products of finite cyclic groups (a list of scalars in finite cyclic groups), with fixed bit encodings of lengths $n_E=\lceil\log_2\lvert G_E\rvert\rceil$ and $n_F=\lceil\log_2\lvert G_F\rvert\rceil$. Let $J$ be a positive integer divisible by the order of every cyclic factor of $G_E$ and $G_F$, for definiteness their least common multiple, and let $m$ be the number of distinct prime divisors of $J$. Addition in $G_E$ and $G_F$ is written $+$ and is componentwise in the cyclic factors.

**Auxiliary factor and slot.** The auxiliary block has $n_{\mathrm{aux}}$ bits and carries a slot coordinate $k\in K=\{0,\dots,\kappa-1\}$ in its first $n_\kappa=\lceil\log_2\kappa\rceil$ bits, together with an auxiliary bit string $a\in\{0,1\}^{n_{\mathrm{aux}}-n_\kappa}$; thus $n_\kappa\le n_{\mathrm{aux}}$. The slot coordinate $k$ and the string $a$ together form the auxiliary coordinate.

**Conventions.** (S1) The split counts the auxiliary factor as one block of $n_{\mathrm{aux}}$ bits containing the slot coordinate; the recorded phrase "an auxiliary factor with a slot coordinate" is read in this way. The sizes $n_E,n_F$ are read as bit lengths of the follower groups, not as numbers of cyclic factors. (S7) The bit encodings of $G_E$, $G_F$ and the slot set $K$ into $\{0,1\}^{n_E}$, $\{0,1\}^{n_F}$ and $\{0,1\}^{n_\kappa}$ are injective; a basis vector whose $E$-, $F$- or slot-block is not in the image of the corresponding encoding is called **reserved**. Every read acts as $0$ on reserved basis vectors and has read-out value $0$ there. When $|G_E|$, $|G_F|$ and $\kappa$ are powers of two there are no reserved patterns; when they are not, this convention makes the read formulas below defined on all of $B$.

## The target and the slice formula

**The target.** Let $r\ge1$ and $\{0,1\}^r$ the set of output strings. In the basis $e_{h,x}$ indexed by an endpoint label $h$ and an output string $x\in\{0,1\}^r$, the target tensor $X$ has slices
$$
X_y e_{h,x}=1_{x=y}\,e_{h,x},\qquad y,x\in\{0,1\}^r .
$$

**Local data.** The circuit has a linear map $L_{\mathrm{in}}:\mathbb C\to H$ (an input vector), a linear functional $L_{\mathrm{out}}:H\to\mathbb C$, and for $1\le j\le r$ a step operator $M_j:H\to H$ and a read-out projector $P_j(y):H\to H$ for $y\in\{0,1\}$.

**Slice formula.** For an output string $y=(y_1,\dots,y_r)$ the slice of the circuit is
$$
V_y=L_{\mathrm{out}}P_r(y_r)M_r\cdots P_1(y_1)M_1L_{\mathrm{in}} .
$$
The circuit applies $L_{\mathrm{in}}$, then for $j=1,\dots,r$ the operator $M_j$ followed by the projector $P_j(y_j)$, and finally $L_{\mathrm{out}}$. The circuit tensor is the collection $\{V_y\}_{y\in\{0,1\}^r}$ in the format of $X$. Whether the circuit tensor has a certificate against the target is decided by the spectral functionals and the placement of the companion articles; the placement is not part of the circuit model.

**Placement (for the certificate).** The endpoints are at $O=(0,0)$ and $T=(1,0)$ and the output points lie in time order on the line $y=\delta(1-x)$ with $\delta^2=s^{-50}/N$ and $s=J^\epsilon$, as in [Spectral Bounds for Matrix Products](spectral-bounds-for-matrix-products.html); the gap in the certificate is $g=s^{-52}$.

## Reads: the two phases

**Projectors.** For a slot $k$, $\Pi_k$ is the projector onto the span of the basis vectors with slot coordinate $k$; an operator **preserves the slot** if it commutes with every $\Pi_k$. For $(C,E)$, $\Pi_{C,E}$ is the projector onto the basis vectors with controller $C$ and follower $E$.

**Definition (phase-A read).** A phase-A read is a pair $(R,\digamma_{\mathrm{out}})$ with:
1. mask functions $\mu:K\times\{0,1\}^{n_C}\to G_E$ and $\tau:K\times\{0,1\}^{n_C}\times\{0,1\}^{n_D}\to G_F$;
2. a scalar function $\digamma_{\mathrm{read}}:K\times G_E\times G_F\to\mathbb C$ such that
$$
R e_x=\digamma_{\mathrm{read}}\bigl(k,\,E+\mu(k,C),\,F+\tau(k,C,D)\bigr)\,e_x
\qquad\text{for every }x=(C,D,E,F,k,a)\in B\text{ with }E,F,k\text{ codewords},
$$
and $R e_x=0$ for every reserved $x$ (S7);
3. a bit-valued function $\digamma_{\mathrm{out}}:K\times G_E\times G_F\to\{0,1\}$, with read-out value $\digamma_{\mathrm{out}}(k,E+\mu(k,C),F+\tau(k,C,D))$ at a codeword $x=(C,D,E,F,k,a)$ and $0$ at a reserved $x$.
A phase-A read preserves the slot (it is diagonal in the product basis) and its action depends only on $(k,E+\mu(k,C),F+\tau(k,C,D))$. (S2)

**Definition (phase-B read).** A phase-B read is a pair $(R,\digamma_{\mathrm{out}})$ with:
1. for every $(C,E)\in\{0,1\}^{n_C}\times G_E$ a linear operator $A(C,E)$ on the factor with coordinates $D,F,k,a$;
2. a bit-valued function $\digamma_{\mathrm{out}}:\{0,1\}^{n_C}\times G_E\to\{0,1\}$;
such that
$$
R=\sum_{C\in\{0,1\}^{n_C}}\sum_{E\in G_E}\Pi_{C,E}\otimes A(C,E)
\quad\text{on the sectors with valid }E,
$$
with $R e_x=0$ for basis vectors with reserved $E$ (S7); here the tensor product splits $H=H_{C,E}\otimes H_{D,F,\mathrm{aux}}$ on each valid sector, and the read-out value at $x=(C,D,E,F,k,a)$ is $\digamma_{\mathrm{out}}(C,E)$ when $E$ is valid and $0$ when it is reserved. A phase-B read may mix slots (the operator $A(C,E)$ is arbitrary on the remaining factor, including the slot and reserved $F$- or slot-patterns), and its action depends only on $(C,E)$. (S3)

**Read-out projectors.** For a read at step $j$, write $\digamma_{\mathrm{out},j}(x)$ for its read-out value at $x$ (the composition of the tuple map of the read with its bit-valued function). The read-out projector at bit $y$ is the diagonal operator $P_j(y)$ with
$$
P_j(y)e_x=1_{\{\digamma_{\mathrm{out},j}(x)=y\}}\,e_x .
$$
When the read-out is the value of a designated coordinate bit, this is the coordinate projector of [Spectral Bounds for Matrix Products](spectral-bounds-for-matrix-products.html).

## The step, the correction and the relative rank

**Definition (relative rank).** For an operator $\mathcal K:H\to H$, $\operatorname{relrk}(\mathcal K)=\operatorname{rank}(\mathcal K)/2^N$. (S4)

**Definition (correction).** A correction at scale $s>1$ is an operator $C:H\to H$ with $\operatorname{relrk}(C)\le s^{-3000}$.

**Definition (step).** A step $j$ consists of a phase $p_j\in\{\mathrm A,\mathrm B\}$, a read $(R_j,\digamma_{\mathrm{out},j})$ of that phase, and a correction $C_j$. The step operator is
$$
M_j=(I+C_j)R_j,
$$
the read followed by the correction, and the read-out projector at bit $y$ is $P_j(y)$. (S5)

**Remark (additive reading).** The recorded hypothesis says "a read followed by a correction of relative rank at most $s^{-3000}$"; the specification writes the composition $(I+C_j)R_j$. If the correction is read additively as $R_j+C_j$, the rank bound and the hypothesis list (L1)–(L8) are unchanged; only the formula for the step operator changes.

## The circuit and the two phase budgets

**Definition (structured-read circuit).** A structured-read matrix-product circuit is the data: $N$ and the split $(n_C,n_D,n_E,n_F,n_{\mathrm{aux}})$ with the groups $G_E,G_F$; the slot number $\kappa$ and the encoding of the auxiliary block; the number of steps $r$ and the phases $p_1,\dots,p_r\in\{\mathrm A,\mathrm B\}$; the masks and reads $(R_j,\digamma_{\mathrm{out},j})$ of the indicated phases; the corrections $C_j$; $L_{\mathrm{in}}$ and $L_{\mathrm{out}}$; and two nonnegative real numbers $b_A,b_B$.

**Definition (phase budgets).** The two phase budgets are the nonnegative reals $b_A$ and $b_B$ attached to phases A and B. The recorded statement fixes them only by the two inequalities of (L7); the specification keeps them as data of the circuit and reads the pair as the bit capacities of the two phases: the first covers the follower sizes up to a term proportional to $n_D$, and the combined budget covers the memory up to the same term. A circuit is **budget-admissible** if both inequalities of (L7) hold. (S6)

## The parameter list and the inequalities of Lemma 17.1

**The parameters.**

| symbol | meaning |
|---|---|
| $N$ | number of memory bits, $\dim H=2^N$ |
| $n_C,n_D,n_E,n_F,n_{\mathrm{aux}}$ | bit lengths of the five blocks, $N=\sum$ |
| $G_E,G_F$ | follower groups, finite products of finite cyclic groups |
| $J$ | common multiple of the cyclic factor orders |
| $m$ | number of distinct prime divisors of $J$ |
| $\kappa$ | number of slots, $n_\kappa=\lceil\log_2\kappa\rceil\le n_{\mathrm{aux}}$ |
| $\epsilon$ | fixed exponent, $\epsilon>0$ |
| $s$ | scale, $s=J^{\epsilon}$ |
| $M$ | growth bound in $n_F\le Mn_D$ |
| $c$ | fixed constant in the two budget inequalities |
| $b_A,b_B$ | phase budgets |
| $r$ | number of steps and of output bits |
| $R_j,\digamma_{\mathrm{out},j}$ | read operator and read-out value of step $j$ |
| $\mu_j,\tau_j$ | masks of a phase-A read |
| $C_j$ | correction of step $j$ |
| $P_j(y)$ | read-out projector |
| $g$ | certificate gap, $g=s^{-52}$ |
| $\delta$ | placement displacement, $\delta^2=s^{-50}/N$ |

The symbol $c$ is the fixed constant of the two budget inequalities; it is unrelated to the controller $C$. The correction at step $j$ is written $C_j$; the subscript distinguishes it from the controller $C$. The growth bound $M$ of (L4) is distinct from the step operators $M_j$.

**The hypotheses of Lemma 17.1.** With $s=J^{\epsilon}$, $M\ge1$ and $c\ge0$, a structured-read circuit satisfies the hypotheses when:

(L1) $\epsilon>0$ is fixed and $s>1$;
(L2) $n_{\mathrm{aux}}\le N/s^{2}$;
(L3) $n_D\ge N/s$;
(L4) $n_F\le M n_D$;
(L5) $(1+m)\log_2 J=o(n_D)$;
(L6) (polynomially bounded prime divisors) there is a fixed integer $D_0$ such that every prime divisor $p$ of $J$ satisfies $p\le N^{D_0}$;
(L7) $b_A\ge n_E+n_F-c\,n_D$ and $b_A+b_B\ge N-c\,n_D$;
(L8) every step is a read followed by a correction of relative rank at most $s^{-3000}$, that is, $\operatorname{relrk}(C_j)\le s^{-3000}$ for $1\le j\le r$.

(L2), (L3), (L4), (L5) and the two lines of (L7) are the parameter inequalities of the lemma; (L6) is the phrase "polynomially bounded prime divisors"; (L8) is the rank bound. The statement of the lemma, recorded in [Spectral Bounds for Matrix Products](spectral-bounds-for-matrix-products.html), concludes that the circuit tensor of such a circuit has a certificate with bound $w-g$, $g=s^{-52}$, which the transfer theorem of [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html) excludes.

## What the definition fixes and what it does not

**Fixed.** The split of the $N$ memory bits into five coordinate blocks; the slot coordinate inside the auxiliary block; the two read forms with their dependency sets; the diagonal form of a phase-A read; the $(C,E)$-block form of a phase-B read with slot mixing allowed; the slice formula with the read-out projectors; the relative-rank correction and the step operator $(I+C_j)R_j$; the two phase budgets and their inequalities; the literal list (L1)–(L8).

**The choices (S1)–(S7).** (S1) the auxiliary block includes the slot coordinate and $n_E,n_F$ are bit lengths; (S2) a phase-A read is diagonal with a single scalar table through $(k,E+\mu,F+\tau)$; (S3) a phase-B read is block-diagonal in $(C,E)$ with an arbitrary operator on the remaining factor; (S4) relative rank is $\operatorname{rank}/2^N$; (S5) the step is $(I+C_j)R_j$; (S6) the phase budgets are data constrained only by (L7); (S7) the encodings are injective and reserved patterns act as $0$ with read-out value $0$.

**Not fixed by the recorded statement.** The elementary gate set that realises a read; the maps $\mu_j,\tau_j$; the internal cyclic decomposition of $G_E,G_F$; the size parameter in "polynomially bounded prime divisors" (taken as $N^{D_0}$ in (L6)); the order of the phases in a circuit; the additive versus composition reading of the correction; any bound on $b_A,b_B$ beyond (L7); the number of slots $\kappa$ beyond $n_\kappa\le n_{\mathrm{aux}}$; and the realisation of a designated read-out as a coordinate factor.

**Existence.** The definition does not construct a circuit meeting (L1)–(L8), and proves no theorem about one. The existence of a structured-read circuit with these parameters is open; [Arithmetic Tensor Geometry and the Number-Theoretic Conjectures: What the Corpus Holds and What Is Open](arithmetic-tensor-geometry-and-the-number-theoretic-conjectures-what-the-corpus-holds-and-what-is-open.html) records the conditional row of the claim table.

## Consistency check

The numerical hypotheses (L1)–(L7) are satisfiable, so the list is not vacuous. Take fixed $s=2$, $\epsilon=1$, $J=2$, $m=1$, $M=1$, $c=0$, and for $N\ge4$ put
$$
n_D=\lceil N/2\rceil,\qquad n_{\mathrm{aux}}=\lfloor N/4\rfloor,\qquad n_E=0,\quad n_F=1,\qquad n_C=N-n_D-n_{\mathrm{aux}},
$$
with $G_E$ trivial and $G_F=\mathbb Z/2\mathbb Z$ (so $J=2$, $m=1$, $n_E=0$, $n_F=1$), $b_A=1$, $b_B=N-1$, and two slots ($\kappa=2$, $n_\kappa=1\le n_{\mathrm{aux}}$). Then:

- $n_{\mathrm{aux}}=\lfloor N/4\rfloor\le N/4=N/s^2$;
- $n_D=\lceil N/2\rceil\ge N/2=N/s$;
- $n_F=1\le M n_D$ for $N\ge4$;
- $(1+m)\log_2 J=2=o(n_D)$ as $N\to\infty$;
- $2\le N^{D_0}$ with $D_0=1$ for $N\ge4$;
- $b_A=1\ge n_E+n_F-c\,n_D=1$ and $b_A+b_B=N\ge N-c\,n_D=N$;
- $n_C=N-\lceil N/2\rceil-\lfloor N/4\rfloor\ge0$ for $N\ge4$;
- the zero correction has relative rank $0\le 2^{-3000}$, so (L8) holds for any read.

The example shows that the inequalities constrain the proportions of the split and the budgets, not the existence of a circuit computing the target; no hypothesis bounds $n_C$, and the numerical constraints bind $n_{\mathrm{aux}}$ small and $n_D$ large.

## Summary

A structured-read matrix-product circuit is fixed as a product-basis memory of $N$ bits split into the controllers $C,D$, the followers $E,F$ in finite products of cyclic groups, and the auxiliary block carrying the slot coordinate; reads are diagonal slot-preserving operators whose action factors through $(k,E+\mu(k,C),F+\tau(k,C,D))$ in phase A, and $(C,E)$-block operators with arbitrary remaining factor in phase B; each step is the read followed by a correction of relative rank at most $s^{-3000}$; the slice is $V_y=L_{\mathrm{out}}P_r(y_r)M_r\cdots P_1(y_1)M_1L_{\mathrm{in}}$; and the hypotheses of Lemma 17.1 are the inequalities (L1)–(L8), with the two phase budgets $b_A,b_B$ entering only through the two budget inequalities. The list is non-vacuous and the existence of a circuit meeting it is open.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $N$ | Memory bits, $\dim H=2^N$ |
| $n_C,n_D,n_E,n_F,n_{\mathrm{aux}}$ | Coordinate block lengths |
| $C,D$ | Controllers |
| $E,F$ | Followers, elements of $G_E,G_F$ |
| $k$ | Slot coordinate, $0\le k<\kappa$ |
| $J$, $m$ | Common multiple of the cyclic factor orders; number of its distinct prime divisors |
| $s$ | Scale, $s=J^\epsilon$ |
| $\mu,\tau$ | Masks of a phase-A read |
| $\digamma_{\mathrm{read}},\digamma_{\mathrm{out}}$ | Read scalar function and read-out bit |
| $C_j$ | Correction at step $j$ |
| $P_j(y)$ | Read-out projector |
| $b_A,b_B$ | Phase budgets |

## Further Reading

- [Spectral Bounds for Matrix Products](spectral-bounds-for-matrix-products.html), for the slice formula, the placement and the statement of Lemma 17.1.
- [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html), for the transfer theorem that excludes a certificate of bound $w-g$.
- [Arithmetic Tensor Geometry and the Number-Theoretic Conjectures: What the Corpus Holds and What Is Open](arithmetic-tensor-geometry-and-the-number-theoretic-conjectures-what-the-corpus-holds-and-what-is-open.html), for the status of the $n^{9/4}$ claim.
- [Modular Spectral Flats and Cube-Exclusion Acceleration](modular-spectral-flats-and-cube-exclusion-acceleration.html), for trivalent programs and cube exclusion in the same geometric setting.
- [The Half-Perimeter Functional and the Sum Bound](the-half-perimeter-functional-and-the-sum-bound.html), for the functional $H$ and the half-perimeter.
- Volker Strassen, "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152.
- Peter Bürgisser, Michael Clausen and M. Amin Shokrollahi, *Algebraic Complexity Theory* (Springer, 1997), for tensor rank and matrix multiplication.
