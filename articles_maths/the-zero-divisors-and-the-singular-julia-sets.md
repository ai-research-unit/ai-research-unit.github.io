# __The Zero Divisors and the Singular Julia Sets__

## Introduction

The biquaternion algebra is not a division algebra, and the failure is concentrated on a single cone: the set of non-zero elements of norm zero, equivalently the set of non-invertible elements, equivalently the rank-one matrices in the model. The cone is the critical set of the quadratic map, the set on which the square can collapse, the set on which no escape radius is uniform, the set on which the Green's function loses its normalization, the set on which the equilibrium measure loses its mass, and the set on which the Julia set is not a complex manifold. It is not a negligible exceptional set: for the parameter zero the whole surface of idempotents lies on the Julia set.

The zero divisors and their classification are *Introduction to the Four Strata of Regularity and Radiality*, §*The Non-Regular Case: the Origin Together with the Zero Divisors*; the idempotents are *The Square Roots of One in the Biquaternion Algebra and The Idempotents of the Biquaternion Algebra*; the matrix model, the rank-one elements and the determinant are *$M_2(\mathbb{C})$ Pauli Representation*; the quadratic family and its critical set are *The Biquaternion Quadratic Map and Its Julia Sets*; the collapse of the square and the conditional radius are *The Biquaternion Mandelbrot Set and the Connectedness Locus*; the Green's function and the conditional equilibrium measure are *The Escape Radius and the Green's Function for the Biquaternions*.

The article owns the two kinds of zero divisor and the closed form of their square, the invariance of the cone under squaring, the affine dynamics it carries, the definition of the singular Julia set, the mass loss of the equilibrium measure at the cone, and the theorem that the idempotent manifold lies on the Julia set of the parameter zero. It does not re-derive the classification of the zero divisors, which is the zero-divisor article, and it does not treat the dimension of the singular set, which is *The Hausdorff Dimension of the Biquaternion Julia Sets*.

**Standing convention.** $\mathscr{Z}=\{\tilde Q\in\mathbb{B} : \tilde Q\neq0,\ \langle\tilde Q\rangle_{\natural}=0\}$ is the **zero-divisor cone**, $N$ the biquaternion norm, and $F_{\tilde Q_2}(\tilde Q)=\tilde Q^2+\tilde Q_2$ the quadratic family in the general plain bilinear product.

## The Two Kinds of Zero Divisor

**Proposition (the square of a zero divisor).** Every $\tilde Q\in\mathscr{Z}$ satisfies

$$
\boxed{\;\tilde Q^2=2Q_t\,\tilde Q\;},
$$

and consequently $\tilde Q^2$ is again a zero divisor, on the same complex line $\mathbb{C}\tilde Q$. In particular the cone is closed under squaring.

**Proof.** The Cayley–Hamilton identity of the matrix model reads $\tilde Q^2-2Q_t\tilde Q+\langle\tilde Q\rangle_{\natural}e_t=0$ (*$M_2(\mathbb{C})$ Pauli Representation*). On $\mathscr{Z}$ the last term vanishes and the identity is the displayed formula. Then $\langle\tilde Q^2\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}^2=0$ by multiplicativity of the norm, so $\tilde Q^2$ is a zero divisor; and $\tilde Q^2\in\mathbb{C}\tilde Q$ because $2Q_t\in\mathbb{C}$.

**Theorem (the two kinds).** Every $\tilde Q\in\mathscr{Z}$ is exactly one of the following.

1. **Square-zero**: $\tilde Q^2=0$, equivalently $Q_t=0$. These are the pure vectors with $(\vec Q,\vec Q)=0$.
2. **Idempotent-like**: $\tilde Q=\tau\tilde Q_{\mathrm{id}}$ with $\tau\in\mathbb{C}\setminus\{0\}$ and $\tilde Q_{\mathrm{id}}$ a primitive idempotent; here $Q_t=\tau/2$, and $\tilde Q^2=\tau\tilde Q$.

