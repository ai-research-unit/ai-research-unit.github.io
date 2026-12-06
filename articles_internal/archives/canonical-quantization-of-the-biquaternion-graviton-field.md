# __Canonical Quantization of the Biquaternion Graviton Field__

## Introduction

The graviton is the quantum of the metric's deviation from flatness: the massless spin-two field of the linearized Einstein theory. As a classical field equation the linearized Einstein equation belongs to the companion subcategory on the relativistic theory of higher spins; the present article takes that equation as given and develops the **canonical quantization** of the field in the biquaternion framework: the local symmetry and the constraint structure, the count of physical polarizations, the transverse-traceless mode expansion, the commutators, the Fock space, and the propagator.

The framework's account of the graviton is the cleanest illustration of how it builds a higher-spin field. The graviton's carrier is the **symmetric trace-free square of the material vector**, and its decomposition is the framework's own:

**Frame.** Displays are read in the $\mathbb{B}$ frame, with the derivative $\partial/\partial R_{\imath}$ and the coefficients $Q_{\imath}=q_{\imath}+iq'_{\imath}$, written out in full as $Q_t=q_t+i q'_t$ and $Q_{\imath}=q_{\imath}+i q'_{\imath}$, with $q_t=h_t$, $q'_t=r'_t$, $q_{\imath}=x_{\imath}$ and $q'_{\imath}=h'_{x_k}$. The reading used below is the material one, $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$: the labels are summed directly with the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, and the d'Alembertian is $\Box_\Phi=\sum_{\imath}\partial^2/\partial R_{\imath}^2$, whose one minus on the time term is the square of the $i$ in $Q_t$, not a declared sign.

$$
\boxed{\;\left(V\odot V\right)_{\text{sym}} = 0\oplus 2 ,
\qquad
6 = 1+5\;},
$$

so that the symmetric square of the material triplet contains a scalar (the trace) and a spin-two piece, and the trace removal leaves the spin-two carrier of dimension five. This is the same construction that produced the spin-one field (the material vector $V$ itself, dimension three) and the spin-$\tfrac32$ field (the material vector tensored with the spinor, with the $\gamma$-trace removed); the graviton is the case in which the material vector is tensored with itself, symmetrized, and made traceless. The three articles together are the framework's uniform account of the spin content of this subcategory.

The article is organized as follows. The linearized field and its local symmetry are stated, and the invariant content is identified. The degrees of freedom are counted: ten components of a symmetric tensor, four removed by the representative, four more by the constraints, leaving the two transverse-traceless polarizations; the transverse-traceless projector is constructed, its idempotency, its trace and its action on the connection and trace modes are verified, and the rank count confirms the dimension two. The canonical quantization is then carried out: the mode expansion, the commutators, the Fock space, and the bosonic statistics. The propagator, the fixing the representative with its vector ghosts, and the coupled theory are recorded, the biquaternion interpretation of the symmetric square is developed, and the article closes with the accounting of what the algebra supplies and what is imported.

- Companion article *Canonical Quantization of the Biquaternion Maxwell Field*, for the massless connection and the subsidiary condition that the graviton's covariant quantization parallels.
- Companion article *The Minimal Coupling in Biquaternionic Form*, for the local transformation and the covariant derivative.
- Companion article *The Spin–Statistics Theorem in Biquaternionic Form*, for the bosonic statistics of integer-spin fields.
- Companion article *The Dirac Equation in Biquaternionic Form*, for the unit metric $\delta_{\imath\jmath}$ and the spinor carrier used in the spin-$\tfrac32$ comparison.

## The Linearized Field and Its Local Symmetry

### The Field and the Quadratic Action

The linearized theory is the expansion of the Einstein–Hilbert action to second order in the perturbation. With $g_{\imath\jmath}=\delta_{\imath\jmath}+h_{\imath\jmath}$, the action is

$$
S = \frac12\int d^4r\left(\sum_{\imath,\jmath,\rho}\partial/\partial R_{\imath} h_{\jmath\rho}\partial/\partial R_{\imath} h_{\jmath\rho}
-2\sum_{\imath,\jmath,\rho}\partial/\partial R_{\imath} h_{\imath\jmath}\partial/\partial R_\rho h_{\jmath\rho}
+2\sum_{\imath,\jmath}\partial/\partial R_{\imath} h_{\imath\jmath}\partial/\partial R_{\jmath} h
-\sum_{\imath}\partial/\partial R_{\imath} h\,\partial/\partial R_{\imath} h\right),
$$

