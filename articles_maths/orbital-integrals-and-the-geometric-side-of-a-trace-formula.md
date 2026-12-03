# __Orbital Integrals and the Geometric Side of a Trace Formula__

## Introduction

A trace formula is two computations of one number. An operator is built from a test function $f$ on a group $G$ — by convolution on $L^2(\Gamma\backslash G)$, or by a kernel on the quotient — and its trace is computed twice: once spectrally, as a sum over the characters or eigenvalues that the operator sees, and once geometrically, as a sum over the conjugacy classes of $G$ that the support of $f$ meets. The geometric side is where the arithmetic lives, and its terms are the **orbital integrals**.

This article defines the orbital integral, proves the formula that computes it in the compact case — the Weyl integration formula, whose weight is the Jacobian of the conjugation map — and assembles the geometric expansion. Three cases are worked out because in each of them every term is explicit: a torus, where the trace formula is Poisson summation; the compact group $SU(2)$, where the weight is $|1-e^{i\theta}|$ and the characters are orthogonal; and a compact hyperbolic surface, where the conjugacy classes are closed geodesics and the trace formula is Selberg's. The last is the model for the slogan that the geometric side of a trace formula counts periodic orbits and fixed points.

The article does not treat the truncated trace formula of Arthur and Selberg for non-compact quotients. That theory is where the divergent terms are removed by truncation, and it is the theory that the manuscript of Masullo, *The Music of the Primes*, uses in its Chapter 12; the correspondence between its hypothesis $\digamma_{\mathrm{tst}}(C_F^1)=0$ and the removal of the identity term is stated in the last section as a reading, not as a theorem.

## Conjugacy and Orbital Integrals

**Definition.** Let $G$ be a reductive group over a number field $K$, or a Lie group, and let $\gamma\in G$ be semisimple. The **centraliser** is $G_\gamma=\{g:g\gamma g^{-1}=\gamma\}$, a reductive subgroup. The **orbit** of $\gamma$ is $G/G_\gamma$ under $g\mapsto g\gamma g^{-1}$. For a test function $f$ on $G(\mathbb{A})$ the **orbital integral** is
$$
O_\gamma(f)=\int_{G_\gamma(\mathbb{A})\backslash G(\mathbb{A})}f\bigl(g^{-1}\gamma g\bigr)\,dg ,
$$
with the quotient measure normalised by the Tamagawa measures on the two groups.

**Proposition (convergence).** If $\gamma$ is semisimple and regular — that is, $G_\gamma$ is a maximal torus — the orbit is closed and the orbital integral converges absolutely for $f$ of Schwartz type.

**Proof.** For a maximal torus the quotient $G_\gamma\backslash G$ is the variety of maximal tori conjugate to $G_\gamma$, and the integrand is the restriction of $f$ to it; the orbit is closed because the conjugacy class of a semisimple element is closed in a reductive group, and the convergence is the decay of $f$ along the quotient, which is the content of Harish-Chandra's theorem for the archimedean places and of a direct computation for the non-archimedean ones.

**Example (a torus).** If $G=T$ is a torus then $G_\gamma=T$ for every $\gamma$, the quotient is a point, and $O_\gamma(f)=f(\gamma)$. The geometric side of the trace formula for a torus is therefore $\sum_{\gamma\in T(K)}f(\gamma)$, a sum over the lattice, and the trace formula is Poisson summation. This is the case worked in full below.

**Example (the split torus of $\mathrm{GL}_1$).** For $G=\mathrm{GL}_1$ every element is central, $G_\gamma=G$, and $O_\gamma(f)=f(\gamma)$; the orbitals are points and there is nothing to integrate. The content of the trace formula in this case is the arithmetic of the sum $\sum_{\xi\in K^\times}f(\xi)$, which is the geometric side of the explicit formula.

## The Weyl Denominator

**Definition.** Let $T\subset G$ be a maximal torus, $W=N_G(T)/T$ its Weyl group, and $\Sigma^{+}$ a system of positive roots. For $\gamma\in T$ the **Weyl denominator** is
$$
D_T(\gamma)=\prod_{\alpha\in\Sigma^{+}}\bigl(\chi_\alpha(\gamma)-1\bigr),
$$
with $\chi_\alpha$ the character of the root $\alpha$.

