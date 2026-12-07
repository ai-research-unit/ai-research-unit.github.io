# __Objects That Split Left and Right__

## Introduction

**The question.** The Dirac equation splits into a left-handed member and a right-handed member. Which other quantities of the corpus split the same way?

**The answer in one line.** Four objects carry a split that is not the Dirac one: the field strength, the Euclidean two-form, the two-dimensional light-cone mode, and the operator algebra itself. Every other entry is either the Dirac split read on an object built from the Dirac field, such as a current, a bilinear, a vertex or a lattice count, or a place where the split is missing.

**Why the question is confusing, and the cure.** The corpus writes *left* and *right* for three different things. One is the slot of an operator. One is the label of an element. One is the helicity of a field. They are separated once, in §*The Three Things Called Left and Right*, and every entry of the list names the one it uses.

**The checklist.** A split counts as a left–right split here only when four things are present: a splitting operator, its two halves, a statement of whether the halves are copies or conjugates, and a coupling term that maps one half into the other. §*The Checklist* states the four and fills them for the Dirac case.

**The list.** §*The List* numbers fourteen objects. Each carries a paragraph, one line on how it stands to the Dirac case, and the corpus articles that treat it, with direct links.

**The near misses.** §*What Is Not a Left–Right Split* collects five structures that look like splits and are not.

**Warrant.** The algebraic statements of §*The Checklist* are recomputed here on the sixteen basis operators of the algebra, and the residuals are tabulated. Every claim about an article is read from that article and carries its link.

## The Three Things Called Left and Right

**First, the slot of an operator.** An operator of $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ is a basis operator $L_aR_b$: the left slot holds $a$ and the right slot holds $b$. The pure left multipliers form a four-dimensional space $L(\mathbb{B})$, the pure right multipliers another, $R(\mathbb{B})$, they meet in the scalars, and their sum is seven-dimensional inside the sixteen. The label is read from the basis operator and from nothing else. This is **operator chirality**, and it splits operators, not fields.

**Second, the label of an element.** The fifth basis operator $\mathsf{V}^{\mathrm{vol}}=-iR_{\vec e_z}$ is an involution of spectrum $+1,+1,-1,-1$, so every element $\tilde Q$ splits into $\tilde Q_+$ and $\tilde Q_-$, written $\tilde{Ξ}^{\mathrm{sp}}_R$ and $\tilde{Ξ}^{\mathrm{sp}}_L$ in the letters of the Dirac literature. This is the **value** or **subscript** of an element, and it splits the algebra, two complex dimensions on each side.

**Third, the helicity of a field.** The projection $\lambda=\vec u_p\cdot\vec S$ of the spin on a declared axis has the spectrum $\frac{1}{2\pi} h$ on a carrier of spin $s$. This is a label of a **state**, and it needs an axis that the algebra does not supply.

| Name | Where it lives | The two sides | What fixes the side |
| --- | --- | --- | --- |
| Operator chirality | $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ | left slot, right slot | the basis operator |
| The value of an element | $\mathbb{B}$ | $+1$, $-1$ of $\mathsf{V}^{\mathrm{vol}}$ | the declared frame |
| Helicity | a carrier of the rotation algebra | the eigenvalues of $\vec u_p\cdot\vec S$ | the declared axis |

**The Dirac equation uses the second for its field and the first for its operators.** The gradient acts by left multiplication, so it preserves the value; the chirality basis operator acts on the right, so it grades. The two commute because they sit on opposite sides. That is the mechanism of the whole subject, and the mass is the term that bridges the two halves because it is central, hence the one operator with no side at all.

**The consequence, stated plainly.** No sum of left multiplications carries one value into the other. The Dirac equation therefore cannot be one equation on one half; it is a pair, and the pair is the definition.

## The Checklist

Four questions decide whether a candidate object carries a left–right split.

1. **The splitting operator.** Which operator separates the two sides, and what is its square? A square of $+1$ gives two eigenspaces and a $\mathbb{Z}_2$ grading. A square of $-1$ gives a complex structure and two conjugate halves.
2. **The halves.** Are they two copies of one object, or two inequivalent objects? A copy is vector-like; a conjugate is not.
3. **The coupling.** Which term maps one half into the other? A term that stays inside one half is not a coupling.
4. **The status.** Is the split stated in the corpus, is it a reading of a corpus statement, or is it outside the corpus?

