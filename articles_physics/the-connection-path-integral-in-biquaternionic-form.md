# __The Connection Path Integral in Biquaternionic Form__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/the-connection-path-integral-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.
## Introduction

The functional integral is the series' general apparatus for the quantum theory of a field, and its general properties — the sum over field configurations weighted by $\exp(i\theta_{\mathrm{act}})$, the generating functional, the effective action — are treated in the subcategory devoted to them and are not repeated here. The present article does one thing: it specializes the functional integral to the **connection**. That specialization is not a matter of substituting one field for another, because the connection's functional integral is ill-defined as it stands. The action is invariant along orbits, the integrand is constant along those orbits, and the integral therefore contains an infinite factor — the volume of the symmetry group — for every orbit. Making the connection path integral finite is the work of the Faddeev–Popov construction, and it is that construction, in the biquaternion framework, that this article develops.

Throughout this article $\theta_{\mathrm{act}}:=2\pi \mathrm{Re}\,S$ is the angle of the action: it is real whenever the action is real, and it is the angle the wave form carries. The weight $\kappa_{\mathrm{act}}:=-2\pi \mathrm{Im}\,S$ accompanies it, zero for a real action and positive for a decaying amplitude, so that $\exp(i\theta_{\mathrm{act}})=\exp(i\theta_{\mathrm{act}})\exp(-\kappa_{\mathrm{act}})$. A complex action carries both factors; a real action carries the angle alone.

The construction has three parts. The first is the insertion of a fixing condition into the integral, together with a compensating determinant — the Faddeev–Popov determinant — whose value is what makes the insertion an identity. The second is the observation that for an abelian connection the determinant is field-independent and can be discarded, while for a non-abelian field it depends on the connection and must be represented by ghost fields; the non-abelian case is developed in the companion subcategory on connections, and here only the structure is recorded. The third is the evaluation of the resulting Gaussian integral, which produces the propagator and makes explicit the two facts that matter: the fixing parameter appears only in the longitudinal part of the propagator, so that it drops out of amplitudes built from conserved currents; and the transverse part is a projector that the biquaternion algebra already supplies.

The companion article *Canonical Quantization of the Biquaternion Maxwell Field* reaches the same physics by the canonical route — the Gauss-law constraint, the first-class character of the constraints, the Gupta–Bleuler mode expansion, and the two transverse polarizations — and the treatment of BRST symmetry in this subcategory reaches it by the cohomological route. The path-integral route is the third, and its interest is that the fixing the representative appears there as a **change of variables** rather than as a subsidiary condition or a cohomology, and that the Faddeev–Popov determinant has a biquaternionic identity: for the abelian field it is a constant built from the d'Alembertian, and for the non-abelian field it is a functional of the material potential through the algebra realized in the informational sector.

- Companion article *Canonical Quantization of the Biquaternion Maxwell Field*, for the canonical and Gupta–Bleuler routes to the same two physical polarizations.
- Companion article *The Photon in Biquaternionic Form*, for the massless one-particle state and the helicity content of the transverse directions.
- Companion article *The Path Integral in Biquaternionic Form*, for the sum-over-paths framework of the series.
- Companion article *The Minimal Coupling in Biquaternionic Form*, for the local transformation, the scalar part, and the covariant derivative.

## The Functional Integral for a Connection

### The Integral and Its Local Invariance

The vacuum amplitude for the free Maxwell field is

$$
Z = \int\mathcal{D}\tilde{A}_{\Phi}\;\exp(i\theta_{\mathrm{act}}),
\qquad
S[\tilde{A}_{\Phi}] = \int d^4r\left(-\tfrac14\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\right)
= -\tfrac12\int d^4r\;\mathrm{Re}\,\mathrm{Sc}\!\left(\tilde{F}\tilde{F}^{\natural}\right),
$$

the second form being the bilinear writing of the companion article. The constants are carried. Every exponent is written $2\pi\,i\,S[\tilde{A}_{\Phi}]$, the action a pure number in these units, so the exponent is a pure number with $h=1$; the coupling $\kappa=2\pi\,q$ stands in the covariant derivative, and no charge is absorbed into the connection. The action depends on $\tilde{A}_{\Phi}$ only through $\tilde{F}$, and $\tilde{F}$ is invariant under the local transformation

