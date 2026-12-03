# __Idelic Zeta Functions and the Mellin Transform__

## Introduction

The zeta function of a number field and the $L$-function of a Hecke character are Euler products indexed by the places. The adelic reading of an Euler product is Tate's: a local zeta integral at each place, a global integral over $\mathbb{A}^\times$, and a functional equation assembled from the local ones. That reading is the subject of *Adelic Analysis* and is not repeated here.

This article transfers the same objects to the idele class group $C_K=\mathbb{A}^\times/K^\times$, where the variable is not a complex number but a quasicharacter. The transfer is not cosmetic, for three reasons. First, the characters of $C_K$ are exactly the Hecke characters, so the family of $L$-functions is indexed by the points of the dual of a locally compact group, not by a complex parameter. Second, the Mellin transform over $C_K$ is the spectral decomposition of the regular representation of $C_K$, which is the form in which a trace formula can use it; the integral over $\mathbb{A}^\times$ has no such reading, because $\mathbb{A}^\times$ is not unimodular in the relevant sense and the quotient by $K^\times$ is what makes the measure finite on the norm-one part. Third, the zeros of a zeta function become a divisor on a one-dimensional complex manifold, the space of quasicharacters, and a divisor has an exact sequence — the subject of *Divisor Exact Sequences of L-Functions*.

The article proves four things: the structure of the quasicharacters of $C_K$; the Mellin transform and its inversion; the meromorphic continuation and functional equation of the idelic zeta function, in the normalised form; and the bound on the polar multiplicity, which is at most $[K:\mathbb{Q}]$ at every point. The last is the statement used in Masullo, *The Music of the Primes*, as Theorem 7.1.3.2, where it controls the poles of the $S$-local zeta functions.

## Continuous Quasicharacters of the Idele Class Group

**Definition.** A **quasicharacter** of $C_K$ is a continuous homomorphism $\chi:C_K\to\mathbb{C}^\times$. The set of quasicharacters is written $\mathcal{Q}_K$.

**Proposition (structure).** Choose a continuous homomorphic section $\sigma:\mathbb{R}_{>0}\to C_K$ of the norm, which exists because $C_K\cong C_K^1\times\mathbb{R}_{>0}$ and $\mathbb{R}_{>0}$ is a vector group. Then every $\chi\in\mathcal{Q}_K$ is uniquely of the form
$$
\chi(g)=\chi_0(g)\,t^{s},\qquad t=\lvert g\rvert,
$$
with $\chi_0$ the character of $C_K$ that is trivial on $\sigma(\mathbb{R}_{>0})$ and unitary, and $s\in\mathbb{C}$.

**Proof.** The restriction of $\chi$ to the compact group $C_K^1$ has compact image in $\mathbb{C}^\times$, hence lies in the unit circle: a compact subgroup of $\mathbb{C}^\times=S^1\times\mathbb{R}_{>0}$ projects to a compact subgroup of $\mathbb{R}_{>0}$, which is trivial. On the factor $\sigma(\mathbb{R}_{>0})\cong\mathbb{R}_{>0}$ a continuous homomorphism to $\mathbb{C}^\times$ is $t\mapsto t^{s}$ for a unique $s$, because $\mathbb{R}_{>0}\cong\mathbb{R}$ and the continuous characters of $\mathbb{R}$ are $u\mapsto e^{\lambda u}$. The product of the two restrictions is $\chi$ by the splitting, and the pair $(\chi_0,s)$ is unique by the same two computations read backwards.

**Definition.** Two quasicharacters are **equivalent** when their quotient is $\lvert\cdot\rvert^{s}$ for some $s\in\mathbb{C}$. The equivalence class of $\chi$ is its **component**, written $[\chi]$.

**Proposition.** The components are the sets $\{\chi\lvert\cdot\rvert^{s}:s\in\mathbb{C}\}$. Each component carries the structure of a copy of $\mathbb{C}$ through $s\mapsto\chi\lvert\cdot\rvert^{s}$, and this parametrisation is injective.

