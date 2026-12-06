# __The Exponential Map from Algebra to Group (simplified)__

----> <a href="../articles_physics/the-exponential-map-from-algebra-to-group.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On a traceless $2\times2$ matrix the exponential has the closed form $\exp(\tilde X)=\cos\Rho+(\sin\Rho/\Rho)\tilde X$ with $\Rho^{2}=\operatorname{Sc}(\tilde X^{2})$, one formula that is a rotation when $\Rho$ is real and a boost when $\Rho$ is imaginary — and the exponential of the traceless algebra is *not* onto the unit-norm group: it misses exactly one conjugacy class, $-e_t$ plus a nonzero nilpotent, while the exponential of the full eight-dimensional algebra is onto all invertibles.

## The Load-Bearing Ideas

### 1. The closed form, and what the determinant gives for free

$$
\exp(\tilde X)=\sum_{n\ge0}\frac{\tilde X^{n}}{n!},\qquad \exp(\tilde X)=\cos\Rho+\frac{\sin\Rho}{\Rho}\tilde X,\qquad \Rho^{2}=\operatorname{Sc}(\tilde X^{2}),
$$

with $\Rho\to0$ read as the identity plus $\tilde X$. The closed form follows because Cayley–Hamilton reduces every power of a traceless $2\times2$ matrix to a multiple of the first. And the determinant of the exponential is the exponential of the trace, $\det\mathsf M_2(\exp\tilde X)=e^{2\operatorname{Sc}\tilde X}$, so for scalar-free $\tilde X$ it reads $\langle\exp\tilde X\rangle_{\natural}=1$: the exponential of the Lie algebra lands in the unit-norm group — one line that replaces every series computation of the norm, and the cleanest proof that $\exp\mathfrak{sl}\subset SL_2(\mathbb{C})$. The closed form is checked against the series on random traceless complex matrices to machine precision, and is exact in the special cases $\Rho=i\pi k$, where the coefficient $\sin\Rho/\Rho$ vanishes and the exponential is the scalar $(-1)^{k}e_t$.

### 2. One formula, two ranges

| range of $\Rho$ | generator | exponential | group element |
|---|---|---|---|
| $\Rho$ real | $\Rho\vec u_{\mathrm r}$, $\vec u_{\mathrm r}^{2}=-e_t$ | $\cos\Rho+\sin\Rho\,\vec u_{\mathrm r}$ | rotation by $2\Rho$ |
| $\Rho=i\vartheta$ | $i\vartheta\vec u_{\mathrm b}$, $\vec u_{\mathrm b}^{2}=-e_t$ | $\cosh\vartheta+\sinh\vartheta\,\vec u_{\mathrm b}$ | boost by $2\vartheta$ |
| $\Rho=0$ | nilpotent | $e_t+\tilde X$ | a wall element |

Real $\Rho$: $\tilde X=\Rho\,X_{\mathrm{uni}}$ with $X_{\mathrm{uni}}^{2}=-e_t$, so $\tilde X^{2}=-\Rho^{2}$ and the rotor $\cos\tfrac{\theta_{\mathrm{axr}}}{2}+\sin\tfrac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r}$ appears at $\Rho=\tfrac12\theta_{\mathrm{axr}}$. Imaginary $\Rho=i\vartheta$: $\tilde X=\vartheta\,X_{\mathrm{uni}}$ with $X_{\mathrm{uni}}^{2}=+e_t$, so $\tilde X^{2}=+\vartheta^{2}$ and $\cosh\tfrac{\theta_{\mathrm{rpd}}}{2}+\sinh\tfrac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b}$ at $\vartheta=\tfrac12\theta_{\mathrm{rpd}}$. The third row is the degenerate case: a nonzero scalar-free nilpotent is exactly the sort of element whose $\Rho$ vanishes, because $\langle\tilde X\rangle_{\natural}=0$. The factor $\tfrac12$ in the generators is what makes the argument of the cosine one half of the physical angle; the block keeps it so the rotor is a single exponential, and reports the physical angle as $2\Rho$ wherever a laboratory number is needed.

### 3. The three cases, and the one that matters

Every scalar-free $\tilde X$ is one of three kinds, decided by $\Rho^{2}$: $\Rho^{2}\neq0$ gives two distinct eigenvalues $\pm\Rho$, so $\tilde X$ is diagonalisable and the exponential is conjugate to $\operatorname{diag}(e^{\Rho},e^{-\Rho})$; $\Rho^{2}=0$ with $\tilde X\neq0$ gives a nilpotent and the exponential $e_t+\tilde X$, a unipotent element with a nonzero nilpotent part; $\Rho^{2}=0$ with $\tilde X=0$ gives the identity. Those are the only three cases, because a two-by-two traceless matrix either has two distinct eigenvalues or both zero — and the third case is the one the surjectivity question turns on.

### 4. The exponential is not onto, and the counterexample is exact

It is often said that the exponential of the traceless algebra is onto the unit-norm group. The claim is false. Take

