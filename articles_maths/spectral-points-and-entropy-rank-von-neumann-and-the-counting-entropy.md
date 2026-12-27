# __Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy__

## Introduction

Three quantities carry the name entropy on the finite-dimensional side of the corpus, and they answer three different questions. A **spectral point** is a monotone multiplicative functional on tensor placements and a **flattening rank** is its basic example; a **von Neumann entropy** is a function of a state of an algebra; the **ternary counting entropy** $h(\gamma,\alpha,\beta)$ is a term of the modular two-error bound. This article separates them, states the exact relation between a flattening rank and the entropy of the reduced slice of a tensor, and records which of the three is a spectral point and which is not. The relation is an inequality — $S\le\log_2 r$, with equality only for a maximally entangled state of equal Schmidt rank — and the von Neumann entropy is not a spectral point: it is multiplicative but neither monotone under the restriction order nor additive on direct sums.

The definitions of placement, spectral point and the restriction order are those of [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html) and [Spectral Points and the Restriction Order](spectral-points-and-the-restriction-order.html); the asymptotic spectrum and its theorem are those of [Asymptotic Tensor Rank on an Informational Sector](asymptotic-tensor-rank-on-an-informational-sector.html). The state, the partial trace and the entropy are those of [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html) and [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html). The counting entropy is the one of [The Method of Types on an Informational Sector](the-method-of-types-on-an-informational-sector.html), and its use in the lower bound is [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html). The biquaternion instance of the same three quantities is [Biquaternion Spectral Points and the Restriction Order](biquaternion-spectral-points-and-the-restriction-order.html).

## Placements, Flattenings and Reduced Slices

**Conventions.** $A$ is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with its canonical trace $\tau$ and $A\cong\bigoplus_iM_{n_i}(\mathbb C)$, of complex dimension $d=\dim_{\mathbb C}A=\sum_in_i^2$. A **placement** is a tensor $T\in\bigotimes_{x\in I}V_x$ on a finite index set $I$, with each $V_x$ a finite-dimensional complex vector space; for the algebra factor $V_x=A$, and for a matrix module $V_x=\mathbb C^{n_i}$ (the conventions of *Spectral Points on an Informational Sector*). Entropies are in **bits** throughout this article; a value in nats is converted by $S_{\text{bit}}=S_{\text{nat}}/\ln2$.

**Definition (flattening).** Let $I=S\sqcup S^{c}$ be a bipartition of the index set with both parts nonempty. Put $V_S=\bigotimes_{x\in S}V_x$ and $V_{S^c}=\bigotimes_{x\in S^c}V_x$. The **flattening** of $T$ across the cut $S:S^{c}$ is the linear map
$$
T_{S:S^{c}}:V_S^{*}\longrightarrow V_{S^{c}}
$$
obtained by regrouping the factors. Its matrix rank is the **flattening rank** $\operatorname{rank}_{S:S^{c}}(T)$.

**Definition (reduced slice and its entropy).** Let $T\in V_S\otimes V_{S^{c}}$ be nonzero and let $M=T_{S:S^{c}}$ be its flattening matrix. The **reduced slice** of $T$ on $S$ is the positive operator
$$
\rho_S(T)=\frac{M^{*}M}{\|T\|^{2}}\in\operatorname{End}(V_S),
$$
of trace one; the reduced slice on $S^{c}$ is $MM^{*}/\|T\|^{2}$. The **entropy of the reduced slice** is the von Neumann entropy
$$
S(\rho_S(T))=-\operatorname{tr}\bigl(\rho_S(T)\log_2\rho_S(T)\bigr),
$$
computed by the spectral resolution of $\rho_S(T)$. Since $M^{*}M$ and $MM^{*}$ have the same nonzero eigenvalues, the two reduced slices have the same nonzero spectrum and the same entropy; $\rho_S(T)$ is the state of $\operatorname{End}(V_S)\cong M_{d_S}(\mathbb C)$ induced by the ray of $T$. When $V_S$ is a matrix module $\mathbb C^{n_i}$, the algebra $\operatorname{End}(V_S)$ is the block $M_{n_i}(\mathbb C)$ itself, so $\rho_S(T)$ is a state of the informational sector of that block. For the algebra factor $V_x=A$ of dimension $d$, the reduced slice lives in $\operatorname{End}(A)\cong M_d(\mathbb C)$, not in $A$; the two coincide only when $A$ is a single matrix block.

