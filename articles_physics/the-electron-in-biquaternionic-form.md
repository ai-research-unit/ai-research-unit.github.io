# __The Electron in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-electron-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

The electron is the object on which the relativistic quantum theory of this series is calibrated. It is the particle of Dirac's 1928 equation, the spin-$\tfrac{1}{2}$ field whose magnetic moment is measured to twelve significant figures, and the fermion whose two values of the chirality the Standard Model treats differently. In the biquaternion framework of these articles the electron is the **biquaternion Dirac field** $\tilde{Ξ}\in\mathbb{B}$: an element of the algebra whose two value parts satisfy the pair

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_{m_e}\tilde{Ξ}_{L}, \qquad (\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_{m_e}\tilde{Ξ}_{R},
$$

with $m = m_e$ the electron mass. At $m=0$ the pair splits into the two one-sided equations

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R} = 0, \qquad (\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 0,
$$

one equation per value of the chirality. Each part satisfies the Klein–Gordon equation $(\Box_\Phi - 4\pi^{2}\nu_{m_e}^{2})\tilde{Ξ}_{L,R} = 0$, with the $2\pi$ of the gradient restored. The algebra's real structure is the involution $\flat=-{}^{*}$ (*Algebra and Element Conventions*); it is a map of the algebra and not of a carrier, and it is not the mass term. Here $1/(2\pi\nu_{m_e})=\frac{1}{2\pi m_e}$ is the mass length.

A framework that reformulates known physics can be read in two very different ways. Read generously, every correct statement about the electron becomes a statement the framework "contains"; read carefully, most of those statements are properties of the Dirac equation that the framework merely transcribes, and the specific numbers attached to the electron must be inserted by hand. This article takes the second interpretation and asks a single question: **which properties of the electron are consequences of the biquaternion structure, which are consequences of the Dirac equation the framework contains, which are parameters inserted from outside, and which lie outside the framework altogether?**

The answer, stated plainly at the outset, is the following. The framework *forces* the electron's spin-$\tfrac{1}{2}$ representation content and its tree-level gyromagnetic factor $g=2$; it *contains* the decomposition by chirality, the mass term as the coefficient that relates the two value parts, and the Zitterbewegung with its scale; it *inserts* the mass $m_e$, the charge $e$, and the unit $\frac{1}{2\pi}$; and it does *not* contain the anomalous magnetic moment, the weak chiral coupling, or a derivation of the mass or charge values. The electron's data are not contained in either subspace, $\mathbb{B}_{\Psi}$ or $\mathbb{B}_{\Phi}$: its spin state, its current, and its Coulomb field are distributed across both, the operation that exchanges the two subspaces is the central $i$ (the rest-energy phase), and the algebra's real structure $\flat = -{}^{*}$ acts on the two sectors with opposite signs, while the mass term relates the two parts of the chirality.

A second, less comfortable point belongs in the introduction. Almost every statement the framework makes about "the electron" is a statement about a general structureless spin-$\tfrac{1}{2}$ field. The algebra does not single the electron out. Its mass, its charge, and the identity of its antiparticle are the inputs that make the general field into *this* field.

**The form of the writing.** Every equation below is an equation between elements of the algebra, and every operator is written as the act it performs. A one-sided action is written by position, $a\tilde Q$ and $\tilde Qb$; a two-sided action is written out, $\tilde Q\mapsto a\tilde Qb$; and an operator is named only where the operator itself is the subject of the sentence. The one display of the older formulation is kept in *$M_4(\mathbb{C})$ Axis-Free Representation*, §*Why the Pauli and the Gamma Displays Are Refused*, for the reader who wants the standard notation.

## The Electron as a Biquaternion Field

**The objects are named here and fixed elsewhere.** The algebra, its four units and its coefficient basis are *Algebra and Element Conventions*; the star, the involution $\flat$ and the two sectors are fixed there; the gradient, its quaternion conjugate and the d'Alembertian are *Operator and Calculus Conventions*; the complex coordinate and the metric of the material sector are *Frame and Metric Conventions*; the two-sided operators and their basis operators are *Matrix Representations Conventions*, and the one display in this article is the axis-free one. No formula of those objects is repeated here, and every use below is a use of the file named.

**The electron's data are carried by these objects.**

| Electron datum | Biquaternion object |
|---|---|
| The field | the element $\tilde{Ξ}\in\mathbb{B}$ |
| Free equation | $\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_{m_e}\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_{m_e}\tilde{Ξ}_{R}$ |
| Mass | the coefficient $m_e$ of the value-mixing pair |
| Charge | the signed coupling $-e$ in the covariant derivative (see below) |
| Spin state | the state $\tilde{Ϛ}_{\Psi}(\vec u)\in\mathbb{B}_{\Psi}$ along a declared unit direction $\vec u$ |
| Spin observables | Hermitian elements $\tilde H_\Psi= i \sum_{\imath\in\{x,y,z\}} h_{\imath}\vec e_{\imath}\in\mathbb{B}_{\Psi}$ |
| Conserved current | $\tilde{J}_{\Phi} = i\,j_0 e_t + \vec j\in\mathbb{B}_{\Phi}$, with $j_0\ge0$ |
| The two values | the parts $\tilde{Ξ}_{L}$ and $\tilde{Ξ}_{R}$, the two components of the pair; the value split is the pair's own only with the exchange on the right (§*The Two Values of the Chirality*) |

The placement of these objects already contains the article's main structural observation: the electron's state-like data (its spin) and its field-strength-like data (its Coulomb field) are $\mathbb{B}_{\Psi}$ objects, its current is an $\mathbb{B}_{\Phi}$ object, the algebra's real structure $\flat$ acts on the two sectors with opposite signs while the mass term relates the two parts of the value, and it is the rest-energy phase that rotates one sector into the other. There is no single sector of the algebra in which "the electron" lives.

## Mass: A Term the Framework Needs but Cannot Supply

The electron mass appears in the free equation as the coefficient of the value-mixing pair

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_{m_e}\tilde{Ξ}_{L}, \qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_{m_e}\tilde{Ξ}_{R} .
$$

Three statements are worth separating — how the mass relates the two parts of the value, how the algebra's real structure acts on the two sectors, and what phase the mass puts between the sectors — and a fourth, negative statement closes the section.

**It relates the two parts of the chirality.** The two parts of the field are the part of subscript $L$ and the part of subscript $R$, and the mass term joins them: without it, the electron would be two independent massless fields. The electron's mass is therefore represented, in the framework, as a term that relates the two parts, and this is the structural origin, in the biquaternion reading, of the fact that a field of one value alone cannot carry a mass — the scalar density pairs one value with the other and vanishes on a definite value. Left multiplication keeps the value of its operand, and a product takes the value of its right factor, so a left multiplication by one element of $\mathbb{B}$ never carries one value onto the other. The mass is such a left multiplication: it is a central coefficient and it keeps the value as well, and what it joins is the two parts. The pair is complex-linear in the field but not left-$\mathbb{B}$-linear, which is the precise sense in which the mass sits outside the action the algebra supplies of itself. The value is exchanged by a right multiplication perpendicular to the declared axis and by the coefficient conjugation, and those two moves are the ones the two-sided form of the equation uses.

**The real structure acts on the two sectors with opposite signs.** This is a derived form of the star's two sector signs. For an element $\tilde{Q} = \tilde{Q}_+ + \tilde{Q}_-$ with $\tilde{Q}_\pm\in\mathbb{B}_{\Psi}\cup\mathbb{B}_{\Phi}$ one has $\tilde{Q}_\pm^{*} = \pm\tilde{Q}_\pm$, hence

$$
\tilde{Q}^\flat = -\tilde{Q}^{*} = -\tilde{Q}_+ + \tilde{Q}_-,
$$

so $\flat$ acts as $-1$ on the $\mathbb{B}_{\Psi}$ part and $+1$ on the $\mathbb{B}_{\Phi}$ part. It **preserves** each sector and marks it with a sign: it is diagonal on the sector decomposition, not an exchange of the two sectors. This is a property of the algebra's real structure, not of the mass term.

**It is not the mass, though it has the shape of one.** An algebra-level coupling built on $\flat$ — the single-field equation $\tilde\nabla_\Phi F = mF^\flat$ on $F\in\mathbb{B}$ — is Majorana-shaped: because $\flat$ is antilinear, such a term pairs the field with its own conjugate and is not invariant under the continuous central phase, which is exactly how a Majorana pairing differs from an ordinary Dirac mass. But it is the wrong equation for the electron, not merely a differently written one: its central-phase plane waves sit on the spacelike locus rather than on the mass shell. The electron's mass must therefore break the central phase rather than being built from $\flat$, and in this article it does — it is the value-mixing pair, and $\flat$ is used only for conjugation. The operation that exchanges the two sectors is multiplication by the central $i$, $i\,\mathbb{B}_{\Psi} = \mathbb{B}_{\Phi}$.

**It sets the rate at which the two sectors rotate into one another.** Factoring the rest energy out of a free plane wave gives

$$
\exp\!\Big(-2\pi\,\nu_m\,i\,r'_{t}\Big)
= \cos\!\Big(2\pi\,\nu_m\,r'_{t}\Big)e_t - \sin\!\Big(2\pi\,\nu_m\,r'_{t}\Big)(ie_t),
$$

where the right-hand side uses only $i^2=-1$ and $e_t=1$: expanding the exponential, $\exp(-i\theta_{\mathrm{rst}})=e_t-i\theta_{\mathrm{rst}}e_t-\tfrac12\theta_{\mathrm{rst}}^2e_t+\cdots$ with $\theta_{\mathrm{rst}}=2\pi\nu_{m_e}r'_t$ and collecting the real and imaginary parts gives the cosine and the sine. Here $e_t\in\mathbb{B}_{\Psi}$ and $ie_t\in\mathbb{B}_{\Phi}$ (an imaginary scalar is anti-Hermitian). The rest-energy phase is central, and because $i\,\mathbb{B}_{\Psi} = \mathbb{B}_{\Phi}$ it is a rotation between the sectors at angular frequency $2\pi\nu_{m_e}$: it takes the $\mathbb{B}_{\Psi}$ direction $e_t$ toward the $\mathbb{B}_{\Phi}$ direction $ie_t$ and back. The mass sets this scale — the frequency is $2\pi\nu_{m_e}$ — through the mass shell. This is the sense in which the electron's mass, in the framework, *is* the rate of the rotation between the material and informational subspaces.

**What is not derived.** The value $m_e = 1.6698\times10^{-23}$, which in these units is the rest energy as well, is not a consequence of the algebra or of the equation; it is a parameter. The framework is scale-free until $m_e$ is supplied, and every electron scale below — the Compton length, the Zitterbewegung frequency — is set by the supplied value, not produced by the structure.

## Charge: A Coupling Constant in the Gradient

The free biquaternion Dirac equation contains no charge. Charge enters only through the coupling of the field to the four-potential $\tilde{A}_{\Phi} = i\,a'_t\,e_t + \vec A\in\mathbb{B}_{\Phi}$. In the intrinsic form this is the minimal substitution

$$
\tilde P_{\Phi} \to \tilde P_{\Phi} - e\tilde A_{\Phi}, \qquad\text{equivalently}\qquad p_{\imath} \to p_{\imath} - eA_{\imath},
$$

with $e$ the particle's charge; for the electron the signed charge is $-e$. The precise biquaternion form of this coupling is set out in the companion article *The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism*, which replaces $\tilde\nabla_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}$ by the covariant derivative $\tilde\nabla_{\mathrm{gco},\Phi}$ of *Operator and Calculus Conventions* and its conjugate $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}$, both carrying $+2\pi i\,e\tilde{A}_{\Phi}$, and derives the coupled equation

$$
\tilde\nabla_{\mathrm{gco},\Phi}\tilde{Ξ}_{R} = 2\pi\nu_{m_e}\tilde{Ξ}_{L}, \qquad
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_{m_e}\tilde{Ξ}_{R},
$$

and shows that it is exactly covariant in the massive case as well as the massless one, the central phase passing through the linear mass pair; the charge is therefore *represented* in the framework, not derived by it.

Four statements are worth separating.

**The conservation law is derived.** Given the equation, a four-current is conserved. The current is the material-sector element $\tilde{J}_{\Phi} = i\,j_0 e_t + \vec j$, with $j_0\ge0$, and its conservation is the vanishing of the scalar part of $(\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi}$, that is $\partial j_0/\partial r'_t + \vec\nabla_\Phi\cdot\vec j = 0$. That the electron's conserved current is a material-sector object is a structural consequence of the equation, not an added assumption. The bilinear itself is an element of the algebra: on the N-regular set $\tilde J_{\Phi}=\rho_{\mathrm{num}}\tilde V_{\Phi}=i(\tilde\Xi\tilde\Xi^{*})^{\natural}=i\bar{\tilde\Xi}\,\tilde\Xi^{\natural}$, the natural conjugate of the mirror bilinear, by the identity of [The Current Algebra](the-current-algebra.html). Conservation is settled on the plane-wave sectors and open on the cone: *The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism* shows the divergence test failing on its lightlike solution, for the bilinear and for its natural conjugate alike. The Hermitian current of [The Current Algebra](the-current-algebra.html), §*The Conserved Hermitian Current of the Pair*, is conserved on the one-sided massless solution and, for the pair, the two-part current — itself the element $i\bigl[(\tilde\Xi_R\tilde\Xi_R^{*})^{\natural}+\tilde\Xi_L\tilde\Xi_L^{*}\bigr]$ — while $\tilde J_\Phi$ of the sum is not. The older formulation's display is in *Matrix Representations Conventions*, §*The Clifford Structure*. No step of this article uses it: the conservation law just stated is all that the sections below need.

**The value and sign of the charge are inserted.** Nothing in the algebra fixes $e$, explains why charge is quantised, or explains why the electron and the proton have equal and opposite charge. The equation with $-e$ and the equation with $e = +e$ have the same form, related by $\tilde{A}_{\Phi}\to-\tilde{A}_{\Phi}$; the labelling of which branch is the electron is a convention. Charge conjugation makes this explicit: the equation admits a symmetry that exchanges the two frequency branches and reverses the sign of the current, and the operator that realises it is displayed in *Matrix Representations Conventions*, §*The $M_4(\mathbb{C})$ Pauli Representation*, §*The Sixteen Basis Operators in the Idempotent Frame*. The framework represents both signs of charge on the same footing.

**The electron's Coulomb field is an $\mathbb{B}_{\Psi}$ object.** For a point charge $e$ at rest the field-strength biquaternion is, from the companion article on Maxwell's equations,

$$
\tilde{F}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \frac{i\,e\,\vec u_x}{\epsilon\,\|(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\|^2},
$$

a purely imaginary vector, hence an element of the Hermitian subspace $\mathbb{B}_{\Psi}$, with $\vec u_x = (r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)/\|(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\|$ the radial unit vector. The electron's charge shows itself, in the framework, through a field in the informational sector, while its current lies in the material sector. The two faces of the same charge sit in opposite halves of the algebra.

**What is derived once the coupling is inserted.** The minimal substitution yields the magnetic coupling with the coefficient $1/2m_e$, and hence the sign relation $\vec\mu_e = -(e/m_e)\vec S$: the electron's magnetic moment is anti-parallel to its spin because its charge is negative. The magnitude, however, is dimensional and carries $e$ and $\frac{1}{2\pi}$.

## Situation in Case of a Chosen Axis

**This section is conditional.** One axis is chosen for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the display reads the electron's two values and the spin that the frame normalises by hand.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the equation above is an operator array and the mass is the off-diagonal entry that couples the two values. The spin comes from the axis and the two values are its two eigenspaces; neither is a new input.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Spin: Derived as a Representation, Normalised by Hand

The electron's spin is where the framework is strongest and where the distinction between derived and inserted is sharpest.

**Derived: the representation.** The algebra $\mathbb{B}\cong M_2(\mathbb{C})$ has a unique irreducible left action, on a complex space of dimension two, and the group of unit elements of the quaternionic norm is $SL(2,\mathbb{C})$, the double cover of the proper orthochronous Lorentz group (*Norm and Pairing Conventions*). A field in that space carries the representation $(\tfrac12,0)$; the field of this article splits by the chirality into two such parts and carries $(\tfrac12,0)\oplus(0,\tfrac12)$. In either case the spin is $\tfrac12$: a rotation by $2\pi$ acts as $-e_t$ on the two-dimensional space and as $+e_t$ on the four-vectors of $\mathbb{B}_{\Phi}$. The twofold, double-valued character of electron spin is therefore a consequence of where the field lives, not an independent postulate. The spin rotations are the real unit quaternions, forming $SU(2)$.

**Derived: the state and observable structure.** The electron's spin state along a declared unit direction $\vec u$ is the state $\tilde{Ϛ}_{\Psi}(\vec u)\in\mathbb{B}_{\Psi}$ of *Algebra and Element Conventions*, and its spin observables are the Hermitian elements $i \sum_{\imath\in\{x,y,z\}} h_{\imath}\vec e_{\imath}\in\mathbb{B}_{\Psi}$.  With the Born pairing of *Norm and Pairing Conventions* the state along $\vec u$ returns the weight $n_{\jmath} h_{\jmath}$ on $\tilde H_\Psi= i\sum_{\imath\in\{x,y,z\}} h_{\imath}\vec e_{\imath}$; in particular the state along $\vec e_z$ returns $1$ on $i\vec e_z$ and $0$ on $i\vec e_x$, the values the spin along $z$ requires.
**Inserted: the magnitude.** The spin element is $\tilde S_{\Psi,k} =\frac{1}{4\pi}(i\vec e_{\imath})$. The element $i\vec e_{\imath}$ is Hermitian and squares to $+e_t$, so it is the algebra's spin component and has the two eigenvalues $\pm1$. The factor $\frac{1}{4\pi}$ is a normalisation, not a prediction: the algebra fixes that spin is two-valued and that its observables close under $SU(2)$, but it does not fix the unit in which spin is measured. The number $\tfrac{1}{2}$ in "spin-$\tfrac{1}{2}$" is algebra; the number $\frac{1}{2\pi}$ is physics inserted from outside.

## The Dirac Description of the Electron

The electron's relativistic dynamics is the chirality pair $\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_{m_e}\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_{m_e}\tilde{Ξ}_{R}$. The plane-wave solutions are computed in the companion solutions article, in the algebra's own objects. They come in two branches at each momentum, the positive-frequency $w^{(r)}(\vec p)\exp\!\big(-2\pi i\,(E\,r'_t-\vec p\cdot\vec r)\big)$ and the negative-frequency $v^{(r)}(\vec p)\exp\!\big(+2\pi i\,(E\,r'_t-\vec p\cdot\vec r)\big)$, with $\vec r = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$, $E = +\sqrt{\vec p^2 + m_e^2}$ and $r$ the spin label. Together they span a complex space of dimension four, one pair for each value of the chirality; the dimension two of each pair is the dimension of the irreducible action, and the count is the count of the two values. The spin sums, normalisations, and bilinears are constructed in the companion solutions article and are not repeated here.

**A note on the wave biquaternion.** The mass-shell condition is written in the corpus convention, in which the four-wavevector has the imaginary time component of the $i r'_t$ convention,

$$
\tilde\Upsilon_{\Phi} = i\,\omega\,e_t + 2\pi\vec\nu_\Phi, \qquad
\langle\tilde\Upsilon_{\Phi}\rangle_{\natural} = \tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural} = -\omega^{2} + 4\pi^{2}\nu_{\Phi}^{2} = -4\pi^{2}\nu_{m_e}^{2},
$$

with $\vec\nu_\Phi^2$ the Euclidean square $\nu_{x}^2+\nu_{y}^2+\nu_{z}^2$, which is what the norm of a vector part produces. This is $E^2 = \vec p^2 + m_e^2$ under $E =f_{\mathrm{frq}}$, $\vec p =h\,\vec\nu_\Phi$, and it is the form used by the companion solutions article and by the parent Dirac article. Here $\nu_{\Phi}=p$ is the momentum wave number.

**Antiparticle.** The two frequency branches are exchanged by charge conjugation, and in the quantized interpretation the negative-frequency branch describes the positron. The framework represents the electron and the positron on the same algebraic footing; which branch is called the electron is fixed by the charge convention of the previous section, not by the algebra.

## Gyromagnetic Ratio: The One Quantitative Number the Equation Predicts

The Dirac description yields one celebrated number. Carrying the biquaternion Dirac equation to the non-relativistic regime — the computation is performed in the companion solutions article and its exercise — eliminates the small part and leaves the Pauli equation with the spin term. That term is the Hermitian element

$$
-\frac{e}{4\pi\nu_{m_e}}\,i\,\vec B \in \mathbb{B}_{\Psi} .
$$

Writing the coupling as $-\vec\mu\cdot\vec B$ identifies $\vec\mu = (e/m_e)\vec S$, with the spin components $\tilde S_{\Psi,k} =\frac{1}{4\pi}i\vec e_{\imath}$, which is $\vec\mu = g\,(e/2m_e)\vec S$ with

$$
g = 2 .
$$

The coefficient $1/2m_e$ is produced by the elimination, not put in by hand: this is Dirac's tree-level prediction, here a property of the biquaternionic mass term. For the electron the signed charge is $-e$, so

$$
\boxed{\;\vec\mu_e = -\frac{e}{m_e}\vec S = -g\,\frac{e}{2m_e}\vec S, \qquad g = 2\;},
$$

of magnitude one Bohr magneton $\mu_B = e\dfrac{1}{4\pi\nu_{m_e}}$ when $\vec S$ is aligned with $\vec B$.

Two qualifications belong with the result. First, the derivation is the standard Dirac one, transcribed; the biquaternion form supplies the compact notation and the sector interpretation of the spin coupling as an $\mathbb{B}_{\Psi}$ observable, not an independent derivation. Second, $g=2$ is not an electron-specific number: it holds for any structureless spin-$\tfrac{1}{2}$ field, so it distinguishes the electron from a spin-1 particle but not from a muon.

**Outside the framework: the anomaly.** The measured value is $g/2 = 1.00115965218$, i.e. $a = (g-2)/2 = 1.159652\times10^{-3}$, close to the one-loop Schwinger value $a \approx \alpha_u = 1.161410\times10^{-3}$. This is a radiative correction of quantum electrodynamics; it lies outside the classical equation treated here, and the framework does not contain it. The tree-level $g=2$ is the whole of what the equation supplies.

## Zitterbewegung: The Scale of the Mass, Not a Mark of a Sector

The electron is the particle on which the Zitterbewegung was found. In the framework's own terms, the trembling is the interference of the two frequency branches, with angular frequency $2\cdot2\pi\nu_t^{\prime}$ and amplitude of order $\dfrac{1}{4\pi\nu_{m_e}}$. For the electron at rest these are

$$
\omega_Z = 2\cdot2\pi\nu_{m_e} = 2.098\times10^{-22},
\qquad \frac{1}{4\pi\nu_{m_e}} = 4.7663\times10^{21},
$$

half of one radian of the mass phase, $9.5326\times10^{21}$. These are the standard values, reconfirmed numerically in the companion article on the Zitterbewegung. Here $\nu_t^{\prime}=E$ is the energy length.

The framework's temptation is to read the trembling as the observable face of the complexification — positive- and negative-energy branches being the two sectors. The companion article tests that identification and refutes it. The energy sign is the sign of the eigenvalue of a Hamiltonian whose terms multiply the field on the right, through the action $\tilde Q\mapsto i\tilde Q\vec e_x$, and no element of $\mathbb{B}$ does that by left multiplication, while the sectors are the two signs of the star. The two are also splits of different objects: a family of solutions and the values it takes. What survives is a relation of scale and phase: at rest the trembling frequency is exactly twice the rest-energy sector-rotation frequency $2\pi\nu_{m_e}$, because the trembling phase is the square of the free-evolution phase. For the electron this means that its rest energy sets both the rate at which the sectors rotate into one another and the frequency of the trembling, without the trembling being an informational-sector effect.

**The period, and what it does not settle.** The frequency has a reciprocal, and the corpus does not print it: $\tau_\zeta=2\pi/\omega_Z=1/(2\nu_{m_e})=2.9944\times10^{22}$ Planck times (laboratory quotation $4.0466\times10^{-21}$ s), the time in which a circulation of radius $\frac{1}{4\pi\nu_{m_e}}$ at the limiting speed closes. That the number is $2\pi/\omega_Z$ is arithmetic. That there is a period, and therefore a motion that returns, is a reading — it is taken up as a hypothesis and not as a result in [The Electron Clock as a Literal Object](the-electron-clock-as-a-literal-object.html), and the result above stands against it unchanged: the trembling is not a sector effect. What that article adds is only that a frequency whose amplitude and frequency multiply to one is the frequency of a path of known radius, and it pays for the addition with the magnetic moment, which a charge loop at that radius reproduces only to a factor of two.

## The Two Values of the Chirality

The chirality of the electron field is the subscript of the element, and it takes two values. The field is written

$$
\tilde{Ξ} = \tilde{Ξ}_{L} + \tilde{Ξ}_{R},
$$

where $\tilde{Ξ}_{L}$ is the part of value $L$ and $\tilde{Ξ}_{R}$ the part of value $R$; only the zero element carries both. Each part is carried by a complex space of dimension two, and the pair is what the Standard Model calls the left-handed and the right-handed halves of the field.

Two facts about products carry the whole structure, and they are stated in words because that is all they are. **Left multiplication keeps the value**: for every element $a$, the product $a\tilde{Ξ}_{L}$ has value $L$ and $a\tilde{Ξ}_{R}$ has value $R$. **A product takes the value of its right factor**: when the factor on the right carries a value, so does the product, and it is that value. Two consequences follow at once. The massless pair splits into one equation per value, because each of the two one-sided equations above carries a single value through. And the mass term is the only term that relates them — the same statement as the value-mixing of the mass section, read from the other side.

**The pair and the values.** The two subscripts of the pair name the two components, not the two values, and the value reading of the display needs one factor. The gradient and the mass both multiply on the left, and left multiplication keeps the value, so the pair as displayed in §*The Dirac Description of the Electron* has no nonzero solution in which $\tilde\Xi_L$ and $\tilde\Xi_R$ lie in the two values (the eight-by-four system has smallest singular value $1.63$ at $\vec\nu=(0.3,0.2,-0.1)$, $\nu_{m_e}=1.3$). The display in which the letters do name the values carries the exchange on the right,
$$
\tilde\nabla_\Phi\tilde\Xi_{R}=2\pi\nu_{m_e}\,\tilde\Xi_{L}\,i\vec v,\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=2\pi\nu_{m_e}\,\tilde\Xi_{R}\,i\vec v,
$$
with $\vec v$ a unit real vector transverse to the declared axis; right multiplication by $i\vec v$ reverses the value and squares to $+e_t$. With it the two parts lie in the two values and the system has a two-complex-dimensional solution space at the tested momentum (smallest singular value zero). The two displays are one equation, the right factor being the direction; the derivation is [The Free Dirac Equation in Biquaternionic Form](the-free-dirac-equation-in-biquaternionic-form.html), §*The Massive Case*.

**Derived.** The two-value structure is a consequence of the representation: the field is the direct sum of the two inequivalent two-dimensional representations of $SL(2,\mathbb{C})$, and the mass term is the unique Lorentz-invariant coupling between them. For a massless electron the value of the chirality coincides with helicity, so the two branches become the two definite chiralities. This is a genuine structural consequence of the algebra and of the equation.

**Represented, not derived: the weak chiral coupling.** In the Standard Model the electron couples to the weak interaction through its left-handed part only. The framework contains the decomposition by chirality, so it has the vocabulary for this, but it does not select the coupling: nothing in $\mathbb{B}$ or in the Dirac equation says that one value couples and the other does not. The $V-A$ structure is an input here — the framework's own algebra does not select it. In the primordial model, the weak interaction's chiral coupling is carried below $M_{\mathrm{VR}}$ by $\mathrm{SU}(2)_R$ on the right index of the stage doublet and by $\mathrm{SU}(2)_L$ under the separate chiral assumption, rather than by an action of $\mathbb{B}$.

**Caution: the values of the chirality are not the two sectors.** The decomposition by chirality is a decomposition of the element by a subscript; the sector decomposition is a decomposition of the algebra by the star. The Zitterbewegung article reaches the same distinction from the other side when it rejects the identification of the energy branches with $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ and names the chirality as the candidate for the interference structure. The two decompositions share nothing: a statement about one is not a statement about the other.

## Derived, Represented, Outside: An Accounting

| Feature of the electron | Status in the framework | Where it comes from |
|---|---|---|
| Spin-$\tfrac{1}{2}$ representation content | Derived | $\mathbb{B}\cong M_2(\mathbb{C})$, unique irreducible action on a space of dimension two; $SL(2,\mathbb{C})$ double cover |
| Spin states, observables, expectation values | Derived | the state of $\mathbb{B}_{\Psi}$ and the Born pairing of *Norm and Pairing Conventions* |
| Spin magnitude $\frac{1}{4\pi}$ | Represented | normalisation of $\tilde S_{\Psi,k} =\frac{1}{4\pi}i\vec e_{\imath}$ |
| Tree-level $g=2$, $\vec\mu_e = -(e/m_e)\vec S$ | Derived (conditional) | $1/2m_e$ coefficient from the mass term plus minimal coupling |
| Conservation of the current, $\tilde{J}_{\Phi}\in\mathbb{B}_{\Phi}$ | Derived | the law $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi}) = 0$; the bilinear itself is the older display's, in *Matrix Representations Conventions*, §*The Clifford Structure* |
| Coulomb field $\tilde{F}\in\mathbb{B}_{\Psi}$ | Derived (from Maxwell) | point-charge solution; purely imaginary vector |
| Mass term couples the two values | Derived | the two-value split; the pair |
| Rest-energy phase rotates sectors at $2\pi\nu_{m_e}$ | Derived | $\exp(-i\theta_{\mathrm{rst}}) = \cos\theta_{\mathrm{rst}}\,e_t - \sin\theta_{\mathrm{rst}}\,(ie_t)$ |
| Zitterbewegung frequency and amplitude | Derived | two-branch interference; $2\cdot2\pi\nu_t^{\prime}$, $\dfrac{1}{4\pi\nu_{m_e}}$ |
| Mass value $m_e$ | Represented | parameter of the equation |
| Charge value $e$, sign convention, quantisation | Represented | minimal coupling; no derivation in the framework |
| Electron/positron labelling | Represented | charge convention; charge conjugation is a symmetry |
| Anomalous moment $a=(g-2)/2$ | Outside | radiative QED correction |
| Weak $V-A$ chiral coupling | Outside | Standard Model input |
| Quantization of the field | Partly outside | a transcription to the algebra exists; the operator-valued field is open |
| Anything that would distinguish the electron from another spin-$\tfrac{1}{2}$ field | Outside | the algebra contains no such discriminator |

## The Gaps, Named

Two gaps are structural and cannot be closed by better notation: the mass value and the charge value are inputs, and the anomaly is outside the classical equation. Three further gaps belong to the programme rather than to this article. **Quantization** has been carried out at the level of the algebra, but the $\mathbb{B}$-intrinsic form — the operator-valued biquaternion field, its Lagrangian, its Fock space, and the embedding of the fermionic $\mathbb{Z}/2$ grading in $\mathbb{B}$ — remains open, so the electron as a quantum field is only partly inside the framework. **Empirical contact** is absent: nothing here distinguishes the framework from standard relativistic quantum physics for the electron. And the framework is **not electron-specific**: it represents the electron, the muon, and any other structureless spin-$\tfrac{1}{2}$ field by the same objects, with no reason in the algebra to prefer one mass or charge over another. These are labelled gaps, not a closed account.

## Summary

The electron is the biquaternion Dirac field $\tilde{Ξ}\in\mathbb{B}$: one element whose two value parts satisfy the pair $\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_{m_e}\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_{m_e}\tilde{Ξ}_{R}$. The mass is the coefficient of the coupling of the two values; the algebra's real structure $\flat={}-{}^{*}$ acts on the two sectors with opposite signs; and the rest-energy phase $\exp(-i\theta_{\mathrm{rst}}) = \cos(2\pi\nu_{m_e}r'_t)e_t - \sin(2\pi\nu_{m_e}r'_t)(ie_t)$ rotates the two sectors into one another at $ck_{m_e}$. The charge is inserted at the gradient by minimal coupling, which for the linear mass pair is exactly covariant; the conserved current then lies in $\mathbb{B}_{\Phi}$, while the static Coulomb field of a point charge is a purely imaginary vector and lies in $\mathbb{B}_{\Psi}$.

The framework derives the electron's spin-$\tfrac{1}{2}$ representation content from the unique irreducible action of $\mathbb{B}\cong M_2(\mathbb{C})$ on a complex space of dimension two, and the spin state and observable structure from the state of $\mathbb{B}_{\Psi}$ with the Born pairing; the magnitude $\frac{1}{4\pi}$ is a normalisation. It derives the tree-level gyromagnetic factor $g=2$ from the $1/2m_e$ coefficient produced by eliminating the small part, giving $\vec\mu_e = -(e/m_e)\vec S$ and one Bohr magneton $\mu_B = e\dfrac{1}{4\pi\nu_{m_e}}$; the anomalous part $a\approx\alpha_u$ is outside the equation. It reproduces the Zitterbewegung at $\omega_Z = 2k_{m_e} = 2.098\times10^{-22}$ and amplitude $\frac{1}{4\pi \,m_{e}}=4.7663\times10^{21}$, and the companion article's test shows the trembling is the second harmonic of the sector rotation, not a mark of either sector. It contains the two values of the chirality and the mass term as the value-mixing coupling, but not the weak $V-A$ coupling of the left-handed electron.

The electron's data are not confined to either sector: state-like and field-strength-like data are $\mathbb{B}_{\Psi}$, current is $\mathbb{B}_{\Phi}$, the real structure $\flat$ acts on the two sectors with opposite signs while the mass term couples the two chirality values, and the rest-energy phase rotates the sectors into one another. What the framework cannot supply is the electron's mass, its charge, its anomalous moment, its empirical test, and any reason to single it out among spin-$\tfrac{1}{2}$ fields. Those are the labelled gaps, and they are not closed by the notation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Q_t=i q'_t$, $Q_{\imath}=x,y,z$ | Coordinates; $r'_t$ the real time of the material sector |
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | The four units of the coefficient basis |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\natural$, $\bar{\cdot}$, ${}^{*}$ | Quaternion, complex, Hermitian conjugations |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | Anti-Hermitian (material) and Hermitian (informational) subspaces |
| $\mathbb{B}_{H}$ | Real quaternion subspace |
| $\tilde\nabla_\Phi$ | Biquaternionic gradient, of *Operator and Calculus Conventions* |
| $\Box_\Phi$ | The central d'Alembertian, material reading |
| $\tilde{Ξ}$ | Biquaternion Dirac field |
| $\tilde{Ξ}_{L}$, $\tilde{Ξ}_{R}$ | The parts of the field of value $L$ and of value $R$ |
| $\tilde{Q}^\flat = -\tilde{Q}^{*}$ | The algebra's real structure (not the mass term) |
| $\tilde{Ϛ}_{\Psi}(\vec u)$ | Spin state along a declared unit direction, in $\mathbb{B}_{\Psi}$ |
| $\mathrm{Sc}$, $\mathrm{Vect}$ | Scalar and vector parts of an algebra element |
| $\langle\tilde Q\rangle_\natural = \tilde Q\tilde Q^\natural$ | Quaternionic norm |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Trace pairing, read as $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ at normalisation |
| $\tilde{J}_{\Phi} = i\,j_0 e_t + \vec j$ | Conserved four-current, in $\mathbb{B}_{\Phi}$ |
| $\tilde{F} = ie\vec u_x/(\epsilon\|(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\|^2)$ | Coulomb field of a point charge, in $\mathbb{B}_{\Psi}$; $\vec u_x$ the radial unit vector |
| $\tilde\Upsilon_{\Phi} = i\,\omega\,e_t + 2\pi\vec\nu_\Phi$ | Four-wavevector |
| $\varepsilon=(1,-1,-1,-1)$ | Sign weights of the $\mathbb{B}_{\Phi}$ frame |
| $m_e$, $e$, $\frac{1}{2\pi}$ | Electron mass, elementary charge, the action of one radian of phase |
| $g$, $\mu_B = e\dfrac{1}{4\pi\nu_{m_e}}$ | Gyromagnetic factor; Bohr magneton |
| $\chi=i\tilde{Ζ}_{\mathrm{ad}}$, $\Gamma = -iR_{\mathrm{axf},\vec e_z}$ | Central value grading and its representative |
| $L_a$, $R_b$, $T_{a,b}=L_aR_b$ | Left and right multiplication and their basis operator |
| $C = -iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_z}$ | Charge-conjugation basis operator |

## Further Reading

- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- P. A. M. Dirac, "The quantum theory of the electron," *Proceedings of the Royal Society A* **117** (1928) 610–624, for the original Dirac equation and the prediction $g=2$.
- P. A. M. Dirac, *The Principles of Quantum Mechanics* (Oxford, 1930), for the velocity operator and the spin-$\tfrac{1}{2}$ formalism.
- J. D. Bjorken and S. D. Drell, *Relativistic Quantum Mechanics* (McGraw-Hill, 1964), for the standard treatment of the electron, its current, and its magnetic moment.
- J. J. Sakurai, *Advanced Quantum Mechanics* (Addison-Wesley, 1967), for the non-relativistic limit, the Darwin term, and the Zitterbewegung.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the two-component spinor calculus and the Weyl spinors.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the spacetime-algebra account of the Dirac electron.
- CODATA Task Group on Fundamental Constants, *CODATA recommended values of the fundamental physical constants* (2018), for $m_e$, $e$, $\frac{1}{2\pi}$, and the measured electron magnetic moment.
- The companion articles of this series: [The Free Dirac Equation in Biquaternionic Form](the-free-dirac-equation-in-biquaternionic-form.html), [The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit](the-dirac-equation-in-biquaternionic-form-solutions-and-the-non-relativistic-limit.html), [The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism](the-minimal-coupling-in-biquaternionic-form.html), §*Zitterbewegung, and the Two Frequencies* of *The Current Algebra of Electrodynamics: The Vector, the Axial and the Charge in the Polar Chart*, [Spin-1/2 Quantum Physics in Biquaternionic Form](spin-1-2-quantum-physics-in-biquaternionic-form.html), [Four-Vectors and the Interval](four-vectors-and-the-interval.html), and [States, Observables and the Born Weight](states-observables-and-the-born-weight.html).