**Proof.** The matrix $\mathsf{M}_2(\tilde Q)$ is rank one, so its spectrum is $\{0,\tau\}$ with $\tau=\operatorname{tr}\mathsf{M}_2(\tilde Q)=2Q_t$. If $\tau=0$ the matrix is nilpotent of trace and determinant zero, hence its square is zero, so $\tilde Q^2=0$; conversely $\tilde Q^2=0$ forces $N=0$ and $2Q_t\tilde Q=0$, so $Q_t=0$ because $\tilde Q\neq0$. If $\tau\neq0$ the matrix is diagonalisable with eigenvalues $\tau,0$, so $\mathsf{M}_2(\tilde Q)=\tau P$ with $P$ a rank-one idempotent, and transporting along the isomorphism $\mathsf{M}_2$ gives $\tilde Q=\tau\tilde Q_{\mathrm{id}}$ for a rank-one idempotent $\tilde Q_{\mathrm{id}}$ of the algebra; conversely such an element has norm $\tau^2\langle\tilde Q_{\mathrm{id}}\rangle_{\natural}=0$ and is non-zero.

**Remark (the pure square-zero elements).** The square-zero elements form the cone $\{\vec Q : (\vec Q,\vec Q)=0\}\subset\mathbb{B}_{V}$, the isotropic cone of the general plain bilinear form $\vec Q\cdot\vec Q$ on $\mathbb{C}^3$, and they are precisely the non-zero critical points at which $\mathsf{M}_2(\tilde Q)$ is nilpotent. The example $\tilde Q=\vec e_x+i\vec e_y$ of *The Biquaternion Quadratic Map and Its Julia Sets* is one of them.

## The Dynamics on the Cone

**Theorem (the affine dynamics of the cone and its lines).** Let $\tilde Q_{\mathrm{id}}$ be a primitive idempotent and let $\tilde Q=\lambda\tilde Q_{\mathrm{id}}$, $\lambda\in\mathbb{C}$. Then under $F_{\tilde Q_2}$ with central parameter $\tilde Q_2=Ce_t$,

$$
\boxed{\;F_{\tilde Q_2}(\lambda\tilde Q_{\mathrm{id}})=\lambda^2\tilde Q_{\mathrm{id}}+C e_t\;},
$$

so the orbit leaves the line unless $C=0$; for $C=0$ the line $\mathbb{C}\tilde Q_{\mathrm{id}}$ is invariant and the restriction is the complex map $\lambda\mapsto\lambda^2$ on the coordinate. For the pure square-zero elements and $C=0$, the orbit reaches $0$ in one step.

**Proof.** $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ gives $(\lambda\tilde Q_{\mathrm{id}})^2=\lambda^2\tilde Q_{\mathrm{id}}$; adding $Ce_t$ leaves the line $\mathbb{C}\tilde Q_{\mathrm{id}}$ exactly when $C=0$. For a square-zero $\tilde Q$, $\tilde Q^2=0$ and $F_0(\tilde Q)=0$.

**Remark ($\tilde Q_2=0$, the cone as a union of invariant lines).** For the parameter zero the cone is a union of complex lines through the origin, each mapped into itself with the square on the coordinate, and the induced map on the projective surface of lines is the identity. **The cone carries a foliation by invariant lines on which the dynamics is the scalar square**, and this is the only part of the biquaternion dynamics that is completely understood.

**Remark (the cone is not invariant for $\tilde Q_2\neq0$).** Adding a non-zero central parameter moves the point off the line and off the cone, because $Ce_t$ has norm $C^2$ and the sum of a norm-zero element with a norm-nonzero central element has norm $C^2\neq0$. **The cone is invariant for exactly one parameter, and the interaction of the cone with the rest of the space is a genuinely two-way coupling** for every other parameter.

## The Singular Julia Set

**Definition.** Let $\Sigma(\mathbb{B})=\mathscr{Z}\cup\mathbb{B}_{V}$ be the critical set of $F_{\tilde Q_2}$, the union of the cone and the vector subspace (*The Biquaternion Quadratic Map and Its Julia Sets*). The **singular Julia set** of the parameter is

$$
\Sigma_{\tilde Q_2}=J_{\tilde Q_2}\cap\Sigma(\mathbb{B}),
$$

and its two parts are the **zero-divisor part** $J_{\tilde Q_2}\cap\mathscr{Z}$ and the **pure part** $J_{\tilde Q_2}\cap\mathbb{B}_{V}$.

