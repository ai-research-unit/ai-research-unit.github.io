# __The Biquaternion D'Alembertian and Its Green's Functions (simplified)__

----> <a href="../articles_physics/the-biquaternion-dalembertian-and-its-greens-functions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The d'Alembertian $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi-\partial^2/\partial r_t^{\prime2}$ is the biquaternion norm of the gradient and is central, so its inversion is the classical theory of the Laplacian's fundamental solutions — $G_{\mathrm{inv}}=1/(4\pi^2\rho^2)$, $G_{\mathrm{ret}}=\frac{1}{4\pi R}\delta(r_t^{\prime}-R)$, $G_F=\frac{1}{4\pi^2}\frac{1}{\rho^2-i\epsilon}$ and the massive Yukawa $\frac{\nu_m}{2\pi\rho}\mathrm{Ki}_1(2\pi\rho\nu_m)$ — while the first-order kernel $(\tilde\nabla_\Phi)^{\natural}G$ is biquaternion-valued and does not commute.

**Symbols:** $\tilde\nabla_\Phi$ the biquaternionic gradient; $\natural$ the quaternion conjugate; $\Box_\Phi$ the d'Alembertian; $\Delta_\Phi$ the spatial Laplacian; $r_t^{\prime}$ the time coordinate (the operator uses $i r_t^{\prime}$); $\tilde{R}_\Phi=i r_t^{\prime}e_t+\vec r$ the position element; $\rho^2=\langle\tilde{R}_\Phi\rangle_{\natural}=-r_t^{\prime2}+R^2$ its norm; $R$ the spatial radius; $H_{\mathrm{hvs}}$ the step function; $\nu_\Phi$ the momentum wave number; $\nu_m=m$ the mass wave number; $\mathrm{Ki}_1$ the modified Bessel function; $G_{\mathrm{inv}},G_{\mathrm{ret}},G_{\mathrm{adv}},\mathcal{G}_{\mathrm{PJ}},G_F$ the invariant, retarded, advanced, Pauli–Jordan and Feynman kernels; $\epsilon\to0^+$.

## The Load-Bearing Ideas

### 1. The gradient and the norm

The gradient is $\tilde\nabla_\Phi=e_t\partial/\partial R_t+\vec e_x\partial/\partial R_x+\vec e_y\partial/\partial R_y+\vec e_z\partial/\partial R_z$, with $\partial/\partial R_t=-i\partial/\partial r_t^{\prime}$ — real spatial derivatives and a time derivative carrying the $i r_t^{\prime}$ factor.

Its conjugate reverses the vector part and keeps the scalar part, $(\tilde\nabla_\Phi)^{\natural}=\sum_{\imath} e_{\imath}^*\partial/\partial R_{\imath}$ using $e_t^*=e_t$ and $\vec e_{\imath}^*=-\vec e_{\imath}$ — the only algebraic input the construction needs.

Two warnings govern every manipulation: the coefficients are operators, not complex numbers, so $\tilde\nabla_\Phi$ is not an element of the algebra; and left versus right action matters for the first-order kernel, which will not be central, though not for the d'Alembertian, which will be.

### 2. Composition gives the Laplacian, and centrality is the whole reason the inversion is classical

The two second-order operators built from the gradient are equal, $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Delta_\Phi-\partial^2/\partial r_t^{\prime2}$, and the operator is central: a scalar multiple of the identity as an operator, commuting with every biquaternion.

Because the $i r_t^{\prime}$ coordinate turns it into the four-dimensional Euclidean Laplacian, $\Box_\Phi=\sum_{\imath}\partial^2/\partial R_{\imath}^2$, the inversion of the wave operator is the classical inversion of the Laplacian — which is the point of the $i r_t^{\prime}$ convention, and why the framework's Green's functions are the standard ones of potential theory. Centrality also means $\Box_\Phi$ may be moved through any algebraic factor, so a source equation $\Box_\Phi\tilde\Xi=\tilde{J}_\Phi$ is solved by $\tilde\Xi(\tilde R_\Phi)=-\int G(\tilde R_\Phi,\tilde R_{\Phi,2})\tilde{J}_\Phi(\tilde R_{\Phi,2})d^4Q_2$, the minus sign and the sign of the source equation being a matched pair.

### 3. The kernels, and what distinguishes them

A Green's function solves $\Box_\Phi G(\tilde R_\Phi,\tilde R_{\Phi,2})=-\delta^{(4)}(\tilde R_\Phi-\tilde R_{\Phi,2})$, differentiating in the first argument; since $\Box_\Phi$ has constant coefficients every kernel below depends only on the difference, and the general solution is a particular convolution plus a homogeneous solution.

