# __The Primal Face of the Two-Error Bound: Decompositions and the Achievability Question__

## Introduction

The two-error bound is one-sided. If a product $Y$ of shared indices on a finite planar set $S$ is written as
$$
Y=Z+G+L,\qquad Z\in2^{-b}\mathbb Z,\qquad G\in2^q\mathbb Z,
$$
with a small relative norm error in $L$, then the spectral value $P(Z)$ of the small-denominator summand is bounded below in terms of $w(Y)$ and the two error parameters. The bound produces no object: it excludes a small value of $P(Z)$ and gives no tensor that attains one. The opposite face — the **primal** face — is the supply of explicit decompositions of a tensor and of the upper bounds on spectral value that a decomposition yields. A lower bound is sharp only against a primal object that meets it, and the question whether the constants of the two-error bound can be met is the achievability question of this article.

This article fixes the primal object as a decomposition of a tensor into simple tensors, proves the decomposition bound $P(T)\le\Delta(S)\log_2R(T)$ and its asymptotic form with the asymptotic rank, applies it to the diagonal law and to sums of products of shared indices, defines the primal value $\digamma_{\mathrm{prim}}(Y;b,q,\varepsilon)$ of a two-error decomposition, computes it exactly in the zero-error case, relates it to rank bounds on witnesses, and states the achievability questions that remain open. Every proposition below is elementary and proved; no theorem of the corpus identifies $P$ with $\Delta(S)\log_2R$ in general, and no achievability theorem is claimed. The article is the primal counterpart of [The Two-Error Bound for Products of Shared Indices](the-two-error-bound-for-products-of-shared-indices.html) and [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html); the status of the item is recorded in [Arithmetic Tensor Geometry and the Number-Theoretic Conjectures: What the Corpus Holds and What Is Open](arithmetic-tensor-geometry-and-the-number-theoretic-conjectures-what-the-corpus-holds-and-what-is-open.html).

## The primal object

Let $S\subset\mathbb R^2$ be a nonempty finite point set with $\Delta(S)>0$, where $\Delta(S)$ is half the perimeter of the convex hull of $S$, and let a finite-dimensional vector space $V_x$ over a field $F$ be given at each $x\in S$, with $V_x=\mathbb C$ for a complex placement. A placement is a tensor
$$
T\in\bigotimes_{x\in S}V_x .
$$
For the shared index $D_I(d)$ below the space is $\mathbb C^d$ at each $x\in I$, with standard basis $e_1,\dots,e_d$, and the one-dimensional trivial space (factor $1$) at each $x\in S\setminus I$, following the convention of [Wire Capacity and the Two-Error Bound](wire-capacity-and-the-two-error-bound.html).

**Definition (primal object).** A **primal object** for $T$ is a decomposition
$$
T=\sum_{\jmath=1}^{r}\bigotimes_{x\in S}v_{x,\jmath}
$$
into $r$ nonzero simple tensors. Its **length** is $r$; the least length is the tensor rank $R_F(T)$, written $R(T)$ when the field is fixed, and the zero tensor has rank $0$. A decomposition in which each $v_{x,\jmath}$ ranges over a prescribed subset of $V_x$ (for instance only basis vectors, or only rational vectors) is a primal object **with that restriction**.

The rank is monotone under the restriction order and submultiplicative under tensor products; its exponential growth rate is the asymptotic rank $R_\infty(T)=\lim_nR(T^{\otimes n})^{1/n}$. The definitions and the elementary properties are in [Asymptotic Tensor Rank and the Asymptotic Spectrum](asymptotic-tensor-rank-and-the-asymptotic-spectrum.html) and [Asymptotic Tensor Rank on an Informational Sector](asymptotic-tensor-rank-on-an-informational-sector.html); a single flattening is a linear map obtained by regrouping the factors, and its matrix rank is at most $R(T)$, hence at most $R_\infty(T)$.

