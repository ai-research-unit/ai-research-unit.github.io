# __Adelic Theta Functions and Their Functional Equation__

## Introduction

A theta function is the sum of a Schwartz–Bruhat function over a lattice. Two facts make it the bridge between analysis and arithmetic: the sum converges, because the function decays faster than any power and the lattice is discrete; and the sum is invariant under the Fourier transform up to a factor, because Poisson summation identifies the lattice with its own dual. The second fact is a functional equation, and the Mellin transform of a theta function is a zeta function.

This article constructs the three objects and proves the four statements that are used downstream. The additive theta function $\vartheta_{\mathrm{thf},\digamma}$ is the sum of $\digamma_{\mathrm{sch}}$ over $K\subset\mathbb{A}$; it is a function on the idele class group $C_K$ because the sum is invariant under multiplication by $K^\times$. Theta inversion is the identity $\vartheta_{\mathrm{thf},\digamma}(g)=\lvert g\rvert^{-1}\vartheta_{\mathrm{thf},\hat\digamma}(g^{-1})$. The multiplicative theta function is the same sum with the term at the origin removed, and it decays at both ends of $C_K$ exactly when both $\digamma_{\mathrm{sch}}(0)$ and $\hat\digamma_{\mathrm{sch}}(0)$ vanish. Unfolding is the identity that writes the Mellin transform of the multiplicative theta function as Tate's zeta integral.

The Fourier analysis of the adeles — the Tamagawa measure, the self-dual character, the Fourier transform, Poisson summation, the local zeta integrals and the functional equation of the global zeta integral — belongs to *Adelic Analysis*, and nothing of it is repeated here. What is added is the theta function itself: the sum over the lattice, the inversion that follows from Poisson summation, the decay that the sum has and the sum over $\mathbb{A}^\times$ does not, and the unfolding that turns one into the other. The notation is that of *Adelic Analysis* and *Adeles and Ideles*: $K$ is a number field, $\mathbb{A}=\mathbb{A}_K$ its adele ring, $\lvert\cdot\rvert$ the idele norm, $C_K=\mathbb{A}^\times/K^\times$ the idele class group and $\mathbb{A}^1$ the norm-one subgroup.

The two-sided decay statement of the last section is the one used in the manuscript of Masullo, *The Music of the Primes*, at §1.1.4, where the same object is written $\Phi_F(\digamma_{\mathrm{sch}})$ and the same condition $\digamma_{\mathrm{sch}}(0)=\hat\digamma_{\mathrm{sch}}(0)=0$ is imposed. The manuscript's $\Phi_F$ is the $\vartheta^{\times}_{\mathrm{thf},\digamma}$ of this article, and its $F$ is the $K$ here. The glyph $\Phi$ is the manuscript's and is not used here, since $\Phi$ is reserved.

## The Schwartz–Bruhat Space

**Definition.** At a finite place $v$ the Schwartz–Bruhat space $\mathcal{S}(K_v)$ is the space of locally constant compactly supported functions on $K_v$. At an infinite place it is the space of $C^\infty$ functions whose derivatives of every order decay faster than every power of $\lvert x\rvert_v$. The Schwartz–Bruhat space of the adeles is the restricted product of the local spaces with respect to the indicators $\mathbf{1}_{\mathcal{O}_v}$: a function $\digamma_{\mathrm{sch}}$ on $\mathbb{A}$ lies in $\mathcal{S}(\mathbb{A})$ when it is a finite sum of products $\prod_v \digamma_{\mathrm{sch},v}$ with $\digamma_{\mathrm{sch},v}\in\mathcal{S}(K_v)$ and $\digamma_{\mathrm{sch},v}=\mathbf{1}_{\mathcal{O}_v}$ for almost all $v$.

**Proposition.** The Fourier transform of *Adelic Analysis* maps $\mathcal{S}(\mathbb{A})$ to itself, is an involution up to the identity $\hat{\hat\digamma}_{\mathrm{sch}}(x)=\digamma_{\mathrm{sch}}(-x)$, and is multiplicative on factorisable functions.

**Proof.** At a finite place the transform of an indicator of a fractional ideal is a constant times the indicator of the inverse different, which is again locally constant and compactly supported; at an infinite place the transform of a function with Gaussian decay and bounded polynomial growth of the derivatives is of the same type, by integration by parts, which trades a derivative on $\digamma_{\mathrm{sch}}$ for a power of $y$ in the transform. The product formula for the factorisable case is Fubini on the restricted product. The involution is Fourier inversion, which holds because the measure is self-dual.

