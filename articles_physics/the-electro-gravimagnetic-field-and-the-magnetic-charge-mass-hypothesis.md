# __The Electro-Gravimagnetic Field and the Magnetic-Charge–Mass Hypothesis__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/the-electro-gravimagnetic-field-and-the-magnetic-charge-mass-hypothesis_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternionic formulation of Maxwell's equations is usually presented as a rewriting: one equation, one field strength, no new physics. The companion article *Maxwell's Equations in the Biquaternionic Formulation* takes that view, and its section on the three-vector form is explicit that the complex three-vector $-i\tilde F$ is the Hodge-dual field strength and not an independent object. The corpus likewise treats magnetic charge as the source half of the dual, and stops at the algebra.

A different interpretation is possible. If magnetic charge is not merely admitted but **identified with gravitational mass**, then the complex magnetic field acquires a gravitational half: its potential part is a gravitational field and its solenoidal part is the magnetic field. The combined complex field then couples to both electric and gravitational charge, and the algebra of the dual field becomes a candidate language for a unified electro-gravimagnetic dynamics, with laws modelled on Newton's.

This article records that programme, due to L. A. Alexeyeva, in the form the corpus can state and bound. It is a record of an **external programme**, not a development of the framework: the identification of magnetic charge with gravitational mass is a hypothesis of its author, not a consequence of the algebra, and the framework's own epistemic standard — that elegance and covariance are not evidence — applies to it in full. The programme was also **revised by its author**: the 2009 paper found that the charge–current conservation law fails to be Lorentz invariant when fields interact, and repaired it with a scalar resistance field and a modified, open, Maxwell system. The 2007 forms are given below, and the revision is developed in its own section.

Two sources are recorded. The 2007 preprint is Russian and its text layer is degraded; the 2009 sequel exists in a clean English version (arXiv:1104.1483v1) and it is the source of the revision, of the stress pseudotensor and of the Cauchy theory recorded here. Wherever the two disagree, the disagreement is a sign or a normalisation and it is stated rather than smoothed over: the power–force biquaternion $\tilde Q_{\mathrm{pwf}} = M - i\vec F$ is defined the same way in both, but the source biquaternion is $\tilde J_{\Phi,\mathrm{eg}} = i\rho + \vec J$ in 2007 and $\tilde J_{\Phi,\mathrm{eg}} = -i\rho - \vec J$ in 2009, while the source's Maxwell equation is the same in both. Coefficients are quoted only where they close: the force split is carried in the companion article on the density force, where the one coefficient that does not close is flagged, and the stress pseudotensor below is carried as a structure without its coefficients.

## The Field Strength and Its Content

Write the field as one complex three-vector, with the medium's constants explicit,

$$
\tilde F = i\,\vec E - c\,\vec B,
\qquad
c = \frac{1}{\sqrt{\epsilon\mu}},
\qquad
\tau = r'_{t} .
$$

The programme writes the same field as the dual $-i\tilde F = \vec E + ic\,\vec B$; the two differ by the central factor $-i$, and no separate symbol is used for the dual.

**The programme's own normalisation, and why it is not kept here.** The source absorbs the square root of the permittivity into the field, as a constant of the medium, so that the modulus squared of its field is directly the energy density. That choice costs a half power of a base unit in every display: the source's electric term has the dimension of a square root of an energy density, and no measurement returns such a number. The corpus's field strength, $i\vec E - c\vec B$, is the source's divided by that constant in a homogeneous medium, and every formula below is reported in it. Where the source's formula is quadratic in the field the constant appears as the permittivity or its reciprocal and is displayed; where it is linear in the charge or current it enters as one common factor on both sides of an equation and cancels, which is why the charge, the current, the stress pseudotensor and the momentum densities below carry no medium factor at all.

The symmetrized Maxwell system for this object is one complex equation and one complex scalar equation,

$$
\boxed{\;\partial/\partial \tau \tilde F + i\,\mathrm{rot}\,\tilde F + i\,\vec J = 0,
\qquad
\rho = -i\,\mathrm{div}\,\tilde F = \frac{\rho_E}{\epsilon} - i\,c\,\rho_H,
\qquad
\vec J = Z\,\vec j_E - i\,\vec j_H,
\qquad Z = \sqrt{\frac{\mu}{\epsilon}} = \frac{1}{c\epsilon}\;}
$$

Here $\rho_E = \epsilon\,\mathrm{div}\,\vec E$ and $\rho_H = -\mu\,\mathrm{div}\,\vec H$ are the electric and magnetic charge densities, and $\vec j_E$, $\vec j_H$ the corresponding currents. This is the corpus's Maxwell content in the source's sign convention: the corpus writes $\tilde\nabla_\Phi\tilde F = -Z\,\tilde J_{\Phi}$ with $Z=\sqrt{\mu/\epsilon}$ the impedance of the medium, and the present equation is that same pair, with the combined charge and current in place of the corpus's four-current and the source's overall sign. Each term of $\rho$ carries the dimension of $\tilde F$ over a length and each term of $\vec J$ the same, with no half power anywhere: $c\rho_H$ and $\rho_E/\epsilon$ agree, and $Z\vec j_E$ and $\vec j_H$ agree. The two conventions must not be mixed.

The energy density and the energy flux are read off $\tilde F$ directly,

$$
W = \tfrac{\epsilon}{2}\,\|\tilde F\|^2 = \tfrac{1}{2}\left(\epsilon\,\|\vec E\|^2 + \mu\,\|\vec H\|^2\right),
\qquad
\vec P = \tfrac{c\epsilon}{2}\,i\,\tilde F\times\tilde F^* = c^{-1}\,\vec E\times\vec H,
$$

where $\|\tilde F\|^2 = \|\vec E\|^2 + c^2\|\vec B\|^2$ is the sum of the squared moduli of the three components. The modulus squared of the field is not an energy density by itself; multiplied by the permittivity it is one, and that product is what the source means when it calls the field **energetic**. The constant is displayed rather than absorbed into the field, which is the whole of the difference between the two normalisations. The retarded solution and the shock-inclusive Cauchy theory are the Maxwell article's and are not repeated here.

**A notational warning about the star, because the source uses it two ways.** The source's involution is defined on the algebra by $F^* = \bar f - \bar F$, and the elements with $F^* = F$ — real scalar part, purely imaginary vector part — are what it calls **$*$-unitary**; they are exactly the elements $f_1 + iF_2$ of the corpus's Hermitian subspace $\mathbb{B}_{\Psi}$. So the source's star is the corpus's Hermitian conjugation ${}^{*}$, **not** the corpus's $\bar{\tilde Q}$, which conjugates the coefficients alone; the two agree only on fields with real scalar and vector parts. The energy and Poynting display above, however, uses the star for the coefficient conjugate, $\tilde F^* = -i\,\vec E - c\,\vec B$, and on a field with vanishing scalar part the two differ by a sign. Consequently the source's printed product identity for the energy–momentum, $\tilde Q_{\mathrm{id}} = \tfrac12(i\bar{\tilde F})\circ(-i\tilde F) = \tfrac12\bar{\tilde F}\circ\tilde F = W + i\vec P$, does not close under either reading. Recomputed from the product rule in the field above, $\tfrac12\bar{\tilde F}\circ\tilde F = -\tfrac12\|\tilde F\|^2 + \tfrac12\bar{\tilde F}\times\tilde F = -\epsilon^{-1}W + i\epsilon^{-1}\vec P$: the scalar part comes out with the sign opposite to the printed one and the vector part as printed. In the source's own normalisation the same computation gives $-W + i\vec P$, so the discrepancy is not an artefact of the normalisation. The two pieces separately, $\tfrac12(\bar{\tilde F},\tilde F) = -\epsilon^{-1}W$ and $\tfrac12[\bar{\tilde F},\tilde F] = i\epsilon^{-1}\vec P$, are each right up to the overall factor, so the printed $W + i\vec P$ is correct as a statement about $W$ and $\vec P$ separately; what fails is the chain that writes them as one product. The corpus states $W$ and $\vec P$ from the display above and does not use the chain.

## The Magnetic-Charge–Mass Hypothesis

The programme rests on one identification.

**The hypothesis.** The density of magnetic charge is the density of gravitational mass, $\rho_H \leftrightarrow \rho_{\mathrm{grav}}$ (up to a constant fixed by units).

Its interpretation of the field follows. Since $\rho_H = -\mu\,\mathrm{div}\,\vec H$, the **potential** part of $\vec H$ is sourced by mass and is the gravitational field; the **solenoidal** part of $\vec H$ is the magnetic field. The complex combination $\vec H$ is therefore a **gravimagnetic** field, and $\tilde F$, which pairs it with the electric field, is **electro-gravimagnetic**.

Three things must be said about the hypothesis, and the corpus says them plainly.