$$
\tilde{A}_{\Phi}\;\longmapsto\;\tilde{A}_{\Phi,\Gamma}=\tilde{A}_{\Phi}-\tilde\nabla_\Phi\Gamma,
\qquad
S[\tilde{A}_{\Phi,\Gamma}] = S[\tilde{A}_{\Phi}].
$$

The integration measure is invariant as well, because the transformation is a shift in field space with unit Jacobian: $\mathcal{D}\tilde{A}_{\Phi,\Gamma}=\mathcal{D}\tilde{A}_{\Phi}$. Therefore the integrand is constant on each orbit, the set of $\tilde{A}_{\Phi}$ related to one another by a local transformation, and the integral factorizes into an integral over the orbit and an integral along it,

$$
Z = \left(\int\mathcal{D}\tilde{A}_{\Phi}\;\exp(i\theta_{\mathrm{act}})\right)
= \left(\mathrm{Vol}(\mathcal{G})\right)\times
\left(\int_{\text{orbits}}\mathcal{D}\tilde{A}_{\Phi,\mathrm{rep}}\;\exp(i\theta_{\mathrm{act}})\right),
$$

with $\mathrm{Vol}(\mathcal{G})$ the volume of the symmetry group — an infinite factor, since there is one local transformation for every function $\Gamma$. The factor is not physical, but it is present, and the integral as written cannot be normalized or evaluated mode by mode. This is the pathology that fixing the representative removes, and it is worth noting that it is a property of the measure, not of the action: the same action, integrated over a space of fields in which the orbit is represented once, is finite.

### The Biquaternion Form of the Measure

The measure is a product over the four material components. Because the material sector decomposes as $\mathbb{B}_{\Phi}=\mathrm{span}_{\mathbb{R}}\{ie_t\}\oplus V$ with $V$ the vector part, the measure can be written as a product over the scalar-direction component and the three vector-direction components,

$$
\mathcal{D}\tilde{A}_{\Phi} = \mathcal{D}A_0\;\mathcal{D}\vec A,
\qquad
\tilde{A}_{\Phi} = iA_0e_t+\sum_{\imath\in\{x,y,z\}}A_{\imath}\vec e_{\imath} ,
$$

with $A_0$ and $A_{\imath}$ the real component fields, the coefficients being $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$. The gradient part of the local transformation is $\tilde\nabla_\Phi\Gamma=e_t\partial/\partial R_t\,\Gamma+\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\,\partial/\partial R_{\imath}\,\Gamma$, so the orbit direction is spanned by the four derivatives of the single phase function $\Gamma$; this is why the orbit is one-dimensional at each spacetime point and why a single fixing condition suffices.

## Choice of Representative: The Faddeev–Popov Construction

### The Delta Functional and the Determinant

The Faddeev–Popov trick inserts unity into the integral in the form

$$
1 = \mathcal{J}_{\mathrm{FP}}[\tilde{A}_{\Phi}]\int\mathcal{D}\Gamma\;\delta\!\left(G[\tilde{A}_{\Phi,\Gamma}]\right),
$$

where $G[\tilde{A}_{\Phi}]=0$ is the fixing condition and $\mathcal{J}_{\mathrm{FP}}[\tilde{A}_{\Phi}]$ is the Faddeev–Popov determinant, defined by this identity. The determinant depends on $\tilde{A}_{\Phi}$ in general. The crucial simplification is that it is **invariant**,

$$
\mathcal{J}_{\mathrm{FP}}[\tilde{A}_{\Phi,\Gamma}] = \mathcal{J}_{\mathrm{FP}}[\tilde{A}_{\Phi}],
$$

because the composition of two local transformations is a local transformation. One may therefore shift the integration variable $\tilde{A}_{\Phi}\to\tilde{A}_{\Phi}^{\Gamma^{-1}}$ at fixed $\Gamma$, use the invariance of the measure and of $\mathcal{J}_{\mathrm{FP}}$ and of $S$, and obtain

$$
\boxed{\;Z = \int\mathcal{D}\tilde{A}_{\Phi}\;\mathcal{J}_{\mathrm{FP}}[\tilde{A}_{\Phi}]\;\delta\!\left(G[\tilde{A}_{\Phi}]\right)\;\exp(i\theta_{\mathrm{act}})\;},
$$

in which the symmetry group integral has been absorbed and only the fixed-representative configurations contribute. This is the content of the construction: the infinite factor has been traded for a delta functional and a determinant, both of which depend on the choice of representative condition but neither of which depends on the volume of the symmetry group.

