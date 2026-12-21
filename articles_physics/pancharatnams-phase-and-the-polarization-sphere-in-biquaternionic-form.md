# __Pancharatnam's Phase and the Polarization Sphere in Biquaternionic Form__

----> <a href="../articles_physics_simplified/pancharatnams-phase-and-the-polarization-sphere-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

When polarized light is passed through a sequence of polarizers, the interference phase between the initial and final beams contains a part that is not accumulated by propagation. Pancharatnam showed in 1956 that for three polarizations the effect is a phase equal to minus one half of the solid angle of the spherical triangle they define on the **Poincaré sphere**, the sphere whose points are the polarization states of a monochromatic beam. This **Pancharatnam phase** is the optical geometric phase, and it is classical: it is observed by the shift of interference fringes, with no reference to photons or to a quantised field.

The Poincaré sphere is a level set of the biquaternion norm of the biquaternion algebra. The polarization state of a beam is described by its coherence (Stokes) biquaternion, a Hermitian element of the algebra whose biquaternion-norm value measures the degree of polarization. The fully polarized states — the points of the Poincaré sphere — are exactly the **biquaternion-norm cone** of the Hermitian sector, the same cone that the companion article *States, Observables and the Born Weight* identifies with the idempotent states; the unpolarized state is the centre, and the partially polarized states fill the interior. The Pancharatnam phase is the **holonomy** of the natural connection on the cone, and its curvature is half the area form of the sphere:

1. The coherence biquaternion is $\tilde{Ϛ}_{\Psi}=\frac12(S_0e_t+i \sum_{\imath\in\{x,y,z\}} S_{\imath}\vec e_{\imath})\in\mathbb{B}_{\Psi}$ with Stokes parameters $S_0,\vec S$; the biquaternion norm is $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\frac14(S_0^2-\vec S^2)$.
2. The fully polarized (pure) states are $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=0$, the cone; after normalisation they are the Poincaré sphere.
3. Pancharatnam's in-phase criterion defines the natural connection on the ray space; its curvature is $-\frac12d\theta_{\mathrm{sol}}$, half the area form, so the phase around a circuit is $-\frac12$ times the enclosed solid angle.
4. The three-polarizer phase is the same statement for a spherical triangle, and Girard's theorem turns it into a sum of angles.

The article is classical optics in the algebra. The "state" of a beam is its classical coherence matrix, the connection lives on the classical ray space, and the interference is classical. The companion article on the Berry phase develops the quantum two-level system, which shares the geometry; here the physics is a light beam, two polarizers, and an interferometer. The quantum-state definitions of [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) and [Quantum Physics in the Biquaternion Framework: The Operational Core and the Frontier](quantum-foundations-in-the-biquaternion-framework-the-operational-core-and-the-frontier.html) do not apply to this classical coherence matrix: the algebra element is the same, but the beam's normalisation is its total intensity $S_0$, not the trace-one quantum normalisation, and no Born weight or entropy is imported here.

The conventions are those of the read list. The algebra is $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_{\imath}^2=-e_t$, $\vec e_{\imath} \vec e_{\jmath}=-\delta_{\imath\jmath}e_t+\varepsilon_{\imath\jmath k}\vec e_{\imath}$; $i$ is central, $i^2=-1$; ${}^{*}$ is Hermitian conjugation; $\mathbb{B}_{\Psi}$ is the Hermitian sector, $\mathbb{B}_{\Phi}$ the anti-Hermitian one; $\mathbb{B}_{H}$ is the real-quaternion subspace. The biquaternion norm is $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}$. The Poincaré sphere is parametrised by the unit Stokes vector $\vec u=(\sin\theta\cos\theta_{\mathrm{azm}},\sin\theta\sin\theta_{\mathrm{azm}},\cos\theta)$.

The companion articles are:
- Companion article *The Symplectic Form and the Biquaternion Norm Cone*, for the biquaternion-norm cone and its role as a level set.
- Companion article [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), for the Hermitian sector, the idempotents, and the cone.
- Companion article *Hannay's Angles and the Classical Geometric Phase in Biquaternionic Form*, for the classical dynamical counterpart, whose holonomy is the solid angle itself.
- Companion article [The Berry Phase and Geometric Phases in Biquaternionic Form](the-berry-phase-and-geometric-phases-in-biquaternionic-form.html), for the quantum two-level interpretation of the same connection.