**The Dirac row, filled and recomputed.** The splitting operator is $\mathsf{V}^{\mathrm{vol}}=-iR_{\vec e_z}$, of square $+1$. The halves are two complex dimensions each, both stable under left multiplication, so both are copies of the simple left module $S$. The coupling is the mass, an isomorphism of the two halves. The status is stated in the corpus.

| Check | Residual |
| --- | --- |
| $(\mathsf{V}^{\mathrm{vol}})^2-\mathrm I$ | $0$ |
| $[L_a,\mathsf{V}^{\mathrm{vol}}]$, fifty random complex $a$ | $0$ |
| $\{R_{\vec e_x},\mathsf{V}^{\mathrm{vol}}\}$ and $\{R_{\vec e_y},\mathsf{V}^{\mathrm{vol}}\}$ | $0$ |
| $[R_{\vec e_t},\mathsf{V}^{\mathrm{vol}}]$ and $[R_{\vec e_z},\mathsf{V}^{\mathrm{vol}}]$ | $0$ |
| $\mathsf C\,L_a\,\mathsf C-R_{a^{\natural}}$, fifty random $a$ | $0$ |
| $\operatorname{tr}$ of the two chiral projectors | $2,\ 2$ |
| left multiplication across the halves, fifty random $a$ | $0$ |

**What the table says in words.** Left multiplication never leaves a half, so the Dirac operator, which is a left multiplier, cannot exchange the two halves: that is the second line, and it is why the equation is a pair. A right multiplication by the time unit or by the axis unit never leaves a half either, and a right multiplication by either other unit exchanges them: those are the third and fourth lines, and they are why the chirality basis operator is a right multiplier and why it grades. The mass is central, so it belongs to both families, has no side, and is the only term that can pair the halves.

## The List

### 1. The Dirac Field

**The split.** The reference case. $\mathsf{V}^{\mathrm{vol}}=-iR_{\vec e_z}$, involution, halves of two complex dimensions, the pair

$$
\tilde\nabla\tilde{Ξ}^{\mathrm{sp}}_R=m\tilde{Ξ}^{\mathrm{sp}}_L,\qquad \tilde\nabla^{\natural}\tilde{Ξ}^{\mathrm{sp}}_L=m\tilde{Ξ}^{\mathrm{sp}}_R .
$$

**Relation to the Dirac case.** This is it.

**Corpus.**

- [The Dirac Equation in Biquaternionic Form](archives/Relativistic%20Quantum%20Theory/the-dirac-equation-in-biquaternionic-form.html): the pair, the mass as a pairing, the plane-wave solutions.
- [Biquaternion Physical Interpretation of Operator Chirality](../articles_physics/biquaternion-physical-interpretation-of-operator-chirality.html): the basis operator $\mathsf{V}^{\mathrm{vol}}$, its four properties, and the list of eight objects the notion does not need.
- [Chiral Fermions in the Biquaternion Framework](../articles_physics/chiral-fermions-in-the-biquaternion-framework.html): the classification, and the limit of the two copies.
- [Exercise: Chirality and the Weyl Spinors](../articles_physics/the-spinor-module-in-biquaternionic-form-and-its-lorentz-action.html): the two values computed on worked examples.
- [Canonical Quantization of the Biquaternion Dirac Field](../articles_physics/the-spin-statistics-theorem-in-biquaternionic-form.html): the field as an element in its two halves, the anticommutators.
- [Special Element Conventions](../articles_physics/special-element-conventions.html), §*The Chirality Convention*: the definition the corpus writes by default.
- [Operator Chirality on the Biquaternion Algebra](../articles_maths/operator-chirality-on-the-biquaternion-algebra.html): the mathematics, including the congruence $\mathsf C L(a^{\natural})\mathsf C=R(a)$.

### 2. The Operator Algebra Itself

**The split.** $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ splits into the left multipliers and the right multipliers, of dimensions four and four, meeting in the scalars. The exchange is the congruence

$$
\mathsf C\,L(a^{\natural})\,\mathsf C=R(a),
$$

verified at residual $0$ on random $a$. This is a left–right split of the **operators**, not of a field.

**Relation to the Dirac case.** It is the parent structure: the Dirac equation puts its derivatives in the left family and its chirality basis operator in the right family, and the two commute because a left multiplier and a right multiplier always do.