- **It is a hypothesis, not a derivation.** Nothing in the algebra of $\mathbb{B}$ selects the identification. The algebra admits magnetic charge as the symmetric completion of the sources and the quantisation condition as a consistency requirement; that is an algebraic statement, and it does not force the mass identification. The programme's own summary calls the identification a hypothesis and offers physical consequences as consequences to be tested.
- **It is the reason the programme exists.** Without it, the field is the dual field strength and nothing more. With it, the dual field strength is a two-sector field, and its interaction equations are candidate laws for charged and massive matter at once. The corpus records it because a reader meeting the dual field strength should know which interpretation is which.
- **It was revised.** The 2009 paper reports that under field interaction the charge–current conservation law is not the standard one — the coupled system is **open** — and repairs it by adding a scalar resistance field $a(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ to the scalar part of the strength, giving a modified Maxwell system for an open system. A later paper proves the interaction equations Poincaré–Lorentz invariant. The natural interpretation, which the corpus states as an open question rather than as established, is that the invariance holds for the modified (open) system and that the $a$ term is what makes it work; the later paper does not itself say so. Any corpus statement about the programme must carry both halves.

## The Mutual Complex Gradients

The programme's generating device is a pair of first-order operators, called the **mutual complex gradients**,

$$
D_{+} = \partial/\partial \tau + i\nabla,
\qquad
D_{-} = \partial/\partial \tau - i\nabla,
\qquad
\Box_\Phi = D_{-}D_{+} = D_{+}D_{-} ,
$$

which the source calls $*$-unitary because each is fixed by the algebra's involution, $(D_{\pm})^* = D_{\pm}$ — the elements with $F^* = F$ are the source's **$*$-unitary** biquaternions, exactly those of the form $f_1 + iF_2$, and they are the corpus's Hermitian subspace $\mathbb{B}_{\Psi}$. Applied repeatedly to the potential biquaternion in the Lorenz fixing condition they generate the field strength, the charge–current, the conservation law and the wave equation; the first-order equation $D_{+}\tilde F = -i\tilde J_{\Phi,\mathrm{eg}}$ is the source's symmetrized Maxwell system, and it reads the charge–current as the complex gradient of the field strength — charges and currents are, on this interpretation, simply the physical manifestation of that gradient.

The pair is not a new operator for the corpus; it is the corpus gradient in another sign convention. With the corpus's gradient $\tilde\nabla_\Phi = e_t\partial/\partial R_t + \sum_{\imath} \vec e_{\imath}\partial/\partial R_{\imath}$ and its quaternion conjugate $(\tilde\nabla_\Phi)^{\natural}$,

| Source operator | Corpus operator | Composition |
|---|---|---|
| $D_{+} = \partial/\partial \tau + i\nabla$ | $D_{+} = i\,\tilde\nabla_\Phi$ | $D_{-}D_{+} = \partial^2/\partial \tau^2 - \Delta_\Phi$ |
| $D_{-} = \partial/\partial \tau - i\nabla$ | $D_{-} = i\,(\tilde\nabla_\Phi)^{\natural}$ | $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= -\,D_{-}D_{+}$ |

The sign in the last column is the whole of the difference: the corpus works in the $i r'_t$ (Euclidean) convention, where $\partial/\partial R_t = -i\,\partial/\partial \tau$ and $\Box_\Phi = \Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2$ is elliptic, while the programme works in the $\tau = r'_{t}$ (hyperbolic) convention, where $\Box_\Phi = \partial^2/\partial \tau^2 - \Delta_\Phi$ is the wave operator. The two dictionaries differ by $i$ and by an overall sign; neither is more fundamental, but a formula copied from one into the other without the factor $i$ and the sign will fail.

**The homogeneous biwave equation as an external-field transformation.** The fourth paper of the *Differential algebra of biquaternions* series reads the same gradients with a coefficient. It takes

$$
\vec\nabla_{+} B + F\circ B = G, \qquad \vec\nabla_{-} B + F\circ B = G,
$$
$$
\vec\nabla_{+} = \partial/\partial \tau + i\,\vec\nabla_\Phi, \qquad \vec\nabla_{-} = \partial/\partial \tau - i\,\vec\nabla_\Phi,
$$

with a **constant** structural coefficient $F = f + \vec F$, and it observes that in the vector-coefficient case the homogeneous equation can also be read as the equation of transformation of mass-charges and of electric and gravimagnetic currents in an **external** electro-gravimagnetic field, whose strength is the vector $\vec F$ itself. The interpretation is a special case of the programme's own, and it is worth separating from the programme's statements. The objects that transform are exactly the ones this article has built — the charge–current biquaternion $\tilde J_{\Phi,\mathrm{eg}} = i\rho + \vec J$ and the power–force biquaternion $\tilde Q_{\mathrm{pwf}} = M - i\vec F$ — and the coefficient is the **external** field's, taken constant, with no back-reaction of the current on the field it sits in. In the programme's interaction equations the field and the sources determine each other; here the field is given and the equation is linear in $B$, so the transformation is of a test current, not of a self-consistent pair. The source states the interpretation as a route open to its solutions rather than as a derivation, and it postpones the general case — a coefficient with both a scalar and a vector part, so that the external strength carries a scalar component as well — to the last paper of its cycle. The corpus records the route and the postponement and rests on neither. The solutions the interpretation concerns are the source's unit-norm plane waves, catalogued in the article that holds the programme's solution classes; the stationary kernel and the operator's second-order form are in *The Yang–Mills Equation in Biquaternionic Form*, and the factorisation they make possible is in *The Free Klein–Gordon Equation in Biquaternionic Form*.

## The Postulates, and the Classical Limit

The 2016 *Law of Inertia* paper states its basis as **three postulates**, and it repays separating what each supplies. **Postulate 1** is the bigradiental connection $D_{+}\tilde F = -i\tilde J_{\Phi,\mathrm{eg}}$ established in the preceding section: charge and current are the complex gradient of the strength. Taken alone it is **not a closed system**, and the source says so explicitly — the one equation determines the field from the sources and the sources from the field, with nothing to decide between the two. **Postulate 2** adds the free-source law $D_{-}\tilde J_{\Phi,\mathrm{eg}} = 0$, the first Newton law of the next section, and it is what closes the pair. **Postulate 3** asserts that these two equations together describe the free charge–current and the EGM field it generates. The EGM equation is hyperbolic and its four-component system is connected, which the classical Maxwell system is not, and the source offers this as its reason for preferring the bigradiental form. The count and the numbering belong to this paper: the 2019 statement of the model keeps Postulate 1 as the same bigradiental connection but makes its Postulate 2 the action–reaction (third) law and its Postulate 3 the second law, so "the postulates" must be read with the paper they come from.

The source attaches a **remark** to the classical comparison, recorded here as the programme's. The ordinary Maxwell scalar equation, taken with a time-dependent charge, is in the author's interpretation incompatible with the wave character of the field; it holds only when the charges and currents are time-independent. The same restriction is said to apply to the gravitational Poisson equation, which holds only for static mass. On this interpretation the classical equations are the static limit of the EGM system rather than an equal partner of it, and the scalar field the bigradiental form retains is what that limit discards.

## Field Analogues of Newton's Laws

From the free-field and interaction equations the programme builds a law structure that mimics Newton's three laws and adds a thermodynamic analogue.

### The first law: the free field

In the absence of other fields the force vanishes, and the interaction equation reduces to the inertia equation

$$
\boxed{\;D_{-}\tilde J_{\Phi,\mathrm{eg}} = (\partial/\partial \tau - i\nabla)\,\tilde J_{\Phi,\mathrm{eg}} = 0,
\qquad
\tilde J_{\Phi,\mathrm{eg}} = i\rho + \vec J\;}
$$
The subscript marks the programme's own charge–current; it is not the corpus four-current $\tilde J_{\Phi}$.

Its scalar and vector parts are

$$
\partial/\partial \tau\rho + \mathrm{div}\,\vec J = 0,
\qquad
\vec\nabla_\Phi\rho + \partial/\partial \tau\vec J - i\,\mathrm{rot}\,\vec J = 0 .
$$

This is verified by expanding the product in the algebra; the scalar equation is the conservation of the combined charge–current, and the vector equation couples the charge gradient to the currents, the solenoidal gravimagnetic current feeding the electric current and conversely. Taking the divergence or the curl of the vector equation and using the scalar equation gives homogeneous wave equations for $\rho$ and $\vec J$: in a free field the charges and currents **disperse** at speed $c$. The author names this the analogue of inertia — a free field carries its charges as waves, with nothing holding them together.

### The free source in components and as a spinor

**A convention that has to be named here, because it is a unit choice and not a symmetry.** The programme's $\tau$ is the length $ct$, and its operators $D_{\pm} = \partial/\partial\tau \pm i\nabla$ put the time derivative and the spatial derivative on the same footing. That is the statement $c = 1$, with length and time measured in the same unit; it is why the source can write a time derivative of a volume density beside a divergence of a flux, in the vector equation above as much as in the pair below, and a relaxation law with no factor between them. In SI the same two equations do not carry the same $c$: the continuity equation reads $c\,\partial/\partial r'_t\,\rho_E + \mathrm{div}\,\vec j_E = 0$, the factor sitting on the time derivative, while the relaxation pair below closes as printed with $\partial/\partial r'_t$ a plain length derivative. The two cannot both hold under one reading of $\partial/\partial r'_t$, and that is exactly what the convention hides. The corpus keeps the source's displays in this block, marked as such, rather than silently inserting a $c$ in one line and not in the next. Nothing else in this article is written this way: the field strength, the charge, the current, the energy density, the flux, the stress pseudotensor and the wave table all carry their medium constants explicitly.

The free first-law equation can be split into its real electric and gravimagnetic parts, and the source also writes its general solution as a spinor. The split gives the four equations

$$
\partial/\partial r'_t\rho_E + \mathrm{div}\,\vec j_E = 0,
\qquad
\partial/\partial r'_t\rho_H + \mathrm{div}\,\vec j_H = 0,
$$

$$
\partial/\partial \tau\vec j_E = Z^{-1}\,\mathrm{rot}\,\vec j_H - c\,\mathrm{grad}\,\rho_E,
\qquad
\partial/\partial \tau\vec j_H = -Z\,\mathrm{rot}\,\vec j_E - c\,\mathrm{grad}\,\rho_H ,
$$

The first pair says that in a free field the electric and the gravimagnetic charge are separately conserved; the second says that each current is driven by the curl of the *other* current and by the gradient of its own charge. Both pairs were checked against the expansion of $D_{-}\tilde J_{\Phi,\mathrm{eg}}=0$, with residuals at machine precision ($5\times10^{-16}$).

The source draws two further consequences for a free field, and the corpus records them as the programme's. The electric and the gravimagnetic charge density can each be of either sign; and under a **stationary vibration** — the monochromatic free solutions of the same law, developed in *Harmonic Elementary Particles and the Periodic System of Atoms* — the electric charge is said to pass into the gravimagnetic charge and back. The second claim sits in visible tension with the two separate conservation laws displayed just above, which forbid such an interchange in a free field; the source does not reconcile the two, and it gives no rate and no selection rule for the transfer.

The source also writes the free charge–current as a **spinor**, $\tilde J_{\Phi,\mathrm{eg}} = D_{-}\theta_{\mathrm{pot},0} + i\sum_{\imath} D_{-}(\theta_{\mathrm{pot},\imath} \vec e_{\imath})$ with $\Box_\Phi\theta_{\mathrm{pot},j} = 0$, naming a **pulsar** for a scalar potential and a **spinor** for a vector potential, and adding convolutions it calls **fibers**, **tissue** and **body** for matter on a line, on a surface and over a volume. That construction, its closed forms and its particle interpretation are developed in *Harmonic Elementary Particles and the Periodic System of Atoms*, which builds them from the same free-field law; the physical content of the free field recorded here is the pair of equations above.

### The second law: the interaction equation

A field's charge–current is changed by the field of the other charges, in the direction of the power–force biquaternion. The proposed equations are

$$
\boxed{\;\kappa\,D_{-}\tilde J_{\Phi,\mathrm{eg}} = i\,\tilde J_{\Phi,\mathrm{eg}}\circ\tilde F_2,
\qquad
\kappa\,D_{-}\tilde J_{\Phi,\mathrm{eg},2} = i\,\tilde J_{\Phi,\mathrm{eg},2}\circ\tilde F\;}
$$

together with the third-law relation below and the Maxwell equation $D_{+}\tilde F = -i\tilde J_{\Phi,\mathrm{eg}}$ for each field. Here $\kappa$ is a single dimensional coupling constant and $\tilde F$ is the field strength of that field. The system is closed and nonlinear, and its right-hand side is the force density of the *other* field — the model deliberately makes a field act on other charges, never on its own. When one field dominates, $W_2 \gg W$, the pair collapses to a single equation for the weaker field's charge–current with the stronger field's strength as a known input, which is the form in which the programme's applications are stated.

The scalar part of the second-law equation, together with charge conservation, forces the source's conclusion $M = 0$, i.e.

$$
(\vec E_2,\vec j_E) + (\vec H_2,\vec j_H) = 0,
\qquad
(\vec B_2,\vec j_E) - (\vec D_2,\vec j_H) = 0,
$$

with $\vec B = \mu\vec H$ and $\vec D = \epsilon\vec E$. The author offers these two relations as experimentally checkable, and they are recorded here as the programme's claim.

**This conclusion is superseded by the programme's own later work.** The 2009 paper drops the assumption on which it rests — that the force density vanishes, so that the right-hand side of the scalar equation is zero. For an open system it is not zero, the conservation law of a single source acquires the external power as its source term, and the assumption that it can be postulated in the traditional form turns out to be the error the revision exists to correct. The revision is developed below, in *The 2009 Revision*.

### The third law: action and reaction

The analogue of Newton's third law is the algebraic relation

$$
\tilde J_{\Phi,\mathrm{eg}}\circ\tilde F_2 = -\,\tilde J_{\Phi,\mathrm{eg},2}\circ\tilde F.
$$

Its scalar part requires the equality of the two power densities — the power delivered by the first field to the second equals the power delivered by the second to the first, in the sense of the force biquaternion of the next section. The author compares this to the **reciprocity identity of Betti** in continuum mechanics, which states the same equality of virtual works for a linearly elastic body. The comparison is the programme's, and it is an analogy of form, not a proven structural identity.

### The thermodynamic analogue

For the charge–current field the programme defines an energy density and a flux of its own,

$$
\mathcal{Q} = \tfrac{1}{2}\|\vec J\|^2 = \tfrac{1}{2}\left(\mu\,\|\vec j_E\|^2 + \epsilon\,\|\vec j_H\|^2\right),
\qquad
\vec P_J = \tfrac{1}{2}\,i\,\vec J\times\vec J^* ,
$$

where $\mathcal{Q}$ contains the Joule heat $\|\vec j_E\|^2$ and the kinetic energy of the mass current $\|\vec j_H\|^2$. The vector $\vec P_J$ is the current-field analogue of the Poynting vector and vanishes when the two currents are parallel or one is absent. The balance law has the shape of the first law of thermodynamics,

$$
\kappa\left(\partial/\partial \tau \mathcal{Q} - \mathrm{div}\,\vec P_J + \mathrm{Re}(\vec\nabla_\Phi\rho,\vec J^*)\right) = \mathrm{Im}\big(\tilde Q_{\mathrm{pwf}},\vec J^*\big),
$$

with $\tilde Q_{\mathrm{pwf}}$ the power–force biquaternion. The left side is the rate of change of the current energy, minus its flux, and one further term; the right side is the power supplied by the external force, which can increase or decrease that rate. The source presents this as the field analogue of the first law, with the extra term playing the part of the internal-energy change that an external work can offset. The sign of the flux term is fixed by the derivation — the inner product of the second-law equation with $i\bar{\vec J}$ gives $-c^{-1}\,\mathrm{div}(\vec j_H\times\vec j_E)$ and no other sign — and it is worth recording that the 2007 preprint prints the same law with $+\mathrm{div}\,\vec P_J$ while the 2009 paper prints the minus; the corpus takes the minus.

**The free field specializes the law to a decay.** With no other field the right side vanishes and the balance becomes

$$
\partial/\partial \tau \mathcal{Q} = -\mathcal U ,
$$

with $\mathcal U$ the sum of the current-field flux divergence and the two charge-gradient terms (the source's $U$; the corpus writes $\mathcal U$ to keep the boost biquaternion's $U$ free). The source presents this as the first law of a free source and asserts $\mathcal U \geq 0$: an isolated charge–current field loses its energy density at a rate it does not bound, which is the dissipative half of the inertia interpretation of the next section and is consistent with the dispersal of the free field's charges. The corpus carries the shape of the statement and not the coefficients of $\mathcal U$: recomputed from the paper's own definitions of $\rho$ and $\vec J$, the two medium factors are placed differently in the printed expression, and the sign of the charge-gradient pair depends on which of the paper's two uses of the star is taken. The inequality $\mathcal U \geq 0$ is asserted, not proved.

## The 2009 Revision: Transformations, the Scalar Field and the Open System

The 2007 forms above assume that the charge–current of a field is conserved. The 2009 paper reports that the assumption fails for an open system and repairs it. Four things change, and each is stated here in the corpus's notation.

**The transformation law is the corpus's rotor.** The programme builds its Lorentz transformation from the biquaternion

$$
U = \cosh\theta_{\mathrm{rap}} + i\sinh\theta_{\mathrm{rap}}\,\vec u,
\qquad
\|\vec u\| = 1,
\qquad
U\bar{U} = 1,
$$

and its own formula for the power–force biquaternion is written with the *doubled* angle. That angle is the source's own letter, written $\theta_{\mathrm{src}}$ here, and it is half the rapidity,

$$
\cosh\theta_{\mathrm{rap}} = \gamma = \frac{1}{\sqrt{1-v^2}},
\qquad
\sinh\theta_{\mathrm{rap}} = \sinh\theta_{\mathrm{rap}},
\qquad
\theta_{\mathrm{src}} = \tfrac12\,\operatorname{artanh}v,
\qquad
\theta_{\mathrm{rap}} = 2\theta_{\mathrm{src}} = \operatorname{artanh}v,
$$

so that $U$ is the corpus's boost rotor $\tilde{U} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$ with $\theta_{\mathrm{rap}}$ the rapidity, and the paper's doubling is the half-angle of that rotor read without its factor of two. Read as a full rapidity the transformations do not reproduce the standard boost; read as a half-rapidity they do. Since the rotor is Hermitian, $U^\dagger = U$, so the model's transformation is the corpus's conjugation

$$
\tilde{Q}_2 = \tilde{U}\,\tilde{Q}\,\tilde{U}^{*},
$$

the law the corpus already uses for four-vectors of either sector. The paper states it for the Hermitian coordinate $\tau + i(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ as $\tilde Q_{1,2} = U\tilde Q_1U$, which is the corpus's law because $U^\dagger = U$; on that coordinate it returns

$$
\tau_2 = \gamma\left(\tau + v\,\vec u\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\right),
\qquad
(r_{2x}\,\vec e_x+r_{2y}\,\vec e_y+r_{2z}\,\vec e_z) = \vec r_\perp + \gamma\left(\vec u\cdot\vec r + v\tau\right)\vec u,
$$

the standard boost, and on the material-type coordinate $i\tau + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ the same expressions with $v \to -v$, which is one direction convention and not a second law. On the power–force biquaternion $M - i\vec F$ — Hermitian for real $M$ and $\vec F$, and the material-type element up to a central factor — it gives

$$
M_2 = \gamma\left(M - v\,\vec u\cdot\vec F\right),
\qquad
\vec F_2 = \vec F_{\perp} + \gamma\left(\vec F_{\parallel} - vM\,\vec u\right),
$$

So the model's covariance is not a new law requiring a new proof: it is the corpus's rotor action, and the paper's own intermediate display agrees with it term for term. Its final display of $M_2$ prints $+\sinh\theta_{\mathrm{rap}}\,\vec u\cdot\vec F$, which contradicts both that intermediate line and its own $\vec F_2$ line, since $(M,\vec F)$ transforms as a four-vector only with the relative minus; the corpus takes the sign that closes.

**Slips in the source, recorded so that a reader returning to it is not misled.** The transformation lemma is correct as printed and needs no repair, and the reversal of the sign of $\tilde J_{\Phi,\mathrm{eg}}$ between the two papers is a convention, not a contradiction. What does not close is the component split of the force, treated in the companion article on the density force, where the source's second half is short by one factor of $c$ in one term; and the printed $M_2$ just noted. The paper's rewrite of the second law as the divergence of a stress pseudotensor, recorded below, inherits the same component line and does not reproduce it term for term either. None of these reaches the structural statements the corpus carries, and none of them is the transformation law.

**The conservation law is not Lorentz invariant for an open source.** With the four-vector law above, $M = 0$ together with $\vec F \neq 0$ in one frame gives $M_2 = -\gamma\,v\,\vec u\cdot\vec F \neq 0$ in a boosted frame, unless the force happens to be perpendicular to the boost. A four-vector whose time component vanishes in one frame does not have a vanishing time component in another; only the trivial four-vector does. So the statement "$M = 0$", which is the assertion that the source is conserved, is not a Lorentz-invariant statement for an open system.

The interpretation of this fact matters, and the corpus states it carefully. The programme does not say that electric charge is not conserved. It says that the charge–current of a single field is not conserved *by itself*: the missing charge–current is exchanged with the other field, and the source field is not closed. The total of a collection of interacting fields is conserved, which is the "law of the single field" recorded above. The failure is the failure of a subsystem to be closed, and the statement is about which components of the source biquaternion are available to vanish, not about observer-dependence of physics.

**The scalar field and the modified Maxwell equations.** The repair is to let the field strength carry a scalar part. Write

$$
\tilde F_a = i\,a + \vec F,
$$

with $a = a(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ the **scalar resistance field**. The modified Maxwell system then reads, in the programme's own symbols,

$$
\vec J = i\,\partial/\partial \tau\vec F - \mathrm{rot}\,\vec F + \mathrm{grad}\,a,
\qquad
\rho = -i\,\mathrm{div}\,\vec F - \partial/\partial \tau a,
$$

which is the pair of the first section with $\mathrm{grad}\,a$ added to the current and $-\partial/\partial \tau a$ added to the charge, and which reduces to that pair precisely when $a = 0$ and the system is closed. Those two additions are the only two places the complex-gradient structure can put a scalar, so the modification is forced once $a$ is admitted: there is no third term to choose.

**The integrability interpretation.** In the corpus's language the ordinary conservation law is the integrability condition of the sourced Maxwell equation. Applying $\mathrm{Sc}\,(\tilde\nabla_\Phi)^{\natural}$ to the corpus's $\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi}$ annihilates the left side, because $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$ is the scalar d'Alembertian and $\tilde{F}$ has no scalar part; what survives is $Z\,\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi}) = 0$. With the scalar part $ia$ retained in $\tilde F_a$, the same calculation gives

$$
\boxed{\;Z\,\mathrm{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi}\right) = -\,\Box_\Phi\,(i a)
\qquad\Longleftrightarrow\qquad
\Box_\Phi\,a \;\propto\; M\;}
$$

so the scalar field is sourced by the external power — the very quantity whose presence breaks the conservation law — and propagates as a wave. This is the cleanest form of the revision. Where the corpus's definition of the field strength discards the scalar part of $(\tilde\nabla_\Phi)^{\natural}\vec F$ as representative, the programme retains it, and the retained scalar is exactly the field whose d'Alembertian absorbs the failure of conservation.

**The word "modified" is not this corpus's modification, and the two must not be conflated.** The programme's repair adds a scalar field to the field strength and turns the Maxwell system into an **open** one: the source is no longer closed, and the added scalar is what absorbs the failure of conservation. The corpus has a modification of its own, in *Electromagnetism in Media: The Local Complex Structure at Work*, where the local complex structure of a material slice changes the constitutive relations — the medium, not the conservation law, is what is modified there. The two are different modifications, of different objects, for different reasons: one changes whether the source is closed, the other changes how the field and the medium are tied. The corpus's own Maxwell article and the entries of *the-field-strength-biquaternion-and-its-invariants* are unaffected by the programme's revision, and a reader who carries the programme's open system into them will change what the corpus states. The one thing that does transfer is negative and stated above: the corpus's own definition of the field strength discards the scalar part of $(\tilde\nabla_\Phi)^{\natural}\vec F$ as representative, and the programme's revision is exactly the choice to retain it. That contrast is the content; the modification itself is the programme's.

**One coefficient that does not close, and is therefore not carried.** The source expands the vector part of the power–force biquaternion into two real halves, $\vec F_H$ and $\vec F_E$, and lists four named terms in $\vec F_H$ (Coulomb, gravitational, Lorentz, electromass). The scalar part closes exactly, and the split closes once the factor of $i$ that the source suppresses is placed correctly, which is done in the companion article on the density force; the single coefficient that does not close there is the second term of $\vec F_E$, which the derivation gives as $c\,\rho_H\vec D_2$. The 2009 paper prints $\vec F_E$ twice and inconsistently — $c\,\rho_E\vec B_2 - \rho_H\vec D_2 + c^{-1}(\cdots)$ in §8 and $\rho_E\vec B_2 - \rho_H\vec D_2 + c^{-1}(\cdots)$ in §12 — so one factor of $c$ sits in a different term in each place, while the derivation puts it on both terms. Every named force sits in the half that closes and is unaffected. See the companion article for the properties and the `.context` for the residuals. The programme's 2019 statement of the same product carries **five** named terms rather than four: it keeps the four above, adds the **resistance–attraction force** $-\mathrm{Im}(\alpha\vec J)$, built from the attraction–resistance scalar $\alpha$, and renames the fourth term — the corpus's **electromass force** $\vec j_H\times\vec D_2$ — the **gravielectric force**. The author marks the gravielectric and the resistance–attraction terms as the model's **new forces**, the ones offered for an experimental test. The 2019 paper writes $\tilde J_{\Phi,\mathrm{eg}}$ with the opposite overall sign to the 2007/2009 pair, so its printed list is the negative of the expansion above term by term; the names and the count are what the corpus takes from it.

**What the corpus takes from the revision.** From the revision itself, two things, and no more. The transformation thread is a genuine addition to the programme's record: the model is covariant in the corpus's rotor sense and needs no new transformation law. The conservation thread is a structurally complete mechanism — a failure of integrability, a scalar field that repairs it, and a wave equation for that scalar — expressible in the same algebra as the rest of the corpus, and it is the reason the programme's own earlier conservation claim had to be withdrawn. Neither thread supplies a prediction. The 2009 revision introduces one more field and no new coupling strength; the author's 2016 paper fixes the field constant only in the static limit and only in terms of $G$, as the next section records. The total charge of a closed system is conserved in every experiment, so the modification cannot be detected by watching charge appear or disappear. The same paper supplies three further items, recorded in their own sections below and separate from the revision: the interaction energy of a pair of *sources*, which collapses to a central scalar; the non-symmetric stress pseudotensor with its fluid interpretation; and the Cauchy theory, in which the first-order operator is inverted by a first-order operator and the interaction becomes an integral equation.

## The 2017 Invariance Theorem

The 2009 revision recorded above leaves one thread of the programme's relativistic treatment open. The transformation of the fields is there, and so is the failure of the conservation law; a proof that the *interaction equations themselves* keep their form under a Lorentz transformation is not. The author's 2017 paper supplies that proof: the charges–currents interaction system — the two second-law equations, the third-law reciprocity $A_2\circ\Theta = -A\circ\mathrm{Sd}_2$, and the two Maxwell equations — is invariant under the group of Poincaré–Lorentz transformations, and with it the paper derives the relativistic formulae for the densities of electric and gravimagnetic charges and currents, for the active power and for the forces.

**The transformation is the corpus's rotor.** The paper builds its transformation from $L = UW$, the boost $U$ compounded with the spatial rotation $W$, and states the law on the coordinate biquaternion as a rotor two-sided operator — for the unit-norm rotor, the corpus's conjugation. The interpretation recorded in the revision applies unchanged: $U$ is the corpus's boost rotor with $\theta_{\mathrm{rap}}$ the rapidity, $\cosh\theta_{\mathrm{rap}} = \gamma$ and $\sinh\theta_{\mathrm{rap}} = \sinh\theta_{\mathrm{rap}}$, and the paper's doubled angle is the half-angle of the rotor, and since the rotor is unit-norm the law is the corpus's rotor conjugation $\tilde{Q}_2 = \tilde{U}\tilde{Q}\tilde{U}^{*}$ on the four-vectors of either sector. The charge–current biquaternion $\tilde J_{\Phi,\mathrm{eg}} = i\rho + \vec J$ and the power–force biquaternion $\tilde Q_{\mathrm{pwf}} = M - i\vec F$ are four-vectors of the programme, and the theorem says that each transforms by that conjugation.

**The transformation formulae.** For a boost in the direction $\vec u$ with speed $v$ the theorem gives

$$
\rho_2 = \gamma\bigl(\rho + v\,(\vec u,\vec J)\bigr),
\qquad
\vec J_2 = \vec J_{\perp} + \gamma\bigl(\vec J_{\parallel} + v\rho\,\vec u\bigr),
$$

which is exactly the transformation of the four-current of *Relativistic Mechanics in Biquaternionic Form*: the combined density and current form a four-vector and $\rho^2 - \|\vec J\|^2$ is preserved. The power–force biquaternion transforms the same way,

$$
M_2 = \gamma\bigl(M - v\,(\vec u,\vec F)\bigr),
\qquad
\vec F_2 = \vec F_{\perp} + \gamma\bigl(\vec F_{\parallel} - vM\,\vec u\bigr),
$$

and this is the line the 2009 paper prints inconsistently: the 2017 paper prints the sign that closes, and the correction the revision adopted is thereby confirmed. Both pairs were recomputed here (100 random boosts each) — the four-vector laws against the standard boost, their composition, and the preservation of the Minkowski invariants $\rho^2 - \|\vec J\|^2$ and $M^2 - \|\vec F\|^2$ — all at machine precision. Under a pure rotation the scalar parts are untouched, $\rho_2 = \rho$ and $M_2 = M$, as they must be.

The electric and the gravimagnetic halves separate. The paper writes the same four-vector law for the electric density and current pair and for the gravimagnetic pair, each with its own factor of $c$. The gravimagnetic mass density is where the hypothesis is felt: its transform carries the Einstein factor $\gamma\rho_H$ together with a term proportional to the electric current, so that a boost can either raise or lower the gravimagnetic mass density according to the direction of the electric current, the components of both currents transverse to the boost being unchanged. The paper reads the first term as the relativistic increase of mass; the corpus records the statement and the interpretation and nothing further, since neither is a prediction.

**Why the equations are invariant.** The proof is the covariance recorded in *The Poincaré Group and the Biquaternion Frame*. A unit-norm rotor conjugates the algebra, and conjugation is an automorphism,
$$
(LAL^{*})(L\Theta L^{*}) = L\,(A\Theta)\,L^{*},
$$
while the mutual bigradients transform by the same conjugation — the paper's Lemma 5.1, whose corpus form is the covariance identity of that article — so the gradient of a transformed field is the transform of the gradient. Every term of the interaction system therefore acquires the same pair of rotor factors, and the equation is form-invariant. Both facts were checked independently on random rotors and random biquaternions: the automorphism, and the unit norm $L\circ L^{*} = 1$ that makes $L^{*}$ an inverse.

**The reconciliation with the 2009 finding.** The corpus records both results and states the interpretation that makes them compatible. The 2009 finding is about a *condition*: the statement $M = 0$, that a single source is closed, is not a Lorentz-invariant statement, because a four-vector whose time component vanishes in one frame has a non-vanishing one in another. The 2017 theorem is about *equations*: the interaction system is covariant. An open system's equations can be covariant while the condition that a subsystem be closed is not, and the two statements are then about different objects. The 2009 scalar field $a$ is the programme's mechanism for the second and does not enter the 2017 proof of the first. The paper itself does not mention the 2009 conservation finding, so the corpus states this interpretation as its own and leaves open whether the invariance theorem is intended for the modified system.

**The Lorentz condition, in a different role.** The 2017 paper fixes the representation by requiring the potential to satisfy the Lorentz condition $\partial/\partial \tau\xi_{\mathrm{scp}} = \mathrm{div}\,\vecΞ$, imposed rather than chosen, and the ordinary Maxwell case $\alpha = 0$, $\rho_H = 0$ is recovered once it holds. The corpus's own Maxwell article treats the same condition as a free choice of representative — "a choice of representative, not a physical condition", with the scalar $S = \mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$ an artifact of the representative. The formula is the same; the logical role is not, and the corpus records the difference without choosing between the two. The connection section of *Maxwell's Equations in the Biquaternionic Formulation* carries the cross-reference.

## The Static Limit and the Coupling

The revision adds the scalar field to the strength, and with it the model can be compared with Newtonian gravity in the static case. The static form of the modified system is

$$
\mathrm{rot}\,\vec H + c^2\,\mathrm{grad}\,\alpha_1 = \vec j_E,
\qquad
\mathrm{rot}\,\vec E - c^2\,\mathrm{grad}\,\alpha_2 = \vec j_H,
\qquad
\epsilon\,\mathrm{div}\,\vec E = \rho_E,
\qquad
\mu\,\mathrm{div}\,\vec H = -\rho_H ,
$$

with $\alpha = \alpha_1 + i\alpha_2$, the two real weights being the source's $a_1, a_2$ in $\alpha = i\,a_1/\epsilon + a_2/\mu$, so that $\alpha_1 = a_2/\mu$ and $\alpha_2 = a_1/\epsilon$. The last equation is the one that carries gravity. Writing the potential part of $\vec H$ as the negative gradient of a Newtonian potential, $\vec H = -\mathrm{grad}\,\xi_{\mathrm{scp}}$, it becomes

$$
\boxed{\;\Delta_\Phi\xi_{\mathrm{scp}} = \frac{\rho_H}{\mu}\;}
$$

so the potential of the gravitational field obeys Poisson's equation and the field $\vec H = -\mathrm{grad}\,\xi_{\mathrm{scp}}$ points towards its source: for a positive mass density the static field is **attractive**. At this point the identification $\rho_H \leftrightarrow \rho_{\text{mass}}$ becomes quantitative, because the strength of the Poisson equation fixes the field constant of the medium. The source states the choice,

$$
\mu = \frac{1}{4\pi},
$$

the ordinary Poisson equation $\Delta_\Phi\xi_{\mathrm{scp}} = 4\pi\rho_{\text{mass}}$, whose $4\pi$ is the source\'s normalisation and not the constant.

This closes a gap the corpus had recorded. The identification of magnetic charge with mass is a choice, but once it is made the constant $\mu$ of the field is no longer free: reading $\rho_H$ as the mass density and demanding the Poisson limit ties $\mu$ to Newton's constant and fixes the sign of the static force as attraction. What it does **not** do is predict gravity. The value of $G$ enters by hand through $\mu$, exactly as the electric charge enters by hand through $\rho_E$; no relation in the model determines the strength of the gravitational coupling from the algebra. The revision fixes the identification and the sign, not the number.

For a Gaussian mass density of unit total mass, the Newtonian potential $\xi_{\mathrm{scp}}(r) = -(M/r)\,\mathrm{erf}\big(r/(\sqrt2\,\sigma)\big)$ satisfies $\Delta_\Phi\xi_{\mathrm{scp}} = 4\pi\rho$ to the finite-difference floor, and with $\mu = 1/(4\pi G)$ and $\vec H = -\mathrm{grad}\,\xi_{\mathrm{scp}}$ the static field satisfies $\mu\,\mathrm{div}\,\vec H = -\rho_H$ to $10^{-8}$.

## The Unified Field and the Interaction Energy

Summing the second-law equations over $M$ interacting fields cancels the force terms pairwise, because each pair contributes a force and its reaction. The total charge–current therefore satisfies

$$
D_{-}\Big(\sum_{k=1}^{M}\tilde J_{\Phi,\mathrm{eg},k}\Big) \equiv 0,
$$

so the **combined field is free**: all forces are internal, exactly as in the mechanics of interacting bodies. The author calls this the law of the single field.

The energy–momentum of the combined field separates the same way. With the energy–momentum biquaternion of each field written $\tilde Q_{\mathrm{id},k}$,

$$
\tilde Q_{\mathrm{id}} = \sum_{\imath\in\{x,y,z\}}\tilde Q_{\mathrm{id},k} + \delta\tilde Q_{\mathrm{id}},
\qquad
\delta\tilde Q_{\mathrm{id}} = \sum_{k\ne l}\tilde Q_{\mathrm{id},k l},
\qquad
\tilde Q_{\mathrm{id},k l} = \tfrac{1}{2}\left(\tilde F_{\imath}\circ\tilde F_l^* + \tilde F_l\circ\tilde F_{\imath}^*\right),
$$

where $\tilde Q_{\mathrm{id},k l}$ is the **interaction energy–momentum** of the pair and the star is the source's conjugation, defined in the 2007 paper by $F^* = \bar f - \bar F$ (the corpus's ${}^{*}$, not the coefficient conjugate of the energy display; see the notational warning above). Its scalar part $\delta W$ is the interaction energy and its vector part the interaction momentum, tied to the change of the Poynting vector. Since the total energy $W$ is real and non-negative, $\delta W > 0$ is energy released and $\delta W < 0$ is energy absorbed in the interaction, and $\delta\tilde Q_{\mathrm{id}} = 0$ means the pair conserves energy–momentum exactly. This is a clean statement of "interaction = exchange of energy–momentum between fields" in a single algebraic form, and it is the programme's most transferable contribution to the corpus's conservation-law material.

