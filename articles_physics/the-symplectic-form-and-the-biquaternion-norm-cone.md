# __The Symplectic Form and the Biquaternion Norm Cone__

----> <a href="../articles_physics_simplified/the-symplectic-form-and-the-biquaternion-norm-cone_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Hamiltonian mechanics is symplectic geometry. The phase space carries a closed, non-degenerate two-form $\omega$, the Hamiltonian vector field of a function $f$ is defined by $\omega(X_f,\,\cdot\,)=df$, and the Poisson bracket is $\{f,g\}=\omega(X_f,X_g)$. When the phase space is linear and the form is constant, the same data can be presented as a triple: a positive-definite metric $g$, an antisymmetric form $\omega$, and a complex structure $J$ compatible with both, with $g(JQ_x,JQ_y)=g(Q_x,Q_y)$ and $\omega(Q_x,Q_y)=g(JQ_x,Q_y)$. This is the **Kähler** presentation, and it is the one the biquaternion algebra reproduces.

The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ carries two canonical quadratic structures: the **Hermitian form** $\vec Z^{*}\vec W$ with its scalar part $\mathrm{Sc}(\vec Z^{*}\vec W)$, and the **holomorphic biquaternion norm** $\langle\vec Z\rangle_{\natural} = \langle\vec Z,\vec Z\rangle_{\natural}=\vec Z\vec Z^{\natural}=\sum_{\imath} Z_{\imath}^2$. The first is positive definite; the second is a general plain bilinear form whose vanishing set is a complex cone — the **biquaternion-norm cone**. The thesis of this article is that these two structures are the two faces of one object:

1. The Hermitian pairing, read on the phase-space biquaternion $\vec Z=\vec q+i\vec p$, has a real part that is the Euclidean metric $g$ and an imaginary part that is the symplectic form $\omega$. The algebra's complex structure $i$ is the Kähler $J$.
2. The holomorphic biquaternion norm is the symmetric general plain bilinear form of the same complex structure; its isotropic cone is the biquaternion-norm cone. On the material sector that cone is the light cone, and it is the characteristic cone of the d'Alembertian.
3. On the coadjoint orbit of the companion articles, the symplectic form is the Souriau form and the orbit is a level set of the biquaternion norm; the cone is the degenerate orbit at zero level.

The article is classical throughout. The Hermitian pairing is the form that the companion articles on $\mathbb{B}_{\Psi}$ write as the Born pairing; here it is read as a phase-space metric and a symplectic form, and no measurement postulate is involved. No commutator appears.

The conventions are those of the read list. The algebra is $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_{\imath}^2=-e_t$, $\vec e_{\imath} \vec e_{\jmath}=-\delta_{\imath\jmath}e_t+\varepsilon_{\imath\jmath k}\vec e_{\imath}$; $i$ is central with $i^2=-1$; conjugations are ${}^{\natural}$ (quaternion), $\bar{\cdot}$ (complex), and ${}^{*}=({}^{\natural})^{\,*}$ (Hermitian); $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ are the anti-Hermitian and Hermitian sectors. The phase-space biquaternion is $\vec Z=\vec q+i\vec p$ with $\vec q,\vec p$ pure real quaternions, identified with a point of the six-dimensional real phase space; the biquaternion norm is $\langle\tilde Q\rangle_{\natural} = \langle\tilde Q,\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$. The material interval is $\langle\tilde Q\rangle_\natural$ with $Q_t=i q'_t$, and the d'Alembertian of the series is $\Box_\Phi=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2$.