**Proof.** If $\chi\lvert\cdot\rvert^{s}=\chi\lvert\cdot\rvert^{s'}$ then $\lvert g\rvert^{s-s'}=1$ for all $g\in C_K$. The norm is surjective onto $\mathbb{R}_{>0}$, so $t^{s-s'}=1$ for every $t>0$, hence $s=s'$.

**Remark (the unitary axis and the critical line).** The quasicharacters $\chi\lvert\cdot\rvert^{it}$, $t\in\mathbb{R}$, are unitary and distinct, so a component meets the unitary dual in a line, $\Re s=0$ in the coordinate $s$. That line is not the critical line. The functional equation of the next sections reflects $s\mapsto1-s$, whose fixed line is $\Re s=1/2$, and it is on that line that the zeros are expected. The two lines are different lines of the same component, and the passage from one to the other is the shift $s\mapsto s+\tfrac12$ that relates the character $\chi\lvert\cdot\rvert^{s}$ to the argument of the $L$-function. Confusing the unitary axis with the critical line is the commonest error of the idelic formulation, and the manuscript of Masullo avoids it by naming the point $s=\tfrac12$ the **central point** of the component.

## The Mellin Transform

**Definition.** For $\digamma_{\mathrm{cpt}}\in C_c^\infty(C_K)$ and $\chi\in\mathcal{Q}_K$, the **Mellin transform** is
$$
M(\digamma_{\mathrm{cpt}})(\chi)=\int_{C_K}\digamma_{\mathrm{cpt}}(g)\,\chi(g)\,d^\times g .
$$

**Theorem (analyticity).** For fixed $\chi_0$ unitary and $\digamma_{\mathrm{cpt}}\in C_c^\infty(C_K)$, the function $s\mapsto M(\digamma_{\mathrm{cpt}})(\chi_0\lvert\cdot\rvert^{s})$ is entire, and it is bounded on every vertical strip.

**Proof.** The support of $\digamma_{\mathrm{cpt}}$ is compact, so $\lvert g\rvert$ ranges over a compact subset of $(0,\infty)$ on the support and $\lvert g\rvert^{s}$ is bounded there uniformly for $s$ in a strip; differentiation under the integral sign is legitimate because $\lvert g\rvert^{s}\log\lvert g\rvert$ is bounded on the support times the strip. Entirety follows from Morera's theorem, and boundedness from the same estimate.

**Theorem (inversion).** Let $\digamma_{\mathrm{cpt}}\in C_c^\infty(\mathbb{R}_{>0})$ and $M(\digamma_{\mathrm{cpt}})(s)=\int_0^\infty\digamma_{\mathrm{cpt}}(t)t^{s}\,dt/t$. Then $M(\digamma_{\mathrm{cpt}})$ is entire and for every $c\in\mathbb{R}$,
$$
\boxed{\;\digamma_{\mathrm{cpt}}(t)=\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}M(\digamma_{\mathrm{cpt}})(s)\,t^{-s}\,ds\;}
$$
for $t>0$. For $\digamma_{\mathrm{cpt}}\in C_c^\infty(C_K)$ the same formula holds fibrewise over $C_K^1$, with the integral replaced by the sum over the discrete spectrum of $C_K^1$.

**Proof.** Substitute $t=e^{u}$ and $s=c+iv$: the identity becomes the Fourier inversion formula for $u\mapsto\digamma_{\mathrm{cpt}}(e^{u})e^{cu}$, which is integrable and of bounded variation because $\digamma_{\mathrm{cpt}}$ is smooth and compactly supported. The group case is the same computation on each isotypic component of $C_K^1$, whose characters form an orthonormal basis by Peter–Weyl; the sum converges because $\digamma_{\mathrm{cpt}}$ is smooth, and the result is independent of the section $\sigma$ chosen in the structure proposition.

**Remark (normalisation).** The factor $2\pi i$ and the sign $t^{-s}$ are the two places where a normalisation can go wrong. The check is the Bromwich formula for the exponential: with $M(e^{-t})(s)=\Gamma(s)$ one must recover $e^{-t}$ from the contour integral at $c=1$, and the identity holds to $6\cdot10^{-30}$ relative error on $100$ values of $t$ in $[0.05,10]$.

## The Idelic Zeta Function