**Definition.** The additive character is the one fixed in *Adelic Analysis*, written $Ξ_{\mathrm{wfn}}$ there and here: at the finite places $Ξ_{\mathrm{wfn},v}(x)=\exp(-2\pi i\{x\}_v)$, at the real place $\exp(2\pi i x)$, at a complex place $\exp(4\pi i\operatorname{Re}z)$, and $Ξ_{\mathrm{wfn}}=\prod_vΞ_{\mathrm{wfn},v}$. It is trivial on $K$, and the pairing $(\xi,x)\mapstoΞ_{\mathrm{wfn}}(\xi x)$ identifies $K$ with its own annihilator. The Haar measure on $\mathbb{A}$ is the self-dual one for $Ξ_{\mathrm{wfn}}$, so that $\operatorname{vol}(\mathbb{A}/K)=1$.

## Poisson Summation

**Theorem (Poisson summation).** For $\digamma_{\mathrm{sch}}\in\mathcal{S}(\mathbb{A})$,
$$
\boxed{\;\sum_{\xi\in K}\digamma_{\mathrm{sch}}(\xi)=\sum_{\xi\in K}\hat\digamma_{\mathrm{sch}}(\xi)\;}
$$
and both series converge absolutely and uniformly.

**Proof.** The function $F(x)=\sum_{\xi\in K}\digamma_{\mathrm{sch}}(x+\xi)$ is continuous, $K$-periodic and smooth, hence a continuous function on the compact group $\mathbb{A}/K$ whose Fourier coefficients are
$$
\hat F(\xi)=\int_{\mathbb{A}/K}F(x)\,\overline{Ξ_{\mathrm{wfn}}(\xi x)}\,dx=\int_{\mathbb{A}}\digamma_{\mathrm{sch}}(x)\,\overline{Ξ_{\mathrm{wfn}}(\xi x)}\,dx=\hat\digamma_{\mathrm{sch}}(\xi),
$$
by unfolding the integral over $\mathbb{A}/K$ to an integral over a fundamental domain and then over $\mathbb{A}$. The Fourier series of a $C^\infty$ function on a compact group converges absolutely and uniformly to the function, so $F(0)=\sum_\xi\hat\digamma_{\mathrm{sch}}(\xi)$, which is the identity. Absolute convergence of both sides is the decay of $\digamma_{\mathrm{sch}}$ and of $\hat\digamma_{\mathrm{sch}}$ together with the lattice-point bound of the next lemma.

**Lemma (lattice points).** There is a constant $c$ such that for every $T\ge1$ the number of $\xi\in K$ with $\lvert\xi\rvert_v\le T$ at every infinite place $v$ is at most $c\,T^{[K:\mathbb{Q}]}$.

**Proof.** The conditions $\lvert\xi\rvert_v\le T$ cut out a bounded region of $K\otimes\mathbb{R}\cong\mathbb{R}^{[K:\mathbb{Q}]}$ of volume $c\,T^{[K:\mathbb{Q}]}$, and $K$ is a lattice there; a lattice has at most a bounded multiple of the volume of a convex body of its points.

## The Additive Theta Function

**Definition.** For $\digamma_{\mathrm{sch}}\in\mathcal{S}(\mathbb{A})$ and $g\in\mathbb{A}^\times$,
$$
\vartheta_{\mathrm{thf},\digamma}(g)=\sum_{\xi\in K}\digamma_{\mathrm{sch}}(\xi g).
$$

**Proposition (invariance and descent).** For $\xi_0\in K^\times$ one has $\vartheta_{\mathrm{thf},\digamma}(\xi_0g)=\vartheta_{\mathrm{thf},\digamma}(g)$; hence $\vartheta_{\mathrm{thf},\digamma}$ is the pullback of a function on $C_K$.

**Proof.** Multiplication by $\xi_0$ permutes $K$: $\{\xi\xi_0:\xi\in K\}=K$ because $\xi_0\neq0$. The quotient $C_K=K^\times\backslash\mathbb{A}^\times$ is taken for the left action, so a left-$K^\times$-invariant function is a function on $C_K$.

**Theorem (convergence).** The series defining $\vartheta_{\mathrm{thf},\digamma}$ converges absolutely and uniformly on compact subsets of $\mathbb{A}^\times$, and $\vartheta_{\mathrm{thf},\digamma}$ is continuous there.