**The 2009 revision moves the same construction from the strengths to the sources.** The 2007 paper forms the interaction energy–momentum from the field strengths, as above; the 2009 paper keeps the same definition and applies it to the charge–current biquaternions instead,

$$
\tilde{\Sigma}_{\Psi,k l} = \tfrac{1}{2}\left(\tilde J_{\Phi,\mathrm{eg},k}\circ\tilde J_{\Phi,\mathrm{eg},l}^* + \tilde J_{\Phi,\mathrm{eg},l}\circ\tilde J_{\Phi,\mathrm{eg},k}^*\right),
\qquad
\tilde{\Sigma}_{\Psi} = \sum_{\imath\in\{x,y,z\}}\tilde{\Sigma}_{\Psi,k} + \sum_{k\ne l}\tilde{\Sigma}_{\Psi,k l},
$$

so that the total energy–momentum of the combined source separates into per-field pieces and pair terms.

$$
\tilde{\Sigma}_{\Psi,k l}
= \tfrac{1}{2}\left(\rho_{\imath}\rho_l^* + \rho_l\rho_{\imath}^*\right)
- \tfrac{1}{2}\left[\left(\vec J_{\imath},\vec J_l^*\right) + \left(\vec J_l,\vec J_{\imath}^*\right)\right]
+ \tfrac{1}{2}i\left(\rho_{\imath}\vec J_l^* + \rho_l\vec J_{\imath}^* - \rho_l^*\vec J_{\imath} - \rho_{\imath}^*\vec J_l\right)
+ \tfrac{1}{2}\left(\left[\vec J_{\imath},\vec J_l^*\right] + \left[\vec J_l,\vec J_{\imath}^*\right]\right),
$$