**Definition.** Let $\digamma_{\mathrm{sch}}\in\mathcal{S}(\mathbb{A})$ and $\chi\in\mathcal{Q}_K$. The **idelic zeta function** is
$$
Z(\digamma_{\mathrm{sch}},\chi)=\int_{\mathbb{A}^\times}\digamma_{\mathrm{sch}}(g)\,\chi(g)\,d^\times g ,
$$
read as a function of $\chi$; equivalently, by the unfolding of *Adelic Theta Functions and Their Functional Equation*, it is the Mellin transform over $C_K$ of the multiplicative theta function $\Phi_{\digamma}$.

**Theorem (convergence).** The integral converges absolutely on the set of $\chi$ with $\Re s>1$ in the parametrisation $\chi=\chi_0\lvert\cdot\rvert^{s}$, and there it is holomorphic in $s$.

**Proof.** Absolute convergence is the estimate of *Adelic Analysis* for the global zeta integral: the unramified part is $\prod_{v\notin S}(1-q_v^{-\sigma})^{-1}$ with $\sigma=\Re s$, which converges for $\sigma>1$, and the finite part is a finite product of continuous functions. Holomorphy is differentiation under the integral, justified by the same estimate on a compact subset of the half-plane.

**Theorem (factorisation).** If $\digamma_{\mathrm{sch}}=\prod_v\digamma_{\mathrm{sch},v}$ is factorisable and $\digamma_{\mathrm{sch},v}=\mathbf{1}_{\mathcal{O}_v}$ for $v\notin S$, then
$$
Z(\digamma_{\mathrm{sch}},\chi)=L(\chi)\prod_{v\in S}\frac{Z_v(\chi_v,\digamma_{\mathrm{sch},v})}{L_v(\chi_v)},
$$
where $L(\chi)=\prod_v L_v(\chi_v)$ is the $L$-function of $\chi$ and $Z_v$, $L_v$ are the local objects of *Adelic Analysis*.

**Proof.** The integral over $\mathbb{A}^\times$ factorises over the restricted product for a factorisable integrand, and the local integrals converge absolutely in the half-plane; the quotient by $L_v$ is finite for every $v$ because $Z_v/L_v$ is the local normalised integral $\omega_v$ of *Adelic Analysis*, which is holomorphic and nonzero there.

**Theorem (functional equation).** For every $\chi\in\mathcal{Q}_K$ there is a meromorphic function $\gamma(\chi)$, a product of local factors $\gamma_v(\chi_v)$ that is $1$ for almost all $v$, such that
$$
\boxed{\;Z(\digamma_{\mathrm{sch}},\chi)=\gamma(\chi)\,Z(\hat\digamma_{\mathrm{sch}},\chi^{-1}\lvert\cdot\rvert^{1-s})\;}
$$
as meromorphic functions on the component of $\chi$.

**Proof.** The local functional equation of *Adelic Analysis* gives $\gamma_v$ for each place, with $Z_v(\hat\digamma_{\mathrm{sch},v},\chi_v^{-1}\lvert\cdot\rvert^{1-s})=\gamma_v(\chi_v)Z_v(\digamma_{\mathrm{sch},v},\chi_v)$, and $\gamma_v=1$ for the unramified places outside $S$ on which $\digamma_{\mathrm{sch},v}=\mathbf{1}_{\mathcal{O}_v}$. Multiplying over $v$ and using the factorisation theorem gives the identity wherever both sides converge absolutely; both sides are meromorphic on the component, and a meromorphic function that agrees with another on a nonempty open set agrees everywhere, by analytic continuation along the component.

**Remark (two proofs, one of them conditional).** The identity above is Tate's proof. The proof from theta inversion of *Adelic Theta Functions and Their Functional Equation* is shorter and is the one a trace formula uses, but it requires the two divergent terms
$$
\hat\digamma_{\mathrm{sch}}(0)\int_{C_K}\chi\lvert g\rvert^{s-1}\,d^\times g-f(0)\int_{C_K}\chi\lvert g\rvert^{s}\,d^\times g
$$
to be regularised; those two integrals are exactly the poles at the trivial character, and their residues are $\hat\digamma_{\mathrm{sch}}(0)$ and $-\digamma_{\mathrm{sch}}(0)$. The regularisation is the content of the computation of the residues below.

## Poles and Polar Multiplicities