**Proof.** Let $C\subset\mathbb{A}^\times$ be compact. Choose a finite set $S$ of places containing the infinite ones and such that $g_v\in\mathcal{O}_v^\times$ for $v\notin S$ and all $g\in C$; since $C$ is compact in $\mathbb{A}^\times$ there is $a_v>0$ with $\lvert g_v\rvert_v\ge a_v$ for $v\in S$ and $g\in C$. Write $H(\xi)=\prod_v\max(1,\lvert\xi\rvert_v)$ for the height of $\xi\in K^\times$. Since $\digamma_{\mathrm{sch}}$ is Schwartz, for every $N$ there is $c_N$ with
$$
\lvert\digamma_{\mathrm{sch}}(x)\rvert\le c_N\prod_v\bigl(1+\lvert x_v\rvert_v\bigr)^{-N}.
$$
For $v\notin S$ one has $\lvert\xi g_v\rvert_v=\lvert\xi\rvert_v$, and the product formula gives
$$
\prod_{v\notin S}\bigl(1+\lvert\xi\rvert_v\bigr)\ \ge\ \prod_{v\notin S}\max(1,\lvert\xi\rvert_v)\ =\ \frac{H(\xi)}{\prod_{v\in S}\max(1,\lvert\xi\rvert_v)} .
$$
Hence
$$
\prod_v\bigl(1+\lvert\xi g_v\rvert_v\bigr)^{-N}\ \le\ H(\xi)^{-N}\prod_{v\in S}\Bigl[\frac{\max(1,\lvert\xi\rvert_v)}{1+\lvert\xi g_v\rvert_v}\Bigr]^{N}\ \le\ H(\xi)^{-N}\prod_{v\in S}\max\bigl(1,a_v^{-1}\bigr)^{N},
$$
the last step because $\max(1,\lvert\xi\rvert_v)\le\max\bigl(1,a_v^{-1}\bigr)\bigl(1+\lvert\xi g_v\rvert_v\bigr)$. The bound is uniform in $g\in C$, and $\sum_{\xi\in K^\times}H(\xi)^{-N}$ converges for $N>[K:\mathbb{Q}]$ by the lemma. This gives absolute convergence, uniformly on $C$. Continuity is dominated convergence, term by term, since each $\digamma_{\mathrm{sch}}(\xi g)$ is continuous in $g$.

## Theta Inversion

**Theorem (theta inversion).** For $\digamma_{\mathrm{sch}}\in\mathcal{S}(\mathbb{A})$ and $g\in\mathbb{A}^\times$,
$$
\boxed{\;\vartheta_{\mathrm{thf},\digamma}(g)=\lvert g\rvert^{-1}\,\vartheta_{\mathrm{thf},\hat\digamma}(g^{-1})\;}
$$

**Proof.** Apply Poisson summation to the function $x\mapsto\digamma_{\mathrm{sch}}(xg)$, which lies in $\mathcal{S}(\mathbb{A})$. Its Fourier transform is
$$
y\mapsto\int_{\mathbb{A}}\digamma_{\mathrm{sch}}(xg)\,\overline{Ξ_{\mathrm{wfn}}(xy)}\,dx=\lvert g\rvert^{-1}\int_{\mathbb{A}}\digamma_{\mathrm{sch}}(u)\,\overline{Ξ_{\mathrm{wfn}}(ug^{-1}y)}\,du=\lvert g\rvert^{-1}\hat\digamma_{\mathrm{sch}}(g^{-1}y),
$$
by the change of variables $u=xg$, whose Jacobian is the modulus $\lvert g\rvert^{-1}$. Poisson summation at $x=0$ gives
$$
\sum_{\xi}\digamma_{\mathrm{sch}}(\xi g)=\lvert g\rvert^{-1}\sum_{\xi}\hat\digamma_{\mathrm{sch}}(\xi g^{-1}),
$$
which is the identity.

**Corollary (the self-dual case).** If $\hat\digamma_{\mathrm{sch}}=\digamma_{\mathrm{sch}}$, then $\vartheta_{\mathrm{thf},\digamma}(g)=\lvert g\rvert^{-1}\vartheta_{\mathrm{thf},\digamma}(g^{-1})$.

## The Multiplicative Theta Function and Its Decay