## Polarization of a Plane Wave and the Stokes Parameters

A monochromatic plane wave propagating along $\vec e_z$ has a transverse complex electric field

$$
\vec E=(E_x,E_y,0),\qquad E_x,E_y\in\mathbb{C}.
$$

Its polarization is the ray of the **Jones vector** $\vec J=(E_x,E_y)$: two Jones vectors that differ by an overall complex phase describe the same polarization. The four **Stokes parameters** are the real bilinears

$$
S_0=|E_x|^2+|E_y|^2,\qquad S_1=|E_x|^2-|E_y|^2,
$$
$$
S_2=E_xE_y^*+E_x^*E_y,\qquad S_3=i\left(E_xE_y^*-E_x^*E_y\right),
$$

with the sign convention fixed once and for all. They satisfy

$$
S_1^2+S_2^2+S_3^2\le S_0^2 ,
$$

with equality for **fully polarized** light, and $\vec S=0$ for **unpolarized** light. The **degree of polarization** is

$$
P=\frac{\sqrt{S_1^2+S_2^2+S_3^2}}{S_0},
$$

$P=1$ for a fully polarized beam and $P=0$ for an unpolarized one. For a fully polarized beam the normalised Stokes vector $\vec u=\vec S/S_0$ is a unit vector, and the map $\vec J\mapsto\vec u$ sends rays to points of the unit sphere: the **Poincaré sphere**. Right and left circular polarizations are the poles, linear polarizations form the equator, and the antipode of a polarization is the orthogonal one.

The Hermitian pairing $\langle \vec J_A,\vec J_B\rangle:=\vec J_A^\dagger\vec J_B$ (comma notation, no bar) is the overlap of two Jones vectors; its modulus is $\sqrt{S_{0,A}S_{0,B}}$ times the absolute value of the cosine of half the angle between the Poincaré points of the two beams, and it sets the visibility of the interference between them.

## The Coherence Biquaternion and the Poincaré Sphere

### The Coherence Biquaternion

The polarization of a beam is encoded in its **coherence biquaternion**: the rank-one idempotent $\tilde\Pi_{\mathrm{id},\vec u}=\tfrac12(e_t+i\vec u)$ for a fully polarized beam, or the ensemble average for a partially polarized one. It is Hermitian, positive semidefinite, and of unit trace, so it is an element of the Hermitian sector $\mathbb{B}_{\Psi}$. Writing the two independent Hermitian combinations as the algebra basis, the coherence biquaternion is

$$
\tilde{Ϛ}_{\Psi}=\tfrac12\left(S_0e_t+i\,S_1\vec e_x+i\,S_2\vec e_y+i\,S_3\vec e_z\right)
=\tfrac12\left(S_0e_t+i\,\sum_{\imath\in\{x,y,z\}} S_{\imath}\vec e_{\imath}\right),
\qquad \tilde{Ϛ}_{\Psi}=\tilde{Ϛ}_{\Psi}^{*} .
$$

The factor $i$ on the vector part is what makes the vector part Hermitian: the units $\vec e_{\imath}$ are anti-Hermitian, so $i\vec e_{\imath}$ is Hermitian, and the coefficients $S_{\imath}$ are real. The scalar part $S_0/2$ is real.

### The Biquaternion Norm

The biquaternion norm of the coherence biquaternion is

$$
\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\tilde{Ϛ}_{\Psi}\tilde{Ϛ}_{\Psi}^{\natural}
=\tfrac14\left(S_0^2-S_1^2-S_2^2-S_3^2\right)
=\tfrac14\left(S_0^2-\vec S^2\right).
$$