**The one member of both families is the mass.** $L\cap R$ is the scalar line, so the mass is the only term of the Dirac equation that has no side. That is where the coupling of object 1 comes from.

**Corpus.**

- [Left and Right Actions of Operators](left-and-right-actions-of-operators.html): the two readings of the gradient, their difference by twice the curl, and the two Leibniz defects.
- [Biquaternion Physical Interpretation of Operator Chirality](../articles_physics/biquaternion-physical-interpretation-of-operator-chirality.html): the dimension table $4,4,1,7,16$ and the physical reading.
- [The Locally Covariant Derivative: An Inventory by Type](the-locally-covariant-derivative-an-inventory-by-type.html): the nine shapes of one operator, sorted by the side the connection multiplies from.
- [Matrix Representations Conventions](../articles_physics/matrix-representations-conventions.html): the arrays of the two families and the bridge to the $4\times4$ display.
- [Conceptual Conventions](../articles_maths/algebra-and-element-conventions.html): operator chirality as a preferred concept.

### 3. The Dirac Current

**The split.** The current has a vector part and an axial part, and the axial part is the vector part followed by the chirality basis operator. The divergence of the axial current is proportional to the mass,

$$
\sum_{\imath}\frac{\partial j_{5{\imath}}}{\partial x_{\imath}}=2m\,\tilde{Ξ}^{\mathrm{sp}*}\,iR_{\vec e_x}^{\mathrm{axf}}\bigl(\tilde{Ξ}^{\mathrm{sp}}\vec e_z\bigr),
$$

so the axial current is conserved exactly when the coupling of object 1 vanishes.

**Relation to the Dirac case.** The same split read on a bilinear. The mass appears as the divergence rather than as a term of the equation, and that is the same fact in a second place.

**Corpus.**

- [The Gordon Decomposition of the Dirac Current in Biquaternionic Form](../articles_physics/the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.html): the four frame actions, the axial companion, and the statement that each generator exchanges the value while a product of two keeps it.
- [The Weak Force in Biquaternionic Form](../articles_physics/the-weak-force-in-biquaternionic-form.html), §*The Vertices*: the axial vertex as the vector vertex times the chirality basis operator.
- [Chiral Fermions in the Biquaternion Framework](../articles_physics/chiral-fermions-in-the-biquaternion-framework.html): the chiral currents and their quantum numbers.

### 4. The Field Strength

**The split.** The Hodge dual of the field strength is the scalar imaginary,

$$
\star\tilde F=-i\tilde F,\qquad \star^2=-1\ \text{on the real two-forms},
$$

so on the complexified two-form space $\star$ has eigenvalues $\pm i$, and the projectors $\tfrac12(1\pm i\star)$ have rank three each. The two halves are $(1,0)$ and $(0,1)$: the self-dual and the anti-self-dual part of the field.

**The three differences from the Dirac case, and they matter.**

First, the splitting operator is a **complex structure**, not an involution. Its two eigenspaces are a complex space and its conjugate, not two copies.

Second, the halves are **inequivalent**. $(1,0)$ and $(0,1)$ are conjugate representations of the Lorentz group. This is the one place in the algebra where the two sides differ in kind, and §*What Is Not a Left–Right Split* records what the Dirac halves cannot do for that reason.

Third, **the mass does not couple the halves**. The Proca equation is $\tilde\nabla\tilde F=\mu^2\tilde A$; its divergence gives the Lorenz condition, then $(\Box-\mu^2)\tilde A=0$, then $(\Box-\mu^2)\tilde F=0$. The dual is constant, so it commutes with $\Box$, and each half obeys the massive equation on its own. The reason is structural: a one-form has no self-dual split in four dimensions, so the mass term lives in a space where the split is not defined, and the split and the mass never meet.

**Relation to the Dirac case.** Same shape, since an operator's eigenspaces carry the two physical labels, and the corpus's cleanest case of a split whose halves are inequivalent. It is not a copy of the Dirac case, and it is the strongest entry of the list.

**Corpus.**

