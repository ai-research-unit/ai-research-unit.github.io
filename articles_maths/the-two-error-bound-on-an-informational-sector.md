# __The Two-Error Bound on an Informational Sector__

## Introduction

The arithmetic tensor geometry of Part IV bounds the asymptotic cost, in bits, of a tensor that approximates a product of shared indices with two simultaneous errors: a small norm error and an error divisible by a high power of the modulus. This article states the bound in the language of the finite-dimensional informational sector of Part V. The algebra is $A=\bigoplus_iM_{n_i}(\mathbb C)$ with its canonical trace and dimension $d=\sum_in_i^2$; a placement is a tensor on a finite planar point set; a shared index is the diagonal tensor of a chosen basis; the spectral points and the half-perimeter functional give the cost; the two-error parameters $\alpha,\beta,\gamma$, the ternary counting entropy and the place transfer are those of Part IV. The article is a bridge and does not reprove the Part IV theorems; it identifies their objects with the placements, spectral points and lattice counts of the informational sector and records the biquaternion instance.

The Part IV source articles are [Arithmetic Tensor Geometry: The Two-Error Bound for Shared Indices](arithmetic-tensor-geometry.html), [The Half-Perimeter Functional and the Sum Bound](the-half-perimeter-functional-and-the-sum-bound.html), [Wire Capacity and the Two-Error Bound](wire-capacity-and-the-two-error-bound.html), [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html) and [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html). The informational objects are [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html), [Bit Accounting on an Informational Sector: Congruence, Dyadic Approximation and Bit Loss](bit-accounting-on-an-informational-sector.html) and [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html). The biquaternion instance is [Biquaternion Bit Accounting: Congruence, Dyadic Approximation and Bit Loss](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html).

## The Finite-Dimensional Setting and the Shared Index

**The algebra and its basis.** Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with canonical positive trace $\tau$; then
$$
A\cong\bigoplus_iM_{n_i}(\mathbb C),\qquad
d=\dim_{\mathbb C}A=\sum_in_i^2,\qquad \tau(1_A)=d .
$$
Fix a complex basis $e_1,\dots,e_d$ of the vector space $A$; the coordinate lattice and the shared indices below are in this basis. A register is $A^{\otimes m}$, of complex dimension $d^m$, with the tensor-product trace.

**Placement.** Let $S\subset\mathbb R^2$ be a nonempty finite set of points. A placement on $S$ assigns to each $x\in S$ a finite-dimensional complex vector space $V_x$ and a tensor
$$
T\in\bigotimes_{x\in S}V_x ;
$$
for the algebra factor $V_x=A$, for a matrix block $V_x=M_{n_i}(\mathbb C)$, for a register $V_x=A^{\otimes m}$. When several formats occur, $V_x$ is a copy of $A^{\otimes m_x}$, with the class of factors held fixed across a placement. The restriction order, spectral points and the sum bound are those of [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html) and [The Half-Perimeter Functional and the Sum Bound](the-half-perimeter-functional-and-the-sum-bound.html).

**Definition (shared index of a basis).** Let $I\subseteq S$ be nonempty and let $d_I\ge1$. In a chosen basis $e_1,\dots,e_{d_I}$ of the factor space at the points of $I$, the **shared index** on $I$ of size $d_I$ is
$$
D_I(d_I)=\sum_{j=1}^{d_I}\bigotimes_{x\in I}e_j,
$$
with factor $1$ at the points of $S\setminus I$; for the algebra factor the factor is the order unit $1_A$. In the informational sector of a single block $M_n(\mathbb C)$, a natural choice is the matrix-unit basis $E_{ab}$, $1\le a,b\le n$, of size $n^2$; for $A=\bigoplus_iM_{n_i}(\mathbb C)$ a basis of $A$ is the union of the block matrix-unit bases, of size $d=\sum_in_i^2$.

**Proposition (the shared index is maximally entangled across every cut).** Let $D_I(d)$ be a shared index and let $I=S_1\sqcup S_2$ be a bipartition. The flattening of $D_I(d)$ across $S_1:S_2$ is the identity matrix $I_d$; hence $\operatorname{rank}_{S_1:S_2}(D_I(d))=d$, the reduced slice is the maximally mixed state $I_d/d$, its entropy is $\log_2d$ bits, and the equality $2^{S}=d$ of [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html) holds.

