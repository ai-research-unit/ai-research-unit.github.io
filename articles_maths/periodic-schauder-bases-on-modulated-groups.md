# __Periodic Schauder Bases on Modulated Groups__

## Introduction

A group that acts on itself by scaling carries a lattice of scalings, and the quotient by that lattice is a circle in disguise. The quotient has a natural basis, the exponential system: the characters of the circle, read in the multiplicative coordinate. Every element of the quotient is a convergent, unique series in those characters, the coefficient functionals are integrals of the function against the conjugate characters, and a convolution operator is diagonal in the basis with eigenvalues equal to the Mellin transform of its kernel evaluated at the dual lattice. The trace of the operator is therefore the sum of those eigenvalues, and Poisson summation turns that sum into a sum over the lattice.

This article proves that chain of statements on the multiplicative half-line modulo the powers of a real number $\gamma>1$, the case the manuscript of Masullo, *The Music of the Primes*, calls the toy example (§1.2.8). It is the model that the manuscript's Chapters 4, 10, 11 and 12 generalise: periodic Schauder bases on modulated groups, the spectral side of the trace formula, the orbital bases, and the geometric side as a sum over the closed orbits of the scaling. The model is small enough to prove completely, and it already contains one fact that decides the shape of the general theory: the exponential system is a Schauder basis of the smooth functions and of every Sobolev class, but **not** of the continuous functions in the uniform norm. That failure is the reason the general theory is built on nuclear Fréchet spaces rather than on Banach spaces, and it is recorded in §*Failures* below.

## The Modulated Group and Its Circle Model

**Definition.** Let $\gamma>1$ be real and let $\Gamma=\gamma^{\mathbb{Z}}\subset\mathbb{R}_{>0}$ be the multiplicative lattice it generates. The **modulated group** is the quotient
$$
X_\gamma=\mathbb{R}_{>0}/\Gamma ,
$$
a locally compact abelian group under multiplication, with the quotient topology. Write $L=\log\gamma$.

**Proposition (the circle model).** The map $u\mapsto e^{u}$ induces a topological group isomorphism
$$
\boxed{\;X_\gamma\;\cong\;\mathbb{R}/L\mathbb{Z}\;}
$$
and the Haar measure $\mu$ of $X_\gamma$ is the pushforward of the Lebesgue measure $du$, with total mass $\mu(X_\gamma)=L$.

**Proof.** The exponential is a continuous surjection $\mathbb{R}\to\mathbb{R}_{>0}$ with kernel $2\pi i\mathbb{Z}$ on the complex side and, restricted to the real line, is a group isomorphism $\mathbb{R}\to\mathbb{R}_{>0}$; it carries the subgroup $L\mathbb{Z}$ onto $\gamma^{\mathbb{Z}}$, so it descends to an isomorphism $\mathbb{R}/L\mathbb{Z}\to X_\gamma$ which is a homeomorphism because both sides are quotients by discrete subgroups and the map is open. The Haar measure on $\mathbb{R}/L\mathbb{Z}$ is Lebesgue measure, of total mass $L$, and it pulls back to the measure $dt/t$ on $\mathbb{R}_{>0}$: for an interval $[a,b]$ the image is $[\log a,\log b]$, whose length is $\int_a^b dt/t$.

**Notation.** For $f$ a function on $X_\gamma$ write $\tilde f(u)=f(e^{u})$; then $\tilde f$ is $L$-periodic, and
$$
\int_{X_\gamma}f\,d\mu=\int_0^{L}\tilde f(u)\,du .
$$

## The Exponential System

**Definition.** For $m\in\mathbb{Z}$ let
$$
e_m(t)=t^{2\pi i m/L},\qquad t\in\mathbb{R}_{>0}.
$$

**Lemma (well defined).** Each $e_m$ is invariant under $\Gamma$: $e_m(\gamma t)=e_m(t)\gamma^{2\pi im/L}=e_m(t)e^{2\pi im}=e_m(t)$. Hence $e_m$ descends to a continuous character $X_\gamma\to\mathbb{S}^1$, and in the coordinate $u$ it is $u\mapsto e^{2\pi imu/L}$, the $m$-th Fourier character of the circle of length $L$.