with $h=\sum_{\imath,\jmath}\delta_{\imath\jmath}h_{\imath\jmath}$ the trace, and the field equation is the linearized Einstein equation

$$
\Box_\Phi h_{\imath\jmath}-2\sum_\rho\partial/\partial R_{(\imath}\,\partial/\partial R_\rho h_{\jmath)\rho}+\partial/\partial R_{\imath}\,\partial/\partial R_{\jmath} h
-\delta_{\imath\jmath}\left(\Box_\Phi h-\sum_{\rho,\sigma}\partial^2/\partial R_\rho\partial R_\sigma h_{\rho\sigma}\right)
= -\kappa^2\,T_{\imath\jmath} .
$$

The equation is the linearization of the Einstein equation about flat space, and its solutions are the gravitational waves.

### The Local Symmetry

The linearized theory is invariant under the local transformation

$$
h_{\imath\jmath}\;\longmapsto\;h_{\imath\jmath}+\partial/\partial R_{\imath}\,\zeta_{\jmath}+\partial/\partial R_{\jmath}\,\zeta_{\imath} ,
$$

with $\zeta_{\imath}$ an arbitrary vector field. The transformation is the linearization of a diffeomorphism, and it is the spin-two analogue of the abelian local transformation: the parameter is a vector rather than a scalar, and the field shifts by its symmetric gradient. The invariant content of the linearized field is the linearized Riemann tensor

$$
\mathrm{Riem}_{\imath\jmath\rho\sigma} = \tfrac12\left(\partial/\partial R_{\jmath}\,\partial/\partial R_\rho h_{\imath\sigma}+\partial/\partial R_{\imath}\,\partial/\partial R_\sigma h_{\jmath\rho}
-\partial/\partial R_{\jmath}\,\partial/\partial R_\sigma h_{\imath\rho}-\partial/\partial R_{\imath}\,\partial/\partial R_\rho h_{\jmath\sigma}\right),
$$

which is invariant under the shift because the shift is a gradient, and which is the field strength of the graviton. The trace-reversed field $\bar{h}_{\imath\jmath}=h_{\imath\jmath}-\tfrac12\delta_{\imath\jmath}h$ simplifies the equation, and the **de Donder** (harmonic) condition $\sum_{\imath}\partial/\partial R_{\imath}\bar{h}_{\imath\jmath}=0$ reduces it to the wave equation $\Box_\Phi\bar{h}_{\imath\jmath}=-\kappa^2 T_{\imath\jmath}$, exactly as the Lorenz condition reduces the Maxwell equation.

### The Local Symmetry as Coordinate Freedom

The graviton's local symmetry has an interpretation that the vector case does not share. The parameter $\zeta_{\imath}$ is the infinitesimal displacement of a coordinate transformation, $x_{\imath}\mapsto x_{\imath}+\zeta_{\imath}$, so that the transformation of $h_{\imath\jmath}$ is not a symmetry of a physical field but a relabeling of the coordinates: two tensor fields related by the shift describe the same geometry. The redundancy is therefore the statement that the metric's components overcount the geometry by the freedom to choose coordinates, and the equivalence principle — the statement that the gravitational field can be transformed away locally — is the physical content of the redundancy.

The framework's interpretation is that the parameter is a **material vector**: the coordinate displacement lies in the same representation as the field's indices, and the transformation is the symmetric gradient of that vector. This is the structural difference from the vector field's local symmetry, whose parameter is a scalar function, and from the non-abelian case, whose parameter is a Lie-algebra element; for the graviton the parameter and the field live in the same material representation, which is why the structure is the one of diffeomorphisms rather than of an internal group. What the framework does not supply is the interpretation: that the redundancy is coordinate freedom, and that it is the equivalence principle, are imported statements about gravity, not algebraic consequences.

### The Residual Redundancy and the Physical Content

The De Donder fixing condition does not exhaust the redundancy: transformations with $\Box_\Phi\zeta_{\imath}=0$ preserve it, and the residual redundancy can be used to remove further components. The physical content is what survives both the redundancy and the constraints, and it is identified most cleanly in the transverse-traceless decomposition, to which the next section turns.

## The Count of Degrees of Freedom

### The Component Count

A symmetric tensor $h_{\imath\jmath}$ has ten independent components. The local transformation $h_{\imath\jmath}\mapsto h_{\imath\jmath}+\partial/\partial R_{\imath}\,\zeta_{\jmath}+\partial/\partial R_{\jmath}\,\zeta_{\imath}$ removes four, the four components of $\zeta_{\imath}$, leaving six. The field equation is second order and the fixing conditions are the constraints that remove four more on shell — the four components of the de Donder condition, one of which is the Hamiltonian constraint and three of which are the momentum constraints — leaving

