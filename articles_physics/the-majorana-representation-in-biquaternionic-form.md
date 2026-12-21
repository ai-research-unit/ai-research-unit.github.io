# __The Majorana Representation in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-majorana-representation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A spin-$s$ state has $2s+1$ complex amplitudes, and up to normalization and an overall phase it has $2s$ real parameters. Majorana's observation of 1932 is that these parameters can be read geometrically: the state is represented by $2s$ points on the unit sphere — the **Majorana stars** — which are the roots of a degree-$2s$ polynomial built from the amplitudes. Under a rotation of the physical system the constellation of stars rotates rigidly; the representation is thus the rotationally covariant recasting of the state space as a configuration of points on the sphere. For a spin-1/2 there is exactly one star, and the constellation is the single point already known as the Bloch vector.

This article treats the Majorana representation in the biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ of the read-list articles. The construction is standard and is reproduced exactly; what the framework contributes is the placement of the star map within the algebra of idempotents and spinors, and the unification of three objects that the framework treats separately:

1. **The idempotent.** For spin-1/2 the Majorana star is the unit vector $\vec u_x$ of the value projector $\tfrac12(e_t+i\vec u_x)$; the Bloch vector and the single Majorana star are the same object.
2. **The spinor and its stereographic coordinate.** The star is the image of the ratio $\varkappa_{\mathrm{stg}} = \tilde{Ξ}_{2}/\tilde{Ξ}_{1}$ of the two spinor components under inverse stereographic projection. The map from spinor to star is two-to-one, and the lost phase is exactly the geometric phase of the preceding articles.
3. **The rotor.** The constellation rotates under a rotation of the physical system by the Möbius action of $SU(2)$ on $\varkappa_{\mathrm{stg}}$, which is the spinor lift of the $SO(3)$ rotation of the sphere. In the algebra the two are the two faces of a single element of $\mathbb{B}_{H}$.

The article develops the spin-1/2 case fully, states the general construction because it is the standard setting in which the $2s=1$ case is understood, and treats the symmetric states of $N$ spin-1/2 particles as the natural multi-spin extension. The total angular momentum of those symmetric states is $\ge 1$ for $N\ge2$, and the representation theory of spin $1$ and above belongs to the neighbouring subcategory; here the constituent spins are spin-1/2 throughout.

The notation is that of the read-list articles: $\tilde{S}_{\Psi,k} =\frac{1}{4\pi}i\vec e_{\imath}$, the two value projectors $\tfrac12(e_t\pm i\vec u)$, $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t+i\vec s_{\Psi})$, the reduction formula $2\,\mathrm{S}(\tilde Q_1\tilde Q_2)$, and the isomorphism $\mathsf{M}_2$ with $i\vec e_{\imath}\mapsto\sigma_{\imath}$.

The companion articles supply the pieces:
- Companion article *Spin-1/2 Quantum Physics in Biquaternionic Form*, for the two-state system and the Bloch sphere.
- Companion article *Quantum Physics in Biquaternionic Form*, for the state space and the plain form.
- Companion article *The Berry Phase and Geometric Phases in Biquaternionic Form*, for the spinor phase that the star discards.
- Companion article *Angular Momentum and Spin in Biquaternionic Form*, for the symmetric states and the Dicke basis.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the idempotents, the minimal left ideals and the Bloch vector | [The Minimal Left Ideals of the Biquaternion Algebra](../articles_maths/the-minimal-left-ideals-of-the-biquaternion-algebra.html) |
| the spin-half biquaternion space | [Introduction to the Spin-Half Biquaternion Space](../articles_maths/the-spin-half-biquaternion-space.html) |
| the Peirce basis at a root of one | [The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra](../articles_maths/the-peirce-basis-at-a-root-of-one-in-the-biquaternion-algebra.html) |
| the eigenbasis and the spectral decomposition | [The Eigenbasis of a Radial Biquaternion](../articles_maths/the-eigenbasis-of-a-radial-biquaternion.html) |
| the spin-zero centre subspace | [Introduction to the Spin-Zero Centre Subspace](../articles_maths/the-spin-zero-centre-subspace.html) |
| the spin-one anti-Hermitian subspace | [Introduction to the Spin-One Anti-Hermitian Subspace](../articles_maths/the-spin-one-anti-hermitian-subspace.html) |