and it has a simplifying property worth recording: **for a purely electric charge and current, $\rho_H = 0$ and $\vec j_H = 0$ in both fields, the vector part vanishes identically and the pair term is the central real scalar**

$$
\boxed{\;\tilde{\Sigma}_{\Psi,k l} = \rho_{\imath}\rho_l - \left(\vec J_{\imath},\vec J_l\right)\;}
$$

the scalar pairing of the two charge–current elements in the corpus's signs — the same bilinear pairing that the algebra's pseudonorm is built from. The interaction energy of a pair of sources is thus the pairing of the sources, with the central scalar that the algebra's own bilinear form supplies and no new object. With magnetic charge present the cancellation fails and the pair term carries a vector part; the corpus records the general form above and the central special case, which was verified exactly.

The two papers' second-law postulates differ by the sign of $\tilde J_{\Phi,\mathrm{eg}}$, and the two interaction energies differ accordingly in the sign of their cross terms while their per-field pieces agree; the corpus quotes each in its own paper's convention. The **conjugation convention must also be fixed before the two papers' pair terms are compared term by term**: recomputed with the 2007 paper's own conjugation $F^* = \bar f - \bar F$ instead of the coefficient conjugate, the same pair term has a real scalar part and a purely imaginary vector part, so the two are different objects and not sign multiples of one another. The expansion above is the coefficient-convention one, which is the convention in which this article writes the energy display.

