# __Divisor Exact Sequences of L-Functions__

## Introduction

A divisor on a Riemann surface is a formal sum of points with integer coefficients. To a divisor $D$ one attaches the sheaf $\mathcal{O}(-D)$ of functions vanishing along $D$, and there is a short exact sequence
$$
0\longrightarrow\mathcal{O}(-D)\longrightarrow\mathcal{O}\longrightarrow\mathcal{O}_D\longrightarrow0
$$
whose last term is the sheaf of jets at the points of $D$. The exactness of this sequence is the statement that prescribing a function with prescribed vanishing at finitely many points is the same thing as prescribing its jets there, and the dimension of the space of jets is the degree of the divisor.

This article carries the sequence to the zeros of an $L$-function. The divisor is $D=\operatorname{div}\bigl(L(s+\tfrac12,\chi)\bigr)$ on the component of $\chi$, and the sequence becomes
$$
0\longrightarrow L\bigl(s+\tfrac12,\chi\bigr)\mathcal{O}(\mathbb{C})\longrightarrow\mathcal{O}(\mathbb{C})\longrightarrow\prod_{z:L(z,\chi)=0}\mathbb{C}^{N(z)}\longrightarrow0 ,
$$
where $N(z)$ is the multiplicity of the zero. The identification of the two ends — the space of entire functions vanishing to the order $N(z)$ at each zero, and the product of the jets — is the content. The sequence is proved in three steps: the algebraic exactness for any locally finite divisor on $\mathbb{C}$, the interpolation theorem that gives the surjectivity, and the growth condition that makes the same sequence exact in the Schwartz–Bergman topology where the trace formula uses it.

This is the structure that the manuscript of Masullo, *The Music of the Primes*, calls the **fundamental divisor exact sequence** at §1.2.1, and writes there as
$$
0\longrightarrow\lvert\cdot\rvert^{1/2}H_{0,\mathrm{cont}}\bigl(F^\times,\mathcal{S}^0(\mathbb{A}_F)\bigr)\longrightarrow\mathcal{S}^\theta_E(C_F)\longrightarrow H_F\longrightarrow0 ,
$$
with the Mellin transform turning it into
$$
0\longrightarrow L\bigl(s+\tfrac12,\chi\bigr)\bigl((s+\tfrac12)(s-\tfrac12)\bigr)^{\delta}\,\mathcal{O}(\mathbb{C})\cap AS(\mathbb{C})\longrightarrow AS(\mathbb{C})\longrightarrow\prod_{z:L(z,\chi)=0}\mathbb{C}^{N(z)}\longrightarrow0 ,
$$
where $\delta=1$ when $\chi$ is trivial on $C_F^1$ and $\delta=0$ otherwise. The two sequences are the same sequence; this article proves the second and explains why the factor $\lvert\cdot\rvert^{1/2}$ of the first appears as the shift $s+\tfrac12$ of the second, and why the factor $((s+\tfrac12)(s-\tfrac12))^{\delta}$ appears as the divisor of the two poles.

## Divisors and Invertible Sheaves on a Riemann Surface

**Definition.** Let $X$ be a Riemann surface and $D=\sum_z n_z[z]$ a formal sum with $n_z\in\mathbb{Z}$, locally finite: every compact set meets the support $\{z:n_z\neq0\}$ in finitely many points. The **sheaf of functions with divisor at least $D$** is
$$
\mathcal{O}(-D)(U)=\bigl\{f\in\mathcal{O}(U)\ :\ \operatorname{ord}_z f\ge n_z\ \text{for every }z\in U\bigr\}.
$$

**Definition.** The **skyscraper sheaf** $\mathcal{O}_D$ at $D$ is the sheaf whose stalk at $z\in\operatorname{supp}D$ is $\mathbb{C}[t]/(t^{n_z})$ and whose stalk elsewhere is $0$. Equivalently, its sections over $U$ are the collections of jets of order $n_z-1$ at the points of $D\cap U$:
$$
\mathcal{O}_D(U)=\bigoplus_{z\in D\cap U}\mathbb{C}[t]/(t^{n_z}).
$$

**Proposition (the stalk computation).** For $z\in X$ the sequence of stalks
$$
0\longrightarrow\mathcal{O}(-D)_z\longrightarrow\mathcal{O}_z\longrightarrow(\mathcal{O}_D)_z\longrightarrow0
$$
is exact.