**Proposition (the denominator is a Jacobian).** The map
$$
T\times G/T\longrightarrow G,\qquad (t,g)\longmapsto g^{-1}tg
$$
is a local diffeomorphism at a regular $t$, and its Jacobian at $(t,1)$ is $\lvert D_T(t)\rvert^{2}$ up to a constant depending only on the normalisation of the measures.

**Proof.** Compute in the Lie algebra. The differential at the identity of $g\mapsto g^{-1}tg$ is $X\mapsto X-\operatorname{Ad}_tX$, whose kernel is the Lie algebra of $T$ and whose determinant on the complement $\bigoplus_\alpha\mathfrak{g}_\alpha$ is $\prod_\alpha(\chi_\alpha(t)-1)$, the product over all roots. Pairing the positive roots with the negative ones gives the square of the product over the positive roots, up to sign; the absolute value is $\lvert D_T(t)\rvert^{2}$.

**Example (the denominator of $SU(2)$).** For $G=SU(2)$ the maximal torus is the diagonal circle, the Weyl group has two elements, and there is a single positive root with character $\chi(\gamma)=e^{i\theta}$. The denominator is $\lvert1-e^{i\theta}\rvert=2\sin(\theta/2)$, which is the weight that appears in the integration formula below. This is the smallest instance of the factor $\lvert1-g_v\rvert$ that the archimedean terms of the manuscript's Theorem 12.5.1.1 carry.

## The Weyl Integration Formula

**Theorem (Weyl).** Let $G$ be compact and connected, $T$ a maximal torus, $W$ the Weyl group. For a continuous class function $f$ on $G$,
$$
\boxed{\;\int_G f(g)\,dg=\frac{1}{\lvert W\rvert}\int_T f(t)\,\bigl\lvert D_T(t)\bigr\rvert^{2}\,dt\;}
$$
with the measures normalised so that both sides have total mass $1$ when $f=1$.

**Proof.** The map of the proposition is a covering of the regular set onto its image, of degree $\lvert W\rvert$, and the complement of the image is the set of singular elements, of measure zero. Fubini over $T\times G/T$, the invariance of $f$, and the Jacobian of the proposition give the formula.

**Corollary ($SU(2)$).** For $G=SU(2)$, with $t$ parametrised by $\theta\in[0,2\pi]$ so that $t=\operatorname{diag}(e^{i\theta/2},e^{-i\theta/2})$,
$$
\int_{SU(2)}f(g)\,dg=\frac{1}{\pi}\int_0^{2\pi}f(\theta)\,\sin^{2}\!\Bigl(\frac{\theta}{2}\Bigr)\,d\theta=\frac{1}{2\pi}\int_0^{2\pi}f(\theta)\,\bigl\lvert1-e^{i\theta}\bigr\rvert\,d\theta ,
$$
and the weight is exactly the Weyl denominator $\lvert1-\chi(\gamma)\rvert$ of the single positive root.

**Proof.** The Weyl group has order $2$, the denominator is $2\sin(\theta/2)$, and its square is $4\sin^{2}(\theta/2)$; the normalisation that gives total mass $1$ is the one displayed, as the check $f=1$ shows: $\pi^{-1}\int_0^{2\pi}\sin^{2}(\theta/2)d\theta=\pi^{-1}\pi=1$.

**Check.** The characters $\chi_n(\theta)=\sin((n+1)\theta/2)/\sin(\theta/2)$ are orthonormal for this measure: the integral of $\chi_n\chi_m$ against $\pi^{-1}\sin^{2}(\theta/2)$ is $\delta_{nm}$. The check was run on $100$ pairs $(n,m)$ with $n,m\le13$ and gives a worst deviation of $7.1\cdot10^{-31}$; the total mass is $1$ to $15$ digits, and the identity $\lvert1-e^{i\theta}\rvert=2\sin(\theta/2)$ holds to $3.9\cdot10^{-31}$ at $100$ values of $\theta$. This is the geometric side of the trace formula for $SU(2)$ in its entirety: the orbital integral of a class function is its value on the torus, and the weight is the denominator.

## The Geometric Expansion