**Definition.** With $\digamma_{\mathrm{sch}}(0)=0$ the **multiplicative theta function** is
$$
\vartheta^{\times}_{\mathrm{thf},\digamma}(g)=\sum_{\xi\in K^\times}\digamma_{\mathrm{sch}}(\xi g)=\vartheta_{\mathrm{thf},\digamma}(g).
$$
When $\digamma_{\mathrm{sch}}(0)\neq0$ the two differ by the constant $\digamma_{\mathrm{sch}}(0)$, and it is the multiplicative sum that descends to a function of rapid decay.

**Theorem (two-sided decay).** Let $\digamma_{\mathrm{sch}}\in\mathcal{S}(\mathbb{A})$ satisfy $\digamma_{\mathrm{sch}}(0)=\hat\digamma_{\mathrm{sch}}(0)=0$. Then for every $N$ there is $C_N$ with
$$
\boxed{\;\lvert\vartheta^{\times}_{\mathrm{thf},\digamma}(g)\rvert\le C_N\,\max\bigl(\lvert g\rvert,\lvert g\rvert^{-1}\bigr)^{-N}=C_N\,e^{-N\lvert\log\lvert g\rvert\rvert}\;}
$$
for all $g\in\mathbb{A}^\times$. If only $\digamma_{\mathrm{sch}}(0)=0$ is assumed, then $\vartheta^{\times}_{\mathrm{thf},\digamma}(g)=\lvert g\rvert^{-1}\hat\digamma_{\mathrm{sch}}(0)+O(1)$ as $\lvert g\rvert\to0$.

**Proof.** As $\lvert g\rvert\to\infty$ the terms with $\xi g$ in a fixed compact set are those with $\lvert\xi\rvert\le c\lvert g\rvert^{-1}$, of which there are $O(\lvert g\rvert^{-[K:\mathbb{Q}]})$ by the lattice-point lemma; each term is $O(\lvert g\rvert^{-N})$ for every $N$, by the decay of $\digamma_{\mathrm{sch}}$ on the support, so the sum is $O(\lvert g\rvert^{-N})$ for every $N$. As $\lvert g\rvert\to0$ write $\vartheta_{\mathrm{thf},\digamma}(g)=\digamma_{\mathrm{sch}}(0)+\vartheta^{\times}_{\mathrm{thf},\digamma}(g)$ and apply theta inversion:
$$
\digamma_{\mathrm{sch}}(0)+\vartheta^{\times}_{\mathrm{thf},\digamma}(g)=\lvert g\rvert^{-1}\bigl(\hat\digamma_{\mathrm{sch}}(0)+\vartheta^{\times}_{\mathrm{thf},\hat\digamma}(g^{-1})\bigr).
$$
If both constants vanish, $\vartheta^{\times}_{\mathrm{thf},\digamma}(g)=\lvert g\rvert^{-1}\vartheta^{\times}_{\mathrm{thf},\hat\digamma}(g^{-1})$, and $\lvert g^{-1}\rvert\to\infty$, so the estimate at infinity applied to $\hat\digamma_{\mathrm{sch}}$ gives $\lvert\vartheta^{\times}_{\mathrm{thf},\digamma}(g)\rvert=O(\lvert g\rvert^{N-1})$ for every $N$. If only $\digamma_{\mathrm{sch}}(0)$ vanishes, the same display shows the blow-up $\lvert g\rvert^{-1}\hat\digamma_{\mathrm{sch}}(0)$.

**Remark.** The two constants are not symmetric in their effect, and this is the reason the hypothesis is a pair. The constant $\digamma_{\mathrm{sch}}(0)$ obstructs the unfolding of the next section, and the constant $\hat\digamma_{\mathrm{sch}}(0)$ obstructs the decay at the origin. A function with $\digamma_{\mathrm{sch}}(0)=0$ and $\hat\digamma_{\mathrm{sch}}(0)\neq0$ has a multiplicative theta function that grows like $\lvert g\rvert^{-1}$ as $\lvert g\rvert\to0$, whatever its decay at infinity.

## Unfolding