$$
\tilde A=-e_t+\tilde N,\qquad \tilde N\neq0,\qquad \tilde N^{2}=0,
$$

the image of $\begin{pmatrix}-1&1\\0&-1\end{pmatrix}$, of unit norm since $\langle\tilde A\rangle_{\natural}=1$. Suppose $\exp(\tilde X)=\tilde A$ with $\operatorname{Sc}\tilde X=0$: if $\tilde X$ has distinct eigenvalues, so does its exponential — but $\tilde A$'s eigenvalues are equal, both $-1$, a contradiction; so $\tilde X$ has equal eigenvalues, both zero, hence $\tilde X^{2}=0$ and $\exp(\tilde X)=e_t+\tilde X$; but $\tilde A$ has trace $-2$ while $e_t+\tilde X$ has trace $2$, a contradiction. Both cases exhausted, $\tilde A$ is not an exponential, and the argument uses only the trace and the eigenvalues. The correct statement is

$$
\exp\bigl(\mathfrak{sl}(2,\mathbb{C})\bigr)=SL(2,\mathbb{C})\setminus\{-e_t+\tilde N:\tilde N^{2}=0,\ \tilde N\neq0\},
$$

the group minus a single conjugacy class; everything else is an exponential — distinct-eigenvalue elements by choosing the two logarithms of the eigenvalues with sum zero, $\pm e_t$ as exponentials of $0$ and of $\operatorname{diag}(i\pi,-i\pi)$, and $e_t+\tilde N$ as the exponential of the nilpotent.

The exclusion is not a disaster, for three reasons: every element is a product of two exponentials, since $\tilde A=(-e_t)(e_t-\tilde N)$ and both factors are exponentials, so the group is generated by the image and the block's uses are always "a coordinate patch", never "the unique logarithm"; the excluded class is a set of measure zero, a single conjugacy class, so a generic computation cannot meet it and a numerical logarithm will fail on it visibly, because the series is trying to converge to a matrix it cannot reach; and the classical statement is about the full algebra.

### 5. The full algebra's exponential is onto

$$
\exp:\mathbb{B}\longrightarrow\mathbb{B}^{\times}
$$

is onto, because of the classical theorem that every nonsingular complex matrix has a complex logarithm — a matrix over $\mathbb{C}$ is a logarithm's exponential if and only if it is nonsingular — and $\mathbb{B}\cong M_2(\mathbb{C})$ as algebras, with the exponential transported by the isomorphism. So the menu's "$\tilde Q=\exp(\tilde W)$ for a general non-null biquaternion" is true, and the correct reading is that $\tilde W$ ranges over the eight-dimensional algebra, not the six-dimensional Lie algebra: the two extra dimensions are the scalar part, and the scalar part is exactly what the excluded class needs — the trace of the logarithm is free, and the obstruction above was a trace obstruction.

| map | domain | image | statement |
|---|---|---|---|
| $\exp$ on $\mathbb{B}$ | real dimension $8$ | all of $\mathbb{B}^{\times}$ | onto |
| $\exp$ on $\mathfrak{sl}$ | real dimension $6$ | $G$ minus one class | not onto |
| $\exp$ on $\mathfrak{p}$ (boosts) | real dimension $3$ | the boosts | onto, injectively |
| $\exp$ on $\mathfrak{k}$ (rotations) | real dimension $3$ | $SU(2)$ | onto, $2\pi$-periodic |

### 6. Logarithms, branches, and the cut locus

A logarithm of $\tilde Q$ is any $\tilde W$ with $\exp(\tilde W)=\tilde Q$; two logarithms differ by an element of the period lattice, so the set is discrete and infinite and a branch is a choice of one in each component. The principal branch takes eigenvalues' imaginary parts $\lambda$ with $-\pi<\lambda\le\pi$, is holomorphic off the closed negative real axis in the eigenvalue plane, and is what a numerical library returns; on the unit-norm group it maps into the strip $\lvert\operatorname{Im}\Rho\rvert<\pi$, which is why a numerical logarithm of a boost of rapidity above $2\pi$ is not automatically the one a reader expects. The trace of the logarithm is fixed only modulo $2\pi i$, $\operatorname{tr}\log\mathsf M_2(\tilde Q)=\log\langle\tilde Q\rangle_{\natural}+2\pi ik$ — and that freedom is precisely what allows the full algebra's exponential to be onto while the scalar-free one is not: a logarithm with any trace can be shifted to trace zero only if the shift does not change the exponential, and the shift by $2\pi i\operatorname{diag}(1,0)$ changes it. Reconstruction check: for a rotation of $0.7$, a boost of rapidity $0.9$, their product, and a random element away from the excluded class, taking the principal logarithm and exponentiating returns the element to $10^{-15}$; the excluded class fails, as it must.