- [The Self-Dual and Anti-Self-Dual Split: Spin 1 from the Bivector Plane](../articles_physics/the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane.html): the dual, the identity $\star=-i$, the projectors, the spin content of each half.
- [The Photon in Biquaternionic Form](../articles_physics/the-photon-in-biquaternionic-form.html): the two helicities as the two halves, checked on two unrelated directions.
- [Canonical Quantization of the Biquaternion Proca Field](../articles_internal/archives/Charged-Proca/canonical-quantization-of-the-biquaternion-proca-field.html): the massive case, the three polarizations, and the Lorenz condition as a consequence.
- [Electric–Magnetic Duality and the Modular Group in Biquaternionic Form](../articles_physics/electric-magnetic-duality-and-the-modular-group-in-biquaternionic-form.html): the duality rotation that multiplies the two halves by a complex number, and the theta angle that rotates with it.
- [Exercise: Duality Rotation and the Riemann–Silberstein Vector](../articles_physics/exercise-duality-rotation-and-the-riemann-silberstein-vector.html): the worked rotation.

### 5. The Euclidean Two-Form

**The split.** In Euclidean signature the dual squares to $+1$,

$$
\star^2=+1,\qquad \tfrac12(1\pm\star)\ \text{real projectors},
$$

and the six real components split into two real three-dimensional halves. The conditions are $\vec B=\pm\vec E$, and they select **independent real solutions**, not the two projections of one field.

**Relation to the Dirac case.** The closest in shape of all the entries. The splitting operator is an involution over the reals, as in the Dirac case, and the two halves are separate solutions. The difference is that the halves are real and the field is real, so there is no conjugate half to pair with.

**Corpus.**

- [Instantons and Solitons in Biquaternionic Form](../articles_physics/instantons-and-solitons-in-biquaternionic-form.html): the signature dependence in full, the Bogomolny bound, and the warning that an instanton is a Euclidean object.
- [The ADHM Construction and Biquaternion Instanton Data](../articles_physics/the-adhm-construction-and-biquaternion-instanton-data.html): the moduli data of the self-dual configurations.
- [The Semiclassical Expansion and the Instanton Gas in Biquaternionic Form](../articles_physics/the-semiclassical-expansion-and-the-instanton-gas-in-biquaternionic-form.html): the gas built on them.

### 6. The Rarita–Schwinger Field

**The split.** The carrier is a family of four algebra elements, one per spacetime index, and the dynamics is the chiral pair written once for each,

$$
\tilde\nabla\tilde{Ξ}^{\mathrm{sp}}_{{\imath},R}=m\tilde{Ξ}^{\mathrm{sp}}_{{\imath},L},\qquad \tilde\nabla^{\natural}\tilde{Ξ}^{\mathrm{sp}}_{{\imath},L}=m\tilde{Ξ}^{\mathrm{sp}}_{{\imath},R},
$$

with the trace constraint and the divergence constraint on top. The chirality basis operator is the right multiplication by $-i\vec e_z$, which that article writes $\omega=-\vec e_z$, the factor $i$ being carried separately.

**Relation to the Dirac case.** Four copies of it, with two constraints. Nothing new in the split itself; what is new is that four copies must be tied together.

**Corpus.**

- [The Rarita–Schwinger Equation: Spin Three-Halves from the Vector Carrier and the Dirac Field](archives/the-rarita-schwinger-equation-spin-three-halves-from-the-vector-carrier-and-the-dirac-field.html): the chiral pair on each component, the trace constraint, the rest-frame reduction.
- [Canonical Quantization of the Rarita–Schwinger Field from the Vector Carrier and the Dirac Field](archives/canonical-quantization-of-the-rarita-schwinger-field-from-the-vector-carrier-and-the-dirac-field.html): the mode expansion, the projected anticommutator, the gamma dictionary.

### 7. The Graviton

**The split.** The corpus carries the helicity $\pm2$ of the massless field and the carrier decomposition $6=1+5$, but it does **not** carry an involution grading of a complex space whose eigenspaces are the two helicities. The article on linearized gravity states the matter itself: the encoding of the Weyl tensor through the self-dual and anti-self-dual bivectors, or through the five complex Newman–Penrose scalars, is *a separate problem*, *not attempted here*, and recorded among the open questions.

**Relation to the Dirac case.** A hole, not an entry. It is listed because the question is exactly the one the corpus leaves open here, and because the answer outside the corpus has the same shape: the Weyl tensor splits into two five-complex-dimensional halves, and one of them is taken as fundamental in the chiral formulations of gravity.

**Corpus.**