**Spectral value.** By the planar theorem of [Wire Capacity and the Two-Error Bound](wire-capacity-and-the-two-error-bound.html), a compatible ordinary complex spectral functional on placements on $S$ has the form
$$
H(T)=\Delta(S)\log_2\sigma_S(T)
$$
on sets with $\Delta(S)>0$, where $\sigma_S$ is a simple-tensor indicator: $\sigma_S\ge0$, $\sigma_S$ is $1$ on every nonzero simple tensor and $0$ on the zero tensor, monotone under restriction, multiplicative under tensor products and additive on direct sums of separate blocks. The **spectral value** is the pointwise supremum
$$
P(T)=\sup_HH(T),
$$
over all compatible complex systems on the plane (the systems normalised by the flat law $H(D_I(d))=\Delta(I)\log_2d$), as in [Spectral Points and the Restriction Order](spectral-points-and-the-restriction-order.html) and [The Half-Perimeter Functional and the Sum Bound](the-half-perimeter-functional-and-the-sum-bound.html). On a product $Y$ of shared indices the flat law holds for every system counted in the supremum, so multiplicativity gives $P(Y)=w(Y)$.

## The decomposition bound

**Proposition (decomposition bound).** Let $T$ be a nonzero tensor on $S$ with $\Delta(S)>0$, and let $T=\sum_{\jmath=1}^{r}\bigotimes_{x\in S}v_{x,\jmath}$ be a primal object of length $r$. Then for every compatible complex spectral functional $H$,
$$
H(T)\le\Delta(S)\log_2 r,
$$
and consequently
$$
P(T)\le\Delta(S)\log_2R(T),\qquad
P(T)\le\Delta(S)\log_2R_\infty(T).
$$

*Proof.* Let $W_{\jmath}=\bigotimes_{x\in S}v_{x,\jmath}$. The direct sum $\bigoplus_{\jmath=1}^{r}W_{\jmath}$ on $r$ separate blocks has $\sigma_S(\bigoplus_{\jmath} W_{\jmath})=\sum_{\jmath}\sigma_S(W_{\jmath})=r$, since each $W_{\jmath}$ is either zero or a nonzero simple tensor. The direct sum is mapped to $\sum_{\jmath} W_{\jmath}=T$ by the restriction that identifies the blocks; monotonicity of $\sigma_S$ under restriction gives
$$
\sigma_S(T)\le\sigma_S\Bigl(\bigoplus_{\jmath=1}^{r}W_{\jmath}\Bigr)=r ,
$$
and $H(T)=\Delta(S)\log_2\sigma_S(T)\le\Delta(S)\log_2r$. Taking the infimum over all decompositions gives $P(T)\le\Delta(S)\log_2R(T)$. For the asymptotic form, take tensor powers: $\sigma_S(T^{\otimes n})=\sigma_S(T)^n$ gives $H(T^{\otimes n})=nH(T)$ for every compatible $H$, so $P(T^{\otimes n})=nP(T)$; applying the first bound to $T^{\otimes n}$ and taking $n$-th roots gives $P(T)\le\Delta(S)\log_2R(T^{\otimes n})^{1/n}$, and the limit $n\to\infty$ is $\Delta(S)\log_2R_\infty(T)$. $\square$

**Remark (the bound is one-sided).** The decomposition bound is an inequality and not an identity. A nonzero simple tensor has $R=1$ and $P=0$, so equality holds there; the diagonal law below gives equality on products of shared indices. For a general tensor the corpus has no theorem asserting equality. Rank itself is not a spectral point: it is monotone and submultiplicative but not multiplicative. Strassen's theorem identifies the asymptotic rank with the supremum of the spectral points (see [Asymptotic Tensor Rank and the Asymptotic Spectrum](asymptotic-tensor-rank-and-the-asymptotic-spectrum.html)). Whether the same identification holds for the geometric functional $P$ — whether $P(T)=\Delta(S)\log_2R_\infty(T)$ — is Question C below.

## The diagonal law is attained

**Proposition (shared indices and products).** For a nonempty $I\subseteq S$ and $d\ge1$, let $D_I(d)=\sum_{\jmath=1}^{d}\bigotimes_{x\in I}e_{\jmath}$ be the shared index on $I$ of size $d$, placed on $S$ with the trivial factor at $S\setminus I$.

