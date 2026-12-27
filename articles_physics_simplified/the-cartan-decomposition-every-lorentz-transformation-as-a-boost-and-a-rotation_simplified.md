# __The Cartan Decomposition: Every Lorentz Transformation as a Boost and a Rotation (simplified)__

----> <a href="../articles_physics/the-cartan-decomposition-every-lorentz-transformation-as-a-boost-and-a-rotation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every unit-norm biquaternion is uniquely a positive Hermitian factor times a unit real quaternion, $\tilde U_{\mathrm{lor}}=\tilde U_\Psi\tilde u_{\mathrm r}$ — which is exactly the left polar decomposition $\mathsf M_2(\tilde U)=PU$ — and the word is a diffeomorphism $G\cong\mathbb{R}^{3}\times SU(2)$ but not a group isomorphism, which is why the boost set is not a subgroup.

## The Load-Bearing Ideas

### 1. The product form and what each factor is

$$
\boxed{\ \tilde U_{\mathrm{lor}}=\tilde U_\Psi\,\tilde u_{\mathrm r}\ },\qquad \tilde U_\Psi=\exp\Bigl(i\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\Bigr),\qquad \tilde u_{\mathrm r}=\exp\Bigl(\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\Bigr).
$$

The boost factor lies in $\mathbb{B}_\Psi\cap G$, is Hermitian ($\tilde U_\Psi^{*}=\tilde U_\Psi$), of unit norm, with positive-definite image, and has parameters $\theta_{\mathrm{rap}}\ge0$ and $\vec u_{\mathrm b}\in S^{2}$. The rotation factor is a unit real quaternion in $SU(2)\subset\mathbb{B}_H$, $*$-unitary with real coefficients, with $\theta_{\mathrm{rot}}\in[0,2\pi]$ and $\vec u_{\mathrm r}\in S^{2}$. The two are not interchangeable and not symmetric in their roles: the boost factor is the unique positive Hermitian square root of something, and the rotation factor is a leftover. The boost is on the left because that is the left polar decomposition of the matrix, $\mathsf M_2(\tilde U)=\mathsf M_2(\tilde U_\Psi)\mathsf M_2(\tilde u_{\mathrm r})$; the other word exists too, with different factors.

### 2. The matrix theorem, and why positivity carries the uniqueness

Every invertible complex matrix has a unique decomposition $A=PU$ with $P=P^{*}>0$ and $U^{*}U=I$; equivalently $P=(AA^{*})^{1/2}$ and $U=P^{-1}A$. Without positivity the decomposition fails to be unique in the worst way — $A=(PQ)(Q^{*}U)$ for any unitary $Q$ keeping $PQ$ Hermitian — and positivity cuts the family to one point, which is also what makes $A\mapsto P$ continuous and the word a coordinate system rather than a correspondence. The dictionary is mechanical: $P$ positive Hermitian $\leftrightarrow$ $\tilde U_\Psi$ Hermitian, unit norm, positive, with $\tilde U_\Psi=(\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{*})^{1/2}$; $U$ unitary $\leftrightarrow$ $\tilde u_{\mathrm r}$, with $\tilde u_{\mathrm r}=\tilde U_\Psi^{-1}\tilde U_{\mathrm{lor}}$. The determinants work out inside the group: for $A\in SL_2(\mathbb{C})$, $\det P=\lvert\det A\rvert=1$ and $\det U=\det A/\det P=1$, so both factors are in $SL_2$ and not merely in $GL_2$.

### 3. Existence, by the square root; and the SVD showing the order is forced

Take $A=\mathsf M_2(\tilde U_{\mathrm{lor}})$; then $AA^{*}$ is positive definite Hermitian with a unique positive square root $P$, and $U=P^{-1}A$ satisfies $U^{*}U=A^{*}P^{-1}P^{-1}A=I$ because $P$ commutes with $AA^{*}$, being a function of it. The factors are in the group: $\det P=1$ makes $\mathsf M_2^{-1}(P)$ a unit-norm Hermitian positive element, hence a boost; $\det U=1$ with $U$ unitary makes $\mathsf M_2^{-1}(U)$ a unit-norm $*$-unitary real-coefficient element, hence a rotation — so the word decomposes the group and not a larger set. The boost reading is unique: a Hermitian unit-norm element with positive-definite image is $\exp(i\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b})$ for unique $\theta_{\mathrm{rap}}\ge0$ and $\vec u_{\mathrm b}$, the parameters read off the real scalar part $\cosh\tfrac{\theta_{\mathrm{rap}}}{2}\ge1$ and the imaginary vector part $i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$, the direction undefined only at $\theta_{\mathrm{rap}}=0$. The SVD route makes the order forced: writing $A=U\Sigma V^{\dagger}$, the Hermitian positive part is $H=U\Sigma U^{\dagger}$ and the unitary part $K=UV^{\dagger}$ with $\det K=\det A/\lvert\det A\rvert$ — the phase of the determinant, and nothing else, sits in $K$ — so the central factor must be removed first; with $\det A=-1$, $\lvert\det K-1\rvert=2$ and the split is not the word but the word times a central sign. Checked on random matrices: with $\det A=1$ the reconstruction error is $4\times10^{-16}$ and $\det K=1.000000$; with $\det A=-1$ the error is $1.3\times10^{-15}$, $\det K=-1.000000$ and $\lvert\det K-1\rvert=2.000000$. The construction is also verified on random unit-norm biquaternions to $10^{-15}$, with the Hermitian factor Hermitian, positive and of unit determinant, the unitary factor real and of unit norm, and both determinants $1$; the right polar decomposition gives different factors, which is the check that the two words are genuinely different.