*Proof.* In the basis $e_j$ the tensor is $\sum_{j=1}^d e_j^{\otimes S_1}\otimes e_j^{\otimes S_2}$; the flattening matrix has the entries $\langle e_k^{\otimes S_1},D_I(d)\cdot e_\ell^{\otimes S_2}\rangle=\delta_{k\ell}$. The reduced slice on $S_1$ or $S_2$ is therefore $I_d/d$, with $d$ equal Schmidt weights $1/d$; the flattening rank is $d$ and the entropy is $-\sum_{j=1}^d(1/d)\log_2(1/d)=\log_2d$.

Thus the cost per bit of a shared index is the geometric half-perimeter of its support, and the entropic reading of the same index is the maximally mixed state across the cut. The spectral point, not the entropy, is what enters the cost bound; the identification of the two values on the shared index is the equality case of the rank--entropy inequality and no more.

## The Half-Perimeter Functional on Placements

For a finite point set $I\subset\mathbb R^2$, let $\Delta(I)$ be half the perimeter of the convex hull of $I$, with the length of a segment for two points and $0$ for a point. On a placement on $S$ the **half-perimeter functional** is
$$
H(T)=\Delta(S)\log_2\sigma_S(T),
\qquad H(D_I(d))=\Delta(I)\log_2d ,
$$
where $\sigma_S$ is a normalized spectral point with $\sigma_S(D_I(d))=d$, extended by multiplicativity under tensor products, additivity on direct sums in separate blocks and invariance under adjoining or deleting a trivial factor. The supremum over the compatible spectral systems is the functional $P=P_2$ of [Wire Capacity and the Two-Error Bound](wire-capacity-and-the-two-error-bound.html); for the modular $k$-flat it is written $P_k$. The functional is monotone under restriction and obeys the geometric sum bound
$$
H\Bigl(\sum_{\jmath=1}^mT_{\jmath}\Bigr)\le\max_{\jmath}H(T_{\jmath})+\Delta(S)\log_2m .
$$
On a product of shared indices
$$
Y=\bigotimes_{\kappa}D_{I_\kappa}(d_\kappa),
\qquad
w(Y)=\sum_{\kappa}\Delta(I_\kappa)\log_2d_\kappa ,
$$
the value is $w(Y)$, and $w$ is additive over the factors.

The sum bound and the spectral point are exactly the Part V objects of [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html); the pointwise supremum $P$ over spectral functionals is the geometric cost of [The Half-Perimeter Functional and the Sum Bound](the-half-perimeter-functional-and-the-sum-bound.html). In the language of [Asymptotic Tensor Rank on an Informational Sector](asymptotic-tensor-rank-on-an-informational-sector.html), $P$ is a scale-$\Delta(S)$ spectral functional and is not the asymptotic rank unless the scale and the spectrum are matched. No step of this article uses the von Neumann entropy of a state as a spectral point.

## The Two Errors

Let $Y$ be a product of shared indices on a finite planar set $S$, with $Y$ in the format of the informational sector at each point, and let $D\ge2$ be an even integer modulus (for the dyadic case $D=2$). Write
$$
Y=Z+L+G,\qquad
Z\in D^{-B}\operatorname{span}_{\mathbb Z}\{e_{j_1}\otimes\cdots\otimes e_{j_{|S|}}\},\qquad
G\in D^{Q}\operatorname{span}_{\mathbb Z}\{e_{j_1}\otimes\cdots\otimes e_{j_{|S|}}\},
$$
where the basis is the chosen basis of the factor space at each point; for the algebra $A$ it is the chosen complex basis of $A$. In coordinates, $Z$ is a dyadic tensor of denominator dividing $D^B$, $G$ is divisible by $D^Q$, and $L$ is the small error. Put
$$
\epsilon=\frac{\|L\|_F}{\|Y\|_F},\qquad
\alpha=\log_2(1+3\epsilon),\qquad
\beta=\frac{B}{B+Q},\qquad
\gamma=1-\alpha-\beta .
$$
The parameter $\alpha$ is the fraction paid for the small error, $\beta$ the fraction paid for the congruence error, and $\gamma$ the fraction left for the lower bound; the condition $\gamma>0$ is the regime in which the bound is informative. In the informational sector, $B$ and $Q$ are exactly the dyadic denominator bits and the congruence bits of [Bit Accounting on an Informational Sector](bit-accounting-on-an-informational-sector.html); on the full complex algebra $A$ there are $2dq$ congruence bits per element, on the Hermitian slice $A^+$ there are $dq$ in a compatible basis, and $\beta=B/(B+Q)$ is the congruence fraction of the bit accounting.

