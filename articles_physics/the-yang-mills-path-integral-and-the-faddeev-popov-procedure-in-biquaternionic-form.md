# __The Yang–Mills Path Integral and the Faddeev–Popov Procedure in Biquaternionic Form__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/the-yang-mills-path-integral-and-the-faddeev-popov-procedure-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The companion article *The Connection Path Integral in Biquaternionic Form* specialises the functional integral to a connection and develops the Faddeev–Popov procedure for the **abelian** case: the orbit, the compensating determinant, and the Gaussian evaluation that yields the propagator. It records the non-abelian determinant only as a structure, $\mathcal{J}_{\mathrm{FP}}=\det(\partial/\partial R_{\imath} D_{\imath})$ up to the overall sign of a determinant, and leaves its development to the present subcategory. This is that development. The companion article *The Yang–Mills Equation in Biquaternionic Form* writes the classical non-abelian field equation $\sum_{\imath} D_{\imath} F_{\imath\jmath}=J_{\jmath}$ and its covariant conservation $\sum_{\jmath} D_{\jmath} J_{\jmath}=0$; the present article places that equation inside the path integral and asks what survives of it as an operator statement.

Three features distinguish the non-abelian procedure from the abelian one, and they organise everything below.

- **The determinant is a functional of the connection.** In the abelian theory the Faddeev–Popov determinant is the field-independent constant $\det\Box_\Phi^{-1}$, and the ghosts it would introduce decouple. In the non-abelian theory the determinant depends on $\mathcal A$ through the commutator term of the covariant derivative, and it must be represented by anticommuting fields. The ghosts are therefore not an optional device; they are the determinant written as a functional integral.
- **The quantum equation of motion is an expectation value.** The classical equation $\sum_{\imath} D_{\imath} F_{\imath\jmath}=J_{\jmath}$ becomes the Schwinger–Dyson statement $\langle \sum_{\imath} D_{\imath} F_{\imath\jmath}\rangle=\langle J_{\jmath}\rangle$, with contact terms at coincident points, and its local invariance content is carried by the Slavnov–Taylor identities rather than by an operator equation.
- **The representative slice is not global.** The Faddeev–Popov construction inserts unity only if the fixing condition selects one representative on each orbit. For the non-abelian theory on a non-trivial bundle it does not, and the copies — the Gribov ambiguity — are supplementary data of the non-abelian case, absent in the abelian one.

The algebra contributes at three points, and they are the reason the construction is not merely a transcription. The algebra is realized by the quaternion commutator inside the material sector, so the structure constants $f_{abc}$ are read off from $\varepsilon_{abc}$ and the Jacobi identity that closes the Slavnov–Taylor and BRST algebras is a consequence of the associativity of $\mathbb{B}$. The Faddeev–Popov operator is a material-sector differential operator twisted by the informational adjoint action — the same adjoint action that *Integer-Spin Quantization and the Adjoint Action on the Material Sector in Biquaternionic Form* identifies as the spin-one representation — so the operator that the ghosts invert is, on its internal indices, a spin-one object. And the ghosts themselves lie outside $\mathbb{B}$: the algebra is ungraded, every element of it is even, and no product of two elements of $\mathbb{B}$ is odd, so the determinant lives in the Grassmann envelope $\mathbb{B}\otimes\Lambda$, exactly as the fermionic Gaussian integral requires.

We use the conventions of the companion articles throughout. The biquaternion algebra is $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_{\imath}^2=-e_t$, $\vec e_j\vec e_{\imath}=-\delta_{j\imath}e_t+\varepsilon_{j\imath l}\vec e_l$, and central scalar imaginary $i$. The material and informational sectors are
$$
\mathbb{B}_{\Phi}=\mathrm{span}_\mathbb{R}\{ie_t,\vec e_x,\vec e_y,\vec e_z\},
\qquad
\mathbb{B}_{\Psi}=\mathrm{span}_\mathbb{R}\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\},
\qquad
\mathbb{B}=\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi} ,
$$
and the centre is $\mathbb{B}_{C}=\mathrm{span}_\mathbb{R}\{e_t,ie_t\}$. The gradient is $\tilde\nabla_\Phi=e_t\,\partial/\partial R_t+\vec e_x\,\partial/\partial R_x+\vec e_y\,\partial/\partial R_y+\vec e_z\,\partial/\partial R_z$, with conjugate $(\tilde\nabla_\Phi)^{\natural}$ and $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2$; the material reading is $Q_t=i q'_t$ with $Q_{\imath}=q_{\imath}$, so that the interval $\sum_{\imath} Q_{\imath}^2=-{r'_{t}}^2+r_x^2+r_y^2+r_z^2$ carries its one minus in the square of that $i$. The non-abelian sector is built on the compact factor
$$
\mathfrak{su}(2)=\operatorname{span}_\mathbb{R}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb{B}_{\Phi} ,
\qquad
[\vec e_a,\vec e_b]=2\sum_c\varepsilon_{abc}\vec e_c ,
\qquad
T_a=\tfrac12 \vec e_a ,\ \ [T_a,T_b]=\sum_c\varepsilon_{abc}T_c ,\ \ 2\,\mathrm{Sc}(T_aT_b)=-\tfrac12\delta_{ab},
$$
with the connection $\mathcal{A}_{\imath}=\sum_a\mathcal{A}_{\imath a} \vec e_a\in\mathrm{SU}(2)$, the coupling $\kappa=2\pi q$, the covariant derivative $D_{\imath}=\partial/\partial R_{\imath}+i\kappa\mathcal{A}_{\imath}$, the curvature $F_{\imath\jmath}=\partial/\partial R_{\imath}\,\mathcal{A}_{\jmath}-\partial/\partial R_{\jmath}\,\mathcal{A}_{\imath}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$, its adjoint law $F_{2,\imath\jmath}=\tilde UF_{\imath\jmath}\tilde U^{-1}$ for a unit real quaternion $\tilde U$, and the adjoint covariant derivative $D_{\imath} \tilde{Q}=\partial/\partial R_{\imath} \tilde{Q}+i\kappa[\mathcal{A}_{\imath},\tilde{Q}]$. The connection components are taken in the unnormalized basis $\vec e_a$, in which the structure constants are $f_{abc}=2\varepsilon_{abc}$; in the normalized basis $T_a=\tfrac12 \vec e_a$ the same algebra reads $[T_a,T_b]=\sum_c\varepsilon_{abc}T_c$, with $f_{abc}=\varepsilon_{abc}$, and in the Hermitian-generator realization $T_a=i\vec e_a\in\mathbb{B}_{\Psi}$ of the BRST companion it reads $[T_a,T_b]=2i\sum_c\varepsilon_{abc}T_c=i\sum_c f_{abc}T_c$, with $f_{abc}=2\varepsilon_{abc}$ in that realization. The two realizations are related by the central $i$, which exchanges the sectors, and the same structure constants $f_{abc}$ serve both. The matrix trace on the $\mathfrak{su}(2)$ factor is written $\mathrm{tr}$ and is distinct from the informational reduction $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$. The constants are carried in every exponent, which reads $2\pi iS$ with $\frac{1}{2\pi}$ the action quantum; no unit is set to one.