$$
\boxed{\;10-4-4 = 2\;}
$$

physical polarizations. These two are the transverse-traceless modes: transverse to the propagation direction and traceless, the two helicities $\pm2$ of the graviton.

### The Transverse-Traceless Projector

The projection is performed by the transverse-traceless projector. For a wave vector $\vec\nu_\Phi$ with transverse metric $\Pi_{ij}=\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$, the projector on symmetric spatial tensors is

$$
P_{ij,\imath l} = \tfrac12\left(\Pi_{i\imath}\Pi_{jl}+\Pi_{il}\Pi_{j\imath}\right)-\tfrac12\,\Pi_{ij}\Pi_{\imath l} ,
$$

and it has the defining properties

$$
\boxed{\;P^2 = P ,
\qquad
\mathrm{tr}\,P = 2 ,
\qquad
P_{ij,\imath l}\left(k_{\imath}\zeta_l+2\pi\nu_{l}\zeta_{\imath}\right) = 0 ,
\qquad
P_{ij,\imath l}\,\delta_{\imath l} = 0\;},
$$

idempotent, of trace two, and annihilating both the pure gradient modes $\nu_{i}\zeta_j+\nu_{j}\zeta_i$ and the trace mode $\delta_{ij}$. The rank of the space spanned by the pure gradient modes and the trace was computed to be four, so that the transverse-traceless complement has dimension

$$
6-4 = 2 ,
$$

in agreement with the component count. The two explicit polarizations, $\varepsilon^{+}_{ij}=\vec u_{x_i}\vec u_{x_j}-\vec u_{y_i}\vec u_{y_j}$ and $\varepsilon^{\times}_{ij}=\vec u_{x_i}\vec u_{y_j}+\vec u_{y_i}\vec u_{x_j}$, were verified to be fixed points of the projector — transverse, traceless, and spanning the two-dimensional space.

### The Biquaternion Form of the Count

In the framework the carrier is the symmetric square of the material triplet, $V\odot V$, of dimension six, and the trace with the bilinear form removes the spin-zero singlet:

$$
V\odot V = 0\oplus 2 ,
\qquad
6 = 1+5 .
$$

The spin-two piece has dimension five, which is $2s+1$ at $s=2$; it is the carrier of the massive graviton of the Fierz–Pauli theory. The local symmetry of the massless theory then removes the three components of helicity $\pm1$ and $0$ that the five-dimensional carrier contains, leaving the two helicities $\pm2$. The framework's count is therefore: symmetric square six, trace removal one, leaving five; removal of the redundancy three, leaving two. The first step is algebraic — it is the trace removal with the algebra's bilinear form — and the second is the structure, exactly as in the vector and Rarita–Schwinger cases. The component count of the preceding paragraph, $10-4-4=2$, is the same statement written in spacetime indices; the framework's version organizes it by the decomposition of the tensor product rather than by the labels of the components.

## Helicity and the Massless Little Group

The masslessness of the graviton is what fixes the number two, and the reason is the representation theory of the little group. A massless particle's momentum is left invariant by the Euclidean group of the plane transverse to it, $\mathrm{ISO}(2)$, and the $*$-unitary representations of that group are labelled by a single number, the **helicity** $h$, together with a continuous label that a physical, local field must set to zero. For a field of a given Lorentz type the allowed helicities are finite in number, and for a field that is single-valued — one that returns to itself after a rotation by $2\pi$ — the helicity is an integer.

The material vector $V$ is a three-dimensional representation of the rotation group, and under the massless little group it decomposes into the helicities $+1$, $-1$ and $0$, the third being the longitudinal component. The graviton's carrier, the symmetric square $V\odot V$, decomposes correspondingly into

$$
V\odot V \;\to\; h=+2,\;+1,\;0,\;-1,\;-2 ,
$$

with the $\pm1$ and $0$ components being the lower helicities that the tensor product contains. The local symmetry of the massless theory removes the $\pm1$ and $0$ states, leaving the $\pm2$ of the graviton; the trace removal of the framework's decomposition has already removed the spin-zero singlet, and the redundancy removes the rest. The same logic gives the photon's two helicities $\pm1$ from the material triplet, with the $0$ removed, and the Rarita–Schwinger field's $\pm\tfrac32$ from the tensor product with the spinor, with the $\pm\tfrac12$ removed. The framework's decomposition of the carrier is therefore the representation-theoretic statement of the helicity content, and the local symmetry is what reduces it to the two extreme helicities.

