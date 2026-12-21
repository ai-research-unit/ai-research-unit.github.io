
# __Fueter Theory for Split-Biquaternions__

## Introduction

This article develops Fueter theory in the split biquaternion setting: the Fueter operator, the functions it defines, the construction that produces them from holomorphic functions of one complex variable, and the relation to the biquaternion and split quaternion theories. It follows *Split-Biquaternion Analysis* and *Split-Biquaternion Regular Functions*, where the Cauchy–Riemann operator $\tilde\nabla_\Phi$ and its conjugate $(\tilde\nabla_\Phi)^{\natural}$ were constructed, and it uses the algebra and the zero divisors of *Split-Biquaternion Algebra* and *Split-Biquaternion Zero Divisors*.

The treatment is purely mathematical, and no theorem is asserted beyond its hypotheses. Throughout the quaternion basis is $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_x^2 = \vec e_y^2 = \vec e_z^2 = -e_t$, the central split complex unit is $j$ with $j^2 = +e_t$, and a split biquaternion is $\tilde{Q} = \sum_{\mu\in\{t,x,y,z\}} Q_\mu e_\mu$ with $Q_\mu = q_\mu + jq'_\mu \in \mathbb{C}_{\mathrm{spl}}$. On the quaternion subspace $\mathbb{H}_{\mathbb{B}_{\mathrm{spl}}}$ the coordinates are real, $\tilde{Q} = \sum_\mu q_\mu e_\mu$, with $\vec q = q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$, $\rho = \|\vec q\|$, $\vec u_{\mathrm d} = \vec q/\rho$, .

## The Fueter Operator

### Definition and Conjugate

On the quaternion subspace the **Fueter operator**, also called the **Cauchy–Riemann–Fueter operator**, is the split-biquaternion-valued first-order operator

$$
\tilde\nabla_\Phi = \sum_{\mu\in\{t,x,y,z\}} e_\mu\,\partial/\partial Q_\mu = \partial/\partial Q_t + \vec D , \qquad \vec D = \vec e_x\partial/\partial Q_x + \vec e_y\partial/\partial Q_y + \vec e_z\partial/\partial Q_z ,
$$

acting on the left. Its **conjugate** is obtained by negating the vector part, $(\tilde\nabla_\Phi)^{\natural} = \partial/\partial Q_t - \vec D$. This is the split biquaternion case of the Cauchy–Riemann operator; the older name for it in the earlier literature is not used here.

### Factorization of the Laplacian

**Proposition.** On the quaternion subspace, $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural} = (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = \Delta_4 e_t$, where $\Delta_4 = \sum_{\mu\in\{t,x,y,z\}}\partial^2/\partial Q_\mu^2$.

**Proof.** Expand $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural} = \sum_{\mu,\nu} e_\mu e_\nu^{\natural}\,\partial^2/\partial Q_\mu\partial Q_\nu$ with $e_t^{\natural} = e_t$ and $\vec e_\mu^{\natural} = -\vec e_\mu$. The diagonal term is $\sum_\mu e_\mu e_\mu^{\natural}\,\partial^2/\partial Q_\mu^2 = \Delta_4 e_t$, since $\vec e_\mu \vec e_\mu^{\natural} = -\vec e_\mu^2 = e_t$; the off-diagonal coefficient $e_\mu e_\nu^{\natural} + e_\nu e_\mu^{\natural}$ vanishes by anticommutativity of the units. The same argument gives $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$.

### Relation to the Cauchy–Riemann Operator

The factorization makes $\tilde\nabla_\Phi$ a square root of the Laplacian: with $\vec D^2 = -\Delta_3 e_t$ one has $(\partial/\partial Q_t+\vec D)(\partial/\partial Q_t-\vec D) = \partial^2/\partial Q_t^2+\Delta_3 = \Delta_4$. On a slice $\mathbb{C}_I$ (below), the part of $\tilde\nabla_\Phi$ differentiating along the slice is the complex Cauchy–Riemann operator $\partial/\partial q_t + I\,\partial/\partial\rho$, so $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ is the quaternionic Cauchy–Riemann equation. In Clifford language $\mathbb{H}$ is the even subalgebra of $\mathrm{Cl}_{0,3}$, and Fueter-regular functions are its **monogenic** functions.

## Fueter-Regular Functions

### Left and Right Regularity

