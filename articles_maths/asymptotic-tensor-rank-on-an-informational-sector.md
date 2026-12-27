# __Asymptotic Tensor Rank on an Informational Sector__

## Introduction

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with canonical positive trace $\tau$. As a complex vector space $A$ has dimension $d$, and the same is true of every matrix amplification and of the underlying module of a register. A tensor in a tensor product of such vector spaces can be decomposed into a sum of simple tensors; the least number of terms is its **rank**. The rank is submultiplicative under tensor powers; its exponential growth rate is the **asymptotic rank**, and the monotone multiplicative functions that bound it form the **asymptotic spectrum** of Strassen. This article defines rank and restriction, proves the existence of the asymptotic rank, gives the flattening bounds and the standard examples, and states Strassen's spectral theorem. The spectral points themselves are treated in [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html).

The rank is a notion of the underlying complex vector space, not of the involution. For the algebra $A\cong\bigoplus_i M_{n_i}(\mathbb C)$ the underlying vector space has dimension $d=\sum_i n_i^2$; for a register $A^{\otimes k}$ it has dimension $d^k$. The entropy of a state is defined separately in [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html); rank and entropy are different invariants.

## Tensor Rank and Restriction

**Definition.** Let $V_1,\dots,V_k$ be finite-dimensional complex vector spaces. A **simple tensor** is an element of the form
$$
v_1\otimes\cdots\otimes v_k.
$$
The **rank** of a nonzero tensor $T\in V_1\otimes\cdots\otimes V_k$ is the least integer $r$ such that
$$
T=\sum_{i=1}^r v_{1i}\otimes\cdots\otimes v_{ki}.
$$
It is written $R(T)$; the zero tensor has rank $0$.

**Definition (restriction).** For tensors $S,T$ of the same format, $S$ is **subordinate** to $T$, written $S\le T$, if there are linear maps $A_j:V_j\to V_j$ such that
$$
S=(A_1\otimes\cdots\otimes A_k)T.
$$
The relation $\le$ is a preorder: reflexive and transitive, not necessarily antisymmetric.

**Proposition.** If $S\le T$ then $R(S)\le R(T)$. In particular rank is monotone for the restriction order.

*Proof.* Apply the linear maps to each term in a rank decomposition of $T$; a simple tensor is sent to a simple tensor, possibly zero.

**Proposition (submultiplicativity).** For tensors $S$ and $T$,
$$
R(S\otimes T)\le R(S)\,R(T).
$$
For the direct sum in disjoint tensor factors, rank is subadditive:
$$
R(S\oplus T)\le R(S)+R(T).
$$

*Proof.* The tensor product of two decompositions gives $R(S)R(T)$ simple terms; the union of two decompositions gives the sum.

## The Asymptotic Rank

For a tensor $T$, put
$$
a_n=R(T^{\otimes n}).
$$
By submultiplicativity, $a_{m+n}\le a_ma_n$.

**Theorem (existence).** The limit
$$
R_\infty(T)=\lim_{n\to\infty}R(T^{\otimes n})^{1/n}
$$
exists and equals
$$
R_\infty(T)=\inf_{n\ge1}R(T^{\otimes n})^{1/n}.
$$
It is the **asymptotic rank** of $T$.

*Proof.* $\ln a_n$ is subadditive: $\ln a_{m+n}\le\ln a_m+\ln a_n$. Fekete's lemma gives $\lim(\ln a_n)/n=\inf(\ln a_n)/n$, hence the displayed equality.

**Immediate bounds.**
1. $R_\infty(T)\le R(T)$, taking $n=1$.
2. For every linear map $L$ that is a restriction, $R_\infty(LT)\le R_\infty(T)$, because $R((LT)^{\otimes n})\le R(T^{\otimes n})$.
3. $R_\infty(T\otimes S)\le R_\infty(T)R_\infty(S)$ (submultiplicativity passes to the limit).

## Flattenings

**Definition.** A **flattening** of $T\in V_1\otimes\cdots\otimes V_k$ is the image of $T$ under regrouping the factors into two groups, giving a linear map (a matrix)
$$
T_{A:B}:V_A^*\longrightarrow V_B.
$$
The **flattening rank** is the matrix rank of $T_{A:B}$.