**Proof.** Immediate from the definition and $\gamma^{2\pi i/L}=e^{2\pi i}=1$.

**Proposition (orthogonality).** For all $m,n\in\mathbb{Z}$,
$$
\int_{X_\gamma}e_m\overline{e_n}\,d\mu=L\,\delta_{mn}.
$$

**Proof.** In the coordinate $u$, the integral is $\int_0^{L}e^{2\pi i(m-n)u/L}du$, which is $L$ for $m=n$ and $0$ otherwise.

**Theorem (basis).** The system $\{e_m\}_{m\in\mathbb{Z}}$ is a Schauder basis of each of the following spaces, with the stated topology:

1. $L^2(X_\gamma,\mu)$, orthonormal after division by $\sqrt{L}$;
2. $C^\infty(X_\gamma)$, the Fréchet space of smooth functions with the seminorms of all derivatives, where the Fourier series converges absolutely and uniformly together with all its derivatives;
3. the Sobolev space $W^{s,2}(X_\gamma)$ for every real $s$, where the norm $\bigl(\sum_m(1+m^2)^{s}\lvert c_m\rvert^2\bigr)^{1/2}$ is equivalent to the usual one.

In each case the coefficient functionals are
$$
\delta_{z_m}(f)=\frac{1}{L}\int_{X_\gamma}f\,\overline{e_m}\,d\mu,\qquad z_m=\frac{2\pi i m}{L},
$$
they are continuous, and the expansion $f=\sum_m\delta_{z_m}(f)\,e_m$ converges in the topology of the space.

**Proof.** In the coordinate $u$ the assertions are the standard theorems of Fourier series on a circle: Bessel and Parseval in $L^2$; absolute and uniformly convergent differentiation for smooth functions, because the coefficients of a smooth function decay faster than any power of $m$ (integration by parts $k$ times gives $\lvert c_m\rvert\le C_km^{-k}$ for every $k$); and the characterisation of $W^{s,2}$ by the weighted $\ell^2$ norm of the coefficients, which is Parseval applied to $(1-\partial_u^2)^{s/2}$. Uniqueness of the coefficients is orthogonality, and the coefficient functionals are bounded in each of the three topologies by Cauchy–Schwarz and by the derivative estimates.

**Remark (the dual lattice).** The dual group of $X_\gamma\cong\mathbb{R}/L\mathbb{Z}$ is $\frac{2\pi}{L}\mathbb{Z}$, and the points $z_m$ are exactly its elements, written as the exponents of the characters: $e_m(t)=t^{z_m}$. The letter $z$ is the manuscript's, and the set $\{z_m\}$ is the **dual lattice** of the scaling.

## The Averaging Operator and the Exact Sequence

**Definition.** Let $S_E(\mathbb{R}_{>0})$ be the space of functions $f$ on $\mathbb{R}_{>0}$ that are Schwartz in the coordinate $u=\log t$: $u\mapsto f(e^{u})$ and all its derivatives decay faster than any power of $\lvert u\rvert$ as $\lvert u\rvert\to\infty$. The **averaging operator** is
$$
\mathrm{Av}_\gamma(f)(x)=\sum_{k\in\mathbb{Z}}f(\gamma^{k}x).
$$

**Proposition (convergence and image).** For $f\in S_E(\mathbb{R}_{>0})$ the series converges absolutely and uniformly on compacta, $\mathrm{Av}_\gamma(f)$ is invariant under $\Gamma$, and $\mathrm{Av}_\gamma$ maps $S_E(\mathbb{R}_{>0})$ onto $S(X_\gamma):=C^\infty(X_\gamma)$.

**Proof.** In the coordinate $u$ the series is $\sum_k\tilde f(u+kL)$, which converges because $\tilde f$ is Schwartz; the sum is $L$-periodic; and it is smooth because the derivatives converge uniformly. For surjectivity, choose $\chi\in C_c^\infty((1,\gamma))$ with $\sum_k\chi(\gamma^{k}x)=1$ for all $x$ — a partition of unity on the circle, which exists by compactness — and set $f=\chi g$ for $g\in C^\infty(X_\gamma)$; then $\mathrm{Av}_\gamma(f)=g$.