- [Canonical Quantization of the Biquaternion Graviton Field](archives/canonical-quantization-of-the-biquaternion-graviton-field.html): the symmetric trace-free carrier, the helicity count, the transverse-traceless projector.
- [Linearized Gravity in Biquaternionic Form](../articles_physics/linearized-gravity-in-biquaternionic-form.html): the linearized field, its local symmetry, and the open question of the Weyl tensor in the algebra.
- [Curved Spacetime and the Biquaternion Framework](../articles_physics/curved-spacetime-and-the-biquaternion-framework.html): the chiral pair in a curved background.

### 8. The Chiral Anomaly

**The split.** The anomaly is computed for the left-handed content and for the right-handed content separately. In the worked example of the article the two cubic sums are equal, at $-2/9$ each, and each is non-zero. The cancellation is therefore a conspiracy between the two halves, not a per-field accident.

**Relation to the Dirac case.** The same split read on a current, and the sharpest **counting** statement about it: two sums that must match. It is the corpus's echo of the lattice theorem of object 14.

**Corpus.**

- [Anomalies and Anomaly Cancellation: Four Conditions Become None](../articles_physics/anomalies-and-anomaly-cancellation.html): the two sums, the cancellation conditions, the arithmetic.
- [The Fujikawa Method and the Path-Integral Anomaly in Biquaternionic Form](../articles_physics/the-fujikawa-method-and-the-path-integral-anomaly-in-biquaternionic-form.html): the measure, and the chirality of the transformation.
- [The Conformal Anomaly in Biquaternionic Form](../articles_physics/the-conformal-anomaly-in-biquaternionic-form.html): the other anomaly, for contrast.

### 9. The Chiral Condensate

**The split.** The order parameter is a bilinear that is chirality-odd,

$$
\langle\tilde{Ξ}^{\mathrm{sp}*}\,iR_{\vec e_x}^{\mathrm{axf}}\,\tilde{Ξ}^{\mathrm{sp}}\rangle\neq0,
$$

it changes sign under the chirality basis operator, it vanishes on an element of a single value, and its vacuum value sits on the central scalar line. It is exactly the bilinear that the mass term multiplies.

**Relation to the Dirac case.** The same split read on a bilinear, with one addition: the **coupling slot of the checklist is filled by dynamics** instead of by a parameter. The mass of object 1 is a coefficient; here the coefficient is generated.

**Corpus.**

- [The Chiral Condensate and Dynamical Symmetry Breaking in Biquaternionic Form](../articles_physics/the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form.html): the order parameter, the axial current, the gap equation, the Goldstone count.
- [The Chiral Theory and the Lagrangian: The Pion and the Decay Constant](../articles_physics/the-chiral-theory-and-the-lagrangian-the-pion-and-the-decay-constant.html): the Goldstone bosons, and the gap where the axial generator is absent.
- [Antilinear Structure and the Two Kinds of Mass in Biquaternionic Form](archives/Relativistic%20Quantum%20Theory/antilinear-structure-and-the-two-kinds-of-mass-in-biquaternionic-form.html): why the condensate is the coefficient of the linear mass and not of the antilinear real structure.

### 10. Two Dimensions: Left- and Right-Movers

**The split.** In two dimensions the light-cone derivatives

$$
\partial_t-\partial_x,\qquad \partial_t+\partial_x
$$

annihilate the right-moving and the left-moving modes. The two are the two factors of the d'Alembertian, $\Box=(\partial_t-\partial_x)(\partial_t+\partial_x)$, and each factor is an operator of its own.

**Relation to the Dirac case.** A split of the **modes**, not of the algebra. The coupling is again the mass: written on the right, it exchanges the two factors, and its bosonized image is the cosine of the sine-Gordon model.

**Corpus.**

- [Bosonization in Biquaternionic Form](../articles_physics/bosonization-in-two-dimensions-in-biquaternionic-form.html): the two-dimensional arena, the mass as a right factor that exchanges the labels, the cosine, the central-charge matching.
- [One-Dimensional Scattering in Biquaternionic Form](../articles_physics/one-dimensional-scattering-in-biquaternionic-form.html): the left- and right-moving amplitudes as the two channels of the transfer matrix.
- [Stress-Energy Conservation Laws and the Field Action in Biquaternionic Form](../articles_physics/stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.html): the null pattern of a single travelling wave.

### 11. The Weak Vertex

**The split.** The vertex is one basis operator, and its chiral mixture is one basis operator times the chirality basis operator,