**Proposition.** For every bipartition $A:B$,
$$
\operatorname{rank}_{A:B}(T)\le R(T).
$$
Consequently
$$
\operatorname{rank}_{A:B}(T^{\otimes n})=\operatorname{rank}_{A:B}(T)^n\le R(T^{\otimes n}),
$$
and taking $n$-th roots gives
$$
\operatorname{rank}_{A:B}(T)\le R_\infty(T).
$$

*Proof.* A simple tensor is sent by the flattening to a rank-one matrix, so a decomposition into $r$ simple tensors gives a matrix of rank at most $r$. The matrix rank is multiplicative under tensor products, $\operatorname{rank}_{A:B}(T^{\otimes n})=\operatorname{rank}_{A:B}(T)^n$.

**The flattening bound is not always tight.** For $k\ge3$ the maximum of the flattening ranks can be strictly smaller than the tensor rank; the asymptotic spectrum supplies sharper multiplicative monotones.

## Examples

### Simple and Matrix Tensors

1. A nonzero simple tensor has rank $1$ and $R_\infty=1$.
2. The identity tensor in a two-dimensional factor $V=\mathbb C^2$,
   $$
   I_2=e_0\otimes e_0+e_1\otimes e_1,
   $$
   has rank $2$: the flattening is the identity matrix of rank $2$, and the display is a decomposition into two simple tensors. Hence $R(I_2)=R_\infty(I_2)=2$.
3. The $n$-fold identity tensor $\sum_{x\in\{0,1\}^n}e_x\otimes e_x$, with $e_x$ the computational basis vector, has rank $2^n$ and asymptotic rank $2^n$.

### Diagonal Two-Term and Three-Term One-Excitation Tensors

Let $e_0,e_1$ be a basis of a two-dimensional factor.

**Diagonal two-term tensor.** Put
$$
D_3=e_0\otimes e_0\otimes e_0+e_1\otimes e_1\otimes e_1.
$$
It is a sum of two simple tensors. Its flattening across any single factor is the identity $I_2$, of rank $2$, so $R(D_3)=2$. Its tensor powers are the identity-type tensors with rank $2^n$, so
$$
R_\infty(D_3)=2.
$$

**Three-term one-excitation tensor.** Put
$$
T_3=e_0\otimes e_0\otimes e_1+e_0\otimes e_1\otimes e_0+e_1\otimes e_0\otimes e_0.
$$
It has rank $3$. The upper bound is the display. For the lower bound, suppose $T_3$ were a sum of two simple tensors. Group the first factor against the other two. The slice of $T_3$ with first index $1$ is the rank-one matrix $e_0\otimes e_0$ (up to position), while the slice with first index $0$ is the swap matrix $e_0\otimes e_1+e_1\otimes e_0$, of rank $2$. A two-term sum $u_1\otimes R_1+u_2\otimes R_2$ of rank-one matrices $R_1,R_2$ has a rank-one slice at a nonzero linear combination only when $R_1,R_2$ share a left or right factor (or one coefficient vanishes); in that case every linear combination of $R_1,R_2$ has rank at most one. That contradicts the rank-two slice. Hence $R(T_3)\ge3$, so $R(T_3)=3$. Its asymptotic rank is at least the maximal flattening rank $2$ and at most $3$:
$$
2\le R_\infty(T_3)\le3.
$$
The exact value of the asymptotic rank of the three-term one-excitation tensor is a separate nontrivial question and is not asserted here.

## The Asymptotic Spectrum

**Definition.** The **asymptotic spectrum** $\Delta$ of tensors (in a fixed format or in all formats) is the set of functions
$$
\sigma:\{\text{nonzero tensors}\}\longrightarrow\mathbb R_{>0}
$$
such that:

1. **Normalization:** $\sigma(v_1\otimes\cdots\otimes v_k)=1$ for every nonzero simple tensor.
2. **Monotonicity:** if $S\le T$ then $\sigma(S)\le\sigma(T)$.
3. **Multiplicativity:** $\sigma(S\otimes T)=\sigma(S)\sigma(T)$.
4. **Additivity under direct sum:** $\sigma(S\oplus T)=\sigma(S)+\sigma(T)$ for tensors in direct-sum formats.