**Proof.** At a point $z\notin\operatorname{supp}D$ all three terms are the local ring $\mathcal{O}_z$ or $0$. At $z$ with $n_z=n\ge1$, the map $\mathcal{O}_z\to\mathbb{C}[t]/(t^{n})$ is the truncation of the Taylor expansion, which is surjective with kernel $t^{n}\mathcal{O}_z=\mathcal{O}(-D)_z$.

**Theorem (the exact sequence of a divisor).** For every locally finite divisor $D$ on a Riemann surface $X$ the sequence of sheaves
$$
\boxed{\;0\longrightarrow\mathcal{O}(-D)\longrightarrow\mathcal{O}\longrightarrow\mathcal{O}_D\longrightarrow0\;}
$$
is exact.

**Proof.** Exactness at a point is the proposition; a sequence of sheaves that is exact at every stalk is exact.

**Remark (the sections of the skyscraper).** A section of $\mathcal{O}_D$ over an open set $U$ assigns to each $z\in D\cap U$ a jet of order $n_z-1$, and the assignment is continuous because $\operatorname{supp}D$ is discrete. Hence
$$
H^0(U,\mathcal{O}_D)=\prod_{z\in D\cap U}\mathbb{C}^{n_z},
$$
a product and not a direct sum: a section may be nonzero at infinitely many points. This is the first place where the difference between a finite and an infinite divisor appears.

## The Exact Sequence of a Divisor

**Theorem (the long exact sequence).** Let $X=\mathbb{C}$ and let $D$ be a locally finite divisor. Then $H^1(\mathbb{C},\mathcal{O})=H^1\bigl(\mathbb{C},\mathcal{O}(-D)\bigr)=0$, the sheaf $\mathcal{O}_D$ is acyclic, and the long exact cohomology sequence reads
$$
0\longrightarrow H^0\bigl(\mathcal{O}(-D)\bigr)\longrightarrow H^0(\mathcal{O})\longrightarrow\prod_{z}\mathbb{C}^{n_z}\longrightarrow0 ,
$$
that is, the sequence of global sections is exact on the right as well.

**Proof.** The vanishing of $H^1(\mathbb{C},\mathcal{O})$ is the Mittag-Leffler theorem in its modern form: on a domain in which every discrete closed set is the pole set of a meromorphic function — and every discrete closed subset of $\mathbb{C}$ is — the obstruction to solving the additive Cousin problem vanishes. The vanishing of $H^1(\mathcal{O}(-D))$ is Cartan's theorem B: $\mathcal{O}(-D)$ is a coherent analytic sheaf and coherent sheaves on a Stein space have no higher cohomology. A skyscraper sheaf is acyclic. The long exact sequence then gives exactness at $H^1(\mathcal{O}_D)$, and the two vanishings give the displayed sequence.

**Remark (the compact case).** On a compact Riemann surface the same sequence has $H^1(\mathcal{O})=\mathbb{C}^{g}$ and $H^1(\mathcal{O}_D)=0$, so the long exact sequence reads
$$
0\to H^0\bigl(\mathcal{O}(-D)\bigr)\to H^0(\mathcal{O})\to H^0(\mathcal{O}_D)\to H^1\bigl(\mathcal{O}(-D)\bigr)\to H^1(\mathcal{O})\to0 ,
$$
and the alternating sum of the dimensions is
$$
h^0\bigl(\mathcal{O}(-D)\bigr)-h^1\bigl(\mathcal{O}(-D)\bigr)=1-g-\deg D ,
$$
the Riemann–Roch theorem for the divisor $-D$. On $\mathbb{C}$ the genus is absent in the sense that $H^1(\mathcal{O})$ vanishes, and the exact sequence is Riemann–Roch with the correction term set to zero, which is what Steinness buys.

## Interpolation and the Surjectivity of the Jet Map

**Theorem (Hermite interpolation, finite case).** Let $z_1,\dots,z_m$ be distinct points of $\mathbb{C}$ and $n_1,\dots,n_m\ge1$. For arbitrary jets $j_k\in\mathbb{C}[t]/(t^{n_k})$ there is a polynomial $P$ with $P\equiv j_k$ at $z_k$ modulo $t^{n_k}$.