- Companion article *The Connection Path Integral in Biquaternionic Form*, for the abelian Faddeev–Popov construction, the fixing parameter and the propagator.
- Companion article *The Yang–Mills Equation in Biquaternionic Form*, for the non-abelian curvature, the field equation and covariant conservation.
- Companion article *Non-Abelian Connections in Biquaternionic Form*, for the connection, the adjoint transformation law and the Yang–Mills density.
- Companion article *BRST Symmetry in Biquaternionic Form*, for the nilpotent odd derivation, the fixing the representative fermion and the cohomological description of physical states.
- Companion article *Connection Curvature and the Bianchi Identity in Biquaternionic Form*, for the curvature conventions and the Bianchi identity.
- Companion article *Integer-Spin Quantization and the Adjoint Action on the Material Sector in Biquaternionic Form*, for the adjoint action as the spin-one representation.
- Companion article *The Functional Integral in Biquaternionic Form*, for the measure, the Gaussian evaluation and the Euclidean rotation.
- Companion article *The Renormalization Group in Biquaternionic Form*, for the running of the non-abelian coupling.

## The Non-Abelian Action and Its Orbit

### The Action and the Invariance

The Yang–Mills action of the framework is the invariant density of the companion articles,
$$
S_{\mathrm{YM}}[\mathcal{A}]=-\int d^4r\,\mathrm{tr}\langle\tilde{\mathcal{F}}\rangle_{\natural},
\qquad
\tilde{\mathcal{F}}=\tilde\nabla_\Phi\mathcal{A}+\tfrac{i\kappa}{2}\,[\mathcal{A},\mathcal{A}],\qquad \mathcal{A}=\sum_a\mathcal{A}_aT_a .
$$
The trace is the matrix trace on the $\mathfrak{su}(2)$ factor, taken in the defining two-dimensional representation; the combination is invariant because $F_{2,\imath\jmath}=\tilde UF_{\imath\jmath}\tilde U^{-1}$ and the trace is cyclic. Under a local transformation $\tilde U(\tilde{Q})$, the connection shifts by an inhomogeneous term,
$$
\mathcal{A}_{2,\imath}=\tilde U\mathcal{A}_{\imath} \tilde U^{-1}+\frac{i}{\kappa}(\partial/\partial R_{\imath} \tilde U)\tilde U^{-1},
$$
and the action is unchanged, $S_{\mathrm{YM}}[\mathcal{A}_{\tilde U}]=S_{\mathrm{YM}}[\mathcal{A}]$. The same holds for the full Yang–Mills action including a matter sector, provided the matter fields transform in the representation the covariant derivative presupposes.

### The Orbit and the Infinite Factor

The integration variable is an $\mathrm{SU}(2)$-valued one-form, and the measure is the product over its components,
$$
\mathcal{D}\mathcal{A}=\prod_{\imath=0}^{3}\prod_{a=1}^{3}\mathcal{D}\mathcal{A}_{\imath a} ,
$$
written in components because $\mathrm{SU}(2)$ is real three-dimensional. The local transformation is a shift of the connection by $\frac{i}{\kappa}(D_{\imath} \tilde U)\tilde U^{-1}$ with $(D_{\imath} \tilde U)=\partial/\partial R_{\imath} \tilde U+i\kappa[\mathcal{A}_{\imath},\tilde U]$ the covariant derivative of the group-valued function; the orbit through $\mathcal{A}$ is the set of all $\mathcal{A}_{\tilde U}$. The integrand $\exp(i\theta_{\mathrm{ym}})$ is constant on the orbit, and the measure is invariant under the shift, so the integral factorizes as in the abelian case,
$$
Z=\int\mathcal{D}\mathcal{A}\,\exp(i\theta_{\mathrm{ym}})
=\mathrm{Vol}(\mathcal{G})\int_{\text{orbits}}\mathcal{D}\mathcal{A}_{\mathrm{rep}}\,\exp(i\theta_{\mathrm{ym}}),
$$
with $\mathrm{Vol}(\mathcal{G})$ the infinite volume of the group of local transformations. The factor is an artifact of the parameterization and must be removed; the Faddeev–Popov construction removes it, and in the non-abelian case it does so at the cost of the determinant and the ghosts.

Throughout, $\theta_{\mathrm{ym}}:=2\pi S_{\mathrm{YM}}[\mathcal{A}]$ is real: the Yang--Mills action is $-\int d^4r\,\mathrm{tr}\langle\tilde{\mathcal{F}},\tilde{\mathcal{F}}\rangle$, a real number for real potentials, so $\exp(i\theta_{\mathrm{ym}})$ is a phase of modulus one and the weight on each orbit is unitary.

## Choice of Representative and the Faddeev–Popov Determinant