| kernel | form | what it is |
|---|---|---|
| $G_{\mathrm{inv}}$ | $\frac{1}{4\pi^2\rho^2}$ | rotationally invariant, real, scalar, central; the four-dimensional Coulomb kernel |
| $G_{\mathrm{ret}}$ | $\frac{1}{4\pi R}\delta(r_t^{\prime}-R)=\frac{1}{2\pi}H_{\mathrm{hvs}}(r_t^{\prime})\delta(\rho^2)$ | supported on the forward light cone |
| $G_{\mathrm{adv}}$ | $\frac{1}{4\pi R}\delta(r_t^{\prime}+R)=\frac{1}{2\pi}H_{\mathrm{hvs}}(-r_t^{\prime})\delta(\rho^2)$ | the backward cone |
| $\mathcal{G}_{\mathrm{PJ}}$ | $G_{\mathrm{ret}}-G_{\mathrm{adv}}$ | solves the *homogeneous* equation; the commutator function |
| $G_F$ | $\frac{1}{4\pi^2}\frac{1}{\rho^2-i\epsilon}$ | symmetric in time; positive frequencies forward, negative backward |

The coefficient of $G_{\mathrm{inv}}$ is fixed by the distributional identity $\Delta_\Phi\rho^{2-d}=-(d-2)\frac{2\pi^{d/2}}{\Gamma(d/2)}\delta^{(d)}$ at $d=4$, giving $\Delta_\Phi\rho^{-2}=-4\pi^2\delta^{(4)}$; its Fourier transform is $\frac{1}{k_4^2+4\pi^2\nu_\Phi^2}$.

The light-cone delta resolves the quadratic form, $\delta(\rho^2)=\frac{1}{2R}[\delta(r_t^{\prime}-R)+\delta(r_t^{\prime}+R)]$ with Jacobian $|dg/dr_t^{\prime}|=2|r_t^{\prime}|=2R$ at either root, and the future step function selects the forward cone.

The Pauli–Jordan function is antisymmetric in time, supported on the full cone, and is the kernel of the equal-time commutator in the quantum theory; its vanishing outside the cone is the algebraic expression of microcausality. The Feynman kernel's Wick rotation to imaginary time is exactly $G_{\mathrm{inv}}$, and its $i\epsilon$ prescription is what makes it the natural object of the quantum theory.

### 4. The massive operator

Adding the mass term shifts the operator by a central scalar, $\Box_\Phi-4\pi^2\nu_m^2$ with $\nu_m=m$; in the $i r_t^{\prime}$ variables this is Helmholtz's operator $-\Delta_\Phi+4\pi^2\nu_m^2$, whose invariant fundamental solution is the four-dimensional Yukawa kernel

$$
G^{(1/(2\pi\nu_m))}_{\mathrm{inv}}(\tilde R_\Phi)=\frac{\nu_m}{2\pi\rho}\,\mathrm{Ki}_1(2\pi\rho\nu_m),\qquad (-\Delta_\Phi+4\pi^2\nu_m^2)G^{(1/(2\pi\nu_m))}_{\mathrm{inv}}=\delta^{(4)}(\tilde R_\Phi),
$$

with Fourier transform $\frac{1}{k_4^2+4\pi^2\vec\nu_\Phi^2+4\pi^2\nu_m^2}$. The short-distance behaviour is the massless kernel, $G^{(1/(2\pi\nu_m))}_{\mathrm{inv}}\to1/(4\pi^2\rho^2)$ as $2\pi\rho\nu_m\to0$, and the large-distance behaviour is exponentially damped. The mass shell is the symbol condition $\langle\tilde P_\Phi\rangle_{\natural}=-(\omega^2-4\pi^2\nu_\Phi^2)|_{\text{on shell}}=-4\pi^2\nu_m^2$: off shell the operator is invertible on the algebra, on shell the symbol is not.

### 5. The first-order kernel is biquaternion-valued

Since $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Box_\Phi$, the inverse of left multiplication by $\tilde\nabla_\Phi$ is $\tilde{G}_{\Phi,\tilde\nabla_\Phi}:=(\tilde\nabla_\Phi)^{\natural}G_{\Box_\Phi}\in\mathbb{B}_\Phi$, and $\tilde\nabla_\Phi\tilde{G}_{\Phi,\tilde\nabla_\Phi}=\Box_\Phi G_{\Box_\Phi}=-\delta^{(4)}$ — the same sign as the second-order kernel, but the result is not a scalar.

With $G_{\Box,\Phi}$ a real scalar kernel, $\tilde{G}_{\Phi,\tilde\nabla_\Phi}=e_t\partial/\partial R_tG_{\Box,\Phi}-\vec e_x\partial/\partial R_xG_{\Box,\Phi}-\vec e_y\partial/\partial R_yG_{\Box,\Phi}-\vec e_z\partial/\partial R_zG_{\Box,\Phi}$, and because $\partial/\partial R_tG_{\Box,\Phi}=-i\partial/\partial r_t^{\prime}G_{\Box,\Phi}$ is imaginary while the spatial derivatives are real, the kernel has an imaginary scalar part and a real vector part: $\tilde{G}_{\Phi,\tilde\nabla_\Phi}^{\flat}=\tilde{G}_{\Phi,\tilde\nabla_\Phi}$.