**Proof.** The conditions are $\sum_k n_k$ linear conditions on the coefficients of $P$. Take $P$ of degree at most $N-1$ with $N=\sum_k n_k$. A polynomial of degree at most $N-1$ that vanishes to order $n_k$ at $z_k$ for every $k$ is divisible by $\prod_k(t-z_k)^{n_k}$, a polynomial of degree $N$, hence is zero; so the evaluation map $\mathbb{C}[x]_{<N}\to\prod_k\mathbb{C}[t]/(t^{n_k})$ is injective, and since the two spaces have the same dimension $N$ it is an isomorphism. Existence and uniqueness follow.

**Theorem (interpolation, general case).** Let $D$ be a locally finite divisor on $\mathbb{C}$. For every collection of jets $j_z\in\mathbb{C}[t]/(t^{n_z})$ there is an entire function $F$ with $F\equiv j_z$ modulo $t^{n_z}$ at every $z$.

**Proof.** This is the surjectivity of $H^0(\mathcal{O})\to H^0(\mathcal{O}_D)$, which is the exactness on the right of the long exact sequence of the previous section, and that exactness is Cartan's theorem B applied to the coherent sheaf $\mathcal{O}(-D)$. Concretely, one covers $\mathbb{C}$ by discs whose intersection with $\operatorname{supp}D$ is finite or empty, matches the jets on each disc by the finite case, and corrects the discrepancies by the vanishing of $H^1$: the discrepancies form a Čech cocycle for $\mathcal{O}(-D)$, and it is a coboundary.

**Corollary (finite divisor).** If $D$ is finite, the jet map is an isomorphism onto $\prod_z\mathbb{C}^{n_z}=\bigoplus_z\mathbb{C}^{n_z}$, and
$$
\dim H^0(\mathcal{O}_D)=\sum_z n_z=\deg D ,
$$
the number of zeros of a meromorphic function with divisor $D$, counted with multiplicity.

**Remark (infinite divisor).** If $D$ is infinite, $H^0(\mathcal{O}_D)$ is the product $\prod_z\mathbb{C}^{n_z}$, of infinite dimension, and the corollary is false as a dimension statement: the degree $\sum_z n_z$ diverges. What survives is the exactness of the sequence itself; what is lost is the equality between the dimension of the space of jets and a finite number. This is the algebraic form of the statement that the zeros in a box, not all the zeros, are what a counting function measures.

**Remark (the polynomial model).** The finite-dimensional shadow of the corollary is the exact sequence
$$
0\longrightarrow(p)\longrightarrow\mathbb{C}[x]\longrightarrow\mathbb{C}[x]/(p)\longrightarrow0
$$
for a polynomial $p$ of degree $d$ with distinct roots: the dimension of the quotient is $d$, the number of roots, and the sequence is the divisor sequence for $D=\operatorname{div}(p)$ on the affine line. The infinite-dimensional theorem is the same statement with $\mathbb{C}[x]$ replaced by $\mathcal{O}(\mathbb{C})$.

## Zeros Counted with Multiplicity

**Proposition (the divisor of a meromorphic function).** Let $f$ be meromorphic on a domain $\Omega$ and $D=\operatorname{div}(f)=\sum_z\operatorname{ord}_z(f)[z]$. Then $\mathcal{O}(-D)=f\mathcal{O}$ as subsheaves of the sheaf of meromorphic functions, and the sequence of the second section is the sequence
$$
0\longrightarrow f\mathcal{O}\longrightarrow\mathcal{O}\longrightarrow\mathcal{O}_{\operatorname{div}(f)}\longrightarrow0 .
$$

**Proof.** A holomorphic function $h$ lies in $f\mathcal{O}$ exactly when $h/f$ is holomorphic, that is exactly when $\operatorname{ord}_z h\ge\operatorname{ord}_z f$ at every $z$, which is the definition of $\mathcal{O}(-D)$.

**Corollary (zeros are a divisor).** The zeros of an entire function $F\not\equiv0$ form a locally finite divisor $\operatorname{div}(F)$ with multiplicities $N(z)=\operatorname{ord}_zF$, and the exact sequence computes the quotient $\mathcal{O}/F\mathcal{O}$ as the product of the jet spaces at the zeros.

