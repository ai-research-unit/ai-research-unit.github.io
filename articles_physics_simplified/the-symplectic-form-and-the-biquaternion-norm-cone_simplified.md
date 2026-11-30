# __The Symplectic Form and the Biquaternion Norm Cone (simplified)__

----> <a href="../articles_physics/the-symplectic-form-and-the-biquaternion-norm-cone.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Hermitian scalar pairing of the phase-space biquaternion $\vec Z=\vec q+i\vec p$ splits as $\mathrm{Sc}(\vec Z^{*}\vec W)=g(\vec Z,\vec W)+i\omega(\vec Z,\vec W)$ — Euclidean metric plus symplectic form — and the algebra's own $i$ is the Kähler $J$, while the biquaternion-norm cone is simultaneously the zero-divisor cone, the material light cone and the characteristic cone of $\Box_\Phi$.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $e_t=1$, $\vec e_\imath^{2}=-e_t$; $\vec q,\vec p$ pure real quaternions; $\vec Z=\vec q+i\vec p$ the phase-space biquaternion, $\vec Z^{*}=-\vec q+i\vec p$ its Hermitian conjugate; $\mathrm{Sc}$ the scalar part; $g$ the Euclidean metric, $\omega$ the symplectic form; $J$ the complex structure; $\varpi$ the symplectic potential; $\langle\cdot\rangle_{\natural}$ the holomorphic biquaternion norm; $\tilde R_\Phi=ir_t'e_t+\vec r$ a material four-vector; $\tilde P_\Phi=\frac{i\omega}{c}e_t+2\pi\vec\nu_\Phi$ a plane-wave biquaternion; $\Box_\Phi$ the d'Alembertian; $\vec S$ a pure real quaternion with $\lvert\vec S\rvert^{2}=S^{2}$; $\omega_{\mathrm S}$ the Souriau form; $c$ light speed.

## The Load-Bearing Ideas

### 1. The pairing splits into metric and symplectic form

For $\vec Z=\vec q+i\vec p$ and $\vec W=\vec r+i\vec s$, a direct computation gives $\mathrm{Sc}(\vec Z^{*}\vec W)=(\vec q\cdot\vec r+\vec p\cdot\vec s)+i(\vec q\cdot\vec s-\vec p\cdot\vec r)$, using $\mathrm{Sc}(\vec q_1\vec q_2)=-\vec q_1\cdot\vec q_2$ for pure real quaternions. So $g(\vec Z,\vec W)=\vec q\cdot\vec r+\vec p\cdot\vec s$ is symmetric and positive definite, vanishing only at the origin, and $\omega(\vec Z,\vec W)=\vec q\cdot\vec s-\vec p\cdot\vec r$ is antisymmetric and non-degenerate, equal to the standard $\omega=\sum_\imath dq_\imath\wedge dp_\imath$. The identity is therefore the statement that the symplectic form is the imaginary part of the Hermitian scalar pairing and the Euclidean metric its real part. The algebra's scalar imaginary acts as $i\vec Z=-\vec p+i\vec q$, exchanging configuration and momentum with a sign, and satisfies $g(i\vec Z,\vec W)=\omega(\vec Z,\vec W)$, $g(i\vec Z,i\vec W)=g(\vec Z,\vec W)$, $\omega(i\vec Z,i\vec W)=\omega(\vec Z,\vec W)$ — so $i$ is the Kähler $J$, and $(g,\omega,i)$ is a compatible Kähler triple; the complex structure the algebra carries intrinsically is the one the standard theory introduces by hand on $\mathbb{R}^{2n}$.

### 2. The symplectic potential and the two-form

From $\mathrm{Sc}(\vec Z^{*}d\vec Z)=\frac12 d\,g(\vec Z,\vec Z)+i(\vec q\cdot d\vec p-\vec p\cdot d\vec q)$, the potential is $\varpi=\frac12\mathrm{Im}\,\mathrm{Sc}(\vec Z^{*}d\vec Z)=\frac12(\vec q\cdot d\vec p-\vec p\cdot d\vec q)$ and $d\varpi=d\vec q\wedge d\vec p=\omega$. The action's boundary term $\varpi_{\mathrm{bdry}}=\mathrm{Sc}(\vec p^{\natural}d\vec q)=\vec p\cdot d\vec q$ is the canonical potential with the opposite sign: $\varpi-(-\varpi_{\mathrm{bdry}})=\frac12 d(\vec q\cdot\vec p)$, an exact form, so the symplectic form is unchanged — the biquaternion form of the standard freedom in the potential and the standard sign relating $p\,dq$ to $q\,dp$. The form is also the scalar part of a biquaternion two-form: $\mathrm{Sc}(d\vec Z\wedge d\vec Z^{*})=-2i\omega$, equivalently $\omega=\frac i2\mathrm{Sc}(d\vec Z\wedge d\vec Z^{*})$; and $d\vec Z\wedge d\vec Z=0$, since the quaternion units anticommute while the wedge is antisymmetric, so $d\vec Z$ is isotropic for the wedge.

### 3. The Poisson bracket from the same pairing

With the phase-space gradient $\tilde\nabla_\Phi f=\sum_\imath e_\imath(\partial f/\partial q_\imath+i\,\partial f/\partial p_\imath)$, $\mathrm{Sc}((\tilde\nabla_\Phi f)^{*}\tilde\nabla_\Phi g)$ has real part the metric contraction and imaginary part the bracket: $\{f,g\}=\mathrm{Im}\,\mathrm{Sc}((\tilde\nabla_\Phi f)^{*}\tilde\nabla_\Phi g)$. The conjugate must be the Hermitian one, not the quaternion conjugate alone: the gradient is a complex biquaternion, and conjugating only its quaternion structure would flip the relative sign between the two terms. The $\vec q,\vec p$ are already Darboux coordinates: $\omega$ is constant and the brackets are the canonical ones, $\{q_\imath,p_\jmath\}=\delta_{\imath\jmath}$.