The helicity argument also shows why the massless count is two and not more, and why it is two for every spin: a massless field of helicity $s$ has the two states $\pm s$, and any field of higher tensor rank that contains $s$ necessarily contains lower helicities as well, which the redundancy must remove. The graviton is the case $s=2$, and its two polarizations are the two helicities of the massless spin-two representation. For the massive field the little group is the full rotation group, the states are the $2s+1$ of the spin-$s$ representation, and there is no local symmetry to remove anything; this is the representation-theoretic origin of the counts of the vector and Rarita–Schwinger cases, and it is what the framework's decompositions reproduce.

## Canonical Quantization

### The Transverse-Traceless Mode Expansion

In the transverse-traceless fixing condition the field carries only the two physical modes, and its expansion is

$$
h_{ij}^{\mathrm{TT}}(x) = \int\frac{d^3p}{h^{3}}A_{\vec p}
\sum_{r=+,\times}\left[
a_r(\vec p)\,\varepsilon_{r ij}(\vec u_p)\,\exp(-i\theta_{\mathrm{pwp}})
+ a_r^\dagger(\vec p)\,\varepsilon_{r ij}^{*}(\vec u_p)\,\exp(+i\theta_{\mathrm{pwp}})
\right] ,
$$

where $A_{\vec p}^{2}=\frac{h c}{4\pi E_p}$, a length: the mode amplitude is named through its square, because a root of the mode energy is a half power of the base units.

Here $\theta_{\mathrm{pwp}}:=\frac{2\pi p\cdot x}{h}=\omega_{\vec p}r'_t-\vec p\cdot\vec r$ is the plane-wave angle in momentum notation: $p$ and $x$ are real, so the exponent is $i$ times a real number and the mode factor is a phase of modulus one.

with $E_p=|\vec p|$ for the massless field, $\varepsilon_{r ij}$ the two transverse-traceless polarization tensors normalized by $\sum_{i,j}\varepsilon_{r ij}\varepsilon_{s ij}^{*}=\delta_{rs}$, and the polarizations orthogonal to the momentum and traceless. The two polarizations are the two helicities $\pm2$, related by a rotation of $45^\circ$, and the sum over $r$ is the sum over them.

### Commutators and the Fock Space

The graviton is a boson, and the field is quantized with commutators:

$$
\left[a_r(\vec p),\,a_s^\dagger(\vec\nu_\Phi)\right]
= h^{3}\,\delta_{rs}\,\delta^{(3)}(\vec p-\vec p^{\,\prime}) ,
\qquad
\left[a_r(\vec p),\,a_s(\vec\nu_\Phi)\right] = 0 .
$$

The Fock space is built by acting on the vacuum with $a_r^\dagger$, and each application adds a graviton of momentum $\vec p$ and helicity $r$. The statistics is bosonic because the spin is integer: the framework's account of the spin–statistics relation is the subject of the companion article on the theorem, and it applies here with $s=2$, so the commutators are the ones above and not anticommutators. The equal-time commutator of the field operators is the transverse-traceless projection of the naive one, in the same way that the Rarita–Schwinger anticommutator was the projected one.

### The Non-Transverse States and the Choice of Representative

Covariant quantization cannot use the transverse-traceless fixing condition, because that representative is not manifestly Lorentz covariant. In a covariant fixing condition the field has ten components, and the non-transverse and trace modes are removed by the structure: the de Donder condition $\sum_{\imath}\partial/\partial R_{\imath}\bar{h}_{\imath\jmath}=0$ and the trace condition are imposed as constraints, and the indefinite-metric states that the covariant expansion introduces are removed by the subsidiary condition, as in the vector case. The fixing the representative requires Faddeev–Popov **vector** ghosts — one anticommuting vector field, in the vector representation of the algebra, in contrast to the abelian vector case where the determinant is a constant and there are no ghosts. The BRST structure is the standard one, with the parameter a vector; the ghost and antighost are vector fields, and the physical states are the ghost-number-zero cohomology.

### The Constraints and the Canonical Structure