This is the algebra's **indefinite** form on $\mathbb{B}_{\Psi}$: with $\tilde{Q}=h_t\,e_t+i(h'_x\,\vec e_x+h'_y\,\vec e_y+h'_z\,\vec e_z)$, the biquaternion norm is $\langle\tilde{Q}\rangle_{\natural}=h_t^2-(h'_x)^2-(h'_y)^2-(h'_z)^2$, of inertia $(1,3)$ on the four real parameters. The **degree of polarization** is read off it:

$$
P^2=1-\frac{4\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}{S_0^2}.
$$

### The Cone as the Poincaré Sphere

The fully polarized states are $P=1$, that is

$$
\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=0 .
$$

This is the **biquaternion-norm cone** of $\mathbb{B}_{\Psi}$, and it is exactly the cone of idempotents: a rank-one idempotent satisfies $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ and $\langle\tilde Q_{\mathrm{id}}\rangle_{\natural}=0$, and conversely a Hermitian element of the cone with unit trace is a pure state. Normalising $S_0=1$, the cone is

$$
S_1^2+S_2^2+S_3^2=1 ,
$$

which is the **Poincaré sphere**. The identification is therefore

$$
\boxed{\;\text{fully polarized states}=\text{the biquaternion-norm cone of }\mathbb{B}_{\Psi}=\text{the Poincaré sphere}\;}
$$

for the beam, and the same cone is the Hermitian idempotent sphere of the sector. The unpolarized state $S_0\neq0$, $\vec S=0$ is the centre of the ball; the partially polarized states are the interior points $0<P<1$; and the closure of the interior is the ball of radius $S_0$, with the cone as its boundary. Depolarization moves the coherence biquaternion inward along a radius, and the cone is the extremal boundary where the coherence is complete.

## Polarizers and Phase Shifters as Algebra Elements

The two elementary optical elements, the polarizer and the phase shifter, are in the algebra an **idempotent** and a **rotor**, and the contrast between the two is the content of this section.

**The polarizer.** A polarizer that transmits the polarization $\vec u$ is the rank-one idempotent of $\mathbb{B}_{\Psi}$

$$
\tilde\Pi_{\mathrm{id},\vec u} = \tfrac12\left(e_t + i\vec u\right),
\qquad
\tilde\Pi_{\mathrm{id},\vec u}^2 = \tilde\Pi_{\mathrm{id},\vec u},
\qquad
\tilde\Pi_{\mathrm{id},\vec u}^{\dagger} = \tilde\Pi_{\mathrm{id},\vec u},
$$

the same element that the wave article identifies as the flagpole of a circular polarization. Its action on the coherence biquaternion is the rank-one projection

$$
\tilde{Ϛ}_{\Psi} \;\longmapsto\; \tilde\Pi_{\mathrm{id},\vec u}\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},\vec u} = 2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},\vec u}\right)\tilde\Pi_{\mathrm{id},\vec u},
$$

which holds because a rank-one idempotent satisfies $\tilde Q_{\mathrm{id}}\tilde{Ϛ}_{\Psi}\tilde Q_{\mathrm{id}} = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde Q_{\mathrm{id}}^{*})\tilde Q_{\mathrm{id}}$, the trace reading $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde Q_{\mathrm{id}}^{*})=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde Q_{\mathrm{id}})$ being the same number at normalisation, the star being inert and the unstarred trace real and non-negative. The result is Malus' law,

$$
2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},\vec u}\right) = \tfrac12\left(S_0 + \vec u\cdot\vec S\right),
$$

so the transmitted intensity follows the cosine of the angle between the polarizer axis and the Stokes vector. The two opposite axes give complementary idempotents,

$$
\tilde\Pi_{\mathrm{id},\vec u} + \tilde\Pi_{\mathrm{id},-\vec u} = e_t,
\qquad
\tilde\Pi_{\mathrm{id},-\vec u}\,\tilde\Pi_{\mathrm{id},\vec u} = 0 ,
$$

which is the algebraic statement that two orthogonal polarizations are mutually exclusive: the idempotent of one annihilates the other. This orthogonality is what makes the Stokes sphere a sphere of states rather than of directions.

**The phase shifter.** A phase shifter that retards one circular component relative to the other is the rotor

$$
\tilde U_{\vec u}(\theta_{\mathrm{stk}}) = \exp(\theta_{\mathrm{stk}}\vec u/2) = \cos\tfrac{\theta_{\mathrm{stk}}}{2}\,e_t + \sin\tfrac{\theta_{\mathrm{stk}}}{2}\,\vec u \in \mathbb{B}_{H},
$$