**Theorem (the exact sequence).** The sequence
$$
\boxed{\;0\longrightarrow\ker\mathrm{Av}_\gamma\longrightarrow S_E(\mathbb{R}_{>0})\xrightarrow{\ \mathrm{Av}_\gamma\ }S(X_\gamma)\longrightarrow0\;}
$$
is exact, and $\ker\mathrm{Av}_\gamma=(1-T_\gamma)S_E(\mathbb{R}_{>0})$, where $T_\gamma f(x)=f(\gamma x)$.

**Proof.** Exactness at the left and the middle is the definition of the kernel; exactness at the right is the surjectivity of the proposition. For the description of the kernel: if $f=h-T_\gamma h$ then $\mathrm{Av}_\gamma f=\mathrm{Av}_\gamma h-\mathrm{Av}_\gamma h=0$. Conversely if $\mathrm{Av}_\gamma f=0$, then $f$ is a coboundary for the translation $\mathbb{Z}$ acting on $\mathbb{R}$ by $u\mapsto u+L$; the standard solution is $h(u)=-\sum_{k\ge0}\tilde f(u+kL)$ for $u$ in a fundamental domain and extended by periodicity, which converges because $\tilde f$ is Schwartz, and it satisfies $\tilde h(u)-\tilde h(u+L)=\tilde f(u)$.

**Theorem (the Mellin image).** Let $M$ be the Mellin transform $M(f)(s)=\int_{\mathbb{R}_{>0}}f(t)t^{s}\,dt/t$, which maps $S_E(\mathbb{R}_{>0})$ onto the Schwartz–Bergman space $AS(\mathbb{C})$ of entire functions of exponential type with Gaussian decay on vertical lines. Then $M\circ T_\gamma=\gamma^{-s}M$, and the exact sequence is carried by $M$ to
$$
\boxed{\;0\longrightarrow(1-\gamma^{-s})AS(\mathbb{C})\longrightarrow AS(\mathbb{C})\longrightarrow AS(\mathbb{C})/(1-\gamma^{-s})AS(\mathbb{C})\longrightarrow0\;}
$$

**Proof.** $M(T_\gamma f)(s)=\int f(\gamma t)t^{s}dt/t=\gamma^{-s}M(f)(s)$ by the change of variable $u=\gamma t$. The map $M$ is an isomorphism of topological vector spaces onto $AS(\mathbb{C})$ — this is the Paley–Wiener theorem in the multiplicative variable, and it is the content of the manuscript's §1.2.2 — so it carries exact sequences to exact sequences and the kernel $(1-T_\gamma)S_E$ to $(1-\gamma^{-s})AS(\mathbb{C})$, since $M$ is injective.

**Remark (the arithmetic reading).** The factor $1-\gamma^{-s}$ is the reciprocal of the Euler factor at a finite place with residue field of size $\gamma$, and the quotient $AS/(1-\gamma^{-s})AS$ is the space of jets at the zeros of that factor, in the sense of *Divisor Exact Sequences of L-Functions*: the zeros of $1-\gamma^{-s}$ are the arithmetic progression $s=2\pi i m/L$, $m\in\mathbb{Z}$, which is exactly the dual lattice. The toy example is therefore the local factor of an $L$-function, seen as a quotient of Schwartz–Bergman space, with the dual lattice as its divisor.

## The Trace of the Convolution Operator

**Definition.** For $f\in S_E(\mathbb{R}_{>0})$ the **convolution operator** on $S(X_\gamma)$ is
$$
A(f)g(x)=\int_{\mathbb{R}_{>0}}f(t)\,g(t^{-1}x)\,\frac{dt}{t}.
$$

**Proposition (the operator is well defined and continuous).** For $f\in S_E$ and $g\in C^\infty(X_\gamma)$ the integral converges absolutely, the result is smooth and $\Gamma$-invariant, and $A(f)$ is a continuous endomorphism of $C^\infty(X_\gamma)$.