## The Integrated Laws and the Rigid-Body Analogue

The programme's conservation laws can be written in integral form, and the second law can be integrated over a fixed volume into a law for a body.

The source's Theorem 1.1 states that a solution of the field equation satisfies $\partial/\partial \tau\rho + \mathrm{div}\,\vec J = 0$ and $\partial/\partial \tau W + \mathrm{div}\,\vec P = c^{-1}(\vec j_H\!\cdot\!\vec H - \vec j_E\!\cdot\!\vec E)$. The divergence theorem and Stokes' theorem then give the integral balances over a fixed domain $D_{-}$ with outward unit normal $\vec w$: the enclosed charge changes only through the flux of $\vec J$ across the boundary, the enclosed energy only through the flux of the Poynting vector plus the work of the currents on their own field, and two further relations express the field through its boundary values and its current,

$$
\int_{D_{-}}\!\big(\rho(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,\tau)-\rho(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,0)\big)\,dV + \int_0^\tau\! d\tau\!\int_{\partial D_{-}}\!(\vec w,\vec J)\,dS = 0,
$$

$$
\int_{D_{-}}\!\big(A(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,\tau)-A(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,0)\big)\,dV + i\int_0^\tau\! d\tau\!\int_{\partial D_{-}}\![\vec w,A]\,dS + \int_0^\tau\! d\tau\!\int_{D_{-}}\!\vec J\,dV = 0 .
$$

The second is the integrated form of the field equation: the field in a volume is fixed by its earlier value, by its boundary values and by the current that has flowed through the volume.

Integrating the second law over a fixed volume gives the momentum law. Write $m_{D_{-}}(r'_t)$ and $q_{D_{-}}(r'_t)$ for the total gravimagnetic (mass) and electric charge in $D_{-}$. Using the divergence theorem, and taking the two field values on the right at a fixed point of $D_{-}$ by the mean-value theorem,

$$
\kappa\,\partial/\partial \tau\!\int_{D_{-}}\!\vec j_H\,dV
+ \kappa\!\int_{\partial D_{-}}\!\Big(c\,\rho_H\,\vec w + Z\,(\vec w,\vec j_E)\Big)dS(r_x)
= q_{D_{-}}\vec E_2 + m_{D_{-}}\vec H_2
+ \int_{D_{-}}\!\big(\vec j_E\times\vec B_2 - \vec j_H\times\vec D_2\big)dV .
$$

When the enclosed mass density and the electric current vanish on the boundary the surface term drops, and the relation becomes the programme's **rigid-body analogue of Newton's second law**: the rate of change of the total gravimagnetic momentum of the volume equals the total charge times the acting electric field, plus the total mass times the acting gravimagnetic field, plus the volume integral of the two current–current forces. It is the closest the programme comes to an equation of motion for matter, and it is a balance of the same kind as the others — obtained from the field and the assumed interaction equation rather than from a new dynamical principle.

The corpus's own conserved currents and their integral forms are in *Stress–Energy Conservation Laws and the Field Action in Biquaternionic Form*; what is recorded here is the programme's application of the same theorems to its own field and source.

## The Stress Pseudotensor and the Fluid Reading

The 2009 paper reads its own second law as a momentum balance of a continuum. It introduces a **stress pseudotensor** for each half of the field,

$$
\sigma_{H,i\imath} = \kappa\,(\mathrm{Im}\,\rho)\,\delta_{i\imath} + (\mathrm{Re}\,\vec J)_l\,\epsilon_{i\imath l},
\qquad
\sigma_{E,i\imath} = -\,\kappa\,(\mathrm{Re}\,\rho)\,\delta_{i\imath} + (\mathrm{Im}\,\vec J)_l\,\epsilon_{i\imath l},
\qquad i,k,l = 1,2,3,
$$

where $\mathrm{Im}\,\rho = -c\rho_H$ and $\mathrm{Re}\,\vec J = Z\vec j_E$, so each entry is a product of one charge or current with the coupling $\kappa$ and no half power survives; in the source's normalisation the same object carries one extra constant factor, the one that links the two fields.

and writes the second law in the shape the momentum equation of a continuous medium has,

$$
\frac{\partial \sigma_{H,i\imath}}{\partial x_{\imath}} + F_{H,i} = \partial/\partial \tau \mathsf{P}_{H,i},
\qquad
\frac{\partial \sigma_{E,i\imath}}{\partial x_{\imath}} + F_{E,i} = \partial/\partial \tau \mathsf{P}_{E,i},
$$

with the density of mass forces $F_{H}$ the four-term half of the power–force biquaternion, a further resistance term when the scalar $a$ is present, and the momentum densities $\mathsf{P}_{H} = -\kappa\,\mathrm{Im}\,\vec J = \kappa\,\vec j_H$, $\mathsf{P}_{E} = \kappa\,\mathrm{Re}\,\vec J = \kappa Z\,\vec j_E$ as the second-law component form normalises them. With these entries each term of the momentum law is homogeneous: $\sigma$ carries the dimension of a squared field, its divergence and $\partial\Pi/\partial\tau$ that of a squared field over a length, and the force term the same. The object is a stress only up to the permittivity — a stress is a squared field multiplied by $\epsilon$ — and no $\epsilon$ appears in it, because its entries are built from the charges and currents rather than from the field strengths, whereas the energy density above does carry $\epsilon$. That asymmetry is the source's and is recorded, not repaired. The 2009 display prints a different coefficient on the right side, one of the discrepancies recorded in this article, and the corpus carries the second law's own normalization. Two structural features are worth recording, and they are the reason the object is called a *pseudotensor*.

The first is that it is **not symmetric**. The null term is symmetric, and the antisymmetric part is entirely the current term,

$$
\tfrac{1}{2}\left(\sigma_{H,i\imath} - \sigma_{H,\imath i}\right) = (\mathrm{Re}\,\vec J)_l\,\epsilon_{i\imath l},
$$

so the asymmetry is dual to a vector: the paper records only that the object is the analogue of the stress tensor of a liquid and that the traditional index symmetry $\sigma_{i\imath} \ne \sigma_{\imath i}$ fails, and the continuum-mechanics interpretation of the antisymmetric part is the corpus's — in a medium, an antisymmetric stress is the **torque (couple) density**, and a pseudotensor of this shape is the stress of a medium with couple stresses rather than of a simple fluid. The corpus's own electromagnetic stress–energy tensor, by contrast, is the *improved* one and is symmetric and traceless, so this object is not that tensor and cannot be obtained from it: it is a medium stress built from the charges and currents rather than from the field strengths, and the antisymmetric piece is what the improvement discards.

The second is that the trace is fixed by the charge, $\mathrm{tr}\,\sigma_{H} = 3\kappa\,\mathrm{Im}\,\rho = -3\kappa c\,\rho_H$, so the null term reads as a hydrostatic pressure proportional to the mass density — the pressure interpretation of a gravitational potential rather than a stress of the field.

