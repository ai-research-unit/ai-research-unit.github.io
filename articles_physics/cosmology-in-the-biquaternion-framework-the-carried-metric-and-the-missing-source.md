# __Cosmology in the Biquaternion Framework: The Carried Metric and the Missing Source__

----> <a href="../articles_physics_simplified/cosmology-in-the-biquaternion-framework-the-carried-metric-and-the-missing-source_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article states what the biquaternion framework carries of cosmology, and where the carrying stops. The positive half is exact and constructive: the frame route carries the FLRW line element for all three signs of spatial curvature, with an arbitrary scale factor and an arbitrary lapse, and the frame is written out explicitly in [FLRW in the Frame Route](flrw-in-the-frame-route.html). The negative half is equally exact: the framework's invariants are rank-two and its natural packaging of a rank-two tensor collapses to a trace, so the source the Friedmann equations need cannot be formed. No scale factor, no Hubble rate, and no equation of state is derived here; none exists in the framework. Each claim below is marked as one or the other, so that a carried standard metric is never mistaken for a framework result.

The evidence base is the framework's established articles, in the order of the read list: the algebra and its two sectors, the material and informational spaces, *Curved Spacetime and the Biquaternion Framework* (the frame route and its boundary), *The Einstein Field Equations in the Biquaternion Framework: The Linearised Dictionary and the Non-Linear Gap* (the dynamics, to whose central question the Friedmann equations belong), and *The Partition Function in Biquaternionic Form* (the framework's thermodynamics). Two features of the evidence shape everything below. First, the framework's relation to gravity is kinematic: it carries any Lorentzian metric in a frame field and determines none, so it carries any FLRW metric and selects no scale factor. Second — the point this article adds to that picture — the framework's invariants are **rank-two**. The pairing formula is a fibre trace over the two-dimensional qubit operator space; the cosmological source the Friedmann equations need is a symmetric rank-two tensor; and the framework's natural bilinear packaging of a rank-two tensor collapses to its trace. The first feature is why the FLRW metric can be written at all; the second is why the Friedmann equations cannot yet be sourced.

**The three-way classification.** Every item below is sorted into one of three kinds, following the companion article on the field equations.

| Kind | Meaning |
|---|---|
| Established | Recomputed in the series and inherited here |
| Obstacle with a known route | The object does not exist, but the computation that would produce it is identifiable |
| Obstacle with no route yet | No mechanism has been proposed; naming an object is not a route to it |

## The Three Constructions a Cosmology Needs

Cosmology is a specific application of gravity, and it is worth stating the application precisely so that the gaps can be located. The standard constructions are three, and each is a target here rather than a framework result.

The FLRW line element and its two functions. A homogeneous and null universe is described by the Friedmann–Lemaître–Robertson–Walker line element

$$
ds^2 = -d{r'_{t}}^2 + a(r'_t)^2\left[\frac{dr^2}{1-kr^2} + r^2\,d\Omega^2\right],
$$