### The Abelian Determinant

For the abelian theory the fixing condition can be taken linear and covariant,

$$
G[\tilde{A}_{\Phi}] = \langle\tilde\nabla_\Phi,\tilde A_{\Phi}\rangle_{\natural}-\omega,
\qquad
S=\langle\tilde\nabla_\Phi,\tilde A_{\Phi}\rangle_{\natural} ,
$$

with $\omega$ a fixed function. Under a local transformation $S\mapsto S-\Box_\Phi\Gamma$, so the condition $G[\tilde{A}_{\Phi,\Gamma}]=0$ is $S-\Box_\Phi\Gamma-\omega=0$, i.e., $\Box_\Phi\Gamma=S-\omega$. The Faddeev–Popov determinant is the Jacobian of the map $\Gamma\mapsto G[\tilde{A}_{\Phi,\Gamma}]$, which is the operator $-\Box_\Phi$ acting on $\Gamma$; the identity $1=\mathcal{J}_{\mathrm{FP}}[\tilde{A}_{\Phi}]\int\mathcal{D}\Gamma\,\delta(G[\tilde{A}_{\Phi,\Gamma}])$ fixes it to be the determinant of that variation, the reciprocal of the factor the delta functional alone would contribute:

$$
\boxed{\;\mathcal{J}_{\mathrm{FP}}[\tilde{A}_{\Phi}] = \det\left(\frac{\delta G[\tilde{A}_{\Phi,\Gamma}]}{\delta\Gamma}\right)
= \det\left(-\Box_\Phi\right)\;},
$$

up to a sign convention. This is **independent of $\tilde{A}_{\Phi}$**: it is a constant functional, built from the central scalar d'Alembertian, and it can be absorbed into the normalization of the integral. For the abelian connection there are therefore no ghost fields in the path integral: the determinant is a constant, and the fixing the representative delta functional is all that survives. The result is the biquaternion statement that the Faddeev–Popov determinant of the Maxwell field is a power of the central scalar operator $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$, and that its only biquaternionic content is the centrality of that operator.

The delta functional is represented by introducing the Nakanishi–Lautrup field $B$ and writing

$$
\delta\!\left(\langle\tilde\nabla_\Phi,\tilde A_{\Phi}\rangle_{\natural}-\omega\right)
= \int\mathcal{D}B\;\exp(i\theta_{\mathrm{lgr}}),\qquad \theta_{\mathrm{lgr}}=\int d^4r\,B(\langle\tilde\nabla_\Phi,\tilde A_{\Phi}\rangle_{\natural}-\omega)\in\mathbb{R},
$$

and the $\omega$-dependence is removed by averaging over $\omega$ with the Gaussian weight

$$
w(\omega) = \exp\left(-\frac{i\,\omega^2}{2\zeta}\right),
$$

which reproduces the fixing the representative Lagrangian of the BRST construction. Completing the square in the combined $B,\omega$ integral, $-\omega^2/(2\zeta)-B\omega=-\frac{1}{2\zeta}(\omega+\zeta B)^2+\tfrac{\zeta}{2}B^2$, leaves precisely

$$
\mathcal{L}_{\mathrm{gf}} = B\,\langle\tilde\nabla_\Phi,\tilde A_{\Phi}\rangle_{\natural} + \tfrac{\zeta}{2}B^2 ,
$$

the term of the BRST companion, and its elimination of $B$ returns $-\tfrac{1}{2\zeta}(\langle\tilde\nabla_\Phi,\tilde A_{\Phi}\rangle_{\natural})^2$, whose momentum-space quadratic form $\mathcal F_{\mathrm{med},\imath\jmath}=-N\delta_{\imath\jmath}+(1-\zeta^{-1})p_{\imath} p_{\jmath}$ is the one inverted below. The two routes — the canonical subsidiary condition and the path-integral fixing the representative — therefore rejoin at the same Lagrangian.

### The Non-Abelian Determinant

For a non-abelian theory the determinant is not constant. With the fixing condition $G_a[\tilde{A}_{\Phi}]=\sum_{\imath}\partial/\partial R_{\imath} A_{\imath a}-\omega_a$, the variation under a local transformation is

$$
\frac{\delta G_a[\tilde{A}_{\Phi,\Gamma}]}{\delta\Gamma_b} = \sum_{\imath}\partial/\partial R_{\imath}(D_{\imath})_{ab},
\qquad
(D_{\imath})_{ab}=\partial/\partial R_{\imath}\delta_{ab}+g\sum_c f_{abc}A_{\imath c} ,
$$