## The Stereographic Coordinate

### The Spinor and Its Ratio

A spin-1/2 state is a spinor

$$
\tilde{Ξ} = \begin{pmatrix}\tilde{Ξ}_{1}\\ \tilde{Ξ}_{2}\end{pmatrix}
= \begin{pmatrix}\cos\tfrac{\theta}{2}\\[2pt] \sin\tfrac{\theta}{2}\,\exp(i\theta_{\mathrm{azm}})\end{pmatrix},
$$

normalized to $2\,\mathrm{S}(\tilde{Ξ}^{\dagger}\tilde{Ξ}) = 1$, up to an overall phase. The **stereographic coordinate** of the state is the ratio

$$
\varkappa_{\mathrm{stg}} = \frac{\tilde{Ξ}_{2}}{\tilde{Ξ}_{1}} = \tan\frac{\theta}{2}\,\exp(i\theta_{\mathrm{azm}}),
$$

a complex number (or $\infty$ at the south pole). It is invariant under the overall phase of the spinor, so it is the coordinate of the state in projective space; for spin-1/2 the projective space is $\mathbb{CP}^1$, which is the Bloch sphere.

### Idempotents and the Bloch Vector

The idempotent of the state is

$$
\boxed{\;\tilde\Pi_{\mathrm{id},++}(\vec u_x) = \frac{\tilde{Ξ}\tilde{Ξ}^{\dagger}}{2\,\mathrm{S}(\tilde{Ξ}^{\dagger}\tilde{Ξ})},
\qquad
\vec u_x = \frac{1}{1+|\varkappa_{\mathrm{stg}}|^2}\left(2\,\mathrm{Re}\,\varkappa_{\mathrm{stg}},\;2\,\mathrm{Im}\,\varkappa_{\mathrm{stg}},\;1-|\varkappa_{\mathrm{stg}}|^2\right)\;},
$$

the standard inverse stereographic projection. The unit vector $\vec u_x$ is the Bloch vector of the state, and the idempotent is $\tfrac12(e_t+i\vec u_x)$. For the north pole $\varkappa_{\mathrm{stg}} = 0$ and $\vec u_x = \vec u_z$; for the south pole $\varkappa_{\mathrm{stg}} = \infty$ and $\vec u_x = -\vec u_z$; for the equator $|\varkappa_{\mathrm{stg}}| = 1$ and $\vec u_x$ lies in the equatorial plane. The inverse map is $\varkappa_{\mathrm{stg}} = \exp(i\theta_{\mathrm{azm}})\tan(\theta/2)$ with $\theta$, $\theta_{\mathrm{azm}}$ the polar angles of $\vec u_x$.

The relation was checked numerically: for $(\theta,\theta_{\mathrm{azm}}) = (0.7,0.3)$, $(2.1,1.4)$, $(0.5,2.0)$ the vector reconstructed from $\varkappa_{\mathrm{stg}}$ equals $(\sin\theta\cos\theta_{\mathrm{azm}},\sin\theta\sin\theta_{\mathrm{azm}},\cos\theta)$ to machine precision.

### The Two-to-One Map

The passage from spinor to star discards the overall phase: $\tilde{Ξ}\mapsto \exp(i\theta_{\mathrm{cen}})\tilde{Ξ}$ leaves $\varkappa_{\mathrm{stg}}$ unchanged, hence leaves $\vec u_x$ and the idempotent unchanged. This is the same loss that the geometric-phase articles record: the idempotent carries no phase. The star is therefore blind to the geometric phase, and a closed loop of the star — a closed curve of the Bloch vector — leaves the state in the same idempotent while the spinor returns with the phase $-\tfrac12\Omega_{\mathrm{sgn}}$. The Majorana star is the shadow of the spinor on the sphere, and the phase is what the shadow does not record.