1. $P(D_I(d))=\Delta(I)\log_2d=w(D_I(d))$; and $R(D_I(d))=d$ when $|I|\ge2$, while $R(D_I(d))=1$ when $|I|=1$.
2. For a product $Y=\bigotimes_\kappa D_{I_\kappa}(d_\kappa)$ of shared indices on subsets of $S$, $P(Y)=w(Y)$; the expanded decomposition has length $\prod_\kappa d_\kappa$, so $P(Y)\le\Delta(S)\log_2\prod_\kappa d_\kappa$.
3. For every $n\ge1$, $P(Y^{\otimes n})=n\,w(Y)$ and $R(Y^{\otimes n})\le(\prod_\kappa d_\kappa)^n$.

*Proof.* (1) The expression $D_I(d)=\sum_{\jmath=1}^{d}\bigotimes_{x\in I}e_{\jmath}$ is a primal object of length $d$. For $|I|\ge2$, any nontrivial bipartition of $I$ turns the flattening of $D_I(d)$ into a diagonal matrix with $d$ nonzero entries, so the flattening rank is $d$ and $R(D_I(d))\ge d$; for $|I|=1$, $D_I(d)$ is a nonzero vector, simple, of rank $1$. The upper bound $R\le d$ is the displayed decomposition. The lower bound $P(D_I(d))\ge\Delta(I)\log_2d$ is the flat law $H(D_I(d))=\Delta(I)\log_2d$, valid for every system counted in the supremum $P$; the upper bound is the decomposition bound with $R=d$ when $|I|\ge2$ and with $R=1$, $\Delta(I)=0$ when $|I|=1$. (2) Every system counted in $P$ is multiplicative under tensor products and satisfies the flat law, so $H(Y)=\sum_\kappa H(D_{I_\kappa}(d_\kappa))=\sum_\kappa\Delta(I_\kappa)\log_2d_\kappa=w(Y)$, and the systems are nonempty; taking the supremum gives $P(Y)=w(Y)$. (3) Multiplicativity of $\sigma_S$ in tensor powers gives $H(Y^{\otimes n})=n\,H(Y)=n\,w(Y)$, hence $P(Y^{\otimes n})=n\,w(Y)$; the decomposition of the tensor power is the $n$-fold product of the expanded decomposition, of length $(\prod_\kappa d_\kappa)^n$. $\square$

**Remark (the triangle).** For the unit equilateral triangle $S$, $\Delta(S)=3/2$; for $d=2$ one has $w(D_S(2))=3/2$ and $R(D_S(2))=2$. This is the elementary excess of [Wire Capacity and the Two-Error Bound](wire-capacity-and-the-two-error-bound.html): a pair of vertices carries a wire of cost $1$ per bit, while the three-terminal shared index has half-perimeter $3/2$.

## Structured primal objects

The primal object used by the per-copy corollary is not a single decomposition but a sum of products of shared indices.

**Proposition (sum of wire products).** If $T=\sum_{\jmath=1}^{m}W_{\jmath}$ with each $W_{\jmath}$ a product of shared indices on nonempty subsets of $S$, then
$$
P(T)\le\max_{1\le\jmath\le m}w(W_{\jmath})+\Delta(S)\log_2m,
\qquad
P(T)\le\Delta(S)\log_2\Bigl(\sum_{\jmath=1}^{m}2^{w(W_{\jmath})/\Delta(S)}\Bigr).
$$

*Proof.* For every compatible $H$, the sum bound of [The Half-Perimeter Functional and the Sum Bound](the-half-perimeter-functional-and-the-sum-bound.html) gives $H(\sum_{\jmath} W_{\jmath})\le\max_{\jmath} H(W_{\jmath})+\Delta(S)\log_2m$; since $H(W_{\jmath})=w(W_{\jmath})$ for every compatible $H$, the first inequality follows after taking the supremum over $H$. The second is the exponential form $\Delta(S)\log_2\sum_{\jmath}2^{H(W_{\jmath})/\Delta(S)}$ of the same bound. $\square$

This is the dual side of the per-copy corollary: a tensor that is a sum of $2^{o(n)}$ tensor restrictions of products of wires cannot have $P$ smaller than $n\,w(Y)-o(n)$ at the top summand. It also shows the shape of the object that a primal theory has to construct: a product of shared indices, or a short sum of them, whose spectral value is explicitly computable from the decomposition and whose rank is explicitly bounded.

## The primal value of a two-error decomposition