### Inserting Unity

Let $G_a[\mathcal{A}]=0$ be a fixing condition, one equation for each generator, and let $\mathcal{A}_{\tilde U}$ denote the local transform of $\mathcal{A}$ by $\tilde U$. The Faddeev–Popov identity is
$$
\boxed{\;1=\mathcal{J}_{\mathrm{FP}}[\mathcal{A}]\int\mathcal{D}\tilde U\;\delta\!\left(G[\mathcal{A}_{\tilde U}]\right)\;},
$$
which defines the determinant $\mathcal{J}_{\mathrm{FP}}[\mathcal{A}]$: it is the inverse of the volume, in the space of local transformations, of the set that satisfies the condition, and it therefore compensates the infinite factor. The determinant is invariant,
$$
\mathcal{J}_{\mathrm{FP}}[\mathcal{A}_{\tilde U}]=\mathcal{J}_{\mathrm{FP}}[\mathcal{A}],
$$
because the composition of two local transformations is a local transformation. Shifting the integration variable at fixed $\tilde U$ and using the invariance of the measure, of the action and of $\mathcal{J}_{\mathrm{FP}}$, the identity turns the integral into
$$
Z=\int\mathcal{D}\mathcal{A}\;\mathcal{J}_{\mathrm{FP}}[\mathcal{A}]\,\delta\!\left(G[\mathcal{A}]\right)\exp(i\theta_{\mathrm{ym}}),
$$
in which the orbit is represented once and the volume factor is gone. The construction is the same as the abelian one in the companion article; what changes is the value of $\mathcal{J}_{\mathrm{FP}}$.

### The Determinant of the Non-Abelian Theory

Near a configuration that satisfies $G=0$, the variation of the fixing the representative functional under an infinitesimal local transformation with parameter $\Gamma_a$ is
$$
\delta G_a[\mathcal{A}]=\sum_b M_{ab}\Gamma_b ,
\qquad
M_{ab}=\frac{\delta G_a}{\delta\Gamma_b},
$$
and the determinant is $\mathcal{J}_{\mathrm{FP}}[\mathcal{A}]=\det M$. For the **Lorenz fixing condition** $G_a=\sum_{\imath}\partial/\partial R_{\imath}\,\mathcal{A}_{\imath a}-\omega_a$, the variation is
$$
\mathcal{A}_{\imath a}\longmapsto\mathcal{A}_{\imath a}-(D_{\imath}\Gamma)_a ,
\qquad
(D_{\imath}\Gamma)_a=\partial/\partial R_{\imath}\,\Gamma_a+i\kappa\sum_{b,c}f_{abc}\mathcal{A}_{\imath b}\Gamma_c ,
$$
so that
$$
M_{ab}=-\sum_{\imath}\partial/\partial R_{\imath} D_{\imath ab}
=-\Box_\Phi\,\delta_{ab}+i\kappa \sum_c f_{abc}\partial/\partial R_{\imath}\,\mathcal{A}_{\imath c}+\cdots ,
$$
with $D_{\imath ab}=\partial/\partial R_{\imath}\,\delta_{ab}-i\kappa\sum_c f_{abc}\mathcal{A}_{\imath c}$ the covariant derivative in the adjoint representation and $f_{abc}$ the structure constants. The identity $D_{\imath ab}=\partial/\partial R_{\imath}\,\delta_{ab}-i\kappa\sum_c f_{abc}\mathcal{A}_{\imath c}$ is fixed by the requirement that it reproduce $(D_{\imath} \tilde{Q})_a=\partial/\partial R_{\imath} Q_a+i\kappa[\mathcal{A}_{\imath},\tilde{Q}]_a$ on an algebra-valued field; it was verified on a generic superposition of the three generators, and the structure constants it uses are read off from the quaternion commutator,
$$
[\vec e_a,\vec e_b]=2\sum_c\varepsilon_{abc}\vec e_c
\qquad\Longrightarrow\qquad
f_{abc}=2\varepsilon_{abc},
$$
which was verified on the defining representation, $[T_a,T_b]=\sum_c\varepsilon_{abc}T_c$ with $T_a=\tfrac12 \vec e_a$.

The determinant is field-dependent. In the abelian limit the connection is central, the commutator vanishes, $f_{abc}=0$, and $M=-\Box_\Phi$ is the field-independent operator of the companion article; in the non-abelian theory the term $i\kappa \sum_c f_{abc}\partial/\partial R_{\imath}\,\mathcal{A}_{\imath c}$ is present, and $\mathcal{J}_{\mathrm{FP}}[\mathcal{A}]$ is a functional of the connection. The overall sign of $M$ is fixed by the direction of the infinitesimal transformation, $M_{ab}=\delta G_a/\delta\Gamma_b$, and a change of that sign multiplies $\mathcal{J}_{\mathrm{FP}}$ by a constant and leaves $Z$ unchanged; the companion article's $\det(\partial/\partial R_{\imath} D_{\imath})$ is this same determinant with the opposite overall sign, not a different operator.

### The Jacobi Identity and Associativity

The algebra that the determinant's locality and the Ward–Slavnov–Taylor identities require is the Jacobi identity of the structure constants,
$$
\sum_e\left(f_{abe}f_{cde}+f_{bce}f_{ade}+f_{cae}f_{bde}\right)=0 .
$$
In the framework this identity is not an independent axiom. The structure constants are the coefficients of the commutator, the commutator is the antisymmetrization of the associative product of $\mathbb{B}$, and the Jacobi identity is the associativity of that product written in bracket form. The companion article *BRST Symmetry in Biquaternionic Form* isolates this fact for the nilpotency $s^2=0$; the same identity is what makes the Slavnov–Taylor algebra close below.

## The Ghost Fields and the Grassmann Envelope

### The Fermionic Gaussian Integral