acting by $\tilde{Ϛ}_{\Psi} \mapsto \tilde U\tilde{Ϛ}_{\Psi}\,\tilde U^{*}$ with $\tilde U^{*} = \tilde U_{\vec u}(-\theta_{\mathrm{stk}}) = \tilde U_{\vec u}^{-1}$. It fixes $S_0$ and the component $\vec u\cdot\vec S$, and rotates the transverse part of $\vec S$ about $\vec u$ by the angle $\theta_{\mathrm{stk}}$: the phase shifter is a **rotation of the Poincaré sphere**. This is the Faraday effect, with $\vec u$ the propagation direction and $\theta_{\mathrm{stk}}$ proportional to the Verdet constant and the path; in a birefringent medium the same rotor has $\vec u$ the optic axis and $\theta_{\mathrm{stk}}$ the retardation.

**Two kinds of operation.** The polarizer is an idempotent: it projects, lowers the degree of polarization and is not invertible, and applying it twice changes nothing further. The phase shifter is a rotor: it is $*$-unitary, preserves the degree of polarization, and is reversible. A general optical element is a product of the two — a rotor for the retardation and an idempotent for the absorption — and the Jones calculus is this statement in matrix form, while the algebra states it as the two elementary operations of $\mathbb{B}_{\Psi}$. For a partial absorber the second factor is not an idempotent but a positive Hermitian element; the canonical form of the general element is the Cartan pair, read in *The Polar Decomposition of a Jones Matrix: Diattenuation, Retardance and Polarizers*.

## Pancharatnam's In-Phase Criterion

Two beams with Jones vectors $\vec J_A$ and $\vec J_B$ can interfere. The intensity of the sum is

$$
|\vec J_A+\vec J_B|^2=|\vec J_A|^2+|\vec J_B|^2+2\,\mathrm{Re}\,\langle \vec J_A,\vec J_B\rangle ,
$$

so the interference term is governed by the complex overlap $\langle \vec J_A,\vec J_B\rangle$. Pancharatnam's criterion defines the **phase difference** between two polarization states as

$$
\arg\langle \vec J_A,\vec J_B\rangle=\arg\left(\vec J_A^\dagger\vec J_B\right),
$$

with the convention that states are **in phase** when $\langle \vec J_A,\vec J_B\rangle$ is real and positive. This is the natural definition because it is the phase that appears in the interference of the two beams: when $\langle \vec J_A,\vec J_B\rangle$ is real and positive the beams add constructively.

The criterion is not transitive, and that is the source of the geometric phase. If $A$ is in phase with $B$ and $B$ with $C$, then $A$ need not be in phase with $C$: the product

$$
\langle \vec J_A,\vec J_B\rangle\langle \vec J_B,\vec J_C\rangle\langle \vec J_C,\vec J_A\rangle
$$

is in general complex, and its argument is the **Pancharatnam phase** of the circuit $A\to B\to C\to A$,

$$
\gamma_{\mathrm{Panch}}=-\arg\Bigl(\langle \vec J_A,\vec J_B\rangle\langle \vec J_B,\vec J_C\rangle\langle \vec J_C,\vec J_A\rangle\Bigr).
$$

The phase is a property of the closed circuit of polarization states and not of the individual overlaps. It is the discrete version of the holonomy of a connection, and the next sections identify the connection.

## The Pancharatnam Connection and Its Curvature

### The Connection on the Ray Space

For a smooth family of polarizations, write the two-component amplitude in the circular basis, $(E_R,E_L)$, in the standard form with the Poincaré angles $(\theta,\theta_{\mathrm{azm}})$ of the state,

$$
(E_R,E_L)=\left(\cos\tfrac{\theta}{2},\ \sin\tfrac{\theta}{2}\,\exp(i\theta_{\mathrm{azm}})\right),
$$

normalised to $S_0=1$; the phase of the first component is a choice of representative, and the second is the relative phase. The circular basis is the one in which the axes of the parametrisation are the axes of the sphere: the polar component of the Stokes vector is the difference of the two intensities and the equatorial pair is carried by their relative phase, so that, with the two circular senses named in the sign convention of $S_3$, the amplitude above carries exactly the Stokes vector $\vec u=(\sin\theta\cos\theta_{\mathrm{azm}},\sin\theta\sin\theta_{\mathrm{azm}},\cos\theta)$. Differentiating,

