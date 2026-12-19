# __Harmonic Analysis on $\mathbb{C}^4$__

## Introduction

The additive group $\mathbb{C}^4$ is, as a real topological group, the group $\mathbb{R}^8$. Its characters, its Haar measure, its Fourier transform and its convolution are therefore the objects of Euclidean harmonic analysis in eight real dimensions. What the complex structure adds is a second reading: $\mathbb{C}^4$ is also a complex vector space, the multiplication by $i$ is an orthogonal transformation $J$, and the holomorphic exponentials form a complex four-parameter family.

The article treats the group and its characters, the Fourier transform and its properties, convolution, the Paley–Wiener theorem, the Radon transform, the spherical harmonics of $S^7$, and the Laplacian. The holomorphic analysis is *Analysis on $\mathbb{C}^4$*; the topology is *The Topology of $\mathbb{C}^4$*; the differential forms are *Differential Forms and Stokes' Theorem*; the general Euclidean theory is *Fourier Analysis on Euclidean Spaces*. The dimension-two analogue is *Harmonic Analysis on $\mathbb{C}^2$*.

**The harmonic analysis of $\mathbb{C}^4$ is the harmonic analysis of $\mathbb{R}^8$ with a complex bookkeeping.** The complex structure enters through the identification of the dual with $\mathbb{C}^4$ by the Hermitian pairing, through the holomorphic exponentials, and through the decomposition of the spherical harmonics under the unitary group. The holomorphic functions are characterized by the Cauchy–Riemann equations, which the Fourier transform turns into algebraic equations on the frequency side.

## The Additive Group and Its Characters

**$\mathbb{C}^4$ is $\mathbb{R}^8$ with addition; its Haar measure is Lebesgue measure, and its characters are the exponentials of the real-linear functionals.**

**Proposition (the group).** The additive group $\mathbb{C}^4$ is a locally compact abelian group isomorphic to $\mathbb{R}^8$ by
$$
Q=(Q_t,Q_x,Q_y,Q_z)\longmapsto(q_t,q'_t,q_x,q'_x,q_y,q'_y,q_z,q'_z),
\qquad Q_\mu=q_\mu+iq'_\mu.
$$
The Haar measure is Lebesgue measure $dQ=\prod_\mu dq_\mu\,dq'_\mu$, unique up to a positive constant.

**Definition.** A **character** of $\mathbb{C}^4$ is a continuous homomorphism $\chi:\mathbb{C}^4\to S^1$. Every character is of the form
$$
\chi_\zeta(Q)=e^{2\pi i\operatorname{Re}\langle Q,\zeta\rangle},\qquad \zeta\in\mathbb{C}^4,
$$
where $\langle Q,\zeta\rangle=\sum_\mu Q_\mu\overline{\zeta_\mu}$ is the Hermitian form.

*Proof.* A character of $\mathbb{R}^8$ is $x\mapsto e^{2\pi i x\cdot u}$ for a unique $u\in\mathbb{R}^8$; under the identification, $x\cdot u=\operatorname{Re}\langle Q,\zeta\rangle$ for a unique $\zeta\in\mathbb{C}^4$, because the map $\zeta\mapsto\operatorname{Re}\langle\cdot,\zeta\rangle$ is an isomorphism of real vector spaces.

**Proposition (the dual group).** The map $\zeta\mapsto\chi_\zeta$ is an isomorphism of topological groups from $\mathbb{C}^4$ onto the dual group $\widehat{\mathbb{C}^4}$, and
$$
(Q,\zeta)\longmapsto e^{2\pi i\operatorname{Re}\langle Q,\zeta\rangle}
$$
is a Pontryagin duality pairing.

*Proof.* The characters form a group under pointwise multiplication with $\chi_\zeta\chi_\eta=\chi_{\zeta+\eta}$; the map is continuous, bijective and open by the identification with $\mathbb{R}^8$.

**Remark (the two pairings).** The Hermitian pairing is complex-linear in $Q$ and conjugate-linear in $\zeta$; the **bilinear pairing** $Q\cdot\zeta=\sum_\mu Q_\mu\zeta_\mu$ is complex-linear in both. **The characters are the exponentials of the real part of either pairing**, since $\operatorname{Re}\langle Q,\zeta\rangle=\operatorname{Re}(Q\cdot\bar\zeta)$. The holomorphic exponentials of the next section use the bilinear pairing and are not unitary.

## The Fourier Transform

**The Fourier transform on $\mathbb{C}^4$ is the Fourier transform on $\mathbb{R}^8$ written in complex coordinates; it is an isometry of $L^2$ and inverts by the same transform with the opposite sign.**