**Theorem (unfolding).** Let $\chi$ be a continuous character of $C_K$ and let $\digamma_{\mathrm{sch}}\in\mathcal{S}(\mathbb{A})$ satisfy $\digamma_{\mathrm{sch}}(0)=0$. For $\Re s>1$,
$$
\boxed{\;\int_{C_K}\vartheta^{\times}_{\mathrm{thf},\digamma}(g)\,\chi(g)\,\lvert g\rvert^{s}\,d^\times g=\int_{\mathbb{A}^\times}\digamma_{\mathrm{sch}}(g)\,\chi(g)\,\lvert g\rvert^{s}\,d^\times g=Z(s,\chi,\digamma_{\mathrm{sch}})\;}
$$
and the integral converges absolutely.

**Proof.** Write the left side as an integral over a fundamental domain of $K^\times$ in $\mathbb{A}^\times$. Since $\vartheta^{\times}_{\mathrm{thf},\digamma}$ is a sum over $K^\times$ and $\chi$ is trivial on $K^\times$, the sum unfolds:
$$
\int_{K^\times\backslash\mathbb{A}^\times}\sum_{\xi\in K^\times}\digamma_{\mathrm{sch}}(\xi g)\,\chi(g)\lvert g\rvert^{s}\,d^\times g=\sum_{\xi\in K^\times}\int_{K^\times\backslash\mathbb{A}^\times}\digamma_{\mathrm{sch}}(\xi g)\,\chi(\xi g)\lvert\xi g\rvert^{s}\,d^\times g,
$$
using $\chi(\xi)=1$ and $\lvert\xi\rvert=1$ for $\xi\in K^\times$, and the domains $\xi\cdot(K^\times\backslash\mathbb{A}^\times)$ tile $\mathbb{A}^\times$. The result is the integral over $\mathbb{A}^\times$. Absolute convergence for $\Re s>1$ is the standard estimate of *Adelic Analysis*: the integral of $\lvert\digamma_{\mathrm{sch}}\rvert\lvert g\rvert^{\sigma}$ over $\mathbb{A}^\times$ converges for $\sigma>1$, because the Euler product of the unramified part is $\prod_{v\notin S}(1-q_v^{-\sigma})^{-1}$, which converges there.

**Corollary.** The Mellin transform over $C_K$ of the multiplicative theta function is the global zeta integral, and therefore an Euler product when $\digamma_{\mathrm{sch}}$ and $\chi$ are factorisable. The analytic continuation and the functional equation of that integral are Tate's, in *Adelic Analysis*; what unfolding adds is the reading of the integral as the Mellin transform of a function on $C_K$, which is the object to which the divisor theory of *Divisor Exact Sequences of L-Functions* applies.

## Worked Examples

**Example (the Gaussian, $K=\mathbb{Q}$).** Let $\digamma_{\mathrm{sch}}(x)=e^{-\pi x^2}\prod_p\mathbf{1}_{\mathbb{Z}_p}(x_p)$. This function is self-dual, $\hat\digamma_{\mathrm{sch}}=\digamma_{\mathrm{sch}}$, so theta inversion reads $\vartheta_{\mathrm{thf}}(t)=t^{-1}\vartheta_{\mathrm{thf}}(1/t)$ for $t>0$, where $\vartheta_{\mathrm{thf}}(t)=1+2\sum_{n\ge1}e^{-\pi n^2t^2}$. The identity is exact, and the numerical check below reproduces it on $100$ values of $t$ to $2\cdot10^{-16}$ relative error.

| $t$ | $\vartheta_{\mathrm{thf}}(t)$ | $t^{-1}\vartheta_{\mathrm{thf}}(1/t)$ |
|---|---|---|
| $0.25$ | $4.000000000000$ | $4.000000000000$ |
| $0.5$ | $2.000013949369$ | $2.000013949369$ |
| $1$ | $1.086434811213$ | $1.086434811213$ |
| $2$ | $1.000006974685$ | $1.000006974685$ |
| $4$ | $1.000000000000$ | $1.000000000000$ |

The value at $t=1$ is $1.086434811\ldots$, the Jacobi theta constant $\vartheta_{\mathrm{jcb}}(0,e^{-\pi})=\pi^{1/4}/\Gamma(3/4)$.

