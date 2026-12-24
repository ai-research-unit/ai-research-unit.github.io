# __The Non-Regular Radial Stratum in the Informational Sector: Pure States__

----> <a href="../articles_physics_simplified/the-non-regular-radial-stratum-in-the-informational-sector-pure-states_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The cell $\Sigma_{01}$ on the informational slice is defined by $N=0$ and $B^{2}\neq0$. Since $N=h_t^{2}-\lvert\vec h\rvert^{2}$ and $B^{2}=-\lvert\vec h\rvert^{2}$, the two conditions are

$$
h_t^{2}=\lvert\vec h\rvert^{2},\qquad \vec h\neq0.
$$

With $h_t\neq0$ and $\vec n=\vec h/h_t$ a real unit vector,

$$
\tilde Q=h_t\left(e_t+i\vec n\right),
\qquad \lvert\vec n\rvert=1.
$$

So the cell is the Hermitian cone with its apex removed:

$$
\Sigma_{01}\cap\mathbb{B}_{\Psi}
=\left\{h_t(e_t+i\vec n)\ :\ h_t\in\mathbb{R}^{\times},\ \lvert\vec n\rvert=1\right\}.
$$

It has real dimension three: one parameter for the scale and two for the direction. Its spectrum is $\{2h_t,0\}$.

**The idempotent.** Write $\tilde Q_{\mathrm{id}}=\tfrac12(e_t+i\vec n)$. It is Hermitian and satisfies $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$, and the element is

$$
\tilde Q=2h_t\,\tilde Q_{\mathrm{id}}.
$$

The cell is the scaled-idempotent stratum on the informational slice: every element is a real multiple of a Hermitian projector. The projector is the one with weight $h_t=\tfrac12$; a general $h_t$ is a scaled projector, not a state.

**On the state slice** unit trace fixes $h_t=\tfrac12$, so $\tilde Q=\tilde Q_{\mathrm{id}}$ with $\lvert\vec s\rvert=1$. The cell becomes the boundary sphere of the Bloch ball: the pure states. Its weights are $\{1,0\}$, its norm is zero, its linear entropy vanishes, and it is the set of states of rank one.