In the canonical formulation the linearized theory is a constrained system, and the constraints are the field equations with no time derivatives — the Hamiltonian and momentum constraints of the linearized Arnowitt–Deser–Misner analysis. They are first class, and they generate the local transformations: the momentum constraint generates the spatial diffeomorphisms and the Hamiltonian constraint generates the time reparametrizations. Their first-class character is the canonical statement of the local symmetry, and it is the graviton's counterpart of the first-class constraint structure of the massless vector and the massless Rarita–Schwinger field.

The quantization therefore proceeds as for any first-class system. One introduces a fixing condition — the de Donder condition or a transverse-traceless condition — and the Faddeev–Popov determinant, or one imposes the constraints on the states as subsidiary conditions, $H|\mathrm{phys}\rangle=H_i|\mathrm{phys}\rangle=0$, in the manner of the Gupta–Bleuler treatment of the vector field. Either route removes the non-physical states and leaves the two transverse-traceless polarizations. The two routes are related by the BRST symmetry when the fixing the representative is covariant, with the vector ghosts of the preceding subsection. At the nonlinear level the constraint algebra ceases to be the algebra of a fixed group — the diffeomorphism algebra closes only with field-dependent structure functions — and the quantization becomes the problem of quantum gravity, including the problem of time; the linearized theory avoids this, which is why the graviton's canonical quantization is well defined as the quantization of a free field.

## The Propagator and the Coupled Theory

### The Propagator

In the De Donder fixing condition the quadratic form is inverted by the graviton propagator, whose numerator is the standard de Donder structure

$$
\mathcal{P}_{\imath\jmath,\rho\sigma} = \tfrac12\left(\delta_{\imath\rho}\delta_{\jmath\sigma}+\delta_{\imath\sigma}\delta_{\jmath\rho}\right)
-\frac{1}{D-2}\delta_{\imath\jmath}\delta_{\rho\sigma} ,
$$

in $D$ dimensions, with the coefficient of the trace term determined by the fixing the representative procedure; the propagator is $\mathcal{P}_{\imath\jmath,\rho\sigma}/(-N)$ with the $i\epsilon$ prescription, together with the representative-dependent terms that the de Donder condition fixes. The detailed form, with the fixing parameter and the dimensional dependence, is standard and is cited below. What the framework contributes is the observation that the trace term of the numerator is the trace that the bilinear form removes from the symmetric square: the numerator is the symmetric metric pairing minus a term proportional to $\delta_{\imath\jmath}\delta_{\rho\sigma}$, and the trace removal of $V\odot V$ is the algebraic form of that subtraction of the trace direction.

### The Massive Case and the Discontinuity

A massive spin-two field, described by the Fierz–Pauli theory, has five polarizations — the helicities $\pm2,\pm1,0$ — and no local symmetry, the mass term breaking it. The massless limit of the massive theory does not smoothly reduce to the massless theory: the longitudinal and scalar modes do not decouple, and the theory retains an extra scalar contribution to the interaction between sources, the van Dam–Veltman–Zakharov discontinuity. This is the same phenomenon that the spin-$\tfrac32$ field exhibits, and it is the standard reason that a graviton with a small mass is not simply a graviton with a small mass. In the framework's terms the discontinuity is the statement that the three non-transverse components of the five-dimensional carrier do not decouple in the massless limit unless the local symmetry is exact; when the mass vanishes, the redundancy removes them, and the count drops from five to two discontinuously.

### The Coupled Theory

The graviton couples to matter through the energy–momentum tensor, with the universal coupling that follows from the equivalence of the linearized local symmetry with the freedom to choose coordinates. The coupling is what makes the theory a theory of gravity rather than a theory of a spin-two field, and it is imported rather than derived: the framework supplies the carrier, the local symmetry, and the count, and the identification of the conserved current with $T_{\imath\jmath}$ is the input of the equivalence principle. The quantization of the coupled theory — the loop corrections, the nonrenormalizability, and the effective-field-theory treatment — is the standard story and is cited below.

Two further features of the coupled theory distinguish the graviton from the other higher-spin fields, and both are worth recording. The first is that the coupling is **universal**: the equivalence principle requires all matter to couple to the same symmetric tensor with the same strength, and it is this universality, not the spin alone, that makes the linearized local symmetry the linearization of diffeomorphism invariance rather than a symmetry of an internal group. The second is that the graviton's **self-coupling is fixed** by the local symmetry: the requirement that the nonlinear theory preserve the symmetry order by order determines the cubic and all higher self-interactions uniquely, and the resulting theory is general relativity, up to the cosmological constant. Neither property holds for a generic higher-spin field in a flat background, and this is the graviton's uniqueness among the fields of this subcategory. The framework organizes the carrier, the constraint, and the count; the uniqueness of the dynamics is imported, and it is the reason the massless spin-two field is gravity rather than merely a field of spin two.