**Definition (Schmidt coefficients and weights).** Let $r=\operatorname{rank}_{S:S^{c}}(T)$ and let $\sigma_1\ge\cdots\ge\sigma_r>0$ be the nonzero singular values of $M$. The numbers $p_i=\sigma_i^{2}/\|T\|^{2}$ are the **Schmidt weights** of $T$ across the cut; they sum to $1$ and they are the nonzero eigenvalues of $\rho_S(T)$ with multiplicity. The tensor is **maximally entangled across the cut** when the nonzero singular values are equal, $\sigma_1=\cdots=\sigma_r$.

## Rank, Entropy and the Equality Case

**Proposition (flattening rank counts the Schmidt coefficients).** For every nonzero placement $T$ and every bipartition $S:S^{c}$, the flattening rank $\operatorname{rank}_{S:S^{c}}(T)$ equals the number $r$ of nonzero Schmidt coefficients of $T$ across the cut, and the flattening rank is at most the tensor rank, $\operatorname{rank}_{S:S^{c}}(T)\le R(T)$.

*Proof.* The singular value decomposition of the flattening writes $T=\sum_{i=1}^{r}\sigma_i u_i\otimes v_i$ with orthonormal $u_i,v_i$; this is the Schmidt decomposition, and its length is the number of nonzero singular values. A decomposition of $T$ into $R(T)$ simple tensors gives a flattening of matrix rank at most $R(T)$, which is the second assertion (as in *Asymptotic Tensor Rank on an Informational Sector*).

**Theorem (entropy is bounded by the logarithm of the flattening rank).** For every nonzero placement $T$ and every cut $S:S^{c}$, with $r=\operatorname{rank}_{S:S^{c}}(T)$ and Schmidt weights $p_1,\dots,p_r$,
$$
S(\rho_S(T))=-\sum_{i=1}^{r}p_i\log_2p_i\ \le\ \log_2r=\log_2\operatorname{rank}_{S:S^{c}}(T),
\qquad\text{equivalently}\qquad
2^{S(\rho_S(T))}\le\operatorname{rank}_{S:S^{c}}(T).
$$
Equality holds if and only if $p_1=\cdots=p_r=1/r$, that is, if and only if $T$ is maximally entangled across the cut. For a state $\rho$ of a finite-dimensional algebra with canonical trace, $S(\rho)\le\log_2\operatorname{rank}\rho$ with equality if and only if $\rho$ is the normalised projection onto its support.

*Proof.* The weights $p_i$ form a probability vector on $r$ points. Jensen's inequality applied to the concave function $t\mapsto-t\log_2t$ gives $\sum_i p_i\log_2 p_i\ge\sum_i p_i\log_2(1/r)=-\log_2 r$, with equality if and only if all $p_i$ are equal, $p_i=1/r$. For a state, the same computation applies to the nonzero eigenvalues of $\rho$ counted with multiplicity.

**Remark (the equality is one-sided and cut-relative).** The bound $2^{S}\le\operatorname{rank}$ is an inequality of two quantities of different kinds: the left side is a real entropy, the right side an integer. Equality is the exceptional case of equal Schmidt rank; it is not an identity, and it holds at a chosen cut and not at all cuts at once. When $T$ is simple across the cut, $r=1$ and $S=0$, so $2^{0}=1=\operatorname{rank}$; the equality in the trivial case is the normalization of a spectral point, not entanglement.

## The Three Different Quantities

### The Counting Entropy of the Two-Error Bound