$$
\Gamma_{\imath}(g_V-g_A\chi).
$$

The article's result is that this basis operator is **nilpotent exactly at** $|g_A|=|g_V|$, that is exactly for $V-A$ and for $V+A$, and invertible for every other pair of weights.

**Relation to the Dirac case.** The Dirac split read on a vertex, with a sharp criterion attached: $V-A$ is a choice of one half, and the algebra puts it on the same footing as $V+A$. The algebra selects the shape and not the choice.

**Corpus.**

- [The Weak Force in Biquaternionic Form](../articles_physics/the-weak-force-in-biquaternionic-form.html): the vertex as a basis operator, the nilpotency, the rate with one chirality flip.
- [The $W$, $Z$ and $W_R$ Bosons in Biquaternionic Form](../articles_physics/the-w-and-z-bosons-in-biquaternionic-form.html): the carriers, and the point where the framework stops at the chiral coupling.
- [Electroweak Theory in the Biquaternion Framework: The U(2) Reach and the Chiral Wall](../articles_physics/electroweak-theory-in-the-biquaternion-framework-the-u2-reach-and-the-chiral-wall.html): the same for the electroweak factor.
- [Custodial Symmetry and the $\rho$ Parameter in Biquaternionic Form](../articles_physics/custodial-symmetry-and-the-rho-parameter.html): the proof that the framework's non-abelian action is vector-like.

### 12. Chiral Media

**The split.** A chiral medium responds to an electric excitation magnetically and to a magnetic excitation electrically. Two complex combinations of the fields are formed, one per circular polarization, and each obeys its own first-order Beltrami equation with its own wave number. The corpus disambiguates the word: this *chiral* is a property of a medium, not of a fermion.

**Relation to the Dirac case.** The weakest entry. The split is of the **operator**, into two Beltrami factors, and there is no coupling term: the two polarizations propagate independently and never mix.

**Corpus.**