### 4. Uniqueness, and positivity as the choice of a sheet

Suppose $\tilde U_\Psi\tilde u_{\mathrm r}=\tilde U_\Psi'\tilde u_{\mathrm r}'$; then $(\tilde U_\Psi')^{-1}\tilde U_\Psi=(\tilde u_{\mathrm r}')^{-1}\tilde u_{\mathrm r}$, the left side Hermitian and the right side unitary. An element both Hermitian and unitary satisfies $\tilde X=\tilde X^{*}=\tilde X^{-1}$, so $\tilde X^{2}=e_t$; the only such element with positive-definite image is $e_t$, since $-e_t$ has negative-definite image and the other solutions $\pm i\vec u$ have indefinite image with eigenvalues $\pm1$. Hence the two words coincide. Positivity is used in exactly one place: to exclude $\tilde X=-e_t$; without it there are *two* words, $\tilde U_\Psi\tilde u_{\mathrm r}=(-\tilde U_\Psi)(-\tilde u_{\mathrm r})$ — the two-to-one cover showing itself in the coordinates. Positivity is therefore not a technical convenience: it is the choice of a sheet. Uniqueness of the word does not mean the six parameters are unique as functions on the group: the rotation factor's parameters are ambiguous at $\theta_{\mathrm{rot}}=2\pi$ (axis undefined) and at $\theta_{\mathrm{rot}}=\pi$ (axis defined only up to sign).

### 5. The dimension count, done twice

| bookkeeping | coordinates | constraints | dimension |
|---|---|---|---|
| algebra | $8$ | $2$ (the norm) | $6$ |
| word | $4+4$ | $1+1$ | $6$ |
| parameters | $1+2+1+2$ | $0$ | $6$ |

From the algebra: the complex dimension of $\mathfrak{sl}_2$ times $2$ is $3\cdot2=6$, the boost directions being the three-dimensional $\mathfrak p$ and the rotation directions the three-dimensional $\mathfrak k$. From the word: the pair ranges over a three-dimensional manifold times a three-dimensional manifold and the product map is a bijection, so $G$ is in bijection with $\mathbb{R}^{3}\times SU(2)$ and, being a diffeomorphism, a diffeomorphism of manifolds. From the coordinates: eight real coordinates with the unit-norm condition one complex equation, that is two real equations; the word reproduces the arithmetic as a hyperboloid constraint on $(\cosh\tfrac{\theta_{\mathrm{rap}}}{2},\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b})$ plus a sphere constraint on a four-component unit quaternion.

The word is a bijection of sets and a diffeomorphism of manifolds, but not an isomorphism of groups: the boost set is not a subgroup, and the product of two words is not the word of the product with the factors multiplied separately. The failure is measured by the commutator of a boost and a rotation, the bracket $[\mathfrak k,\mathfrak p]\subset\mathfrak p$; a reader who assumes $G=P\times K$ as groups will predict that the product of two boosts is a boost, and will be wrong. Since $G\cong\mathbb{R}^{3}\times SU(2)$ is a diffeomorphism, $G$ is connected, simply connected, and homotopy equivalent to $S^{3}$ — the word is the proof, $\mathbb{R}^{3}$ being contractible and $SU(2)\cong S^{3}$.

### 6. The exceptional cases

The identity has $\theta_{\mathrm{rap}}=\theta_{\mathrm{rot}}=0$ with both directions undefined: the map from parameters to elements is not injective on a neighbourhood of the origin of the direction spheres — the usual defect of a spherical parametrisation, repaired by the vector parameters $\theta_{\mathrm{rap}}\vec u_{\mathrm b}$ and $\theta_{\mathrm{rot}}\vec u_{\mathrm r}$, which are single-valued.

The central elements: $\pm e_t$ both have $\theta_{\mathrm{rap}}=0$ and $\theta_{\mathrm{rot}}\in\{0,2\pi\}$, $-e_t$ being the rotation by $2\pi$ whose axis is arbitrary; the word is still unique — the boost factor is $e_t$ in both cases — but the rotation factor's axis is not. The angle's range is closed at $2\pi$ for this reason: an element whose polar rotation is $-e_t$ has its word only there, so a half-open interval closed below and open above at $2\pi$ would cut those elements out of the image. Verified: on one hundred random unit elements the word reproduces the element with $\theta_{\mathrm{rot}}<2\pi$, while one hundred elements whose polar rotation is $-e_t$ all have $\theta_{\mathrm{rot}}=2\pi$.