The determinant that the fixing the representative identity produces can be written as a functional integral over anticommuting fields, by the finite-dimensional identity
$$
\det M=\int\prod_a d\bar c_a\,dc_a\;\exp\big(-\sum_{a,b}\bar c_a M_{ab}c_b\big),
$$
with $c_a,\bar c_a$ odd, $c_ac_b=-c_bc_a$, and the Gaussian integral evaluated by the same pairing that the bosonic integral uses. This is the standard device that converts a determinant into a local action, and it is the origin of the Faddeev–Popov ghosts. Applied to $\mathcal{J}_{\mathrm{FP}}[\mathcal{A}]=\det(-\sum_{\imath}\partial/\partial R_{\imath} D_{\imath ab})$, it gives
$$
\mathcal{J}_{\mathrm{FP}}[\mathcal{A}]=\int\mathcal{D}c\,\mathcal{D}\bar c\;\exp\!\left(i\int d^4r\,\sum_{a,b}\bar c_a\,M_{ab}c_b\right)
=\int\mathcal{D}c\,\mathcal{D}\bar c\;\exp\!\left(iS_{\mathrm{gh}}\right),
$$
$$
\boxed{\;S_{\mathrm{gh}}=-\int d^4r\;\sum_a\bar c_a\,\sum_{\imath}\partial/\partial R_{\imath}(D_{\imath} c)_a\;},
\qquad
(D_{\imath} c)_a=\partial/\partial R_{\imath} c_a+i\kappa\sum_{b,c}f_{abc}\mathcal{A}_{\imath b}c_c .
$$
The ghost $c_a$ and the antighost $\bar c_a$ are Lorentz scalars of opposite ghost number; the antighost is the conjugate field, and the action is the standard one. Its form is exactly the ghost term that *BRST Symmetry in Biquaternionic Form* takes as given; here it has been derived from the measure.

### Where the Ghosts Live

The ghosts are anticommuting, and $\mathbb{B}$ contains no such element: it is not a division algebra — $\mathbb{B}\cong M_2(\mathbb{C})$ contains nonzero nilpotents, among them $(\vec e_x+i\vec e_y)/2$, whose square vanishes — but nilpotency is not oddness, and the algebra is ungraded, so every element of $\mathbb{B}$ is even and no element anticommutes with its fellows. The ghosts therefore cannot be elements of $\mathbb{B}$. They are elements of the Grassmann envelope
$$
\mathbb{B}\otimes\Lambda,
\qquad
\Lambda=\Lambda_{0}\oplus\Lambda^1,
$$
with $\Lambda^1$ generated by anticommuting $\varkappa_i$, and a ghost is written $c=\sum_a c_aT_a\otimes\varkappa$. The algebra supplies the generators $T_a$, the structure constants and the module; the odd coordinates are adjoined. This is the same statement the Fock companion makes for the ladder operators and the BRST companion makes for the doublet: the framework's algebra is even, and the odd sector is tensored on.

### The Fixed-representative Action

Collecting the pieces, the fixed-representative Yang–Mills action is
$$
S=S_{\mathrm{YM}}+S_{\mathrm{gf}}+S_{\mathrm{gh}},
\qquad
S_{\mathrm{gf}}=-\frac{1}{2\zeta}\int d^4r\,\sum_a\left(\sum_{\imath}\partial/\partial R_{\imath}\,\mathcal{A}_{\imath a}\right)^2 ,
$$
where $\zeta$ is the parameter. The fixing term is the elimination of the Nakanishi–Lautrup field $B_a$ of the BRST companion, whose equation of motion is $B_a=-\zeta^{-1}\sum_{\imath}\partial/\partial R_{\imath}\,\mathcal{A}_{\imath a}$; the three terms together are no longer invariant but are invariant under the nilpotent odd derivation $s$, a statement developed in the BRST companion and not repeated here. The partition function that the ghosts define,
$$
Z=\int\mathcal{D}\mathcal{A}\,\mathcal{D}c\,\mathcal{D}\bar c\;\exp(i\theta_{\mathrm{act}}),
$$
is the Yang–Mills path integral of the framework.

Throughout this article $\theta_{\mathrm{act}}:=2\pi \mathrm{Re}\,S$ is the angle of the action: it is real whenever the action is real, and it is the angle the wave form carries. The weight $\kappa_{\mathrm{act}}:=-2\pi \mathrm{Im}\,S$ accompanies it, zero for a real action and positive for a decaying amplitude, so that $\exp(i\theta_{\mathrm{act}})=\exp(i\theta_{\mathrm{act}})\exp(-\kappa_{\mathrm{act}})$. A complex action carries both factors; a real action carries the angle alone.

## The Propagator and Independence of the Fixing Parameter

### The Quadratic Form