**The coefficients are not carried.** The rewrite as a divergence is a *form*, and it does not reproduce the component form of the second law that the same paper prints a few sections earlier: recomputed term by term, the divergence form and the component form differ in the sign of the curl term and in the placement of $\kappa$, so no normalization of the two pseudotensors makes the displayed line an identity. What the corpus records is therefore the structure — a two-term medium stress, an antisymmetric piece dual to the electric current, a hydrostatic piece proportional to the mass density, and a momentum balance in continuum form — and not the coefficients, which is also the status of the force split it is built from.

## The Cauchy Problem and the Interaction as an Integral Equation

The programme's differential algebra gives it a solution theory that is shorter than the field's. Because the wave operator factorises, $\Box_\Phi = D_{-}D_{+} = D_{+}D_{-}$, the equation

$$
D_{\pm}K = G
$$

is solved by applying the conjugate bigradient to the source and convolving with the fundamental solution of the wave equation,

$$
K = D_{\mp}G * \theta_{\mathrm{pot}},
\qquad
\Box_\Phi\theta_{\mathrm{pot}} = \delta(\tau)\delta(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z),
$$

and with the **simple layer on the light cone** $\theta_{\mathrm{pot}} = (4\pi\|(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\|)^{-1}\delta(\tau - \|(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\|)$ the convolution vanishes at $\tau = 0$, which is what makes the Cauchy data separable. This is the programme's route to its Cauchy problem: the inverse of a *first-order* operator is another first-order operator applied to the scalar wave kernel, so no second-order Green tensor is needed for the bigradient equations themselves. For given charge–current and initial data the field is then an integral of the source over its past cone,

$$
4\pi\,\tilde F(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = -iD_{-}\!\int_{\|\vec y-(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\|\le \tau}\frac{\tilde J_{\Phi,\mathrm{eg}}(\tau-r,\vec y)}{r}\,dV(\vec y) + \tau^{-1}\!\int_{r=\tau}\!\tilde F_0\,dS - i\tau^{-1}\!\int_{r=\tau}\!\tilde J_{\Phi,\mathrm{eg}}(0,\vec y)\,dS,
\qquad r = \|\vec y-(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\|,
$$

which is the Kirchhoff formula of the scalar wave equation written for the biquaternion source; the layer and jump calculus behind the last two terms is that of *Distributions on Surfaces, Layers, and Jump Conditions*.

The interaction is treated the same way and becomes a **system of integral equations**. Applying the inversion to the second law gives, for the source of one field,

$$
\kappa\,\tilde J_{\Phi,\mathrm{eg}} = D_{+}\!\left\{H(\tau)\tilde Q_{\mathrm{pwf}} * \theta_{\mathrm{pot}}\right\} + \tilde Q_{\mathrm{pwf}}(0,\cdot) *_{x}\theta_{\mathrm{pot}} + \kappa\,D_{+}\!\left\{\tilde J_{\Phi,\mathrm{eg},0} *_{x}\theta_{\mathrm{pot}}\right\},
$$

with the convolution taken over the spatial variables only and $H$ the Heaviside function. The right side contains $\tilde J_{\Phi,\mathrm{eg}}$ itself, through the force $\tilde Q_{\mathrm{pwf}} = i\tilde J_{\Phi,\mathrm{eg}}\circ\tilde F_2$, so the equation is the integral form of the nonlinear second law and is solved by iteration; when one field dominates, the second field's equation is left out and the remaining one is linear in the weaker source, which is the form the programme's applications take. The corpus adds nothing here — the factorization $\Box_\Phi = D_{-}D_{+}$, the simple-layer kernel and the Kirchhoff formula are standard, and the corpus's own Cauchy and layer material is in the article just named — but the transfer is exact, and it shows that the programme's nonlinear law is an integral equation of the second kind rather than a new evolution equation.

## The Shock Waves of the Charge–Current Field

The charge–current field has its own shock waves, distinct from the field-strength shocks of *Shock Electromagnetic Waves*. The free-field system above is hyperbolic. In the source's interpretation its characteristic equation is read off the three-vector part, the scalar part entering as a constraint on the divergence, and is

$$
\jmath_t\left(\jmath_t^2 - c^2\|\vec u_{\mathrm{eg}}\|^2\right) = 0 :
$$

the two speeds ${\jmath}_t = \pm c\|\vec u_{\mathrm{eg}}\|$ and the **simple** null root ${\jmath}_t = 0$, so the stationary surfaces are characteristic and the characteristic cone is the same as Maxwell's. The source prints the equation as ${\jmath}_4(\jmath_4^2-\jmath_x^2-\jmath_y^2-\jmath_z^2)=0$ in the Hamiltonian-form paper it cites; the 2016 paper's restatement carries a squared time factor, which the corpus's recomputation does not support — the determinant of the $3\times3$ symbol ${\jmath}_t I + i[\vec u_{\mathrm{eg}}]_\times$ is exactly ${\jmath}_t(\jmath_t^2-\|\vec u_{\mathrm{eg}}\|^2)$, checked numerically, a simple root and not a double one. On a wave front $F_\tau$ with unit normal $\vec m$, the jump conditions of the system are

$$
[\rho]_{F_\tau} = \big(\vec m, [\vec J]_{F_\tau}\big),
\qquad
[\vec J]_{F_\tau} = \vec m\,[\rho]_{F_\tau} - i\,\vec m\times[\vec J]_{F_\tau} .
$$

The second condition fixed the tangential jumps; taking its inner product with $\vec m$ recovers the first, so the pair is consistent (checked numerically). The qualitative difference from the field is immediate. Dotting the second relation with $\vec m$ shows that the longitudinal part of the current jump equals the charge jump:

$$
\big(\vec m, [\vec J]_{F_\tau}\big) = [\rho]_{F_\tau}.
$$

Hence the **shocks of the charge–current field are generally not transverse** — they become transverse only when the charge jump vanishes, in which case the pair reduces to the transverse condition of the field. Field shocks are transverse, $\tilde J_{\Phi,\mathrm{eg}}$-field shocks need not be; the source states the contrast explicitly and the corpus's shock article now records it.

## The General Front Condition of the Biwave Equation

The two front systems above are specializations of one statement, and it is worth recording because it is the general theorem behind both. For an arbitrary bipotential $\tilde{Ξ}$ and source $\tilde Q_{\mathrm{bws}}$ of the biwave equation $\tilde\nabla_{\Phi,\pm}\tilde{Ξ} = \tilde Q_{\mathrm{bws}}$ — the equation the field strength and the charge–current field both satisfy — the layer calculus of *Distributions on Surfaces, Layers, and Jump Conditions* gives, for a field with a finite gap on a front $S$,

$$
\tilde\nabla_{\Phi,\pm}\tilde{Ξ} = \tilde\nabla_{\Phi,\pm}\tilde{Ξ} + (n_{i r'_t} + \vec w)\circ[\tilde{Ξ}]_S\,\delta_S ,
$$

with $n_{i r'_t}$ the normal's time component and $\vec w$ its spatial part, in the corpus's $i r'_t$ normalization that the introduction records as $D_{\pm}$ up to $i$ and a sign. On a non-characteristic front the normal is invertible and the jump vanishes. On a **characteristic** front, $n_{i r'_t}^2 + \|\vec w\|^2 = 0$, the normal is a zero divisor and $(n_{i r'_t} + \vec w)\circ[\tilde{Ξ}]_S = 0$ has nontrivial solutions. Writing $\vec m = \vec w/\|\vec w\|$ for the unit spatial normal and $[\tilde{Ξ}]_S = [k]_S + [\vec K]_S$ for the scalar and vector parts of the jump, it is the null relation

$$
[\tilde{Ξ}]_S = i\,\vec m\circ[\tilde{Ξ}]_S ,
\qquad\text{equivalently}\qquad
[k]_S = -i\,(\vec m, [\vec K]_S),
\quad
[\vec K]_S = i\,\vec m\,[k]_S + i\,[\vec m, [\vec K]_S].
$$

Two interpretations follow. A **pure-vector** bipotential, of which the dual field strength is the case, has $[k]_S = 0$, so the scalar relation forces $(\vec m, [\vec A]_S) = 0$ and the vector relation reduces to $[\vec A]_S = -i\,[\vec A]_S\times\vec m$: the jump is transverse and the null relation has one complex solution, the single complex amplitude of the two transverse polarisations — the same wave-front condition *Shock Electromagnetic Waves* derives. A bipotential with a **non-vanishing scalar part**, of which the charge–current field is the case, is generally longitudinal: the scalar jump is fixed by the longitudinal vector jump, the qualitative content of the section above. The source prints the null form with the sign of its operator $\vec\nabla_{+} = \partial/\partial \tau + i\nabla$; that operator differs from the $i r'_t$-normalized $\tilde\nabla_\Phi$ by the central factor $-i$, and the corpus states the relation in the $i r'_t$ normalization above, the sign verified in both articles.

## Longitudinal Fronts and Plane-Wave Spinors

The scalar field of the revision is not only the device that closes the system. In the programme it is also what makes the field's fronts and its plane waves longitudinal.

On the front of an EGM shock the jumps of the field satisfy, in the source's form,

$$
([\vec E]_{F_t},\vec m) = c\,[\alpha_2],
\qquad
([\vec H]_{F_t},\vec m) = c\,[\alpha_1],
$$

together with the two transverse relations. The normal (longitudinal) components of the electric and magnetic jumps are therefore exactly the jumps of the two real parts of the scalar field; when $[\alpha]=0$ both vanish and the fronts are transverse, which is the classical Maxwell case. The source reads this as the statement that the scalar field "describes the property of attraction–resistance of the EGM-field to the movement of external charges and currents", and the corpus keeps the name **attraction–resistance field** for it. This is the mirror of the $\tilde J_{\Phi,\mathrm{eg}}$-fronts: those are longitudinal when the charge jump is non-zero, and the field fronts are longitudinal when the scalar-field jump is non-zero.

At the level of smooth solutions the programme constructs the corresponding waves from scalar plane potentials. Take $\theta_{\mathrm{pot},j} = f(\upsilon_{\mathrm{phs}})$ with $\upsilon_{\mathrm{phs}} = (2\pi\vec\nu_\Phi,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) - \omega\tau$ and $\|2\pi\vec\nu_\Phi\| = \omega$, and $A = D_{-}\theta_{\mathrm{pot},j}$. The phase of the plane wave is $\upsilon_{\mathrm{phs}}$ and the potential is $\theta_{\mathrm{pot},j}$; neither is a rapidity, and the caret `pot` is kept for $\theta_{\mathrm{pot}}$ alone. The amplitude of $f$ is normalised so that the entries carry no half power of the medium; in the source's amplitude the entries below are larger by the square root of the permittivity. The four modes are

| Mode | Potential | $(\vec E,\vec\nu_\Phi)$ | $(\vec H,\vec\nu_\Phi)$ |
|---|---|---|---|
| Longitudinal magnetic | $f$ | $0$ | $-Z^{-1}\|\vec\nu_\Phi\|^2 \frac{df}{d\upsilon_{\mathrm{phs}}}$ |
| Longitudinal electric | $if$ | $\|\vec\nu_\Phi\|^2 \frac{df}{d\upsilon_{\mathrm{phs}}}$ | $0$ |
| Tesla's wave | $f \vec e_x$ | $-\omega k_1 \frac{df}{d\upsilon_{\mathrm{phs}}}$ | $0$ |
| Torsion wave | $if \vec e_x$ | $0$ | $-Z^{-1}\omega k_1 \frac{df}{d\upsilon_{\mathrm{phs}}}$ |

the first two being pure longitudinal electric and magnetic waves, and the last two the modes the source names after Etkin. Applying $D_{-}$ to the potential gives the field directly; the construction was checked, and the longitudinal properties of all four modes follow from it with residuals at machine precision, as do the exact components of the Tesla mode. The source attributes the physical longitudinal electromagnetic waves to Hvorostenko and to Etkin and offers the modes as their EGM explanation; the corpus records the construction and the attribution. One printed result does not reproduce: the torsion-mode components in the source disagree with the source's own construction in one sign and one omitted term, while the other three modes reproduce exactly, so a reader returning to the PDF should confirm that one line. The exact derived form is $A = \frac{df}{d\upsilon_{\mathrm{phs}}}(-k_1 - i\omega \vec e_x + k_3 \vec e_y - k_2 \vec e_z)$.

## The Programme's Empirical Claims

The programme's conclusion offers four consequences to be tested, and the corpus records them as claims, attributed and not endorsed.

- **Solenoidal electric field from rotating mass.** Constant rotating electric currents produce solenoidal magnetic fields; by the electric–magnetic symmetry of the model, rotating masses should produce solenoidal electric fields. The author offers this as an explanation of the Earth's electric axis — the solenoidal part of the Earth's electric field arising from the rotation of its mass — and expects the same for other planets. The same paper adds that, the Earth carrying a negative electric charge, its rotation is what produces the Earth's solenoidal magnetic field; the corpus records the clause with the bullet.
- **Orbital shift from the electromass force.** The Sun's electric field is said to exert an electromass force on the planets, shifting their orbits. This is the force term $D_2\times\vec j_H$ of the power–force biquaternion.
- **A comparison with cogravity.** The author compares the electromass force to the "cogravity" term that Matos and Tajmar added to the two-body Newtonian equations to account for the anomalous perihelion advance of Mercury, noting that the two forces are of the same form. The comparison is the author's; it is not a derivation of one from the other.
- **Chemical regularities.** The equations for the change of charges and currents and the energy–momentum transformation laws are said to be able to describe "some regularities of chemical reactions". No reaction, rate or selection rule is named, so this remains a programmatic sentence rather than a claim with content.

The 2019 paper states the claim in the author's own words: the model recovers the known gravitational, electric and magnetic forces, and thereby yields **new forces** which it offers as the targets for an experimental test. The two it names are the **gravielectric force** $\vec D_2\times\vec j_H$ (the electromass term of the bullet above) and the **resistance–attraction force** $\mathrm{Im}(\alpha\vec J)$, the term the scalar $\alpha$ field adds. The corpus records the identification and no more: neither term comes with a predicted magnitude, and the second depends on a field whose strength the model leaves free, so there is still nothing here for an experiment to falsify.

The corpus's standing objection applies with full force. A field identified with gravity must pass the equivalence-principle and torsion-balance tests that constrain any fifth force; the programme states no range and no independent coupling strength of its own — where it meets gravity it fixes the field constant as $\mu = 1/(4\pi G)$, a re-expression of Newton's constant rather than a prediction of it — so nothing is yet constrained and nothing is distinguished from the standard theory. A solenoidal electric field of the Earth, or an electromass orbital shift, would be a large effect if it existed; the absence of a quantitative prediction is the programme's principal weakness, and the 2009 revision shows that even its internal consistency was provisional.

The programme's later formulation goes further and reads the **monochromatic** solutions of its free charge–current field as elementary particles and atoms, classifying them by their density at the origin and placing them on the just-intonation musical scale as a periodic system. That construction is a separate body of material — it needs the Helmholtz factorisation of the free field rather than the interaction laws developed here — and it is recorded, developed and bounded in *Harmonic Elementary Particles and the Periodic System of Atoms*, with which this article shares only the charge–current biquaternion, the mutual complex gradients and the inertia law.

## Checks

1. **The field strength.** $\tilde F=i\vec E-c\vec B$ has vanishing scalar part and three complex vector components, and $\|\tilde F\|^2=\|\vec E\|^2+c^2\|\vec B\|^2$.
2. **The charge density.** $\rho=-i\,\mathrm{div}\tilde F=\rho_E/\epsilon-ic\rho_H$; $\rho_E/\epsilon=\mathrm{div}\,\vec E$ and $c\rho_H$ are both $\tilde F$ over a length, so no half power survives.
3. **The energy and flux.** $W=\tfrac{\epsilon}{2}\|\tilde F\|^2=\tfrac12(\epsilon\|\vec E\|^2+\mu\|\vec H\|^2)$ and $\vec P=\tfrac{c\epsilon}{2}i\tilde F\times\tilde F^*=c^{-1}\vec E\times\vec H$.
4. **The printed product.** $\tfrac12\bar{\tilde F}\circ\tilde F=-\tfrac12\|\tilde F\|^2+\tfrac12\bar{\tilde F}\times\tilde F=-\epsilon^{-1}W+i\epsilon^{-1}\vec P$: the vector part is as printed while the scalar part has the opposite sign, so the chain to $W+i\vec P$ does not close.
5. **The factorisation.** $D_-D_+=(\partial_\tau-i\nabla)(\partial_\tau+i\nabla)=\partial^2/\partial\tau^2-\Delta_\Phi=-\Box_\Phi$, and the other ordering gives the same.
6. **The first law.** $D_-\tilde J_{\Phi,\mathrm{eg}}=0$ splits into $\partial_\tau\rho+\mathrm{div}\vec J=0$ and $\vec\nabla_\Phi\rho+\partial_\tau\vec J-i\,\mathrm{rot}\vec J=0$, checked against the product expansion to $5\times10^{-16}$.
7. **The separate conservation.** The real and imaginary parts of the first law are $\partial_{r'_t}\rho_E+\mathrm{div}\vec j_E=0$ and $\partial_{r'_t}\rho_H+\mathrm{div}\vec j_H=0$, two conservation laws, so a free field cannot pass one charge into the other.
8. **The scalar second law.** With $M=0$, $\kappa D_-\tilde J_{\Phi,\mathrm{eg}}=i\tilde J_{\Phi,\mathrm{eg}}\circ\tilde F_2$ gives $(\vec E_2,\vec j_E)+(\vec H_2,\vec j_H)=0$ and $(\vec B_2,\vec j_E)-(\vec D_2,\vec j_H)=0$.
9. **The half-angle.** $\cosh\theta_{\mathrm{rap}}=\gamma$, $\sinh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}$ and $\theta_{\mathrm{src}}=\tfrac12\operatorname{artanh}v$ are what make $U$ reproduce $M_2=\gamma(M-v\,\vec u\cdot\vec F)$ and $\vec F_2=\vec F_\perp+\gamma(\vec F_\parallel-vM\vec u)$; read as a full rapidity the same formulas fail.
10. **The open source.** A four-vector with $M=0$ and $\vec F\neq0$ has $M_2=-\sinh\theta_{\mathrm{rap}}\,\vec u\cdot\vec F$, nonzero unless $\vec F\perp\vec u$; $M=0$ is therefore not a Lorentz-invariant condition.
11. **The integrability.** With the scalar part retained, $Z\,\mathrm{Sc}((\tilde\nabla_\Phi)^\natural\tilde J_\Phi)=-\Box_\Phi(ia)$, hence $\Box_\Phi a\propto M$; the only two scalar terms available are $\mathrm{grad}\,a$ and $-\partial_\tau a$.
12. **The static limit.** $\mu\,\mathrm{div}\vec H=-\rho_H$ with $\vec H=-\mathrm{grad}\,\xi_{\mathrm{scp}}$ gives $\Delta_\Phi\xi_{\mathrm{scp}}=\rho_H/\mu=4\pi\rho_{\mathrm{mass}}$ at $\mu=1/(4\pi)$; the Gaussian $\xi_{\mathrm{scp}}=-(M/r)\mathrm{erf}(r/\sqrt2\,\sigma)$ satisfies it, and the field law holds to $10^{-8}$.
13. **The pair interaction.** For purely electric sources the general pair term collapses to $\tilde\Sigma_{\Psi,kl}=\rho_k\rho_l-(\vec J_k,\vec J_l)$, the scalar pairing in the corpus's signs, with the vector part vanishing identically; with magnetic charge present the cancellation fails.
14. **The front jumps.** $[\rho]=(\vec m,[\vec J])$ and $[\vec J]=\vec m[\rho]-i\,\vec m\times[\vec J]$; dotting the second with $\vec m$ returns the first, so $(\vec m,[\vec J])=[\rho]$ and the shocks are transverse only when the charge jump vanishes.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the field's own split, and the projection read is the electric against the magnetic part.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The programme recorded here reads the field strength of the biquaternionic Maxwell equation as an electro-gravimagnetic field, under a hypothesis of its author: that magnetic charge density and gravitational mass density are the same thing. The interpretation gives the potential part of $\vec H$ to gravity and its solenoidal part to magnetism, and it is a hypothesis, not a consequence of the algebra. On that hypothesis the programme constructs a law structure: mutual complex gradients $D_{\pm} = \partial/\partial \tau \pm i\nabla$, which are the corpus gradient in the $i r'_t$ convention up to $i$ and a sign; field analogues of Newton's three laws, with a free field whose charges disperse, an interaction equation whose right side is the force from the other field, and a third law whose scalar part equates two power densities and is compared to Betti's reciprocity identity; a thermodynamic analogue for the current field with density $\mathcal{Q} = \tfrac{1}{2}\|\vec J\|^2$ and flux $\vec P_J = \tfrac{1}{2}i\,\vec J\times\vec J^*$, which in the free field becomes the decay $\partial/\partial \tau \mathcal{Q} = -\mathcal U$ with the source's asserted $\mathcal U \geq 0$; and a law of the single field, in which the sum of interacting fields is free and their interaction energy–momentum is the pairwise sum $\tilde Q_{\mathrm{id},k l} = \tfrac{1}{2}(\tilde F_{\imath}\circ\tilde F_l^* + \tilde F_l\circ\tilde F_{\imath}^*)$ (star = the source's conjugation $F^* = \bar f - \bar F$, the corpus's ${}^{*}$; the energy display's coefficient conjugate is a second use of the same symbol, and the two conventions must not be mixed). The 2009 revision moves that construction to the sources, $\tilde{\Sigma}_{\Psi,k l} = \tfrac{1}{2}(\tilde J_{\Phi,\mathrm{eg},k}\circ\tilde J_{\Phi,\mathrm{eg},l}^* + \tilde J_{\Phi,\mathrm{eg},l}\circ\tilde J_{\Phi,\mathrm{eg},k}^*)$, where for a purely electric charge and current the pair term collapses to the central scalar $\rho_{\imath}\rho_l - (\vec J_{\imath},\vec J_l)$, the Minkowski pairing of the two four-currents. The charge–current field also has shock waves, generally non-transverse, with the longitudinal current jump equal to the charge jump; and its solution theory is short — the first-order operator $D_{\pm}$ is inverted by $D_{\mp}$ followed by convolution with the simple layer on the light cone, and the interaction becomes a system of integral equations. The 2009 paper's continuum reading of the second law, with its non-symmetric stress pseudotensor whose antisymmetric part is dual to the electric current, is recorded with its structure but not with its coefficients, which do not close.

The 2017 paper completes the programme's relativistic treatment on the equation side. It proves the charges–currents interaction system invariant under the Poincaré–Lorentz group and derives the four-vector transformation of the charge–current and of the power–force biquaternion, from which the electric and gravimagnetic density and current formulae follow. The invariance is of the *equations* and is compatible with the non-invariance of the *closedness condition* recorded in the revision, since the two are statements about different objects; whether the invariance theorem is meant for the modified, open system the paper does not say, and the corpus leaves the question open. The same paper imposes the Lorentz condition on the potential rather than treating it as a choice of representative, a difference of logical role from the corpus's own Maxwell article that is recorded above and not resolved.

The corpus's relation to the programme is the same as to every external completion of the algebra: it can host the language, and it must state the cost. The identification of magnetic charge with gravitational mass is inserted, not forced. The model was revised by its author because the conservation law of a single source is not Lorentz invariant when fields interact; the revision, developed above, shows that the model's transformation law is the corpus's rotor with a half-rapidity angle, that the conservation law of an open source acquires the external power as its source term, and that the scalar field which repairs the integrability of the field equation obeys $\Box_\Phi a \propto M$. In the static limit the same field gives Poisson's equation for a Newtonian potential and fixes the field constant as $\mu = 1/(4\pi G)$, so the identification carries a sign (attraction) and a coupling expressed through Newton's constant; and the free field carries, beside the transverse Maxwell waves, longitudinal plane modes whose longitudinal components are the jumps of the scalar field. The programme's physical consequences remain qualitative. Nothing here distinguishes the programme from standard physics. It is recorded because the corpus's Maxwell article raises the question of what the dual field strength could mean, and this is the most developed answer that has been proposed.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde F = i\,\vec E - c\,\vec B$ | Field strength; the programme's field is the dual $-i\tilde F = \vec E + ic\vec B$ |
| $\tau = r'_{t}$ | Scaled time of the programme's convention |
| $\vec J = Z\,\vec j_E - i\,\vec j_H$ | Combined complex current |
| $\rho = \rho_E/\epsilon - i\,c\,\rho_H$ | Combined complex charge density |
| $\tilde J_{\Phi,\mathrm{eg}} = i\rho + \vec J$ | Charge–current biquaternion |
| $D_{\pm} = \partial/\partial \tau \pm i\nabla$ | Mutual complex gradients |
| $\Box_\Phi = D_{-}D_{+} = D_{+}D_{-}$ | Wave operator of the programme |
| $\tilde\nabla_\Phi = e_t\partial/\partial R_t + \sum_{\imath} \vec e_{\imath}\partial/\partial R_{\imath}$ | Corpus gradient ($D_{+} = i\tilde\nabla_\Phi$, $D_{-} = i(\tilde\nabla_\Phi)^{\natural}$) |
| $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= -D_{-}D_{+}$ | Corpus d'Alembertian (sign-convention difference) |
| $\tilde Q_{\mathrm{pwf}}$ | Power–force biquaternion of the programme |
| $W = \tfrac{1}{2}\|\tilde F\|^2$ | Energy density |
| $\vec P = \tfrac{1}{2}i\,\tilde F\times\tilde F^* = c^{-1}\vec E\times\vec H$ | Poynting vector |
| $\mathcal{Q} = \tfrac{1}{2}\|\vec J\|^2$ | Current-field energy density |
| $\vec P_J = \tfrac{1}{2}i\,\vec J\times\vec J^*$ | Current-field flux |
| $F^* = \bar f - \bar F$ | Source's conjugation (the corpus's ${}^{*}$); the fixed elements $f_1+iF_2$ are its $*$-unitary biquaternions |
| $\mathcal U$ | Free-field decay rate of $\mathcal{Q}$ (the source's $U$; $\partial/\partial \tau \mathcal{Q} = -\mathcal U$, $\mathcal U \geq 0$ asserted) |
| $\tilde Q_{\mathrm{id},k l}$ | Interaction energy–momentum of a pair of fields (from the field strengths) |
| $\tilde{\Sigma}_{\Psi,k l}$ | 2009 form of the same, from the charge–current biquaternions |
| $\sigma_{H,i\imath},\ \sigma_{E,i\imath}$ | Stress pseudotensors of the gravimagnetic and electric halves |
| $\theta_{\mathrm{pot}} = (4\pi\|(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\|)^{-1}\delta(\tau-\|(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\|)$ | Simple layer on the light cone, fundamental solution of $\Box_\Phi$ |
| $M, \vec F$ | Power density and force density (scalar and vector parts of $\tilde Q_{\mathrm{pwf}}$) |
| $U = \cosh\theta_{\mathrm{rap}} + i\sinh\theta_{\mathrm{rap}}\,\vec u$ | Boost biquaternion of the revision, $\theta_{\mathrm{rap}}$ the half-rapidity |
| $\gamma = 1/\sqrt{1-v^2}$ | Lorentz factor, $\cosh\theta_{\mathrm{rap}} = \gamma$, $\sinh\theta_{\mathrm{rap}} = \sinh\theta_{\mathrm{rap}}$ |
| $\tilde J_{\Phi,\mathrm{eg},2} = L\tilde J_{\Phi,\mathrm{eg}}L^{*}$, $\tilde Q_{\mathrm{pwf},2} = L\tilde Q_{\mathrm{pwf}}L^{*}$ | 2017 transformation of the charge–current and the power–force (four-vectors) |
| $\rho_2 = \gamma(\rho + v(\vec u,\vec J))$, $\vec J_2 = \vec J_{\perp} + \gamma(\vec J_{\parallel} + v\rho\vec u)$ | 2017 charge–current transformation ($\rho^2-\|\vec J\|^2$ preserved) |
| $\kappa$ | Single dimensional coupling constant of the interaction equation |
| $\rho_E, \rho_H$ | Electric and magnetic charge densities ($\rho_H \leftrightarrow$ mass density in the hypothesis) |
| $a(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ | Scalar resistance field of the 2009 revision (open system) |
| $\alpha = \alpha_1 + i\alpha_2 = i\,a_1/\epsilon + a_2/\mu$ | Attraction–resistance scalar field of the EGM strength (source's real weights $a_1, a_2$) |
| $G$ | Newton's gravitational constant (the source writes $\gamma$; $\mu = 1/(4\pi G)$ in the static limit) |
| $m_{D_{-}},\ q_{D_{-}}$ | Enclosed gravimagnetic mass and electric charge of a fixed volume |

## Further Reading

- L. A. Alexeyeva, "One Biquaternion Model of the Electro-Gravimagnetic Field. Field Analogues of Newton's Laws", arXiv:math-ph/0703034v1 (2007), the Russian original recorded here; it is Russian only and has no English arXiv version.
- L. A. Alexeyeva, "Biquaternions algebra and its applications by solving of some theoretical physics equations", *Clifford Analysis, Clifford Algebras and Their Applications* **7**(1) (2012) 19–39 (arXiv:1302.0523), for the differential algebra behind the programme: the bigradients, the generalized solutions of the biwave equation, and the general front condition of the biwave equation recorded in *The General Front Condition of the Biwave Equation*.
- L. A. Alexeyeva, "Newton's Laws for a Biquaternionic Model of the Electro-Gravimagnetic Field, Charges, Currents, and Their Interactions" (2009), for the finding that the charge–current conservation law is not Lorentz invariant under interaction, the scalar resistance field that repairs it, the source-level interaction energy, the stress pseudotensor and the Cauchy problem. The Russian journal version is *Hypercomplex Numbers in Geometry and Physics* **6**(1) (2009) 122–134; the English version is *Journal of Physical Mathematics* (2009), DOI 10.4303/jpm/S090604, reprinted as arXiv:1104.1483v1; the Russian-language preprint of the same work is arXiv:0904.3446v1. It is the English text that the corpus used, both Russian text layers being degraded.
- L. A. Alexeyeva, "Hamiltonian Form of the Maxwell Equations and Its Generalized Solutions", *Differential Equations* **39**(6) (2003) 807–816 (arXiv:0705.3153 is the Russian original), for the field strength, its retarded solution and the shock-inclusive Cauchy theory.
- L. A. Alexeyeva, "Relativistic Formulae for the Biquaternionic Model of Electro-Gravimagnetic Charges and Currents", *Journal of Modern Physics* **8** (2017) 1043–1052, for the Poincaré–Lorentz invariance of the charges–currents interaction equations, the transformation of the mutual bigradients (Lemma 5.1), and the four-vector transformation formulae for charge, current, active power and force; read together with the 2009 negative result, which it does not itself mention.
- L. A. Alexeyeva, "Biquaternionic Model of Electro-Gravimagnetic Field, Charges and Currents. Law of Inertia", *Journal of Modern Physics* **7** (2016) 435–444 (arXiv:1607.01268), for the static Newtonian limit, the attraction–resistance field, the longitudinal plane spinors and the spinor solutions of the free source.
- L. A. Alexeyeva, "Maxwell Equations, Their Hamiltonian and Biquaternionic Forms and Properties of Their Solutions", *Mathematical Journal* **16**(2) (2016) 90–103, for the same programme’s derivation of the $\alpha$-coupled system, the longitudinal plane-wave spinors and the objection to the classical Maxwell system (recorded in *Maxwell’s Equations in the Biquaternionic Formulation*).
- L. A. Alexeyeva, "Biquaternionic Model of Electro-Gravimagnetic Fields and Interactions", *Advances in Theoretical & Computational Physics* **2**(4) (2019) 1–5 (ISSN 2639-0108), for the equations-of-motion framing of the interaction and the five-term force list that names the gravielectric and the resistance–attraction forces.
- L. A. Alexeyeva, "Biquaternionic representation of harmonic elementary particles. Periodic system of atoms", *SSRG International Journal of Applied Physics* **6**(3) (2019) 73–80, doi:10.14445/23500301/IJAP-V6I3P112, for the programme's particle and atom interpretation — the monochromatic standing solutions, the pulsars and spinors, the "elementary hydrogen atom" and the musical periodic system. That interpretation is developed and bounded in *Harmonic Elementary Particles and the Periodic System of Atoms*, where the monochromatic sector's algebra is verified and the particle, atom and mass identifications are separated from it.
- L. A. Alexeyeva, "Ether and photons in biquaternionic presentation", *SSRG International Journal of Applied Physics* **7**(1) (2020) 96–101, doi:10.14445/23500301/IJAP-V7I1P114, for the programme's interpretation of the field itself — the ether naming and the field-primary interpretation of the postulate, the monochromatic photon equation on the field strength, the elementary photon, the free plane modes with their longitudinal and tensional content, light as a spectral cloud, and the claim that no pure gravitational waves exist. That interpretation is developed and assessed in *The Ether and Photons in the Electro-Gravimagnetic Programme*.
- C. J. de Matos and M. Tajmar, "Advance of Mercury Perihelion Explained by Cogravity" (2003), for the cogravity term to which the programme compares its electromass force.
- N. P. Hvorostenko, "Longitudinal electromagnetic waves", *News of Higher Education Institutions. Physics* (1992) no. 3, 24–29, and V. A. Etkin, "Longitudinal electromagnetic waves as a corollary of Maxwell's equations" (2007), for the observed longitudinal electromagnetic waves that the programme's plane modes are offered to explain.
- [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html), for the field strength, its retarded solution and the corpus's sign convention.
- [The Lorentz Force in Biquaternion Form](the-lorentz-force-in-biquaternion-form.html), for the power–force density biquaternion and the four-term force split.
- [Shock Electromagnetic Waves](shock-electromagnetic-waves.html), for the field-strength jump conditions and the charge–current shock conditions recorded there.