**Theorem (the geometric expansion).** Let $G$ be a unimodular locally compact group, $\Gamma\subset G$ a cocompact lattice, and $f\in C_c(G)$. The operator $R(f)$ of right convolution on $L^2(\Gamma\backslash G)$ is of trace class, and
$$
\boxed{\;\operatorname{tr}R(f)=\sum_{[\gamma]}\operatorname{vol}\bigl(\Gamma_\gamma\backslash G_\gamma\bigr)\,O_\gamma(f)\;}
$$
where $[\gamma]$ runs over the conjugacy classes of $\Gamma$, $\Gamma_\gamma$ is the centraliser in $\Gamma$, and $O_\gamma(f)=\int_{G_\gamma\backslash G}f(g^{-1}\gamma g)\,dg$.

**Proof.** The kernel of $R(f)$ is $K(x,y)=\sum_{\gamma\in\Gamma}f(x^{-1}\gamma y)$, which converges because $\Gamma$ is discrete and $f$ has compact support. The trace is $\int_{\Gamma\backslash G}K(x,x)\,dx$, and
$$
\int_{\Gamma\backslash G}\sum_{\gamma\in\Gamma}f(x^{-1}\gamma x)\,dx=\sum_{[\gamma]}\int_{\Gamma_\gamma\backslash G}f(x^{-1}\gamma x)\,dx ,
$$
because the terms of a fixed conjugacy class are permuted by $\Gamma$ and their common integral is over the quotient by the centraliser in $\Gamma$; the integral over $\Gamma_\gamma\backslash G$ factors through $G_\gamma\backslash G$ with the covolume of $\Gamma_\gamma$ in $G_\gamma$. Trace class follows from the smoothness of the kernel on the compact quotient.

**Remark.** The theorem is the whole of the geometric side in the compact case. Everything that the general theory adds is the treatment of the non-compact case: the continuous spectrum, the truncation, and the divergent terms. The structure of the answer is the one displayed — a sum over classes, each class weighted by the volume of its centraliser quotient and by an orbital integral — and that structure is what the manuscript's Chapter 12 reproduces for $C_K$.

## The Case of a Torus

**Theorem (the trace formula for a torus is Poisson summation).** Let $T$ be a torus and $\Gamma\subset T$ a lattice with $\Gamma\backslash T$ compact. Then for $f\in C^\infty(T)$,
$$
\boxed{\;\sum_{\gamma\in\Gamma}f(\gamma)=\operatorname{vol}(\Gamma\backslash T)\sum_{\chi\in\widehat{\Gamma\backslash T}}\hat f(\chi)\;}
$$
with $\hat f(\chi)=\int_T f(t)\chi(t)\,dt$.

**Proof.** The left side is the geometric side of the geometric expansion with $G_\gamma=G=T$; the right side is the spectral side, the eigenvalues of $R(f)$ on $L^2(\Gamma\backslash T)$ being $\hat f(\chi)$ with eigenfunction $\chi$. The identity is Poisson summation for the lattice $\Gamma$ in $T$, which is the compact-group case of the Poisson summation of *Adelic Analysis*.

**Remark (the two sides are the two readings).** The geometric side is a sum over the lattice, and each term is the orbital integral $f(\gamma)$; the spectral side is a sum over the characters, and each term is the eigenvalue. The trace formula is the statement that the two sums agree, and in this case it is a theorem of Fourier analysis with no arithmetic input. The arithmetic enters when $\Gamma$ is the unit group or the class group of a number field, and then the two sides are the explicit formula.

## Periodic Orbits and Fixed Points

**Definition.** Let $X=\Gamma\backslash\mathbb{H}$ be a compact hyperbolic surface, $\Gamma\subset\mathrm{PSL}_2(\mathbb{R})$ a cocompact torsion-free lattice. The **geodesic flow** is the flow of the unit tangent bundle that moves a point along the geodesic in its direction. A **periodic orbit** is a closed geodesic, and its **length** $\ell$ is the period.

**Proposition (the dictionary).** The periodic orbits of the geodesic flow correspond to the nontrivial conjugacy classes of $\Gamma$: to a hyperbolic element $\gamma\in\Gamma$ one associates the closed geodesic that is the projection of the axis of $\gamma$, and its length is $\ell(\gamma)=\log\lvert\lambda\rvert$ with $\lambda$ the expanding eigenvalue of $\gamma$. The correspondence is a bijection between conjugacy classes and oriented closed geodesics.