At quadratic order in the fields the fixed-representative action is
$$
S^{(2)}=\tfrac12\int d^4r\;\sum_{\imath,\jmath,a}\mathcal{A}_{\imath a}\left(\delta_{\imath\jmath}\Box_\Phi-(1-\tfrac1\zeta)\partial^2/\partial R_{\imath}\partial R_{\jmath}\right)\mathcal{A}_{\jmath a},
$$
whose inversion gives the connection propagator, in momentum space, with $p^{2}\equiv-\sum_{\imath} p_{\imath} p_{\imath}$ the momentum-space invariant,
$$
D_{\imath\jmath}(p)=\frac{1}{p^{2}}\left(\delta_{\imath\jmath}+\frac{p_{\imath} p_{\jmath}}{p^{2}}\right)-\frac{\zeta}{p^{2}}\frac{p_{\imath} p_{\jmath}}{p^{2}}
=\frac{1}{p^{2}}\left(\delta_{\imath\jmath}+(1-\zeta)\frac{p_{\imath} p_{\jmath}}{p^{2}}\right).
$$
The projector algebra is that of the companion article, and the series convention $\sum_{\imath} p_{\imath} p_{\imath}=-p^{2}$ fixes its signs: writing $P_{\imath\jmath}=\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/p^{2}=\delta_{\imath\jmath}-p_{\imath} p_{\jmath}/(\sum_{\imath} p_{\imath} p_{\imath})$ and $L_{\imath\jmath}=-p_{\imath} p_{\jmath}/p^{2}=p_{\imath} p_{\jmath}/(\sum_{\imath} p_{\imath} p_{\imath})$, one has $P^2=P$, $L^2=L$, $PL=LP=0$, $P+L=\delta$, $\mathrm{tr}\,P=3$, $\mathrm{tr}\,L=1$, and $\sum_{\imath} p_{\imath} P_{\imath\jmath}=0$. Here $p^{2}$ is the momentum-space eigenvalue of the central $\Box_\Phi$ in the series convention, so that the transverse projector is $\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/p^{2}$. The signs of $P$ and $L$ are tied to the momentum convention: they are fixed by the invariant $\sum_{\imath} p_{\imath} p_{\imath}=-p^{2}$, and using $+\sum_{\imath} p_{\imath} p_{\imath}$ in place of $p^{2}$ gives a matrix that is neither transverse nor idempotent. This is the projector that *Canonical Quantization of the Biquaternion Proca Field* writes as the polarization completeness relation $\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/\mu^2$, with $\mu$ the mass. On shell $p^{2}=\mu^2$, so that relation is $\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/p^{2}$; the two symbols stay distinct, because $\mu$ is the mass there and the spacetime index here, and $p^{2}$ exists in the massless theory where $\mu=0$. The connection path-integral companion writes the same projector with its norm $N=-p^{2}$, and with $D=p^{-2}(P+\zeta L)$ the two agree term by term. The parameter multiplies the longitudinal projector alone, and for a conserved external current, $\sum_{\jmath} p_{\jmath} j_{\jmath}=0$, the difference between two propagators with different $\zeta$ annihilates the current,
$$
\big(D(\zeta)-D(\zeta_2)\big)_{\imath\jmath}j_{\jmath}=0 ,
$$
so that physical amplitudes are parameter independent. This is the content the companion article verifies in the abelian theory; it is unchanged in the non-abelian theory, because the statement is about the quadratic form and the conservation of the external current.

### What the Non-Abelian Theory Adds

Two additions are specific to the non-abelian case. The first is that the external current of the connection is itself charged, $J_{2,\jmath}=\tilde UJ_{\jmath} \tilde U^{-1}$, and is covariantly conserved, $\sum_{\jmath} D_{\jmath} J_{\jmath}=0$, so the identity $\sum_{\jmath} p_{\jmath} j_{\jmath}=0$ holds only after the commutator terms are included: ordinary conservation fails, $\partial/\partial R_{\jmath} J_{\jmath}=-i\kappa[\mathcal{A}_{\jmath},J_{\jmath}]$, as the Yang–Mills companion records. The Ward identity of the abelian theory therefore becomes a family of **Slavnov–Taylor identities**, one for each external leg, relating amplitudes with different numbers of ghosts and longitudinal connections. The second addition is that the propagator is not the whole of the quadratic theory: the fixed-representative action contains the cubic and quartic self-interactions of $\mathcal{A}$, and the ghost action contains the ghost–connection coupling $i\kappa\sum_{a,b,c}f_{abc}\bar c_a\partial/\partial R_{\imath}(\mathcal{A}_{\imath b}c_c)$. The one-loop two-point function therefore receives, in addition to the connection loop, the ghost loop and the connection tadpole; their contributions are what make the non-abelian beta function differ from the abelian one. For the pure $\mathrm{SU}(2)$ theory the one-loop coefficient is
$$
\beta_\kappa=-\frac{\kappa^3}{16\pi^2}b_0 ,
\qquad
b_0=\frac{11}{3}C_2(G)=\frac{11}{3}\cdot 2=\frac{22}{3},
$$
with $C_2(G)=N=2$ the adjoint quadratic Casimir of $SU(2)$; the coefficient is positive, so the coupling is asymptotically free. This is the standard one-loop result, read in the framework's normalization; the companion article *The Renormalization Group in Biquaternionic Form* records it and the two-loop extension.

## The Quantum Yang–Mills Equation

The classical equation of the companion article is $\sum_{\imath} D_{\imath} F_{\imath\jmath}=J_{\jmath}$, with $\sum_{\jmath} D_{\jmath} J_{\jmath}=0$. Inside the path integral it becomes an expectation value, and the derivation is the Schwinger–Dyson argument. For any functional $\mathcal{O}[\mathcal{A}]$ of the connection,
$$
0=\int\mathcal{D}\mathcal{A}\,\frac{\delta}{\delta\mathcal{A}_{\imath a}(x)}\Big(\mathcal{O}[\mathcal{A}]\,\exp(i\theta_{\mathrm{act}})\Big),
$$
because the integral of a total derivative in field space vanishes. Performing the derivative,
$$
\left\langle\frac{\delta\mathcal{O}}{\delta\mathcal{A}_{\imath a}(x)}\right\rangle
+i\left\langle\mathcal{O}\,\frac{\delta S}{\delta\mathcal{A}_{\imath a}(x)}\right\rangle=0 .
$$
Taking $\mathcal{O}=1$ gives the **quantum equation of motion**,
$$
\left\langle\frac{\delta S}{\delta\mathcal{A}_{\imath a}(x)}\right\rangle=0 ,
$$
and taking $\mathcal{O}$ to be a product of fields gives the hierarchy of contact terms that the equation of motion generates at coincident points. The variation of the Yang–Mills action is the covariant divergence of the field strength,
$$
\frac{\delta S_{\mathrm{YM}}}{\delta\mathcal{A}_{\imath a}(x)}=\big(\sum_{\jmath} D_{\jmath} F_{\jmath\imath}\big)_a(x),
$$
so that, separating the source terms that the fixing the representative and ghost actions contribute,
$$
\left\langle\big(\sum_{\imath} D_{\imath} F_{\imath\jmath}\big)_a\right\rangle
=\left\langle J_{\mathrm{gf},\jmath,a}\right\rangle+\left\langle J_{\mathrm{gh},\jmath,a}\right\rangle ,
$$
where $J_{\mathrm{gf}}$ and $J_{\mathrm{gh}}$ are the sources generated by $-\frac{1}{2\zeta}(\partial\cdot\mathcal{A})^2$ and by the ghost action. Two comments make the statement precise.

