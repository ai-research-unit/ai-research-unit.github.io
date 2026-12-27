# __The Two Sectors: The Hermitian Split and the Four Bridges__

----> <a href="../articles_physics_simplified/the-two-sectors-the-hermitian-split-and-the-four-bridges_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion algebra splits into the eigenspaces of Hermitian conjugation,

$$
\mathbb{B}=\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi},\qquad
\mathbb{B}_{\Psi}\cup\mathbb{B}_{\Phi}=\{\tilde Q:\tilde Q^{*}=\pm\tilde Q\},
$$

and the two summands are the material and the informational sectors of the framework. The preceding articles give each sector its physics. This one asks the question that neither of them owns: which operations of the algebra couple the two sectors, and which do not.

The answer has two halves. The **conjugations** — the identity, coefficient conjugation, quaternion conjugation and Hermitian conjugation — never cross the split, and neither does any congruence. A small set of operations that are not conjugations couples the two sectors: the norm square, multiplication by the central $i$, the action of a Hermitian rotor, and the off-sector scalar part. The first half is rigidity and the second is coupling, and the two are not in tension. They are statements about different classes of operation.

The article is a catalogue in the genre of the subspace and obstruction catalogues. Every entry is owned by a mathematics article, linked in the table below, and the entry records the kind of the bridge and its boundary. The article owns no theorem and derives no dynamics.