so the determinant is a functional of the potential through the structure constants,

$$
\mathcal{J}_{\mathrm{FP}}[\tilde{A}_{\Phi}] = \det\left(\sum_{\imath}\partial/\partial R_{\imath} D_{\imath}\right),
$$

and it must be represented by ghost fields: the Gaussian representation of the determinant as an integral over anticommuting $c,\bar{c}$ gives the ghost Lagrangian $-\sum_{\imath,a}\bar{c}_a\partial/\partial R_{\imath}(D_{\imath} c)_a$ of the BRST construction. The algebra here is realized in the biquaternion framework by the commutator on a subspace of $\mathbb{B}_{\Psi}$, so the structure constants are those of that realization, and the field-dependence of the determinant is the statement that the algebra is non-abelian. The detailed non-abelian construction — the loop expansion of the determinant, the ghost loops, the renormalization — is the subject of the companion subcategory on connections, and is not repeated here.

## The Gaussian Integral and the Propagator

### The Quadratic Action

With the fixed-representative, the action is quadratic in the potential, and the integral is Gaussian. The four units are $e_t,\vec e_x,\vec e_y,\vec e_z$, their pairing is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, and the momentum components are complex, the time one imaginary and the three space ones real, so the norm is $N=\sum_{\imath} p_{\imath} p_{\imath}$. Writing the fixed-representative quadratic form in momentum space as

$$
S_2 = \tfrac12\int\frac{d^4p}{h^{4}}\;\tilde{A}_{\Phi,\imath}(-p)\,
\mathcal F_{\mathrm{med},\imath\jmath}(p)\,
\tilde{A}_{\Phi,\jmath}(p),
\qquad
\mathcal F_{\mathrm{med},\imath\jmath}(p) = -N\delta_{\imath\jmath} + \left(1-\frac{1}{\zeta}\right)p_{\imath} p_{\jmath} ,
$$

with $\zeta$ the parameter, the Gaussian integration gives

$$
Z_2 = \left(\det K\right)^{-1/2}
$$

up to the field-independent factors, so that the two-point function is the inverse of $K$,

$$
\boxed{\;D_{\imath\jmath}(p) = \frac{-1}{N}\left(\delta_{\imath\jmath}-\frac{(1-\zeta)p_{\imath} p_{\jmath}}{N}\right)\;},
$$

the momentum-space propagator. The residue structure is worth separating into its two pieces. The first is the **transverse projector**

$$
P_{\imath\jmath} = \delta_{\imath\jmath}-\frac{p_{\imath} p_{\jmath}}{N},
$$

which is idempotent, has trace three off shell, and annihilates $p_{\jmath}$:

$$
P^2 = P,
\qquad
\mathrm{tr}\,P = 3,
\qquad
\sum_{\jmath} P_{\imath\jmath} p_{\jmath} = 0 .
$$

The second is the longitudinal projector $L_{\imath\jmath} = p_{\imath} p_{\jmath}/N$, the complement of $P$, which is what the parameter multiplies,

$$
P+L = \delta,
\qquad
PL = LP = 0,
\qquad
D = -\frac{1}{N}\left(P+\zeta L\right),
\qquad
K = -N\left(P+\frac{1}{\zeta}L\right),
$$

and the orthogonality of the two projectors was verified together with their idempotency and their traces, three and one. The split is the whole content of the fixing parameter.

### Independence of the Fixing Parameter

Because the $\zeta$-dependence sits entirely in the longitudinal projector, it cancels between any two fixing conditions when the propagator is contracted with a conserved current. The difference of the propagators at two parameters is proportional to $p_{\imath} p_{\jmath}$,

$$
D_{\imath\jmath}(\zeta)-D_{\imath\jmath}(\zeta_2) = -\frac{\zeta-\zeta_2}{p^4}\,p_{\imath} p_{\jmath} ,
$$

and a conserved current satisfies $\sum_{\jmath} p_{\jmath} j_{\jmath}=0$, so

$$
\sum_{\jmath}\left(D_{\imath\jmath}(\zeta)-D_{\imath\jmath}(\zeta_2)\right)j_{\jmath} = -\frac{\zeta-\zeta_2}{p^4}\,p_{\imath}\,(\sum_{\jmath} p_{\jmath} j_{\jmath})=0 .
$$