Let $Y$ be a product of shared indices on $S$ with $\Delta(S)>0$. Since the entries of $D_I(d)$ are $0$ and $1$ and a product of such tensors has entries in $\{0,1\}$, the entries of $Y$ are in $\{0,1\}$ and $Y\in\mathbb Z$.

**Definition (two-error witness).** For integers $b\ge0$, $q\ge1$ and a real $\varepsilon\in[0,1)$, a **two-error witness** for $(Y;b,q,\varepsilon)$ is a triple $(Z,G,L)$ of tensors on $S$ with
$$
Y=Z+G+L\quad\text{entrywise},\qquad Z\in2^{-b}\mathbb Z,\qquad G\in2^q\mathbb Z,\qquad \|L\|_F\le\varepsilon\|Y\|_F .
$$

**Definition (primal value).** The **primal value** of $(Y;b,q,\varepsilon)$ is
$$
\digamma_{\mathrm{prim}}(Y;b,q,\varepsilon)=\inf\{P(Z): (Z,G,L)\text{ a two-error witness for }(Y;b,q,\varepsilon)\}.
$$

**Proposition (witnesses exist; trivial upper bound).** For every $b\ge0$, $q\ge1$ and $\varepsilon\ge0$ the triple $(Y,0,0)$ is a two-error witness: $Y\in2^{-b}\mathbb Z$ because $Y$ has integer entries, $0\in2^q\mathbb Z$, and $\|0\|_F\le\varepsilon\|Y\|_F$. Hence $\digamma_{\mathrm{prim}}(Y;b,q,\varepsilon)\le P(Y)=w(Y)$.

**Remark (positivity).** A nonzero tensor $T$ receives a nonzero simple tensor as a restriction (apply coordinate functionals extracting a nonzero coefficient), so $\sigma_S(T)\ge1$ and $H(T)\ge0$ for every system counted in $P$; hence $P(T)\ge0$ for $T\ne0$. A witness for $(Y;b,q,\varepsilon)$ with $\varepsilon<1$ has $Z\ne0$: if $Z=0$ then $G$ has even integer entries ($q\ge1$ and $Y$ has entries in $\{0,1\}$), each nonzero entry of $Y$ is at distance at least $1$ from every even integer, and $\|L\|_F=\|Y-G\|_F\ge\|Y\|_F$, so $\|L\|_F\le\varepsilon\|Y\|_F$ forces $\varepsilon\ge1$. Therefore $0\le\digamma_{\mathrm{prim}}(Y;b,q,\varepsilon)\le w(Y)$.

**Proposition (the planar bound as a lower bound).** Let $(Z,G,L)$ be a two-error witness for $(Y;b,q,\varepsilon)$. Put
$$
\alpha=\log_2\Bigl(1+3\frac{\|L\|_F}{\|Y\|_F}\Bigr),\qquad\beta=\frac{b}{b+q}.
$$
If $\alpha+\beta<1$, then
$$
P(Z)\ge(1-\alpha-\beta)w(Y)-(\alpha+\beta)\operatorname{diam}(S)\log_2D_Y-\Delta(S)\log_2 3,
$$
where $D_Y$ is the number of entries of $Y$ including zeros. Put $\alpha_\varepsilon=\log_2(1+3\varepsilon)$; if $\alpha_\varepsilon+\beta<1$, then every witness satisfies the same inequality with $\alpha$ replaced by $\alpha_\varepsilon$ (the right-hand side is nonincreasing in $\alpha$), and hence
$$
\digamma_{\mathrm{prim}}(Y;b,q,\varepsilon)\ge(1-\alpha_\varepsilon-\beta)w(Y)-(\alpha_\varepsilon+\beta)\operatorname{diam}(S)\log_2D_Y-\Delta(S)\log_2 3 .
$$

*Proof.* The witness inequality is the planar two-error bound of [The Two-Error Bound for Products of Shared Indices](the-two-error-bound-for-products-of-shared-indices.html), with $P(Y)=w(Y)$ (Proposition above), rewritten in the direction of the lower bound on $P(Z)$. For a witness, $\alpha\le\alpha_\varepsilon$, and $(1-\alpha-\beta)w(Y)-(\alpha+\beta)\operatorname{diam}(S)\log_2D_Y$ is nonincreasing in $\alpha$; so the bound holds with $\alpha_\varepsilon$. Its right-hand side depends only on $(Y;b,q,\varepsilon)$; taking the infimum over witnesses gives the second inequality. $\square$