- **The equation holds inside correlators, up to contact terms.** The classical equation is the statement that the integrand of the path integral is stationary; the quantum statement is that the expectation value of the variation vanishes, and additional operators inserted at the same point produce the contact terms. This is general and standard, not special to the connection.
- **The local invariance content is in the identities, not in the equation.** Local invariance of the action does not survive fixing the representative as invariance of $S$; it survives as the Slavnov–Taylor identities relating Green functions, which are the quantum transcription of the statement that physical amplitudes are independent of the parameter and that longitudinal connections decouple from physical states. The equation of motion and the identities together replace the classical equation $\sum_{\imath} D_{\imath} F_{\imath\jmath}=J_{\jmath}$.

What the algebra adds here is an interpretation rather than a formula. The covariant divergence that the quantum equation averages is built from the commutator $\sum_{\imath}[\mathcal{A}_{\imath},F_{\imath\jmath}]$, and the commutator is the adjoint action of the material sector on itself; the current, being the covariant divergence of the curvature, transforms in the adjoint too, $J_{2,\jmath}=\tilde UJ_{\jmath} \tilde U^{-1}$; and the source is therefore a spin-one object of the material sector, exactly as the curvature is. The quantum equation is the stationarity of a functional whose internal index is the spin-one index of the adjoint action.

## Slicing The Representative and the Gribov Ambiguity

The Faddeev–Popov identity presupposes that the fixing condition $G=0$ intersects each orbit exactly once: the insertion of unity is an identity for each orbit, and the argument that the determinant cancels the volume requires the set of solutions to be a single point per orbit. In the abelian theory on a topologically trivial background this holds for the Lorenz fixing condition, and the determinant is field-independent. In the non-abelian theory it fails, and the failure is structural.

The obstruction has two parts, one analytic and one topological. Analytically, for a generic non-abelian configuration the equation $G[\mathcal{A}_{\tilde U}]=0$, that is $\sum_{\imath}\partial/\partial R_{\imath}\,\mathcal{A}_{\tilde U,\imath}=0$, has more than one solution $\tilde U$; the extra solutions are the **Gribov copies**. The Faddeev–Popov operator $M_{ab}=-\partial\cdot D_{ab}$ is the Hessian of the fixing the representative functional, and the copies appear where it develops a zero eigenvalue; the set of configurations where this happens is the **Gribov horizon**. Topologically, the space of connections modulo local transformations is not covered by a single representative slice: a continuous global fixing condition would be a section of a non-trivial bundle, and the standard argument of Singer shows that no such section exists for the non-abelian theory on the sphere or on any non-trivial bundle.

Two consequences follow, and both are properties of the non-abelian path integral as such.

- **The Faddeev–Popov integral overcounts.** A slice that meets an orbit $k$ times is counted $k$ times, and the determinant alone does not correct for it. The corrected integral restricts the configuration space to a **fundamental domain** in which the fixing condition has a unique solution, the interior of the Gribov region; the boundary is the horizon.
- **The horizon is dynamical.** Because the horizon is a statement about the Faddeev–Popov operator, it is affected by the connection, and the low-momentum behaviour of the connection's propagator is modified by the restriction. This is the analytic setting in which the confining behaviour of the non-abelian theory is studied in the continuum; the non-perturbative construction in which the area law is established is the lattice regularization, cited below.

In the framework's terms the ambiguity is a statement about the adjoint action, and it is worth stating why the two cases differ. In the abelian theory the symmetry group is the centre, which is one-dimensional and abelian, the orbit direction is the gradient $\tilde\nabla_\Phi\Gamma$, and the fixing the representative equation is linear in $\Gamma$ with a field-independent operator. In the non-abelian theory the group is the unit quaternions, the orbit direction is $D_{\imath}\Gamma$ with a connection-dependent covariant derivative, and the equation is no longer linear in the field: the determinant's dependence on $\mathcal{A}$ and the non-uniqueness of the slice are the same fact seen from two sides. The algebra does not remove the ambiguity; it identifies the operator whose kernel creates it as the adjoint twisting of a central differential operator, and it records that the ambiguity is a property of the non-abelian orbit, exactly as the non-abelian equation of motion is.

## What the Algebra Supplies and What It Imports

**Supplied by the algebra, and recomputed here.** The algebra as the compact factor $\mathfrak{su}(2)=\operatorname{span}_\mathbb{R}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb{B}_{\Phi}$, with structure constants $f_{abc}=2\varepsilon_{abc}$ read from the quaternion commutator; the Jacobi identity, hence the closure of the Slavnov–Taylor and BRST algebras, from associativity; the adjoint covariant derivative $D_{\imath ab}=\partial/\partial R_{\imath}\,\delta_{ab}-i\kappa\sum_c f_{abc}\mathcal{A}_{\imath c}$, verified against $(D_{\imath} \tilde{Q})_a=\partial/\partial R_{\imath} Q_a+i\kappa[\mathcal{A}_{\imath},\tilde{Q}]_a$ on a generic superposition; the Faddeev–Popov operator $M=-\partial\cdot D$, whose derivative part is the central d'Alembertian and whose internal part is the adjoint action; the parameter-independence of amplitudes built from conserved currents, from the projector algebra; and the observation that the ghosts require the Grassmann envelope because $\mathbb{B}$ has no odd elements.

**Imported, and left visible.** The Faddeev–Popov trick itself and the insertion of unity; the representation of a determinant by a fermionic Gaussian integral; the fixing condition and the parameter; the Nakanishi–Lautrup field; the Slavnov–Taylor identities and the standard renormalization of the coupling; the one-loop beta coefficient; the Gribov ambiguity and Singer's obstruction; and the non-perturbative construction of confinement. The algebra supplies the carrier and the structure constants; the analytic apparatus of the path integral is standard.