$$
\langle \vec J,\partial\vec J/\partial \theta\rangle=0,\qquad
\langle \vec J,\partial\vec J/\partial \theta_{\mathrm{azm}}\rangle=i\sin^2\tfrac{\theta}{2}.
$$

The **Pancharatnam connection** is the imaginary part of the overlap with the derivative. In the horizontal representative, the condition in which the amplitude accumulated along the azimuthal circles carries no phase beyond the connection, it is

$$
\boxed{\;\mathcal A=i\,\langle \vec J,d\vec J\rangle
=i\,\langle \vec J,\partial\vec J/\partial \theta_{\mathrm{azm}}\rangle\,d\theta_{\mathrm{azm}}
=-\sin^2\tfrac{\theta}{2}\,d\theta_{\mathrm{azm}}
=-\tfrac12\left(1-\cos\theta\right)d\theta_{\mathrm{azm}}\;}.
$$

The connection is real, as it must be for a phase; it is the connection whose parallel transport keeps neighbouring states in Pancharatnam's sense of being in phase. The overall phase of $\vec J$ is the redundancy, and $\mathcal A$ is representative-dependent, but its integral around a closed circuit is not.

### The Criterion and the Transport

The in-phase criterion is itself a rule of transport. If the state at $r'_t+dr'_t$ is to be in phase with the state at $r'_t$, then the overlap $\langle \vec J(r'_t),\vec J(r'_t+dr'_t)\rangle$ must be real and positive, that is

$$
\mathrm{Im}\,\langle \vec J,d\vec J/dr'_t\rangle=0
$$

along the transport. A family of states satisfying this condition is **horizontal** for the connection: it is the family obtained by Pancharatnam transport, and the prescription is the optical analogue of parallel transport. The connection $\mathcal A=i\langle \vec J,d\vec J\rangle$ is the one-form whose integral gives the residual phase when the states are compared in a fixed representative rather than along the horizontal transport.

The residual phase is a property of closed circuits only. If the representatives are changed by the real re-phasing angle $\theta_{\mathrm{pha},k}$, $\vec J_{\imath}\mapsto \exp(i\theta_{\mathrm{pha},k})\vec J_{\imath}$, the overlaps change by $\exp(i(\xi_{k+1}-\xi_{\imath}))$, and the product around a closed sequence is unchanged because the phases telescope. Hence the Pancharatnam phase of a circuit is invariant, while the phase $\arg\langle \vec J_A,\vec J_B\rangle$ of a pair is not: the physical content of a pair of states is the interference visibility $|\langle \vec J_A,\vec J_B\rangle|$, and the physical content of a circuit is the closed-loop phase. This is the same distinction that the symplectic article draws between the potential and the symplectic form: the local object is representative-dependent, the loop integral is not.

### The Curvature and the Half-Solid-Angle Rule

The curvature of the connection is

$$
\boxed{\;\mathcal F=d\mathcal A
=-\tfrac12\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}
=-\tfrac12\,d\theta_{\mathrm{sol}}\;},
$$

where $d\theta_{\mathrm{sol}}=\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}$ is the area form of the unit sphere. The curvature is a constant multiple of the area form, so the holonomy of any closed circuit is $-1/2$ times the enclosed solid angle:

$$
\boxed{\;\gamma_{\mathrm{Panch}}=\oint\mathcal A
=\int\!\!\int_{\text{enclosed}}\mathcal F
=-\frac12\,\theta_{\mathrm{sol},\text{enclosed}}\;}.
$$

This is **Pancharatnam's half-solid-angle rule**. The factor $\tfrac12$ is the mark of the double cover: the curvature is half the area form, so the total flux over the whole sphere is $2\pi$ rather than $4\pi$, and the connection is the vector potential of a half-strength point degeneracy at the centre of the Poincaré sphere. The same factor appeared in the companion article on the Berry phase and, in the double cover of the rotor, in the rigid-body article.

### Verification on the Sphere

Two checks fix the sign and the factor.

**Latitude circle.** For a circuit of constant polar angle $\theta_0$,