**Definition.** Let $F_{\mathrm{fn}} : \Omega \to \mathbb{B}_{\mathrm{spl}}$ be differentiable on an open set $\Omega \subseteq \mathbb{H}_{\mathbb{B}_{\mathrm{spl}}}$. Then $F_{\mathrm{fn}}$ is **left-regular** if $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$, and **right-regular** if $F_{\mathrm{fn}}\tilde\nabla_\Phi = \sum_\mu \partial/\partial Q_\mu\,F_{\mathrm{fn}}\,e_\mu = 0$.

The two conditions differ because the algebra is noncommutative; left-regular functions are stable under right multiplication by quaternion constants and right-regular functions under left multiplication, neither being stable on the other side in general. On the full algebra the operator is the idempotent-split pair of quaternion operators, so a function is regular if and only if both of its idempotent components are regular:

$$
\tilde\nabla_\Phi F_{\mathrm{fn}} = \left(\tilde\nabla_\Phi F_{\mathrm{fn},+}\right)\tilde\Pi_{\mathrm{id},++} + \left(\tilde\nabla_\Phi F_{\mathrm{fn},-}\right)\tilde\Pi_{\mathrm{id},--} = 0 \iff \tilde\nabla_\Phi F_{\mathrm{fn},+} = \tilde\nabla_\Phi F_{\mathrm{fn},-} = 0 .
$$

### The Componentwise System

Writing $F_{\mathrm{fn}} = \sum_\mu F_\mu e_\mu$ and $\vec F = F_1\vec e_x+F_2\vec e_y+F_3\vec e_z$, the scalar-vector decomposition gives

$$
\tilde\nabla_\Phi F_{\mathrm{fn}} = \left(\partial/\partial Q_t\,F_0 - \mathrm{div}\,\vec F\right) + \left(\partial/\partial Q_t\,\vec F + \mathrm{grad}\,F_0 + \mathrm{rot}\,\vec F\right) ,
$$

with $\mathrm{div}\,\vec F = \sum_{\mu\in\{x,y,z\}}\partial/\partial Q_\mu\,F_\mu$, $\mathrm{grad}\,F_0 = \sum_{\mu\in\{x,y,z\}}(\partial/\partial Q_\mu\,F_0)\vec e_\mu$ and $\mathrm{rot}\,\vec F = \sum_{\mu,\nu,\lambda\in\{x,y,z\}}\epsilon_{\mu\nu\lambda}(\partial/\partial Q_\mu\,F_\nu)\vec e_\lambda$. Hence left-regularity is

$$
\partial/\partial Q_t\,F_0 = \mathrm{div}\,\vec F , \qquad \partial/\partial Q_t\,\vec F = -\mathrm{grad}\,F_0 - \mathrm{rot}\,\vec F ,
$$

the quaternionic Cauchy–Riemann–Fueter system, one algebra equation equivalent to the corresponding system for each component. This is the **same system** as in the quaternion and biquaternion cases, because it rests only on the Clifford relation among $e_t,\vec e_x,\vec e_y,\vec e_z$.

## Harmonicity and the Mean Value Property

**Proposition.** Every left- or right-regular function is harmonic for the four-dimensional Laplacian: $\Delta_4F_{\mathrm{fn}} = 0$ componentwise.

**Proof.** If $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$, then $\Delta_4F_{\mathrm{fn}} = (\tilde\nabla_\Phi)^{\natural}(\tilde\nabla_\Phi F_{\mathrm{fn}}) = 0$; if $F_{\mathrm{fn}}\tilde\nabla_\Phi = 0$, then $\Delta_4F_{\mathrm{fn}} = (F_{\mathrm{fn}}\tilde\nabla_\Phi)(\tilde\nabla_\Phi)^{\natural} = 0$ with the operators acting on the right.

Consequently every regular function is real-analytic and satisfies the maximum principle, Liouville's theorem, the identity theorem and the Cauchy estimates on the quaternion subspace, where the system is elliptic. Since each component is harmonic, the **mean value property** holds: for $F_{\mathrm{fn}}$ regular near the closed ball $\bar{B}(\tilde{Q}_0,r)$,

$$
F_{\mathrm{fn}}(\tilde{Q}_0) = \frac{1}{|B(\tilde{Q}_0,r)|}\int_{B(\tilde{Q}_0,r)}F_{\mathrm{fn}}\,dV = \frac{1}{|\partial B(\tilde{Q}_0,r)|}\int_{\partial B(\tilde{Q}_0,r)}F_{\mathrm{fn}}\,dS ,
$$

with the ordinary measures on $\mathbb{R}^4$, the property following from the factorization. On the indefinite subspaces the same operator factors a wave operator, and the elliptic consequences are lost.