**Example (a function with both constants zero).** Let $h(x)=x^2\bigl(e^{-\pi x^2}-2^{3/2}e^{-2\pi x^2}\bigr)$ on $\mathbb{R}$, tensored with $\mathbf{1}_{\mathbb{Z}_p}$ at the finite places. Its Fourier transform is $\hat h(y)=\bigl(\tfrac{1}{2\pi}-y^2\bigr)e^{-\pi y^2}-\bigl(\tfrac{1}{2\pi}-\tfrac{y^2}{2}\bigr)e^{-\pi y^2/2}$, computed from the rule $\widehat{x^2\digamma_{\mathrm{gss}}}(y)=-(2\pi)^{-2}\digamma_{\mathrm{gss}}''(y)$ for the Gaussian $\digamma_{\mathrm{gss}}(y)=e^{-a\pi y^2}$; and $h(0)=\hat h(0)=0$ by the choice of the coefficient $2^{3/2}$. The multiplicative theta function is then $\vartheta^{\times}_{\mathrm{thf},h}(g)=\sum_{n\neq0}h(ng)$, and the theorem predicts decay at both ends. The check below is on $100$ log-spaced points $g\in[0.05,50]$.

| $g$ | $\vartheta^{\times}_{\mathrm{thf},h}(g)$ | $\lvert\vartheta^{\times}_{\mathrm{thf},h}(g)\rvert\max(g,g^{-1})^3$ |
|---|---|---|
| $0.1$ | $-1.2\cdot10^{-16}$ | $1.2\cdot10^{-13}$ |
| $0.5$ | $1.37\cdot10^{-2}$ | $1.10\cdot10^{-1}$ |
| $1$ | $7.59\cdot10^{-2}$ | $7.59\cdot10^{-2}$ |
| $2$ | $2.79\cdot10^{-5}$ | $2.23\cdot10^{-4}$ |
| $4$ | $4.73\cdot10^{-21}$ | $3.03\cdot10^{-19}$ |
| $10$ | $7.30\cdot10^{-135}$ | $7.30\cdot10^{-132}$ |

The last column stays bounded, which is the content of the theorem with $N=3$: the decay is faster than any fixed power at both ends, and the numerical values at $g=10$ are already at the level of the $135$th decimal.

**Example (the identity of the two constants).** For $f=e^{-\pi x^2}-e^{-2\pi x^2}$ one has $f(0)=0$ and $\hat f(0)=1-2^{-1/2}=0.292893\ldots$, so $\vartheta^{\times}_{\mathrm{thf},f}(g)=\lvert g\rvert^{-1}\hat f(0)+O(1)$ as $\lvert g\rvert\to0$ by the theorem. The general inversion $\vartheta^{\times}_{\mathrm{thf},f}(g)=\lvert g\rvert^{-1}\vartheta^{\times}_{\mathrm{thf},\hat f}(g^{-1})-f(0)+\lvert g\rvert^{-1}\hat f(0)$ was checked at $100$ points to an absolute residual of $6.9\cdot10^{-41}$ in $40$-digit arithmetic, and the residual is exactly what the two constants predict.

## Failure of the Degenerate Cases

The statements above fail in five configurations, and each failure is instructive.

First, the hypothesis $\digamma_{\mathrm{sch}}(0)=0$ cannot be dropped from the unfolding. If $\digamma_{\mathrm{sch}}(0)\neq0$ the term $\xi=0$ contributes $\digamma_{\mathrm{sch}}(0)\int_{C_K}\chi\lvert g\rvert^{s}$, which diverges for every $s$ because $C_K$ is not compact; the unfolding then requires a truncation, and the truncated integral has a pole whose residue is $\digamma_{\mathrm{sch}}(0)$. That pole is not a defect: it is the archimedean pole of the completed zeta function.

Second, the hypothesis $\hat\digamma_{\mathrm{sch}}(0)=0$ cannot be dropped from the decay, for the reason of the remark above: the multiplicative theta function blows up like $\lvert g\rvert^{-1}$ at the origin.

Third, the measure must be the self-dual one. With a measure of total mass $c$ on $\mathbb{A}/K$ the Fourier inversion carries a factor, and theta inversion reads $\vartheta_{\mathrm{thf},\digamma}(g)=c\,\lvert g\rvert^{-1}\vartheta_{\mathrm{thf},\hat\digamma}(g^{-1})$; the constant $c$ is the one that the Tamagawa normalisation sets to $1$ and that a careless normalisation of the local measures loses.

Fourth, a character that is not unitary does not give a Mellin transform that is a function of $s$ alone. The unfolding identity is stated for a fixed character $\chi$ of $C_K$ and the variable $s$ is carried by $\lvert\cdot\rvert^{s}$; if $\chi$ is replaced by $\chi\lvert\cdot\rvert^{s_0}$ the integral is the same function shifted, and the family of all characters is the family of all shifts. This is the reason the analytic continuation is stated on the space of quasicharacters rather than on the line $\Re s=1/2$, in *Idelic Zeta Functions and the Mellin Transform*.