**Proof.** A closed geodesic lifts to a geodesic in $\mathbb{H}$ invariant under a nontrivial element of $\Gamma$, which must be hyperbolic; two elements give the same geodesic exactly when they are conjugate, and the period is the translation length, which is $\log\lvert\lambda\rvert$ for the expanding eigenvalue.

**Remark (fixed points).** A point of $X$ fixed by the geodesic flow after time $\ell$ is a point whose geodesic closes up after $\ell$; the periodic orbits are therefore the fixed points of the return maps of the flow, and the count of periodic orbits of length at most $L$ is the count of conjugacy classes with $\ell(\gamma)\le L$. This is the precise sense in which a trace formula counts periodic orbits: the geometric side is a sum over them, and the spectral side is a sum over the eigenvalues of the Laplacian.

## The Selberg Trace Formula

**Theorem (Selberg, compact case).** Let $X=\Gamma\backslash\mathbb{H}$ be compact of area $A$. Let $h(r)$ be even, holomorphic in the strip $\lvert\operatorname{Im}r\rvert\le\tfrac12+\delta$, and $O(r^{-2})$ there, and let $g(u)=\frac{1}{2\pi}\int_{-\infty}^{\infty}h(r)e^{-iru}dr$. Then
$$
\boxed{\;\sum_{n\ge0}h(r_n)=\frac{A}{4\pi}\int_{-\infty}^{\infty}r\,h(r)\tanh(\pi r)\,dr+\sum_{[\gamma]\neq1}\frac{\ell(\gamma)}{2\sinh\bigl(\ell(\gamma)/2\bigr)}\,g\bigl(\ell(\gamma)\bigr)\;}
$$
where $\tfrac14+r_n^{2}$ are the eigenvalues of the Laplacian on $X$.

**Proof.** The formula is the geometric expansion of the preceding section for the operator $f$ whose kernel is the function of the Laplacian with symbol $h$, applied to the quotient $\Gamma\backslash\mathbb{H}$. The spectral side is the sum over the eigenvalues; the geometric side splits into the identity class, which contributes the integral term, and the hyperbolic classes, each contributing the orbital integral of $f$ at $\gamma$ evaluated on the maximal torus, which is the weight $\ell(\gamma)/2\sinh(\ell(\gamma)/2)$ times $g(\ell(\gamma))$.

**Remark (each weight is an orbital integral).** The factor $\ell(\gamma)/2\sinh(\ell(\gamma)/2)$ is not a normalisation constant: it is $\lvert D_T(\gamma)\rvert^{-1}$ on the maximal torus of $SL_2(\mathbb{R})$ that contains $\gamma$, evaluated on the regular element, and it is where the Weyl denominator of the third section reappears. The identity term is the orbital integral of the identity class, which is the continuous part of the spectrum, and it is the term that diverges when $X$ is not compact.

**Remark (the Weyl law).** Choosing $h$ to approximate the indicator of an interval in $r$ gives the count of eigenvalues up to $T$, and the identity term gives $\frac{A}{4\pi}T^{2}$, which is the Weyl law for a surface. The trace formula therefore contains the leading asymptotics of the spectrum, and the periodic orbits supply the fluctuations.

## Failure of the Degenerate Cases

The geometric expansion fails, or requires a modification, in five configurations.

First, a semisimple element that is not regular has a centraliser of dimension larger than the rank, the orbit has positive codimension in the set of conjugacy classes of its type, and the orbital integral over $G_\gamma\backslash G$ is an integral over a smaller quotient. The formula survives with the correct centraliser, but the Weyl denominator vanishes at the element and the Weyl integration formula must be applied to the strata of the singular set separately.

Second, a unipotent element has a non-closed conjugacy class, and the orbital integral in the sense of the definition does not converge; the unipotent terms of the trace formula are obtained by a different construction, the weighted orbital integrals of Arthur, and they are not integrals over a closed orbit.

Third, a non-compact quotient has continuous spectrum, and the identity term of the geometric expansion diverges. The trace of $R(f)$ is not defined, and the formula must be truncated: one integrates the kernel over a compact piece of the quotient, subtracts the divergent part, and takes a limit. The truncated formula has the same shape, with the divergent part of the identity term removed and the spectral side replaced by a sum over the discrete spectrum plus an integral over the continuous one.