Three consequences are used by the companion articles. It transforms as a vector, $\tilde{G}_{\Phi,\tilde\nabla_\Phi}\mapsto\tilde UG_{\Phi,\tilde\nabla_\Phi}(\tilde U^{-1}\tilde R_\Phi\tilde U^{-*})\tilde U^*$, so $\tilde\nabla_\Phi\tilde{G}_{\Phi,\tilde\nabla_\Phi}=-\delta$ is preserved with the rotated gradient — which is what makes the Dirac operator's inverse covariant. It does not commute, $\tilde Q_1\tilde{G}_{\Phi,\tilde\nabla_\Phi}\neq\tilde{G}_{\Phi,\tilde\nabla_\Phi}\tilde Q_1$ for generic $\tilde Q_1$, in contrast with $G_{\Box,\Phi}$: the scalar kernel may be moved through any algebraic factor, the first-order kernel may not, and its order relative to a field is part of the equation. And the homogeneous first-order equation $\tilde\nabla_\Phi\tilde\Xi=0$ is the massless Dirac equation on the spinor module and the source-free Maxwell equation on the field strength.

### 6. What the checks establish

The Jacobian identity was checked by smearing $H_{\mathrm{hvs}}(r_t^{\prime})\delta(\rho^2)$ against a test function on a two-million-point mesh, the numerical value reproducing $\xi(R)/(2R)$ for three values of $R$ to three decimal places; the two radial identities $(\vec\nabla_\Phi g)^2=1$ and $2\vec\nabla_\Phi\frac1R\cdot\nabla g+\frac1R\Delta_\Phi g=0$, with $g=r_t^{\prime}-R$, hold off the origin and were verified to machine precision; and $\Box_\Phi[u(r_t^{\prime}-R)/(4\pi R)]$ evaluated by central differences at a generic off-origin point sits at the difference scheme's truncation error, below $10^{-8}$ for a step of the mesh used.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the coordinates in which the article's objects are printed.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. The d'Alembertian is the biquaternion norm of the gradient, central, and equal to the four-dimensional Euclidean Laplacian in the $i r_t^{\prime}$ coordinate.
2. Its inversion is therefore classical: $G_{\mathrm{inv}}=1/(4\pi^2\rho^2)$ with coefficient fixed by $\Delta_\Phi\rho^{-2}=-4\pi^2\delta^{(4)}$, and the causal kernels are boundary-condition selections of it, $G_{\mathrm{ret}}=\frac{1}{4\pi R}\delta(r_t^{\prime}-R)$ and its advanced partner.
3. Their difference is the Pauli–Jordan function solving the homogeneous equation, and the Feynman kernel $\frac{1}{4\pi^2(\rho^2-i\epsilon)}$ is its boundary-value combination whose Wick rotation is exactly the invariant kernel.
4. The mass term shifts the operator to Helmholtz's form with the Yukawa fundamental solution $\frac{\nu_m}{2\pi\rho}\mathrm{Ki}_1(2\pi\rho\nu_m)$, massless at short distance and exponentially damped at large distance.
5. The first-order kernel $(\tilde\nabla_\Phi)^{\natural}G$ is biquaternion-valued with an imaginary scalar part, transforms as a vector, and does not commute — the one genuinely biquaternionic object in the collection.

## One-Sentence Version

Because the biquaternionic d'Alembertian is the central norm of the gradient, its Green's functions are the standard ones of four-dimensional potential theory — invariant, retarded, advanced, Pauli–Jordan, Feynman and Yukawa — and only the first-order kernel, the one Dirac and Maxwell use, is a non-central biquaternion that transforms as a vector and refuses to commute.

## What This Simplification Omits

- The introduction's survey of which companion uses which equation, the self-adjointness discussion, the composition algebra in detail, the self-adjointness and symbol sign-convention subsections, the shifted-gradient section on the generalized Maxwell–Dirac equation and its non-central structural coefficient, the kernels-and-involutions section, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the gradient and its conjugate with both warnings; the composition and centrality, including the solution formula and the matched-sign remark; the definition of a Green's function and the translation-invariance remark; the kernel table in full; the distributional coefficient with $d=4$ and the Fourier transform; the light-cone delta with its Jacobian; the microcausality remark; the Feynman kernel's two properties; the massive operator with the Bessel kernel and both asymptotic behaviours; the mass-shell symbol condition; the first-order kernel's derivation, sector statement, vector transformation, non-commutation and homogeneous equations; and the numerical checks with the two-million-point mesh, machine precision and the $10^{-8}$ level.