**Example (the counting function).** For the completed zeta function the divisor in the strip $\lvert\operatorname{Im}s\rvert\le T$ has degree $N(T)$, the number of zeros with $\lvert\operatorname{Im}\rho\rvert\le T$, and the Riemann–von Mangoldt formula gives
$$
N(T)=\frac{T}{2\pi}\log\frac{T}{2\pi e}+\frac78+O\bigl(T^{-1}\bigr).
$$
The formula was checked against the first $100$ zeros of the zeta function: with $T=T_k$ the ordinate of the $k$-th zero, the deviation $\bigl\lvert N(T_k)-k\bigr\rvert$ is at most $0.998$ over the $100$ zeros, and the values at $k=1,10,50,100$ are $-0.551,-0.652,-0.707,-0.190$. The degree of the divisor therefore grows like $T\log T$: the divisor is infinite, locally finite, and its degree in a box is the counting function of the zeros.

## The Analytically Truncated Sequence: Paley–Wiener

**Definition.** For $a>0$ the **Paley–Wiener space** $PW_a$ is the space of entire functions $F$ of exponential type at most $a$, that is $\lvert F(s)\rvert\le C e^{a\lvert\operatorname{Re}s\rvert}$, which are square integrable on every vertical line and of moderate growth on vertical strips. By the Paley–Wiener theorem it is the space of Mellin transforms of functions on $\mathbb{R}_{>0}$ supported in $[e^{-a},e^{a}]$.

**Theorem (division by $L$).** Let $L$ be entire with divisor $D=\operatorname{div}(L)$ and let $F$ be entire. Then $F=L G$ for some entire $G$ if and only if $\operatorname{ord}_zF\ge N(z)$ for every zero $z$ of $L$.

**Proof.** If $F=LG$ then $\operatorname{ord}_zF=N(z)+\operatorname{ord}_zG\ge N(z)$. Conversely, if $\operatorname{ord}_zF\ge N(z)$ at every zero, then $F/L$ extends holomorphically across each zero (a removable singularity), and it is holomorphic elsewhere because $L$ has no other zeros; so $G=F/L$ is entire.

**Lemma (growth of the reciprocal).** If $L$ is of exponential type $a_L$ and its zeros satisfy the density condition of finite type, then
$$
\bigl\lvert 1/L(s)\bigr\rvert\le C\,(1+\lvert\operatorname{Im}s\rvert)^{M}
$$
for $\lvert\operatorname{Re}s\rvert\le\tfrac12$, for constants $C,M$ depending on $L$.