## The Majorana Polynomial

### The General Construction

For spin $s$ the state $v_{\tilde{Ξ}} = \sum_{s_z=-s}^{s}c_{s_z}v_{s,s_z}$ is represented by the degree-$2s$ polynomial

$$
\boxed{\;P_{\mathrm{sp}}(z) = \sum_{s_z=-s}^{s}(-1)^{s-s_z}\binom{2s}{s+s_z}^{1/2} c_m\,z^{\,s+s_z}\;},
$$

whose $2s$ complex roots are the stereographic coordinates of the $2s$ Majorana stars. A global phase of $v_{\tilde{Ξ}}$ multiplies $P_{\mathrm{sp}}$ by a constant and does not move the roots; a rotation reparametrises them by a Möbius transformation and rotates the sphere rigidly. The construction is standard, is reviewed in the further reading, and is quoted here because it is the general setting of which the spin-1/2 case is the simplest instance.

### The Spin-1/2 Case: a Single Star

For $s = \tfrac{1}{2}$ the polynomial is linear,

$$
P_{\mathrm{sp}}(z) = c_{1/2}\,z - c_{-1/2} = \tilde{Ξ}_{1}\,z - \tilde{Ξ}_{2},
$$

with the single root

$$
z = \frac{c_{-1/2}}{c_{1/2}} = \frac{\tilde{Ξ}_{2}}{\tilde{Ξ}_{1}} = \varkappa_{\mathrm{stg}},
$$

which is exactly the stereographic coordinate of the star. The state is a single point on the sphere. The Majorana representation of a spin-1/2 is therefore the Bloch sphere, and the two are not merely analogous: the star **is** the Bloch vector, and the idempotent $\tilde\Pi_{\mathrm{id},++}(\vec u_x)$ is the state itself.

### Coherent States and the Coincidence Limit

A **spin coherent state** is the state obtained by rotating the north-pole state, $v_{\theta,\theta_{\mathrm{azm}}} = \tilde{u}(\theta,\theta_{\mathrm{azm}})v_{\uparrow}$; its star is the single point $(\theta,\theta_{\mathrm{azm}})$. In the algebra it is the idempotent $\tilde\Pi_{\mathrm{id},++}(\vec u_x(\theta,\theta_{\mathrm{azm}}))$, and the rotor $\tilde{u}$ is the unit real quaternion taking $\vec e_z$ to $\vec u_x$. For spin $s$ the coherent state has all $2s$ stars coincident at that point; the spin-1/2 case is the degenerate instance in which there is only one star to coincide with itself.

## Rotational Covariance

### The Möbius Action

A rotation of the physical system acts on the spinor by an $SU(2)$ matrix

$$
g = \begin{pmatrix} a & b\\ -b^* & a^*\end{pmatrix},
\qquad |a|^2+|b|^2 = 1,
$$

and on the star by the Möbius transformation

$$
\varkappa_{\mathrm{stg}} \longmapsto \frac{a^*\varkappa_{\mathrm{stg}} - b^*}{b\varkappa_{\mathrm{stg}} + a} .
$$

The Möbius transformation is exactly the rotation of the sphere induced by $g$: the star of the rotated state is the rotated star. For the rotation about $\vec u_y$ by angle $\theta_{\mathrm{axs}}$ the rotor is $\tilde{u} = \exp(\theta_{\mathrm{axs}} \vec e_y/2)$, whose matrix is

$$
g = \begin{pmatrix} \cos\tfrac{\theta_{\mathrm{axs}}}{2} & -\sin\tfrac{\theta_{\mathrm{axs}}}{2}\\ \sin\tfrac{\theta_{\mathrm{axs}}}{2} & \cos\tfrac{\theta_{\mathrm{axs}}}{2}\end{pmatrix},
\qquad a = \cos\tfrac{\theta_{\mathrm{axs}}}{2},\quad b = -\sin\tfrac{\theta_{\mathrm{axs}}}{2},
$$