**Definition.** For $f\in L^1(\mathbb{C}^4)$, the **Fourier transform** is
$$
\widehat f(\zeta)=\int_{\mathbb{C}^4}f(Q)\,e^{-2\pi i\operatorname{Re}\langle Q,\zeta\rangle}\,dQ,\qquad \zeta\in\mathbb{C}^4.
$$

**Theorem (inversion and Plancherel).** The Fourier transform extends to a unitary operator
$$
\widehat{\phantom f}:L^2(\mathbb{C}^4)\longrightarrow L^2(\mathbb{C}^4)
$$
and, for $f$ in the Schwartz class,
$$
f(Q)=\int_{\mathbb{C}^4}\widehat f(\zeta)\,e^{2\pi i\operatorname{Re}\langle Q,\zeta\rangle}\,d\zeta,
\qquad
\lVert f\rVert_{L^2}=\lVert\widehat f\rVert_{L^2}.
$$

*Proof.* Apply the Euclidean Fourier inversion and Plancherel theorems on $\mathbb{R}^8$ through the linear isometry of the first section.

**Proposition (the standard properties).** For $f,g\in\mathcal{S}(\mathbb{C}^4)$:
1. $\widehat{\partial f/\partial q_\mu}=2\pi i\,\xi_\mu\widehat f$ and $\widehat{\partial f/\partial q'_\mu}=2\pi i\,\xi'_\mu\widehat f$, where $\zeta_\mu=\xi_\mu+i\xi'_\mu$;
2. $\widehat{f*g}=\widehat f\,\widehat g$ for the convolution $(f*g)(Q)=\int f(Q-R)g(R)\,dR$;
3. $f(Q)\mapsto f(-Q)$ transforms to $\widehat f(-\zeta)$;
4. the Hermitian pairing is self-dual: the map $Q\mapsto\langle Q,\zeta\rangle$ is the pairing used in the characters.

*Proof.* Integrate by parts for the derivatives, apply Fubini for the convolution, and change variables for the reflection. The Euclidean eight-dimensional statements are exactly these.

**Remark (the complex structure on the dual).** The dual $\mathbb{R}^8$ is identified with $\mathbb{C}^4$ by the Hermitian pairing; under this identification the matrix of $J$ on the dual is the transpose, hence also an orthogonal complex structure. **The complex structure on the frequency space is not an extra structure; it is the transpose of the complex structure on the space.** The holomorphic functions on the frequency side are the Fourier images of the solutions of Cauchy–Riemann equations in the space variables, times the appropriate exponential weight.

## Holomorphic Exponentials and Pluriharmonic Functions

**The holomorphic exponentials $Q\mapsto e^{2\pi i Q\cdot\zeta}$ are entire functions of four variables; the holomorphic functions are exactly the functions whose Fourier transform is supported in a half-space in the appropriate sense.**

**Definition.** For $\zeta\in\mathbb{C}^4$, the **holomorphic exponential** is
$$
e_\zeta(Q)=e^{2\pi i\sum_\mu Q_\mu\zeta_\mu}=e^{2\pi i Q\cdot\zeta}.
$$

**Proposition (the algebra).** Every holomorphic exponential is entire, and $e_\zeta\cdot e_\eta=e_{\zeta+\eta}$. The linear span of the holomorphic exponentials is dense in the space of holomorphic functions on $\mathbb{C}^4$ for the topology of uniform convergence on compact sets.

*Proof.* The exponential of an entire linear function is entire; the product law is the exponential law. The functions $e^{a\cdot Q}$ with $a\in\mathbb{C}^4$ span all polynomials by differentiating in $a$ at $a=0$, and the polynomials are dense in the holomorphic functions on compact sets by the Taylor expansion and Runge approximation on polydiscs.

**Proposition (pluriharmonic functions).** A smooth function $u$ on an open set $U\subset\mathbb{C}^4$ is **pluriharmonic** when its restriction to every complex line is harmonic, equivalently when $\partial\bar\partial u=0$ on $U$, that is, $\partial^2 u/\partial Q_\mu\partial\bar Q_\nu=0$ for all $\mu,\nu$; locally such a function is the real part of a holomorphic function. The pluriharmonic functions form a proper subspace of the harmonic functions: every pluriharmonic function is harmonic, but $u(Q)=q_t q_x$ is harmonic and not pluriharmonic.

*Proof.* On a complex line the condition is the vanishing of the mixed derivatives along the line; by the local $\bar\partial$-Poincaré lemma, $\partial\bar\partial u=0$ implies locally $u=\operatorname{Re}f$ with $f$ holomorphic. The Laplacian is $4\sum_\mu\partial^2/\partial Q_\mu\partial\bar Q_\mu$, so a pluriharmonic function is harmonic. For $u(q)=q_t q_x$, all pure real second derivatives vanish, so $\Delta u=0$, while $\partial^2 u/\partial Q_t\partial\bar Q_x=1/4\neq0$, so $u$ is not pluriharmonic.

**Remark (the weight and the Paley–Wiener theorem).** A holomorphic function $f$ on $\mathbb{C}^4$ of exponential type has a Fourier transform supported in a subset of the frequency space; the **Paley–Wiener theorem** for $\mathbb{C}^4$ states that $f$ is the Fourier–Laplace transform of a distribution supported in a ball of radius $R$ exactly when $f$ is entire of exponential type at most $2\pi R$ and belongs to the appropriate weighted $L^2$ space. **The holomorphic side is the Fourier side with a complex weight; the real and imaginary parts of the frequency are the arguments of the exponential.**

## The Radon Transform and the Sphere

**The Radon transform integrates a function over real hyperplanes in $\mathbb{R}^8$; the spherical harmonics of $S^7$ decompose the action of the orthogonal group, and under $\mathrm{U}(4)$ the decomposition is by bidegree.**

**Definition.** For $f\in\mathcal{S}(\mathbb{C}^4)$, the **Radon transform** is
$$
\mathcal{R}f(\xi,s)=\int_{\operatorname{Re}\langle Q,\xi\rangle=s}f(Q)\,d\sigma(Q),
$$
where $\xi\in\mathbb{C}^4\setminus\{0\}$ and $d\sigma$ is the Euclidean area measure on the real hyperplane $\operatorname{Re}\langle Q,\xi\rangle=s$.

**Theorem (the inversion formula).** The Radon transform is injective on the Schwartz class and invertible; in dimension $8$, an even dimension, the inversion formula is the Euclidean Radon inversion formula, which involves the Hilbert transform of the derivative $\partial_s\mathcal{R}f$ in the translation variable together with the integral over the unit sphere $S^7$.

*Proof.* This is the Radon inversion theorem in $\mathbb{R}^8$; the hyperplanes $\operatorname{Re}\langle Q,\omega\rangle=s$ with $\omega\in S^7$ are the real hyperplanes indexed by the unit normal. The inversion formula and its normalisation are the standard ones for dimension $8$; see *Fourier Analysis on Euclidean Spaces*.

**Proposition (spherical harmonics on $S^7$).** The restrictions of harmonic homogeneous polynomials of degree $k$ in eight real variables to $S^7$ span the eigenspace of the spherical Laplacian with eigenvalue $k(k+6)$; the dimension is
$$
\dim\mathcal{H}_k(S^7)=\binom{k+7}{7}-\binom{k+5}{7}.
$$
Under $\mathrm{U}(4)$, the space $\mathcal{H}_k$ decomposes by bidegree $(p,q)$ with $p+q=k$: the polynomials of bidegree $(p,q)$ lie in $\operatorname{Sym}^{p}\mathbb{C}^4\otimes\operatorname{Sym}^{q}\overline{\mathbb{C}^4}$, and the harmonic condition is the kernel of the contraction by the Hermitian metric.

*Proof.* The harmonic homogeneous polynomials of degree $k$ in $n$ variables have dimension $\binom{k+n-1}{n-1}-\binom{k+n-3}{n-1}$; put $n=8$. Under $\mathrm{U}(4)$ the polynomial ring decomposes into bidegrees $(p,q)$ and the harmonic subspace is the kernel of the Laplacian, which is $\mathrm{U}(4)$-equivariant. The eigenvalues of the spherical Laplacian on $S^{n-1}$ are $k(k+n-2)=k(k+6)$.

**Remark (the complex and real readings).** The sphere $S^7$ is the unit sphere of $\mathbb{C}^4$; its spherical harmonics are the same as those of $\mathbb{R}^8$, but the $\mathrm{U}(4)$-decomposition into bidegrees is an extra structure. **The holomorphic polynomials of degree $p$ restricted to $S^7$ are not harmonic unless multiplied by the appropriate power of $\lvert Q\rvert$; the harmonic projection is the traceless part.**

## The Laplacian

**The Euclidean Laplacian on $\mathbb{C}^4\cong\mathbb{R}^8$ is the sum of eight second derivatives; in complex coordinates it is four times $\sum_\mu\partial^2/\partial Q_\mu\partial\bar Q_\mu$, and it is invariant under $\mathrm{U}(4)$.**

**Definition.** The **Laplacian** is
$$
\Delta=\sum_\mu\left(\frac{\partial^2}{\partial q_\mu^2}+\frac{\partial^2}{\partial {q'_\mu}^2}\right)
=4\sum_\mu\frac{\partial^2}{\partial Q_\mu\,\partial\bar Q_\mu}.
$$

**Proposition (the fundamental solution).** In real dimension $8$, the fundamental solution of $-\Delta$ is
$$
\Phi(Q)=\frac{1}{(8-2)\omega_7}\frac{1}{\lVert Q\rVert^{6}}=\frac{1}{6\,\omega_7\,\lVert Q\rVert^6}=\frac{1}{2\pi^4\lVert Q\rVert^6},
$$
where $\omega_7=\lvert S^7\rvert=\pi^4/3$ is the area of the unit seven-sphere; thus $-\Delta\Phi=\delta_0$.

*Proof.* The fundamental solution of $-\Delta$ in $\mathbb{R}^n$ is $1/((n-2)\omega_{n-1})\lvert x\rvert^{2-n}$ for $n\ge3$; put $n=8$. The area of $S^7$ is $2\pi^{4}/\Gamma(4)=\pi^4/3$, and $(8-2)\omega_7=6\cdot\pi^4/3=2\pi^4$.

**Proposition (the invariance).** The Laplacian commutes with translations and with the unitary group $\mathrm{U}(4)$; its symbol is $-4\pi^2\lVert\zeta\rVert^2$.

*Proof.* The Euclidean Laplacian is invariant under the orthogonal group; $\mathrm{U}(4)\subset\mathrm{O}(8)$ preserves the Hermitian form and hence the Euclidean metric. Under the Fourier transform, each derivative becomes multiplication by $2\pi i\xi$, giving the symbol.

**Remark (the Green function and the ball).** The Dirichlet problem for the Laplacian on a ball in $\mathbb{C}^4$ is the Euclidean Dirichlet problem in $\mathbb{R}^8$; the Poisson kernel is the eight-dimensional Poisson kernel of the ball. **The complex structure does not change the real Laplacian; the Green function and the Poisson kernel are the Euclidean ones.**

## Summary

- $\mathbb{C}^4\cong\mathbb{R}^8$ as a locally compact abelian group; its characters are $\chi_\zeta(Q)=e^{2\pi i\operatorname{Re}\langle Q,\zeta\rangle}$, and the dual group is $\mathbb{C}^4$.
- The Fourier transform is the eight-dimensional Euclidean transform; it is unitary on $L^2$, exchanges derivatives with multiplication, and turns convolution into product.
- The holomorphic exponentials are $e^{2\pi i Q\cdot\zeta}$; the holomorphic functions are the Fourier–Laplace transforms with complex frequencies, and the Paley–Wiener theorem describes entire functions of exponential type.
- The Radon transform integrates over real hyperplanes in $\mathbb{R}^8$ and inverts by the eight-dimensional Radon formula; the spherical harmonics on $S^7$ have eigenvalues $k(k+6)$ and $\mathrm{U}(4)$-decomposition by bidegree.
- The Laplacian is $\Delta=4\sum_\mu\partial^2/\partial Q_\mu\partial\bar Q_\mu$; its fundamental solution in dimension $8$ is proportional to $\lVert Q\rVert^{-6}$, and the real Dirichlet theory applies unchanged.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\chi_\zeta$ | character $e^{2\pi i\operatorname{Re}\langle Q,\zeta\rangle}$ |
| $\widehat f$ | Fourier transform on $\mathbb{C}^4\cong\mathbb{R}^8$ |
| $e_\zeta(Q)=e^{2\pi i Q\cdot\zeta}$ | holomorphic exponential |
| $\mathcal{H}_k(S^7)$ | spherical harmonics of degree $k$ |
| $\Delta=4\sum\partial^2/\partial Q_\mu\partial\bar Q_\mu$ | the Laplacian |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [Analysis on $\mathbb{C}^4$](analysis-on-c4.html), for holomorphic functions.
- [The Topology of $\mathbb{C}^4$](the-topology-of-c4.html), for the sphere $S^7$.
- [Fourier Analysis on Euclidean Spaces](fourier-analysis-on-euclidean-spaces.html), for the general Euclidean theory.
- [Differential Forms and Stokes' Theorem](differential-forms-and-stokes-theorem.html), for the calculus of forms.
- [Harmonic Analysis on $\mathbb{C}^2$](harmonic-analysis-on-c2.html), for the dimension-two analogue.