$$
\gamma_{\mathrm{Panch}}=\oint\mathcal A
=-\tfrac12\left(1-\cos\theta_0\right)\cdot2\pi
=-\tfrac12\,\theta_{\mathrm{sol}} ,
$$

with $\theta_{\mathrm{sol}}=2\pi(1-\cos\theta_0)$ the solid angle of the cap. Numerically, accumulating the discrete overlaps $\langle \vec J(\theta_0,\theta_{\mathrm{azm},k}),\vec J(\theta_0,\theta_{\mathrm{azm},k+1})\rangle$ around the circle reproduces $\pm\theta_{\mathrm{sol}}/2$ precisely; the sign is the one fixed by the convention $\gamma_{\mathrm{Panch}}=-\arg\prod_{\imath}\langle \vec J_{\imath},\vec J_{k+1}\rangle$.

**Spherical triangle.** For three states $A,B,C$, the discrete product

$$
\arg\Bigl(\langle \vec J_A,\vec J_B\rangle\langle \vec J_B,\vec J_C\rangle\langle \vec J_C,\vec J_A\rangle\Bigr)
$$

equals $+\theta_{\mathrm{sol},ABC}/2$, where $\theta_{\mathrm{sol},ABC}$ is the signed solid angle of the triangle they define, positive for the orientation $A\to B\to C$; hence $\gamma_{\mathrm{Panch}}=-\theta_{\mathrm{sol},ABC}/2$. This is Pancharatnam's original three-polarizer result. Girard's theorem for a spherical triangle of angles $\theta_{\mathrm{stk}},\beta,\gamma$ gives

$$
\theta_{\mathrm{sol},ABC}=\theta_{\mathrm{stk}}+\beta+\gamma-\pi ,
$$

so the phase is read off the angles of the triangle on the Poincaré sphere, which is what makes the effect measurable: the angles are the orientations of the polarizers in the laboratory.

## The Three-Polarizer Experiment

The experimental realisation is a sequence of three polarizers with axes $A$, $B$, $C$, followed by an analyser. The beam that passes is the projection of the input onto the three successive directions; the resulting complex amplitude is proportional to

$$
\langle \vec J_A,\vec J_B\rangle\langle \vec J_B,\vec J_C\rangle\langle \vec J_C,\vec J_A\rangle ,
$$

and its phase is the Pancharatnam phase. Rotating one polarizer around the sphere changes the enclosed solid angle and therefore the interference phase; the fringe shift measures the solid angle directly.

Three cases of the rule are worth recording. For **three linear polarizers equally spaced** in azimuth (axes at $0^\circ,60^\circ,120^\circ$) all three states lie on the equator, the circuit is degenerate, and the enclosed region is a hemisphere; the product $\langle \vec J_A,\vec J_B\rangle\langle \vec J_B,\vec J_C\rangle\langle \vec J_C,\vec J_A\rangle$ is real and negative, so the Pancharatnam phase is $\pi$, that is, $-\frac12$ of the hemisphere's solid angle $2\pi$. For **three polarizers whose axes return to the start**, the circuit is traversed out and back, the enclosed area vanishes, and the phase returns to zero modulo $2\pi$. For a circuit whose enclosed region is a **hemisphere** — for instance a circuit that lies on a great circle, or any circuit that splits the sphere into two halves of equal area — the phase reaches $\pi$ in magnitude, which is the largest value the half-solid-angle rule gives when the enclosed solid angle is taken as the smaller of the two regions (at most $2\pi$); the sign distinguishes the two senses of encirclement. The effect is classical and its magnitude is a pure number times the solid angle.

## The Biquaternion-Norm Reading of the Phase

The geometric phase has an algebraic interpretation in terms of the biquaternion norm. The circuit of polarization states is a circuit on the cone $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=0$ of the Hermitian sector, and the connection's curvature, $-\frac12$ times the area form of the sphere, is a structure on that cone. The cone is the extremal boundary of the coherence ball, and the phase is an obstruction to flattening the boundary: it is the curvature of the natural connection on the cone. In the language of the preceding articles, the connection lives on the level set of the biquaternion norm, exactly as the Souriau form does on the coadjoint orbit and the Hannay connection does on the sphere of directions.

