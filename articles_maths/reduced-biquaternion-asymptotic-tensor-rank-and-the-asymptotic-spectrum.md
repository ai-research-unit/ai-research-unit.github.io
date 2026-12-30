# __Reduced Biquaternion Asymptotic Tensor Rank and the Asymptotic Spectrum__

## Introduction

A **tensor** over the reduced biquaternion register is an element of $A^{\otimes k}\cong\mathbb C^{2^{k}}$ (*Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras $\mathbb C^{2^{n}}$ and the Subsystem Cuts*). The **tensor rank** is the least number of product (separable) tensors summing to it; the **asymptotic rank** is the growth rate of the rank of the tensor powers; the **asymptotic spectrum** is the set of the monotone, multiplicative, additive invariants. This article develops the ranks and the asymptotic spectrum of the tensors over the reduced register.

**The results.**
1. **The tensors.** $T=\sum_{\sigma}t_\sigma f_\sigma\in A^{\otimes k}$: a vector of $2^{k}$ coordinates in the atomic basis; the **product tensors** are $u_1\otimes\cdots\otimes u_k$ (the rank-one tensors), separable tensors.
2. **The tensor rank.** $R(T)=\min\{r:T=\sum_{i=1}^{r}u_{1}^{(i)}\otimes\cdots\otimes u_{k}^{(i)}\}$: the minimal number of the product decompositions; $R(T)\le2^{k}$ — the rank is at most the number of the coordinates $2^{k}$ (the atomic idempotents are product tensors since $f_\sigma=\bigotimes_j\Pi_{\mathrm{id},\sigma_j\sigma_j}$).
3. **The rank bounds.** For every bipartition $S|S^{c}$ the flattening $T^{S}$ is a $2^{|S|}\times2^{|S^{c}|}$ matrix of rank $R_S(T)$, and $R(T)\ge R_S(T)$, hence $R(T)\ge\max_SR_S(T)$; the upper bound $R(T)\le2^{k}$ is item 2.
4. **The rank one.** $R(T)=1$ iff $T$ is a product tensor: a tensor of the form $\otimes_j u_j$.
5. **The asymptotic rank.** $\underline R(T)=\lim_{n}\tfrac1nR(T^{\otimes n})$; the limit exists (submultiplicativity: $R(T^{\otimes(m+n)})\le R(T^{\otimes m})R(T^{\otimes n})$); $\underline R(T)\le R(T)$; the strict inequality is possible in general (the asymptotic rank problem).
6. **The asymptotic spectrum.** A spectral point is a function $\varphi$ on the tensors with: $\varphi(T)\ge0$; $\varphi(T\otimes T')=\varphi(T)\varphi(T')$; $\varphi(T+T')\le\varphi(T)+\varphi(T')$; $\varphi$ monotone under the restriction (the flattening); $\varphi(T)\le R(T)$. The spectrum $\mathcal X$ is the set of all such.
7. **The rank from the spectrum.** The spectral lower bound is $R(T)\ge\max_{\varphi\in\mathcal X}\varphi(T)$ (since $\varphi(T)\le R(T)$); Strassen's theorem: $\underline R(T)=\max_{\varphi\in\mathcal X}\varphi(T)$ for the asymptotic rank, the spectrum separating the asymptotic rank; in the reduced register the equality at level $1$ holds directly.
8. **The classical spectrum.** In the reduced register the tensors are diagonal; the max-norm $\varphi_{\max}(T)=\max_\sigma|t_\sigma|$ is a spectral point and the spectrum consists of the max-norm and its compositions $\psi\circ\varphi_{\max}$ with the monotone functions $\psi$ fixing $1$; for the diagonal tensors the rank is exactly the number of non-zero coordinates (each atomic idempotent is a product tensor and they are linearly independent): the rank is the **support size**.
9. **The asymptotic ranks of the diagonal tensors.** $R(T)=\#\operatorname{supp}T$; $R(T^{\otimes n})=(\#\operatorname{supp}T)^{n}$; $\underline R(T)=\#\operatorname{supp}T$: the asymptotic rank equals the rank (no advantage).
10. **The interpretation.** The tensors over the reduced register are the diagonal tensors; the rank is the support size; the asymptotic rank equals the rank; the spectrum is the max-norm; the "quantum" asymptotic rank gap does not occur.

**The warning.** The rank of a diagonal tensor is its support size, and the tensor powers multiply the supports: the asymptotic rank is the rank; hence the asymptotic-spectrum machinery is trivial in the reduced register (the spectral points collapse to the max-norm).

**The boundaries.** The tensor products: *Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras $\mathbb C^{2^{n}}$ and the Subsystem Cuts*; the registers: *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*; the general theory: *Asymptotic Tensor Rank and the Asymptotic Spectrum*.

**Notation.** $T\in A^{\otimes k}$; $R(T)$ the rank; $\underline R(T)$ the asymptotic rank; $\mathcal X$ the asymptotic spectrum; $\varphi$ a spectral point.

## The Rank of a Tensor