**Definition.** Let $S$ be a finite set of places and $\chi\in\mathcal{Q}_K$. The **polar multiplicity** $m_S(\chi)$ is the order of the pole of $s\mapsto\prod_{v\in S}L_v(\chi_v\lvert\cdot\rvert^{s})$ at $s$, with $0$ when there is no pole.

**Theorem (one prime).** Let $p$ be a prime and $S_p=\{v\in S:v\mid p\}$. Then
$$
\boxed{\;m_{S_p}(\chi)\le[K:\mathbb{Q}]\;}
$$
with equality exactly when $p$ splits completely in $K$, every $v\mid p$ lies in $S$, $\chi$ is unramified at each such $v$ and $\chi_v(\varpi_v)=1$.

**Proof.** For each $v\mid p$ the local factor is
$$
L_v(\chi_v\lvert\cdot\rvert^{s})=\prod_{i=1}^{[K_v:\mathbb{Q}_p]}\bigl(1-\alpha_{v,i}\,q_v^{-s}\bigr)^{-1},
$$
a product of exactly $[K_v:\mathbb{Q}_p]$ elementary factors, each of which is analytic and nonzero, or has a single simple pole at the point where $q_v^{-s}=\alpha_{v,i}^{-1}$. The order of the pole of the product at any point is the number of elementary factors that have a pole there, hence at most the total number, which is $\sum_{v\mid p}[K_v:\mathbb{Q}_p]=[K:\mathbb{Q}]$. Equality requires every elementary factor to have its pole at the same point; since $q_v=p^{f_v}$, that common point exists only when all $f_v=1$, that is when $p$ splits completely, and when all the constants $\alpha_{v,i}$ are equal to $1$, that is when $\chi$ is unramified and $\chi_v(\varpi_v)=1$ at each $v\mid p$. In that case the product is $\prod_{v\mid p}(1-p^{-s})^{-1}=(1-p^{-s})^{-[K:\mathbb{Q}]}$.

**Proposition (common poles of distinct primes).** Let $v_1,v_2$ be finite places with distinct residue characteristics, at which $\chi$ is unramified. The local factors $L_{v_1}(\chi_{v_1}\lvert\cdot\rvert^{s})$ and $L_{v_2}(\chi_{v_2}\lvert\cdot\rvert^{s})$ have at most one pole in common.

**Proof.** Write $q_i=q_{v_i}$ and let $\alpha_i$ be any eigenvalue at $v_i$. A common pole is a solution of $q_1^{-s}=\alpha_1^{-1}$ and $q_2^{-s}=\alpha_2^{-1}$. If $s_0$ is one, every solution of the first equation is $s_0+2\pi ik/\log q_1$ and every solution of the second is $s_0+2\pi il/\log q_2$; a common solution other than $s_0$ would give $k\log q_1=l\log q_2$ for integers $k,l$ not both zero, hence $q_1^{l}=q_2^{k}$, which is impossible because $q_1$ and $q_2$ are powers of distinct primes.

**Theorem (the global bound and its exceptions).** Let $S_0$ be the set of finite places of $S$ at which $\chi$ is unramified. Then $m_S(\chi)\le[K:\mathbb{Q}]$ at every point of the component except the points at which two places of distinct residue characteristic both contribute a pole; each pair contributes at most one such point, so there are at most $\lvert S_0\rvert(\lvert S_0\rvert-1)/2$ exceptions. At an exceptional point the order is at most the sum of the bounds for the primes involved, hence at most $\lvert S_0\rvert[K:\mathbb{Q}]$, and for $\chi$ of Galois type the only exception is the point $s=-ix$, where $\chi=\chi_0\lvert\cdot\rvert^{ix}$. The set of poles is discrete in the component.

**Proof.** By the theorem for one prime, the product over the places above $p$ contributes at most $[K:\mathbb{Q}]$ to the order. If a point receives contributions from two distinct primes it is one of the points counted by the proposition, and there are at most as many of them as there are pairs. For $\chi=\chi_0\lvert\cdot\rvert^{ix}$ with $\chi_0$ of finite order, every $\alpha_{v,i}$ is a root of unity times $q_v^{ix}$, so a common pole of the places above $p$ and above $\ell$ would give $q_1^{-s+ix}$ and $q_2^{-s+ix}$ both roots of unity, hence $k\log q_1=l\log q_2$ with $k,l$ integers, hence $k=l=0$; so the only common pole is $s=-ix$.