**Theorem (modular two-error bound; Theorem 8.1 of Part IV).** Assume a modular spectral $k$-flat exists. Let $P_k$ be the supremum of ordinary values over $\mathbb R$ or $\mathbb C$ on the $k$-flat, let $h$ be the ternary entropy in bits, and let $K_A=\max\{0,P_k(A)-w(Y)\}$ for $A=L,G$. If $\gamma>0$, then
$$
\gamma\,w(Y)-P_k(Z)\le\alpha K_L+\beta K_G+\Delta(S)\,h(\gamma,\alpha,\beta),
$$
where
$$
h(\gamma,\alpha,\beta)=-\gamma\log_2\gamma-\alpha\log_2\alpha-\beta\log_2\beta,\qquad \gamma+\alpha+\beta=1 .
$$
In particular, $P_k(Z)\ge w(Y)$ for every integer tensor $Z$ congruent to $Y$ modulo two (the case $D=2$, $B=0$, $\epsilon=0$, where $\alpha=\beta=0$, $\gamma=1$). With $G=0$ the same bound holds for arbitrary $Z,L$ over the field, taking $\beta=0$ and requiring $1-\alpha>0$.

*Status.* The theorem is the statement proved in [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html); the geometric bound $\chi$ for $K_L,K_G$ and the cube-exclusion existence of the modular flats are Part IV results. This article does not reprove them; it verifies that the tensor format, the basis and the bit parameters are the finite-dimensional ones of the informational sector. The ternary entropy is the counting entropy of [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html), not a von Neumann entropy.

**Corollary (opposite-coordinate terminals; Corollary 8.5 of Part IV).** Assume a modular $k$-flat exists and let $E\ge1$, $B\ge0$. Take a product $W$ of $E$ binary wires joining $-e_{\jmath}$ to $e_{\jmath}$ for standard basis vectors in $\mathbb R^k$. If a dyadic tensor $Z$ with denominator dividing $2^B$ agrees with $W$ entrywise up to multiples of $2^{4E}$ and absolute errors at most $2^{-4E}$, then for fixed $k$ and $\log_2(B+1)=o(E)$,
$$
P_k(Z)\ge2E-O_k\bigl(1+\log_2(1+B/E)\bigr).
$$
Thus if $B\le E^{1+o(1)}$, the gap $2E-P_k(Z)$ cannot be as large as $E^{1-o(1)}$ as $E\to\infty$.

**The planar form.** For a general finite $S\subset\mathbb R^2$ and $Y=Z+G+L$ with $Z\in2^{-b}\mathbb Z$, $G\in2^q\mathbb Z$, $\alpha=\log_2(1+3\|L\|_F/\|Y\|_F)$, $\beta=b/(b+q)$ and $\alpha+\beta<1$, the planar bound of [Wire Capacity and the Two-Error Bound](wire-capacity-and-the-two-error-bound.html) reads
$$
(1-\alpha-\beta)\,P(Y)-P(Z)
\le(\alpha+\beta)\operatorname{diam}(S)\log_2D_Y+\Delta(S)\log_2 3,
$$
with $D_Y$ the number of entries of $Y$ including zeros. The modular theorem above is the sharper form used in the arithmetic transfer; it removes the separate $\Delta(S)\log_2 3$ loss at the cost of the entropy term and gives $P(Z)\ge w(Y)$ for integral $Z\equiv Y\pmod2$.

## Products, the Per-Copy Form and the Integral Case

For a product $Y=\bigotimes_\kappa D_{I_\kappa}(d_\kappa)$ of shared indices, the per-copy corollary of [The Two-Error Bound for Products of Shared Indices](the-two-error-bound-for-products-of-shared-indices.html) states that if
$$
Y^{\otimes n}=Z_n+G_n+L_n,\qquad
\frac{b_n}{q_n}\to0,\qquad
\frac{\|L_n\|_F}{\|Y\|_F^n}\to0,
$$
with $Z_n\in2^{-b_n}\mathbb Z$ and $G_n\in2^{q_n}\mathbb Z$, then
$$
\liminf_{n\to\infty}\frac1nP(Z_n)\ge w(Y).
$$
If in addition $Z_n$ is a sum of $2^{o(n)}$ tensor restrictions of products of wires on $S$, then some wire product in the sum has weighted wire length at least $n\,w(Y)-o(n)$. For an integer $Z$ congruent to $Y$ modulo two, the modular theorem gives $P(Z)\ge w(Y)$ without a norm error. On the unit equilateral triangle, a product $Y$ of shared bits on the three vertices has $w(Y)=\tfrac32$ per copy, while a pairwise wire has cost $1$ per bit; the bound forces at least $\tfrac32n-o(n)$ bits of wire capacity in some summand.

## Transfer Across Places