**Theorem (Strassen).** For every tensor $T$,
$$
R_\infty(T)=\max_{\sigma\in\Delta}\sigma(T).
$$
The maximum is attained, and the spectrum is a compact Hausdorff space in the topology of pointwise convergence. For a scale $a>0$, the associated spectral functional is $H=a\log_2\sigma$; its sum bound and monotonicity properties are proved in [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html).

*Proof sketch.* Every $\sigma\in\Delta$ satisfies $\sigma(T)\le R_\infty(T)$: monotonicity and normalization give $\sigma(T)\le R(T)$, multiplicativity gives $\sigma(T)^n=\sigma(T^{\otimes n})\le R(T^{\otimes n})$, and taking $n$-th roots gives the bound. The hard direction is the separation theorem: the set of functions defined by the tensor powers and their duals separates the spectral values, and a compactness argument produces a spectral point attaining the supremum; with the bound $\sigma(T)\le R_\infty(T)$ for every $\sigma$ this gives the identity. Strassen's original proof uses the theory of compact convex sets and the asymptotic rank as a support function. The theorem is stated here and used in [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html); the finite-dimensional examples above are consistent with it.

**What the spectrum contains.**
- The flattening ranks $\operatorname{rank}_{A:B}$ (suitably normalized on simple tensors) are spectral points; they give the lower bounds of the previous section.
- The **support functionals** are further spectral points; they are multiplicative and monotone. The **entropy** $S(\rho_S(T))$ of a reduced slice is not a spectral point: $2^{S}$ is multiplicative and normalized, but it is neither monotone under the restriction order nor additive on direct sums; see [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html).
- The maximum over the spectrum is the asymptotic rank; it can be strictly smaller than the ordinary rank, which is the content of Strassen's asymptotic rank problem.

## Warnings and Scope

1. **Rank is not entropy.** The flattening rank is a dimension count; the entropy of a reduced state is a different function. The spectral points relevant to the informational theory are not identified with the von Neumann entropy of a single state; on a bipartite pure placement the two satisfy $2^{S}\le\operatorname{rank}$ with equality only for a maximally entangled state of equal Schmidt rank, as in [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html).
2. **The asymptotic rank is not additive in general.** It is submultiplicative and monotone, and the spectral theorem represents it as a maximum of multiplicative functions, not as an additive function of the whole tensor.
3. **Border rank is not treated.** The rank defined here is the exact rank; border rank and its asymptotic theory are a different invariant.
4. **No equality with entanglement measures is asserted.** The examples show that flattening ranks and asymptotic ranks are algebraic invariants; a claim that one of them equals an entropic quantity requires a separate theorem.

## Summary

| notion | definition | property |
| --- | --- | --- |
| rank $R(T)$ | least number of simple tensors | monotone under restriction |
| asymptotic rank | $\lim R(T^{\otimes n})^{1/n}$ | exists by submultiplicativity |
| flattening rank | rank of regrouped matrix | $\le R_\infty(T)$ |
| simple tensor | one product term | $R=R_\infty=1$ |
| identity $I_2$ | $e_0\otimes e_0+e_1\otimes e_1$ | $R=R_\infty=2$ |
| diagonal two-term $D_3$ | $e_0^{\otimes3}+e_1^{\otimes3}$ | $R=R_\infty=2$ |
| three-term one-excitation $T_3$ | $e_0^{\otimes2}\otimes e_1+e_0\otimes e_1\otimes e_0+e_1\otimes e_0^{\otimes2}$ | $R=3$, $2\le R_\infty\le3$ |
| asymptotic spectrum | monotone multiplicative normalized functions | Strassen: $R_\infty=\max_\Delta\sigma$ |

## Further Reading

- [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html). The spectral points and their order.
- [Asymptotic Tensor Rank and the Asymptotic Spectrum](asymptotic-tensor-rank-and-the-asymptotic-spectrum.html). The classical Part V article on Strassen's theory.
- [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html). Tensor products and the diagonal two-term and three-term one-excitation tensors.
- [Large Deviations on an Informational Sector](large-deviations-on-an-informational-sector.html). Exponential rates and entropy.
- [The Finite-Dimensional Lifts of the Classical Asymptotic Theorems](finite-dimensional-lifts-of-the-classical-asymptotic-theorems.html). The overview of the lifts.