The cut locus: $d(\exp)_{\tilde X}=e^{\tilde X}(e^{\operatorname{ad}_{\tilde X}}-1)/\operatorname{ad}_{\tilde X}$ is singular exactly where $\operatorname{ad}_{\tilde X}$ has an eigenvalue in $2\pi i\mathbb{Z}\setminus\{0\}$; for scalar-free $\tilde X$ the eigenvalues of $\operatorname{ad}_{\tilde X}$ are $0,\pm2\Rho$, so the criterion is $2\Rho\in2\pi i\mathbb{Z}\setminus\{0\}$, that is $\Rho=i\pi k$, $k\in\mathbb{Z}\setminus\{0\}$. The singular set is a union of spheres: $\Rho=i\pi(2k+1)$ is the sphere of generators whose exponential is $-e_t$, every point of it mapping to the same element, so the chart collapses a two-sphere to a point; $\Rho=2\pi ik$ is the sphere whose exponential is $+e_t$; between them the chart is a local diffeomorphism. A rotation by $2\pi$ in the physical angle is $\Rho=\pi$, i.e. the first singular sphere.

### 7. Two coordinate systems with two different statuses

Exponential coordinates are the six real numbers, the real and imaginary parts of the three complex components of $\tilde X$; their range is the strip where the chart is injective, their image the group minus the excluded class and minus the identified spheres, and they are used for *paths* and for *small* elements. Cartan coordinates are

$$
\tilde U=\exp\Bigl(i\tfrac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b}\Bigr)\exp\Bigl(\tfrac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r}\Bigr),
$$

six numbers with $\theta_{\mathrm{rpd}}\ge0$ ($0$ the identity, $\infty$ the speed of light), $\vec u_{\mathrm b}\in S^{2}$ the boost axis, and $\theta_{\mathrm{axr}}\in[0,2\pi]$ ($2\pi$ returns $-e_t$), the pair $(\theta_{\mathrm{axr}},\vec u_{\mathrm r})$ covering $SU(2)$ once at $0\le\theta_{\mathrm{axr}}<2\pi$ except for the endpoint, positivity of the Hermitian factor being what makes the pair unique. Cartan coordinates are not exponential coordinates: the product of two exponentials is not the exponential of the sum, because $[\mathfrak k,\mathfrak p]\neq0$ — they are a *global* product decomposition, a different theorem from the local invertibility of the exponential.

## What the Article Does Not Claim

- The exponential of the traceless algebra is not onto the unit-norm group, and the excluded class $-e_t+\tilde N$ is a genuine exclusion, not an artefact of a branch.
- The image is not dense or generic: it is the group minus exactly one conjugacy class, of measure zero, and every element is nevertheless a product of two exponentials.
- Cartan coordinates are not exponential coordinates, and the product of two exponentials is not the exponential of the sum.
- A numerical logarithm above rapidity $2\pi$ need not be the expected one, because the principal branch confines $\lvert\operatorname{Im}\Rho\rvert<\pi$.

## Five-Sentence Summary

1. Cayley–Hamilton gives the closed form $\cos\Rho+(\sin\Rho/\Rho)\tilde X$ with $\Rho^{2}=\operatorname{Sc}(\tilde X^{2})$, and the determinant identity puts its image inside the unit-norm group.
2. Real $\Rho$ gives rotations and imaginary $\Rho$ gives boosts, one formula read on two ranges, the half-angle convention reporting twice $\Rho$ as the physical angle.
3. A scalar-free element is of three kinds — distinct eigenvalues, nilpotent, zero — and the nilpotent case is where surjectivity fails, at $-e_t$ plus a nonzero nilpotent, excluded by a trace argument.
4. Every group element is a product of two exponentials, and the full eight-dimensional exponential is onto all invertibles because every nonsingular complex matrix has a logarithm, the scalar part supplying the trace freedom.
5. The logarithm's branches and the cut locus, the spheres $\Rho=i\pi(2k+1)$ and $\Rho=2\pi ik$, explain why exponential coordinates are local while the Cartan product is global.

## One-Sentence Version

One closed form covers rotations and boosts, but it covers the group only up to a single excluded conjugacy class — the price of a six-dimensional domain, paid back by adding the two central directions and by the global Cartan product.

## What This Simplification Omits

- The derivation of the Cayley–Hamilton reduction, the parameter count, the Schur–Padé details, the full cut-locus geometry, and the Summary of Notation and Further Reading.

Kept: the series, the closed form, the limit, the determinant identity and its norm reading; the verification against the series and the exact $\Rho=i\pi k$ cases; both closed forms with their $\tilde X^{2}$ values and angle substitutions; the half-angle remark; the three-row range table; the three cases with the conjugacy and unipotent descriptions; the counterexample with both branches of the argument and both traces; the exact image statement; the three repairs including measure zero and the visible failure; the onto statement for $\mathbb{B}$ with the logarithm theorem and the trace reading; the four-map table; the logarithm definition, period lattice and principal branch with the $2\pi$ warning; the trace modulo $2\pi i$ and the shift argument; the reconstruction check with $10^{-15}$ and all four cases; the differential, the eigenvalue criterion and both singular spheres; the $2\pi$/$\,\Rho=\pi$ correspondence; both coordinate systems with all ranges and the non-equivalence.