The arithmetic input is a tensor over a number field $K$ that approximates a product of shared indices at one embedding and admits certified low-cost approximations at other places. The following two statements are Theorems 16.4 and 16.7 of [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html); they are stated here in the finite-dimensional language, and their proofs are those of the source.

**Theorem (archimedean transfer; 16.4).** Let $X$ be a product of shared labels with value $w$, let $P$ be an accuracy parameter, let $H$ be a size bound with $P\le H\le2^{\operatorname{poly}(P)}$, and let $g$ be a gap with $1/\operatorname{poly}\le g=o(1)$. There is no sequence of tensors $T$ over $K$ of size at most $H$ in the format of $X$ such that:

1. at every embedding $\sigma:K\hookrightarrow\mathbb C$, $\sigma(T)$ has a certificate with bound $w+1$;
2. at one special embedding $\iota$, $\|\iota(T)-X\|_F\le2^{-P^{1/5}}$;
3. at archimedean places of total weight $\rho>0$ (excluding the place of $\iota$), $T$ admits approximations to $Q$ bits by tensors with certificates of bound $w-g$, with $Q\le2^{\operatorname{poly}(P)}$ and $\rho Q\ge H/g^4$, where $\rho$ is the sum of the local degrees of the selected places divided by $[K:\mathbb Q]$.

There is also a congruence version in which condition 2 is replaced by the existence of an integer tensor $Y$ with a certificate of bound $w+1$ such that, for $q=\lfloor P^{1/10}\rfloor$,
$$
Y\equiv X\pmod{2^q},\qquad \|Y\|_F\le2^{H_0},\qquad \|\iota(T)-Y\|_F\le2^{-H_0^4/g}
$$
for some $P\le H_0\le H$.

**Theorem (transfer through a finite prime; 16.7).** With a $p$-adic parameter space and a chart $F(a,b)=0$, $d(a)\ne0$, so that a polynomial has a fixed power basis $U(a)+bV(a)$, one replaces the archimedean approximations at places in a set $\Sigma$ above a fixed prime $p$ by polynomial approximants $F_v(\tau_v)$ of degree at most $P$, with $h_v(T)\le H$ and $\|T-F_v(\tau_v)\|_v\le2^{-Q}$; and at every complex embedding $\sigma$, on a measurable set of at least half the base measure and on every sheet, $\sigma(F_v)$ can be approximated to $QJ^C$ bits by tensors with certificate bound $w-g$. Then no such sequence exists.