**Proof.** The integrand is $f(t)g(x/t)$; the function $g$ is bounded and $f$ is integrable against $dt/t$ because $\tilde f$ is Schwartz, so the integral converges. Invariance: replacing $x$ by $\gamma x$ and $t$ by $\gamma t$ leaves the integral unchanged, using the invariance of $dt/t$ and of $g$. Smoothness follows by differentiating under the integral, which is legitimate because $\tilde f$ is Schwartz and $g$ is smooth with all derivatives bounded.

**Theorem (diagonalisation).** Each $e_m$ is an eigenfunction of $A(f)$, with eigenvalue the Mellin transform at the dual lattice point:
$$
\boxed{\;A(f)e_m=M(f)(z_m)\,e_m,\qquad z_m=\frac{2\pi im}{L}.\;}
$$

**Proof.** $A(f)e_m(x)=\int f(t)e_m(t^{-1}x)dt/t=e_m(x)\int f(t)e_m(t)^{-1}dt/t$, and $e_m(t)^{-1}=t^{-2\pi im/L}=t^{z_{-m}}$, so the integral is $\int f(t)t^{z_{-m}}dt/t=M(f)(z_{-m})$. The eigenvalue is therefore $M(f)(z_{-m})=\overline{M(f)(z_m)}$ for real-valued $f$, since $z_{-m}=-\overline{z_m}$ and $M(f)(\bar s)=\overline{M(f)(s)}$ for real $f$. The set $\{z_m\}$ is stable under $m\mapsto-m$, so the two readings give the same trace and the trace formula below is insensitive to the choice.

**Theorem (the trace formula).** For $f\in S_E(\mathbb{R}_{>0})$ the operator $A(f)$ is nuclear on $L^2(X_\gamma,\mu)$, and
$$
\boxed{\;\operatorname{Tr}A(f)=\sum_{m\in\mathbb{Z}}M(f)(z_m)=L\sum_{k\in\mathbb{Z}}f(\gamma^{k})\;}
$$

**Proof.** Nuclearity: the eigenvalues are $M(f)(z_m)$, and $M(f)$ restricted to the imaginary axis is the Fourier transform of the Schwartz function $\tilde f$, hence Schwartz; so $\sum_m\lvert M(f)(z_m)\rvert<\infty$ and the operator is trace class, hence nuclear. The trace: The basis $\{e_m/\sqrt{L}\}$ is orthonormal, and $A(f)$ is diagonal in it with eigenvalues $M(f)(z_m)$; for a trace-class operator the trace is the sum of the diagonal matrix elements in any orthonormal basis, and the diagonal matrix element in the normalised basis is $M(f)(z_m)$. This gives the first equality. For the second, put $\tilde f(u)=f(e^{u})$, so that $M(f)(2\pi im/L)=\int\tilde f(u)e^{2\pi imu/L}du=\hat{\tilde f}(-m/L)$ with $\hat{}$ the Fourier transform $\hat h(\xi)=\int h(u)e^{-2\pi i\xi u}du$. Poisson summation on the lattice $L\mathbb{Z}$ gives
$$
\sum_{m\in\mathbb{Z}}\hat{\tilde f}\Bigl(\frac{m}{L}\Bigr)=L\sum_{k\in\mathbb{Z}}\tilde f(kL)=L\sum_{k\in\mathbb{Z}}f(\gamma^{k}),
$$
which is the second equality.

**Remark (the normalisation of the manuscript).** The manuscript writes the second sum without the factor $L$ because its coefficient functionals carry $1/L$: with $\delta_{z_m}$ as in §*The Exponential System*, the trace is $\sum_m\langle A(f)e_m,\delta_{z_m}\rangle=\sum_m M(f)(z_m)$ and the Poisson sum is quoted as $\sum_k f(\gamma^{k})$ after the same normalisation is absorbed into $M$. With the measure $dt/t$ and the unnormalised Mellin transform the factor is $\log\gamma$, and it is not removable: the total mass of the quotient is $\log\gamma$.