### 4. The norm, its cone, and the three cones it is

The second canonical quadratic structure is the holomorphic norm $\langle\vec Z\rangle_{\natural}=\vec Z\vec Z^{\natural}=\sum_\imath Z_\imath^{2}$, which for pure-vector components is $Z_1^{2}+Z_2^{2}+Z_3^{2}$; unlike the Hermitian form it is a general plain bilinear form, $\langle\alpha\vec Z\rangle_{\natural}=\alpha^{2}\langle\vec Z\rangle_{\natural}$, with symmetric complex-valued polarization $\langle\vec Z,\vec W\rangle=\mathrm{Sc}(\vec Z\vec W^{\natural})=(\vec q\cdot\vec r-\vec p\cdot\vec s)+i(\vec q\cdot\vec s+\vec p\cdot\vec r)$. Its zero set is the complex cone $Z_1^{2}+Z_2^{2}+Z_3^{2}=0$, equivalently $\lvert\vec q\rvert^{2}-\lvert\vec p\rvert^{2}=0$ and $\vec q\cdot\vec p=0$: configuration and momentum magnitudes equal and the two vectors orthogonal, isotropic for the holomorphic form. Its points are exactly the zero divisors — the nonzero biquaternions whose norm vanishes are those for which some nonzero partner multiplies to zero. For a material four-vector, $\langle\tilde R_\Phi\rangle_{\natural}=-(r_t')^{2}+r_x^{2}+r_y^{2}+r_z^{2}$, the Minkowski interval, whose zero set is the light cone; the indefiniteness is not a convention of the conjugation but the signature $\natural$ fixes. For a plane-wave biquaternion, $\langle\tilde P_\Phi\rangle_{\natural}=-\omega^{2}/c^{2}+4\pi^{2}\nu_\Phi^{2}$, and its vanishing is the dispersion relation $\omega^{2}/c^{2}=4\pi^{2}\nu_\Phi^{2}$ of $\Box_\Phi\tilde\Xi=0$: the biquaternion-norm cone is the characteristic cone of the d'Alembertian.

### 5. The coadjoint orbit and what is structural

For a pure real quaternion with $\langle\vec S\rangle_{\natural}=\lvert\vec S\rvert^{2}=S^{2}$, the level sets are spheres of radius $S$, and the Souriau–Kirillov form is $\omega_{\mathrm S}=\frac1S\Omega_S$ with $\Omega_S=\frac{1}{2S}\varepsilon_{\imath\jmath\ell}S_i\,dS_j\wedge dS_\ell$ the area form; the division by $S$ is the Souriau normalisation. The norm enters twice: the orbits are its level sets, the symplectic form is the Souriau form on them, and its gradient is normal to them; the cone is the degenerate orbit at zero level. What is structural rather than familiar: the pairing splits as $g+i\omega$ with the split forced by Hermitian conjugation; $i$ is the Kähler $J$ identically; the symplectic form is the scalar part of a biquaternion two-form with $d\vec Z\wedge d\vec Z=0$; the Poisson bracket is the imaginary part of the same pairing on gradients; and the norm cone is at once zero-divisor cone, light cone and characteristic cone, the degenerate member of the orbit family. The symplectic form, its closedness and non-degeneracy, Darboux's theorem, the Hamiltonian vector field and the Kähler triple are standard symplectic geometry, cited as such.

## What the Article Does Not Claim

It does not claim the Hermitian pairing is a measurement postulate: it is read here as a phase-space metric and a symplectic form, and the article is classical throughout. It does not claim the symplectic form, Darboux's theorem or the Kähler triple as new; they are familiar, rewritten. It does not claim the cone is nondegenerate on the real-quaternion sector: there the norm is positive definite, as the companion article notes. It does not claim the overall sign of the d'Alembertian's symbol is meaningful: it is immaterial for the kernel.

## Five-Sentence Summary

1. The Hermitian scalar pairing of the phase-space biquaternion has Euclidean metric as real part and symplectic form as imaginary part.
2. The algebra's $i$ is the Kähler $J$, so the algebra carries the compatible triple intrinsically.
3. The symplectic potential is the imaginary part of $\mathrm{Sc}(\vec Z^{*}d\vec Z)$, differing from the action's boundary term by an exact form, and the form is the scalar part of a biquaternion two-form.
4. The Poisson bracket is the imaginary part of the same pairing on phase-space gradients.
5. The holomorphic norm's cone is the zero-divisor cone, the material light cone, the characteristic cone of the d'Alembertian, and the degenerate coadjoint orbit.

## One-Sentence Version

The one Hermitian pairing of the phase-space biquaternion yields both the Euclidean metric and the symplectic form, whose algebra's $i$ is the Kähler structure, while the holomorphic norm's cone is at once the zero-divisor cone, the light cone and the characteristic cone of the wave operator.

## What This Simplification Omits

- The standard symplectic-structure recap; the companion-article list; the notation table and further reading; the summary's itemised restatement.

Kept: the claim; the symbol list; the pairing identity and its two forms; the Kähler relations; the potential, its relation to the boundary term, and the two-form identity; the isotropic wedge; the Poisson bracket and the Hermitian-conjugate caveat; the holomorphic norm, its polarization and cone; the zero-divisor, light-cone and characteristic-cone identifications; the coadjoint orbit and the structural list; every non-claim.