The wall elements: a group element is never null, since its norm is $1$; what can be null is the *generator* — a scalar-free $\tilde X$ with $\langle\tilde X\rangle_{\natural}=0$ is nilpotent and its exponential is unipotent $e_t+\tilde X$ — and the word handles such an element without degenerating, its scalar part only $\cosh\tfrac{\theta_{\mathrm{rap}}}{2}$; the null generator is the exceptional case of the exponential chart, not of the word.

The rotation at $\pi$: at $\theta_{\mathrm{rot}}=\pi$ the rotation factor is $\vec u_{\mathrm r}$ itself, since $\cos\tfrac{\pi}{2}=0$ and $\sin\tfrac{\pi}{2}=1$. In $SO(3)$ a half-turn's axis is a line and not a ray, so $\pm\vec u_{\mathrm r}$ describe the same rotation; in the group they describe the two different rotors $\pm\vec u_{\mathrm r}$, because a rotor is a unit quaternion and not a rotation. The half-turn is therefore the place where the word's parameters are injective and the projection to $SO(3)$ is not.

### 7. The two exceptional cases of the cover

The sign: the map is two-to-one with kernel $\{\pm e_t\}$, and in the word the sign appears as the simultaneous flip of both factors, excluded by positivity — so the word fixes a sheet, and a continuous path returning to its starting point may return to the other sheet, a rotation by $2\pi$ in the rotation factor doing exactly that. The half-turn: in $SO(3)$ a rotation by $\pi$ about $\vec u$ is a rotation by $\pi$ about $-\vec u$; in $G$ the rotors are $\vec u$ and $-\vec u$, differing by the sign of the sheet — one rotation, two rotors, and the sign of the axis *is* the sheet; everywhere else the two preimages of a rotation are not related by a sign of the axis.

## What the Article Does Not Claim

- The word is not a direct product of groups, and the product of two boosts is not a boost.
- Uniqueness does not make the six parameters globally unique: the rotation angle has ambiguous endpoints, and the axis is undefined at $2\pi$ and defined only up to sign at $\pi$.
- A group element is never null; only generators can be, and that is a defect of the exponential chart, not of the word.
- It does not claim the right polar word gives the same factors — it gives different ones.

## Five-Sentence Summary

1. Every unit-norm biquaternion factors uniquely as a positive Hermitian boost factor times a unit real quaternion rotation factor, which is the left polar decomposition of its $2\times2$ image.
2. Existence is the positive square root $P=(AA^{*})^{1/2}$ with $U=P^{-1}A$, and both factors stay in the group because their determinants are $1$.
3. Uniqueness turns on positivity, which excludes the element $-e_t$; without it there are two words differing by the sign of both factors, so positivity is the choice of a sheet.
4. The word is a diffeomorphism $G\cong\mathbb{R}^{3}\times SU(2)$, giving three-plus-three or eight-minus-two or four-plus-four-minus-one-and-one, but not a group isomorphism, since the boosts do not close.
5. The exceptional cases are the identity, where directions are undefined, $\pm e_t$ with the angle closed at $2\pi$, the null generator (not an N-null element), and the half-turn, where the sign of the axis is the sheet.

## One-Sentence Version

Every Lorentz rotor is uniquely a positive Hermitian boost times a unit real rotation, the left polar decomposition read inside the group, a global coordinate system and a proof that the group is $\mathbb{R}^{3}\times S^{3}$ — but not a product of groups.

## What This Simplification Omits

- The full SVD derivation, the positivity continuity discussion, the verification runs on random matrices and rotors, the forward references on collinear axes and boost composition, and the Summary of Notation and Further Reading.

Kept: the product form with both exponential parametrisations; both factors' sectors, conditions and parameter ranges; the order-of-factors reason; the polar theorem with both formulas; the non-uniqueness without positivity; the dictionary; the determinant computation; the existence construction with the commuting step; the factor-membership statements; the boost parametrisation with both parts; the SVD route with the determinant phase and the $\det A=-1$ failure; all three numerical checks with $4\times10^{-16}$, $1.3\times10^{-15}$, $10^{-15}$ and the right-polar contrast; the uniqueness argument with the three excluded solutions and the single use of positivity; the two-word sign flip; the parameter-ambiguity caveat; the three-row bookkeeping table; both counts; the not-a-direct-product statement with the commutator and the wrong prediction; the diffeomorphism and homotopy consequences; all four exceptional cases with the exclusion of the endpoint $2\pi$ and both hundred-element verifications; and the two cover cases with the half-turn reading.