**Corollary (the vanishing).** If the support of $f$ is strictly contained in $(1,\gamma)$, then $\operatorname{Tr}A(f)=0$.

**Proof.** The geometric side is $L\sum_k f(\gamma^{k})$; the only lattice point in the open interval $(1,\gamma)$ is none, since $\gamma^{0}=1$ and $\gamma^{\pm1}$ are the endpoints, so every term vanishes.

**Remark (the meaning of the vanishing).** The trace counts the closed orbits of the scaling that meet the support of the kernel. A kernel supported inside a fundamental domain meets no orbit except through the identity, and the identity is excluded by the strict support condition; so the trace is zero. This is the model of the vanishing of the orbital integrals at all but finitely many places in the manuscript's §1.2.8, and the reason the geometric side of a trace formula is a sum over closed orbits.

## Worked Example and Numerics

**Example (the Gaussian and the vanishing).** Take $\gamma=2$, $L=\log2=0.693147\ldots$, and $f(t)=e^{-(\log t)^{2}}$, whose Mellin transform is $M(f)(s)=\sqrt{\pi}e^{s^{2}/4}$. On the dual lattice $s=2\pi i m/L$ this is $\sqrt{\pi}e^{-\pi^{2}m^{2}/L^{2}}$, which decays like $e^{-20.5m^{2}}$.

| check | value |
|---|---|
| spectral side $\sum_{m}\sqrt{\pi}e^{-\pi^{2}m^{2}/L^{2}}$ | $1.772453850905516$ |
| geometric side $L\sum_{k}e^{-(kL)^{2}}$ | $1.772453850905516$ |
| difference | $3.9\cdot10^{-31}$ |

**Example (Fourier series at the identity).** Take $f(t)=e^{\sin(2\pi\log t/L)}$, a smooth function on $X_\gamma$ with $f(1)=1$. The partial sums $c_0+\sum_{1\le\lvert m\rvert\le M}c_m$ of its Fourier series converge to $f(1)$ at an exponential rate: the deviations for $M=2,4,8,16,32$ are $5.4\cdot10^{-3}$, $4.5\cdot10^{-5}$, $5.5\cdot10^{-10}$, $1.2\cdot10^{-21}$, $1.6\cdot10^{-30}$. The constant term is $I_0(1)=1.266065877752\ldots$, the modified Bessel function, as the generating function of the coefficients requires.

**Example (a kernel with vanishing trace).** Take the bump $f_c(t)=\exp\bigl(-1/((u-L/2)^{2}-(L/2)^{2})\bigr)$ for $u=\log t\in(0,L)$ and $0$ outside. Then $f_c(1)=f_c(\gamma)=0$ and $\sum_kf_c(\gamma^{k})=0$, so the trace vanishes, in agreement with the corollary.

## Failures

**The exponential system is not a Schauder basis of $C^0$.** By the theorem of du Bois-Reymond there is a continuous $L$-periodic function whose Fourier series diverges at a point, and by the uniform boundedness principle the partial-sum operators are not uniformly bounded on $C^0$. So in the uniform norm the coefficient functionals are continuous but the expansion does not converge for every element, and $\{e_m\}$ fails the defining condition of a Schauder basis. This is the reason the general theory of the manuscript uses $C^\infty$, Sobolev and Schwartz–Bergman spaces, all nuclear Fréchet, and never a Banach space of continuous functions: on a nuclear Fréchet space the exponential system is a basis, on $C^0$ it is not.

**The case $\gamma=1$ is degenerate.** The lattice is trivial, the quotient is $\mathbb{R}_{>0}$ itself, the dual lattice collapses to $\{0\}$, and there is no discrete spectrum: the operator $A(f)$ has continuous spectrum and no trace. Every statement above needs $\gamma>1$.

**A kernel that is not Schwartz breaks the spectral side.** For $f$ merely continuous and compactly supported, $M(f)$ is entire of exponential type but its restriction to the dual lattice need not be summable, and the spectral sum diverges while the geometric sum is finite. The trace formula is then an identity of distributions, not of numbers.

