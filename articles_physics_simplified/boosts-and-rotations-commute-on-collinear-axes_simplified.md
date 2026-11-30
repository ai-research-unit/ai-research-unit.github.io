# __Boosts and Rotations Commute on Collinear Axes: The Normal Transformations (simplified)__

----> <a href="../articles_physics/boosts-and-rotations-commute-on-collinear-axes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A boost and a rotation commute exactly when their axes are collinear, or when one factor is the identity, and the criterion is the one-line commutator $[\tilde U_\Psi,\tilde u_{\mathrm r}]=2i\sinh\tfrac{\theta_{\mathrm{rpd}}}{2}\sin\tfrac{\theta_{\mathrm{axr}}}{2}(\vec u_{\mathrm b}\times\vec u_{\mathrm r})$; the elements that can be written as such a product are exactly the normal elements, which are the unitarily diagonalisable ones, form a four-dimensional submanifold rather than a subgroup, and have both physically named numbers in their spectrum.

## The Load-Bearing Ideas

### 1. The commutator, and the three ways it vanishes

$$
\tilde U_\Psi=\cosh\tfrac{\theta_{\mathrm{rpd}}}{2}+i\sinh\tfrac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b},\qquad \tilde u_{\mathrm r}=\cos\tfrac{\theta_{\mathrm{axr}}}{2}+\sin\tfrac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r},
$$

with $\vec u_{\mathrm b},\vec u_{\mathrm r}$ real unit vectors, $\vec u^{2}=-e_t$ for each. Writing $a=\tfrac12\theta_{\mathrm{rpd}}$ and $b=\tfrac12\theta_{\mathrm{axr}}$, the two products differ only in the last term, $\vec u_{\mathrm b}\vec u_{\mathrm r}$ against $\vec u_{\mathrm r}\vec u_{\mathrm b}$, and for two real pure quaternions $\vec u_{\mathrm b}\vec u_{\mathrm r}-\vec u_{\mathrm r}\vec u_{\mathrm b}=2\vec u_{\mathrm b}\times\vec u_{\mathrm r}$, so

$$
\boxed{\ [\tilde U_\Psi,\tilde u_{\mathrm r}]=2i\sinh a\,\sin b\,(\vec u_{\mathrm b}\times\vec u_{\mathrm r})\ }
$$

That is the whole proof, and it is checked numerically to machine precision on random axes and random angles. The product vanishes in exactly three ways:

| condition | meaning | which family |
|---|---|---|
| $\vec u_{\mathrm b}\times\vec u_{\mathrm r}=0$ | the axes are parallel or antiparallel | the interesting case |
| $\sinh a=0$, i.e. $a=0$ | the boost is the identity | degenerate |
| $\sin b=0$, i.e. $\theta_{\mathrm{axr}}\in2\pi\mathbb{Z}$ | the rotation is $\pm e_t$ | degenerate |

So "the axes commute" is that the first row holds, and the other two rows are the cases in which one factor is central. A vector product vanishes for parallel as well as antiparallel axes, so the condition is that the two axes lie on a common *line*, not that they point the same way; the parallel-versus-antiparallel distinction does not affect commutation — it affects the sign of the second factor's parameters.

### 2. Why collinearity is the structural reason

If $\vec u_{\mathrm r}=\pm\vec u_{\mathrm b}=\pm\vec u$, both factors are polynomials in $\vec u$ and $i\vec u$, hence both lie in $\operatorname{span}_{\mathbb{C}}\{e_t,\vec u\}$ — a two-dimensional commutative algebra — and two elements of a commutative algebra commute, which is the structural reason the criterion has the form it has. The product is then

$$
\tilde U_\Psi\tilde u_{\mathrm r}=\bigl(\cosh a\cos b-i\sinh a\sin b\bigr)e_t+\bigl(\cosh a\sin b+i\sinh a\cos b\bigr)\vec u,
$$