## The Biquaternion Reading

This article completes the framework's construction of the higher-spin fields of this subcategory, and it is worth stating the construction once in its general form.

A higher-spin field is built by tensoring a lower-spin carrier with the **material vector** $V$ and projecting onto the top-spin component with a projector supplied by the algebra. The three cases are the vector, the Rarita–Schwinger field, and the graviton:

$$
V\ (\text{spin }1) ,
\qquad
(\text{material four-vector})\otimes S\ (\text{spin }\tfrac32) ,
\qquad
V\odot V\ (\text{spin }2) ,
$$

where $S$ is the left-ideal spinor carrier. The projections are the trace removal with the general quaternionic bilinear form $\mathrm{Sc}(\cdot{}^{\natural})$ for the integer cases and the $\gamma$-trace for the half-integer case; the graviton's projector, $\mathcal{P}_{\imath\jmath,\rho\sigma}$ in the propagator and $P_{ij,\imath l}$ in the physical-state count, is the trace removal of the symmetric square. The counts then follow: the vector has three massive and two massless states, the Rarita–Schwinger field four massive and two massless, the graviton five massive and two massless — the massive count $2s+1$, the massless count two, in every case.

What is genuinely algebraic in this account is the trace removal. The bilinear form of the algebra provides a canonical contraction, and the symmetric square of the material vector splits into the trace and the trace-free part relative to that form. The framework therefore does not need to postulate which combination of components is the spin-two field: the spin-two field is the trace-free part of the symmetric square, and the trace is the spin-zero field, and both are determined once the algebra's bilinear form is fixed. This is the same mechanism that made the spin-one field the adjoint action on the vector part and the spin-$\tfrac32$ field the $\gamma$-traceless part of the material four-vector tensored with the spinor $S$, of dimension twelve; the graviton is the case in which the tensor product is the symmetric square of the vector itself.

### The Trace-Free Square in Components

The split is explicit in components. Write a material vector as $u=\sum_{\imath\in\{x,y,z\}} u_{\imath}\vec e_{\imath}$ with real coefficients $u_{\imath}$, and take the symmetric square with components $T_{j\imath}=u_ju_{\imath}$, or $T_{j\imath}=u_jv_{\imath}+u_{\imath} v_j$ for a pair of vectors. The bilinear form gives the trace

$$
\langle u,v\rangle = \mathrm{Sc}\left(u\bar{v}\right) = \vec u\cdot\vec v ,
$$

which for the symmetric square is $|\vec u|^2$, and the trace-free part is

$$
T_{j\imath}-\tfrac13\delta_{j\imath}\sum_l T_{ll} ,
$$

of dimension five. The decomposition $6=1+5$ is therefore the statement that the trace direction is one-dimensional and its complement is five-dimensional, and both are determined once the bilinear form is fixed, with no further postulate. This is what the rank computation of the transverse-traceless sector reproduces: the trace direction contributes one to the four-dimensional space of connection and trace modes that the physical projector annihilates, and the remaining three are the redundant modes of helicity $\pm1$ and $0$. The framework's spin-two field is thus the trace-free symmetric square, and its five components are the massive spin-two carrier; the redundancy removes three of them, leaving the two of the massless graviton.

## What the Algebra Supplies and What It Imports

**Supplied by the algebra, and recomputed here.** The material triplet $V$ and its adjoint spin-one action; the symmetric square $V\odot V$ with dimension six; the decomposition $V\odot V=0\oplus2$ with $6=1+5$, the trace removal being performed with the general quaternionic bilinear form $\mathrm{Sc}(\cdot{}^{\natural})$; the transverse-traceless projector and its four defining properties, verified on the six-dimensional space of symmetric tensors, together with the rank count $6-4=2$ and the two polarizations as fixed points; and the identification of the propagator's numerator with the trace-free projector structure.

**Imported, and left visible.** The linearized Einstein–Hilbert action and the linearized Einstein equation, which belong to the classical theory of the relativistic field; the identification of the local symmetry with infinitesimal diffeomorphisms; the component count $10-4-4=2$; the covariant fixing the representative, the de Donder condition, and the associated Faddeev–Popov vector ghosts; the BRST structure, cited to the standard literature; the graviton propagator and its fixing the representative dependence; the Fierz–Pauli massive theory and the van Dam–Veltman–Zakharov discontinuity; the universal coupling to $T_{\imath\jmath}$ and the equivalence principle; and the nonrenormalizability of the quantum theory.