**Definition.** $R(T)=\min\{r:T=\sum_{i=1}^{r}u_1^{(i)}\otimes\cdots\otimes u_k^{(i)}\}$.

**Theorem (the diagonal rank = support).** For $T=\sum_\sigma t_\sigma f_\sigma$: $R(T)=\#\{\sigma:t_\sigma\ne0\}$.

*Proof.* Each $f_\sigma$ is a product tensor (the atomic idempotents factor) and the $f_\sigma$ are linearly independent: the upper bound $r\le$ the support and the lower bound by the linear independence (a product tensor $u_1\otimes\cdots\otimes u_k$ has the coordinates $\prod_j(u_j)_{\sigma_j}$, and its support is a rectangle; a sum of $r$ rectangles covers the support: for the diagonal tensors the support is an arbitrary subset, and the rank is the support size by the linear algebra: the $f_\sigma$ are the standard basis).

**Theorem (the flattening bounds).** For every cut $S|S^{c}$: the flattening $T^{S}$ is a $2^{|S|}\times2^{|S^{c}|}$ matrix, of rank $R_S(T)$; $R(T)\ge R_S(T)$; $R(T)\ge\max_SR_S(T)$.

*Proof.* The rank of a sum of $r$ product terms is at most $r$; the matrix rank of $T^S$.

**Theorem (the submultiplicativity).** $R(T\otimes T')\le R(T)R(T')$; $R(T^{\otimes(m+n)})\le R(T^{\otimes m})R(T^{\otimes n})$.

*Proof.* The product of the decompositions.

## The Asymptotic Rank and the Spectrum

**Definition (asymptotic rank).** $\underline R(T)=\lim_n\tfrac1nR(T^{\otimes n})$; the limit exists by submultiplicativity (Fekete's lemma).

**Definition (the asymptotic spectrum).** A spectral point is a map $\varphi$ from the tensors to $[0,\infty)$ with: $\varphi(T\otimes T')=\varphi(T)\varphi(T')$; $\varphi(T+T')\le\varphi(T)+\varphi(T')$; $\varphi(T')\le\varphi(T)$ if $T'$ is a restriction (a flattening) of $T$; $\varphi(T)\le R(T)$ — the last is a consequence; the spectrum $\mathcal X$ is the set of the spectral points.

**Theorem (the spectral lower bound).** $\underline R(T)\ge\max_{\varphi\in\mathcal X}\varphi(T)$; in the reduced register the equality holds (the diagonal case).

*Proof.* $\varphi(T^{\otimes n})=\varphi(T)^{n}\le R(T^{\otimes n})$ gives $\varphi(T)\le\underline R(T)$; the diagonal case: the max-norm is a spectral point and equals the support size.

**Theorem (the spectrum of the diagonal tensors).** For the diagonal tensors the spectral points are the functions $\varphi=|\cdot|_{\max}\circ$ (a monotone) and the rank itself — $\varphi(T)=|T|_{\max}$ (the max of the coordinate absolute values) is multiplicative and subadditive; $|T|_{\max}\le R(T)$ — in fact $|T|_{\max}\le\#\operatorname{supp}\le R(T)$; the spectral bound gives $\underline R(T)\ge|T|_{\max}$ and the rank $R(T)=\#\operatorname{supp}$ is itself a spectral point (multiplicative and subadditive on the diagonal tensors).

*Proof.* The max-norm's multiplicativity; the support's multiplicativity and subadditivity.

## The Asymptotic Rank of the Diagonal Tensors

**Theorem (the exact value).** $R(T^{\otimes n})=(\#\operatorname{supp}T)^{n}$; $\underline R(T)=\#\operatorname{supp}T=R(T)$.

*Proof.* The support of the tensor power is the product of the supports; the rank is the support size.

**Corollary (no asymptotic gap).** $\underline R(T)=R(T)$ for every tensor of the reduced register: there is no strict asymptotic-rank gap.

*Proof.* The theorem.

## Summary

| object | reduced |
|---|---|
| tensor | $T=\sum_\sigma t_\sigma f_\sigma\in A^{\otimes k}$ |
| product tensor | $\otimes_ju_j$; the atomic idempotents factor |
| rank | $R(T)=\#\operatorname{supp}T$ |
| flattening | $R_S(T)$; $R\ge\max_SR_S$ |
| asymptotic rank | $\underline R(T)=R(T)$ (no gap) |
| spectrum | the max-norm and the support; spectral and actual rank coincide |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $R(T)$ | tensor rank | this article |
| $\underline R(T)$ | asymptotic rank | this article |
| $\varphi$ | spectral point | this article |

## Further Reading

- [Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras $\mathbb C^{2^{n}}$ and the Subsystem Cuts](tensor-products-of-reduced-biquaternion-algebras-the-real-splitting-the-algebras-c-2n-and-the-subsystem-cuts.html), for the tensors.
- [Reduced Biquaternion Spectral Points and the Restriction Order](reduced-biquaternion-spectral-points-and-the-restriction-order.html), for the spectral points.
- [Asymptotic Tensor Rank on an Informational Sector](asymptotic-tensor-rank-on-an-informational-sector.html), for the general theory.