**The modular form.** Theorem 8.1 of [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html) gives the statement with an even modulus $D\ge2$: write $Y=Z+L+G$ with $Z\in D^{-B}\mathbb Z$ and $G\in D^Q\mathbb Z$, put $\epsilon=\|L\|_F/\|Y\|_F$, $\alpha=\log_2(1+3\epsilon)$, $\beta=B/(B+Q)$, $\gamma=1-\alpha-\beta$, and let $P_k$ be the supremum over the modular $k$-flat with $K_A=\max\{0,P_k(A)-w(Y)\}$. If $\gamma>0$, then
$$
P_k(Z)\ge\gamma\,w(Y)-\alpha K_L-\beta K_G-\Delta(S)\,h(\gamma,\alpha,\beta),
$$
where $h$ is the ternary entropy in bits. For $D=2$ this is the witness notation with $B=b$ and $Q=q$. The quantities $\alpha$, $K_L$ and $K_G$ depend on the witness, so an infimum bound on the modular primal value $\digamma_{\mathrm{prim},k}(Y;b,q,\varepsilon)=\inf P_k(Z)$ follows once they are bounded uniformly over the class (the corpus gives the common geometric bound $\chi$ for $K_L,K_G$). The exact clause used below is the zero-error statement recorded in Theorem 8.1: $P_k(Z)\ge w(Y)$ for every integer tensor $Z$ congruent to $Y$ modulo two.

**Proposition (zero norm error: exact value).** For every $b\ge0$ and $q\ge1$,
$$
\digamma_{\mathrm{prim}}(Y;b,q,0)=w(Y).
$$
Moreover, every witness with $L=0$ has $Z$ integral.

*Proof.* If $L=0$ then $Z=Y-G$ with $G\in2^q\mathbb Z\subseteq\mathbb Z$ and $Y\in\mathbb Z$, so $Z\in\mathbb Z$; and $Z\equiv Y\pmod{2^q}$ implies $Z\equiv Y\pmod2$. The zero-error clause of Theorem 8.1 (stated above in the modular form) gives $P(Z)\ge w(Y)$ for every integer tensor $Z$ congruent to $Y$ modulo two. So every witness with $L=0$ has $P(Z)\ge w(Y)$ and $\digamma_{\mathrm{prim}}(Y;b,q,0)\ge w(Y)$; the trivial witness $(Y,0,0)$ has $P(Z)=P(Y)=w(Y)$, so equality holds. $\square$

**Remark (what the zero-error computation says).** With no norm error the denominator exponent $b$ gives no reduction at all: the primal value stays at $w(Y)$ for every $(b,q)$. The planar bound with $\beta=b/(b+q)$ allows as little as $(1-\beta)w(Y)$ up to its additive terms and is therefore not sharp in this regime; the modular bound with $L=0$ does give $w(Y)$ and is sharp there. The two-error bound's leading coefficient $1-\alpha-\beta$ can be tested only with $\varepsilon>0$, which is the open regime below.

## A rank corollary

**Corollary (rank of a witness).** Let $Y$ be a product of shared indices on $S$ with $\Delta(S)>0$, let $Y^{\otimes n}=Z_n+G_n+L_n$ with $b_n/q_n\to0$ and $\|L_n\|_F/\|Y\|_F^n\to0$, and let $Z_n\in2^{-b_n}\mathbb Z$, $G_n\in2^{q_n}\mathbb Z$. Then every such witness satisfies
$$
R(Z_n)\ge2^{\,n\,w(Y)/\Delta(S)-o(n)}.
$$
For $Y=D_S(d)$ this reads $R(Z_n)\ge d^{\,n-o(n)}$, attained (up to $2^{o(n)}$) by the trivial witness $Z_n=D_S(d)^{\otimes n}$.