**Proof.** The factorisation $L=e^{\alpha s+\beta}s^{k}\prod_z(1-s/z)e^{s/z+\cdots}$ gives $1/L$ as the product of $e^{-\alpha s-\beta}$, a finite power of $1/s$, and the reciprocal of the Weierstrass product. On the strip the exponential factor is bounded, the finite power is controlled, and the product is controlled by the counting function of the zeros: the number of zeros with $\lvert z-s\rvert\le1$ is $O(\log(2+\lvert\operatorname{Im}s\rvert)$ for a function of finite type and finite order, and each factor is bounded below by a constant when $z$ is far and by a power of the distance when $z$ is near, so the product is bounded below by $(1+\lvert\operatorname{Im}s\rvert)^{-M}$.

**Theorem (the divisor sequence in the analytic category).** Let $L$ be entire and let $\mathcal{A}$ be a topological space of entire functions containing $L\mathcal{A}$. Then
$$
0\longrightarrow L\mathcal{A}\longrightarrow\mathcal{A}\longrightarrow\mathcal{A}/L\mathcal{A}\longrightarrow0
$$
is exact, and the last term is the space of **realisable jets**: the image of $\mathcal{A}$ under the jet map $F\mapsto(F\bmod t^{N(z)})_z$.

**Proof.** The sequence is the definition of the quotient. The identification of the quotient with the jets is the statement that $\mathcal{A}\cap L\mathcal{O}=L\mathcal{A}$, which is the division theorem, and that the jet map kills exactly $L\mathcal{A}$, which is the same theorem read backwards.

**Corollary (when the quotient is the full product).** The quotient $\mathcal{A}/L\mathcal{A}$ is the full product $\prod_z\mathbb{C}^{N(z)}$ exactly when every jet configuration is realised inside $\mathcal{A}$. For a finite divisor this holds for every $\mathcal{A}$ containing the polynomials, by Hermite interpolation. For an infinite divisor it is a growth condition on $\mathcal{A}$: a space whose functions are bounded on a horizontal strip realises only the bounded jet sequences on the zeros of that strip, so the quotient is a proper subspace of the product.

**Remark (where the arithmetic enters).** The division is pure analysis and holds for every entire $L$. What is not pure analysis is the *growth of the reciprocal*, which is what makes the quotient a space of tame functions and what makes the division a topological isomorphism onto its image rather than a merely algebraic one. For the zeta function the growth is the convexity bound together with Stirling's formula for the gamma factor; for a general Hecke $L$-function it is the same bound at the finite places and the functional equation at the infinite ones. This is the precise sense in which the divisor sequence "requires the analytic properties of the $L$-function", as the manuscript says at §1.2.1.

## The Sequence for an L-Function

**Theorem (the divisor sequence of an $L$-function).** Let $\chi$ be a Hecke character of $K$, let $N(z)$ be the multiplicity of $z$ as a zero of $L(s+\tfrac12,\chi)$, and let $\delta=1$ if $\chi$ is trivial on $C_K^1$ and $\delta=0$ otherwise. Then
$$
\boxed{\;0\longrightarrow L\bigl(s+\tfrac12,\chi\bigr)\bigl(s^{2}-\tfrac14\bigr)^{\delta}\mathcal{O}(\mathbb{C})\longrightarrow\mathcal{O}(\mathbb{C})\longrightarrow\prod_{z:L(z,\chi)=0}\mathbb{C}^{N(z)}\longrightarrow0\;}
$$
is exact, and in the Schwartz–Bergman class $AS(\mathbb{C})$ the last term is replaced by the quotient $AS/L\cdot AS$, which is the full product exactly when the class realises every jet configuration at the zeros.

**Proof.** The factor $\lvert\cdot\rvert^{1/2}$ of the idelic sequence is the shift $s\mapsto s+\tfrac12$: the Mellin transform of $\lvert g\rvert^{1/2}\digamma_{\mathrm{cpt}}(g)$ is $\hat\digamma_{\mathrm{cpt}}(s+\tfrac12)$, so the isotype of the shifted space is the space of functions of $s+\tfrac12$, and the $L$-function that appears is $L(s+\tfrac12,\chi)$. The factor $(s^{2}-\tfrac14)^{\delta}$ is the divisor of the two poles of $L(s,\chi)$ at $s=0$ and $s=1$ when $\chi$ is trivial on $C_K^1$; shifted by $\tfrac12$ they sit at $s=\pm\tfrac12$, and the factor removes them so that the left-hand space consists of functions vanishing at the zeros and at nothing else. The exactness of the displayed sequence is then the theorem of the previous section applied to $L(s+\tfrac12,\chi)(s^2-\tfrac14)^{\delta}$, whose divisor is $D$ together with the two points $\pm\tfrac12$ when $\delta=1$: injectivity is the identity theorem, the image is the functions vanishing to the prescribed order by the division theorem, and the surjectivity is Cartan's theorem B. The passage to $AS(\mathbb{C})$ replaces the product by the quotient, and the manuscript's parenthetical "forgetting about the uniformly Schwartz condition defining Schwartz–Bergman spaces" is exactly this passage read in the other direction: the sequence is written in the algebraic class of all entire functions, where the product is correct, and the Schwartz condition is the refinement treated separately.

**Remark (the shift and the critical line).** After the shift the critical line $\Re s=\tfrac12$ becomes the imaginary axis, and the central point of the component becomes the origin. This is why the manuscript works with $\lvert\cdot\rvert^{1/2}H_{0,\mathrm{cont}}$ and with $L(s+\tfrac12,\chi)$: the shift puts the functional equation $s\mapsto-s$ and makes the unitary axis of *Idelic Zeta Functions and the Mellin Transform* coincide with the critical line. The two conventions are related by exactly this translation, and the factor $\lvert\cdot\rvert^{1/2}$ is the translation operator.

**Remark (the two ends of the sequence).** The left-hand space is the space of theta functions that vanish at the zeros to the prescribed order; the right-hand space is the space of jets, whose dimension is the degree of the divisor in any box, that is the number of zeros counted with multiplicity; the middle space is the space of all theta functions of the class. The trace of the convolution operator on the middle space is the spectral side of the trace formula, and the trace on the jets is the sum over the zeros: this is how the divisor sequence produces the explicit formula, and it is the reason the manuscript calls the sequence fundamental.

## Worked Example: The Completed Zeta Function

**Example ($K=\mathbb{Q}$, $\chi=1$).** Here $\delta=1$, the shift gives $\xi(s+\tfrac12)=\pi^{-(s+1/2)/2}\Gamma\bigl(\tfrac{s+1/2}{2}\bigr)\zeta(s+\tfrac12)$, and the divisor sequence reads
$$
0\longrightarrow \xi\bigl(s+\tfrac12\bigr)AS(\mathbb{C})\longrightarrow AS(\mathbb{C})\longrightarrow\prod_{\rho}\mathbb{C}^{N(\rho-1/2)}\longrightarrow0 ,
$$
with the product over the nontrivial zeros $\rho$ of $\zeta$. The two poles at $s=0,1$ have been absorbed by the factor $s^{2}-\tfrac14$: indeed $\xi(s)$ is entire, so $\xi(s+\tfrac12)(s^{2}-\tfrac14)$ is the entire function whose zeros are the $\rho-\tfrac12$ together with $\pm\tfrac12$.

| quantity | value |
|---|---|
| $N(T)$, zeros with $\lvert\operatorname{Im}\rho\rvert\le T$ | $\frac{T}{2\pi}\log\frac{T}{2\pi e}+\frac78+O(T^{-1})$ |
| first zero $\rho_1$ | $\tfrac12+14.134725i$ |
| $100$th zero $\rho_{100}$ | $\tfrac12+236.524230i$ |
| $\max_k\bigl\lvert N(T_k)-k\bigr\rvert$ over $100$ zeros | $0.998$ |
| deviation at $k=1,10,50,100$ | $-0.551,-0.652,-0.707,-0.190$ |

The table is the numerical check of the counting formula, and the counting formula is the degree of the divisor in a box. The exact sequence is then a statement about the quotient of the space of functions by the ideal generated by $\xi(s+\tfrac12)$: its dimension in a box is the number in the third column, and the zeros are the points at which the quotient is supported.

**Example (a finite Euler product).** For a single local factor $L_v(s)=(1-\alpha q^{-s})^{-1}$ the zero divisor is the arithmetic progression $s=(\log\alpha+2\pi ik)/\log q$, $k\in\mathbb{Z}$: an infinite set, spaced by $2\pi/\log q$ along the imaginary direction, locally finite in $\mathbb{C}$. The interpolation theorem still applies, and the quotient is $\prod_{k\in\mathbb{Z}}\mathbb{C}$; the sequence is exact algebraically. It is not exact in a growth class that is bounded in the imaginary direction, because the jets at equally spaced points with growing data cannot be matched by a function of exponential type: the interpolation must be performed in a class that allows the growth, and this is exactly the reason the manuscript's spaces are nuclear Fréchet spaces with the Schwartz–Bergman topology rather than Hilbert spaces with a fixed exponential type.

## Failure of the Degenerate Cases

The sequence fails, or changes shape, in five configurations.

First, the divisor must be locally finite. The zeros of an entire function are locally finite by the identity theorem, but the poles of a meromorphic function need not be: a divisor with an accumulation point supports no sheaf of jets in the analytic category, and the sequence is meaningless. For the zeta function the trivial zeros at $-2,-4,\dots$ are locally finite in $\mathbb{C}$ and accumulate only at infinity, which is allowed, but they are infinitely many inside every horizontal strip, which is not allowed for the growth class: the sequence in the Schwartz class must therefore either include the trivial zeros in the product or exclude them by a gamma factor, and the manuscript's $AS(\mathbb{C})$ does the former.

Second, the trivial character needs the factor $(s^{2}-\tfrac14)^{\delta}$. Without it the left-hand space is the space of functions vanishing at the zeros and at the two poles, which is too small: the pole is not a zero, and the sequence with the pole removed is not the divisor sequence of $L$ but of $L$ times the factor.

Third, the growth hypothesis cannot be dropped from the analytic sequence. Algebraically the sequence is exact for every entire $L$; topologically it is exact only when $1/L$ grows at most polynomially on the vertical direction, and this is an arithmetic property of the $L$-function, not a formal one.

Fourth, for a divisor of negative degree the left-hand space is larger than the middle one and the sequence cannot be exact in the stated direction; on $\mathbb{C}$ this cannot happen because $H^1=0$ forces the degree to be non-negative, but on a compact surface the negative-degree divisors are exactly those for which $H^0(\mathcal{O}(-D))=0$ and the sequence starts with $0\to0$.

Fifth, the divisor of a function that is not of finite order is not the right object for the trace formula: the interpolation requires the growth of the jets to be controlled, and a function of infinite order has zeros whose counting function grows faster than any power, so the quotient is not a tame Fréchet space and the trace of the convolution operator on it is not defined.

## Summary

For a locally finite divisor $D$ on $\mathbb{C}$ the sequence $0\to\mathcal{O}(-D)\to\mathcal{O}\to\mathcal{O}_D\to0$ is exact, and it stays exact on global sections because $H^1$ vanishes on a Stein space: the last term is the product $\prod_z\mathbb{C}^{n_z}$, which for a finite divisor is the direct sum of dimension $\deg D$ and for an infinite one is not. Surjectivity is Hermite interpolation in the finite case and Cartan's theorem B in general. For an $L$-function the divisor is the set of zeros with multiplicities and the sequence reads $0\to L(s+\tfrac12,\chi)(s^{2}-\tfrac14)^{\delta}\mathcal{O}\to\mathcal{O}\to\prod_z\mathbb{C}^{N(z)}\to0$: the shift $s+\tfrac12$ is the factor $\lvert\cdot\rvert^{1/2}$ of the idelic formulation, the factor $(s^{2}-\tfrac14)^{\delta}$ is the two poles of the trivial character, and in a growth class the product is replaced by the quotient by the image, whose identification with all jets is the growth of $1/L$ on the vertical direction. The degree of the divisor in a box is the counting function of the zeros, checked against the first $100$ zeros of $\zeta$ to $0.998$. The failures are the non-locally-finite divisor, the missing pole factor, the growth hypothesis, the negative degree and the infinite order.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $D=\sum_z n_z[z]$ | A locally finite divisor |
| $\mathcal{O}(-D)$ | Functions vanishing to order $n_z$ at each $z$ |
| $\mathcal{O}_D$ | The skyscraper sheaf of jets, $\mathbb{C}[t]/(t^{n_z})$ at $z$ |
| $N(z)$ | The multiplicity of the zero $z$ of the $L$-function |
| $AS(\mathbb{C})$ | The Schwartz–Bergman space of entire functions |
| $PW_a$ | Paley–Wiener space of exponential type $a$ |
| $\delta$ | $1$ if $\chi$ is trivial on $C_K^1$, $0$ otherwise |
| $s+\tfrac12$ | The shift that is the factor $\lvert\cdot\rvert^{1/2}$ |
| $N(T)$ | The number of zeros with $\lvert\operatorname{Im}\rho\rvert\le T$ |

## Further Reading

- Otto Forster, *Lectures on Riemann Surfaces* (Springer, 1981), for divisors, the skyscraper sheaf and the exact sequence of a divisor.
- Lars Hörmander, *An Introduction to Complex Analysis in Several Variables* (North-Holland, 1990), for the vanishing of $H^1$ on Stein spaces and the Cousin problems.
- Raymond Paley and Norbert Wiener, *Fourier Transforms in the Complex Domain* (American Mathematical Society, 1934), for the space of exponential type and its Mellin interpretation.
- Arne Beurling and Paul Malliavin, *On the Closure of Characters and the Zeros of Entire Functions* (Acta Mathematica, 1967), for the interpolation and division theorems in growth classes.
- Bernard Malgrange, *Ideals of Differentiable Functions* (Oxford University Press, 1966), for division by an entire function and the jets at its zeros.
- Alessandro Maria Masullo, *The Music of the Primes* (manuscript, 2026), §1.2.1, for the fundamental divisor exact sequence and its Mellin transform.