**Not supplied.** The value of Newton's constant; the choice of representative; the odd ghost coordinates; the existence of the graviton as a physical particle; and any empirical content. The framework organizes the field and counts its polarizations; it does not derive the field or its coupling.

## Open Questions

1. **The trace removal and the symmetry.** The spin-two carrier is the trace-free symmetric square, and the trace is removed with the bilinear form. Is the symmetric square's decomposition the only decomposition the algebra's bilinear form can produce, or are there others, and does the exceptional case of the quaternion algebra — the fact that the symmetric square of $\mathbb{H}$ is related to the exceptional Jordan structure — leave a trace?

2. **The graviton and the two sectors.** The graviton field is a material-sector tensor, its parameter a material vector, and its ghosts anticommuting vectors. Is there a sector-theoretic reason for the graviton's masslessness — a statement that a spin-two field built from the material sector must be gapless — or is the masslessness an independent input?

3. **The vDVZ discontinuity in the framework.** The discontinuity is the failure of the three lower helicities to decouple as the mass vanishes. In the decomposition $V\odot V=0\oplus2$, the massive field uses the whole five-dimensional carrier and the massless field uses only its helicity-$\pm2$ part; is the discontinuity visible as a singularity in the projection as the mass goes to zero?

4. **The cosmological-constant problem.** The trace mode is the spin-zero part of the symmetric square, and it is the mode that the cosmological constant would excite. Does the framework's trace removal say anything about the consistency of a nonzero trace mode — a spin-zero component of the metric perturbation — and is the trace removal the same statement as the decoupling of the conformal mode?

5. **The Weyl tensor and the field strength.** The invariant field strength of the linearized theory is the linearized Riemann tensor, whose trace-free part is the linearized Weyl tensor. Is the Weyl tensor the algebra's own object — the trace-free part of the square of the field-strength biquaternion — in the way the field strength of the vector is $\tilde{F}$?

6. **Empirical content.** As everywhere, whether any of this yields a prediction distinguishing the framework from standard linearized gravity. The transcription given here does not.

## Summary

The graviton is the massless spin-two field of the linearized Einstein theory, with the local symmetry $h_{\imath\jmath}\mapsto h_{\imath\jmath}+\partial/\partial R_{\imath}\,\zeta_{\jmath}+\partial/\partial R_{\jmath}\,\zeta_{\imath}$ and the linearized Riemann tensor as its invariant field strength. A symmetric tensor has ten components; the redundancy removes four and the constraints four more, leaving the two transverse-traceless polarizations of helicity $\pm2$. The transverse-traceless projector $P_{ij,\imath l}=\tfrac12(\Pi_{i\imath}\Pi_{jl}+\Pi_{il}\Pi_{j\imath})-\tfrac12\Pi_{ij}\Pi_{\imath l}$ is idempotent, has trace two, kills the pure gradient and trace modes, and has a transverse-traceless complement of dimension two; all of these were verified to machine precision, and the two polarizations were verified to be its fixed points.

In the biquaternion framework the carrier is the symmetric square of the material vector, $V\odot V$, whose decomposition is $0\oplus2$ with $6=1+5$: the trace is the spin-zero singlet and the trace-free part is the spin-two carrier of dimension five, the trace being removed with the algebra's bilinear form. The massless representative then removes three of the five, leaving the two helicities $\pm2$. The canonical quantization gives the transverse-traceless mode expansion with two polarizations, the bosonic commutators $[a_r(\vec p),a_s^\dagger(\vec p^{\,\prime})]=h^{3}\delta_{rs}\delta^{(3)}$, and the Fock space; the covariant quantization requires the de Donder fixing the representative and Faddeev–Popov vector ghosts, with the standard BRST structure. The propagator's numerator is the standard de Donder structure, and the massive Fierz–Pauli theory has five polarizations whose massless limit exhibits the van Dam–Veltman–Zakharov discontinuity.