*Proof.* The per-copy corollary of [The Two-Error Bound for Products of Shared Indices](the-two-error-bound-for-products-of-shared-indices.html) gives $\liminf_n\frac1nP(Z_n)\ge w(Y)$. The decomposition bound gives $P(Z_n)\le\Delta(S)\log_2R(Z_n)$. Hence
$$
\log_2R(Z_n)\ge\frac{P(Z_n)}{\Delta(S)}\ge\frac{n}{\Delta(S)}\bigl(w(Y)-o(1)\bigr),
$$
which is the stated lower bound; for $Y=D_S(d)$, $w(Y)=\Delta(S)\log_2d$ gives $\log_2R(Z_n)\ge n\log_2d-o(n)$. The trivial witness has $R\le d^n$ by the decomposition of $D_S(d)^{\otimes n}$. $\square$

The corollary is a lower bound on the length of any primal object for a witness; it is dual in form to the flattening rank bound (Theorem 2.1 of [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html)), but it uses the full spectral value $P$ rather than one cut.

## What is achieved and what is open

**Achieved (elementary).** The decomposition bound $P(T)\le\Delta(S)\log_2R(T)$ and its asymptotic form; equality on nonzero simple tensors and on products of shared indices; the sum bound for structured primal objects; the trivial witness, $P(T)\ge0$ for $T\ne0$, and the range $0\le\digamma_{\mathrm{prim}}\le w$; the exact value $\digamma_{\mathrm{prim}}(Y;b,q,0)=w(Y)$ at zero norm error; the rank corollary.

**Question A (sharpness at fixed error).** Fix $Y$ with $\Delta(S)>0$ and $(b,q,\varepsilon)$, put $\alpha=\log_2(1+3\varepsilon)$ and $\beta=b/(b+q)$, suppose $\alpha+\beta<1$, and let $(Z_n,G_n,L_n)$ range over witnesses for $(Y^{\otimes n};b,q,\varepsilon)$. Is the planar lower bound sharp: is
$$
\liminf_{n\to\infty}\frac1n P(Z_n)=(1-\alpha-\beta)w(Y)-(\alpha+\beta)\operatorname{diam}(S)\log_2D_Y
$$
attained by some sequence of witnesses? Equivalently, is the leading coefficient $1-\alpha-\beta$ of the two-error bound attained by an explicit primal object? The corpus contains no witness with $\varepsilon>0$ and no argument for or against this equality.

**Question B (the rate of the deficit).** For sequences with $\alpha_n+\beta_n\to0$, the per-copy bound $\liminf_n\frac1nP(Z_n)\ge w(Y)$ is attained by the trivial sequence $Z_n=Y^{\otimes n}$, $G_n=L_n=0$, $b_n=0$. The substantive question is the quantitative one: for a prescribed rate $\alpha_n+\beta_n\to0$, what is the largest possible deficit $w(Y)-\frac1nP(Z_n)$? Is the deficit of order $(\alpha_n+\beta_n)w(Y)$, as the planar bound would allow, or strictly smaller? A small deficit would make the two-error bound non-sharp at vanishing errors; a deficit of the order of $(\alpha_n+\beta_n)w(Y)$ would show that the bound is asymptotically optimal in its dependence on the error parameters.