Fifth, Poisson summation requires $\digamma_{\mathrm{sch}}$ to be Schwartz for the decay, but not for the identity: for $\digamma_{\mathrm{sch}}$ the indicator of a compact open subgroup, both sides are finite sums and the identity is Riemann–Roch, as in *Adelic Analysis*. The theta function of an indicator is then a step function, and it has no decay; the functional equation survives and the Mellin transform does not.

## Summary

The additive theta function $\vartheta_{\mathrm{thf},\digamma}(g)=\sum_{\xi\in K}\digamma_{\mathrm{sch}}(\xi g)$ converges absolutely and uniformly on compacta of $\mathbb{A}^\times$, and is invariant under multiplication by $K^\times$, so it descends to the idele class group. Theta inversion, $\vartheta_{\mathrm{thf},\digamma}(g)=\lvert g\rvert^{-1}\vartheta_{\mathrm{thf},\hat\digamma}(g^{-1})$, is Poisson summation applied to $x\mapsto\digamma_{\mathrm{sch}}(xg)$ and the change of variables $u=xg$. The multiplicative theta function $\vartheta^{\times}_{\mathrm{thf},\digamma}$, the same sum over $K^\times$, decays like $e^{-N\lvert\log\lvert g\rvert\rvert}$ at both ends exactly when $\digamma_{\mathrm{sch}}(0)=\hat\digamma_{\mathrm{sch}}(0)=0$; with only the first constant zero it blows up like $\lvert g\rvert^{-1}$ at the origin. Unfolding identifies the Mellin transform of $\vartheta^{\times}_{\mathrm{thf},\digamma}$ over $C_K$ with Tate's global zeta integral. The failures are the two constants, the normalisation of the measure, the non-unitary character and the non-Schwartz indicator.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{S}(\mathbb{A})$ | Schwartz–Bruhat space, the restricted product of the local spaces |
| $\digamma_{\mathrm{sch}}$, $\hat\digamma_{\mathrm{sch}}$ | A Schwartz–Bruhat function and its Fourier transform |
| $Ξ_{\mathrm{wfn}}$ | The standard additive character of $\mathbb{A}/K$, trivial on $K$ |
| $\vartheta_{\mathrm{thf},\digamma}(g)$ | $\sum_{\xi\in K}\digamma_{\mathrm{sch}}(\xi g)$, the additive theta function |
| $\vartheta^{\times}_{\mathrm{thf},\digamma}(g)$ | $\sum_{\xi\in K^\times}\digamma_{\mathrm{sch}}(\xi g)$, the multiplicative theta function |
| $\lvert g\rvert$ | The idele norm, with $\lvert g\rvert=1$ on $C_K^1$ |
| $C_K=\mathbb{A}^\times/K^\times$ | The idele class group |
| $Z(s,\chi,\digamma_{\mathrm{sch}})$ | Tate's global zeta integral over $\mathbb{A}^\times$ |
| $\digamma_{\mathrm{sch}}(0)=\hat\digamma_{\mathrm{sch}}(0)=0$ | The pair of conditions for two-sided decay |

## Further Reading

- John Tate, *Fourier Analysis in Number Fields and Hecke's Zeta-Functions* (thesis, Princeton, 1950; in Cassels–Fröhlich, *Algebraic Number Theory*), for the adelic Fourier analysis and the unfolding.
- André Weil, *Basic Number Theory* (Springer, 1967), for Poisson summation on the adeles and the lattice-point estimates used in the convergence proof.
- Goro Shimura, *Introduction to the Arithmetic Theory of Automorphic Functions* (Princeton University Press, 1971), for theta functions and their transformation laws in the classical language.
- Daniel Bump, *Automorphic Forms and Representations* (Cambridge University Press, 1997), for theta functions on the adeles and their relation to the metaplectic cover.
- Henryk Iwaniec and Emmanuel Kowalski, *Analytic Number Theory* (American Mathematical Society, 2004), for the Mellin transform of theta functions and its use in the analytic theory.
- Alessandro Maria Masullo, *The Music of the Primes* (manuscript, 2026), §1.1, for the same object under the notation $\Phi_F(\digamma_{\mathrm{sch}})$ and the two-sided decay statement.