since $\vec u^{2}=-e_t$; the scalar part is complex, its imaginary part being the cross term, and the vector part mixes a real and an imaginary coefficient. The modulus is $1$, so the two eigenvalues are reciprocals whatever the angles, and the element is determined by the two angles and the common axis — three parameters, not four. The antiparallel case is the parallel one with the rotation angle measured from the opposite axis: $\vec u_{\mathrm r}=-\vec u_{\mathrm b}$ gives $\cos b-\sin b\,\vec u_{\mathrm b}$, the rotation about $-\vec u_{\mathrm b}$ by the same angle, so the two families coincide as sets and reversing the axis with negating the angle is a relabelling. The literature's statement is "the axes are parallel", and it is wrong: the correct statement is "collinear", and a reader who takes the former literally will wrongly exclude the boost along $+\vec e_z$ with the rotation about $-\vec e_z$.

### 3. Normal elements are exactly the ones with commuting factors

A complex matrix is unitarily diagonalisable if and only if it is normal, $\tilde U\tilde U^{*}=\tilde U^{*}\tilde U$, and in the word that condition is exactly the commutation condition: $\tilde U_\Psi\tilde u_{\mathrm r}$ is normal if and only if $[\tilde U_\Psi,\tilde u_{\mathrm r}]=0$. One direction is immediate: a product of two commuting elements that are individually normal is normal. The other uses the spectral theorem — the product gets an orthonormal eigenbasis, and the two factors are polynomials in the product, hence diagonal in the same basis, hence commuting — and the converse needs the extra fact that the factors are functions of the product, which they are: the boost factor is the positive Hermitian square root of $\tilde U\tilde U^{*}$ and the rotation factor is $\tilde U$ times its inverse, both depending on $\tilde U$ alone with no choice.

For a general element there is no orthonormal eigenbasis and no unitary diagonalisation, and the spectrum is not enough even to describe the action. The normal elements are closed under inverses and under conjugation by unitaries, but not under products: the product of two normal elements with different axes is generally not normal, and the failure is the commutator above. So the normal class is a union of conjugacy classes and not a subgroup — "the normal transformations" is a *kind of transformation* and not a group.

### 4. The four-dimensional family

A normal element with fixed axis is described by two angles, the rapidity and the rotation angle, both measured in the plane spanned by $e_t$ and the axis; adding the axis, a point of $S^{2}$, gives four — one dimension fewer than the group's six, and the missing two are exactly the parameters measuring the failure of the axes to be collinear. The elements with a given axis form a two-dimensional commutative surface, cylinder-like: one direction is the boost, which is open, the other the rotation, which is periodic. The whole class is the union of these surfaces over the axis sphere, with the surface depending only on the axis *line*, so the fibration is over $\mathbb{RP}^{2}$ and not $S^{2}$:

$$
\{\text{normal elements of }G\}\cong\mathbb{R}^{2}\times\mathbb{RP}^{2}
$$

up to the identifications at the degenerate points, of dimension four; the two open directions are the rapidity and the two parameters of the axis line, and the compact direction is the rotation angle.

### 5. The spectrum, and the only thing it loses

With a common axis the element is diagonal in the basis of spin states along that axis, and its two eigenvalues are the products of the two factors' eigenvalues:

$$
\eta_{+}=\mu,\qquad \eta_{-}=\mu^{-1},\qquad \mu=\exp\Bigl(\tfrac12\bigl(\theta_{\mathrm{rpd}}-i\theta_{\mathrm{axr}}\bigr)\Bigr),
$$

the relative sign of the two angles fixed by the relative sense of the two axes: if the rotation axis is $-\vec u_{\mathrm b}$ the phase is the complex conjugate. So for the normal class the spectrum carries *both* physically named numbers, in an additive combination, and the axis is the only thing it loses — the case in which "the spectrum of a Lorentz transformation" is nearly honest. The eigenvalues coincide exactly when both parameters vanish modulo the periods, $\theta_{\mathrm{rpd}}=0$ and $\theta_{\mathrm{axr}}\in\{0,2\pi\}$, that is at $\pm e_t$ — the two central elements, and the only points at which the normal surface's spectrum degenerates.

### 6. The half-turn, and the central rotation

A rotation by the physical angle $\pi$ has $b=\tfrac{\pi}{2}$, so $\tilde u_{\mathrm r}=\cos\tfrac{\pi}{2}+\sin\tfrac{\pi}{2}\vec u_{\mathrm r}=\vec u_{\mathrm r}$ — a pure real quaternion, an element of the algebra's real vector subspace of trace zero: at once a group element and a generator-shaped object. No other rotation has that property, and that is what makes the half-turn exceptional. Its eigenvalues are $e^{\pm i\pi/2}=\pm i$, purely imaginary, so the half-turn is the rotation whose spectrum is as far from real as it can be and whose rotor is scalar-free.