The analogy with the dynamical case is exact at the level of the geometry. For the classical spin of the companion article the transported object is the vector $\tilde S_{\Psi}$, and the holonomy of a circuit is the **full** solid angle $\theta_{\mathrm{sol}}$. For the optical case the transported object is the **ray** $\vec J$ — the amplitude, not its Stokes vector — and the holonomy is half the solid angle, $-\theta_{\mathrm{sol}}/2$. The factor of $2$ between the two is the double cover: the amplitude is the spinor whose bilinear is the Stokes vector, and the transport of the spinor is half as fast in phase as the transport of its bilinear. The two articles describe one geometry with two objects, the vector and the spinor, and the ratio of the phases is the ratio of their squares.

## What Is Structural and What Is Familiar

**Familiar, rewritten.** The Stokes parameters, the degree of polarization, the Poincaré sphere, the use of the Jones vector, and the interference of polarized beams are standard classical optics, cited as such. Pancharatnam's discovery of the phase and its measurement through polarizer sequences are standard, and the relation of the phase to the solid angle is the standard half-solid-angle rule.

**Structurally the algebra's.**

1. The coherence matrix is an element of the Hermitian sector $\mathbb{B}_{\Psi}$; written as a biquaternion, it is $\tilde{Ϛ}_{\Psi}=\frac12(S_0e_t+i \sum_{\imath\in\{x,y,z\}} S_{\imath}\vec e_{\imath})$.
2. The biquaternion norm on $\mathbb{B}_{\Psi}$ is indefinite, $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\frac14(S_0^2-\vec S^2)$, and the **degree of polarization** is $P^2=1-4\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}/S_0^2$.
3. The fully polarized states are the **biquaternion-norm cone** $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=0$, which after normalisation is the Poincaré sphere; it is simultaneously the Hermitian idempotent sphere of the sector. The unpolarized state is the centre, and the partially polarized states are the interior.
4. The Pancharatnam connection on the cone has curvature $-\frac12\,d\theta_{\mathrm{sol}}$, half the area form, so the phase around a circuit is $-\frac12$ of the enclosed solid angle, and the three-polarizer rule and Girard's theorem follow.
5. The half-strength curvature and the half-solid-angle rule are the double-cover factor: the amplitude is the spinor of the Stokes vector, and the dynamical counterpart of the same geometry gives the full solid angle.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the polarization's solid angle, and the projection read is the geometric phase.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

Pancharatnam's phase is the classical optical geometric phase, and in the biquaternion algebra it is the holonomy of the natural connection on the biquaternion-norm cone of the Hermitian sector.