and the Möbius image of $\varkappa_{\mathrm{stg}}$ reconstructs the vector obtained by applying the $SO(3)$ rotation about $\vec u_y$ by $\theta_{\mathrm{axs}}$ to $\vec u_x$, to machine precision, for $\theta_{\mathrm{axs}} = 0.9$ and several initial states.

### The Rotor and Its Two Faces

In the biquaternion algebra the same rotation is a unit real quaternion $\tilde{u}\in\mathbb{B}_{H}$ acting by conjugation on the idempotent and by left multiplication on the spinor. The Möbius action on the star is the induced action on $\mathbb{CP}^1$; the phase of the spinor under the rotation is the central part, which the star does not see. The double cover $\mathbb{B}_{H}\to SO(3)$ appears here in the same way as in the geometric-phase article: the rotor $\tilde{u}$ and $-\tilde{u}$ induce the same rotation of the star and differ by the phase $-e_t$ on the spinor.

The rotational covariance of the star map is its defining property. It says that the geometry of the state space is the geometry of the sphere acted on by rotations, with the spinor as the double cover; the algebra's $\mathbb{B}_{H}$ is the group of those rotations, and the idempotent is the point.

## The Multi-Spin-1/2 Case

### Symmetric States and the Constellation

The natural extension of the construction is to $N$ spin-1/2 particles in the **symmetric** subspace, which is the subspace of states invariant under exchange of the particles. Such a state is a spin $N/2$ state — that is, it has total angular momentum $s = N/2$ — but its constituents are spin-1/2, and the $2s = N$ Majorana stars are the $N$ roots of the degree-$N$ polynomial. The constellation picture is thus a picture of a symmetric many-spin-1/2 state, and its rotationally covariant content is the geometry of $N$ points on the Bloch sphere. The representation theory of the total angular momentum $s\ge1$ — the Wigner–Eckart theorem and the generalized Bloch ball — belongs to the neighbouring subcategory on particles of spin $1$ and above; what is treated here is the spin-1/2 construction and its many-particle symmetric extension.

### Examples

- **Coherent (product) states.** All $N$ stars coincide at one point; the state is the product of $N$ identical spin-1/2 coherent states. The constellation is a single point of multiplicity $N$.
- **The $W$ state.** The symmetric state with a single minority spin, $v_W = \frac{1}{\sqrt{N}}\sum_{\imath}v_{\uparrow\cdots\downarrow_i\cdots\uparrow}$, is the Dicke state $v_{s_{\mathrm{tot}}=N/2,\,s_{\mathrm{tot},z}=N/2-1}$. Its polynomial is proportional to $z^{N-1}$, so its constellation is $N-1$ stars at the north pole and one star at the south pole.
- **The Dicke states.** In general $v_{s_{\mathrm{tot}}=N/2,\,s_{\mathrm{tot},z}}$ has polynomial proportional to $z^{\,s+s_z}$, so its constellation is $s+s_z$ stars at the north pole and $s-s_z$ stars at the south pole. The equatorial case $m = 0$ has $s$ stars at each pole, not a spread about the equator.

The point of the constellation for many spins is that a rotationally covariant question about a symmetric state becomes a geometric question about $N$ points. This is the standard use of the Majorana representation in the study of symmetric multi-qubit states, and the algebra supplies the sphere and the rotor on which the picture rests.

### The Singlet and the antisymmetric subspace

The Majorana construction applies to the **symmetric** states; the antisymmetric states are a different sector. The two-spin singlet

$$
v_{\mathrm{singlet}} = \frac{1}{\sqrt2}\left(v_{\uparrow\downarrow} - v_{\downarrow\uparrow}\right)
$$

has total angular momentum $s_{\mathrm{tot}} = 0$, no symmetric polynomial of positive degree, and no constellation of stars in the sense above; it is annihilated by every component of the total spin. This is why the singlet is rotationally invariant and why it plays its special role in the companion exercise *Exercise: Two Spins in the Singlet State*; the Majorana picture and the singlet are complementary descriptions of the two-spin-1/2 Hilbert space, the symmetric and antisymmetric subspaces.