The name records that on $\Sigma(\mathbb{B})$ the derivative of $F_{\tilde Q_2}$ is singular, so the local dynamics is not locally invertible and the Julia set there is not a complex manifold; every quantitative statement about the fractal — the escape radius, the Green's function, the dimension — needs a separate argument on the singular set.

**Theorem (the idempotent manifold lies on the Julia set of the parameter zero).** For $\tilde Q_2=0$, every idempotent $\tilde Q_{\mathrm{id}}$ lies in $J_0$. The idempotents form the smooth complex surface $\{\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}\}$ inside the cone $\mathscr{Z}$, and hence

$$
\boxed{\;\{\tilde Q_{\mathrm{id}} : \tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}\}\subset J_0\cap\mathscr{Z}=\Sigma_0\cap\mathscr{Z}\;}.
$$

**Proof.** An idempotent is a fixed point, $F_0(\tilde Q_{\mathrm{id}})=\tilde Q_{\mathrm{id}}$, and its matrix has spectrum $\{0,1\}$ with distinct eigenvalues, so $\rho(\mathsf{M}_2(\tilde Q_{\mathrm{id}}))=1$ and $\mathsf{M}_2(\tilde Q_{\mathrm{id}})$ is diagonalisable; hence $\tilde Q_{\mathrm{id}}\in\mathcal K_0$ by the corollary on the parameter zero of *The Biquaternion Quadratic Map and Its Julia Sets*. For $\lambda>1$ the element $\lambda\tilde Q_{\mathrm{id}}$ has $\rho=\lambda>1$ and lies outside $\mathcal K_0$, while $\lambda\tilde Q_{\mathrm{id}}\to\tilde Q_{\mathrm{id}}$ as $\lambda\to1$. So every neighbourhood of $\tilde Q_{\mathrm{id}}$ meets the complement of $\mathcal K_0$, and $\tilde Q_{\mathrm{id}}\in\partial\mathcal K_0=J_0$. The variety of idempotents is the orbit of a single rank-one idempotent under the group of invertibles, hence smooth of complex dimension two, and it is contained in the cone by $\langle\tilde Q_{\mathrm{id}}\rangle_{\natural}=0$ for an idempotent.

**Corollary (the singular Julia set is not small).** $\Sigma_0$ contains a complex surface, so it is not a curve and not a countable set; in particular no statement that the singular part is negligible for the dimension can be true without qualification.

**Proof.** A complex surface has real dimension four, so the set is uncountable and of positive four-dimensional measure in the slice; the claim follows.

## The Mass Loss at the Cone

The cone is also where the equilibrium measure of the map loses its mass. The generic fibre of the square has four points, the fibre over $0$ is the cone, and the number of preimages is not locally constant.

**Proposition (the fibre of the square).** For a generic regular value $\tilde Q$ the equation $\tilde Q_1^2=\tilde Q$ has four solutions, so the generic fibre of the square map has four points. At $\tilde Q=0$ the equation is $\tilde Q_1^2=0$ and its solution set is the square-zero cone, of complex dimension two.

**Proof.** The generic count is the corollary on the number of roots of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*: four roots when $(\vec Q,\vec Q)\neq0$ and $n\neq0$, since the reduced quadratic then has two distinct non-zero solutions and each contributes two scalar parts; the fibre over $0$ is the set of nilpotent elements, $\{Q_{1t}=0,\ (\vec Q,\vec Q)=0\}$, of complex dimension two (*The Two Kinds of Zero Divisor*, above).

**Remark (the consequence for the measure).** A polynomial map whose leading part is proper pulls back a generic point to exactly $d^k$ preimages, counted with multiplicity, so the preimage measure equidistributes; the biquaternion map pulls back $0$ to a positive-dimensional cone, and the preimages of a point outside the cone may have limit points in the cone. **The equidistribution of preimages holds away from the cone and gains a correction term from the cone; the correction is not known in closed form.** This is the technical core of the open problem of the category, and it is why the equilibrium measure of *The Escape Radius and the Green's Function for the Biquaternions* is conditional and why its entropy is expected to be $2\ln2$ rather than the $4\ln2$ of a proper map of $\mathbb{C}^4$.