Since $\sin b=\sin\tfrac{\pi}{2}=1$, a half-turn commutes with a boost only when the axes are collinear — the half-turn is *not* an exception to the criterion, and a reader who expects it to be should check the algebra rather than the geometry. What commutes with everything is the rotation by $2\pi$, which is $-e_t$ and central. In the half-angle convention of this corpus the central rotation is by $2\pi$; the rotation by $\pi$ is exceptional for a different and more useful reason, namely that its rotor is scalar-free and a pure real quaternion — both statements are true, about different elements. The half-turn's rotor being a generator means a half-turn can be written as $\exp(\tfrac{\pi}{2}\vec u)$ with a real vector exponent of length $\pi/2$ — the largest distance from the origin at which the rotation chart is still one-to-one along that axis — and in the exponential chart the half-turn sits on the sphere where the chart begins to identify points, which is why a naive logarithm of a half-turn returns an axis whose sign is arbitrary.

## What the Article Does Not Claim

- The criterion is collinearity, not parallelism, and the antiparallel case is a relabelling, not a separate family.
- The normal class is not a subgroup: it is closed under inverses and unitary conjugation, not under products.
- The half-turn is not an exception to the commutation criterion; the central element is $-e_t$, the rotation by $2\pi$.
- Normality is what makes the spectrum nearly sufficient, not what makes it sufficient: the axis is still lost.

## Five-Sentence Summary

1. The commutator of a boost factor and a rotation factor is $2i\sinh a\sin b$ times the vector product of the axes, so it vanishes only when the axes are collinear or one factor is central.
2. The structural reason is that collinear factors live in the commutative complex span of $e_t$ and the common axis, and the product is then determined by two angles and the axis line.
3. The products with commuting factors are exactly the normal elements, which are the unitarily diagonalisable ones, closed under inverses and unitary conjugation but not under products.
4. They form a four-dimensional manifold $\mathbb{R}^{2}\times\mathbb{RP}^{2}$, and their spectrum carries the rapidity and the rotation angle additively as $\mu=\exp(\tfrac12(\theta_{\mathrm{rpd}}-i\theta_{\mathrm{axr}}))$ with $\eta_\pm=\mu^{\pm1}$, losing only the axis.
5. The half-turn is the rotation whose rotor is a pure real quaternion with eigenvalues $\pm i$, still commuting only on collinear axes, while the element that commutes with everything is $-e_t$, the rotation by $2\pi$.

## One-Sentence Version

Boosts and rotations commute exactly on a common axis line, and those products are precisely the normal elements — a four-dimensional, non-subgroup kind of transformation whose spectrum keeps both angles and loses only the axis.

## What This Simplification Omits

- The full expansion of the two products, the numerical verification run, the spectral-theorem proof in full, the references to the four kinds of frame transformation, and the Summary of Notation and Further Reading.

Kept: both factors with their parametrisations; the half-angle substitution; the quaternion identity and the boxed commutator; the machine-precision check; the three-row table with all three conditions and their families; the line-not-ray remark and its consequence for the sign of parameters; the commutative-subalgebra argument; the expanded product with both parts and the modulus-one reading; the three-parameter count; the antiparallel relabelling; the literature correction with the $+\vec e_z$ example; the normality equivalence with both directions and the polynomials-in-the-product fact; the failure and non-subgroup statements; the two-angle-plus-axis count with the missing dimensions; the cylinder geometry and the $\mathbb{RP}^{2}$ base; the manifold statement; the eigenvalue formula with $\eta_\pm=\mu^{\pm1}$ and the conjugation remark; both named numbers and the axis-only loss; the degeneracy at $\pm e_t$; the half-turn's rotor, trace-zero character and $\pm i$ spectrum; the collinear-only commutation; the $2\pi$ versus $\pi$ convention; and the $\exp(\tfrac{\pi}{2}\vec u)$ reading with its logarithm caveat.