## The Geometric Phase of the Star

### The Connection in Stereographic Coordinates

The Berry connection of the spin-1/2 state, computed in the stereographic coordinate, is

$$
\mathcal{A} = -\frac{|\varkappa_{\mathrm{stg}}|^2}{1+|\varkappa_{\mathrm{stg}}|^2}\,d\theta_{\mathrm{azm}}
= -\sin^2\frac{\theta}{2}\,d\theta_{\mathrm{azm}} ,
$$

which is the expression of the preceding articles in the coordinate $\varkappa_{\mathrm{stg}} = \tan(\theta/2)\exp(i\theta_{\mathrm{azm}})$. Its integral around a loop of the star gives the geometric phase $-\tfrac12\Omega_{\mathrm{sgn}}$. The star moves on the sphere, and the phase is the holonomy of the spinor that projects to it.

### What the Star Cannot See

Because the star is the idempotent's axis, it cannot see the phase; the connection is defined on the spinor, not on the star. The Majorana representation is thus a representation of the state space as a configuration space of points, and it is precisely the geometric phase that it discards. The two pictures — the constellation on the sphere and the spinor with its holonomy — are the two levels of the double cover: the sphere of stars below, the spinor above.

### The State Module and the Idempotent

The spinor is not an element of $\mathbb{B}$ itself: as the companion article *Spin-1/2 Quantum Physics in Biquaternionic Form* records, the state lives in the fundamental module $\mathbb{C}^2$ on which $\mathbb{B}\cong M_2(\mathbb{C})$ acts, and it is one of the two summands in the decomposition of $\mathbb{B}$ as a left module over itself. The idempotent, by contrast, is a genuine element of $\mathbb{B}_{\Psi}$:

$$
\tilde Q_{\mathrm{id}}(\tilde{Ξ}) = \frac{\tilde{Ξ}\tilde{Ξ}^{\dagger}}{2\,\mathrm{S}(\tilde{Ξ}^{\dagger}\tilde{Ξ})} = \frac{1}{2}\left(e_t + i\,\vec u_x(\varkappa_{\mathrm{stg}})\right),
$$

with $\vec u_x(\varkappa_{\mathrm{stg}})$ the inverse stereographic image of $\varkappa_{\mathrm{stg}} = \tilde{Ξ}_{2}/\tilde{Ξ}_{1}$. The Majorana star is thus the vector part of the idempotent, and the map

$$
\text{spinor module} \longrightarrow \mathbb{CP}^1 \longrightarrow \{\text{unit vectors}\}, \qquad \tilde{Ξ} \longmapsto \varkappa_{\mathrm{stg}} \longmapsto \vec u_x,
$$

passes from the module to the sphere of idempotents. The first arrow is the projectivisation that discards the phase; the second is the inverse stereographic projection. The whole construction is the statement that the physical state space of a spin-1/2 is $\mathbb{CP}^1$, and the star is its coordinate.

## The Geometry of Two Stars

### Fubini–Study Distance

The natural metric on the projective state space is the Fubini–Study metric, whose distance between two states is

$$
d(\tilde{Ξ},\theta_{\mathrm{azm}}) = \arccos\bigl|\tilde{Ξ}^{\dagger}v_{\theta_{\mathrm{azm}}}\bigr| .
$$

For two spin-1/2 states with stars $\vec u_x$ and $\vec u_y$ at angle $\Theta$ (so $\cos\Theta = \vec u_x\cdot\vec u_y$), the overlap is

$$
\bigl|\tilde{Ξ}_{\vec u_x}^{\dagger}\tilde{Ξ}_{\vec u_y}\bigr| = \left|\cos\frac{\Theta}{2}\right|,
$$

so the Fubini–Study distance is

$$
d = \frac{\Theta}{2},
$$

one half the angle between the stars. This is the round-sphere metric of the Bloch sphere, rescaled by $\tfrac12$: the projective geometry of a spin-1/2 is the geometry of the sphere of radius $\tfrac12$ in these units, which is the Bloch ball's boundary. The factor $\tfrac12$ is the same one that appears in the solid-angle formula for the geometric phase; both are the double-cover factor of the spinor.