The ternary entropy is the Shannon entropy of a three-outcome trial,
$$
h(\gamma,\alpha,\beta)=-\gamma\log_2\gamma-\alpha\log_2\alpha-\beta\log_2\beta,
\qquad \gamma+\alpha+\beta=1,\quad \gamma,\alpha,\beta\ge0,
$$
with $0\log_20=0$. It counts the type class of sequences with frequencies $(\gamma,\alpha,\beta)$, the trinomial coefficient $\binom{n}{n\gamma,\,n\alpha,\,n\beta}\approx2^{nh(\gamma,\alpha,\beta)}$ of [The Method of Types on an Informational Sector](the-method-of-types-on-an-informational-sector.html) and [The Method of Types and the Counting of Errors](the-method-of-types-and-the-counting-of-errors.html). Two values used below: $h(1/2,1/4,1/4)=1.5$ bits, and $h(1/3,1/3,1/3)=\log_23=1.584963$ bits.

In the modular two-error bound the term appears multiplied by the half-perimeter:
$$
\gamma\,w(Y)-P_k(Z)\le\alpha K_L+\beta K_G+\Delta(S)\,h(\gamma,\alpha,\beta),
$$
with $\gamma=1-\alpha-\beta$, $\alpha=\log_2(1+3\epsilon)$, $\beta=B/(B+Q)$; here $w(Y)$ is the wire cost, $P_k$ the flat functional, $K_L,K_G$ the geometric errors and $\Delta(S)$ the half-perimeter of *Arithmetic Tensor Geometry* and *The Modular Two-Error Bound and Cube-Exclusion Compression*. The product $\Delta(S)h(\gamma,\alpha,\beta)$ counts the ways to place the corrections, one binary choice per correction site, and the companion term $\Delta(S)\log_2(2+h_m)$ carries the denominator of the high-precision error. The quantity is a classical Shannon entropy of an empirical type: it has no state space, no reduced slice, no tensor placement argument and no monotonicity or multiplicativity axiom under the restriction order. It is an additive error term in a lower bound, not a spectral point.

### The von Neumann Entropy

For a state $\rho$ of $A$ the von Neumann entropy is $S(\rho)=-\tau(\rho\log\rho)$ of [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html). On a pure bipartite state it equals the entropy of the reduced slice, the entanglement entropy of [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html). It is additive on tensor products of states, concave on mixtures and nondecreasing under unital channels; it is not a function of a tensor placement's rank, and the inequality of the Theorem is the only general relation between the two.

### The Flattening Rank and the Spectral Point

The flattening rank $\operatorname{rank}_{S:S^{c}}$ is a spectral point of [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html): it is normalized to $1$ on a nonzero simple tensor and to $0$ on the zero tensor, monotone under the restriction order, multiplicative under tensor products and additive on direct sums in separate blocks. The entropy $S$ and the exponential $2^{S}$ are not: the next section exhibits the two failures.

## The von Neumann Entropy Is Not a Spectral Point

**Proposition (normalization and multiplicativity hold).** For nonzero placements $T,T'$ and a cut $S:S^{c}$, put $\sigma_S(T)=2^{S(\rho_S(T))}$ and $\sigma_S(0)=0$. Then $\sigma_S$ equals $1$ on a nonzero tensor simple across the cut, is invariant under nonzero scalars, and is multiplicative:
$$
\sigma_S(T\otimes T')=\sigma_S(T)\,\sigma_S(T').
$$