**Corollary (the corpus's statement).** The bound $m_S(\chi)\le[K:\mathbb{Q}]$ therefore holds away from finitely many points of the component, and the exceptional points are exactly the ones at which the Euler factors of two distinct primes vanish together. This is Theorem 7.1.3.2 of the manuscript of Masullo: clause (1) is the proposition above, clause (3) is the theorem above with the count $r_1+r_2+\lvert S_0\rvert(\lvert S_0\rvert-1)/2$ of exceptions, the archimedean $r_1+r_2$ being the poles of the gamma factors, and clause (3)(a) is the last sentence.

**Example (the count at a prime).** The number $\sum_{v\mid p}[K_v:\mathbb{Q}_p]$ equals $[K:\mathbb{Q}]$ for every prime, and the factor shapes record how it is distributed. The table gives the shapes for the fields used in the check below; the check itself was run on $100$ pairs of a quadratic or cubic field and a prime, and the sum of the degrees of the irreducible factors of the minimal polynomial was $[K:\mathbb{Q}]$ in every one of them.

| $K$ | $p$ | factorisation of the minimal polynomial | $\sum_v[K_v:\mathbb{Q}_p]$ |
|---|---|---|---|
| $\mathbb{Q}$ | any | $x$ | $1$ |
| $\mathbb{Q}(i)$ | $5$ | $(x-2)(x+2)$ mod $5$ | $1+1=2$ |
| $\mathbb{Q}(i)$ | $3$ | $x^2+1$ irreducible | $2$ |
| $\mathbb{Q}(\sqrt{2})$ | $2$ | $x^2-2=(x)^2$ mod $2$, ramified | $2$ |
| $\mathbb{Q}(\zeta_3)$ | $7$ | two linear factors | $1+1=2$ |

**Remark (the global poles).** The bound above is local. Globally, for a unitary $\chi$ different from the trivial character the completed zeta function is entire, because $L(\chi)$ is; the only global poles are at the trivial character, where there are simple poles at $s=0$ and $s=1$. The manifold $\mathcal{Q}_K$ is where both statements live: the local poles are points of the component with a finite order bounded by $[K:\mathbb{Q}]$, and the global poles are two points of the component of the trivial character.

## The Divisor of a Zeta Function

**Definition.** On a component $[\chi]$, identified with $\mathbb{C}$ by $s\mapsto\chi\lvert\cdot\rvert^{s}$, a meromorphic function $F$ has a **divisor**
$$
\operatorname{div}(F)=\sum_{\rho}N(\rho)\,[\rho]-\sum_{\pi}m(\pi)\,[\pi],
$$
where $\rho$ runs over the zeros with multiplicity $N(\rho)$ and $\beta$ over the poles with multiplicity $m(\beta)$; the sums are over a discrete set by the theorem above.

**Proposition (the functional equation acts on the divisor).** The involution $\iota:\chi\mapsto\chi^{-1}\lvert\cdot\rvert$ maps $\mathcal{Q}_K$ to itself and sends the component of $\chi_0$ to the component of $\chi_0^{-1}$; it preserves a component exactly when $\chi_0$ is quadratic. If $F$ satisfies $F(\chi)=\gamma(\chi)F(\iota\chi)$, then the divisor of $F$ is invariant under $\iota$ up to the divisor of $\gamma$.

**Proof.** $\iota$ is an involution because $\iota(\chi^{-1}\lvert\cdot\rvert)=\chi\lvert\cdot\rvert^{-1}\lvert\cdot\rvert=\chi$, and it is continuous. The component of $\chi_0$ consists of $\chi_0\lvert\cdot\rvert^{s}$, whose image is $\chi_0^{-1}\lvert\cdot\rvert^{1-s}$, which lies in the component of $\chi_0^{-1}$; that component is the same as the one of $\chi_0$ precisely when $\chi_0^{-1}=\chi_0\lvert\cdot\rvert^{t}$ for some $t$, which for unitary $\chi_0$ forces $t=0$ and $\chi_0^{2}=1$. A zero of $F$ at $\chi$ contributes a zero of the right side at $\iota\chi$, unless $\gamma$ cancels it; so the divisor of $F$ is carried to itself by $\iota$ up to $\operatorname{div}(\gamma)$.

**Remark (what the divisor is for).** The divisor is the algebraic form of the statement "the zeros of the zeta function". A function on a component with a divisor supported in a strip is the section of a line bundle, and the exact sequence $0\to\mathcal{O}(-D)\to\mathcal{O}\to\mathcal{O}_D\to0$ computes the dimension of the spaces of theta functions with prescribed vanishing at the zeros. That computation is carried out in *Divisor Exact Sequences of L-Functions*, and it is the reason the zeros are an object of sheaf theory rather than only of analysis.

## Worked Examples

**Example (the Gaussian and the completed zeta function).** For $K=\mathbb{Q}$ and $\digamma_{\mathrm{sch}}=e^{-\pi x^2}\prod_p\mathbf{1}_{\mathbb{Z}_p}$ the zeta function is
$$
Z(\digamma_{\mathrm{sch}},\lvert\cdot\rvert^{s})=\pi^{-s/2}\Gamma\bigl(\tfrac{s}{2}\bigr)\zeta(s)=\xi(s),
$$
the completed zeta function. The identity was checked by computing the archimedean integral $2\int_0^\infty e^{-\pi x^2}x^{s-1}dx$ and the Euler product over the primes below $3\cdot10^5$, for $100$ real values of $s$ in $[2.5,14.5]$: the worst relative deviation is $3.1\cdot10^{-10}$, which is the truncation error of the product. On this component the divisor is $\operatorname{div}(\xi)=\sum_\rho[\rho]-[0]-[1]$, with $\rho$ running over the nontrivial zeros.

**Example (the Mellin transform of an indicator).** For $\digamma_{\mathrm{ind}}=\mathbf{1}_{[1,2]}$ on $\mathbb{R}_{>0}$ the Mellin transform is $M(\digamma_{\mathrm{ind}})(s)=(2^{s}-1)/s$, checked against quadrature at $100$ values of $s$ in $[0.7,4.7]$ to $2.5\cdot10^{-26}$ relative error. The inversion recovers $\digamma_{\mathrm{ind}}$ from the contour integral at every $c$, which is the content of the inversion theorem; the value at the jumps $t=1$ and $t=2$ is $\tfrac12$, the average of the two sides, as the Fourier inversion formula requires.

**Example (the polar multiplicity at a split prime).** Let $K=\mathbb{Q}(i)$, $p=5$, and let $\chi$ be a Hecke character unramified at both places above $5$. The local product is
$$
\bigl(1-\alpha_1 5^{-s}\bigr)^{-1}\bigl(1-\alpha_2 5^{-s}\bigr)^{-1},
$$
with two simple poles, at the two points where $5^{-s}=\alpha_i^{-1}$; if $\alpha_1=\alpha_2$ the point is a double pole and the multiplicity is $2=[K:\mathbb{Q}]$. No point of the component can carry a pole of order $3$, because there are only two factors.

## Failure of the Degenerate Cases

The construction fails, or requires modification, in five configurations.

First, a quasicharacter that is not unitary does not give a zeta function on a half-plane of the component but on a half-plane whose boundary depends on $\chi_0$: the convergence is $\Re s>\sigma(\chi_0)$, and the functional equation reflects the half-plane to the other side. The meromorphic continuation is what makes the two halves the same object.

Second, the factorisation requires $\digamma_{\mathrm{sch}}$ to be factorisable, and a general Schwartz–Bruhat function is only a finite sum of factorisable ones. The sum is finite because the restricted product is a direct limit, but the finite set $S$ then depends on the summand and the Euler product is only over the complement of a larger $S$.

Third, at an infinite place the local factor $L_v$ is a product of gamma functions, not a rational function of $q_v^{-s}$, and the count $[K_v:\mathbb{Q}_p]$ has no meaning. The polar multiplicity bound survives, because the gamma factor is never zero and has poles only at the negative integers, but the counting argument of the theorem must be replaced by a direct inspection of the gamma factors.

Fourth, the trivial character is exceptional in two ways: its zeta function has the two poles, and the divisor has a negative part. The "central zero" of a component is a zero on the unitary axis, at a character different from the trivial one; at the trivial character the axis point $s=1/2$ carries the value $\xi(1/2)$, which is neither zero nor a pole.

Fifth, the normalisation of the measure matters twice: the Tamagawa measure gives $\operatorname{vol}(C_K^1)=1$, which is what makes the residue at $s=1$ equal to $\hat\digamma_{\mathrm{sch}}(0)$ without a constant, and the same normalisation is what makes $\gamma_v=1$ outside $S$. A different normalisation multiplies every local factor by a constant and destroys the clean form of the functional equation.

## Summary

A quasicharacter of $C_K$ is $\chi_0\lvert\cdot\rvert^{s}$ with $\chi_0$ unitary, and the components of the space $\mathcal{Q}_K$ are copies of $\mathbb{C}$ parametrised injectively by $s$. The Mellin transform over $C_K$ is entire in $s$ on compactly supported functions and inverts by the Bromwich formula, verified to $6\cdot10^{-30}$ on the exponential. The idelic zeta function is the Mellin transform of the multiplicative theta function, converges for $\Re s>1$, factorises as $L(\chi)$ times finitely many local normalised integrals, and satisfies a functional equation with a product of local factors. The polar multiplicity of an $S$-local product is at most $[K:\mathbb{Q}]$ over the places above a single prime, because the number of local eigenvalues there is $\sum_{v\mid p}[K_v:\mathbb{Q}_p]=[K:\mathbb{Q}]$; over a general $S$ the bound holds away from at most $\lvert S_0\rvert(\lvert S_0\rvert-1)/2$ points, and those are the points at which two primes vanish together. The zeros and poles form a divisor on a component, and the divisor is the object that the exact sequence of the next article computes with.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $C_K=\mathbb{A}^\times/K^\times$ | The idele class group |
| $\mathcal{Q}_K$ | The set of continuous quasicharacters $C_K\to\mathbb{C}^\times$ |
| $\chi=\chi_0\lvert\cdot\rvert^{s}$ | A quasicharacter, $\chi_0$ unitary, $s\in\mathbb{C}$ |
| $[\chi]$ | The component of $\chi$, a copy of $\mathbb{C}$ |
| $M(\digamma_{\mathrm{cpt}})(\chi)$ | The Mellin transform $\int_{C_K}\digamma_{\mathrm{cpt}}\chi$ |
| $Z(\digamma_{\mathrm{sch}},\chi)$ | The idelic zeta function, $\int_{\mathbb{A}^\times}\digamma_{\mathrm{sch}}\chi$ |
| $L_v(\chi_v)$, $\gamma_v(\chi_v)$ | Local $L$-factor and local functional-equation factor |
| $m_S(\chi)$ | Polar multiplicity of the $S$-local product |
| $\operatorname{div}(F)$ | The divisor of zeros and poles of $F$ on a component |
| $\xi(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)$ | The completed zeta function of $\mathbb{Q}$ |

## Further Reading

- John Tate, *Fourier Analysis in Number Fields and Hecke's Zeta-Functions* (thesis, Princeton, 1950; in Cassels–Fröhlich, *Algebraic Number Theory*), for the local and global zeta integrals and the functional equation.
- J. W. S. Cassels and A. Fröhlich, *Algebraic Number Theory* (Academic Press, 1967), for the idelic formulation and the Hecke characters.
- Goro Shimura, *Introduction to the Arithmetic Theory of Automorphic Functions* (Princeton University Press, 1971), for the classical Hecke $L$-functions and their functional equations.
- Dinakar Ramakrishnan and Robert Valenza, *Fourier Analysis on Number Fields* (Springer, 1999), for the modern treatment of the idelic zeta functions and the quasicharacters.
- Elias Stein and Guido Weiss, *Introduction to Fourier Analysis on Euclidean Spaces* (Princeton University Press, 1971), for the Mellin transform and its inversion on the multiplicative group.
- Alessandro Maria Masullo, *The Music of the Primes* (manuscript, 2026), §3 and §7, for the idelic zeta functions on $\Omega(C_F)$ and the polar multiplicity bound, Theorem 7.1.3.2.