### Transition Probabilities and the Stern–Gerlach Measurement

The same overlap is the measurement probability. If a spin is prepared with star $\vec u_x$ and then measured along the direction $\vec u_y$, the probability of the outcome $+$ is

$$
P(+|\vec u_x,\vec u_y) = \bigl|\tilde{Ξ}_{\vec u_y}^{\dagger}\tilde{Ξ}_{\vec u_x}\bigr|^2 = \cos^2\frac{\Theta}{2}
= 2\,\mathrm{S}\!\left(\tilde\Pi_{\mathrm{id},++}(\vec u_y)\,\tilde\Pi_{\mathrm{id},++}(\vec u_x)\right),
$$

with $\Theta$ the angle between the two stars. The Stern–Gerlach statistics are therefore a statement about the geometry of the sphere of stars: the probability depends only on the angle between the preparation star and the measurement star, and the Hermitian form, read through the trace, recovers it. The companion exercises *Exercise: Measuring Spin Along an Arbitrary Direction* and *Exercise: Successive Measurements of Spin* work the same formula; the Majorana picture shows that the standard textbook expression is a geometric overlap, and that the entire one-off computation is a dot product on the star sphere.

The angle $\Theta$ between the stars also fixes the relative geometric phase of the two outcomes: the two probabilities $\cos^2(\Theta/2)$ and $\sin^2(\Theta/2)$ sum to unity, and the phase between the corresponding amplitudes is the azimuthal angle of $\vec u_y$ about $\vec u_x$. The star pair $(\vec u_x,\vec u_y)$ thus carries the complete measurement geometry of the spin-1/2.

### Orthogonality and the Antipode

Two spin-1/2 states are orthogonal precisely when their stars are antipodal: $\Theta = \pi$ gives $\cos^2(\Theta/2) = 0$. The antipodal map is not a rotation of the sphere — it reverses orientation — so it is not induced by any rotor; it is realised by the antiunitary spin flip $\tilde{Ξ}\mapsto -i\sigma_y\tilde{Ξ}^*$, which acts on the stereographic coordinate as $\varkappa_{\mathrm{stg}}\mapsto -1/\bar{\varkappa_{\mathrm{stg}}}$ and carries the state to its orthogonal partner. A genuine rotation reaches the antipode only exceptionally: $\sigma_z$ is a rotation through $\pi$ about $\vec u_z$ and sends $\vec u_x$ to $(-u_x,-u_y,u_z)$, which is the antipode only for a star on the equator. A measurement along $\vec u_y = -\vec u_x$ has unit probability of the opposite outcome, and the two orthogonal states whose stars are antipodal form a basis. In the algebra the antipode of $\vec u_x$ is the other idempotent, $\tilde\Pi_{\mathrm{id},--}(\vec u_x) = \tilde\Pi_{\mathrm{id},++}(-\vec u_x) = e_t - \tilde\Pi_{\mathrm{id},++}(\vec u_x)$, so the two orthogonal states are the complementary idempotents of a single axis.

### Mixed States Have No Constellation

The Majorana representation is a representation of **pure** states; a mixed state $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t+i\vec s_{\Psi})$ with $|\vec s_{\Psi}| < 1$ is an interior point of the Bloch ball and has no unit vector to serve as a star. The constellation picture and the purity condition are therefore tied: the stars live on the boundary of the Bloch ball, and the interior is a convex mixture of boundary points in the usual way. This is the spin-1/2 statement of the general fact that the Majorana representation is a pure-state construction.

## What the Algebra Adds and What It Does Not

**Standard physics, transcribed.** The Majorana construction, the stereographic coordinate, the Möbius covariance, the coherent states, the symmetric-state constellations, and the singlet's exceptional character are all standard.

**What the algebra organises.**