**What is absent.** The cell contains no zero element; the apex is $\Sigma_{00}$. It contains no interior point of the ball; the mixed polarised states are $\Sigma_{11}$. The pure states are the boundary, not the open cell.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the scaled-idempotent stratum on the informational sector: the punctured Hermitian cone, the idempotents of the sector, the trace-one sphere | [The Non-Regular Radial Stratum in the Informational Sector: Scaled Idempotent Elements](../articles_maths/the-non-regular-radial-stratum-in-the-informational-sector-scaled-idempotent-elements.html) |
| the scaled-idempotent stratum: the cone, the idempotent and the scaling | [The Non-Regular Radial Stratum: Scaled Idempotent Elements](../articles_maths/the-non-regular-radial-stratum-scaled-idempotent-elements.html) |
| the definition of the two predicates and the four strata | [Introduction to the Four Strata of Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the restriction to the informational slice and the state slice | [The Two Indefinite Slices, Dimensions, Mass and Purity](introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the idempotents and the Hermitian projectors | [Introduction to the Four Strata of Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the state reading and the Bloch ball | [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) |

## The Cone and Its Coordinates

The equation $N=0$ is $h_t^{2}=\lvert\vec h\rvert^{2}$; the inequality $B^{2}\neq0$ removes the apex $\vec h=0$ together with $h_t=0$. The remaining data are the scale $h_t\neq0$ and the direction $\vec n\in S^{2}$. The cell has two connected components, $h_t>0$ and $h_t<0$, exchanged by overall sign.

**The state slice** is the component with $h_t=\tfrac12$: the two-sphere of unit vectors $\vec s=\vec n$. The scale is fixed by trace, so the boundary of the ball is the section of the three-dimensional cell at $h_t=\tfrac12$.

## The Spectrum and the Projector

With $h_t^{2}=\lvert\vec h\rvert^{2}$ the characteristic polynomial is $\zeta(\zeta-2h_t)$, with roots

$$
\eta_{\pm}=\{2h_t,0\}.
$$

One eigenvalue vanishes, so the element has rank one. The spectral projection onto the non-zero eigenvalue is

$$
\tilde Q_{\mathrm{id}}=\frac{\tilde Q}{2h_t}
=\tfrac12(e_t+i\vec n),
$$

which is Hermitian and idempotent. The element is $2h_t\tilde Q_{\mathrm{id}}$. The weight of the pure state is $h_t=\tfrac12$; a general scale $h_t$ gives a scaled projector with weights $\{2h_t,0\}$ and trace $2h_t$, and it is a state only when $2h_t=1$.

**Pure states are Hermitian idempotents.** The equivalence is exact on the state slice: a state is pure exactly when its Bloch radius is one, exactly when its norm vanishes, exactly when it is an idempotent of trace one.

**The linear entropy and the norm.** The linear entropy is twice the norm, $S_{\mathrm{lin}}=2N=\tfrac12(1-\lvert\vec s\rvert^2)$. On the boundary it vanishes; in the interior it is positive and reaches $\tfrac12$ at the maximally mixed centre. The linear entropy is a quadratic shadow of the von Neumann entropy: they vanish on the same boundary and are both maximal at the centre, but only $S$ is additive.

## The Boundary of the State Slice

**The state slice.** The informational slice $\mathbb{B}_{\Psi}$ is the set of Hermitian elements; the state slice is its unit-trace section, the closed Bloch ball $\lvert\vec s\rvert\le1$. The pure states are its boundary sphere $\lvert\vec s\rvert=1$. The cell $\Sigma_{01}$ is the cone over that sphere, with the apex removed and the scale free; unit trace cuts it at $h_t=\tfrac12$.

**The cell is not open.** A point of the sphere has no open neighbourhood inside the state slice: every ball around it contains points with $\lvert\vec s\rvert<1$, which lie in $\Sigma_{11}$. The pure states are therefore the boundary of the open mixed stratum, not an open stratum of their own. The purity condition is one real equation, $\lvert\vec s\rvert^2=1$, so the boundary has real dimension two inside the three-dimensional state slice.

**The apex and the centre.** The apex of the cone is the zero element $\tilde Q=0$, which lies in $\Sigma_{00}$ and is not a state. The centre of the ball is $\vec s=0$, the maximally mixed state, which lies in $\Sigma_{10}$ and is not pure. The two points are different: the apex has zero trace and no weight, while the centre has unit trace and equal weights.

**The two orientations.** The cone has two components $h_t>0$ and $h_t<0$, exchanged by overall sign. Only the positive component meets the state slice at $h_t=\tfrac12$; the negative component is the same projectors with negative scale and is not a state. The sign of the scale is not an orientation of the Bloch sphere, which has no intrinsic sign.

## The Sum of Two Pure States

**The convex combination.** Let $\tilde\rho_1=\tfrac12(e_t+i\vec n_1)$ and $\tilde\rho_2=\tfrac12(e_t+i\vec n_2)$ be pure states, and form the mixture

$$
\tilde\rho_\lambda=\lambda\tilde\rho_1+(1-\lambda)\tilde\rho_2
=\tfrac12\left(e_t+i\vec s_\lambda\right),
\qquad
\vec s_\lambda=\lambda\vec n_1+(1-\lambda)\vec n_2,
$$

with $0\le\lambda\le1$. The trace is one, so the mixture is a state; its Bloch vector is the convex combination of the two unit vectors.

**When the mixture is pure.** By the triangle inequality,

$$
\lvert\vec s_\lambda\rvert\le\lambda\lvert\vec n_1\rvert+(1-\lambda)\lvert\vec n_2\rvert=1,
$$

with equality exactly when $\vec n_1=\vec n_2$ or one of the weights vanishes. So a convex combination of two distinct pure states is mixed, with $\lvert\vec s_\lambda\rvert<1$ and positive linear entropy. The pure states are extreme points of the state slice, and the cell is not closed under convex combination.

**The mixture of orthogonal states.** For $\vec n_2=-\vec n_1$ and $\lambda=\tfrac12$ the vector $\vec s_\lambda$ vanishes: the mixture is the maximally mixed centre $\Sigma_{10}$. The orthogonal pure states are antipodal points of the Bloch sphere, and their midpoint is the centre. This is the finite-dimensional shadow of the statement that the maximally mixed state is the equal mixture of two orthogonal pure states.

**The relative entropy.** For two pure states with $\vec n_1\ne\vec n_2$ the relative entropy $D(\tilde\rho_1\Vert\tilde\rho_2)$ is infinite, because $\tilde\rho_1$ has support on a vector on which $\log\tilde\rho_2$ diverges. For identical states it is zero. The divergence is the sharpest statement that distinct pure states are perfectly distinguishable.

## Rotation and the Stabiliser

**The group action.** Every rotation $R\in SO(3)$ acts on the Bloch vector by $\vec n\mapsto R\vec n$ and therefore on the pure states by $\tilde\rho\mapsto\tfrac12(e_t+iR\vec n)$. The action is transitive on the sphere: every pure state is a rotation of every other, and the sphere is a single orbit.

**The stabiliser.** The stabiliser of a pure state with axis $\vec n$ is the group of rotations about $\vec n$, isomorphic to $SO(2)$. The orbit is $SO(3)/SO(2)\cong S^2$, of real dimension two. The phase of a state is a stabiliser direction and does not change the density element; the physical orbit is the sphere of directions.

**The entropy is invariant.** Every rotation preserves the spectrum $\{1,0\}$ and therefore the entropy. The group action is a symmetry of the state slice, not a dynamics: it maps pure states to pure states and mixed states to mixed states and preserves every spectral invariant. A unitary flow with a Hamiltonian generates a one-parameter subgroup of this action when the Hamiltonian is a rotation generator.

**The distance.** The angle between two Bloch vectors, $\cos\theta=\vec n_1\cdot\vec n_2$, is invariant under the diagonal action. The Fubini–Study distance and the trace distance between the pure states are functions of this angle; the pure state space is the round two-sphere with the metric induced by the trace distance. The geometry is fixed by the algebra and does not require a Hamiltonian.

## Witnesses and Checks

**Three witnesses of purity.** A state is pure if and only if any one of the following holds:

1. It is rank one: one eigenvalue is $1$ and the other is $0$.
2. Its norm vanishes: $N=\tfrac14(1-\lvert\vec s\rvert^2)=0$.
3. Its linear entropy vanishes: $S_{\mathrm{lin}}=2N=0$.

The three conditions are equivalent on the state slice. The von Neumann entropy vanishes on the same set, so purity has a fourth equivalent witness. For a mixed state all four witnesses are non-zero except the rank condition, which fails by rank two.

**A sample of witnesses.** Take $\vec n=(0,0,1)$: the state is $\tilde\rho=\tfrac12(e_t+i\vec e_z)$, the projector onto the upward axis, with weights $\{1,0\}$. Take $\vec n=(1,0,0)$: the state is $\tfrac12(e_t+i\vec e_x)$, also pure. Their inner product is $\vec n_1\cdot\vec n_2=0$, so their mixture at $\lambda=\tfrac12$ is the maximally mixed centre. These two states and their midpoint realise the whole convex geometry of the pure boundary in one line.

**Checks.**

- The eigenvalues $\{2h_t,0\}$ give trace $2h_t$; unit trace gives $h_t=\tfrac12$ and weights $\{1,0\}$.
- The idempotent $\tilde Q_{\mathrm{id}}=\tfrac12(e_t+i\vec n)$ satisfies $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ for every unit $\vec n$.
- The norm $N=\tfrac14(1-\lvert\vec s\rvert^2)$ vanishes on the sphere and is positive in the interior.
- The convex combination of distinct pure states has $\lvert\vec s_\lambda\rvert<1$ and positive linear entropy.
- The rotation group acts transitively on the pure sphere with stabiliser $SO(2)$; the orbit dimension is two.

**A note on the two signs of $h_t$.** The cone $\Sigma_{01}$ has two components. The state slice meets only $h_t=\tfrac12>0$. The component with $h_t<0$ consists of negative multiples of Hermitian projectors; it is part of the full algebraic stratum but is not a state, and the article's state readings refer to the positive section.

## The Interpretations

### I.16.p — Pure States Are the Hermitian Idempotents

On the state slice the cell $\Sigma_{01}$ is the set of rank-one projectors $\tfrac12(e_t+i\vec n)$. They are the Hermitian idempotents of trace one, and the pure states of the two-level reading.

### I.16.q — The Boundary Sphere Is the Pure States

The Bloch ball has boundary $\lvert\vec s\rvert=1$. A state on the boundary has $\vec s$ of unit length, so its two weights are $1$ and $0$. The centre is maximally mixed; the boundary is pure.

### I.16.r — The Weight Is Fixed by Trace

The cell of the full slice is the three-dimensional cone of scaled projectors with arbitrary $h_t$. Unit trace selects $h_t=\tfrac12$ and gives the two-sphere of pure states. Off the state slice the same idempotent appears with a different scale and is not a state.

### I.16.s — The Pure States Have Zero Linear Entropy

On the boundary $N=0$ and $S_{\mathrm{lin}}=2N=0$; the state is rank one. The open interior has positive entropy and the pure boundary is its zero level set.

### I.16.t — Pure States Are Not in the Open Stratum

The cell $\Sigma_{01}$ is not $\Sigma_{11}$: the boundary has $N=0$ and the interior has $N\neq0$. The word *pure* belongs to the boundary and *mixed* to the interior; a state is never both.

## The Limits

The cell is a region of Hermitian elements; a pure state is its unit-trace section. The word *pure* is a reading on the state slice and does not describe arbitrary elements of the full cone. The cell supplies no dynamics and no measurement; a pure state is not an evolution.

## Summary

- $\Sigma_{01}\cap\mathbb{B}_{\Psi}=\{h_t(e_t+i\vec n):h_t\in\mathbb{R}^{\times},\lvert\vec n\rvert=1\}$, the Hermitian cone minus its apex, real dimension $3$.
- Its spectrum is $\{2h_t,0\}$; the element is $2h_t\tilde Q_{\mathrm{id}}$ with $\tilde Q_{\mathrm{id}}=\tfrac12(e_t+i\vec n)$ a Hermitian idempotent.
- On the state slice $h_t=\tfrac12$: the boundary sphere of the Bloch ball, the pure states, weights $\{1,0\}$, zero linear entropy.
- The full cell is a three-dimensional cone of scaled projectors; only the unit-trace section consists of states.
- Pure states belong to $\Sigma_{01}$, not to the open stratum $\Sigma_{11}$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Sigma_{01}$ | the cell $N=0$, $B^{2}\neq0$ |
| $\vec n$ | a real unit vector, the polarisation axis |
| $h_t$ | the scale, fixed to $\tfrac12$ on the state slice |
| $\tilde Q_{\mathrm{id}}=\tfrac12(e_t+i\vec n)$ | the Hermitian idempotent, a pure state |
| $\eta_{\pm}=\{2h_t,0\}$ | the two eigenvalues |
| $S_{\mathrm{lin}}$ | the linear entropy, zero on the boundary |

## Further Reading

[Introduction to the Four Strata of Regularity and Radiality in the Informational Sector](introduction-to-the-regular-and-radial-strata-in-the-informational-sector.html) introduces the cell. [The Regular Radial Stratum in the Informational Sector: Mixed and Polarised States](the-regular-radial-stratum-in-the-informational-sector-mixed-and-polarised-states.html) reads the open interior; [the centre](the-regular-non-radial-stratum-in-the-informational-sector-the-maximally-mixed-state.html) reads the centre. [The Non-Regular Radial Stratum in the Material Sector: Massless in Motion](the-non-regular-radial-stratum-in-the-material-sector-massless-in-motion.html) reads the same Hermitian idempotent as the shape attached to a null momentum.