**What the transfer uses from the informational sector.** A **polynomial certificate with bound $u$** for a tensor $V$ is a polynomial tensor $\mathcal P$ over $\mathbb Z$ with an assignment $z$ of its parameters such that $V=\mathcal P(z)$ and $P(\mathcal P(z'))\le u$ for every complex assignment $z'$ in the certified domain, with degrees and coefficient norms polynomially bounded and the assigned parameter moduli at most exponential in a fixed polynomially bounded quantity. The proof of the archimedean theorem uses the modular two-error bound, the sum rule of the half-perimeter functional, a covering lemma at the places of $K$, and a truncated trace multiplier; the finite-dimensional matrix-product exclusion (Section 17) uses the same modular bound on the line. The objects carried across places are tensors over the finite-dimensional factors; no state-space positivity is introduced.

## The Biquaternion Instance

Take $A=\mathbb B\cong\mathbb C^4\cong\mathbb R^8$, the biquaternions, with matrix block $M_2(\mathbb C)$ and complex dimension $d=4$. A shared index $D_I(4)$ is the diagonal tensor on four basis states of the chosen biquaternion basis; across any cut its flattening is $I_4$, its reduced slice is $I_4/4$, and its entropy is $\log_24=2$ bits. On the full eight-real-coordinate algebra, congruence modulo $2^q$ fixes $8q$ bits; on the Hermitian slice $\mathbb B_\Psi$, four real coordinates, it fixes $4q$ bits; the congruence fraction is $\beta=b/(b+q)$ (for $b=3$, $q=2$: $\beta=0.6$, with $8q=16$ congruence bits on the full algebra and $4q=8$ on the slice). These are the numbers of [Biquaternion Bit Accounting: Congruence, Dyadic Approximation and Bit Loss](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html); as there, the bits are lattice bits and are not a von Neumann entropy. The ternary entropy $h(\gamma,\alpha,\beta)$ in the modular bound is the counting entropy of [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html), not the entropy $\log_24=2$ bits of the shared index.

**The parameters in the instance.** With $Y=D_I(4)$ and a decomposition $Y=Z+L+G$ on the biquaternion factor, the quantities $B,Q$ are the denominator and congruence exponents of the coordinate lattice of $\mathbb B$; for the Hermitian slice the same parameters apply with the real-coordinate count $4q$ in place of $8q$. No new theorem is needed: the general bound of this article applies verbatim to $d=4$ with the biquaternion basis.

## Scope and Warnings

1. **A lower-bound theory.** The two-error bound forbids a cheap decomposition; it is not an upper bound and not a construction. It does not prove the Riemann hypothesis, the ABC conjecture or Schanuel's conjecture, and no statement in the corpus does. A positivity statement or a primal object would be a different theorem.
2. **Spectral points are not entropies.** The quantity $P_k$ on the $k$-flat is the pointwise supremum of the spectral functional $\Delta(S)\log_2\sigma_S$; the von Neumann entropy of a reduced slice is not a spectral point and the ternary entropy is not a state entropy, as [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html) proves.
3. **Bits are not entropy.** The bits of $\log_2d$ and of the congruence class are lattice counts; they coincide numerically on a maximally entangled shared index and on a uniform type, but the identities are coincidences of the maximally mixed and uniform cases, not identifications of the quantities.
4. **The modulus and the field.** The theorem is stated for an even integer modulus $D\ge2$ and for tensors over $\mathbb R$ or $\mathbb C$; the arithmetic transfer adds the places of a number field and is conditional on the stated covering and certificate hypotheses. The hypotheses of Theorems 16.4 and 16.7 are part of the statements and cannot be dropped.
5. **The planar and modular forms differ.** The planar form keeps a $\Delta(S)\log_2 3$ loss and uses $P$; the modular form uses $P_k$ and the entropy term, and gives the exact integer statement $P(Z)\ge w(Y)$ only in the modular setting with a flat hypothesis.

## Summary

| object | definition | role |
|---|---|---|
| $A$ | finite-dimensional unital complex $\mathrm{C}^*$-algebra, $A\cong\bigoplus_iM_{n_i}(\mathbb C)$ | the algebra; $d=\sum_in_i^2$ |
| $D_I(d)$ | $\sum_{j=1}^d\bigotimes_{x\in I}e_j$ in a chosen basis | shared index; flattening rank $d$, reduced slice $I_d/d$, entropy $\log_2d$ bits |
| $w(Y)$ | $\sum_\kappa\Delta(I_\kappa)\log_2d_\kappa$ | geometric cost of a product of shared indices |
| $H=a\log_2\sigma$ | $\Delta(S)\log_2\sigma_S$ | half-perimeter spectral functional |
| $P_k$ | supremum of ordinary values on the $k$-flat | the functional in the modular bound |
| $L,G,Z$ | small error, divisible error, dyadic tensor | the two-error decomposition |
| $\alpha,\beta,\gamma$ | $\log_2(1+3\epsilon)$, $B/(B+Q)$, $1-\alpha-\beta$ | error, congruence and lower-bound fractions |
| $h(\gamma,\alpha,\beta)$ | $-\sum P_i\log_2P_i$ | ternary counting entropy of correction placements |
| $K_L,K_G$ | $\max\{0,P_k(A)-w(Y)\}$ | geometric error terms |
| $P_k(Z)$ | lower bound for the cost | the modular two-error bound |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S\subset\mathbb R^2$ | finite planar point set |
| $\Delta(S)$ | half-perimeter of $\operatorname{conv}(S)$ |
| $d$ | $\dim_{\mathbb C}A$ |
| $B,Q$ | denominator and divisibility exponents |
| $\epsilon$ | relative low error |
| $h$ | ternary entropy in bits |
| $K$ | number field in the transfer |
| $P$ | accuracy parameter in the transfer |
| $g$ | spectral gap in the transfer |

## Further Reading

- [Arithmetic Tensor Geometry: The Two-Error Bound for Shared Indices](arithmetic-tensor-geometry.html). The Part IV synthesis.
- [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html). Theorem 8.1, Corollary 8.5 and the entropy term.
- [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html). Theorems 16.4, 16.7 and the coordinate framework.
- [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html). Spectral points, placements and the sum bound.
- [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html). The reduced slice, the rank bound and the ternary counting entropy.
- [Bit Accounting on an Informational Sector: Congruence, Dyadic Approximation and Bit Loss](bit-accounting-on-an-informational-sector.html). The lattice, congruence bits and the Hermitian slice.
- [Biquaternion Bit Accounting: Congruence, Dyadic Approximation and Bit Loss](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html). The instance at $\mathbb B$ with $d=4$.