**Question C (the geometric identification).** Is $P(T)=\Delta(S)\log_2R_\infty(T)$ for every tensor $T$ on $S$ with $\Delta(S)>0$? The decomposition bound gives $P(T)\le\Delta(S)\log_2R_\infty(T)$; equality holds on simple tensors, on products of shared indices and on shared indices. For a general tensor the corpus has no theorem, and the algebraic analogue (Strassen's identification of the asymptotic rank with the supremum of the spectral points) does not by itself give the geometric statement, because the compatible systems of $P$ are restricted by the flat diagonal law $H(D_I(d))=\Delta(I)\log_2 d$.

**Question D (the field of the primal object).** Over which field is the decomposition taken? The spectral value $P$ is defined by complex functionals, so the decomposition bound over $\mathbb C$ is the one comparable to $P$. A primal theory with decompositions over $\mathbb Q$ (or with integer simple tensors) is the stronger statement and is what a number-field application would require; the rank over $\mathbb Q$ is at least the rank over $\mathbb C$, so the rational upper bound is weaker and the two may differ. The corpus records no example where they differ and no decision of which field the primal face should use.

**Not the same as the rank lower-bound literature.** A lower bound on $R(Z)$ is a statement about all decompositions, and the flattening bound and the Alder–Strassen bound are of that type; the primal face is the opposite direction, an explicit decomposition meeting a lower bound. For matrix multiplication the primal objects are the bilinear algorithms: Strassen's seven products give $R(\langle2,2,2\rangle)\le7$ and $\omega\le\log_2 7$, and the best published bound known to the corpus is $\omega<2.371552$ from an explicit decomposition (see [Complexity Classes, Cook–Levin and the Matrix-Multiplication Exponent](complexity-classes-cook-levin-and-the-matrix-multiplication-exponent.html)). The two-error case has no such record: no witness with $\varepsilon>0$ has been written down.

**What an achievability theorem would have to say.** For a fixed product $Y$, an achievability result would give, for every $(b,q,\varepsilon)$ with $\alpha+\beta<1$, a two-error witness $(Z,G,L)$ together with a primal object for $Z$ of length $r$ such that $\Delta(S)\log_2r$ meets the lower bound up to the stated additive terms. Nothing in the corpus supplies such a witness, and the corpus records the primal (achievability) theory as missing.

## Summary

The primal face of the two-error bound consists of decompositions of a tensor into simple tensors and the upper bounds they give on the spectral value. A decomposition of length $r$ gives $P(T)\le\Delta(S)\log_2R(T)$, and tensor powers give $P(T)\le\Delta(S)\log_2R_\infty(T)$; the bound is attained on simple tensors and on products of shared indices, where $P=w$. For a two-error decomposition $Y=Z+G+L$ the primal value $\digamma_{\mathrm{prim}}(Y;b,q,\varepsilon)=\inf P(Z)$ satisfies $0\le\digamma_{\mathrm{prim}}\le w(Y)$, is bounded below by the two-error bound, and equals $w(Y)$ when $L=0$, because then $Z$ is integral and the modular theorem gives $P(Z)\ge w(Y)$. The two-error bound also gives $R(Z_n)\ge2^{n\,w(Y)/\Delta(S)-o(n)}$ for witnesses at tensor powers. The achievability questions — sharpness at fixed error, the rate of the deficit, the identification $P=\Delta(S)\log_2R_\infty$, and the field of the decomposition — are open.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $T$ | Tensor on $S$ |
| $R(T)$, $R_\infty(T)$ | Tensor rank and asymptotic rank |
| $\Delta(S)$ | Half-perimeter of the convex hull of $S$ |
| $\sigma_S$ | Simple-tensor indicator |
| $H$, $P$ | Compatible spectral functional and its pointwise supremum |
| $D_I(d)$ | Shared index on $I$ of size $d$ |
| $w(Y)$ | Wire cost of a product $Y$ of shared indices |
| $(Z,G,L)$ | Two-error witness: small denominator, divisible, small norm |
| $b,q$ | Denominator and divisibility exponents |
| $\varepsilon$, $\alpha$, $\beta$ | Relative norm error and the two error fractions |
| $\digamma_{\mathrm{prim}}$ | Primal value $\inf P(Z)$ over witnesses |
| $D_Y$ | Number of entries of $Y$ including zeros |

## Further Reading

- [The Two-Error Bound for Products of Shared Indices](the-two-error-bound-for-products-of-shared-indices.html), for the planar two-error bound and the per-copy corollary.
- [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html), for Theorem 8.1 and the exact modular inequality.
- [Wire Capacity and the Two-Error Bound](wire-capacity-and-the-two-error-bound.html), for the planar theorem and the unit-triangle count.
- [Spectral Points and the Restriction Order](spectral-points-and-the-restriction-order.html), for spectral points and the sum bound.
- [Asymptotic Tensor Rank and the Asymptotic Spectrum](asymptotic-tensor-rank-and-the-asymptotic-spectrum.html), for rank, flattenings and Strassen's identification.
- [Complexity Classes, Cook–Levin and the Matrix-Multiplication Exponent](complexity-classes-cook-levin-and-the-matrix-multiplication-exponent.html), for the bilinear algorithms and the exponent $\omega$.
- Volker Strassen, "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152.
- J. M. Landsberg, *Tensors: Geometry and Applications* (American Mathematical Society, 2012).