## The Fueter Construction

### The Axial Extension of a Holomorphic Function

Let $f_0$ be holomorphic on the disc $D(0,R) \subseteq \mathbb{C}$, written $f_0(C) = u(c,c') + iv(c,c')$ with $C = c+ic'$ and $u,v$ real-valued, so that $u,v$ are harmonic and satisfy $u_c = v_{c'}$, $u_{c'} = -v_c$. The **axial extension** of $f_0$ is

$$
f_{\mathrm{ax},0}(\tilde{Q}) = u(q_t,\rho) + \vec u_{\mathrm d}\,v(q_t,\rho) ,
$$

defined for $\rho > 0$ by replacing $c$ by $q_t$, $c'$ by $\rho$, and the complex imaginary unit $i$ by $\vec u_{\mathrm d}$; the replacement is legitimate because $\vec u_{\mathrm d}^2 = -1$. When $f_0$ has real Taylor coefficients, $v(q_t,0) = 0$, the extension is continuous at $\rho = 0$ with value $f_0(q_t)$, and $f_{\mathrm{ax},0}(\tilde{Q}) = \sum_{n\ge0}a_n\tilde{Q}^n$ on $B(0,R)$. Complex coefficients are handled by $\mathbb{C}$-linearity.

### Fueter's Theorem

**Theorem (Fueter's construction).** Let $f_0$ be holomorphic on $D(0,R)$ with axial extension $f_{\mathrm{ax},0}$. Then

$$
\boxed{\;
F_{\mathrm{fn}}(\tilde{Q}) = \Delta_4f_{\mathrm{ax},0}(\tilde{Q}) = \frac{2\partial/\partial\rho\,u(q_t,\rho)}{\rho} + \vec u_{\mathrm d}\left(\frac{2\partial/\partial\rho\,v(q_t,\rho)}{\rho} - \frac{2v(q_t,\rho)}{\rho^2}\right)
\;}
$$

is defined and real-analytic on $B(0,R)$, by continuity at $\rho = 0$, and is both left- and right-Fueter-regular there.

**Proof.** For $g = A(q_t,\rho) + \vec u_{\mathrm d}B(q_t,\rho)$ one has $\tilde\nabla_\Phi g = g\tilde\nabla_\Phi  = (\partial/\partial Q_t\,A - \partial/\partial\rho B - 2B/\rho) + \vec u_{\mathrm d}(\partial/\partial Q_t\,B + \partial/\partial\rho A)$, using $\vec u_{\mathrm d}^2 = -1$ and $\sum_{\mu,\nu\in\{x,y,z\}}(\partial/\partial q_\mu\,(\vec u_{\mathrm d})_\nu)\vec e_\mu \vec e_\nu = (-3-\vec u_{\mathrm d}^2)/\rho = -2/\rho$; so $g$ is left-regular exactly when it is right-regular, and this holds when $\partial/\partial Q_t\,A = \partial/\partial\rho B + 2B/\rho$ and $\partial/\partial Q_t\,B = -\partial/\partial\rho A$. Applying $\Delta_4$ to the axial extension and using the radial Laplacian identity gives the two scalar coefficients $2u_\rho/\rho$ and $2(\rho v_\rho - v)/\rho^2$, whose Cauchy–Riemann relations are exactly the two conditions.

### The Kernel and Injectivity

**Proposition.** The map $\tau(f_0) = \Delta_4f_{\mathrm{ax},0}$ vanishes if and only if $f_0$ is affine, $f_0(C) = aC+b$ with $a,b \in \mathbb{C}$.

**Proof.** $\tau(f_0) = 0$ forces $u_\rho = 0$ and $\rho v_\rho = v$, so $u = u(q_t)$ and $v = c(q_t)\rho$; then $c' = 0$ and $u = cq_0+d$ with $c,d \in \mathbb{R}$, and complex linearity gives all affine functions; conversely $\Delta_4$ annihilates affine functions.

So $\tau$ is injective exactly on the holomorphic functions whose Taylor coefficients vanish to order two.

## The Axial and Slice Approach

### Imaginary Units and Slices

An imaginary unit is an element $I$ with $I^2 = -1$. On the quaternion subspace the imaginary units form the two-sphere $S^2$ of unit pure imaginary quaternions, and every $\tilde{Q}$ with $\vec q \neq 0$ is uniquely $\tilde{Q} = q_t + I\rho$ with $I \in S^2$ and $\rho > 0$; the **slice** $\mathbb{C}_I = \mathbb{R} + I\mathbb{R}$ is a copy of the complex plane, and two slices meet only in $\mathbb{R}$ unless $I = \pm J$.

On the full algebra the roots of $-1$ are, by *Split-Biquaternion Roots of Minus One*, the family of pairs $(\vec{u}_+,\vec{u}_-)$ of imaginary units in the two idempotent components, a manifold $S^2 \times S^2$ of dimension four. The quaternion subspace carries the diagonal two-sphere of those roots, the Hermitian subspace $\mathbb{B}_{\Psi}$ carries the anti-diagonal two-sphere, and the remaining roots lie on neither. The set of roots is therefore no longer a sphere, and there is no single imaginary sphere on which to base the theory: the axial construction must select one root, hence one slice, at a time, and this is the same obstruction as in the biquaternion case, only with a different root manifold.

### Axially Symmetric Functions and the Axial Coefficients

A function is **axially symmetric** if $F_{\mathrm{fn}}(q_t + \vec u_{\mathrm d}\rho)$ depends on the direction $\vec u_{\mathrm d}$ only through $\vec u_{\mathrm d}$. Such a function has the axial representation $F_{\mathrm{fn}}(\tilde{Q}) = A(q_t,\rho) + \vec u_{\mathrm d}B(q_t,\rho)$ over the basis $\{1,\vec u_{\mathrm d}\}$ of the slice, with **axial coefficients** $A, B$. For such a function the left- and right-regularity conditions coincide and reduce to

$$
\boxed{\;
\partial/\partial Q_t\,A = \partial/\partial\rho B + \frac{2B}{\rho} , \qquad \partial/\partial Q_t\,B = -\partial/\partial\rho A
\;};
$$

eliminating $B$ gives $\Delta_4A = 0$, so the scalar axial coefficient is harmonic, while $\Delta_4B = 2B/\rho^2$. On the full algebra, where regularity is the pair of quaternionic regularities, an axially symmetric function is regular if and only if each idempotent component is, so the axial coefficients carry a pair of systems, one per half.

### The Fueter–Sce Theorem and Its Hypotheses

**Theorem (Fueter–Sce).** Let $n \geq 1$ be odd, let $\mathrm{Cl}_{0,n}$ have generators $e_1,\dots,e_n$, and let $f_0$ be holomorphic on a disc, with axial extension $f_{\mathrm{ax},0}$ to $\mathbb{R}^{n+1}$. Then $F_{\mathrm{fn}} = \mathcal{L}_{\mathrm{iter}}^{(n-1)/2}f_{\mathrm{ax},0}$ is monogenic, annihilated on the left and on the right by the Cauchy–Riemann operator on the ball where the extension is defined. Here $\mathcal{L}_{\mathrm{iter}}$ is the ordinary iteration of the Laplacian — the power $(n-1)/2$ is a non-negative integer because $n$ is odd — written with its own letter because an iterate is not the Laplacian it iterates. For $n = 3$ the exponent is $1$, recovering Fueter's construction.

Three hypotheses are needed and none can be dropped: $f_0$ must be **holomorphic** on the disc, so its Taylor series converges there; the construction has the **affine kernel** $aC+b$, so injectivity requires the Taylor coefficients to vanish to order two; and the **parity** $(n-1)/2$ must be a non-negative integer, so $n$ must be odd.

## Power Series Representations

A series with split biquaternion coefficients placed on the right, $f(\tilde{Q}) = \sum_{n\ge0}\tilde{Q}^na_n$, converges absolutely on the set where $\limsup_n\left(\|\tilde{Q}^n\|\,\|a_n\|\right)^{1/n} < 1$; in particular it converges for $\tilde{Q}$ in the quaternion subspace with $\|\tilde{Q}\| < R$, where $R^{-1} = \limsup_n\|a_n\|^{1/n}$, because on the quaternion subspace the Euclidean norm is multiplicative and $\|\tilde{Q}^n\| = \|\tilde{Q}\|^n$. Its sum is **slice-regular**, holomorphic on each slice; slice-regular functions form a different class from the Fueter-regular ones. For example $\tilde{Q}\mapsto\tilde{Q}$ is slice-regular, but

$$
\boxed{\;
\tilde\nabla_\Phi\tilde{Q} = \sum_{\mu\in\{t,x,y,z\}}e_\mu e_\mu = e_t - \vec e_x^2 - \vec e_y^2 - \vec e_z^2 = -2e_t \neq 0
\;}.
$$

The Fueter construction is precisely the operation converting slice-regular, or holomorphic, data into Fueter-regular functions.

For real Taylor coefficients, term-by-term application of $\Delta_4$ gives the induced series $\tau(f_0) = \sum_{n\ge0}a_n\Delta_4(\tilde{Q}^n)$, beginning at $n = 2$ and converging normally on $B(0,R)$ because $\Delta_4(\tilde{Q}^n)$ is homogeneous of degree $n-2$ with at most polynomial growth in $n$. In general, with $\mathcal{P}_k$ the algebra-valued homogeneous polynomials of degree $k$ and $\mathcal{M}_k = \{P\in\mathcal{P}_k : \tilde\nabla_\Phi P = 0\}$ the monogenic ones, the Fischer decomposition $\mathcal{P}_k = \bigoplus_{j=0}^{k}\tilde{Q}^j\mathcal{M}_{k-j}$ gives every Fueter-regular function on the ball a normally convergent expansion into monogenic homogeneous pieces, the analogue of the Taylor series of complex analysis.

## The Split Biquaternionic Case

On the quaternion subspace the theory is the classical one with split biquaternion coefficients, because the subspace is a division algebra: $\langle\tilde{Q}\rangle_{\natural} = \sum_\mu q_\mu^2$ is positive definite, so every nonzero element is invertible and the fundamental solution $G_{\mathrm{fn}} = \tilde{Q}^{\natural}/\|\tilde{Q}\|^4$ is regular off the origin. This is the definite case of the firmest kind: the Cauchy theory there has a single singularity, the origin.

On the full algebra the coefficient ring is the split complex algebra $\mathbb{C}_{\mathrm{spl}}$ rather than the complex field, and this changes the geometry of the singular set without changing the equations. The zero divisors are the union $Z = \mathbb{H}\tilde\Pi_{\mathrm{id},++} \cup \mathbb{H}\tilde\Pi_{\mathrm{id},--}$ of the two four-dimensional ideals, so the singular set of the naive inverse is a union of two linear subspaces rather than the quadric hypersurface of the biquaternion case. In particular the Fueter operator is elliptic over the real coordinates of a four-dimensional subspace, but the pointwise inversion of $\tilde{Q}$ fails on $Z$, and a domain for the Cauchy theory of the full algebra must avoid $Z$, not merely the origin. On the indefinite subspaces the second-order operator is the wave operator of inertia $(3,1)$ or $(1,3)$, so the axial coefficients satisfy a wave-type system rather than a Laplace system; the null cone of the relevant real form is the characteristic set.

## The Relation to the Biquaternion and Split Quaternion Theories

The biquaternion Fueter theory is obtained by replacing $\mathbb{C}_{\mathrm{spl}}$ with $\mathbb{C}$: there the coefficient algebra is a field, the singular set of the full algebra is the null quadric of the complex norm, of real dimension six, and the Fueter operator fails ellipticity over $\mathbb{C}$. In the split biquaternion case the coefficient algebra is the split complex algebra, the singular set is the union of two linear four-spaces, and the Fueter operator remains elliptic over the real coordinates of each four-dimensional subspace; the split biquaternion theory is thus the "indefinite coefficient" companion of the biquaternion theory, with the quadric hypersurface of singularities replaced by a union of subspaces.

The split quaternion theory, by contrast, is the four-dimensional algebra $\mathbb{H}_{\mathrm{spl}} \cong \mathrm{Cl}_{1,1} \cong M_2(\mathbb{R})$, whose Fueter theory has its own zero divisors and its own three-sphere structure; it is a *different system* and must not be identified with $\mathbb{B}_{\mathrm{spl}}$. The two are related by the tensor factorisation: the split biquaternion algebra is the split complex extension of the quaternions, not the complexification of the split quaternions, and the Fueter theory of the present article is that of the quaternion algebra with split complex coefficients. On the quaternion subspace the three theories agree in their equations, differing only in the coefficient ring that decorates the solution space.

## Summary

The Fueter operator $\tilde\nabla_\Phi = \sum_\mu e_\mu\,\partial/\partial Q_\mu$ and its conjugate factor the four-dimensional Laplacian on the quaternion subspace, $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural} = (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = \Delta_4e_t$, and left-regularity $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ and right-regularity $F_{\mathrm{fn}}\tilde\nabla_\Phi = 0$ differ only in the sign of the curl term of the componentwise system, coinciding for axially symmetric functions; every regular function is harmonic, hence real-analytic on the quaternion subspace, and satisfies the mean value property. On the full algebra regularity is the pair of quaternionic regularities of the two idempotent components, a splitting with no counterpart in the simple biquaternion algebra. The Fueter construction sends a holomorphic $f_0$ to the induced function $\Delta_4f_{\mathrm{ax},0} = 2u_\rho/\rho + \vec u_{\mathrm d}(2v_\rho/\rho - 2v/\rho^2)$, which is both left- and right-regular; it is $\mathbb{C}$-linear with the affine functions as kernel, hence injective exactly for holomorphic functions whose Taylor coefficients vanish to order two, and the Fueter–Sce theorem extends it to odd-dimensional Clifford algebras with the power $(n-1)/2$ under the hypotheses of holomorphic convergence, order-two vanishing and odd dimension. The imaginary units of the full algebra form the four-dimensional manifold $S^2\times S^2$ rather than a sphere, so the slice approach must select one root at a time. On the quaternion subspace the origin is the only singularity; on the full algebra the coefficient ring is the split complex algebra and the singular set is the union of the two ideals, a union of two linear four-spaces rather than a quadric, this being the exact difference from the biquaternion theory, whose singular set is the six-dimensional null quadric and whose operator loses ellipticity over $\mathbb{C}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}}\otimes_{\mathbb{R}}\mathbb{H}$ | Split biquaternion algebra |
| $\mathbb{H}_{\mathbb{B}_{\mathrm{spl}}}$ | Quaternion subspace, the domain of Fueter theory |
| $\tilde{Q} = \sum_\mu Q_\mu e_\mu$, $Q_\mu \in \mathbb{C}_{\mathrm{spl}}$ | Split biquaternion; real coefficients on the quaternion subspace |
| $\vec q = \sum_{\mu\in\{x,y,z\}} q_\mu\vec e_\mu$, $\rho = \|\vec q\|$, $\vec u_{\mathrm d} = \vec q/\rho$ | Vector part, its modulus, its direction |
| $\tilde\nabla_\Phi = \partial/\partial Q_t + \vec D$, $\vec D = \sum_{\mu\in\{x,y,z\}} \vec e_\mu\,\partial/\partial Q_\mu$ | Fueter operator, acting on the left |
| $(\tilde\nabla_\Phi)^{\natural} = \partial/\partial Q_t - \vec D$ | Conjugate Fueter operator |
| $\Delta_4 = \sum_\mu\partial^2/\partial Q_\mu^2$ | Four-dimensional Laplacian, $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural} = (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = \Delta_4e_t$ |
| $F_{\mathrm{fn}}$ left-regular / right-regular | $\tilde\nabla_\Phi F_{\mathrm{fn}} = 0$ / $F_{\mathrm{fn}}\tilde\nabla_\Phi = 0$ |
| $I$, $\mathbb{C}_I = \mathbb{R}+I\mathbb{R}$ | Imaginary unit, $I^2 = -1$; slice |
| $A, B$ | Axial coefficients, $F_{\mathrm{fn}} = A(q_t,\rho) + \vec u_{\mathrm d}B(q_t,\rho)$ |
| $f_{\mathrm{ax},0}$, $\Delta_4f_{\mathrm{ax},0}$ | Axial extension of $f_0$ and its Fueter-induced function |
| $Z = \mathbb{H}\tilde\Pi_{\mathrm{id},++}\cup\mathbb{H}\tilde\Pi_{\mathrm{id},--}$ | Zero divisor locus of the full algebra |
| $\mathrm{Cl}_{0,n}$, $\mathrm{Cl}_{0,3}^{+}$ | Clifford algebras; $\mathbb{H}$ is $\mathrm{Cl}_{0,3}^{+}$ |

## Further Reading

- F. Brackx, R. Delanghe and F. Sommen, *Clifford Analysis*, Research Notes in Mathematics 76 (Pitman, 1982), for monogenic functions and the Cauchy–Riemann operator.
- R. Delanghe, F. Sommen and V. Souček, *Clifford Algebra and Spinor-Valued Functions* (Kluwer, 1992), for the analytic theory of the Cauchy–Riemann operator and the Fueter–Sce construction.
- Klaus Gürlebeck and Wolfgang Sprößig, *Quaternionic and Clifford Calculus for Physicists and Engineers* (Wiley, 1997), for the componentwise regularity system and the axial approach.
- Pertti Lounesto, *Clifford Algebras and Spinors*, 2nd edition (Cambridge University Press, 2001), for the Clifford relation among the units and the identification $\mathbb{H}\cong\mathrm{Cl}_{0,3}^{+}$.