The companion articles are:
- Companion article *The Lagrangian and Hamiltonian Mechanics*, for the phase-space biquaternion and the Poisson bracket.
- Companion article *The Non-Quantum Limit of the Action Principle and the Lagrangian*, for the symplectic potential as the boundary term of the action.
- Companion article *Similitudes Between Biquaternion Rotors and Hamiltonian Flow*, for the coadjoint orbit and the Souriau form.
- Companion article *Four-Vectors and the Interval*, for the biquaternion norm, the four-vector, and the light cone.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the complex structure of the carrier, the central $i$ as the compatible $J$, and the forms it fixes | [The Complex Structure $J$ of the Biquaternion Carrier](../articles_maths/the-complex-structure-j-of-the-biquaternion-carrier.html) |
| the standard Hermitian and standard bilinear forms on the carrier and their comparison | [The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier](../articles_maths/the-standard-hermitian-and-bilinear-forms-on-the-biquaternion-carrier.html) |
| the four forms, their Gram matrices, their inertias and their null sets | [Comparison of the Four Products, Their Forms and Their Halves](../articles_maths/comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the general plain bilinear product, its symmetric form and the algebra as a JB-algebra | [The Plain Bilinear Product](../articles_maths/the-plain-bilinear-product.html) |
| the algebraic norm of the quaternionic bilinear product, the zero-divisor cone and its level sets | [The Algebraic Norm of the Quaternionic Bilinear Product](../articles_maths/the-algebraic-norm-of-the-quaternionic-bilinear-product.html) |
| the Hermitian and the anti-Hermitian subspaces, the two planes and their forms | [The Hermitian Subspace and the Anti-Hermitian Subspace](../articles_maths/the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the zero-divisor cone as a topological object: apex, link, dimension, contractibility | [The Topology of the Zero-Divisor Cone](../articles_maths/the-topology-of-the-zero-divisor-cone.html) |

## The Standard Symplectic Structure

A **symplectic vector space** is a real vector space $V$ with a bilinear form $\omega$ that is antisymmetric, $\omega(Q_x,Q_y)=-\omega(Q_y,Q_x)$, and non-degenerate, $\omega(Q_x,Q_y)=0$ for all $Q_y$ implies $Q_x=0$. In canonical coordinates $(\vec q,\vec p)$ on $V=\mathbb{R}^{2n}$ the standard form is

$$
\omega=\sum_{k=1}^{n}dq_{\imath}\wedge dp_{\imath} ,
$$

so that $\omega(Q_x,Q_y)=\sum_{\imath\in\{x,y,z\}}(q_{\imath}^{(1)} p_{\imath}^{(2)}-p_{\imath}^{(1)} q_{\imath}^{(2)})$ on component vectors. The **Hamiltonian vector field** of a function $f$ is defined by

$$
\omega(X_f,\,\cdot\,)=df,\qquad\text{that is}\qquad X_f=\sum_{\imath\in\{x,y,z\}}\left(\frac{\partial f}{\partial p_{\imath}}\frac{\partial}{\partial q_{\imath}}-\frac{\partial f}{\partial q_{\imath}}\frac{\partial}{\partial p_{\imath}}\right),
$$

and the **Poisson bracket** is

$$
\{f,g\}=\omega(X_f,X_g)=\sum_{\imath\in\{x,y,z\}}\left(\frac{\partial f}{\partial q_{\imath}}\frac{\partial g}{\partial p_{\imath}}-\frac{\partial f}{\partial p_{\imath}}\frac{\partial g}{\partial q_{\imath}}\right).
$$

The form $\omega$ is closed ($d\omega=0$, trivially for a constant form), and **Darboux's theorem** states that any symplectic form can be brought to the constant form above by a change of coordinates, so there are no local invariants beyond the dimension.

A **Kähler structure** on $(V,\omega)$ is a pair $(g,J)$ with $g$ a positive-definite symmetric bilinear form and $J$ a complex structure, $J^2=-\mathrm{id}$, such that

$$
g(JQ_x,JQ_y)=g(Q_x,Q_y),\qquad \omega(Q_x,Q_y)=g(JQ_x,Q_y).
$$

In that case $\omega(JQ_x,JQ_y)=\omega(Q_x,Q_y)$, and $(g,\omega,J)$ is called a compatible triple. The standard example on $\mathbb{R}^{2n}$ is the Euclidean metric $g(Q_x,Q_y)=\sum_{\imath\in\{x,y,z\}}(q_{\imath}^{(1)}q_{\imath}^{(2)}+p_{\imath}^{(1)}p_{\imath}^{(2)})$ with the block matrix $J$ sending $q_{\imath}\mapsto p_{\imath}$, $p_{\imath}\mapsto -q_{\imath}$. The biquaternion algebra realizes exactly this triple with $J$ equal to its own complex structure $i$.

## The Hermitian Pairing of the Phase-Space Biquaternion

### The Identity

Let $\vec q,\vec p$ be pure real quaternions and form

$$
\vec Z=\vec q+i\vec p\in\mathbb{B}.
$$

The Hermitian conjugate of $\vec Z$ is

$$
\vec Z^{*}=-\vec q+i\vec p,
$$

since $\vec q^{*}=-\vec q$ and $(i\vec p)^{*}=i\vec p$ for pure real $\vec q,\vec p$. For a second phase-space biquaternion $\vec W=\vec r+i\vec s$, a direct computation of the scalar part gives the central identity of the article,

$$
\boxed{\;\mathrm{Sc}\!\left(\vec Z^{*}\vec W\right)
=\bigl(\vec q\cdot\vec r+\vec p\cdot\vec s\bigr)
+i\bigl(\vec q\cdot\vec s-\vec p\cdot\vec r\bigr)\;}.
$$

The real part is the Euclidean pairing of the two phase-space points, and the imaginary part is an antisymmetric pairing. Both statements follow from $\mathrm{Sc}(\vec q_1\vec q_2)=-\vec q_1\cdot\vec q_2$ for pure real quaternions, applied term by term.

### The Metric and the Symplectic Form

Define the two real bilinear forms

$$
g(\vec Z,\vec W)=\mathrm{Re}\,\mathrm{Sc}\!\left(\vec Z^{*}\vec W\right)=\vec q\cdot\vec r+\vec p\cdot\vec s,
$$

$$
\omega(\vec Z,\vec W)=\mathrm{Im}\,\mathrm{Sc}\!\left(\vec Z^{*}\vec W\right)=\vec q\cdot\vec s-\vec p\cdot\vec r .
$$

The form $g$ is symmetric and positive definite: $g(\vec Z,\vec Z)=|\vec q|^2+|\vec p|^2$, the Euclidean norm of the phase-space point, vanishing only at the origin. The form $\omega$ is antisymmetric, because exchanging $\vec Z$ and $\vec W$ exchanges $\vec q\cdot\vec s$ with $\vec r\cdot\vec p=\vec p\cdot\vec r$ and reverses the sign; and it is non-degenerate, since $\omega(\vec Z,\vec W)=0$ for all $\vec W$ forces $\vec q=\vec p=0$. As a two-form in coordinates,

$$
\omega=\sum_{\imath=1}^{3}dq_{\imath}\wedge dp_{\imath} ,
$$

which is the standard symplectic form. The identity above is therefore the statement that **the symplectic form is the imaginary part of the Hermitian scalar pairing, and the Euclidean metric is its real part.**

### The Complex Structure

The algebra's scalar imaginary $i$ acts on $\vec Z$ by

$$
i\vec Z=-\vec p+i\vec q,
$$

exchanging the configuration and the momentum (with a sign). Using the two forms, one checks

$$
g(i\vec Z,\vec W)=\omega(\vec Z,\vec W),\qquad
g(i\vec Z,i\vec W)=g(\vec Z,\vec W),\qquad
\omega(i\vec Z,i\vec W)=\omega(\vec Z,\vec W).
$$

The first is the compatibility relation $\omega(\vec Z,\vec W)=g(J\vec Z,\vec W)$ with $J=i$; the second says that $i$ is an isometry of $g$; the third follows from the other two. Hence

$$
\boxed{\;\text{the algebra's complex structure } i \text{ is the Kähler } J\;}
$$

and $(g,\omega,i)$ is a compatible Kähler triple on the real phase-space module. The complex structure that the algebra carries intrinsically is the same object that the standard theory introduces by hand on $\mathbb{R}^{2n}$.

## The Symplectic Potential and the Biquaternion Two-Form

### The Potential

The **symplectic potential** is the one-form whose exterior derivative is $\omega$. From the identity above, the natural biquaternion expression is the imaginary part of $\mathrm{Sc}(\vec Z^{*} d\vec Z)$:

$$
\mathrm{Sc}\!\left(\vec Z^{*} d\vec Z\right)
=\tfrac{1}{2}\,d\,g(\vec Z,\vec Z)+i\left(\vec q\cdot d\vec p-\vec p\cdot d\vec q\right).
$$

Taking the imaginary part and defining

$$
\varpi=\tfrac{1}{2}\,\mathrm{Im}\,\mathrm{Sc}\!\left(\vec Z^{*} d\vec Z\right)
=\tfrac{1}{2}\left(\vec q\cdot d\vec p-\vec p\cdot d\vec q\right),
$$

one finds

$$
d\varpi=\tfrac{1}{2}\left(d\vec q\wedge d\vec p-d\vec p\wedge d\vec q\right)
=d\vec q\wedge d\vec p=\omega .
$$

The boundary term of the action of the preceding article, $\varpi_{\mathrm{bdry}}=\mathrm{Sc}(\vec p^{\natural}\,d\vec q)=\vec p\cdot d\vec q$, is the canonical potential in the same sense but with the opposite sign: $d\varpi_{\mathrm{bdry}}=d\vec p\wedge d\vec q=-\omega$, so it is $-\varpi_{\mathrm{bdry}}$, not $\varpi_{\mathrm{bdry}}$, that is a potential for the same $\omega$ as $\varpi$. Comparing the two potentials for $\omega$,

$$
\varpi-\left(-\varpi_{\mathrm{bdry}}\right)
=\tfrac{1}{2}\left(\vec q\cdot d\vec p-\vec p\cdot d\vec q\right)+\vec p\cdot d\vec q
=\tfrac{1}{2}\,d(\vec q\cdot\vec p),
$$

so they differ by the exact form $\tfrac12 d(\vec q\cdot\vec p)$, and the symplectic form is unchanged. This is the biquaternion form of the standard freedom in the symplectic potential, together with the standard sign that relates $p\,dq$ to $dq\wedge dp$; the sign is fixed once and for all here, so that the $\omega$ used below is the one whose brackets are the canonical ones of the preceding articles.

### The Two-Form Identity

The symplectic form can also be written as the scalar part of a biquaternion two-form. Computing

$$
\mathrm{Sc}\!\left(d\vec Z\wedge d\vec Z^{*}\right),
\qquad d\vec Z=\sum_{\imath}(dq_{\imath}+i\,dp_{\imath})\,\vec e_{\imath},\qquad
d\vec Z^{*}=-\sum_{\imath}(dq_{\imath}-i\,dp_{\imath})\,\vec e_{\imath} ,
$$

and using the antisymmetry of the wedge together with the anticommutativity of the quaternion units, the only terms that survive are the scalar ones, and they give

$$
\boxed{\;\mathrm{Sc}\!\left(d\vec Z\wedge d\vec Z^{*}\right)=-2i\,\omega\;}
\qquad\text{equivalently}\qquad
\omega=\frac{i}{2}\,\mathrm{Sc}\!\left(d\vec Z\wedge d\vec Z^{*}\right).
$$

The computation is one line in the one-degree-of-freedom case, where $\vec Z=(q+ip)\vec e_x$ and

$$
d\vec Z\wedge d\vec Z^{*}
=(dq+i\,dp)\wedge(-dq+i\,dp)\,\vec e_x^2
=\bigl(2i\,dq\wedge dp\bigr)(-e_t)
=-2i\,dq\wedge dp\,e_t ,
$$

and the general case follows from the same cancellation of the non-scalar terms. A companion identity is worth recording: the wedge of $\,d\vec Z$ with itself vanishes,

$$
d\vec Z\wedge d\vec Z=0 ,
$$

because the quaternion units anticommute while the wedge is antisymmetric, so the terms with distinct indices cancel pairwise and the terms with equal indices vanish. The one-form $d\vec Z$ is **isotropic** for the wedge product; it is the biquaternion form of the statement that a complex coordinate differential is closed under the wedge.

### The Poisson Bracket from the Pairing

The same Hermitian pairing that gives $g$ and $\omega$ gives the Poisson bracket directly. For a real function $f(\vec q,\vec p)$ define the **phase-space biquaternion gradient**

$$
\tilde\nabla_\Phi f=\sum_{\imath\in\{t,x,y,z\}}e_{\imath}\left(\frac{\partial f}{\partial q_{\imath}}+i\frac{\partial f}{\partial p_{\imath}}\right).
$$

Then

$$
\mathrm{Sc}\!\left((\tilde\nabla_\Phi f)^{*}\,\tilde\nabla_\Phi g\right)
=\sum_{\imath}\left(\frac{\partial f}{\partial q_{\imath}}\frac{\partial g}{\partial q_{\imath}}
+\frac{\partial f}{\partial p_{\imath}}\frac{\partial g}{\partial p_{\imath}}\right)
+i\sum_{\imath}\left(\frac{\partial f}{\partial q_{\imath}}\frac{\partial g}{\partial p_{\imath}}
-\frac{\partial f}{\partial p_{\imath}}\frac{\partial g}{\partial q_{\imath}}\right),
$$

whose imaginary part is the Poisson bracket:

$$
\boxed{\;\{f,g\}=\mathrm{Im}\,\mathrm{Sc}\!\left((\tilde\nabla_\Phi f)^{*}\,\tilde\nabla_\Phi g\right)\;}.
$$

The conjugate here must be the **Hermitian** one, $(\tilde\nabla_\Phi f)^{*}$, and not the quaternion conjugate alone: the gradient is a complex biquaternion, and conjugating only its quaternion structure would flip the relative sign between the two terms of the real part and symmetrise the imaginary part. With the Hermitian conjugate the real part is the positive-definite metric pairing of the two gradients and the imaginary part is the antisymmetric symplectic pairing. The bracket is thus the imaginary part of the same Hermitian pairing, evaluated on gradients, and the identity displays the Kähler structure in the bracket itself: the metric and the bracket are two projections of one complex pairing. This is verified directly on the canonical functions, where $\tilde\nabla_\Phi q_{\imath}=e_{\imath}$ and $\tilde\nabla_\Phi p_{\imath}=ie_{\imath}$, giving $\{q_{\imath},p_{\jmath}\}=\delta_{\imath\jmath}$.

## The Biquaternion Norm and Its Cone

The vanishing set of this norm is the null cone, and in the potency vocabulary it is the scaled idempotent stratum together with the nilpotent one; on either real slice only the first survives away from the apex.

### The Holomorphic Form

The Hermitian form of the previous section is one of two canonical quadratic structures. The other is the **biquaternion norm**

$$
\langle\vec Z\rangle_{\natural} = \langle\vec Z,\vec Z\rangle_{\natural}=\vec Z\vec Z^{\natural}=\sum_{\imath\in\{t,x,y,z\}}Z_{\imath}^2 ,
$$

where $Z_{\imath}$ are the $\mathbb{C}$-coefficients in the basis $e_{\imath}$. For the phase-space biquaternion with pure-vector components this is

$$
\langle\vec Z\rangle_{\natural}=Z_1^2+Z_2^2+Z_3^2 .
$$

Unlike the Hermitian form, $\langle\cdot,\cdot\rangle_{\natural}$ is **holomorphic**: it is a general plain bilinear form, $\langle\alpha\vec Z\rangle_{\natural}=\alpha^2\langle\vec Z\rangle_{\natural}$ for complex $\alpha$, and its polarization is the symmetric bilinear form

$$
\langle\vec Z,\vec W\rangle=\mathrm{Sc}\!\left(\vec Z\vec W^{\natural}\right)
=\bigl(\vec q\cdot\vec r-\vec p\cdot\vec s\bigr)
+i\bigl(\vec q\cdot\vec s+\vec p\cdot\vec r\bigr),
$$

which is symmetric, $\langle\vec Z,\vec W\rangle=\langle\vec W,\vec Z\rangle$, and complex-valued. The Hermitian pairing and the holomorphic form are the two natural pairings of a complex structure: the first is sesquilinear and positive definite, the second is bilinear and isotropic.

### The Cone

The **biquaternion-norm cone** is the zero set

$$
\langle\vec Z\rangle_{\natural}=0 .
$$

For the pure-vector phase-space biquaternion it is the complex cone

$$
Z_1^2+Z_2^2+Z_3^2=0 ,
$$

equivalently, separating real and imaginary parts,

$$
|\vec q|^2-|\vec p|^2=0,\qquad \vec q\cdot\vec p=0 .
$$

The cone is the locus where the configuration and momentum magnitudes are equal and the two vectors are orthogonal; it is isotropic for the holomorphic form, $\langle\vec Z,\vec Z\rangle=\langle\vec Z\rangle_{\natural}=0$. Two remarks are needed. First, the condition equates the magnitudes of $\vec q$ and $\vec p$, which carry different physical dimensions unless a scale is fixed; the cone is therefore a statement about the complexified phase space after a symplectic normalization, and it is not by itself a physically invariant locus. Second, the cone meets the real phase space $\vec q,\vec p$ real only at $\vec Z=0$: the general plain bilinear form is definite there, and its real zero set is a single point. The cone is a genuinely complex object.

The algebra's reason for caring about the cone is that its points are the **zero divisors**: the biquaternions with $\langle\tilde Q\rangle_{\natural} = \langle\tilde Q,\tilde Q\rangle_{\natural}=0$ are exactly the elements $\tilde Q\neq0$ for which multiplication by $\tilde Q$ is not invertible, so the biquaternion norm's cone is the singular locus of the algebra's product. This is the same cone that the companion articles identify as the boundary of the idempotent (state) manifold in $\mathbb{B}_{\Psi}$ and as the light cone of the material sector.

### The Material Light Cone

The cone becomes physical when the scalar coordinate is imaginary. For a material-sector four-vector $\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z\in\mathbb{B}_{\Phi}$,

$$
\boxed{\;\langle\tilde R_\Phi\rangle_{\natural}=(i r'_t)^2+r_x^2+r_y^2+r_z^2=-{r'_{t}}^2+r_x^2+r_y^2+r_z^2\;},
$$

which is the Minkowski interval; its zero set $\langle\tilde R_\Phi\rangle_{\natural}=0$ is the **light cone**. The indefiniteness is not a convention of the conjugation. $\natural$ fixes the centre and reverses the vector part, so $\tilde R_\Phi^{\natural}=i r'_t\,e_t-\vec r\neq-\tilde R_\Phi$ although $\tilde R_\Phi$ is anti-Hermitian; the sign comes from the single factor $i^2=-e_t$ in the scalar coefficient, and from nothing else. So the light cone is the real slice of the biquaternion-norm cone, obtained by taking the scalar coefficient of the phase-space biquaternion to be purely imaginary rather than real. The indefiniteness of the Minkowski form and the definiteness of the Euclidean phase-space form are the same ambiguity of the biquaternion norm under a complex rotation of its scalar direction.

The same computation identifies the characteristic cone of the d'Alembertian. For a plane-wave biquaternion $\tilde P_{\Phi}=i\omega e_t+2\pi\vec\nu_\Phi$, the biquaternion norm is

$$
\boxed{\;\langle\tilde P_{\Phi}\rangle_{\natural}=-\omega^2+4\pi^{2}\nu_{\Phi}^{2}\;},
$$

and $\langle\tilde P_{\Phi}\rangle_{\natural}=0$ is the dispersion relation $\omega^2=4\pi^{2}\nu_{\Phi}^{2}$ of the wave equation $\Box_\Phi\tilde{Ξ}=0$. On a plane wave of frequency $\omega$ and wave vector $\vec\nu_\Phi$, whose wave biquaternion is $\tilde P_{\Phi}=i\omega e_t+2\pi\vec\nu_\Phi$, the operator $\Box_\Phi=\partial^2/\partial R_t^2+\Delta_\Phi$ acts as the eigenvalue

$$
(iK_0)^2+(2\pi i\vec\nu_\Phi)^2
=-\left(K_0^2+4\pi^{2}\nu_{\Phi}^{2}\right)=-\langle\tilde P_{\Phi}\rangle_{\natural}=\omega^2-4\pi^{2}\nu_{\Phi}^{2},
\qquad K_0=i\omega,
$$

so $\Box_\Phi\tilde{Ξ}=0$ is exactly $\langle\tilde P_{\Phi}\rangle_{\natural}=0$; the overall sign of the symbol is immaterial for the kernel, and the **biquaternion-norm cone is the characteristic cone of the d'Alembertian.** The cone is thus at once the zero-divisor cone of the algebra, the light cone of the material sector, and the wave cone of the field equation.

## The Coadjoint Orbit and the Biquaternion-Norm Level Sets

The biquaternion norm's level sets carry the symplectic structure in the case the companion articles develop. Let $\vec S\in\mathbb{B}_{H}\cap\mathbb{B}_{\Phi}$ be a pure real quaternion, and consider the level sets

$$
\langle\vec S\rangle_{\natural}=|\vec S|^2=S^2 .
$$

These are the spheres of radius $S$ in the three-dimensional space of pure real quaternions. On a sphere, the **Souriau–Kirillov form** is

$$
\omega_{\mathrm{S}}
=\frac{1}{S}\,\Omega_S,
\qquad
\Omega_S=\frac{1}{2S}\,\varepsilon_{\imath\jmath\ell}S_i\,dS_j\wedge dS_{\imath} ,
$$

where $\Omega_S$ is the area form of the sphere of radius $S$ (the sum over $i,j,k$ is unrestricted; the explicit $\tfrac12$ is what makes the expression the area form rather than twice it). The division by $S$ is the Souriau normalization: it is fixed by requiring that the inverse form give the bracket $\{S_i,S_j\}=\varepsilon_{\imath\jmath\ell}S_{\imath}$ of the companion article, and it is checked at once at the north pole, where $\omega_{\mathrm S}=S^{-1}dS_1\wedge dS_2$ and the bracket reads $\{S_1,S_2\}=S_3=S$. The form is non-degenerate on the sphere and closed. The Hamiltonian flow generated by $H=2\vec G\cdot\vec S$ is the rotor conjugation $\vec S\mapsto \exp(r'_t\vec G)\vec S\,\exp(-r'_t\vec G)$, as the companion article *Similitudes Between Biquaternion Rotors and Hamiltonian Flow* establishes, with $\{S_i,S_j\}=\varepsilon_{\imath\jmath\ell}S_{\imath}$.

The biquaternion norm enters in two ways. First, the orbits are the level sets of $\langle\cdot,\cdot\rangle_{\natural}$; the symplectic form is the Souriau form on those level sets, and the biquaternion norm's gradient is normal to them. Second, the level $S=0$ is the **degenerate orbit**: the sphere shrinks to a point, the area form collapses, and $\langle\vec S\rangle_{\natural}=0$ is exactly the biquaternion-norm cone. The cone is therefore the singular (zero-radius) member of the family of coadjoint orbits on which the symplectic form lives. On the cone the form degenerates, and the algebra's product degenerates with it; away from the cone the orbifold of level sets carries a non-degenerate symplectic form. This is the precise sense in which the symplectic form and the biquaternion-norm cone are two aspects of one structure.

## Darboux Coordinates and the Canonical Frame

In the biquaternion phase space the coordinates $\vec q,\vec p$ are already Darboux coordinates: the form $\omega=\sum_{\imath} dq_{\imath}\wedge dp_{\imath}$ is constant, and the Poisson brackets are the canonical ones, $\{q_{\imath},p_{\jmath}\}=\delta_{\imath\jmath}$. A rotor conjugation $\vec Z\mapsto\tilde u\vec Z\tilde u^{*}$ with $\langle\tilde u\rangle_{\natural}=e_t$, restricted to the phase space, is a rotation of the phase-space coordinates; it preserves $\langle\cdot,\cdot\rangle_{\natural}$ and $g$ and, when it acts as an algebra automorphism commuting with $i$, it preserves $\omega$ as well. The cubic terms that would obstruct Darboux coordinates in a curved symplectic manifold are absent here because the phase space is linear; the only non-triviality is the noncommutativity of the quaternion product, which affects the interpretation of the coordinates but not the constancy of the form.

A point worth stating precisely: the phase-space biquaternion $\vec Z=\vec q+i\vec p$ is a complexification of the phase-space point, and the symplectic form is the imaginary part of the Hermitian pairing on that complexification. The complexification is not an extra structure added to mechanics; it is the algebra's own complex structure, the same $i$ that appears in the sector decomposition $\mathbb{B}=\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi}$ and that exchanges the sectors.

## What Is Structural and What Is Familiar

The material of this article divides as follows.

**Familiar, rewritten.** The symplectic form, its closedness and non-degeneracy, Darboux's theorem, the Hamiltonian vector field, the Poisson bracket, and the Kähler triple $(g,\omega,J)$ are standard symplectic geometry, cited as such. The coadjoint-orbit picture and the Souriau form are standard; the rotor realization is the companion article's subject.

**Structurally the algebra's.**

1. The Hermitian pairing's scalar part splits as $g+i\omega$: the metric and the symplectic form are the real and imaginary parts of one complex pairing. The algebra carries the pairing; the split is forced by the Hermitian conjugation.
2. The algebra's complex structure $i$ is the Kähler $J$; it satisfies $g(i\vec Z,\vec W)=\omega(\vec Z,\vec W)$ and $g(i\vec Z,i\vec W)=g(\vec Z,\vec W)$ identically.
3. The symplectic form is the scalar part of a biquaternion two-form: $\omega=\frac{i}{2}\mathrm{Sc}(d\vec Z\wedge d\vec Z^{*})$, and $d\vec Z\wedge d\vec Z=0$.
4. The Poisson bracket is the imaginary part of the same pairing on gradients: $\{f,g\}=\mathrm{Im}\,\mathrm{Sc}((\tilde\nabla_\Phi f)^{*}\tilde\nabla_\Phi g)$.
5. The biquaternion-norm cone is simultaneously the zero-divisor cone of the algebra, the light cone of the material sector, and the characteristic cone of $\Box_\Phi$; and it is the degenerate member of the family of coadjoint orbits.

## Summary

The symplectic form and the biquaternion-norm cone are the two canonical quadratic structures of the biquaternion algebra, and this article relates them.

- For the phase-space biquaternion $\vec Z=\vec q+i\vec p$, the Hermitian scalar pairing satisfies $\mathrm{Sc}(\vec Z^{*}\vec W)=g(\vec Z,\vec W)+i\omega(\vec Z,\vec W)$, with $g$ the Euclidean metric of phase space and $\omega$ the symplectic form $\omega=\sum_{\imath} dq_{\imath}\wedge dp_{\imath}$.
- The algebra's complex structure $i$ is the Kähler $J$: $g(i\vec Z,\vec W)=\omega(\vec Z,\vec W)$ and $g(i\vec Z,i\vec W)=g(\vec Z,\vec W)$.
- The symplectic potential is $\varpi=\frac12\mathrm{Im}\,\mathrm{Sc}(\vec Z^{*} d\vec Z)$, with $d\varpi=\omega$; equivalently $\omega=\frac{i}{2}\mathrm{Sc}(d\vec Z\wedge d\vec Z^{*})$, while $d\vec Z\wedge d\vec Z=0$.
- The Poisson bracket is the imaginary part of the same pairing: $\{f,g\}=\mathrm{Im}\,\mathrm{Sc}((\tilde\nabla_\Phi f)^{*}\tilde\nabla_\Phi g)$ with $\tilde\nabla_\Phi f=\sum_{\imath} e_{\imath}(\partial/\partial q_{\imath}\,f+i\partial/\partial p_{\imath}\,f)$.
- The holomorphic companion of the Hermitian pairing is the biquaternion norm $\langle\vec Z\rangle_{\natural} = \langle\vec Z,\vec Z\rangle_{\natural}=\sum_{\imath} Z_{\imath}^2$, whose zero set is the biquaternion-norm cone. On the material sector the cone is the light cone $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural}=0$ and the characteristic cone $\langle\tilde P_{\Phi}\rangle_{\natural}=0$ of the d'Alembertian; in the algebra it is the zero-divisor cone; on the coadjoint orbit it is the degenerate level $S=0$ of a family whose non-degenerate members carry the Souriau form.

The symplectic form is the antisymmetric (imaginary) part of one Hermitian pairing, the metric is its symmetric (real) part, the algebra's complex structure is the compatible $J$, and the biquaternion-norm cone is the isotropic cone of the holomorphic form of the same complex structure. Nothing in this article is quantum: the Hermitian pairing is read as a classical phase-space form, and the cone is the classical light and wave cone.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec Z=\vec q+i\vec p$ | Phase-space biquaternion |
| $\vec Z^{*}=-\vec q+i\vec p$ | Hermitian conjugate for pure real $\vec q,\vec p$ |
| $\mathrm{Sc}(\vec Z^{*}\vec W)$ | Hermitian scalar pairing |
| $g(\vec Z,\vec W)=\vec q\cdot\vec r+\vec p\cdot\vec s$ | Euclidean metric of phase space |
| $\omega(\vec Z,\vec W)=\vec q\cdot\vec s-\vec p\cdot\vec r$ | Symplectic form, $\omega=\sum_{\imath} dq_{\imath}\wedge dp_{\imath}$ |
| $i$ | Central scalar imaginary; the Kähler $J$ |
| $\varpi=\frac12\mathrm{Im}\,\mathrm{Sc}(\vec Z^{*} d\vec Z)$ | Symplectic potential, $d\varpi=\omega$ |
| $\langle\tilde Q\rangle_{\natural} = \langle\tilde Q,\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_{\imath} Q_{\imath}^2$ | Biquaternion norm (holomorphic) |
| $\langle\vec Z,\vec W\rangle=\mathrm{Sc}(\vec Z\vec W^{\natural}) = \langle\vec Z,\vec W\rangle_{\natural}$ | Symmetric general plain bilinear form of $\langle\cdot,\cdot\rangle_{\natural}$ |
| $\langle\tilde R_\Phi\rangle_{\natural}=0$, $\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Light cone of the material sector |
| $\langle\tilde P_{\Phi}\rangle_{\natural}=0$, $\tilde P_{\Phi}=i\omega e_t+2\pi\vec\nu_\Phi$ | Characteristic cone of $\Box_\Phi$ |
| $\langle\vec S\rangle_{\natural}=S^2$ | Coadjoint-orbit level set; $S=0$ is the cone |
| $\omega_{\mathrm S}=\frac{1}{S}\Omega_S,\ \ \Omega_S=\frac{1}{2S}\varepsilon_{\imath\jmath\ell}S_i dS_j\wedge dS_{\imath}$ | Souriau–Kirillov form on the orbit (area form divided by $S$) |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- V. I. Arnold, *Mathematical Methods of Classical Mechanics* (Springer, 1989), for symplectic manifolds, Darboux's theorem, and Hamiltonian vector fields.
- Ralph Abraham and Jerrold E. Marsden, *Foundations of Mechanics* (Benjamin, 1978), for the symplectic and Poisson formulations and the momentum map.
- V. Guillemin and S. Sternberg, *Symplectic Techniques in Physics* (Cambridge, 1984), for the Kostant–Kirillov–Souriau form on coadjoint orbits.
- A. A. Kirillov, *Lectures on the Orbit Method* (American Mathematical Society, 2004), for coadjoint orbits and their symplectic structure.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for complex structures, Kähler forms, and the geometric algebra of Minkowski space.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for zero divisors and the biquaternion norm in Clifford algebras.
- W. R. Hamilton, *Lectures on Quaternions* (Hodges and Smith, 1853), for the quaternion product and its conjugate.

The sector readings. [The Analysis, the Transform and the Singular Sets in the Material Sector](the-analysis-the-transform-and-the-singular-sets-in-the-material-sector.html) and [The Analysis, the Transform and the Singular Sets in the Informational Sector](the-analysis-the-transform-and-the-singular-sets-in-the-informational-sector.html) read the symplectic form and the norm cone on the two slices.

*The material-sector analysis.* [The Symplectic Structure and the Exterior Square of the Material Sector](../articles_maths/material-theory-symplectic-structure-and-exterior-square.html) is the material-sector article on the symplectic structure.