This was verified numerically: with a conserved current element $\tilde J_\Phi$ whose coefficient list is $j_{\jmath}=(p_3,0,0,\omega)$, satisfying $\sum_{\jmath} p_{\jmath} j_{\jmath}=0$, the contraction of $D(1)-D(3)$ with $j_{\jmath}$ was zero to machine precision at two momenta. The statement is not that the propagator is independent of the representative — it is not — but that the piece that depends on the parameter is the piece that a conserved current cannot see. Every amplitude built from the connection with external conserved currents, or with the external legs on shell and transverse, is therefore independent of $\zeta$. This is the path-integral version of the statement that the fixing the representative is a choice and not a physical input.

The transverse projector is the biquaternion object that the algebra supplies without being asked. Its three off-shell directions are the three directions of the vector part of $\mathbb{B}_{\Phi}$ orthogonal to the momentum; on shell, for a massless field, the momentum is null, the longitudinal direction of the connection lies on the light cone and decouples, and the two remaining directions are the two transverse polarizations of the companion articles. The count two is not visible in the trace of $P$ off shell; it emerges on shell, where one of the three directions is removed by the structure and the positivity of the physical subspace. The massive Proca field is the case in which the longitudinal direction is retained and the count is three, as the preceding articles develop.

### The Generating Functional with a Source

The Gaussian integral is fixed in full by adding a source. With the fixed-representative, the action is $S_2+\int\sum_{\imath} J_{\imath} A_{\imath}$ and the integral

$$
Z[J] = \int\mathcal{D}\tilde{A}_{\Phi}\;\exp\left(iS_2[\tilde{A}_{\Phi}]+i\int d^4r\,\sum_{\imath} J_{\imath} A_{\imath}\right)
= \left(\det K\right)^{-1/2}\exp\left(-\frac{i}{2}\int\frac{d^4p}{h^{4}}\sum_{\imath,\jmath}J_{\imath}(-p)D_{\imath\jmath}(p)J_{\jmath}(p)\right)
$$

is evaluated by completing the square, the shift $A_{\imath}\to A_{\imath}+\sum_{\jmath} D_{\imath\jmath}J_{\jmath}$ being the only ingredient beyond the definition of $D$ as the inverse of $K$. The two-point function is read off by differentiating twice with respect to the source,

$$
\langle T\,A_{\imath}(x)A_{\jmath}(y)\rangle_{\mathrm{vac}}
= -\frac{\delta^2\ln Z[J]}{\delta J_{\imath}(x)\,\delta J_{\jmath}(y)}\Big|_{J=0}
= i\,D_{\imath\jmath}(x-y),
$$

the second equality using $\ln Z=-\frac{i}{2}\int JDJ$, so that $\delta^2\ln Z/\delta J\delta J=-iD$ and the time-ordered product carries the overall $i$ that the $i\epsilon$ prescription supplies — the same $i$ that the scalar companion's $\mathcal{G}_F(p)=-i/(N+\mu^{2}-i\epsilon)$ displays. So the propagator is the inverse of the quadratic form, times that overall $i$ and nothing else — the inverse itself being the object used above. The source identity also makes the parameter cancellation concrete: the $J$-dependent part of $\ln Z[J]$ involves $J_{\imath} D_{\imath\jmath}J_{\jmath}$, whose $\zeta$-dependent piece is proportional to $(J_{\imath} p_{\imath})(p_{\jmath} J_{\jmath})$ and therefore vanishes for a conserved source. In this form the cancellation is an identity at the level of the generating functional rather than a statement about individual amplitudes, and the Ward identity is its statement in the quantum theory.

## The Measure, the Ghosts, and What Is Being Summed Over

The path integral sums over material-sector field configurations, and the local transformation is a shift along the orbit generated by $\tilde\nabla_\Phi\Gamma$. Three structural remarks situate the construction in the framework.

First, the measure is a measure on the material sector $\mathbb{B}_{\Phi}$, the sector of real vector and imaginary scalar components. There is no sum over the informational sector in the free connection integral: the informational sector appears only when a non-abelian algebra is realized, through the generators, and then through the ghost fields. In this precise sense the non-abelian connection path integral is a construction that couples the two fixed-point sectors, and the abelian one is not.