- [Maxwell's Equations in Chiral Media — The Quaternionic Reformulation](../articles_physics/maxwells-equations-in-chiral-media-the-quaternionic-reformulation.html): the Drude–Born–Fedorov relations, the two Beltrami equations, the integral representations, and the disambiguation of the word.
- [Electromagnetism in Media — The Local Complex Structure at Work](../articles_physics/electromagnetism-in-media-the-local-complex-structure-at-work.html): the ordinary medium, for contrast.
- [Exercise: Plane-Wave Propagation in a Medium](../articles_physics/exercise-plane-wave-propagation-in-a-medium.html): the worked propagation.

### 13. The Weyl Spinor and the Twistor

**The split.** $S=(\tfrac12,0)$ and $\bar S=(0,\tfrac12)$ are the two inequivalent conjugate representations of the Lorentz group, and a twistor is a pair, one spinor of each chirality. The article separates the two reasons a pair appears: **parity**, which makes a single Weyl spinor a complete but parity-violating theory, and **incidence**, which makes the second spinor the dual of the first rather than a second field.

**Relation to the Dirac case.** The split is the Dirac one, and the entry is here for its **limit**: the spinor halves are inequivalent as well, and it is the reason $SU(2)_L\times SU(2)_R$ cannot be read off the Dirac field. The algebra's two chiral halves are copies of $S$; the inequivalent partner is the conjugate module, a different object.

**Corpus.**

- [Twistor Theory and Biquaternions](../articles_physics/twistor-theory-and-biquaternions.html): the two reasons for the pair, the non-isomorphism of the three four-dimensional modules, the character count.
- [Exercise: Chirality and the Weyl Spinors](../articles_physics/the-spinor-module-in-biquaternionic-form-and-its-lorentz-action.html): the two values and the Weyl system.
- [Chiral Fermions in the Biquaternion Framework](../articles_physics/chiral-fermions-in-the-biquaternion-framework.html): the vector-like limit in the language of the Standard Model.
- [Left–Right Symmetric Fermions from Complex Split Biquaternions and Bioctonions](left-right-symmetric-fermions-from-complex-split-biquaternions-and-bioctonions.html): what a construction outside the algebra buys, and what it costs.

### 14. Lattice Fermions

**The split.** Nielsen–Ninomiya: a lattice regularization of a chiral fermion carries **equal numbers of $L$ and $R$ species**, whatever the kernel. A lone left-handed species cannot be put on a lattice.

**Relation to the Dirac case.** The Dirac split read as a **counting theorem**. The grading is not merely available; it is balanced, and every regularization pays for that balance or gives up an assumption.

**Corpus.**

- [Fermion Doubling and the Nielsen–Ninomiya Theorem in Biquaternionic Form](../articles_physics/fermion-doubling-and-the-nielsen-ninomiya-theorem-in-biquaternionic-form.html): the doubling, the theorem, the propagator block as the price of the mass.
- [The Chiral Algebra of Biquaternions and the Cyclic Representation of the Dirac Equation](../articles_physics/biquaternion-physical-interpretation-of-operator-chirality.html): the light-cone basis in which the two values are the two products.

## The Table

| # | Object | The splitting operator | The halves | What couples them | Standing to the Dirac case |
| --- | --- | --- | --- | --- | --- |
| 1 | Dirac field | $\mathsf V^{\mathrm{vol}}=-iR_{\vec e_z}$, square $+1$ | two copies of $S$ | the mass | the reference |
| 2 | The operator algebra | the slot of a basis operator | $L(\mathbb{B})$, $R(\mathbb{B})$ | the mass, which lies in $L\cap R$ | the parent structure |
| 3 | Dirac current | the chirality basis operator on a bilinear | vector, axial | the mass, as a divergence | same split, derived object |
| 4 | Field strength | $\star$, square $-1$ | $(1,0)$, $(0,1)$, inequivalent | nothing: the mass is on the potential | same shape, different kind |
| 5 | Euclidean two-form | $\star$, square $+1$ | two real halves | nothing: the halves are separate solutions | closest in shape |
| 6 | Rarita–Schwinger | the chirality basis operator, four times | four copies of the Dirac pair | the mass, per component | four copies |
| 7 | Graviton | absent from the corpus | helicity $\pm2$ | absent | a hole |
| 8 | Anomaly | the chirality basis operator on a current | left sum, right sum | none: the two must match | same split, counting |
| 9 | Chiral condensate | the chirality basis operator on a bilinear | the two values | the condensate itself | the coupling is generated |
| 10 | Two dimensions | $\partial_t\mp\partial_x$ | left-movers, right-movers | the mass, a cosine | a split of the modes |
| 11 | Weak vertex | the chirality basis operator on a vertex | $V-A$, $V+A$ | none: the algebra chooses neither | a choice of one half |
| 12 | Chiral media | the Beltrami factorisation | two circular polarizations | none | a split of the operator |
| 13 | Weyl spinor, twistor | the conjugation of the module | $S$, $\bar S$, inequivalent | the Dirac mass | the inequivalent pair |
| 14 | Lattice fermions | the chirality basis operator, counted | $N_L$ species, $N_R$ species | none: $N_L=N_R$ | the split as a theorem |

## What Is Not a Left–Right Split

**The material and informational sectors.** $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ are the $\pm1$ eigenspaces of the anti-Hermitian conjugation $\flat=-{}^{*}$, and the central imaginary exchanges them. The shape is that of an involution, as a chirality is, and the resemblance stops there. The two sides are real four-dimensional spaces that carry different roles, four-vectors on one side and observables and states on the other, not two copies of one role. Nothing pairs them, and no first-order operator of the algebra carries one into the other.

**The two copies of $\mathbb{C}^2$.** The split of $\mathbb{B}$ into two copies of $\mathbb{C}^2$ replaces the algebra's $1+3$ with a $2+2$ that the algebra does not carry.

**$\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$.** A left–right symmetric connection structure needs the two halves to carry **inequivalent** representations. The algebra's two halves are copies, so every action by left multiplication is vector-like on them. The inequivalence lives in the conjugate module, which is a different object from the chirality halves.

**Helicity at non-zero mass.** Helicity and the value coincide only at $m=0$. At $m\neq0$ the helicity operator still exists and still has its spectrum, and it no longer labels the halves; the two readings of one field are genuinely different.

**The Peirce lines.** A Peirce decomposition needs two idempotents and returns four one-dimensional corners. The chiral split is one operator and returns two halves of two complex dimensions. Four lines and two halves are not the same partition, and the difference is measurable.

## Summary

A left–right split needs four things: a splitting operator, its two halves, a statement of whether the halves are copies or conjugates, and a coupling that maps one half into the other.

The Dirac field has all four, and it is the only object of the corpus that has them natively. Its splitting operator is the right multiplier $-iR_{\vec e_z}$, of square $+1$; its halves are two copies of the simple module; its coupling is the mass, the one central term, which has no side.

Four objects carry a split that is not the Dirac one. The field strength splits by the Hodge dual, whose square is $-1$, and its halves are inequivalent, which is the reason the Standard Model's chiral symmetry group is not read off the Dirac field. The Euclidean two-form splits by the same dual, whose square is then $+1$, and its halves are independent real solutions. The two-dimensional light-cone mode splits into left-movers and right-movers, the two factors of the d'Alembertian. The operator algebra splits into its left multipliers and its right multipliers, and the mass is the one operator that belongs to both.

The remaining entries are the Dirac split read on a derived object: a current, a bilinear, a vertex, a count. They are worth listing because the split travels, and because two of them sharpen it: the anomaly turns it into a matching of two sums, and the lattice theorem turns it into a balance that no regularization escapes.

The one hole is the graviton. The corpus carries the helicity $\pm2$ and no involution whose eigenspaces are the two helicities, and the object that would fill the hole, the self-dual split of the linearized Weyl tensor, is outside the corpus.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathsf V^{\mathrm{vol}}$ | the chirality basis operator of the frame, $-iR_{\vec e_z}$ in the axis-free frame; an involution of spectrum $+1,+1,-1,-1$ |
| $L_a$, $R_b$ | left and right multiplication, $L_a\tilde{Ξ}^{\mathrm{sp}}=a\tilde{Ξ}^{\mathrm{sp}}$ and $R_b\tilde{Ξ}^{\mathrm{sp}}=\tilde{Ξ}^{\mathrm{sp}} b$ |
| $L(\mathbb{B})$, $R(\mathbb{B})$ | the two one-sided families of operators, of dimensions four and four, meeting in the scalars |
| $S$ | the simple left module of $\mathbb{B}$, of complex dimension two |
| $\bar S$ | the conjugate module, inequivalent to $S$ |
| $\star$ | the Hodge dual; square $-1$ on Lorentzian two-forms, $+1$ on Euclidean ones |
| $\tilde\Pi_{\mathrm{id},sd,asd}$ | the self-dual and anti-self-dual projectors, $\tfrac12(1\pm i\star)$ |
| $(1,0)$, $(0,1)$ | the two conjugate three-dimensional complex representations of the Lorentz group |
| $\chi$ | the chirality basis operator as a right multiplier, $\chi\tilde Q=-i\tilde Q\vec e_z$ |
| $\flat$ | the anti-Hermitian conjugation, $-{}^{*}$; its $\pm1$ eigenspaces are the sectors $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ |
| $\mathsf C$ | the array of the quaternion conjugation, $\operatorname{diag}(1,-1,-1,-1)$; $\mathsf C L(a^{\natural})\mathsf C=R(a)$ |
| $j_{5{\imath}}$ | the axial current; its divergence is proportional to the mass |

## Further Reading

- [The Dirac Equation in Biquaternionic Form](archives/Relativistic%20Quantum%20Theory/the-dirac-equation-in-biquaternionic-form.html), for the pair, the two-sided form, and the mass as a non-integrable phase.
- [Biquaternion Physical Interpretation of Operator Chirality](../articles_physics/biquaternion-physical-interpretation-of-operator-chirality.html), for the basis operator, the eight objects the physics does not need, and the vector-like limit.
- [The Self-Dual and Anti-Self-Dual Split: Spin 1 from the Bivector Plane](../articles_physics/the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane.html), for the only inequivalent pair in the algebra.
- [Twistor Theory and Biquaternions](../articles_physics/twistor-theory-and-biquaternions.html), for parity and incidence, the two reasons a chiral pair appears.
- [Chiral Fermions in the Biquaternion Framework](../articles_physics/chiral-fermions-in-the-biquaternion-framework.html), for the classification and the gap of the chiral symmetry group.
- [Left and Right Actions of Operators](left-and-right-actions-of-operators.html), for the two readings of the gradient and their difference.
- [Operator Chirality on the Biquaternion Algebra](../articles_maths/operator-chirality-on-the-biquaternion-algebra.html), for the mathematics of the slot label.
- [Conceptual Conventions](../articles_maths/algebra-and-element-conventions.html), for the preferred and unpreferred concepts.