The framework's statement about the graviton is therefore the same as its statement about the other higher spins: the field is the top component of a tensor product of the material vector with a lower-spin carrier, selected by a projector built from the algebra's invariant form. The graviton is the symmetric-square case, the trace-free part of $V\odot V$; and the count, five massive and two massless, follows from the decomposition and the representative. What the framework does not supply is the coupling to $T_{\imath\jmath}$, the equivalence principle, Newton's constant, the odd coordinates, or any empirical content.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\delta_{\imath\jmath}=(1,1,1,1)$ | The unit metric on the four $Q_{\imath}$: diagonal, all four coefficients $+1$ |
| $g_{\imath\jmath}=\delta_{\imath\jmath}+h_{\imath\jmath}$, $\kappa^2=16\pi G$ | Metric perturbation and the coupling of its source |
| $h=\sum_{\imath,\jmath}\delta_{\imath\jmath}h_{\imath\jmath}$, $\bar{h}_{\imath\jmath}=h_{\imath\jmath}-\tfrac12\delta_{\imath\jmath}h$ | Trace and trace-reversed field |
| $h_{\imath\jmath}\mapsto h_{\imath\jmath}+\partial/\partial R_{\imath}\,\zeta_{\jmath}+\partial/\partial R_{\jmath}\,\zeta_{\imath}$ | Linearized local symmetry |
| $\mathrm{Riem}_{\imath\jmath\rho\sigma}$ | Linearized Riemann tensor; invariant field strength |
| $\sum_{\imath}\partial/\partial R_{\imath}\bar{h}_{\imath\jmath}=0$ | de Donder (harmonic, Lorentz-type) representative |
| $10-4-4=2$ | Components, removal of the redundancy, constraint removal, physical polarizations |
| $\Pi_{ij}=\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$ | Transverse metric |
| $P_{ij,\imath l}=\tfrac12(\Pi_{i\imath}\Pi_{jl}+\Pi_{il}\Pi_{j\imath})-\tfrac12\Pi_{ij}\Pi_{\imath l}$ | Transverse-traceless projector; $P^2=P$, $\mathrm{tr}P=2$ (verified) |
| $\varepsilon^{+}_{ij},\varepsilon^{\times}_{ij}$ | Two polarizations; helicities $\pm2$ |
| $V\odot V=0\oplus2$, $6=1+5$ | Symmetric square of the material vector and its decomposition |
| $h_{ij}^{\mathrm{TT}}(x)$ | Transverse-traceless mode expansion |
| $[a_r(\vec p),a_s^\dagger(\vec p^{\,\prime})]=h^{3}\delta_{rs}\delta^{(3)}(\vec p-\vec p^{\,\prime})$ | Bosonic mode algebra |
| $\mathcal{P}_{\imath\jmath,\rho\sigma}=\tfrac12(\delta_{\imath\rho}\delta_{\jmath\sigma}+\delta_{\imath\sigma}\delta_{\jmath\rho})-\tfrac{1}{D-2}\delta_{\imath\jmath}\delta_{\rho\sigma}$ | Propagator numerator in the De Donder fixing condition; the coefficient of the trace term is fixed by the fixing the representative |
| Fierz–Pauli | Massive spin-two theory; five polarizations; vDVZ discontinuity |

## Further Reading

- Steven Weinberg, *Gravitation and Cosmology* (Wiley, 1972), for linearized gravity, the local symmetry, and the physical polarizations.
- Steven Weinberg, *The Quantum Theory of Fields, Vol. I: Foundations* (Cambridge, 1995), for the canonical quantization of the graviton and the Fock space.
- Steven Weinberg, *The Quantum Theory of Fields, Vol. II: Modern Applications* (Cambridge, 1996), for the graviton propagator, the choice of representative, and the vector ghosts.
- Robert M. Wald, *General Relativity* (Chicago, 1984), for the linearized Einstein equations, the transverse-traceless decomposition, and the constraint structure.
- Charles W. Misner, Kip S. Thorne and John A. Wheeler, *Gravitation* (Freeman, 1973), for the physical interpretation of the gravitational-wave polarizations.
- Markus Fierz and Wolfgang Pauli, "On Relativistic Wave Equations for Particles of Arbitrary Spin in an Electromagnetic Field," *Proceedings of the Royal Society A* **173** (1939) 211–232, for the massive spin-two theory and its five polarizations.
- H. van Dam and M. J. G. Veltman, "On the Mass of the Graviton," *Nuclear Physics B* **22** (1970) 397–411, and V. I. Zakharov, "Linearized Gravitation Theory and the Graviton Mass," *JETP Letters* **12** (1970) 312, for the discontinuity in the massless limit.
- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the Faddeev–Popov ghosts and the covariant fixing the representative of a spin-two field.
- [The Lagrangian and the Second Quantisation: From the Action to the Commutator](../../articles_physics/the-lagrangian-and-the-second-quantisation.html), for the classical bracket this quantisation promotes and for what the promotion does not derive from the one-particle action.