- A beam's polarization is described by its coherence biquaternion $\tilde{Ϛ}_{\Psi}=\frac12(S_0e_t+i \sum_{\imath\in\{x,y,z\}} S_{\imath}\vec e_{\imath})\in\mathbb{B}_{\Psi}$, with $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\frac14(S_0^2-\vec S^2)$ and degree of polarization $P^2=1-4\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}/S_0^2$.
- The fully polarized states are the cone $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=0$, which is the Poincaré sphere after normalisation and the Hermitian idempotent sphere of $\mathbb{B}_{\Psi}$; the unpolarized state is the centre and the partially polarized states the interior.
- Pancharatnam's in-phase criterion, $\arg\langle \vec J_A,\vec J_B\rangle$, defines the connection $\mathcal A=i\langle \vec J,d\vec J\rangle=-\frac12(1-\cos\theta)d\theta_{\mathrm{azm}}$ on the ray space, in the horizontal representative of the amplitude written in the circular basis.
- The curvature is $\mathcal F=-\frac12\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}=-\frac12\,d\theta_{\mathrm{sol}}$, so the phase around a circuit is $-\frac12$ of the enclosed solid angle; the three-state rule is $\gamma_{\mathrm{Panch}}=-\arg(\langle \vec J_A,\vec J_B\rangle\langle \vec J_B,\vec J_C\rangle\langle \vec J_C,\vec J_A\rangle)=-\theta_{\mathrm{sol},ABC}/2$, and Girard's theorem gives $\theta_{\mathrm{sol},ABC}=\theta_{\mathrm{stk}}+\beta+\gamma-\pi$.
- The dynamical counterpart (Hannay's angle) transports the Stokes vector rather than the amplitude and accumulates the full solid angle; the factor $\tfrac12$ is the double cover, the amplitude being the spinor of the Stokes vector.

The phase is classical: it is measured by the shift of interference fringes of an ordinary light beam through ordinary polarizers, and it is computed from the geometry of the Poincaré sphere.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec J=(E_x,E_y)$ | Jones vector of the beam |
| $\langle \vec J_A,\vec J_B\rangle=\vec J_A^\dagger\vec J_B$ | Hermitian pairing of Jones vectors (comma notation, no bar) |
| $S_0,\vec S=(S_1,S_2,S_3)$ | Stokes parameters |
| $P=\sqrt{\vec S^2}/S_0$ | Degree of polarization |
| $\tilde{Ϛ}_{\Psi}=\frac12(S_0e_t+i \sum_{\imath\in\{x,y,z\}} S_{\imath}\vec e_{\imath})\in\mathbb{B}_{\Psi}$ | Coherence biquaternion |
| $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\frac14(S_0^2-\vec S^2)$ | Biquaternion norm; indefinite on $\mathbb{B}_{\Psi}$ |
| $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=0$ | Cone: fully polarized states = Poincaré sphere = idempotents |
| $\vec u=(\sin\theta\cos\theta_{\mathrm{azm}},\sin\theta\sin\theta_{\mathrm{azm}},\cos\theta)$ | Unit Stokes vector on the Poincaré sphere |
| $\vec J(\theta,\theta_{\mathrm{azm}})=(\cos\frac\theta2,\sin\frac\theta2\exp(i\theta_{\mathrm{azm}}))$ | Normalised Jones vector |
| $\mathcal A=-\frac12(1-\cos\theta)d\theta_{\mathrm{azm}}$ | Pancharatnam connection |
| $\mathcal F=-\frac12\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}$ | Curvature, half the area form |
| $\gamma_{\mathrm{Panch}}=-\frac12\theta_{\mathrm{sol}}$ | Pancharatnam phase (half-solid-angle rule) |
| $\theta_{\mathrm{sol},ABC}=\theta_{\mathrm{stk}}+\beta+\gamma-\pi$ | Signed solid angle of a spherical triangle (Girard's theorem) |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- S. Pancharatnam, "Generalized theory of interference, and its applications," *Proceedings of the Indian Academy of Sciences A* **44** (1956) 247–262, for the phase and the three-polarizer result.
- M. V. Berry, "The adiabatic limit and the semiclassical limit," *Journal of Physics A* **17** (1984) 1225–1233, for the geometric phase in the adiabatic transport of polarization.
- M. V. Berry, "Quantal phase factors accompanying adiabatic changes," *Proceedings of the Royal Society A* **392** (1984) 45–57, for the geometric phase of which Pancharatnam's is the optical instance.
- R. Bhandari, "Polarization of light and topological phases," *Physics Reports* **281** (1997) 1–64, for a review of Pancharatnam's phase and its experiments.
- A. Shapere and F. Wilczek (eds.), *Geometric Phases in Physics* (World Scientific, 1989), for the unified treatment of the optical and quantum phases.
- M. Born and E. Wolf, *Principles of Optics* (Cambridge, 1999), for the Stokes parameters, the Poincaré sphere, and the coherence matrix.
- G. B. Airy, "On the composition and resolution of streams of polarized light from different sources," *Transactions of the Cambridge Philosophical Society* **9** (1852) 399, for the early interference of polarized beams.
- J. H. Hannay, "Angle variable holonomy in adiabatic excursion of an integrable Hamiltonian," *Journal of Physics A* **18** (1985) 221–230, for the dynamical counterpart of the same geometry.
- William E. Baylis, *Geometry of Paravector Space, with Applications to Relativistic Physics* (University of Windsor lecture, 2003), for the polarizer as the idempotent $\tfrac12(1+\vec u)$ and the phase shifter as the Stokes-space rotation $\exp(i\vec u\theta_{\mathrm{stk}}/2)$ — the two operations transcribed into the series' conventions in *Polarizers and Phase Shifters as Algebra Elements* above.