- **The star is an idempotent axis.** For spin-1/2 the Majorana star is the vector $\vec u_x$ of $\tilde\Pi_{\mathrm{id},++}(\vec u_x)$; the idempotent, the Bloch vector and the star are one object in three names. The framework does not add a new representation for spin-1/2; it identifies the standard one with its own fundamental object.
- **The two-to-one map is the double cover.** The spinor-to-star map loses the phase, and the phase is the central part of the rotor; the covering $\mathbb{B}_{H}\to SO(3)$ is the algebraic form of the two-to-one correspondence.
- **Covariance is rotor conjugation.** The rigid rotation of the constellation is conjugation of the idempotent by a unit real quaternion; the Möbius action on $\varkappa_{\mathrm{stg}}$ is its coordinate expression.
- **The many-spin constellation is symmetric states of spin-1/2 constituents.** The degree-$N$ polynomial of a symmetric $N$-spin-1/2 state is the algebraic home of the constellation picture, and the associated total-spin representation theory is delegated to the neighbouring subcategory.

**What the algebra does not supply.** The constellation of a given state, the choice of quantization axis, and the physical meaning of the stars are external to the algebra. The algebra supplies the sphere, the rotor and the double cover; it does not choose the axes or interpret the points.

## Open Questions

1. **Constellations and entanglement.** For symmetric multi-spin-1/2 states the Majorana constellation encodes the entanglement of the constituents in a geometric way. Does the biquaternion framework's idempotent structure, which is natural for a single spin, extend to a natural multi-idempotent object for the constellation? The question borders on the informational subcategory and is left there.

2. **The antisymmetric subspace.** The singlet has no Majorana constellation. Is there an algebraic representation of the antisymmetric subspace of $N$ spin-1/2 particles that is the counterpart of the constellation picture, and does it use the material sector $\mathbb{B}_{\Phi}$ rather than $\mathbb{B}_{\Psi}$?

3. **Degenerate constellations.** When all the stars coincide the state is the coherent state along that axis, a highest-weight state of the corresponding component; for partial coincidences the polynomial has a multiple root, so the individual stars are no longer resolved by the roots on their own. How does the algebra handle the degeneration of the idempotents?

4. **The geometric phase of the constellation.** For spin $s$ the geometric phase of a transported state is a sum over the stars of solid-angle terms; for spin-1/2 there is one star. Whether the multi-star formula has a natural algebraic interpretation is a question that belongs with the spin-$1$-and-above representation theory.

5. **Empirical contact.** As elsewhere, the representation is standard and the framework reproduces it; whether it implies a measurable deviation is open.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the axis the Majorana pairing is written against, and the projection read is the value of the pair.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The **Majorana representation** of a spin-$s$ state assigns $2s$ points on the unit sphere — the **stars** — to the state, as the roots of the degree-$2s$ polynomial $P_{\mathrm{sp}}(z) = \sum_{s_z} (-1)^{s-s_z}\binom{2s}{s+s_z}^{1/2}c_{s_z} z^{s+s_z}$. For a spin-1/2 the polynomial is linear and there is exactly one star, whose stereographic coordinate is

$$
\boxed{\;\varkappa_{\mathrm{stg}} = \frac{\tilde{Ξ}_{2}}{\tilde{Ξ}_{1}} = \tan\frac{\theta}{2}\exp(i\theta_{\mathrm{azm}}),
\qquad
\vec u_x = \frac{1}{1+|\varkappa_{\mathrm{stg}}|^2}\left(2\,\mathrm{Re}\,\varkappa_{\mathrm{stg}},\,2\,\mathrm{Im}\,\varkappa_{\mathrm{stg}},\,1-|\varkappa_{\mathrm{stg}}|^2\right)\;}.
$$

The star **is** the Bloch vector; the state is $\tilde\Pi_{\mathrm{id},++}(\vec u_x) = \tfrac12(e_t+i\vec u_x)$. The map from spinor to star is two-to-one: the overall phase of the spinor, which is the geometric phase, is discarded, and the star is blind to it.