**Not supplied.** The symmetry group is fixed to the compact factor the algebra contains, so the construction is the $SU(2)$ theory (with the abelian factor available separately); the hypercharge, the chiral matter representation and the octet are outside it. No principle that fixes the representative is native to the algebra, and the choice of $\zeta$ remains external. The reality class of the connection is inherited unchanged from the companion articles, where no single Hermitian-conjugation eigenspace survives the transformation law: the inhomogeneous term $\frac{i}{\kappa}(\partial/\partial R_{\imath} \tilde U)\tilde U^{-1}$ is anti-Hermitian in the spatial directions and Hermitian in the $i r'_t$ direction, so that a uniform assignment of all four components to $\mathbb{B}_{\Phi}$ is preserved in the space directions and obstructed in the time direction, and the only consistent assignment is the mixed one, $\mathcal{A}_0$ in $\mathbb{B}_{\Phi}$ and $\mathcal{A}_{\imath}$ in $\mathbb{B}_{\Psi}$. Nothing in the path integral or the Faddeev–Popov procedure relieves that obstruction. As everywhere in the series, no empirical content is added.

## Summary

The Yang–Mills path integral is the functional integral of the companion article specialised to the non-abelian connection, and the Faddeev–Popov procedure is what makes it finite. The fixing the representative identity $1=\mathcal{J}_{\mathrm{FP}}[\mathcal{A}]\int\mathcal{D}\tilde U\,\delta(G[\mathcal{A}_{\tilde U}])$ defines a determinant that is invariant, and in the non-abelian theory the determinant depends on the connection through the commutator term of the adjoint covariant derivative,
$$
\mathcal{J}_{\mathrm{FP}}[\mathcal{A}]=\det\big(-\sum_{\imath}\partial/\partial R_{\imath} D_{\imath ab}\big),
\qquad
D_{\imath ab}=\partial/\partial R_{\imath}\,\delta_{ab}-i\kappa\sum_c f_{abc}\mathcal{A}_{\imath c} ,
$$
whereas in the abelian limit $f_{abc}=0$, $M=-\Box_\Phi$, and the determinant is field-independent. The determinant is written as a functional integral over anticommuting ghosts in the Grassmann envelope $\mathbb{B}\otimes\Lambda$, because $\mathbb{B}$ has no odd elements, and the resulting ghost action $S_{\mathrm{gh}}=-\int\sum_a\bar c_a\sum_{\imath}\partial/\partial R_{\imath}(D_{\imath} c)_a$ is the one the BRST companion takes as given.

The fixed-representative action $S=S_{\mathrm{YM}}+S_{\mathrm{gf}}+S_{\mathrm{gh}}$ has a quadratic part whose inversion gives the propagator
$$
D_{\imath\jmath}(p)=\frac{1}{p^{2}}\left(\delta_{\imath\jmath}+(1-\zeta)\frac{p_{\imath} p_{\jmath}}{p^{2}}\right),
$$
with the parameter in the longitudinal projector alone, so that amplitudes built from conserved currents are parameter independent. The non-abelian additions are the charged, covariantly conserved current; the Slavnov–Taylor identities in place of the abelian Ward identity; and the ghost and self-interaction loops that give the pure $SU(2)$ one-loop coefficient $b_0=22/3$.

The classical equation $\sum_{\imath} D_{\imath} F_{\imath\jmath}=J_{\jmath}$ becomes the Schwinger–Dyson statement
$$
\left\langle\big(\sum_{\imath} D_{\imath} F_{\imath\jmath}\big)_a\right\rangle=\left\langle J_{\mathrm{gf},\jmath,a}\right\rangle+\left\langle J_{\mathrm{gh},\jmath,a}\right\rangle ,
$$
valid inside correlators up to contact terms, with the connection content carried by the Slavnov–Taylor identities. The Faddeev–Popov procedure requires a unique representative per orbit; for the non-abelian theory this fails, and the Gribov copies and the Gribov horizon are the supplementary structure of the non-abelian case, the operator whose kernel produces them being the adjoint twisting of the central d'Alembertian.