*Proof.* A tensor simple across the cut has reduction $\rho_S$ of rank one, hence pure, $S=0$ and $\sigma_S=1$. Scaling $T$ by a nonzero scalar leaves $\rho_S$ unchanged. The flattening of a tensor product across a cut that respects the two placements is the Kronecker product $M\otimes M'$ up to the ordering of the factors; then
$$
\rho_S(T\otimes T')=\frac{(M\otimes M')(M\otimes M')^{*}}{\|T\otimes T'\|^{2}}
=\rho_S(T)\otimes\rho_S(T'),
$$
and the additivity $S(\rho\otimes\rho')=S(\rho)+S(\rho')$ of the entropy, proved in *Entropy Rates and Tensor Powers on an Informational Sector*, gives the exponential identity.

**Proposition (monotonicity fails).** There are placements $T'$ and $T$ with $T'\le T$ in the restriction order and $S(\rho_S(T'))>S(\rho_S(T))$. Hence neither $S(\rho_S(\cdot))$ nor $\sigma_S=2^{S(\rho_S(\cdot))}$ is monotone under restriction.

*Proof.* Take the two-factor placement in $\mathbb C^2\otimes\mathbb C^2$
$$
T=e_0\otimes e_0+2\,e_1\otimes e_1,
$$
with $S=\{1\}$ the cut. Its flattening is the diagonal matrix $\operatorname{diag}(1,2)$, the Schmidt weights are $(1/5,4/5)$, and
$$
S(\rho_S(T))=h_2(1/5)=0.721928\ \text{bits}.
$$
The linear map $L=\operatorname{diag}(1,\tfrac12)$ on the first factor, $Le_0=e_0$ and $Le_1=\tfrac12e_1$, gives
$$
T'=(L\otimes I)T=e_0\otimes e_0+e_1\otimes e_1,
$$
of Schmidt weights $(1/2,1/2)$ and entropy $S(\rho_S(T'))=1$ bit. The relation $T'=(L\otimes I)T$ is exactly the restriction order of *Spectral Points on an Informational Sector*, and $1>0.721928$. The flattening rank is $2$ for both tensors, so no monotonicity of a spectral point is contradicted.

**Proposition (direct-sum additivity fails).** There are tensors $T_1,T_2$ in separate blocks with
$$
\sigma_S(T_1\oplus T_2)\ne\sigma_S(T_1)+\sigma_S(T_2).
$$

*Proof.* Take the one-factor-against-one-factor tensors in separate blocks
$$
T_1=e_0\otimes e_0,\qquad T_2=2\,e_1\otimes e_1 .
$$
Each has a simple flattening, hence $\sigma_S(T_1)=\sigma_S(T_2)=1$. The direct sum $T_1\oplus T_2$ has flattening the diagonal matrix $\operatorname{diag}(1,2)$, weights $(1/5,4/5)$ and entropy $h_2(1/5)=0.721928$ bits, so
$$
\sigma_S(T_1\oplus T_2)=2^{0.721928}=1.649385,\qquad
\sigma_S(T_1)+\sigma_S(T_2)=1+1=2.
$$
The two differ. The flattening rank is additive here ($2=1+1$), which shows that the failure belongs to the entropy and not to the dimension count.

**Corollary (the entropy of a reduced slice is not a spectral point).** The map $\sigma_S$ fails the monotonicity and direct-sum axioms of a spectral point; the entropy $S(\rho_S(\cdot))$ is additive on tensor products and concave on mixtures but is not a spectral point. The flattening ranks, and the support functionals, are the spectral points of this comparison; the spectral-point sentence of *Asymptotic Tensor Rank on an Informational Sector* carries this qualification.

## Rank and Entropy on Small Placements

In every line below $e_0,e_1$ is an orthonormal basis of a two-dimensional factor and the cut is the displayed one; the numbers are recomputed directly from the definitions, on at most eight amplitudes per state.

| Placement and cut | Flattening rank $r$ | Schmidt weights | $S$ (bits) | $2^{S}$ versus $r$ |
|---|---:|---|---:|---|
| Simple $e_0\otimes e_0$, $1:1$ | $1$ | $(1)$ | $0$ | $2^{0}=1=r$, equality (trivial) |
| $I_2=e_0\otimes e_0+e_1\otimes e_1$, $1:1$ | $2$ | $(1/2,1/2)$ | $1$ | $2^{1}=2=r$, equality (maximal) |
| $e_0\otimes e_0+2e_1\otimes e_1$, $1:1$ | $2$ | $(1/5,4/5)$ | $0.721928$ | $1.649385<2$ |
| $D_3=e_0^{\otimes3}+e_1^{\otimes3}$, single-factor cut | $2$ | $(1/2,1/2)$ | $1$ | $2=2$, equality |
| $T_3=e_0e_0e_1+e_0e_1e_0+e_1e_0e_0$, single-factor cut | $2$ | $(2/3,1/3)$ | $0.918296$ | $1.889<2$ |
| GHZ $\tfrac1{\sqrt2}(e_{000}+e_{111})$, $1:2$ cut | $2$ | $(1/2,1/2)$ | $1$ | $2=2$, equality |
| $W$ $\tfrac1{\sqrt3}(e_{001}+e_{010}+e_{100})$, $1:2$ cut | $2$ | $(2/3,1/3)$ | $0.918296$ | $1.889<2$ |

**Reading the table.** At a single-factor cut the flattening of $D_3$ is the identity $I_2$ and the flattening of $T_3$ is the matrix $\begin{pmatrix}0&1&1&0\\1&0&0&0\end{pmatrix}/\sqrt3$, while the flattening of the balanced two-term state is $\begin{pmatrix}1&0&0&0\\0&0&0&1\end{pmatrix}/\sqrt2$ and that of the three-term one-excitation state has the same rows as $T_3$. The rank of a flattening is $2$ in all four cases, while the entropy distinguishes the balanced case from the one-excitation case: the first is maximally entangled across the cut and the second is not. The tensor rank of $T_3$ is $3$, as in *Asymptotic Tensor Rank on an Informational Sector*, and no flattening rank and no reduced-slice entropy sees that $3$; the rank and the entropy read one cut at a time.

**Where the equality lives.** The equality $2^{S}=r$ holds exactly at the cuts where the nonzero Schmidt coefficients are equal: $I_2$, the balanced two-term state $D_3$ and GHZ at the cuts displayed, and not for the one-excitation state $T_3$ or $W$, nor for $e_0\otimes e_0+2e_1\otimes e_1$. The entropic values of the balanced two-term and three-term one-excitation states coincide with the reductions recorded in [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html) and in the physics multi-qubit article, in nats; here they are in bits. In the biquaternion three-factor case the single-factor reductions have the same spectra, $(1/2,1/2)$ for the balanced two-term state and $(2/3,1/3)$ for the three-term one-excitation state.

## Two Asymptotic Objects

The phrase **asymptotic entropy spectrum** names two objects of the corpus that must not be merged.

- The **asymptotic spectrum** $\Delta$ of Strassen is the set of spectral points $\digamma_{\mathrm{spt}}$, with $R_\infty(T)=\max_{\digamma_{\mathrm{spt}}\in\Delta}\digamma_{\mathrm{spt}}(T)$; it is a compact space of multiplicative monotone functionals on tensor placements and none of its points is the von Neumann entropy. The flattening ranks are its simplest members; the maximum is the asymptotic rank, of [Asymptotic Tensor Rank on an Informational Sector](asymptotic-tensor-rank-on-an-informational-sector.html).
- The **entropy rate** is $h(\rho)=\lim_nS(\rho_n)/n$ for a sequence of states $\rho_n$ on $A^{\otimes n}$, of [Entropy Rates and Tensor Powers on an Informational Sector](entropy-rates-and-tensor-powers-on-an-informational-sector.html); for a product sequence $\rho^{\otimes n}$ the rate is $S(\rho)$. It is a limit of state entropies and has no tensor-rank argument.

The two are taken over different objects — a tensor and its tensor powers against a sequence of states — and no theorem in the corpus identifies them. A statement about an asymptotic spectral value $R_\infty$ and a statement about an entropy rate are statements about different limits.

## Warnings and Scope

1. **Rank is not entropy.** The flattening rank is a dimension count, an integer spectral point; the entropy of the reduced slice is a real concave function of a state. The only general relation is $2^{S}\le r$, with equality only for equal nonzero Schmidt coefficients.
2. **The von Neumann entropy is not a spectral point.** The entropy itself is $0$ on nonzero simple tensors rather than $1$; its exponential $\sigma_S=2^{S(\rho_S(\cdot))}$ is multiplicative and normalised, but $\sigma_S$ is not monotone under the restriction order and not additive on direct sums; the two counterexamples are the two propositions above. The entropy functionals of the source sentence are not to be counted among the spectral points.
3. **The counting entropy is not a von Neumann entropy.** The ternary entropy $h(\gamma,\alpha,\beta)$ is the Shannon entropy of a three-outcome type; it counts correction placements in the two-error bound and has no state space.
4. **The entropy of a reduced slice depends on the cut.** A $k$-factor tensor carries one such entropy per bipartition cut; a maximally entangled state across one cut need not be maximally entangled across another. The entropy sees a single flattening and cannot recover the tensor rank, as $T_3$ shows.
5. **No equality with entanglement measures beyond the pure bipartite cut.** For a mixed state on a bipartite register the von Neumann entropy of the state is bounded by $\log_2\operatorname{rank}$ as well, but the rank here is the rank of the state, not a flattening rank; the two ranks are different objects.

## Summary

| object | value | axioms it satisfies | axioms it fails |
|---|---|---|---|
| flattening rank $\operatorname{rank}_{S:S^{c}}(T)$ | integer $r\ge1$ | normalization, monotonicity, multiplicativity, direct-sum additivity | — (spectral point) |
| von Neumann entropy $S(\rho_S(T))$ | real $\ge0$ | invariance under scaling, additivity on tensor products | monotonicity under restriction, direct-sum additivity |
| exponential $\sigma_S(T)=2^{S(\rho_S(T))}$ | real $\ge1$ | normalization, multiplicativity | monotonicity, direct-sum additivity (not a spectral point) |
| counting entropy $h(\gamma,\alpha,\beta)$ | real $\ge0$ | — | no state-space or tensor axioms; a Shannon entropy of a type |

The inequality $2^{S(\rho_S(T))}\le\operatorname{rank}_{S:S^{c}}(T)$ holds on every cut, with equality if and only if the nonzero Schmidt coefficients of $T$ across the cut are equal.

## Summary of Notation

| Symbol | Meaning | Role |
|---|---|---|
| $T\in\bigotimes_{x\in I}V_x$ | tensor placement | the object whose rank and reduced slices are read |
| $T_{S:S^{c}}$ | flattening matrix across the cut $S:S^{c}$ | its rank is the flattening rank $r$ |
| $r=\operatorname{rank}_{S:S^{c}}(T)$ | number of nonzero Schmidt coefficients | the spectral point of the comparison |
| $\sigma_i$ | nonzero singular values of $T_{S:S^{c}}$ | Schmidt coefficients |
| $p_i=\sigma_i^{2}/\|T\|^{2}$ | Schmidt weights | probability vector entering the entropy |
| $\rho_S(T)=M^{*}M/\|T\|^{2}$ | reduced slice on $S$ | a state of $\operatorname{End}(V_S)$ |
| $S(\rho_S(T))$ | entropy of the reduced slice, in bits | bounded by $\log_2r$ |
| $h(\gamma,\alpha,\beta)$ | ternary counting entropy | the correction count of the two-error bound |
| $\Delta(S)$ | half-perimeter of the point set $S$ | the coefficient multiplying the counting entropy |

## Further Reading

- [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html). The definition of a spectral point and the sum bound.
- [Asymptotic Tensor Rank on an Informational Sector](asymptotic-tensor-rank-on-an-informational-sector.html). Rank, flattenings, the asymptotic rank and Strassen's spectral theorem.
- [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html). Reduced states and entanglement entropy.
- [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html). The von Neumann entropy and the Umegaki relative entropy.
- [The Method of Types on an Informational Sector](the-method-of-types-on-an-informational-sector.html). The ternary entropy and the type count.
- [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html). The term $\Delta(S)h(\gamma,\alpha,\beta)$ in the two-error bound.
- [Entropy Rates and Tensor Powers on an Informational Sector](entropy-rates-and-tensor-powers-on-an-informational-sector.html). The entropy rate of a sequence of states.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The biquaternion three-factor examples and their entropic spectra.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The physics multi-qubit article with the GHZ/$W$ table.