## The Results It Uses

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| The sectors as the eigenspaces of Hermitian conjugation, their bases and dimensions | [The Hermitian Subspace and the Anti-Hermitian Subspace](../articles_maths/the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| The four conjugations as a Klein four-group, their commutativity and their fixed spaces | [The Four Conjugations](../articles_maths/the-four-conjugations.html) |
| The norm, its multiplicativity and the identity $\tilde Q^{\natural}\tilde Q=\langle\tilde Q\rangle_{\natural}e_t$ | [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html) |
| The four general products and their behaviour on the sectors | [The Plain Bilinear Product](../articles_maths/the-plain-bilinear-product.html), [The Hermitian Subspace and the Anti-Hermitian Subspace](../articles_maths/the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| The two-sided operator by a Hermitian rotor and the adjoint action | [Biquaternion Rotations and Lorentz Transformations](../articles_maths/biquaternion-rotations-and-lorentz-transformations.html) |

## The Split

### The Two Eigenspaces

Every biquaternion decomposes uniquely into a Hermitian and an anti-Hermitian part:

$$
\tilde Q=\tilde Q_\Psi+\tilde Q_\Phi,\qquad
\tilde Q_\Psi=\tfrac12(\tilde Q+\tilde Q^{*})\in\mathbb{B}_{\Psi},\qquad
\tilde Q_\Phi=\tfrac12(\tilde Q-\tilde Q^{*})\in\mathbb{B}_{\Phi} .
$$

With $\tilde Q=z_0e_t+z_1\vec e_x+z_2\vec e_y+z_3\vec e_z$, the condition $\tilde Q^{*}=\tilde Q$ reads $z_0=\bar z_0$ and $z_{\imath}=-\bar z_{\imath}$: a real scalar and three imaginary vector coefficients. The informational sector therefore has the real basis $\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$, and the material sector, with the opposite signs, has $\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$. Each is four-real-dimensional.

Two properties of the split are used throughout.

- **It is a real subspace, not a complex one.** The sector $\mathbb{B}_{\Psi}$ is closed under real linear combinations but not under multiplication by $i$: the element $i\vec e_x$ is Hermitian, and $i(i\vec e_x)=-\vec e_x$ is anti-Hermitian. Multiplication by $i$ exchanges the sectors, and no nontrivial complex subspace lies inside one of them.
- **It is not an ideal decomposition.** The product of two material elements need not be material. For $\tilde{R}_{\Phi,k}=i r'_{t,\imath}e_t+\vec v_{\imath}$ with real $r'_{t,\imath}$ and real $\vec v_{\imath}$,

$$
\tilde{R}_{\Phi,1}\tilde{R}_{\Phi,2}=\bigl(-r'_{t,1}r'_{t,2}-(\vec v_1,\vec v_2)\bigr)e_t
+i\bigl(r'_{t,1}\vec v_2+r'_{t,2}\vec v_1\bigr)+\vec v_1\times\vec v_2 .
$$

The first two terms are Hermitian and the last is anti-Hermitian, so the product has a Hermitian part and an anti-Hermitian part; it lies in a sector only when one of them vanishes, and in general it lies in neither. The split is a decomposition of the space, not of the algebra.

The second property is the reason the coupling question exists. If the sectors were ideals, every product would stay in its sector and there would be nothing to catalogue.

The centre does not supply a central decomposition. A central element $ze_t$ is Hermitian for real $z$ and anti-Hermitian for imaginary $z$, so the **real** centre splits along the sectors: $\mathbb{R}e_t\subset\mathbb{B}_{\Psi}$ and $i\mathbb{R}e_t\subset\mathbb{B}_{\Phi}$. A general central element is the sum of one part in each, so the complex centre straddles the split and supplies no complex central projection. The split is a real-structure decomposition of the underlying real vector space, not a grading of the algebra and not a central projection, and this is the algebraic fact behind the superselection interpretation at the end.

### The Computational Split Is Not the Physical Split

The algebra also carries the **computational split** into its real and imaginary halves: every element is $q+i q'$ with $q,q'\in\mathbb{H}$, and the product respects the parity — even times even is even, even times odd is odd, odd times odd is even. This is a $\mathbb{Z}_2$ grading of the algebra, and it is the split a component calculation uses when it separates real and imaginary coefficients.

The **sector split** is a different structure. It is the eigenspace decomposition of the involution ${}^{*}$, and it is not a grading of the algebra: the product of two material elements is not material. It is the split that carries the superselection rule, and its two halves are the physical sectors.

The two cannot be aligned. A sector would have to be homogeneous under the computational grading if the two splits agreed, but $\mathbb{B}_{\Psi}$ contains the even element $e_t$ and the odd element $i\vec e_x$, and $\mathbb{B}_{\Phi}$ contains the even element $\vec e_x$ and the odd element $i e_t$. Multiplication by $i$ is odd for the computational grading and exchanges the two sectors, so it relates the two structures without making them one. The four intersections are all nonzero — the real scalar line, the real vector subspace, the imaginary vector subspace and the imaginary scalar line — so neither split refines the other. A computation may use the real and imaginary parts, but the physical statement must use the sector split; the two $\mathbb{Z}_2$ structures are distinct, and multiplication by $i$ is the map that shows it.

**The boundary.** The computational split is a grading of the algebra over the real form; the sector split is a real-structure decomposition with a superselection reading. Neither is an ideal decomposition, and the caution is against reading a real/imaginary bookkeeping as the physical split.

### The Conjugations Preserve the Split

**Check.** Each of the four conjugations $1,\bar{\cdot},{}^{\natural},{}^{*}$ maps each sector into itself, and so does the real structure $\flat=-{}^{*}$. A sector is defined by the sign of the adjoint, and every conjugation commutes with ${}^{*}$: the four maps form the Klein four-group, and ${}^{*}={}^{\natural}\circ\bar{\cdot}$. For $c$ in that group and $\tilde Q\in\mathbb{B}_{\Phi}$,

$$
c(\tilde Q)^{*}=c(\tilde Q^{*})=c(-\tilde Q)=-c(\tilde Q),
$$

so $c(\tilde Q)$ is again material. The argument for $\mathbb{B}_{\Psi}$ is the same with the opposite sign, and $\flat$ inherits the property because $\flat(\tilde Q)=-{}^{*}\tilde Q$ and ${}^{*}$ commutes with every $c$.

The check is exact and it is narrow. It says that no operation built from the conjugations crosses the split. It says nothing about operations of another type, and the four couplings below are the other operations the corpus uses.

A numerical check makes the narrowness visible. Take $\tilde R_\Phi=2ie_t+3\vec e_x$. Its adjoint is $-2ie_t-3\vec e_x=-\tilde R_\Phi$, as it should be, and every conjugation of it stays anti-Hermitian. But the product $\tilde R_\Phi\tilde R_\Phi=-4e_t-9e_t+12i\vec e_x= -13e_t+12i\vec e_x$ is Hermitian, and $i\tilde R_\Phi=-2e_t+3i\vec e_x$ is Hermitian as well. Neither operation is a conjugation, and both cross.

## The Four Kinds

A **bridge** is an operation that couples the two sectors: it either carries an element across the split or acts from one sector on the other. The catalogue contains four kinds — a map, a bijection, an action and a pairing — and one representative of each. The four are not four instances of one construction: each has its own domain, target and boundary.

### A Map: the Norm Square

For every biquaternion the quaternion conjugate multiplies to a central value:

$$
\boxed{\;\tilde Q^{\natural}\tilde Q=\langle\tilde Q\rangle_{\natural}e_t,\qquad
\langle\tilde Q\rangle_{\natural}=\sum_{\imath}Q_{\imath}^{2}\;}.
$$

For the material coordinate $\tilde R_\Phi=i r'_t\,e_t+\vec r_\Phi$ the value is

$$
\langle\tilde R_\Phi\rangle_{\natural}=-{r'_{t}}^2+r_x^2+r_y^2+r_z^2,
$$

which is real and therefore lies in the informational sector. The norm square

$$
\tilde R_\Phi\longmapsto\tilde{R}_\Phi^{\natural}\tilde R_\Phi=\langle\tilde R_\Phi\rangle_{\natural}e_t
$$

is a map $\mathbb{B}_{\Phi}\to\mathbb{B}_{\Psi}$ with image the real scalar line $\mathbb{R}e_t$.

**Interpretation.** The norm square is the interval, and the interval is a value of the informational sector. The bridge is the minimal one the product supplies: a process is sent to the scalar that measures it, and no further structure is used. For $\tilde R_\Phi=2ie_t+3\vec e_x$ the interval is $-4+9=5$, and the bridge sends the element to $5e_t$. A lightlike element is sent to $0$: the zero-divisor cone lies in the kernel of the bridge.

**Boundary.** The map is not an evolution, and the bare product of two material elements does not share its property: unless the spatial parts are parallel, the product carries both a Hermitian part and a material rotation part. The norm square is the coupling; the product is not. The same formula applied to an informational element returns $h_t^2-\lvert\vec h_\Psi\rvert^2$, which is the determinant of the matrix of the state and not a probability. The map lands in the informational sector because its value is a scalar, not because every value is a weight.

### A Bijection: the Central Imaginary

The central scalar is anti-Hermitian, $i^{*}=-i$. For every $\tilde Q$,

$$
\boxed{\;(i\tilde Q)^{*}=\tilde Q^{*}i^{*}=-i\tilde Q^{*}\;},
$$

so multiplication by $i$ flips the sign of the adjoint and with it the sector: $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$ and $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$. The map is a bijection of the algebra, of order four, and it reverses the norm, $\langle i\tilde Q\rangle_{\natural}=-\langle\tilde Q\rangle_{\natural}$.

**Interpretation.** The two sectors carry the two times, the real and the imaginary parts of one central coordinate, and the exchange reads one time against the other. Multiplication by $i$ is the relational clock: the quarter turn is the tick, and each sector is the other's clock.

**Boundary.** The exchange is invertible and periodic. It supplies no arrow by itself, because an arrow needs a non-invertible operation, and those live in the acting monoid, not in the central scalar. The map is also a bijection of the whole algebra and not a map of one sector onto the other only: it exchanges them.

### The Central Scalar as a Background Value

The centre is the complex line $\mathbb{C}e_t$, and the one number the whole algebra shares is the complex coefficient $z$ in $ze_t$. Read as a classical value, $ze_t$ is the framework's candidate for a **background field value**: it is the number the whole algebra shares, its phase $e^{i\theta_{\mathrm{pha}}}=z/|z|$ is a choice of representative and not an observable, and it is what the complex time, the energy and the global phase have in common.

Here $\theta_{\mathrm{pha}}$ is the phase of the polar form: it is the argument of the central complex scalar, a real angle taken modulo a full turn, and the exponential that carries it is $\exp(i\theta_{\mathrm{pha}})$.

The algebra limits what such a value can be. The centre is a field, $\mathbb{C}e_t$, and has no nontrivial idempotent; a central value can therefore be a scalar expectation and not a projector. It cannot supply a central projection that would split the algebra, and a **central** value cannot break a symmetry of the algebra: it is fixed by every automorphism, and the centre has no nontrivial idempotent and no degenerate family of values. A non-central order parameter is a different object and is not what this section reads.

**The boundary.** The reading names a $c$-number value, not an operator and not an order parameter. The phase of the central scalar is a choice of representative; only a relative phase or a modulus is observable. No Higgs mechanism, no symmetry-breaking scale and no dynamics are derived here; the centre is minimal, and the value is a background of the framework, not a field with a potential.

### An Action: the Rotor

A unit-norm Hermitian element $\tilde U\in\mathbb{B}_{\Psi}$ acts on the algebra by the two-sided operator. For $\tilde R_\Phi\in\mathbb{B}_{\Phi}$,

$$
(\tilde U\tilde R_\Phi\tilde U^{*})^{*}=\tilde U\tilde{R}_\Phi^{*}\tilde U^{*}
=-\tilde U\tilde R_\Phi\tilde U^{*},
$$

because $(\tilde U^{*})^{*}=\tilde U$ and $\tilde{R}_\Phi^{*}=-\tilde R_\Phi$. The result is material: the action preserves the sector it acts on. The computation uses only the involution, so the congruence $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ preserves both sectors for every invertible $\tilde U$, not only for the rotors; the restriction to the unit-norm slice is what makes it a frame change.

**Interpretation.** The informational sector supplies the boosts of the material sector. A positive Hermitian rotor is a boost, the two-sided operator is the change of frame, and the material element is the object transformed. The bridge is an action of one sector on the other, not a map between them; the frame and the object remain in their own sectors.

The positive Hermitian rotors are the boosts. A rotor with an imaginary vector part, $\cosh(\upsilon_{\mathrm{rnd}}/2)+i\sinh(\upsilon_{\mathrm{rnd}}/2)\vec e_x$, has unit norm, is Hermitian, and its two-sided operator mixes the time and the spatial components. The angle is the Rindler rapidity $\upsilon_{\mathrm{rnd}}=\theta_{\mathrm{rap}}/2$; the boost's own rapidity is twice it, $\theta_{\mathrm{rap}}$ on the four-velocity and $\theta_{\mathrm{rap}}/2$ in the rotor, so a reader who equates the rotor's argument with the element's angle is off by a factor of two (*Norm and Pairing Conventions*, §*The Four Objects Called a Boost*). A rotation rotor is a real quaternion, $\cos(\theta_{\mathrm{cen}}/2)+\sin(\theta_{\mathrm{cen}}/2)\vec e_z$; it is $*$-unitary but not Hermitian, it is not an element of $\mathbb{B}_{\Psi}$, and its two-sided operator rotates the spatial part while fixing the time axis.

The rotation's two-sided operator preserves both sectors, as every congruence does; what it does not do is supply its parameter from $\mathbb{B}_{\Psi}$. The distinction is the origin of the parameter and not the destination of the image: the boost is generated by an element of the informational sector, the rotation by an element of the material one. The Cartan exponents sharpen the same statement. The logarithm of the Hermitian factor is $\ln(\varrho\tilde U_{\Psi,\mathrm b})=\ln r\,e_t+i\tfrac{\tilde{Ξ}}{2}\vec u_{\mathrm b}\in\mathbb{B}_{\Psi}$, and the logarithm of the $*$-unitary factor is $\ln\tilde U=i\theta_{\mathrm{pha}} e_t+\tfrac{\theta_{\mathrm{cen}}}{2}\vec u_{\mathrm r}\in\mathbb{B}_{\Phi}$: the boost generator is informational, while the rotation and the central phase are both material generators. The split is of the logarithms and not of the factors, because $\tilde U$ is $*$-unitary and not an element of $\mathbb{B}_{\Phi}$. By the polar decomposition, a general unit-norm rotor is the product of a boost and a rotation, so its action composes a bridge with a motion that is not one.

**Boundary.** Only the unit-norm elements are rotors. The general element of $\mathbb{B}_{\Psi}$ acts by a two-sided operator that is a congruence rescaling the interval and not an isometry, and the full action theory belongs to the geometry block, not here.

### A Pairing: the Off-Sector Scalar

For $\tilde R_\Phi=i r'_t+\vec v\in\mathbb{B}_{\Phi}$ and $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi\in\mathbb{B}_{\Psi}$, with real $r'_t$, $\vec v$, $h_t$ and $\vec h_\Psi$, the scalar part of the plain product is

$$
\boxed{\;\operatorname{Sc}(\tilde R_\Phi\tilde H_\Psi)
=i\bigl(r'_{t}\,h_t-(\vec v,\vec h_\Psi)\bigr)\;}.
$$

It is purely imaginary, and it is a pairing $\mathbb{B}_{\Phi}\times\mathbb{B}_{\Psi}\to i\mathbb{R}$: it reads one element of each sector and returns a phase.

**Interpretation.** The pairing is the off-sector pairing of the material element $\tilde R_\Phi$ with the informational element $\tilde H_\Psi$, multiplied by $i$: the time components pair with the time component, the spatial components with the spatial components, and the indefiniteness of the interval is the relative sign. The result is a phase, not a probability. The norm reads the same two pairs with the opposite spatial sign: its cross term is $2i(r'_{t}\,h_t+\vec v\cdot\vec h_\Psi)$. The product squares the invertibles and the norm squares the coefficients, and the sign of the spatial term is the difference.

**Boundary.** A pairing is not a product: it produces a scalar, not an element to be fed back into the algebra, and it does not compose. It is an interpretation of two objects, not an operation that turns one into the other. The pairing also depends on the product. The plain product and the product with the adjoint in the second slot give the indefinite sector pairing; the product with the adjoint in the first slot gives its negative; the quaternionic product gives the Euclidean pairing, with the spatial sign reversed. The article uses the plain product and does not compare the four.

### The Excluded Operation: Left Multiplication

One operation of the algebra mixes the sectors and is not in the catalogue: left multiplication. The product $\vec e_x e_t=\vec e_x$ carries an informational element to a material one, and more generally the module action does not preserve the split. It is excluded because it is the action that builds the object on which the operations act, not an operation in the physical sense; the superselection statement below is about congruences, and the module action is not one. The exclusion is part of the catalogue: without it the table would be a list of every operation of the algebra, not a list of the physical couplings. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## The Catalogue in One Table

| Operation | Kind | Source and target | Boundary |
| --- | --- | --- | --- |
| Norm square | Map | $\mathbb{B}_{\Phi}\to\mathbb{B}_{\Psi}$, image $\mathbb{R}e_t$ | A map, not an evolution; the product of two material elements is not informational in general |
| Central multiplication | Bijection | $\mathbb{B}_{\Phi}\leftrightarrow\mathbb{B}_{\Psi}$ | N-Regular, order four; no arrow |
| Rotor action | Action | $\mathbb{B}_{\Psi}$ acts on $\mathbb{B}_{\Phi}$ and preserves it | Unit-norm rotors only; a congruence rescaling the interval off the slice |
| Off-sector scalar | Pairing | $\mathbb{B}_{\Phi}\times\mathbb{B}_{\Psi}\to i\mathbb{R}$ | A pairing, produces a scalar, does not compose |

The table is exhaustive for the couplings the corpus uses. It is not exhaustive for every operation of the algebra: left multiplication is excluded above, and a map built by hand crosses the split by construction. Neither counts as a physical coupling.

## The Boundary

### The Superselection Statement

The four entries are maps, bijections, actions and pairings. None of the four operations is a measurement. An observable is a Hermitian element, and an expectation value is computed inside $\mathbb{B}_{\Psi}$; no bridge is a process whose outcome could prepare or detect a coherence between the sectors.

The precise statement is the **superselection interpretation** of the split. The algebra is central simple, so there is no central projection that would split it into two ideals. What survives is a real-structure grading carried by $\flat=-{}^{*}$: the sectors are its eigenspaces, no congruence carries one into the other, and the only relative phase the algebra offers is the central phase $\exp(i\theta_{\mathrm{cen}})$, which acts as a scalar on the module and is invisible on every ray. Because the conjugation action preserves the sectors, no congruence converts material data into informational data or the reverse, and there is no observable coherence between the two. The module action, left multiplication, does mix the sectors, and it is not an operation in the physical sense.

### Rigidity and Coupling

The two halves of the answer must be read together.

- **Rigidity.** The conjugations preserve each sector, and so does every congruence, including every $*$-unitary evolution and every rotor. Nothing built from them crosses the split.
- **Coupling.** The norm square and the central $i$ carry an element across the split; the rotor and the off-sector scalar couple the sectors without carrying an element across. Each does so in its own way.

There is no contradiction because the two statements quantify over different classes. "No congruence crosses" does not say "no operation crosses", and "the norm square crosses" does not say "the norm square is observable". The physics needs both: the split is sharp enough to be a superselection rule and crossed enough to carry the dictionary between process and value.

### The Thermal Faces

Two further interpretations belong to the same split and are not new bridges. The material and informational ledgers are exchanged by the central $i$, which reverses the norm; the temperature is the thermodynamic rate at which one ledger is converted into the other, and erasure is the non-invertible operation that pays the price in the material ledger, $T\ln2$ per bit. The arrow that orders the exchange is the split of the acting monoid into the invertibles and non-invertibles, not the central $i$, which is invertible. Both are thermodynamic interpretations of the split; neither adds a fifth kind to the catalogue.

### Why There Is No Cross-Sector Dynamics

The catalogue is not a list of pieces from which a dynamics is still missing. The two sectors are different kinds of object, not two substances. The material sector is where the forces and the Lagrangian live: the connections live in the anti-Hermitian subspace, the fields are read at the material point, and the action is an integral of a density over the four material coordinates. The informational sector is not a second set of fields to couple to; it is the sector of states, observables and the Born weight — the second sector is not a second particle. A cross-sector dynamics would be a force between the sector of fields and the sector of states, and there is no such second thing to act on. There is one dynamics, in the material sector; the informational sector enters it as the Hilbert-space structure of the states, not as a second force.

What crosses the split is shared algebraic structure — identities of the one algebra, not couplings between two. The Lorentz group acts on both sectors: the congruence $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ preserves both for every invertible $\tilde U$, and the same unit-norm rotors are the Lorentz group; on the informational sector a rotation rotor is $*$-unitary and is a channel, while a boost rotor is Hermitian, preserves the cone and the biquaternion norm and carries the slice off itself. The N-null cone is one locus read twice: the norm's zero set $\langle\tilde Q\rangle_{\natural}=0$ is the light cone of the material sector and also the locus on which the pure states sit, the idempotents $\tfrac12(e_t\pm i\vec u)$ being null. The conjugations preserve both sectors, and the doubled scalar part and the norm give four conservation laws, two per sector: energy and mass on the material side, normalisation and information on the informational one. None of these is a vertex or has a coupling constant. They are identities of $\mathbb B\cong M_2(\mathbb C)$ and of the norm on its two sectors, which is why the standard theory, which uses the same algebra, has them identically.

An inserted sector-mixing coupling is a new force with an undetermined strength — a dimensionless algebra fixes no scale — so it would test the insertion and not the algebra ([What Would Count as a Test](what-would-count-as-a-test-the-four-conditions-and-the-barrier-of-empirical-equivalence.html)).

## Limits

- **No coupling constant.** The catalogue names operations, not strengths. Nothing here gives a numerical coupling between the sectors, and the algebra has no parameter to give.
- **No dynamics.** Every entry is a map, a bijection, an action or a pairing. None is an equation of motion, and the arrow of time is not among them. The absence is structural and not an omission (§*Why There Is No Cross-Sector Dynamics*): the dynamics lives in the material sector and the informational sector carries the states, so there is no second field for a cross-sector force to act on.
- **The tensor product is not used.** The article stays in the algebra. Composite systems, where a sector structure could be tensored, are outside its scope.
- **The scalar product is one of four.** The off-sector pairing is computed with the plain product. The quaternionic product gives $i$ times the Euclidean pairing, and the two sesquilinear products give $i$ times the indefinite sector pairing up to sign; the article does not compare them.
- **The thermal reading is not a Wick rotation.** The Matsubara formalism complexifies the material time inside $\mathbb{B}_{\Phi}$; it does not rotate the material sector into the informational one. The exchange here is the thermodynamic bookkeeping of the two ledgers, not a rotation of the time axis.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the Hermitian split, and the projection read is the sector.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The algebra splits into the material and the informational sectors, the eigenspaces of Hermitian conjugation. The split is a real subspace decomposition and not an ideal decomposition: the sectors are not complex subspaces, the product of two material elements is not in general material, and the real centre splits along the sectors. The conjugations preserve each sector, because each conjugation commutes with the involution that defines the sectors. That is the rigidity half of the answer. The bridge half is a catalogue of four kinds. The norm square is a map from the material sector to the real scalar line, and on a material element it is the interval. Multiplication by the central $i$ is a bijection that exchanges the sectors and reverses the norm, and it is the relational clock. A unit-norm Hermitian rotor acts by the two-sided operator; the two-sided operator preserves both sectors for every invertible parameter, so preservation alone does not single out the boost. What does is the sector of the generator: the boost's generator lies in $\mathbb{B}_{\Psi}$, the rotation's in $\mathbb{B}_{\Phi}$, so the boost is a bridge supplied by the informational sector and the rotation is a material motion. The boost factor itself is Hermitian and the rotation factor itself is a real quaternion: the boost factor shares the sector of its generator, the rotation factor does not. The off-sector scalar part is a pairing that returns a phase. None of the four operations is a measurement, and none supplies a dynamics. The superselection interpretation of the split and the four couplings are the two halves of one statement: the split is rigid for congruences and bridged by the four operations. The absence of a fifth kind is structural: the dynamics lives in the material sector and the informational sector carries the states, and what crosses the split is shared algebraic structure — the Lorentz action on both, the N-null cone read twice, the conjugations and the four conservation laws — not a force. The computational split into real and imaginary halves is a $\mathbb{Z}_2$ grading and not the sector split; the central scalar is read as a $c$-number background value, not as a projector.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | The biquaternion algebra, isomorphic to $M_2(\mathbb{C})$ |
| ${}^{*}$ | Hermitian conjugation, with $\vec e_{\imath}^{*}=-\vec e_{\imath}$ and $i^{*}=-i$ |
| $\mathbb{B}_{\Psi}\cup\mathbb{B}_{\Phi}=\{\tilde Q:\tilde Q^{*}=\pm\tilde Q\}$ | The material ($-$) and informational ($+$) sectors |
| ${}^{\natural}$, $\bar{\cdot}$, $\flat=-{}^{*}$ | Quaternion conjugation, coefficient conjugation and the real structure |
| $\langle\tilde Q\rangle_{\natural}=\sum_{\imath} Q_{\imath}^{2}$ | The biquaternion norm |
| $\tilde R_\Phi=i r'_t\,e_t+\vec r_\Phi$ | The material coordinate, an anti-Hermitian element |
| $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$ | An observable, a general Hermitian element |
| $\tilde H_{\Psi,\mathrm{ham}}=h_t\,e_t+i\vec h_\Psi$ | The same element when it generates the evolution |
| $\operatorname{Sc}$ | The scalar part of a biquaternion |

## Further Reading

- [The Hermitian Subspace and the Anti-Hermitian Subspace](../articles_maths/the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the sectors, the conjugations and the trace.
- [The Four Conjugations](../articles_maths/the-four-conjugations.html), for the Klein four-group and its fixed spaces.
- [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for the norm identity and its multiplicativity.
- [The Plain Bilinear Product](../articles_maths/the-plain-bilinear-product.html) and [The Hermitian Subspace and the Anti-Hermitian Subspace](../articles_maths/the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the products and their sector behaviour.
- [Biquaternion Rotations and Lorentz Transformations](../articles_maths/biquaternion-rotations-and-lorentz-transformations.html), for the two-sided operator and the rotors.
- [Four-Vectors and the Interval](four-vectors-and-the-interval.html), for the interval and the Lorentz action read at length.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), for the state space and the Born pairing.
- [The Material-Informational Split as a Superselection Structure in Biquaternionic Form](the-informational-sector-in-the-primordial-model-the-grading-the-gelfand-route-and-the-three-densities.html), for the negative statement and the real-structure grading.
- [Relational Time from the Sector Exchange: The Material and Informational Clocks](relational-time-from-the-sector-exchange-the-material-and-informational-clocks.html), for the clock interpretation of the central imaginary.
- [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html), §*The Three Splits*, for the Cartan exponents and the difference between a split and a pairing.

The sector readings. [The Element and the Conjugations in the Material Sector](the-element-and-the-conjugations-in-the-material-sector.html) and [The Element and the Conjugations in the Informational Sector](the-element-and-the-conjugations-in-the-informational-sector.html) give the element tables on the two slices.

*The two sectors and the exchange.* [The Two Sectors and the Exchange on the Biquaternion Algebra](../articles_maths/the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html) is the common-setting counterpart of the split and the exchange; [The Two Sectors on Biquaternions: Comparison and Relations](../articles_maths/synthesis-on-biquaternions-the-two-sectors-comparison-and-relations.html) is the comparison series that reads the pair.