## The Obstructions Collected

The cone is the common obstruction of the quantitative questions of the category, and the article collects them in one place.

| question | the classical answer | the obstruction on $\mathscr{Z}$ |
|---|---|---|
| escape radius | a single radius $1+\lvert C\rvert$ | $\tilde Q^2$ can vanish: no lower bound |
| Green's function | normalized at infinity | normalization fails, $G$ undefined on the cone |
| equilibrium measure | a probability measure of mass one | the pullback loses mass at the cone |
| derivative and Fatou theory | locally invertible off critical points | $dF$ singular on the whole cone and on $\mathrm{Vect}$ |
| dimension | the Julia set is regular at a critical point of a polynomial | the surface of idempotents lies on $J_0$ |

**Remark (the zero divisors are the algebra, not a defect).** The zero-divisor cone is present for every element of the algebra and is not removed by a genericity assumption, because the algebra is fixed and not a family; the only escape is to restrict the dynamics to a division subalgebra, and the division subalgebras are the real quaternion subspace and its conjugates, which is why the quaternion slice is the computable one. **The singular Julia set is the price of doing dynamics in a complex algebra that is not a division algebra, and it is paid at every parameter.**

## Summary

Every zero divisor of the biquaternion algebra satisfies $\tilde Q^2=2Q_t\tilde Q$ and so squares to a zero divisor on the same complex line; the cone is closed under squaring and carries, for the parameter zero, a foliation by invariant complex lines on which the dynamics is the scalar square. The zero divisors are of exactly two kinds: the square-zero pure vectors, the isotropic cone of the general plain bilinear form on the vector part, and the non-zero complex multiples of primitive idempotents. The idempotents form a smooth complex surface inside the cone, and for the parameter zero that surface lies on the Julia set, so the singular Julia set contains a real four-dimensional set and is not negligible. The generic fibre of the square has four points and the fibre over zero is the cone, so the number of preimages is not locally constant and the equilibrium measure loses mass there; the equidistribution of preimages holds only away from the cone. The cone is the common obstruction of the escape radius, the Green's function, the equilibrium measure, the invertibility of the derivative and the dimension theory; the pure vectors form the second component of the critical set; and the only escape from the obstruction is to restrict to a division subalgebra.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\langle\tilde Q\rangle_{\natural}=\sum_\mu Q_\mu^2$ | the biquaternion norm |
| $\mathscr{Z}=\{\langle\tilde Q\rangle_{\natural}=0,\ \tilde Q\neq0\}$ | the zero-divisor cone |
| $\mathbb{B}_{V}=\{Q_t=0\}$ | the vector part, the pure subspace |
| $\Sigma(\mathbb{B})=\mathscr{Z}\cup\mathbb{B}_{V}$ | the critical set of $F_{\tilde Q_2}$ |
| $\Sigma_{\tilde Q_2}=J_{\tilde Q_2}\cap\Sigma(\mathbb{B})$ | the singular Julia set |
| $\tilde Q_{\mathrm{id}}$ | an idempotent, $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ |
| $\tau=2Q_t$ | the non-zero eigenvalue of $\mathsf{M}_2(\tilde Q)$ on the cone |
| $\rho(\mathsf{M}_2(\tilde Q))$ | the spectral radius |
| $d$, $k$ | the algebraic degree and the complex dimension of the model |

## Further Reading

- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the classification of the zero divisors and their rank-one form.
- [Idempotents](the-idempotents-of-the-biquaternion-algebra.html), for the idempotents, the bijection with the roots of $-1$ and the standard idempotents.
- [The Biquaternion Quadratic Map and Its Julia Sets](the-biquaternion-quadratic-map-and-its-julia-sets.html), for the critical set and the corollary on the parameter zero.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four roots of a generic element and the cone of roots of zero.
- [The Escape Radius and the Green's Function for the Biquaternions](the-escape-radius-and-the-greens-function-for-the-biquaternions.html), for the failure of the escape radius, the conditional Green's function and the conditional equilibrium measure.
- [The Hausdorff Dimension of the Biquaternion Julia Sets](the-hausdorff-dimension-of-the-biquaternion-julia-sets.html), for the dimension of the singular part.