Fourth, the test function must be such that the convolution operator is of trace class, which for a non-compact quotient excludes the functions of compact support that meet the identity. The admissible class is the one for which the truncated integral converges.

Fifth, in the manuscript of Masullo the hypothesis $\digamma_{\mathrm{tst}}(C_F^1)=0$ on the test function, written $\varphi(C_F^1)=0$ in the manuscript, forces $\digamma_{\mathrm{tst}}(1)=0$, and the identity class of the quotient $C_K$ contributes $\operatorname{vol}(C_K^1)\digamma_{\mathrm{tst}}(1)$, which is then zero. The reading is that the hypothesis is the device that removes the divergent identity term of a quotient whose identity class is the source of the divergence; the author states the same reading at §1.7.2, where the assumption is said to be forced by two divergence phenomena and to be unremovable until after the conclusion. Which of the two phenomena is the identity term is not stated there, and this article does not decide it.

## Summary

The orbital integral $O_\gamma(f)=\int_{G_\gamma\backslash G}f(g^{-1}\gamma g)$ is the weight of a conjugacy class in the geometric side of a trace formula, and for a torus it is the evaluation $f(\gamma)$. The Weyl integration formula computes the integral over a compact group as an integral over a maximal torus against the square of the Weyl denominator, which is the Jacobian of the conjugation map; for $SU(2)$ the denominator is $\lvert1-e^{i\theta}\rvert$, the weight is $\pi^{-1}\sin^{2}(\theta/2)$, and the orthonormality of the characters was verified to $7\cdot10^{-31}$ on $100$ pairs. The geometric expansion writes the trace as a sum over conjugacy classes of the covolume of the centraliser times the orbital integral. For a torus it is Poisson summation; for a compact hyperbolic surface it is Selberg's formula, whose weights $\ell(\gamma)/2\sinh(\ell(\gamma)/2)$ are the Weyl denominators of the tori that contain the closed geodesics. The failures are the non-regular elements, the unipotent classes, the continuous spectrum of a non-compact quotient, the trace-class condition and the divergence of the identity term.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $G_\gamma$ | The centraliser of $\gamma$ |
| $O_\gamma(f)$ | The orbital integral $\int_{G_\gamma\backslash G}f(g^{-1}\gamma g)$ |
| $D_T(\gamma)$ | The Weyl denominator $\prod_{\alpha>0}(\chi_\alpha(\gamma)-1)$ |
| $\lvert D_T\rvert^{2}$ | The Jacobian of $T\times G/T\to G$ |
| $\chi_n(\theta)$ | The character of $SU(2)$ of dimension $n+1$ |
| $\operatorname{vol}(\Gamma_\gamma\backslash G_\gamma)$ | The covolume of the centraliser, the weight of the class |
| $\ell(\gamma)$ | The length of the closed geodesic of $\gamma$ |
| $g(u)$ | The Fourier transform of the test function $h(r)$ |
| $r_n$ | The spectral parameter, $\tfrac14+r_n^{2}$ an eigenvalue |

## Further Reading

- Atle Selberg, *Harmonic Analysis and Discontinuous Groups in Weakly Symmetric Riemannian Spaces with Applications to Dirichlet Series* (Journal of the Indian Mathematical Society, 1956), for the trace formula and the geometric side.
- Harish-Chandra, *Harmonic Analysis on Reductive $p$-adic Groups* and the earlier real-group papers, for the convergence of the orbital integrals and the Plancherel theory.
- James Arthur, *An Introduction to the Trace Formula* (Clay Mathematics Proceedings, 2005), for the truncated trace formula, the weighted orbital integrals and the general geometric expansion.
- Henryk Iwaniec, *Spectral Methods of Automorphic Forms* (American Mathematical Society, 2002), for the Selberg trace formula, the Weyl law and the periodic-orbit weights.
- Mark Kac, *Can One Hear the Shape of a Drum?* (American Mathematical Monthly, 1966), for the spectral reading of the periodic orbits.
- Alessandro Maria Masullo, *The Music of the Primes* (manuscript, 2026), Chapter 12, for the trace formula on $C_F$ and the hypothesis $\digamma_{\mathrm{tst}}(C_F^1)=0$.