Under a rotation, the spinor transforms by $SU(2)$ and the star by the Möbius transformation $\varkappa_{\mathrm{stg}}\mapsto(a^*\varkappa_{\mathrm{stg}}-b^*)/(b\varkappa_{\mathrm{stg}}+a)$; the constellation rotates rigidly, and this covariance is the defining property of the representation. In the algebra the rotation is conjugation by a unit real quaternion $\tilde{u}\in\mathbb{B}_{H}$, with the star as the image of the idempotent and the spinor phase as the central part.

For $N$ spin-1/2 particles in the symmetric subspace the constellation has $N$ stars, and the picture is the standard one for symmetric multi-qubit states; the singlet, being antisymmetric with total spin $0$, has no constellation. The Berry connection in the stereographic coordinate is $\mathcal{A} = -\sin^2(\theta/2)\,d\theta_{\mathrm{azm}}$, whose loop integral is the solid-angle phase of the preceding articles.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_{\Psi}$ | Hermitian (informational) subspace |
| $\mathbb{B}_{H}$ | Unit real quaternions; the rotation rotors |
| $\tilde{S}_{\Psi,k} =\frac{1}{4\pi}i\vec e_{\imath}$ | Spin-1/2 operator |
| the two value projectors $\tfrac12(e_t\pm i\vec u)$ | Idempotent; the state of a spin-1/2 |
| $\vec u_x = \vec s_{\Psi}$ | Bloch vector; the single Majorana star |
| $\varkappa_{\mathrm{stg}} = \tilde{Ξ}_{2}/\tilde{Ξ}_{1} = \tan\tfrac{\theta}{2}\exp(i\theta_{\mathrm{azm}})$ | Stereographic coordinate |
| $P_{\mathrm{sp}}(z)$ | Majorana polynomial of degree $2s$ |
| $2s$ | Number of Majorana stars; $1$ for spin-1/2 |
| $g = \begin{pmatrix}a&b\\-b^*&a^*\end{pmatrix}\in SU(2)$ | Rotation acting on the spinor |
| $\varkappa_{\mathrm{stg}}\mapsto\dfrac{a^*\varkappa_{\mathrm{stg}}-b^*}{b\varkappa_{\mathrm{stg}}+a}$ | Möbius action on the star |
| $\mathcal{A} = -\sin^2\tfrac{\theta}{2}\,d\theta_{\mathrm{azm}}$ | Berry connection in stereographic coordinates |
| $-\tfrac12\Omega_{\mathrm{sgn}}$ | Geometric phase discarded by the star map |
| $v_W$, $v_{s,s_z}$ | Symmetric multi-spin-1/2 states and Dicke states |

## Further Reading

- E. Majorana, "Atomi orientati in campo magnetico variabile," *Nuovo Cimento* **9** (1932) 43–50, for the original stellar representation.
- F. Bloch and I. I. Rabi, "Atoms in Variable Magnetic Fields," *Reviews of Modern Physics* **17** (1945) 237–244, for the coherent-state and rotation-covariance context.
- R. Penrose, *The Road to Reality: A Complete Guide to the Laws of the Universe* (Knopf, 2004), for the geometry of spinors and the Bloch sphere.
- A. R. Usha Devi, Sudha, and A. K. Rajagopal, "Majorana Representation of Symmetric Multiqubit States," *Quantum Information Processing* **11** (2012) 685–710, for the symmetric-state constellations.
- M. Aulbach, D. Markham, and M. Murao, "The Maximally Entangled Symmetric State in Terms of the Geometric Measure," *New Journal of Physics* **12** (2010) 073025, for the entanglement geometry of symmetric states.
- W. Ganczarek, M. Kuś, and K. Życzkowski, "Barycentric Measure of Quantum Entanglement," *Physical Review A* **85** (2012) 032328, for the barycentric interpretation of the constellation.
- J. J. Sakurai and Jim Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the spin-1/2 Bloch sphere and stereographic parametrisation.
- A. Shapere and F. Wilczek, *Geometric Phases in Physics* (World Scientific, 1989), for the spinor holonomy that the Majorana map discards.