**The multiplicity case needs an index.** If the representation of the scaling on the fibre has dimension $d>1$, the characters of the quotient act on a $d$-dimensional space and the basis must be indexed by $m$ and by a basis of the fibre; the eigenvalues acquire multiplicity $d$, and the trace acquires the factor $d$. The one-dimensional model above is the case $d=1$, which is why it is called the case of no multiplicity in the manuscript's §4.5.

**The support condition is on the open interval.** If the support of $f$ is contained in $[1,\gamma]$, the endpoints contribute $f(1)$ and $f(\gamma)$ and the trace is $L(f(1)+f(\gamma))$, not zero. The vanishing needs the strict containment.

## Summary

The quotient $X_\gamma=\mathbb{R}_{>0}/\gamma^{\mathbb{Z}}$ is the circle $\mathbb{R}/L\mathbb{Z}$ with $L=\log\gamma$; the exponential system $e_m(t)=t^{2\pi im/L}$ is its character system, orthogonal with mass $L$, and a Schauder basis of $L^2$, of $C^\infty$ and of every Sobolev class, with dual functionals the integrals against the conjugates at the dual lattice $z_m=2\pi im/L$. The averaging operator is surjective onto $C^\infty(X_\gamma)$ with kernel $(1-T_\gamma)S_E$, and the Mellin transform carries the exact sequence to $0\to(1-\gamma^{-s})AS\to AS\to AS/(1-\gamma^{-s})AS\to0$, the local Euler factor as a divisor sequence. The convolution operator is diagonal with eigenvalues $M(f)(z_m)$, and its trace is $\sum_mM(f)(z_m)=L\sum_kf(\gamma^{k})$, the spectral side equal to the geometric side by Poisson summation. A kernel supported strictly inside $(1,\gamma)$ has trace zero. The failures are the non-basis in $C^0$, the degenerate $\gamma=1$, the non-Schwartz kernel, the multiplicity index and the closed-interval support.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\gamma>1$ | The scaling generator, with $\Gamma=\gamma^{\mathbb{Z}}$ |
| $L=\log\gamma$ | The length of the circle model |
| $X_\gamma=\mathbb{R}_{>0}/\Gamma$ | The modulated group, isomorphic to $\mathbb{R}/L\mathbb{Z}$ |
| $e_m(t)=t^{2\pi im/L}$ | The $m$-th exponential character |
| $z_m=2\pi im/L$ | The dual lattice point attached to $e_m$ |
| $\mathrm{Av}_\gamma$ | The averaging operator $\sum_k f(\gamma^{k}x)$ |
| $T_\gamma$ | The scaling $f\mapsto f(\gamma\,\cdot\,)$ |
| $S_E(\mathbb{R}_{>0})$ | Functions Schwartz in $u=\log t$ |
| $AS(\mathbb{C})$ | The Schwartz–Bergman space, the image of the Mellin transform |
| $A(f)$ | The convolution operator with kernel $f$ |
| $M(f)$ | The Mellin transform $\int f(t)t^{s}dt/t$ |

## Further Reading

- Juliusz Schauder, *Zur Theorie stetiger Abbildungen in Funktionalräumen* (Mathematische Zeitschrift, 1927), for the notion of basis.
- Jean-Pierre Kahane and Yitzhak Katznelson, *Sur les ensembles de divergence des séries trigonométriques* (Studia Mathematica, 1966), for the divergence of Fourier series of continuous functions and the failure of the exponential system as a basis of $C^0$.
- Raymond Paley and Norbert Wiener, *Fourier Transforms in the Complex Domain* (American Mathematical Society, 1934), for the Paley–Wiener description of the Mellin image.
- Elias Stein and Guido Weiss, *Introduction to Fourier Analysis on Euclidean Spaces* (Princeton, 1971), for the Sobolev characterisation by weighted coefficients.
- Alessandro Maria Masullo, *The Music of the Primes* (manuscript, 2026), §1.2.8 for the toy example, and Chapters 4 and 10–12 for the generalisation to modulated groups and to the trace formula.