with a function and a parameter: the **scale factor** $a(r'_t)$, which carries the expansion, and the **spatial-curvature parameter** $k \in \{-1,0,+1\}$, which selects the open, flat, or closed spatial geometry. This is standard cosmology, not framework content. It is the metric the framework's carrier would have to be able to write.

The Friedmann equations, and what closes them. Evaluating the Einstein equations on that metric gives

$$\boxed{\;H^2 \equiv \left(\frac{da/dt'}{a}\right)^2 = \frac{8\pi}{3}\rho - \frac{k}{a^2} + \frac{\Lambda}{3},
\qquad
\frac{d^2a/dt'{}^2}{a} = -\frac{4\pi}{3}\left(\rho + 3p\right) + \frac{\Lambda}{3}\;},$$

where $\rho$ and $p$ are the energy density and pressure of the cosmic source. These are the Einstein equations on a homogeneous and null ansatz; they inherit whatever status the Einstein equations have in the framework, no more and no less. Two of the three functions $a$, $\rho$, $p$ are fixed by them, and the system is **closed by an equation of state**, usually $p = w\rho$, together with the conservation law $\sum_{\imath}\nabla_{\imath} T_{\imath\jmath} = 0$. The source is the perfect-fluid stress–energy tensor

$$
T_{\imath\jmath} = \left(\rho + p\right)\frac{v_{\imath} v_{\jmath}}{c^2} + p\,g_{\imath\jmath},
$$

a **symmetric rank-two tensor** of ten independent components. The framework's relation to this object is the second theme of the article.

**The cosmological constant.** $\Lambda$ enters the Friedmann equations as a term. The point that matters for an article is its logical status: in the standard theory $\Lambda$ may be read as a **parameter** of the field equation, fixed by observation, or as a **constant of integration**, arising from the trace-free (unimodular) part of the equations with its value undetermined by the local dynamics. Neither interpretation makes it a prediction of a theory. The framework has neither interpretation available, and the article records that as a gap rather than as a result.

## What the Framework Already Reaches

### The FLRW metric is carried by a frame, and nothing selects it

The frame route of *Curved Spacetime and the Biquaternion Framework* carries an arbitrary Lorentzian metric: four fields $\tilde{E}_{\Phi,\imath} \in \mathbb{B}_{\Phi}$ with

$$
g_{\imath\jmath} = \langle\tilde{E}_{\Phi,\imath},\tilde{E}_{\Phi,\jmath}\rangle_{\natural},
$$

and any Lorentzian metric is representable locally, because a $g$-orthonormal frame can be mapped into $\mathbb{B}_{\Phi}$ by a pointwise linear isometry of quadratic spaces of the same inertia. An FLRW metric is a Lorentzian metric, so it is representable. The representation is explicit for the flat-slice case. With a lapse $N(r'_t)$ and scale $a(r'_t)$,

$$
\tilde{E}_{\Phi,0} = i\,N(r'_t)\,e_t, \qquad \tilde{E}_{\Phi,i} = a(r'_t)\,\sigma_i(r_x),
$$

where $\sigma_i$ spans $\mathrm{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$ with $\langle\sigma_i,\sigma_j\rangle_{\natural} = \gamma_{ij}$, one has $g_{\imath\jmath} = \mathrm{diag}(-N^2, a^2\gamma_{ij})$. For the flat spatial slice $\gamma_{ij} = \delta_{ij}$ and the choice $\tilde{E}_{\Phi,0} = ie_t$, $\tilde{E}_{\Phi,i} = a\,\vec e_i$, the Gram matrix is exactly

$$
\boxed{\;\langle\tilde{E}_{\Phi,\imath},\tilde{E}_{\Phi,\jmath}\rangle_{\natural} = \mathrm{diag}\left(-1, a^2, a^2, a^2\right)\;},
$$

recomputed here from the inherited bilinear form. This is the FLRW metric with $k=0$ and arbitrary scale factor, carried in the algebra's own operations.

Three qualifications belong to the statement, and they are the whole of its content.

- Carrying is not deriving. The scale factor $a(r'_t)$ is a function the frame is *given*; the algebra produces no value for it, no equation for it, and no reason to prefer the FLRW form over any other metric. Every Lorentzian metric is representable, so the construction excludes nothing and selects nothing.
- The scale factor is not computed. The verified identity $\langle\tilde{E}_{\Phi,\imath},\tilde{E}_{\Phi,\jmath}\rangle_{\natural} = \mathrm{diag}(-1,a^2,a^2,a^2)$ is a consistency check on the carrier. It is a statement about the algebra's bilinear form, not a cosmological prediction.
- The curved spatial slice is a separate step. For $k \neq 0$ the spatial metric $a^2\gamma_{ij}$ is not flat, and the frame $\sigma_i$ with $\langle\sigma_i,\sigma_j\rangle_{\natural} = \gamma_{ij}$ must be built pointwise by a linear isometry from the constant-curvature tangent space into $\mathrm{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$. This is a finite-dimensional linear-algebra construction at each point, and it is the first item of the next section.

### The Hubble rate is a dimensionful scale the frame carries

One dimensionful cosmological quantity is *not* of the kind the rest of this article has to declare absent, and the difference is worth isolating because a good deal rests on it. The scale factor $a(r'_t)$ is carried; $H = (da/dt')/a = c\,\partial_{t'}a/a$ is a function of the carried frame and its derivative in the direction of the time leg, so the algebra's own derivative $\tilde\nabla_\Phi$ acting on the carried frame produces it. Nothing in the algebra fixes its value, exactly as nothing fixes $a$; but $\Lambda$, $\rho$, $p$ and $T$ are quantities the framework cannot even write, and $H$ is not one of them.

The distinction is between a parameter the algebra does not contain and a function of a carried field. $\Lambda$ is the first: it has dimensions of inverse length squared, it does not scale with the metric, and there is no slot in which it could sit. $H$ is the second: it is what a carried metric's scale factor is doing, and "what the scale factor is doing" is available wherever the scale factor is. A carried $H$ is not a derived $H$ — no framework equation gives it a value, and the two overclaims named below both concern exactly this promotion. What it is, is the one cosmological scale the framework possesses rather than lacks, and that is the precondition for any statement of the form "the effective theory is organised at the scale $H$". The third reading of $\Lambda$ recorded below is such a statement, and it is the reason this subsection exists.

### Isotropy has a home in the algebra; homogeneity does not

The FLRW assumptions are imposed symmetries, and the two of them have different status in the framework.

**Isotropy is available.** The isotropy group about a point is $SO(3)$, and the algebra contains its double cover: the unit real quaternions in $\mathbb{B}_{H} \subset \mathbb{B}$. A unit real quaternion $\tilde U$ acts on $\mathbb{B}_{\Phi}$ by rotor conjugation $\tilde{Q} \mapsto \tilde U\tilde{Q}\tilde U^{*}$ and preserves $\langle\cdot,\cdot\rangle_{\natural}$. The isotropy hypothesis therefore has an exact algebraic form: it is the statement that the spatial frame $\tilde{E}_{\Phi,i}$ is equivariant under that action, so that the spatial metric it induces is the invariant $\gamma_{ij}$. This is a real, if modest, piece of framework content.

**Homogeneity is not available.** Homogeneity is a statement about the three-parameter translation group acting transitively on the spatial slices, and it is a statement about the manifold, not about the tangent space at a point. The algebra is pointwise — it has no notion of two distinct points, and separation enters only as a difference $\tilde{Q}_1 - \tilde{Q}_2$ — so it contains no translation group and, like $\mathrm{Diff}(M)$, no counterpart of homogeneity. The FLRW assumption therefore divides cleanly: isotropy can be expressed, homogeneity has no algebraic home. This asymmetry is a structural finding, not a technical gap.

### The framework's own local structure cannot write a scale factor

The framework's own proposal for locality is the local scale $c = 1/\sqrt{\epsilon\mu}$ of the imaginary time axis, not the frame. In its derivative-rule interpretation (Reading B of *Curved Spacetime and the Biquaternion Framework*) it produces

$$
g_{\imath\jmath} = \mathrm{diag}\left(-c(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)^2, 1, 1, 1\right),
$$

a class with one free function, no shift, and **flat spatial slices** $g_{ij} = \delta_{ij}$. Two consequences were recomputed here.

- A time-dependent local $c$ produces no expansion. For $c = c(r'_t)$, the metric $g = \mathrm{diag}(-c(r'_t)^2,1,1,1)$ is flat: the substitution $d\tau = c(r'_t)\,dr'_t$ turns it into $-d\tau^2 +dr_x^2+dr_y^2+dr_z^2$, and a direct computation for $c = 2 + \sin r'_t$ gives an identically vanishing Riemann tensor. A "local scale on the imaginary time axis" is a reparametrisation of time; it cannot produce a scale factor or a Hubble rate, because the spatial metric is untouched.
- A spatially varying local $c$ produces curvature, but not an FLRW metric. For $c = c(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ the class is genuinely curved — recomputed here on the independent case $c = 2 + \cos y$, where the Riemann tensor is nonzero, a statement independent of the Riemann sign convention, and the parent's closed forms read $\mathrm{Ric}_{00} = c\,\Delta_\Phi c$, $\mathrm{Ric}_{ij} = -\partial^2/\partial R_i\partial R_j c/c$, $R = -2\,\Delta_\Phi c/c$ in the corpus's curvature convention, the convention of *Curvature and Geodesics* and of the linearized-gravity and gravitational-wave articles — but the spatial slices remain flat, $g_{ij} = \delta_{ij}$, so no member is FLRW with a non-constant scale factor or non-zero spatial curvature. Within the class, Ricci-flatness forces $c$ to be affine in the spatial coordinates and the metric to be flat (the parent's result). The opposite Riemann inertia convention reverses every sign quoted here and nothing else; the convention is fixed once in the companion.

The conclusion is a negative but an exact one: the framework's own locality device cannot produce the FLRW line element. If a cosmological metric enters the framework, it enters by the frame route, which abandons the local complex structure as the carrier of curvature.

### The two-sector decomposition survives pointwise

The decomposition $\mathbb{B} = \mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi}$ is available at each point of a carried spacetime, and the frame route obstructs nothing: the frame and the connection take values in $\mathbb{B}_{\Phi}$, and an informational element can be attached pointwise beside them. What does not survive globalisation is the operation a cosmology needs — a trace with a measure. The scalar part is a fibre trace, the entropy and the partition function are invariants of the two-dimensional fibre, and no integral over the manifold is available. The decomposition is therefore a pointwise statement about a cosmological field, and the next subsection states the consequence in its sharpest form.

### The framework's thermodynamics is rank-two

*The Partition Function in Biquaternionic Form* reaches a definite and honest set of results, and its boundary is exactly where cosmology needs it to continue.

For a Hermitian Hamiltonian $\tilde H_{\Psi,\mathrm{ham}} = h_t\,e_t + i\vec h_\Psi \in \mathbb{B}_{\Psi}$, the thermal operator is a scalar Boltzmann weight times a boost biquaternion, and the Hermitian form gives, with the trace reading at normalisation last,

$$
Z = 2\,\mathrm{Sc}\left(\exp(-\beta H)\right) = 2\exp(-\beta h_t)\cosh\Theta,\qquad\Theta=\beta\lvert\vec h_\Psi\rvert\ \text{(the Gibbs family's thermal rapidity)},\qquad\text{with scalar-part reading } 2\,\mathrm{Sc}\left(\exp(-\beta H)\right)=Z,
$$

the ordinary partition function of a **two-level system** with energies $h_t \pm |\vec h_\Psi|$. That maximum is the entropy of a two-state system. It is not the entropy of a field, and it cannot become one: the number of states is the rank of the $2\times2$ fibre, which is two.

This is the **rank-two limitation** in its first sense. The framework's thermal invariants are invariants of a finite, two-dimensional operator algebra: a state, an observable, a partition function, an entropy, and a heat capacity, all of a single qubit. They are not the thermodynamic quantities cosmology uses.

- There is no field-theoretic partition function. A cosmology needs the thermodynamics of a continuum — a radiation bath with a density of states growing with energy, an entropy density proportional to $T^3$, an energy density proportional to $T^4$ — and a finite two-level system has none of these. The framework's entropy saturates where a field's diverges.
- There is no thermodynamic limit and no volume. The trace has no integral and no metric measure, so no density, no pressure, and no extensive quantity can be formed from it.
- There is no equation of state. The two-level state supplies no relation $p = w\rho$; indeed it supplies no $p$ and no $\rho$ as separate quantities, only the eigenvalue splitting.

What the partition-function article establishes is therefore a genuine and carefully bounded result: the framework's thermodynamics is the thermodynamics of a qubit, and it reaches none of the thermodynamic quantities a homogeneous cosmology requires. The cosmological thermodynamic quantities are not "not yet computed"; at present they have no carrier.

## Where Each Route Stops

Each route is stated with what is known, whether it is closed, and the computation that would close it if it is not.

### The spatial-curvature frame: established

*Established:* the frame carries the $k=0$ FLRW metric exactly, and the constant-curvature slice now has an explicit $\mathbb{B}_{\Phi}$-valued frame. With $\tilde E_{\Phi,0}=iN e_t$ and $\tilde E_{\Phi,i}=a\vec e_i$ the Gram matrix is $\mathrm{diag}(-N^{2},a^{2},a^{2},a^{2})$ for arbitrary lapse and scale factor; for $k=\pm1$ the spatial frame is the Cholesky factor $L$ of $a^{2}\bar\gamma$, since $a^{2}\bar\gamma$ is positive definite and $LL^{\mathsf T}=a^{2}\bar\gamma$ gives the required Gram matrix, with $L\mapsto OL$ for $O\in SO(3)$ the pointwise rotation freedom. The three-scalar curvature of $a^{2}\bar\gamma$ was verified as $6k/a^{2}$, and the comoving expansion as $3\dot a/a$. The construction is written out in [FLRW in the Frame Route](flrw-in-the-frame-route.html). The remark that a pointwise isometry between positive-definite quadratic spaces of the same dimension always exists is what made this close without arithmetic difficulty; what the closure does *not* supply is the gluing question, since the Cholesky factor is as smooth as $\bar\gamma$ and no obstruction appears, and it does not touch the dynamics.

### Obstacle with a known route: transcribing the Friedmann equations

*Known:* the Einstein equations are the framework's central open question, treated in the companion article; the Friedmann equations are that question on a homogeneous and null ansatz, and the algebraic steps from the ansatz to the equations are standard. *Open:* whether the framework reproduces them, which it cannot do more strongly than it reproduces the Einstein equations themselves. *Would settle it:* the object is the same action of the field-equations article, restricted to the FLRW ansatz; the computation is to evaluate its variation on that ansatz and check the two equations, including the conservation law $\sum_{\imath}\nabla_{\imath} T_{\imath\jmath} = 0$ that closes them. Until that action exists, the Friedmann equations in this framework can only be *transcribed* — written in the framework's notation on a carried FLRW metric — and a transcription is not a derivation. Stating them as derived would be exactly the promotion the field-equations article exists to prevent.

This obstacle inherits a hard ceiling: because the framework has not derived the Einstein equations, it has not derived the Friedmann equations, and no cosmological result can be reported as a framework result while that remains so. The article's contribution is to say where the cosmological case sits in that structure, not to break the ceiling.

### Obstacle with no route yet: the cosmological source in rank-two form

This is the obstacle specific to cosmology, and it is where the framework's invariant structure bites.

The Friedmann equations require the **perfect-fluid stress–energy tensor**, a symmetric rank-two tensor with two independent thermal functions $\rho$ and $p$ and a four-velocity. The framework's objects are different in kind. The algebra has no faithful rank-two object, and the reason is a count: $\mathrm{Sym}^{2}$ of the four-dimensional material space has ten real components against the algebra's eight, so no injective linear map from a rank-two tensor into a single biquaternion exists, whatever formula is chosen. The bilinear sum

$$
\boxed{\;\sum_{\imath\jmath} T_{\imath\jmath}\,\varepsilon_{\imath}\bar{\varepsilon}_{\jmath} = \left(\sum_{\imath}T_{\imath\imath}\right) e_t\;}
$$

collapses the whole tensor to its trace, and that collapse is the framework's most important structural limitation for cosmology: for a traceless symmetric object the packaging vanishes identically. The consequences for the cosmological source are immediate and sharp.

- A perfect fluid collapses to its trace. In the fluid rest frame, $T_{\imath\jmath} = \mathrm{diag}(\rho, p, p, p)$, so the packaging gives $(-\rho + 3p)\,e_t$. The separate functions $\rho$ and $p$ — which the Friedmann equations need as independent inputs — are replaced by the single combination $-\rho + 3p$, and the fluid's four-velocity and any anisotropic stress are discarded.
- A radiation source vanishes. For radiation, $p = \rho/3$, and $-\rho + 3p = 0$. The framework's natural packaging of a radiation-dominated cosmological source is zero, by the same collapse that annihilates the transverse-traceless amplitudes and the traceless quadrupole moment in the field-equations article. A radiation era is exactly what a hot early universe is made of.

*Open:* a carrier for the symmetric rank-two content that does not collapse to the trace, **or** a dynamics that produces one — the two halves are not the same question, and the first half is closed. A frame carries any nondegenerate symmetric $T$ as its Gram matrix, and for a perfect fluid the frame is explicit: one informational leg and three material ones give $\mathrm{diag}(\rho,p,p,p)$ exactly, with $\rho$ and $p$ as independent squared leg norms. *The Action Problem* writes that construction and its boost. So what is missing is not a place to put the two functions but a matter action that fixes the frame, which is why this row stays open while its first clause is settled — the same missing object the field-equations article names for the quadrupole moment and the transverse-traceless amplitudes. *Would settle it:* a matter action whose variation produces the source frame, or, if the stronger demand is kept, an equivariant bilinear map from the fields the framework can carry into the representation $(1,1)\oplus(0,0)$ of the Lorentz group, with the trace part and the traceless part carried separately; the computation is to construct it and check that (i) it is equivariant under the local rotor action, (ii) its trace reduces to the packaging above, and (iii) its traceless part reproduces a supplied $\rho$ and $p$ rather than annihilating them. A no-go — a proof that no such map exists within the algebra's operations — would be an equally complete result, and would mean that a homogeneous cosmology cannot be sourced from within $\mathbb{B}$ at all.

**A sharpened test on any candidate carrier.** The Wilsonian literature supplies the form a cosmological source takes once the potential is coarse-grained on the background itself, and it converts the demand above from a description into an equation. With the cutoff at the Hubble rate the effective potential becomes $U(\xi,H)$, the running is the dimensionless $X \equiv H^{-1}\partial U/\partial H$, and a scalar plus its running on an FLRW background has

$$
\rho = \tfrac12(\dot\xi)^2 + U - H^{2}X,\qquad
p = \tfrac12(\dot\xi)^2 - U + H^{2}X + \tfrac13\frac{d}{dt}\left(HX\right),
$$

with the potential related to the expansion rate at a constant-$H$ point by $X_\star = -\frac{H_\star^{2}}{32\pi^{2}}\frac{1}{2\pi}$ and $U_0 = 3M_p^{2}H_\star^{2} - \frac{H_\star^{4}}{32\pi^{2}}\frac{1}{2\pi}$ (arXiv:2608.23676). Two things follow, and both are tests rather than results. First, a candidate carrier must produce a term of the form $H^{2}X$ — proportional to the derivative of the potential with respect to the cutoff — and a carrier that cannot is not a Wilsonian source, whatever else it reproduces. Second, the radiation objection is sharpened rather than softened: from the two displays, $-\rho + 3p = (\dot\xi)^2 - 4U + 4H^{2}X + \frac{d}{dt}(HX)$, which vanishes only if the kinetic term, the potential and its running conspire, whereas the framework's packaging returns zero for *every* traceless source and therefore for radiation without any conspiracy at all. A candidate that annihilates radiation fails this test by exactly the collapse it already fails on the trace, and no choice of frame repairs it.

### Obstacle with no route yet: the thermodynamic quantities cosmology needs

*Known:* the framework's thermodynamics is the qubit thermodynamics of *The Partition Function in Biquaternionic Form* — a two-level partition function, an entropy bounded by $\ln 2$, a Bloch-ball state, and a temperature that measures imaginary-time displacement. *Open:* every quantity a homogeneous cosmology uses: an energy density and a pressure as functions of temperature, a density of states, an entropy density, and the equation of state $p = w\rho$ that closes the Friedmann system. *Would settle it:* the object is a thermodynamic limit — a trace over a growing algebra, or an $\mathbb{B}_{\Psi}$-valued field with an action and a measure — that turns the rank-two invariants into continuum densities; the computation is to construct that limit and verify that the resulting energy density and entropy are extensive and that a $p(\rho)$ relation follows. The obstacle is the same structural one the field-equations article records for the state pairing on a curved background: the pairing has no measure, and no measure means no density. Until it is built, the equation of state is an input the framework cannot supply, and the Friedmann system cannot be closed from within it.

The rank-two limitation is worth stating in its full generality, because it is the article's main new observation. The pairing formula is a trace over the **two-dimensional fibre** $\mathbb{C}^2$. Every scalar invariant the framework produces — the Born expectation value, the partition function, the entropy, the heat capacity, and the collapse of a rank-two tensor — is built from that trace. A continuum cosmology needs an integral over a three-dimensional spatial slice, and a two-dimensional fibre trace cannot become a three-dimensional integral by any operation inside the algebra. The framework's invariants are therefore index-like (a state count) where cosmology's are density-like (a count per unit volume), and the mismatch is not one of effort.

## The Cosmological Constant: A Term With No Reading Here

Standard cosmology treats $\Lambda$ in two ways, and the distinction matters because an article that blurred them would be making a claim the evidence does not support.

- As a parameter. $\Lambda$ is a term in the field equation, $G_{\imath\jmath} + \Lambda g_{\imath\jmath} = 8\pi\,T_{\imath\jmath}$, with a value fixed by observation. In this interpretation it is an input, not a prediction.
- As a constant of integration. In the trace-free (unimodular) formulation, the trace-free part of the field equations does not involve $\Lambda$ at all; $\Lambda$ is an integration constant of the remaining trace equation, and its value is not determined by the local dynamics. In this interpretation $g_{\imath\jmath}$ and $\Lambda$ are unchanged by a shift of the source's trace, which is the standard route by which the "cosmological-constant problem" is reformulated as a problem of initial data rather than of vacuum energy.

The framework has **neither interpretation available**, and this is a statement about what is built, not a judgement about which interpretation is right.

- There is no field equation, so there is no term in which a parameter $\Lambda$ could sit; and there is no trace-free structure to take, because the framework has no diffeomorphism-invariant action and no representation of $\mathrm{Diff}(M)$.
- There is no framework quantity with the dimensions and transformation properties of $\Lambda$. The black-hole thermodynamics article records the relevant structural fact: $\Lambda$ has dimensions of inverse length squared and does not scale with the metric, so it breaks the scaling homogeneity that produces the Smarr relation, and it must be promoted to an independent thermodynamic variable with a conjugate volume. The same observation applies here in a milder form: $\Lambda$ is a dimensionful parameter the algebra does not contain.
- There is no route from the two-sector structure to a value of $\Lambda$. Even in the most favourable case the framework could supply a term of the right form; it has no mechanism that would fix its magnitude, and no mechanism that would make it a prediction rather than an input.

*Would settle it:* the object is an action with a $\Lambda$-term generated by the algebra's own operations — equivalently, a demonstration that a shift of the source's trace is a symmetry of that action, which would make $\Lambda$ an integration constant in the framework's own terms; or, on the other side, a derivation of the parameter from a framework quantity. The computation is to construct the action and check the trace-shift invariance, and then to check that the resulting $\Lambda$ either vanishes by the algebra's structure, is fixed by it, or remains free. A result that leaves it free is not a failure — it would place the framework with the standard interpretation in which $\Lambda$ is an input — but it must be reported as such and not as a prediction. A framework that says nothing about the value of $\Lambda$ has not explained dark energy.

### A third reading, and why it is the one worth recording

Neither bullet above covers a third status that $\Lambda$ has acquired in Wilsonian treatments of scalar cosmology, and it belongs here because its *shape* is known even where its value is not. The idea is that the effective potential is coarse-grained on the cosmological background itself — wavelengths shorter than the Hubble radius integrated out — so that the potential is a function of the field and of the expansion rate, $U(\xi,H)$. The coarse-graining correction then enters the energy density not as a constant but as a derivative with respect to the cutoff. With the dimensionless running $X \equiv H^{-1}\partial U/\partial H$,

$$
\rho = \tfrac12(\dot\xi)^2 + U - H^{2}X,\qquad
p = \tfrac12(\dot\xi)^2 - U + H^{2}X + \tfrac13\frac{d}{dt}\left(HX\right),
$$

and on a constant-$H$ background the running is not free: $\dot H = 0$ fixes $X_\star = -\frac{H_\star^{2}}{32\pi^{2}}\frac{1}{2\pi}$, whence $U_0 = 3M_p^{2}H_\star^{2} - \frac{H_\star^{4}}{32\pi^{2}}\frac{1}{2\pi}$ (arXiv:2608.23676). The constant term that a parameter $\Lambda$ would supply is not a constant here: the density carries the extra $-H^{2}X$, so the vacuum energy becomes a function of the expansion rate, and the de Sitter condition converts that dependence into the relation above between $U_0$ and $H_\star$. The term is proportional to $\frac{1}{2\pi}$ — it is the derivative of the coarse-grained potential with respect to its own cutoff, not a counterterm and not a constant subtracted by hand — and that is what makes it a candidate answer to the vacuum-energy question rather than a restatement of it.

Three things are true of this reading, and the third is why it belongs in this article.

- **It is not a prediction of a number.** $U_0$ remains an input; what the flow fixes is the relation between $U_0$ and $H_\star$, not the value of either. A framework that produced this relation would still not have explained the magnitude of dark energy, and reporting it as though it had would be the promotion the field-equations article exists to prevent.
- **It is not the integration-constant reading either.** Here $\Lambda$ is neither a parameter of a field equation nor an undetermined constant of integration; it is the coefficient of a running that the constancy of $H$ pins. Whether standard cosmology already has a name for a quantity with this status is not settled by anything this article has read, and the third reading is recorded as one the corpus does not possess rather than as one the corpus has failed to notice in others.
- **It supplies a shape, and a shape is a test.** The framework cannot reach the reading — it has no $U(\xi,H)$ to differentiate, for the reason the rank-two section gives — but the *form* is now known, and any candidate carrier of a cosmological source built inside $\mathbb{B}$ can be asked whether it produces a term of the form $H^{2}X$. That is a sharper question than "does it look like a fluid", it is answerable before the carrier exists, and it is written out in that section as the sharpened test.

What the third reading changes is the target, not the budget. The framework has neither standard reading and not this one; what it now has is a statement of what a cosmologically adequate source must reduce to, which is more than the article could say before.

## The Two-Sector Structure at Cosmological Scale: One Speculation, Labelled

The two-sector decomposition $\mathbb{B} = \mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ invites a cosmological interpretation: the material sector $\mathbb{B}_{\Phi}$ carries the geometry and the sources, the informational sector $\mathbb{B}_{\Psi}$ carries operators and states, and at cosmological scale one might imagine the two exchanged — the geometry of $\mathbb{B}_{\Phi}$ sourced by the information content of $\mathbb{B}_{\Psi}$, or the expansion driven by the growth of some $\mathbb{B}_{\Psi}$-valued quantity. The framework's own articles invite this by naming a coupling between the sectors as the place where new physics could reside.

It is important to state what this is: **a speculation with no derivation.** It is labelled here as speculation and not advanced as a result. Three things are true of it, and they are worth writing down precisely.

1. The framework supplies no coupling. *States, Observables and the Born Weight* and *Introduction to the Biquaternion Universe* both state that beyond the Lorentz coupling by rotor conjugation there is no specified coupling between the sectors, and no equation of motion for $\mathbb{B}_{\Psi}$-valued fields. *Curved Spacetime and the Biquaternion Framework* adds that on a curved background even the pointwise trace has no integral analogue. A coupling that sources geometry would have to be an equation of motion for fields in both sectors; none exists.
2. The only coupling that exists is kinematic and does no cosmological work. The rotor conjugation $\tilde{Q} \mapsto \tilde{U}\tilde{Q}\tilde{U}^{*}$ is a Lorentz transformation of the material sector by a unit-norm biquaternion; it preserves the metric and moves no energy, so it cannot source an expansion. Using it as a "coupling" would be a category error: it is a symmetry, not a source.
3. A one-sector-sources-the-other mechanism would be visible if it existed. Any genuine coupling would contribute to an effective $T_{\imath\jmath}$ and hence to the Friedmann equations. Its absence is the absence of that contribution.

What would settle the speculation. Not a reinterpretation of existing structure, but a construction. The object is an action coupling an $\mathbb{B}_{\Phi}$-valued field to an $\mathbb{B}_{\Psi}$-valued field through an algebra-built term — a term that is not the Lorentz action and does not reduce to it — together with the computation of the stress–energy tensor it produces when varied with respect to the frame. The check is whether that $T_{\imath\jmath}$ is (i) non-zero, (ii) of perfect-fluid form on the cosmological ansatz, and (iii) such that the induced Friedmann equations differ from the standard ones. If the induced source is proportional to the trace of an already-present fluid, the speculation adds nothing; if it is independent, it is a genuine cosmological prediction and should be computed and confronted with observation. A no-go — a proof that no such coupling term can be built, or that any such term is a total derivative — would settle it in the negative and would be as valuable as a construction. Note that the obstacle of the rank-two source stands in the way of this speculation as it stands in the way of everything else: any energy–momentum produced would still have to be carried in a form the algebra can hold.

## Two Overclaims That Would Not Help

Two tempting statements would be failures of this article if it made them, and they are named so that they are not made.

- "The extra sector is dark energy" (or dark matter). This is the framework's most tempting cosmological overclaim, and it has no derivation of any kind behind it. There is no coupling, no source term, no equation of state, and no value; there is not even a constructed stress–energy tensor for an $\mathbb{B}_{\Psi}$-valued field. The framework's own articles state that the informational sector has no dynamics beyond the operator algebra and no specified coupling. Asserting an identification with dark energy or dark matter without a derivation would be precisely the "fabricated premise" the QCD article warns against, in its cosmological form. What is true, and all that is true, is that the framework has a second sector whose cosmological role is unspecified.
- "The framework predicts a scale factor or a Hubble rate." It does not. The carrier writes $\mathrm{diag}(-1,a^2,a^2,a^2)$ for an arbitrary supplied $a(r'_t)$; that is an identity about the bilinear form, not a prediction. No equation for $a(r'_t)$ exists, and no framework quantity fixes $H$ or any of its observable consequences. The one handle an additional theory attaches to a rate sits in this row: [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html) writes $w_{\mathrm{eff}}=-\Gamma/(3H)$ for its creation rate, and states that the $\Lambda$CDM bound $|1+w|<0.02$, which is $|\Gamma/H-3|<0.06$, constrains an input parameter and is not a test. Everything the article writes about $a$, $k$, $H$, $\rho$, $p$, and $\Lambda$ is standard cosmology used as a target, marked as such. That the Hubble rate is a function of a carried field rather than a parameter the algebra lacks changes what the framework can *write*, not what it can *predict*: a carried quantity with no equation is a target like any other.

The field-equations article's no-upgrade rule applies here in the cosmological form: a carried metric must not be read as a derived solution, and a transcribed Friedmann equation must not be read as a framework result.

## Progress Short of the Derivation

The obstacles are not equally hard, and some can be worked without the action. The order below is this article's judgement of what is reachable, with the first item established and the rest stated at the precision at which they stand.

1. The constant-curvature frame. Done. The frame for $k=\pm1$ is the Cholesky factor of $a^{2}\bar\gamma$, with the Gram matrix checked and the three-scalar curvature verified as $6k/a^{2}$. See [FLRW in the Frame Route](flrw-in-the-frame-route.html). It extends the carried FLRW metric from flat to curved spatial slices and, as expected, touches no dynamics.
2. The rank-two carrier. The equivariant bilinear map into $(1,1)\oplus(0,0)$ that does not collapse to the trace. Like the field-equations article's rank-two carrier, this is independent of the action, and it is the precondition for sourcing the Friedmann equations at all — including for any radiation era, whose packaging currently vanishes. It is the natural place to search for a no-go, since the collapse to the trace is a strong constraint.
3. The continuum limit of the thermodynamic quantities. A trace with a measure, or an $\mathbb{B}_{\Psi}$-valued field with an action, producing energy and entropy densities and a $p(\rho)$ relation. This is the item that would let the Friedmann system be closed from within the framework rather than supplied from outside, and it is the same missing measure the curved-spacetime article records.
4. The status of $\Lambda$. With an action available, check whether an algebra-built term of the required form exists; if it does, determine whether it is forced, free, or forbidden. This item cannot precede the action, but it does not require the full non-linear identity: a $\Lambda$-term in a linearised action would already fix whether $\Lambda$ has an interpretation here. The third reading recorded above sharpens the target without shortening the route: on the FLRW ansatz the source must reduce to $\tfrac12(\dot\xi)^2 + U - H^{2}X$ with the running pinned at a constant-$H$ point, so a candidate carrier can be checked against a formula before any action exists.
5. The two-sector coupling. Only after items 2 and 4, since a coupling's contribution to geometry would have to be carried and would have to be distinguished from a cosmological-constant term. The speculation of the previous section is settled here or nowhere.
6. The Friedmann equations from the action. The cosmological reduction of the field-equations article's central question. It is last because it is not independent: if the Einstein equations are not derived, the Friedmann equations are not derived either.

Two disciplines apply to every item. First, each candidate result must be recomputed on a case chosen independently of the one that suggested it — a second spatial-curvature sign, a second equation of state, a second frame — because a carrier that works for $k=0$ or for dust has not been shown to work in general. Second, a carried or transcribed cosmological statement must not be reported as a framework result. That distinction is the standing content of this article, and the easiest way to lose it is to write one sentence too many.

## Summary

This article records what the biquaternion framework carries of cosmology, what it does not, and the exact reason for each boundary.

**What is established.** The frame route carries the FLRW metric exactly: with $\tilde{E}_{\Phi,0} = ie_t$ and $\tilde{E}_{\Phi,i} = a\,\vec e_i$ the Gram matrix is $\mathrm{diag}(-1,a^2,a^2,a^2)$ for an arbitrary supplied scale factor, recomputed here from the inherited bilinear form. Isotropy has an exact algebraic home, as the invariance of the spatial metric under the unit real quaternions in $\mathbb{B}_{H}$. The two-sector decomposition survives pointwise on any background. The framework's thermodynamics is the qubit thermodynamics of *The Partition Function in Biquaternionic Form*: $Z = 2\exp(-\beta h_t)\cosh(\beta|\vec h_\Psi|)$, an entropy bounded by $\ln 2$, and a temperature that measures imaginary-time displacement.

What is only carried, and is not a derived cosmology. The scale factor, the spatial-curvature parameter, the Friedmann equations, the perfect-fluid source, and the cosmological constant are all **standard cosmology used as targets**. No scale factor, no Hubble rate, and no equation of state is derived here or in the framework. The Hubble rate sits slightly apart from that list and the difference is worth keeping: it is not a quantity the algebra lacks, it is a function of a carried field, and what is missing is any equation that gives it a value. A carried $H$ is not a derived $H$. The framework's own locality device is not the route: a time-dependent local $c$ gives a flat metric and cannot produce an expansion, and a spatially varying local $c$ gives curvature but only on flat spatial slices.

The obstacles, and the computation that would close each.

| Obstacle | Status | What would settle it |
|---|---|---|
| Constant-curvature spatial frame ($k=\pm1$) | Closed | The spatial frame is the Cholesky factor of $a^{2}\bar\gamma$; Gram matrix and $6k/a^{2}$ verified, see [FLRW in the Frame Route](flrw-in-the-frame-route.html) |
| Friedmann equations | Known route, blocked on the Einstein equations | The field-equations article's action, restricted to the FLRW ansatz |
| Cosmological source in rank-two form | No route yet | An equivariant bilinear into $(1,1)\oplus(0,0)$ that does not collapse to the trace; the present packaging sends a perfect fluid to $(-\rho+3p)e_t$ and a radiation source to zero |
| Thermodynamic quantities (densities, equation of state) | No route yet | A trace with a measure, or an $\mathbb{B}_{\Psi}$-valued field with an action, giving extensive densities and a $p(\rho)$ relation; the present invariants are rank-two and bounded by $\ln 2$ |
| Cosmological constant | No route yet | An algebra-built $\Lambda$-term, with its trace-shift status fixed; the framework offers none of the three readings — the parameter, the integration constant, or the coefficient of a running |
| Wilsonian running of the vacuum energy | No route yet; the target's shape is known | A source whose density reduces to $\tfrac12(\dot\xi)^2 + U - H^{2}X$ on the FLRW ansatz, with $X \equiv H^{-1}\partial U/\partial H$; the present packaging produces no $H^{2}X$ term and therefore no running at all |
| de Sitter stability of a carried background | No route yet; needs a carried $H$ and a $U(\xi,H)$ | A saddle of a two-dimensional flow, linearised about its fixed point — a Jacobian and its eigenvalues, which needs no Euclidean measure, unlike the tunnelling route the stability article imports |
| Two-sector cosmological coupling | No route yet, and a speculation | An algebra-built coupling term whose induced $T_{\imath\jmath}$ is independent of any existing fluid; or a no-go |

The article's central finding is that the framework's cosmological difficulty is not merely the missing dynamics. It is also a mismatch of invariant structure: the framework's scalars are traces over a two-dimensional fibre, while cosmology's are densities and integrals over a three-manifold; and its natural packaging of a rank-two source collapses to the trace, so the two functions $\rho$ and $p$ that close the Friedmann equations are not carried, and a radiation fluid is annihilated entirely. The framework's own thermodynamics reaches the quantities a homogeneous cosmology does not use, and stops at $\ln 2$, which is the entropy of a two-state system.

The speculations are labelled as such. One sector sourcing the other at cosmological scale has no derivation and no coupling; dark energy and dark matter are **not** explained by the extra sector; and no scale factor or Hubble rate is predicted. Stating any of these without a derivation would be the article's failure, and the article's value lies in leaving them visible as gaps rather than closing them with prose.

## Summary of Notation

| Symbol | Meaning | Introduced or inherited |
|---|---|---|
| $\mathbb{B}$ | $\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, the biquaternion algebra | inherited |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | quaternion basis, $\vec e_{\imath}^2 = -e_t$ | inherited |
| $i$ | scalar imaginary, commuting with every $\vec e_{\imath}$ | inherited |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | informational and material sectors, $\mathbb{B} = \mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ | inherited |
| $\mathbb{B}_{C}$, $\mathbb{B}_{H}$ | centre $\mathrm{span}_{\mathbb{R}}\{e_t, ie_t\}$; real-quaternion subspace | inherited |
| $\varepsilon_{\imath}$ | material basis $\varepsilon_0 = ie_t$, $\varepsilon_{\imath} = \vec e_{\imath}$ | inherited |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$, $\langle\varepsilon_{\imath},\varepsilon_{\jmath}\rangle_{\natural} = -\varepsilon_{\imath}\delta_{\imath\jmath}$, the material tuple $(-1,+1,+1,+1)$ | inherited |
| $\tilde\nabla_\Phi$, $(\tilde\nabla_\Phi)^{\natural}$, $\Box_\Phi$ | biquaternionic gradient, its conjugate, and $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ | inherited |
| $\tilde{E}_{\Phi,\imath} \in \mathbb{B}_{\Phi}$, $g_{\imath\jmath} = \langle\tilde{E}_{\Phi,\imath},\tilde{E}_{\Phi,\jmath}\rangle_{\natural}$ | frame field and the metric it carries | inherited |
| $a(r'_t)$, $k$ | scale factor and spatial-curvature parameter — standard cosmology, carried not derived | standard notation |
| $H = \left(da/dt'\right)/a = c\left(da/dr'_t\right)/a$, $\rho$, $p$, $w$, $\Lambda$ | Hubble rate, density, pressure, equation-of-state parameter, cosmological constant — standard cosmology, no framework interpretation | standard notation |
| $U(\xi,H)$, $X \equiv H^{-1}\partial U/\partial H$ | Wilsonian effective potential coarse-grained at the Hubble scale, and its dimensionless running — the third reading of $\Lambda$; neither has a carrier here | arXiv:2608.23676 |
| $\sum_{\imath\jmath}T_{\imath\jmath}\varepsilon_{\imath}\bar{\varepsilon}_{\jmath}=(\sum_{\imath}T_{\imath\imath})e_t$ | the bilinear collapses a rank-two tensor to its trace | recomputed here from an inherited identity |
| $Z = 2\exp(-\beta h_t)\cosh(\beta\lvert\vec h_\Psi\rvert)$ | qubit partition function; entropy bounded by $\ln 2$ | inherited from the partition-function article |
| $c = 1/\sqrt{\epsilon\mu}$ | local scale of the imaginary time axis, Reading B of the local-scale route | inherited |

## Further Reading

- [Introduction to the Biquaternion Universe](introduction-to-the-biquaternion-universe.html) — the algebra, the two sectors, the local complex structure, and the sector-coupling open question this article inherits.
- [Four-Vectors and the Interval](four-vectors-and-the-interval.html) — the material sector, the four-vectors, the bilinear form, and the interval.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) — the informational sector, the pairing formula, the no-dynamics and no-coupling statements, and the entropy open question.
- [Curved Spacetime and the Biquaternion Framework](curved-spacetime-and-the-biquaternion-framework.html) — the frame route, the local-scale route and its metric class, the two-sided covariant derivative, and the state pairing's missing measure; the parent of this article.
- [The Einstein Field Equations in the Biquaternion Framework: The Linearised Dictionary and the Non-Linear Gap](the-einstein-field-equations-in-the-biquaternion-framework-the-linearised-dictionary-and-the-non-linear-gap.html) — the dynamics, the central non-linear question, and the settling object; the Friedmann equations belong to this article's central item and are not duplicated here.
- [The Partition Function in Biquaternionic Form](the-partition-function-in-biquaternionic-form.html) — the framework's thermodynamics, the qubit partition function, and the boundary this article finds the cosmological case against.
- [Quantum Thermodynamics in Biquaternionic Form](quantum-thermodynamics-in-biquaternionic-form.html) and [The KMS Condition and the Biquaternion Framework](the-kms-condition-and-the-biquaternion-framework.html) — the thermal functionals and the imaginary-time structure behind the rank-two limitation.
- [The Landau Pole, Triviality and Vacuum Stability](the-landau-pole-triviality-and-vacuum-stability.html) — the imported tunnelling lifetime, and the second kind of vacuum-stability statement, a saddle of a flow, that would need no Euclidean measure.
- [Black Hole Thermodynamics in Biquaternionic Form](black-hole-thermodynamics-in-biquaternionic-form.html) — the horizon and extended ($\Lambda$/$P$–$V$) thermodynamics, the scaling argument, and the $\Lambda$ correction to the Smarr relation.
- [Interpretation of the Wick Rotation in the Biquaternion Universe](interpretation-of-the-wick-rotation-in-the-biquaternion-universe.html) — the change of real slice between $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{H}$ that underlies the imaginary-time interpretation.
- [The Local Complex Structure and the Speed of Light](the-local-complex-structure-and-the-speed-of-light.html) and [Electromagnetism in Media: The Local Complex Structure at Work](electromagnetism-in-media-the-local-complex-structure-at-work.html) — the local $c$ whose cosmological interpretations are examined here.
- [Exercise: The Electromagnetic Energy–Momentum Tensor](exercise-the-electromagnetic-energy-momentum-tensor.html) and [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html) — the framework's rank-two constructions, relevant to the source-carrier item.
- [Noether's Theorem in Biquaternionic Form](noethers-theorem-in-biquaternionic-form.html) — the conservation-law machinery any cosmological source would need.
- [The Lorentz Group in Biquaternionic Form: Structure and Representations](the-lorentz-group-in-biquaternionic-form-structure-and-representations.html) — the $(1,1)\oplus(0,0)$ and $(\tfrac12,\tfrac12)$ bookkeeping behind the rank-two limitation.
- [The Conformal Group in Biquaternionic Form](the-conformal-group-in-biquaternionic-form.html) — the conformal structures relevant to a radiation-dominated universe.
- [The Empirical Status of the Biquaternion Framework](what-would-count-as-a-test-the-four-conditions-and-the-barrier-of-empirical-equivalence.html) — the standing empirical-equivalence result, under which any biquaternionic cosmology would labour.
- [Quantum Chromodynamics as the Residual of $\mathrm{SU}(4)$: The $\mathrm{SU}(3)$ Wall, Restated](quantum-chromodynamics-as-the-residual-of-su4.html) — the companion article whose three-way classification and fabricated-premise discipline this article follows.
- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for the additional theory whose only handle on a rate is this article's $H$, and the bound that constrains an input.