The algebra's contribution is therefore specific and limited: it supplies the compact algebra inside the material sector, the structure constants, the Jacobi identity from associativity, and the adjoint action that twists the Faddeev–Popov operator; it does not supply the fixing condition, the odd coordinates, the loop integrals, the Gribov analysis, or any empirical content.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_j\vec e_{\imath}=-\delta_{j\imath}e_t+\varepsilon_{j\imath l}\vec e_l$ |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{C}=\mathrm{span}_\mathbb{R}\{e_t,ie_t\}$ | Centre of the algebra; abelian factor |
| $\tilde\nabla_\Phi,(\tilde\nabla_\Phi)^{\natural}$, $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2$ | Biquaternionic gradient, conjugate, d'Alembertian |
| $\delta_{\imath\jmath}=(1,1,1,1)$ | The unit metric on the four $Q_{\imath}$; the material reading is $Q_t=i q'_t$ |
| $\mathfrak{su}(2)=\operatorname{span}_\mathbb{R}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb{B}_{\Phi}$ | Compact algebra |
| $[\vec e_a,\vec e_b]=2\sum_c\varepsilon_{abc}\vec e_c$, $T_a=\tfrac12 \vec e_a$, $2\,\mathrm{Sc}(T_aT_b)=-\tfrac12\delta_{ab}$ | Generators and matrix trace |
| $a,b,c$; ${\imath},\jmath$ | Internal triplet and spacetime indices, both written low; every contraction over them is an explicit sum |
| $f_{abc}=2\varepsilon_{abc}$ | Structure constants from the quaternion commutator, in the unnormalized basis $\vec e_a$ ($f_{abc}=\varepsilon_{abc}$ in the normalized basis $T_a=\tfrac12\vec e_a$) |
| $\mathcal{A}_{\imath}=\sum_a\mathcal{A}_{\imath a} \vec e_a\in\mathrm{SU}(2)$, $\kappa=2\pi q$ | Connection and coupling |
| $D_{\imath}=\partial/\partial R_{\imath}+i\kappa\mathcal{A}_{\imath}$, $D_{\imath} \tilde{Q}=\partial/\partial R_{\imath} \tilde{Q}+i\kappa[\mathcal{A}_{\imath},\tilde{Q}]$ | Covariant derivative; adjoint action |
| $\tilde{\mathcal{F}}=\tilde\nabla_\Phi\mathcal{A}+\tfrac{i\kappa}{2}[\mathcal{A},\mathcal{A}]$ | Non-abelian curvature |
| $S_{\mathrm{YM}}=-\int\mathrm{tr}\langle\tilde{\mathcal{F}}\rangle_{\natural}$ | Yang–Mills action (matrix trace) |
| $\mathcal{D}\mathcal{A}=\prod_{\imath}\prod_a\mathcal{D}\mathcal{A}_{\imath a}$ | Measure on $\mathrm{SU}(2)$-valued configurations |
| $G_a[\mathcal{A}]=\sum_{\imath}\partial/\partial R_{\imath}\,\mathcal{A}_{\imath a}-\omega_a$ | Lorenz fixing condition |
| $1=\mathcal{J}_{\mathrm{FP}}[\mathcal{A}]\int\mathcal{D}\tilde U\,\delta(G[\mathcal{A}_{\tilde U}])$ | Faddeev–Popov identity |
| $M_{ab}=-\sum_{\imath}\partial/\partial R_{\imath} D_{\imath ab}$ | Faddeev–Popov operator (field-dependent) |
| $D_{\imath ab}=\partial/\partial R_{\imath}\,\delta_{ab}-i\kappa\sum_c f_{abc}\mathcal{A}_{\imath c}$ | Covariant derivative in the adjoint representation |
| $c_a,\bar c_a$ | Faddeev–Popov ghost and antighost, Grassmann-odd |
| $\mathbb{B}\otimes\Lambda$ | Grassmann envelope; adjoined odd coordinates |
| $S_{\mathrm{gh}}=-\int\sum_a\bar c_a\sum_{\imath}\partial/\partial R_{\imath}(D_{\imath} c)_a$ | Ghost action from the determinant |
| $S_{\mathrm{gf}}=-\tfrac{1}{2\zeta}\int\sum_a(\sum_{\imath}\partial/\partial R_{\imath}\,\mathcal{A}_{\imath a})^2$ | Fixing term; $\zeta$ the parameter |
| $p^{2}\equiv-\sum_{\imath} p_{\imath} p_{\imath}$ | Momentum-space invariant of the series convention |
| $D_{\imath\jmath}(p)=p^{-2}(\delta_{\imath\jmath}+(1-\zeta)p_{\imath} p_{\jmath}/p^{2})$ | Connection propagator |
| $P_{\imath\jmath}=\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/p^{2}$, $L_{\imath\jmath}=-p_{\imath} p_{\jmath}/p^{2}$ | Transverse and longitudinal projectors, $P+L=\delta$ |
| $\langle \sum_{\imath} D_{\imath} F_{\imath\jmath}\rangle=\langle J_{\jmath}\rangle$ | Quantum Yang–Mills equation (Schwinger–Dyson) |
| Slavnov–Taylor identities | Quantum content of local invariance in the non-abelian theory |
| Gribov copies, Gribov horizon | Multiple solutions of the fixing condition; zeros of $M$ |
| $b_0=\tfrac{11}{3}C_2(G)$ | One-loop coefficient; $C_2(G)=2$ for $SU(2)$ |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Plain trace reading, distinct from the matrix trace |

## Further Reading

- L. D. Faddeev and V. N. Popov, "Feynman diagrams for the Yang–Mills field," *Physics Letters B* **25** (1967) 29–30, for the choice of representative determinant and the ghost fields.
- G. 't Hooft, "Renormalizable Lagrangians for massive Yang–Mills fields," *Nuclear Physics B* **35** (1971) 167–188, for the choice of representative and ghost structure in renormalizable form.
- B. S. DeWitt, "Quantum theory of gravity. II. The manifestly covariant theory," *Physical Review* **162** (1967) 1195–1239, for the covariant background-field treatment of choice of representative.
- L. D. Faddeev and A. A. Slavnov, *Gauge Fields: An Introduction to Quantum Theory* (Benjamin/Cummings, 1980), for the Faddeev–Popov procedure, the Slavnov–Taylor identities and the quantum equations of motion.
- S. Weinberg, *The Quantum Theory of Fields, Vol. II: Modern Applications* (Cambridge, 1996), for the non-abelian path integral, the ghosts, the one-loop beta function and the asymptotically free sign.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the Schwinger–Dyson equations, the Ward and Slavnov–Taylor identities and the parameter-independence argument.
- V. N. Gribov, "Quantization of non-Abelian gauge theories," *Nuclear Physics B* **139** (1978) 1–19, for the copies and the horizon of the choice of representative condition.
- I. M. Singer, "Some remarks on the Gribov ambiguity," *Communications in Mathematical Physics* **60** (1978) 7–12, for the topological obstruction to a global gauge slice.
- N. Vandersickel and D. Zwanziger, "The Gribov problem and QCD dynamics," *Physics Reports* **520** (2012) 175–251, for the fundamental domain, the horizon condition and the continuum confinement setting.
- J. B. Kogut and L. Susskind, "Hamiltonian formulation of Wilson's lattice gauge theories," *Physical Review D* **11** (1975) 395–408, for the non-perturbative regulator in which the confining behaviour is established.
- M. F. Atiyah and I. M. Singer, "Dirac operators coupled to vector potentials," *Proceedings of the National Academy of Sciences* **81** (1984) 2597–2600, for the index theory of the covariant derivative in the adjoint representation.