Second, the Faddeev–Popov determinant is a functional of the potential that is built from the algebra and the d'Alembertian. For the abelian case it is $\det(-\Box_\Phi)$, a power of the central scalar operator. For the non-abelian case it is $\det(\partial\cdot D)$, and the covariant derivative involves the structure constants of the algebra realized in the informational sector. The biquaternion content of the determinant is thus exhausted by two facts: the centrality of $\Box_\Phi$ and the realization of the algebra by the commutator.

Third, the ghosts that represent the non-abelian determinant are Grassmann-odd, and the algebra has no odd elements; they live in the Grassmann envelope of the BRST construction. The path integral over the connection alone is an integral over $\mathbb{B}_{\Phi}$-valued configurations, but the full fixed-representative integral is over the envelope.

The fixing condition itself has a natural biquaternionic form. The scalar part $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$ is what a local transformation shifts, $S\mapsto S-\Box_\Phi\Gamma$, and the covariant condition $\langle\tilde\nabla_\Phi,\tilde A_{\Phi}\rangle_{\natural}=0$ is the statement that this scalar vanishes. A choice of representative is therefore a choice of value for the scalar part of $(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$ at each point, and the delta functional $\delta(\langle\tilde\nabla_\Phi,\tilde A_{\Phi}\rangle_{\natural}-\omega)$ is a delta on that scalar. The canonical companion arrives at the same condition as a constraint — the Gauss law, which is first class and generates the local transformations — and the path-integral route arrives at it as a fixing function; the two are the same scalar, and the choice of representative is the choice of its value.

## The Coupled Scalar's Exponent: One Substitution, Two Interaction Shapes

**The coupled Klein–Gordon path integral carries the connection inside the exponent, in the phase's gradient.** The exponent is the free one with $\partial_{\imath}\theta_{\mathrm{pha}}$ replaced by $\partial_{\imath}\theta_{\mathrm{pha}}+2\pi\varkappa\,A_{\imath}$, so the coupling is not an added term but a substitution in the exponent's kinetic piece — the path-integral image of the one-object count.

**Two interaction shapes follow, and they enter at different places.** A quartic self-coupling is a potential in the exponent and becomes a vertex in the expansion; the derivative coupling to the connection sits in the same exponent and changes the Gaussian's covariance, so it cannot be treated as a vertex without a counterterm. **That difference is the reason the two shapes must be counted separately**: one is a term added to the weight, the other is a change in what the weight is Gaussian in, and only the second moves the propagator.

## What the Algebra Supplies and What It Imports

**Supplied by the algebra, and recomputed here.** The material sector as the space integrated over, with its decomposition into a scalar direction and a three-dimensional vector part; the field strength and the scalar part; the local transformation as a gradient shift and the invariance of the action; the centrality of $\Box_\Phi$, which makes the abelian Faddeev–Popov determinant a constant; the transverse projector $P$, its idempotency, its trace and its transversality; and the realization of the algebra in the informational sector, on which the non-abelian determinant depends.

**Imported, and left visible.** The functional-integral framework itself (the subcategory on generalities); the Faddeev–Popov trick and the delta-functional insertion; the Nakanishi–Lautrup auxiliary field and the Gaussian average over the fixing the representative function; the Gaussian evaluation of the quadratic integral and the determinant factors; the ghost representation of the non-abelian determinant, with the Grassmann envelope; the parameter independence of amplitudes, which is the standard Ward-identity statement; and the non-abelian construction in its detail.

**Not supplied.** The choice of fixing condition and of the parameter; the symmetry group; the odd coordinates; the continuation to the Euclidean case and the convergence of the integral, which are properties of the general framework; and any empirical content. The path integral makes the fixing the representative a change of variables and thereby exhibits its unphysical character; it does not derive the connection or the symmetry group.

## Open Questions

1. **A measure intrinsic to the material sector.** The measure is written in components. Is there a biquaternion measure — built from the plain form or the biquaternion norm, with the right transformation properties — that makes the fourfold component structure a single object, and does it treat the two fixed-point sectors differently?

2. **The abelian determinant as a central operator.** For the Maxwell field the Faddeev–Popov determinant is $\det(-\Box_\Phi)$, a power of a central scalar. Is there a sense in which the whole abelian fixing the representative problem is the statement that $\Box_\Phi$ is central, so that the fixing the representative delta functional and the determinant are the only objects the algebra produces without extra input?

3. **The fixing condition as a scalar part.** The natural fixing the representative function is $G[\tilde{A}_{\Phi}]=S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$, the scalar part. Choosing a representative is choosing a value for the scalar part of $(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$. Is there a biquaternionic characterization of the fixing conditions that are algebraically natural, and do they include the Lorentz-covariant fixing conditions?

4. **The origin of the parameter.** The parameter multiplies the longitudinal projector and cancels in physical amplitudes. Is there an algebraic statement of the cancellation — an identity in the algebra's bilinear form — that does not require the external currents to be conserved?

5. **The non-abelian determinant and the realized algebras.** The determinant depends on the algebra through the structure constants. Since the algebras realizable inside $\mathbb{B}$ are constrained by the finite dimension, does the path integral's structure select among them, or is the selection entirely empirical?

6. **Empirical content.** As everywhere, whether the connection path integral in biquaternionic form yields any prediction distinguishing the framework from standard connection theory. It does not.

## Summary

The functional integral over a connection is ill-defined as it stands, because the action and the measure are invariant along orbits and the integral contains the infinite volume of the symmetry group. The Faddeev–Popov construction inserts a fixing condition together with a determinant, $\mathcal{J}_{\mathrm{FP}}[\tilde{A}_{\Phi}]$, which is invariant; after a shift of the integration variable the integral becomes $\int\mathcal{D}\tilde{A}_{\Phi}\,\mathcal{J}_{\mathrm{FP}}[\tilde{A}_{\Phi}]\,\delta(G[\tilde{A}_{\Phi}])\,\exp(i\theta_{\mathrm{act}})$, finite and normalized.

In the biquaternion framework the potential is a material-sector four-vector, the measure is a product over the scalar and vector directions of $\mathbb{B}_{\Phi}$, and the local transformation is the gradient shift $\tilde{A}_{\Phi}\mapsto\tilde{A}_{\Phi}-\tilde\nabla_\Phi\Gamma$. For the abelian field the Faddeev–Popov determinant is the determinant of the central scalar d'Alembertian, $\mathcal{J}_{\mathrm{FP}}=\det(-\Box_\Phi)$, independent of the potential; it is a constant and no ghosts appear. For the non-abelian field it is $\mathcal{J}_{\mathrm{FP}}=\det(\partial\cdot D)$, a functional of the potential through the algebra realized in the informational sector $\mathbb{B}_{\Psi}$, and it is represented by Grassmann-odd ghosts living in the envelope of the algebra. The division between the two cases is the abelian–non-abelian division, and the biquaternion content of the determinant is exhausted by the centrality of $\Box_\Phi$ and the realization of the algebra by the commutator.

The fixed-representative quadratic action is Gaussian, and its inverse is the propagator $D_{\imath\jmath}=\frac{-1}{N}\bigl(\delta_{\imath\jmath}-(1-\zeta)p_{\imath} p_{\jmath}/N\bigr)$. The transverse projector $P_{\imath\jmath}=\delta_{\imath\jmath}-p_{\imath} p_{\jmath}/N$ is idempotent, of trace three off shell, and annihilates the momentum; the parameter multiplies only the longitudinal projector. Because the difference of two propagators is proportional to $p_{\imath} p_{\jmath}$, it vanishes when contracted with a conserved current, and the parameter dependence drops out of physical amplitudes. On shell the longitudinal direction decouples for the massless field and the two transverse polarizations remain. What the algebra supplies is the carrier, the local transformation, the centrality that makes the abelian determinant constant, and the transverse projector; what it does not supply is the symmetry group, the parameter, the odd coordinates, the general functional-integral apparatus, or any empirical content.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{D}\tilde{A}_{\Phi}$ | Measure on $\mathbb{B}_{\Phi}$-valued configurations; $\mathcal{D}A_0\,\mathcal{D}\vec A$ in components |
| $S[\tilde{A}_{\Phi}]=\int d^4r\,(-\tfrac14\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath})=-\tfrac12\int\mathrm{Re}\,\mathrm{Sc}(\tilde{F}\tilde{F}^{\natural})$ | Connection action, component and bilinear forms |
| $\tilde{A}_{\Phi,\Gamma}=\tilde{A}_{\Phi}-\tilde\nabla_\Phi\Gamma$, $S[\tilde{A}_{\Phi,\Gamma}]=S[\tilde{A}_{\Phi}]$ | Local transformation and invariance of the action |
| $\mathrm{Vol}(\mathcal{G})$ | Infinite symmetry group volume; the pathology of the naive integral |
| $G[\tilde{A}_{\Phi}]=\langle\tilde\nabla_\Phi,\tilde A_{\Phi}\rangle_{\natural}-\omega$ | Fixing condition |
| $1=\mathcal{J}_{\mathrm{FP}}[\tilde{A}_{\Phi}]\int\mathcal{D}\Gamma\,\delta(G[\tilde{A}_{\Phi,\Gamma}])$ | Faddeev–Popov identity |
| $\mathcal{J}_{\mathrm{FP}}[\tilde{A}_{\Phi}]$ | Faddeev–Popov determinant; invariant |
| $\mathcal{J}_{\mathrm{FP}}=\det(-\Box_\Phi)$ (abelian) | Field-independent determinant; no ghosts |
| $\mathcal{J}_{\mathrm{FP}}=\det(\partial\cdot D)$ (non-abelian) | Field-dependent determinant; ghosts required |
| $(D_{\imath})_{ab}=\partial/\partial R_{\imath}\delta_{ab}+g\sum_c f_{abc}A_{\imath c}$ | Covariant derivative in the adjoint representation |
| $B$ | Nakanishi–Lautrup field representing the delta functional |
| $\zeta$ | Parameter; multiplies the longitudinal projector |
| $\delta_{\imath\jmath}=(1,1,1,1)$, $N=\sum_{\imath} p_{\imath} p_{\imath}$ | Unit metric on the units $e_t,\vec e_x,\vec e_y,\vec e_z$; invariant momentum scalar |
| $\mathcal F_{\mathrm{med},\imath\jmath}=-N\delta_{\imath\jmath}+(1-1/\zeta)p_{\imath} p_{\jmath}$ | Fixed-representative quadratic form; $K=-N(P+L/\zeta)$ |
| $D_{\imath\jmath}=\frac{-1}{N}\bigl(\delta_{\imath\jmath}-(1-\zeta)p_{\imath} p_{\jmath}/N\bigr)$ | Connection propagator; $D=\frac{-1}{N}(P+\zeta L)$ |
| $P_{\imath\jmath}=\delta_{\imath\jmath}-p_{\imath} p_{\jmath}/N$, $P^2=P$, $\mathrm{tr}P=3$, $P_{\imath\jmath}p_{\jmath}=0$ | Transverse projector (verified) |
| $L_{\imath\jmath}=p_{\imath} p_{\jmath}/N$, $L^2=L$, $\mathrm{tr}L=1$, $P+L=\delta$, $PL=LP=0$ | Longitudinal projector; carries the parameter |
| $(D(\zeta)-D(\zeta_2))_{\imath\jmath}j_{\jmath}=0$ for $\sum_{\jmath} p_{\jmath} j_{\jmath}=0$ | Parameter independence for conserved currents (verified) |
| $a,b,c$ | Adjoint and ghost indices, written low; every contraction over them is an explicit sum |

## Further Reading

- C. Becchi, A. Rouet and R. Stora, "Renormalization of Gauge Theories," *Annals of Physics* **98** (1976) 287–321, for the nilpotent symmetry of the fixed-representative Lagrangian and the cohomological route.
- T. Kugo and I. Ojima, "Local Covariant Operator Formalism of Non-Abelian Gauge Theories and Quark Confinement Problem," *Progress of Theoretical Physics Supplement* **66** (1979) 1–130, for the physical-state condition and the cohomology of the BRST charge.
- L. D. Faddeev and V. N. Popov, "Feynman Diagrams for the Yang–Mills Field," *Physics Letters B* **25** (1967) 29–30, for the choice of representative identity and the determinant.
- Steven Weinberg, *The Quantum Theory of Fields, Vol. II: Modern Applications* (Cambridge, 1996), for the functional-integral quantization of connection, the choice of representative parameter, and the Ward identities.
- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the Faddeev–Popov procedure, the fixed-representative propagator, and the transverse projector.
- Claude Itzykson and Jean-Bernard Zuber, *Quantum Field Theory* (McGraw-Hill, 1980), for the Gaussian functional integral, the determinant factors, and the covariant-gauge propagators.
- L. D. Faddeev, "Feynman Integral for Singular Lagrangians," *Theoretical and Mathematical Physics* **1** (1969) 1–13, for the functional-integral treatment of gauge degeneracy.
- John C. Taylor, *Gauge Theories of Weak Interactions* (Cambridge, 1976), for the parameter independence of physical amplitudes and the Ward–Slavnov–Taylor identities.
