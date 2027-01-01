# __What the Biquaternion Algebra Cannot Do: A Catalogue of Algebraic Obstructions__

----> <a href="../articles_physics_simplified/what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ supplies the state space, the biquaternion norm, the plain form, the unitarity group and the centre that the preceding articles of this subcategory have put to work. It is equally important to record what it does **not** supply. This article is a catalogue of the algebraic obstructions: statements of the form "there is no element, subalgebra, or operation of $\mathbb{B}$ with such-and-such a property", each proved from the algebra's structure, each with its consequence for the framework and its minimal remedy.

The catalogue is not a list of defects of the framework. It is the map of the boundary at which the algebra's own resources end and something else must take over — an extended space of functions, an imported statistical metric, an explicitly chosen direction, or a physical posit. A structural theory is only as honest as its account of its own limits, and the companion article *Fundamental and Derived Elements in the Biquaternion Framework* already distinguishes the algebra's fundamental content from what is derived. The present catalogue makes that distinction exhaustive for the structural questions.

**The obstructions, in summary.** They fall into seven groups, and the grouping is itself informative.

*Commutativity and the centre.* The algebra is not commutative; its centre is the two-real-dimensional $\mathbb{C}e_t$; its only central elements equal to their own square are $0$ and $e_t$; and its centre acts trivially on the states. The consequences are that the framework has no canonical classical bit, no intrinsic superselection structure, no observable global phase, and no internal determination of its own parameters.

*The two quadratic forms.* The Hermitian form is positive definite but fixed only up to its scale; the biquaternion norm is canonical but indefinite and vanishes on non-zero elements; neither alone can serve as the probability norm. The consequence is that the framework needs two forms, and that the statistically distinguished metric of mixed states cannot be read from either.

*Finite dimension and zero divisors.* The algebra is four-complex-dimensional, so it has zero divisors, is not a division algebra, and describes one two-level system; tensor products and canonical commutation relations take one outside it, and an invertible element that preserves the norm for every Hermitian generator is forced into the centre. The consequences concern composite systems, field theory, and any genuinely infinite-dimensional structure.

*The sector structure.* The split $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ is a grading of the Lie algebra but not of the associative algebra; the Hermitian sector $\mathbb{B}_{\Psi}$ is not a subalgebra and carries no intrinsic complex structure. The consequence is that material and informational sectors cannot be treated as independent algebras.

*The action by multiplication.* Every operation the algebra supplies is a product $\tilde Q\mapsto a\tilde Qb$, and a left multiplication acts by the same element on the two parts $\tilde Q_L$ and $\tilde Q_R$ of an element. The consequence is that the framework's apparatus is vector-like by construction, that the chiral structure, the discrete operations and the energy-sign split have no left-multiplicative representative, and that the vector-like obstruction is a fact about the algebra rather than about any chosen symmetry group.

*Dynamics and interpretation.* The algebra contains no time, selects no Hamiltonian, no preferred basis, and no value for its own central parameters. The consequences are that the dynamics is external input, that the measurement problem is untouched by the algebra, and that a norm-preserving quantum theory over $\mathbb{B}$ is a complex two-level theory in disguise. The absence is one of *selection*, not of *carriage*: a Hamiltonian is a Hermitian element $\tilde H_{\Psi,\mathrm{ham}}\in\mathbb{B}_{\Psi}$ once one is declared, and the corpus develops it on five carriers.

*The brackets.* Of the four antisymmetric parts, only the plain one closes as a Lie bracket; the three that carry a conjugation fail the Jacobi identity. The consequence is that the bracket that interference and the quantum pairings need is not a Lie algebra, and that the failures are read as the first operations of a higher structure.

Each item below is given in the form **statement — proof — consequence — remedy**, and each is verified either by explicit computation or by a standard theorem cited as standard.

## How an Obstruction Is Certified

An item enters this catalogue only if it satisfies three conditions, and the conditions are worth stating so that the reader can tell a genuine no-go statement from a limitation of effort.

**1. The statement is purely algebraic.** It says that no element, subspace, or operation of $\mathbb{B}$ has a stated property. Statements about what a human has not yet computed, or about what a particular writing of the algebra does not exhibit, do not qualify; the obstruction must be a property of the algebra itself.

**2. The proof is from the algebra's defining relations.** The relations are $\vec e_{\imath}^2=-e_t$ for $\imath\in\{x,y,z\}$, $\vec e_{\imath}\vec e_{\jmath}=\epsilon_{\imath\jmath\ell}\vec e_{\ell}$ for $\imath\neq\jmath$, and the centrality of $i$. Every proof below uses these, together with standard facts about finite-dimensional simple algebras — the transitivity of the $*$-unitary group on the directions, the tensor-dimension count, the innerness of the derivations of a central simple algebra, the cyclicity of the trace, and the Bures/Fisher metric — each of which is identified as standard at the point where it is used.

**3. The consequence and the remedy are both stated.** An obstruction without a consequence is idle, and an obstruction without a remedy is a counsel of despair. Each item therefore names what must be adjoined, chosen, or imported for the framework to proceed: a maximal commutative subalgebra, an extension to a space of functions, a statistical metric, or a physical posit.

The catalogue is deliberately non-relativistic and structural. Obstructions that belong to the spin-specific articles — the absence of a spin-1 analogue of the quaternion triple, for instance — and obstructions that belong to the informational articles — no-cloning, the absence of a universal NOT — are not repeated here. Where an obstruction is a standard theorem about finite-dimensional algebras rather than a peculiarity of $\mathbb{B}$, it is cited as standard.

## I. Obstructions of Commutativity and the Centre

### O1. There is no canonical maximal commutative subalgebra

**Statement.** There is no maximal commutative subalgebra $\mathbb{A}\subset\mathbb{B}$ that is invariant under the full symmetry group of the algebra. Equivalently, no classical bit is singled out by the algebra's own structure.

**Proof.** A maximal commutative subalgebra of $\mathbb{B}$ is two-complex-dimensional, and it is the centraliser $C(\tilde Q)=\mathbb{C}[\tilde Q]=\operatorname{span}\{e_t,\tilde Q\}$ of any of its non-central elements (*The Centraliser in the Biquaternion Algebra*). There are two types, decided by the discriminant: the **semisimple** ones, $C(\tilde Q)\cong\mathbb{C}\times\mathbb{C}$ for a radial $\tilde Q$ ($B^2\neq0$), determined by the unordered pair of eigenlines of $\tilde Q$ and forming a family of complex dimension two; and the **nilpotent** ones, the centralisers of a non-zero element of vanishing square, isomorphic to the dual numbers and carried into one another by conjugation with the invertible elements. The subfamily $\mathbb{A}_{\vec u}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u)$ over real unit directions, parametrised by $\mathbb{RP}^2$, is a proper subfamily of the semisimple family: $\tilde Q=e_t+\vec e_x+\vec e_y+i\vec e_z$ is radial ($B^2=1$ under $B^2=Q_x^2+Q_y^2+Q_z^2$) and its centraliser is semisimple without being any $\mathbb{A}_{\vec u}$. A subalgebra invariant under the $*$-unitary group would contain, with each non-central element $\tilde Q$, all of its conjugates $\tilde U\tilde Q\tilde U^{*}$. Write $\tilde Q=Q_te_t+Q^{\circ}$ with $Q^{\circ}$ traceless; since $\tilde Q$ is non-central, $Q^{\circ}\neq0$. The $*$-unitary group acts on the traceless part through $\mathrm{SO}(3)$ on the directions, whose complexified three-dimensional representation is irreducible, so the conjugates of $Q^{\circ}$ span the three traceless complex dimensions; with $e_t$ they span all four dimensions of $\mathbb{B}$, which does not fit in a subalgebra of two complex dimensions. The only commutative subalgebra invariant under the whole action is the centre, which is not maximal.

**Consequence.** The framework has no preferred pointer basis and no canonical classical bit. Every classical interpretation of the algebra requires a choice of axis, and the choice is not derivable from the algebra.

**Remedy.** Choose a context, i.e. a Hermitian observable, and work in its centralizer. The companion articles *The Quantum–Classical Divide in the Biquaternion Framework* and *The Measurement Problem in Algebraic Form* take this route; the choice is a physical posit and remains external to the algebra. The centraliser is exact: for a non-scalar Hermitian $\tilde H=h_te_t+i\vec h_\Psi$, $C(\tilde H)=\mathbb{C}[\tilde H]=\mathbb{A}_{\vec u}\cong\mathbb{B}_{\mathrm{red}}=\mathbb{C}\oplus\mathbb{C}$ with $\vec u=\vec h_\Psi/\lvert\vec h_\Psi\rvert$, the embedding is never a quotient (the only homomorphism $\mathbb{B}\to\mathbb{B}_{\mathrm{red}}$ is zero), the context is canonical inside $\mathbb{B}_{\mathrm{red}}$ and chosen in $\mathbb{B}$, the axis family is the $\mathbb{RP}^2$ of O1's proof (one $*$-unitary conjugacy class, a proper subfamily of the four-real-dimensional semisimple family), and the two idempotents are non-central in $\mathbb{B}$ ([The Declared Context Is the Reduced Biquaternion Algebra](the-declared-context-is-the-reduced-biquaternion-algebra.html)). The declaration is the choice of its copy. An additional theory in the corpus, [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), proposes a provenance for that choice — the medium's local mode structure — as a reading and not a derivation; O1 stands.

### O2. There is no non-trivial central split

**Statement.** The only central elements equal to their own square are $0$ and $e_t$. Consequently the algebra is not the direct sum of two algebras with mutually annihilating factors, and it carries no superselection sectors.

**Proof.** A central element is $\tilde{Q}_3=c\,e_t$ with $c\in\mathbb{C}$ and
$$
\tilde{Q}_3^2=\tilde{Q}_3\iff c^2=c\iff c\in\{0,1\},
$$
so the solutions are exactly $0$ and $e_t$. A direct sum decomposition would need a central element of that kind, and there is none but the two trivial ones. The two-sided span of a non-zero element is the whole algebra, $\mathbb{B}\tilde{Q}\mathbb{B}=\mathbb{B}$ for $\tilde{Q}\neq0$, so no proper two-sided subspace survives; that is the simplicity of the algebra, and it is standard.

**Consequence.** The framework cannot split itself into non-interfering branches labelled by central elements. Superposition across any two subspaces of the state space remains coherent unless coherence is destroyed by an external mechanism; the algebra provides no internal superselection rule.

**Remedy.** Adjoin a label algebra, or work on an enlarged algebra $\mathbb{B}\bar{\otimes}\mathbb{A}$ whose centre is larger; alternatively realise the labels on the states rather than in the algebra. An obstruction of this kind is a statement about $\mathbb{B}$ and not about the framework's ability to *describe* superselection once a label algebra is supplied. The centraliser of a declared Hermitian element is the reduced biquaternion algebra $\mathbb{C}\times\mathbb{C}$; the declaration is the choice of its copy. The centraliser table makes the bit **Hermitian-locked**: every non-scalar Hermitian element is radial and gives $\mathbb{C}\times\mathbb{C}$ with its two idempotents; the non-radial non-central row is the dual numbers $\mathbb{C}[\varepsilon]/(\varepsilon^2)$, whose only idempotents are $0$ and $e_t$ and whose Boolean skeleton is empty; the scalar row has centraliser $\mathbb{B}$ and declares no axis. The defective row is reached only by a non-Hermitian element and is never an apparatus and never a measurement, so a non-Hermitian declaration supplies no Boolean skeleton ([The Dual-Number Context: A Declaration That Carries No Bit](the-dual-number-context-a-declaration-that-carries-no-bit.html)). O2 therefore sharpens: no Boolean skeleton of $\mathbb{B}$ is central, and the only skeleton available at all is the non-central pair of a declared Hermitian axis.

### O3. The centre acts trivially on the state space

**Statement.** The kernel of the action of the invertible group $\mathbb{B}^\times$ on the complex lines of $\mathbb{B}$ by left multiplication is the centre, $\mathbb{C}^\times e_t$. Hence no central data is observable at the level of states.

**Proof.** A central element multiplies every element by one scalar, $\tilde{Q}_3\tilde{Q}=Q_t\tilde{Q}$, so it fixes every line. Conversely, if $\tilde{U}$ fixes every line then for each element $\tilde{Q}$ there is $Q_t\in\mathbb{C}$ with $\tilde{U}\tilde{Q}=Q_t\tilde{Q}$; at $\tilde{Q}=e_t$ this reads $\tilde{U}=Q_te_t$, so $\tilde{U}$ is central.

**Consequence.** The global phase and the overall scale of the state carry no information in this framework. The relevant symmetry group on states is the projective group $PGL(2,\mathbb{C})$, or $SO(3)$ on the Bloch sphere after restriction to unitaries, and the centre is not represented.

**Remedy.** None is needed, and none is possible: the unobservability of the global phase is a physical requirement, not a defect, and the companion article *States, Observables and the Born Weight* uses exactly this fact when it identifies states with lines. The obstruction is recorded to make precise *why* the phase is unobservable: it is central.

### O4. The algebra cannot determine its own parameters

**Statement.** No operation of $\mathbb{B}$ fixes the numerical values of the parameters — $\frac{1}{2\pi}$, masses, couplings — that appear as central elements in the framework's equations. The centre is the store of these parameters, not their source.

**Proof.** The centre is $\mathbb{C}e_t$, and every central element commutes with every element of the algebra. A relation internal to the algebra can therefore only constrain central elements by algebraic equations such as $\tilde{Q}_3^2=\tilde{Q}_3$ (whose solutions are $0$ and $e_t$), never by a numerical condition selecting one real multiple over another. Any equation that determines a parameter must involve data external to the algebra.

**Consequence.** Dimensional analysis and renormalization aside, the framework cannot predict the spectrum of its own parameters from its structure; the mass coefficient $m e_t$, for example, is an input.

**Remedy.** Import the parameters as physical data, or embed the algebra in a larger structure whose relations fix them. The catalogue records the limit so that the framework is not credited with a derivation it does not perform.

## II. Obstructions of the Quadratic Forms

### O5. The biquaternion norm is not positive definite

**Statement.** Neither the biquaternion norm nor its negative is positive definite on the Hermitian subspace $\mathbb{B}_{\Psi}$, and on the full algebra the form is complex-valued, where definiteness is not defined. The biquaternion norm is therefore not a norm and cannot be used to define probabilities.

**Proof.** The norm is the element $\tilde{Q}\tilde{Q}^{\natural}=\langle\tilde{Q}\rangle_{\natural}e_t$, and $\langle\tilde{Q}\rangle_{\natural}=Q_t^2+Q_x^2+Q_y^2+Q_z^2$ is its scalar coefficient. On $\mathbb{B}_{\Psi}$ it is $\langle h_t\,e_t+i\vec h_\Psi\rangle_{\natural}=(h_t^2-|\vec h_\Psi|^2)e_t$, of inertia $(1,3)$; on the whole algebra the coefficient is complex for complex coefficients, and definiteness is not defined on $\mathbb{C}$. The form is already indefinite on the Hermitian subspace: the Hermitian element $\tilde Q=e_t+i\vec e_x$ is null, $\tilde Q\tilde Q^{\natural}=\langle\tilde Q\rangle_{\natural}e_t=(1-1)e_t=0$ with $\tilde Q\neq0$, and $\tilde Q=i\vec e_x$ has $\langle\tilde Q\rangle_{\natural}=-1$, so neither sign is definite there.

**Consequence.** The biquaternion norm cannot certify that an element is non-zero, cannot define a topology, and cannot supply the positive quantity that Born probabilities require. Its physical role is the determinant — the Minkowski form on the Hermitian sector and the null cone of the pure states — not a metre.

**Remedy.** Use the Hermitian form $\mathrm{Sc}(\tilde{Q}^{*}\tilde{Q}_1)$ for positivity, and the biquaternion norm for the cone and the metric; the two are not interchangeable, and the companion articles of this subcategory use them accordingly.

### O6. The biquaternion norm vanishes on non-zero elements

**Statement.** The radical of the biquaternion norm is non-trivial: there are non-zero $\tilde{Q}$ with $\langle\tilde{Q}\rangle_{\natural}=0$, and every null element is orthogonal to itself in the associated bilinear form. In particular the whole pure-state boundary is null.

**Proof.** For a unit direction $\vec u$ the pure state $\tilde Q_{\mathrm{id}}(\vec u)=\tfrac12(e_t+i\vec u)$ has $\tilde Q_{\mathrm{id}}^{\natural}(\vec u)=e_t-\tilde Q_{\mathrm{id}}(\vec u)$ and hence
$$
\bigl\langle\tilde Q_{\mathrm{id}}(\vec u)\bigr\rangle_{\natural}=\tilde Q_{\mathrm{id}}(\vec u)\,\tilde Q_{\mathrm{id}}^{\natural}(\vec u)=\tfrac14(e_t+i\vec u)(e_t-i\vec u)=\tfrac14\bigl(e_t+\vec u^2\bigr)=0
$$
for every $\vec u$ while $\tilde Q_{\mathrm{id}}(\vec u)\neq0$; indeed the defining property $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ together with $\tilde Q_{\mathrm{id}}\tilde Q_{\mathrm{id}}^{\natural}=0$ characterises the boundary of the state space. Likewise $e_t\pm i\vec e_{\imath}$ are null non-zero elements for $\imath\in\{x,y,z\}$, since $\langle e_t\pm i\vec e_{\imath}\rangle_{\natural}=(1-1)e_t=0$.

**Consequence.** The state space is the boundary of the cone of a degenerate quadratic form. One cannot speak of the "length" of a state; the metric must be obtained as the second variation on the null boundary, and not from the form's value.

**Remedy.** Read the metric from the second variation, not the value. The vanishing of a quadratic form on its cone is the standard mechanism of Lorentzian geometry, not a defect, but it must be accounted for rather than overlooked.

### O7. No single form is both canonical and positive

**Statement.** There is no quadratic form on $\mathbb{B}$ that is simultaneously positive definite and fixed by the algebra without a chosen scale. The Hermitian form is positive definite but fixed only up to its scale; the biquaternion norm is canonical but indefinite.

**Proof.** The defining relations are scale-free (O20), so they single out no scalar multiple of any form built from them: if $\langle\cdot,\cdot\rangle_{*}$ is positive definite then so is $c\,\langle\cdot,\cdot\rangle_{*}$ for every $c>0$, and the two give the same lines and the same probabilities. The corpus fixes the scale by $\langle e_t\rangle_{*}=1$, which is the same statement as the normalisation $2\,\mathrm{Sc}(e_t)=2$ of the reduction that reads the form, and that normalisation is a posit of the presentation. The biquaternion norm is determined by the algebra's product alone, $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}$, and is therefore canonical, but it is indefinite by O5. A form that were both would have to be intrinsic and positive simultaneously, and no such form exists on an algebra with an N-null cone.

**Consequence.** All probabilities, distances and normalizations in the framework are scale-relative, and the scale is the one the presentation declares. The numerical factors of the Fubini–Study metric are statements in the normalisation $\langle e_t\rangle_{*}=1$, equivalently $2\,\mathrm{Sc}(e_t)=2$.

**Remedy.** State the normalization with every numerical claim, as the corpus does; the invariant content of any such claim is the statement that survives a rescaling of the form.

### O8. The biquaternion norm gives a flat interior, not the Bures metric

**Statement.** The quadratic form of the algebra cannot generate the statistically distinguished metric of the mixed states. It supplies the flat Euclidean form $\tfrac14|d\vec s_{\Psi}|^2$ on the whole ball, whereas the distinguished metric is the Bures metric.

**Proof.** For a state $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ and any displacement $\delta\tilde{Ϛ}_{\Psi}=\tfrac12 i\,\delta\vec s_{\Psi}$, the biquaternion norm is $-\langle\delta\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\tfrac14|\delta\vec s_{\Psi}|^2$, with no dependence on the radial direction; the quadratic form is the same at every point of the ball. The Bures metric is $\tfrac14\bigl(|d\vec s_{\Psi}|^2+(\vec s_{\Psi}\cdot d\vec s_{\Psi})^2/(1-s^2)\bigr)$, which agrees with the flat form only at the centre $r=0$ and on tangential displacements at the boundary $r=1$. The two differ in the interior, and the difference is precisely the radial distinguishability term.

**Consequence.** The algebra's form fixes the geometry of the pure states and the geometry at the maximally mixed state, and nothing in between. Claims about the metrical structure of mixed states require an import from quantum information theory.

**Remedy.** Import the Bures metric, or the equivalent quantum Fisher information, as a standard statistical structure. This is a case where the framework should be credited with the boundary geometry and not with the interior.

### O9. There is no intrinsic algebraic norm

**Statement.** The algebra carries no norm determined by its algebraic structure alone. The two canonical forms are not norms, and a norm requires the choice of a faithful representation on a Hilbert space.

**Proof.** A norm must be positive definite, non-degenerate and satisfy the triangle inequality; the biquaternion norm fails positivity by O5 and non-degeneracy by O6, and the Hermitian form is a norm only up to a scale by O7. The operator norm, by contrast, is defined by a representation $\pi:\mathbb{B}\to B(\mathcal{H})$ and requires the Hilbert space $\mathcal{H}$ to be chosen; different faithful representations give the same finite-dimensional $C^{*}$-norm here, but the choice of representation is still an input, not a consequence of the algebra's relations.

**Consequence.** Statements of convergence, continuity and approximation in the framework are representation-relative unless the representation is fixed by the physics. The algebraic relations pin the structure but not the analytic size of its elements.

**Remedy.** Fix the representation once, at the start of a calculation, and record the choice; the companion articles fix one representation and keep it throughout.

### O10. The invariance group of the biquaternion norm is not the symmetry group of the states

**Statement.** The group of invertible elements preserving the biquaternion norm under conjugation is $G_N=\mathrm{U}(1)\cdot SL(2,\mathbb{C})$, strictly larger than the $*$-unitary group $\mathrm{U}(2)$ that preserves the Hermitian form and acts on the state space. The algebra's quadratic form and its state-space geometry therefore have different symmetries.

**Proof.** From the multiplicativity of the norm, $\langle\tilde{U}\tilde{Q}\tilde{U}^{*}\rangle_{\natural}=|\langle\tilde{U}\rangle_{\natural}|^2\langle\tilde{Q}\rangle_{\natural}$, so the biquaternion norm is preserved exactly by the elements with $|\langle\tilde{U}\rangle_{\natural}|=1$; the group is seven-real-dimensional and contains $\mathrm{U}(2)$, which is four-real-dimensional. An element outside $\mathrm{U}(2)$ is $\tilde{U}=\sqrt{2}\,e_t+i\vec u$ for a unit direction $\vec u$: it has $\langle\tilde{U}\rangle_{\natural}=e_t$, while $\tilde{U}^{*}\tilde{U}=\tilde{U}^2=3e_t+2\sqrt{2}\,i\vec u\neq e_t$, so it preserves the biquaternion norm and not the Hermitian one.

**Consequence.** One cannot identify "the symmetry group" of the framework by asking which transformations preserve the biquaternion norm: the answer is larger than the group of physical symmetries and includes transformations that change the Hermitian norm of states.

**Remedy.** Distinguish the two preservation problems explicitly. Unitarity is the preservation of the Hermitian norm and its group is $\mathrm{U}(2)$; invariance of the biquaternion norm — the determinant — is the strictly different condition $|\langle\tilde{U}\rangle_{\natural}|=1$, which defines a larger group and has no direct quantum-mechanical interpretation.

## III. Obstructions of Finite Dimension and Zero Divisors

### O11. The algebra is not a division algebra

**Statement.** There exist non-zero $\tilde{Q},\tilde{Q}_1\in\mathbb{B}$ with $\tilde{Q}\tilde{Q}_1=0$. Hence $\mathbb{B}$ has no multiplicative inverse operation defined on all its non-zero elements.

**Proof.** The two complementary pure states of a direction satisfy
$$
\tilde Q_{\mathrm{id}}(\vec u)\,\bigl(e_t-\tilde Q_{\mathrm{id}}(\vec u)\bigr)=0
$$
for every invertible $\vec u$, with both factors non-zero. An element is invertible exactly when $\langle\tilde{Q}\rangle_{\natural}\neq0$, and the zero divisors are the elements of vanishing norm.

**Consequence.** The *pure* states are precisely the singular states: a pure state $\tilde Q_{\mathrm{id}}$ satisfies $\tilde Q_{\mathrm{id}}\tilde Q_{\mathrm{id}}^{\natural}=0$, hence $\langle\tilde Q_{\mathrm{id}}\rangle_{\natural}=0$ and it is a zero divisor, while a mixed state $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ with $|\vec s_{\Psi}|<1$ has $\tilde{Ϛ}_{\Psi}\tilde{Ϛ}_{\Psi}^{\natural}=\tfrac14(1-s^2)e_t\neq0$, so $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}\neq0$, and is invertible. The multiplicative group of the algebra, $\mathbb{B}^\times=\{\tilde{Q}:\langle\tilde{Q}\rangle_{\natural}\neq0\}$, therefore contains every mixed state and excludes every pure one, and statements requiring invertibility of a pure state are meaningless in this framework.

**Remedy.** None is needed; the structure is that of a simple algebra, and the relevant group for transformations is $\mathbb{B}^\times$, acting on the elements by multiplication. The point of recording the obstruction is that "the quaternions are a division algebra" does not survive complexification, and the biquaternion algebra must not be used as if it did.

### O12. There are no canonical commutation relations inside the algebra

**Statement.** There are no elements $\tilde{Q}_1,\tilde{Q}_2\in\mathbb{B}$ and no non-zero central scalar $Q_t$ with $[\tilde{Q}_1,\tilde{Q}_2]=Q_te_t$, and no finite-dimensional space on which the algebra acts carries such a pair either.

**Proof.** The doubled scalar part of any commutator vanishes,
$$
2\,\mathrm{Sc}\bigl([\tilde{Q}_1,\tilde{Q}_2]\bigr)=2\,\mathrm{Sc}\bigl(\tilde{Q}_1\tilde{Q}_2\bigr)-2\,\mathrm{Sc}\bigl(\tilde{Q}_2\tilde{Q}_1\bigr)=0,
$$
by cyclicity, whereas $2\,\mathrm{Sc}(Q_te_t)=2Q_t\neq0$. The same argument applies in any finite-dimensional carrier, since the trace there is also cyclic.

**Consequence.** The Heisenberg algebra, and with it position, momentum, and the bosonic creation and annihilation operators, cannot be internalised in $\mathbb{B}$; the one mode the algebra does carry is fermionic, with anticommuting ladder operators (*Fock Space and Creation/Annihilation Operators in Biquaternionic Form*). They require an infinite-dimensional extension, and the extension cannot be bounded: the norm argument of *The Biquaternion Framework and the Canonical Commutation Relation* excludes a bounded pair in any dimension, so unboundedness is part of the obstruction and not a technicality of the standard realisation.

**Remedy.** Work in the space of $\mathbb{B}$-valued functions of the appropriate configuration variables, on which the algebra acts pointwise; the commutator then involves a derivative and the trace argument does not apply. This is the standard route taken by the free-particle and mode-function articles of the corpus.

**A worked import.** The non-commutative arena of *Maxwell's Theory on Non-Commutative Spaces and Quaternions* is an explicit case of that route carried out on the coordinates. It imports $[x_{\imath},x_{\jmath}]=i\mathring{g}_{\imath\jmath}$ on an infinite-dimensional algebra of functions, and there the trace argument above genuinely does not apply — the commutator is not an element of a finite-dimensional algebra and no trace obstruction is met. What the case shows is the **price**: the imported relation fixes a background tensor $\mathring{g}_{\imath\jmath}$ that is not derived from $\mathbb{B}$, is not a Lorentz scalar, and does real work (it deforms the product, breaks duality, and non-linearises the vacuum). So the obstruction should be read as it is stated — no commutation relation *inside* the algebra — and not as a prohibition: the relation is available on an extension, and what must be recorded is that the extension brings an external object with it.

**The remedy read through the transform.** The extension is not a different theory but the same one read on a larger space of functions, and the transform is what keeps the bookkeeping finite. On the space of $\mathbb{B}$-valued square-integrable functions of the configuration variables the biquaternion Fourier transform is $*$-unitary, and it presents that space as a **direct integral of copies of the finite algebra itself**,
$$
L^2(G,\mathbb{B})\;\cong\;\int^{\oplus}_{G^{\vee}}\mathbb{B}\,d\mu(\omega),
$$
a finite direct sum when the configuration group is finite. The infinite dimension is therefore of the assembled kind: the space grows while every fibre stays $\mathbb{B}$, the transform is the isomorphism that exhibits the assembly, and its factorisation into four complex transforms is the same statement in four coordinates. The transform is invertible for every root, so the assembly is root-independent; it is $*$-unitary, and the direct integral an isometry, exactly for the roots with $\rho^{*}=-\rho$, the same dichotomy the Bochner positivity obeys; what is specific to the central clock — the framework's own — is that the transform also **diagonalises the translations**, so that momentum is the fibre label $\omega$ and position the derivative $i\,d/d\omega$. The canonical pair therefore acts **across** the fibres and not inside the algebra, the trace argument does not apply, and O12 is untouched. Positivity is decided one fibre at a time, which is why the transform is also the natural home of the Bochner question (*Biquaternion Continuous Harmonic Analysis*, *Biquaternion Discrete Harmonic Analysis*, *Fourier Analysis on Euclidean Spaces*, *Noncommutative Harmonic Analysis*).

### O13. The algebra has no internal composite structure

**Statement.** The tensor product of two copies of the algebra is not the algebra: $\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\cong M_4(\mathbb{C})\neq\mathbb{B}$. There is no tensor factorisation of a single copy into two subsystems.

**Proof.** The two complex dimensions differ,
$$
\boxed{\;\dim_\mathbb{C}\bigl(\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\bigr)=16\neq4=\dim_\mathbb{C}\mathbb{B}\;},
$$
and the dimension of the tensor square is the product of the two dimensions.

**Consequence.** The two parts of an element are not two subsystems; they are the two amplitudes of a single two-level system. A pair of qubits, and therefore entanglement as a resource, is not described by $\mathbb{B}$, and the Bloch ball is not closed under composition.

**Remedy.** Pass to tensor powers $\mathbb{B}^{\otimes n}$ or to the tensor powers of the space the algebra acts on; the resulting state spaces are the higher-dimensional generalisations of the Bloch ball, not products of copies of it.

*Reading of the symbol.* $\mathbb{B}^{\otimes n}$ is the tensor power over $\mathbb{C}$, isomorphic to $M_{2^{n}}(\mathbb{C})$ on $S^{\otimes n}=\mathbb{C}^{2^{n}}$ (see [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html)); the generalisations are of the state space of $M_{2^{n}}$, not of the biquaternion algebra.

### O14. The norm-preserving unit is forced into the centre

**Statement.** There is no quantum dynamics over $\mathbb{B}$ that preserves the Hermitian norm for every Hermitian generator and whose unit is a non-central root of $-e_t$. A dynamics $\tilde{Ζ}\,\partial/\partial r'_t\tilde{Ξ}=2\pi\,\tilde Q_\Psi\tilde{Ξ}$, with $\tilde{Ζ}$ a root of $-e_t$, preserves the Hermitian norm for every $\tilde Q_\Psi\in\mathbb{B}_{\Psi}$ only if $\tilde{Ζ}=\pm i e_t$.

**Proof.** The generator is $-2\pi\,\tilde{Ζ}\,\tilde{Q}_{\Psi}$, so its Hermitian conjugate is $-2\pi\,\tilde{Q}_{\Psi}\,\tilde{Ζ}^{\dagger}$; anti-Hermiticity of the generator for all $\tilde Q_\Psi\in\mathbb{B}_{\Psi}$ therefore reads $-\tilde Q_\Psi\tilde{Ζ}^\dagger=\tilde{Ζ}\tilde Q_\Psi$ for all $\tilde Q_\Psi\in\mathbb{B}_{\Psi}$, which at $\tilde Q_\Psi=e_t$ forces $\tilde{Ζ}^\dagger=-\tilde{Ζ}$ (so a general root of $-e_t$, which need not be anti-Hermitian, is excluded) and then requires $\tilde Q_\Psi\tilde{Ζ}=\tilde{Ζ}\tilde Q_\Psi$ for all $\tilde Q_\Psi\in\mathbb{B}_{\Psi}$, hence $\tilde{Ζ}$ central. The central roots of $-e_t$ are $\pm i e_t$. The non-central root $\vec{Ζ}=\vec e_z$ with $\tilde Q_\Psi=i\vec e_x$ gives the generator $-2\pi\,i\,\vec e_{y}$, which is Hermitian and generates a non-$*$-unitary flow.

**Consequence.** The framework cannot realise a genuinely "biquaternionic" quantum physics whose evolution preserves the norm for the full class of Hermitian generators: that demand collapses the scalar field to the centre $\mathbb{C}$, and the algebra acts as an algebra of operators over that field. A non-central unit is not excluded outright, but its reach is exactly its commutant: $\vec{Ζ}=\vec e_x$ gives $-2\pi\,\vec e_{x}\,\tilde{H}_{\Psi}$, which is anti-Hermitian for precisely those $\tilde Q_\Psi$ commuting with $\vec e_x$, and Hermitian — hence norm-violating — for $\tilde Q_\Psi=i\vec e_y$, say. The alternative units $\vec e_x,\vec e_y,\vec e_z$, and more generally the unit pure quaternions, are roots of $-e_t$ and are available as algebraic structures, but not as units of a norm-preserving dynamics; the elements $i\vec e_{\imath}$ are not roots of $-e_t$ at all, since $(i\vec e_{\imath})^2=+e_t$.

**Remedy.** Either give up norm preservation — which departs from quantum physics — or restrict the class of generators to those commuting with the chosen $\tilde{Ζ}$ — which singles out a subtheory. The framework's own choice is the third: accept that the scalar field is $\mathbb{C}$, and read $\mathbb{B}$ as an algebra of operators over it, which is what makes the state space, the plain form and the unitarity group work.

## IV. Obstructions of the Sector Structure

### O15. The two sectors do not form an algebra grading

**Statement.** The decomposition $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ is not a grading of the associative algebra: $\mathbb{B}_{\Psi}$ is not a subalgebra, and the product of two Hermitian elements need not be Hermitian. The decomposition is a grading of the commutator only.

**Proof.** For the Hermitian elements $i\vec e_x,i\vec e_y$,
$$
(i\vec e_x)(i\vec e_y)=i^2\vec e_x \vec e_y=-\vec e_z\in\mathbb{B}_{\Phi},
$$
which is anti-Hermitian; so $\mathbb{B}_{\Psi}\mathbb{B}_{\Psi}\not\subseteq\mathbb{B}_{\Psi}$. More precisely, products and commutators behave as
$$
\boxed{\;\mathbb{B}_{\Psi}\mathbb{B}_{\Psi}\subseteq\mathbb{B}_{\Psi}+\mathbb{B}_{\Phi},
\qquad
[\mathbb{B}_{\Psi},\mathbb{B}_{\Psi}]\subseteq\mathbb{B}_{\Phi},
\qquad
[\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}]\subseteq\mathbb{B}_{\Psi}\;},
$$
the last two verified numerically on random elements of each sector. The commutator therefore grades the real Lie algebra $\mathbb{B}$ under $[\cdot,\cdot]$, while the product mixes the sectors.

**Consequence.** The material and informational subspaces cannot be treated as independent algebras. An observable's product with another observable is not an observable in general; only (anti-)commutators, or the trace, respect the split.

**Remedy.** Use the sector decomposition kinematically, to organise the components of a state and the two conjugate linear structures, and use the commutator or the Jordan product when a bilinear operation is needed.

### O16. The Hermitian sector carries no intrinsic complex structure

**Statement.** Multiplication by $i$ exchanges the two sectors, $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$, so $\mathbb{B}_{\Psi}$ is not a complex vector space. The Hermitian elements cannot be a complex Hilbert space in their own right.

**Proof.** For every basis element of $\mathbb{B}_{\Psi}$, $i(i\vec e_{\imath})=-\vec e_{\imath}$ for $\imath\in\{x,y,z\}$ and $i e_t=ie_t$, so
$$
\boxed{\;i\mathbb{B}_{\Psi}=\mathrm{span}_\mathbb{R}\{ie_t,\vec e_x,\vec e_y,\vec e_z\}=\mathbb{B}_{\Phi}\;}.
$$

Since the two subspaces intersect only at zero, no non-zero Hermitian element is $i$ times a Hermitian element.

**Consequence.** The complex structure is carried by the elements themselves: $i\tilde{Q}$ is another element, and the Hermitian form pairs two elements. The observables are the Hermitian elements, a real vector space, and must be handled as such. Treating $\mathbb{B}_{\Psi}$ as a complex Hilbert space is the characteristic error this catalogue is concerned to exclude.

**Remedy.** Keep the complex structure on the elements and the real structure on the observables; the two are related by the map $\tilde{Q}\mapsto\tilde{Q}\tilde{Q}^{*}$, which sends an element to a Hermitian element.

### O17. The two parts of an element are not canonical

**Statement.** No direction is singled out by the algebra. The split of an element into its two parts $\tilde{Q}_L$ and $\tilde{Q}_R$ is taken with respect to a declared direction, so different directions give different splits, carried into one another by a $*$-unitary element. The parts are the eigenspaces of $\tilde Q\mapsto-i\tilde Q\vec u$ (right multiplication by the declared direction), equivalently the minimal left ideals $\mathbb{B}\tilde e_\pm$ with $\tilde e_\pm=\tfrac12(e_t\pm i\vec u)$.

**Proof.** The two parts take the two values, $-1$ and $+1$, of the chirality of the declared direction, and the directions form $\mathbb{RP}^2$, on which the $*$-unitary group acts transitively; no direction, and hence no split, is fixed by the whole group. Two directions are carried into one another by a $*$-unitary element, which carries one split to the other, so the splits are all equivalent and none is distinguished.

**Consequence.** The identification of the two parts of a state — and with it the material and informational bookkeeping — requires a declared direction; the split is canonical only up to $*$-unitary equivalence. Physical predictions are invariant under the choice, but the bookkeeping is not.

**Remedy.** Declare the direction once, keep it fixed within a calculation, and verify that any statement of interest is invariant under a $*$-unitary change of it. The isomorphism between two splits is not a canonical identification, and statements that depend on it must be shown to be direction-independent.

## V. Obstructions of Dynamics and Interpretation

### O18. The algebra selects no time and no Hamiltonian

**Statement.** There is no element or operation of $\mathbb{B}$ that represents the time derivative or selects a Hamiltonian. The dynamics must be supplied from outside. What is absent is the *selection* of one generator among the many: every Hermitian element $\tilde H_{\Psi,\mathrm{ham}}\in\mathbb{B}_{\Psi}$ generates a $*$-unitary flow, so a Hamiltonian is an element of the algebra once it is declared — as the remedy below and the corpus's five Hamiltonian carriers record — but the algebra alone picks none.

**Proof.** The derivations of a finite-dimensional central simple algebra are inner: every derivation of $\mathbb{B}$ is of the form $\mathrm{ad}_{\tilde{Q}}$ for some $\tilde{Q}$. Every such derivation is frozen on the centre and generates a conjugation flow; none of them is a distinguished time translation, and there is no element of the algebra that can be picked out as the generator of physical time. The Schrödinger equation $i\,\partial/\partial r'_t\tilde{Ξ}=2\pi\,\tilde H_{\Psi,\mathrm{ham}}\tilde{Ξ}$ therefore introduces both $\partial/\partial r'_t$ and $\tilde H_{\Psi,\mathrm{ham}}$ as external data.

**Consequence.** The framework derives no arrow of time and no equation of motion from its algebra; the dynamical law is a posit, and so is the identification of the central parameters that accompany it.

**Remedy.** Import the Hamiltonian and the time parameter, as every quantum theory does; the algebraic contribution is the form of the evolution ($*$-unitary, norm-preserving, generated by a commutator), not its generator. For thermodynamics a second import is required, a semigroup that is not a group; the sharpening below states it. An additional theory in the corpus, [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), takes the negative of this row as its ceiling: with no time and no generator no rate of events can be written down, so it cannot host the collapse dynamics it discusses.

**The sharper consequence: no reversible motion is a thermal motion.** O18 says the dynamics must be imported. The sharpening is that importing a Hamiltonian does not give thermodynamics.

**Every reversible motion of the state space is a congruence that preserves $2\,\mathrm{Sc}$, and it preserves the radius.** The derivations are inner, so a Hamiltonian flow is $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ with $\tilde U=\exp(-i\tilde H_{\Psi,\mathrm{ham}} t)$, and it preserves both the trace $2\,\mathrm{Sc}$ and the quaternionic norm. Since $N=\tfrac14(1-r^{2})$ on the slice, the radius $r=\lvert\vec s_\Psi\rvert$ is a function of the norm alone and is preserved with it. Verified on five hundred random Hermitian generators, with and without a central part and over a random duration: the radius of a random state is restored to $9.4\times10^{-16}$ and $2\,\mathrm{Sc}$ to $8.9\times10^{-16}$.

**The thermal family moves the radius monotonically, so no two of its points lie on one orbit.** For $\lvert\vec h_\Psi\rvert=1.7$,

| $\beta$ | $0$ | $0.5$ | $1$ | $2$ | $4$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- |
| $r=\tanh\beta\lvert\vec h_\Psi\rvert$ | $0$ | $0.691069470$ | $0.935409071$ | $0.997774928$ | $0.999997519$ | $0.999999999997$ |
| $N=\tfrac14(1-r^{2})$ | $0.25$ | $0.130606$ | $0.031252$ | $1.11\times10^{-3}$ | $1.24\times10^{-6}$ | $1.54\times10^{-12}$ |

The orbit of a state under the Hamiltonian flows is the sphere of constant $r$. The thermal family is a diameter of the ball, and it meets each sphere once per value of $\lvert\beta\rvert$ — at the two antipodal points $\pm\vec u_\Psi$. A thermal change is a motion *between* spheres, and no Hamiltonian flow moves between them.

**This is not a restatement of O18 and it is not weaker than O18.** O18 records that the algebra selects no time and no Hamiltonian; its remedy imports both. The sharpening is that the remedy is not sufficient for thermodynamics. A Hamiltonian supplies a one-parameter group of automorphisms; every such group preserves the radius; and a temperature change is a motion across the level sets of the radius. **What carries a temperature is a semigroup of non-invertible maps, and no inner derivation generates one**, because a derivation's flow is a group of automorphisms and an automorphism is invertible by construction.

**A Lorentz boost is not a counterexample, and the distinction is worth stating.** A boost is a congruence but not one that preserves $2\,\mathrm{Sc}$: it carries a state off the slice, and its projected action changes the radius by velocity addition. That is why a boost is not a *motion of the state space* at all — the companions *Impurity in a Boosted Frame* and *The Mass Shell and the Scalar Part: What a Congruence Preserves* carry the point. The reversible category on the state space is the unitary one, and it is exactly the category in which the radius is fixed.

**So the import O18 requires is larger than its remedy states.** It is not the time parameter and a generator; it is those *and* a channel semigroup — a family of maps that shrinks the ball toward a fixed point, is affine on it, and is not a congruence. The companion *The Gibbs Path Is Not a Group Orbit* exhibits the member: the mixture with the identity, affine to the last digit, trace-preserving, with the semigroup law exact to machine precision, and no group element anywhere in it. The companion *The Mass Shell and the Scalar Part: What a Congruence Preserves* supplies the algebraic reason the group cannot be the vehicle: a congruence preserves the norm of the element, so it cannot move the radius, and the radius is the entire thermal coordinate.

**The remedy stated above is therefore too short.** The full remedy is not "import the dynamics" but "import the dynamics and a semigroup that is not a group", and the two imports are independent: the first supplies evolution, the second supplies irreversibility.


### O19. The measurement problem is not addressed by the algebra

**Statement.** No element or operation of $\mathbb{B}$ selects a measurement outcome, a pointer basis, or a collapse. The algebraic structure is compatible with any of the standard interpretations and with none in particular.

**Proof.** By O1 there is no canonical maximal commutative subalgebra, so no preferred outcome basis is singled out; by O2 there is no non-trivial central split, so there are no algebraic branch labels; and by O18 there is no extra dynamics to break the $*$-unitary evolution. The three ingredients that a solution needs — a preferred basis, branch labels, or modified dynamics — are all absent.

**Consequence.** The framework's reformulation of quantum physics in biquaternionic form is a reformulation of the kinematics and of the norm structure, not a resolution of the measurement problem.

**Remedy.** Address the problem with added structure: a collapse dynamics, a decoherence mechanism, or an interpretation. The companion article *The Measurement Problem in Algebraic Form* sets out the options in this framework's language. The declared-context dictionary adds the Boolean skeleton and does not close O19: its conditional update is labelled by the index and no index is selected, the dephasing channel averages the two outcomes, and the state segment's endpoints are reached only by the rank-one conditional update ([The Classical Domain as a Declared Context](the-classical-domain-as-a-declared-context-a-dictionary-for-copenhagens-formal-skeleton.html)). An additional theory in the corpus, [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), replies with a candidate record criterion and a reading of the first absence; it does not close O19.

### O20. No algebraic origin of scale

**Statement.** The algebra contains no scale: it is invariant under the simultaneous rescaling of all its elements, and it admits no relation that could fix a mass, a length, or an energy.

**Proof.** Every defining relation $\vec e_{\imath}^2=-e_t$ for $\imath\in\{x,y,z\}$, $\vec e_{\imath}\vec e_{\jmath}=\epsilon_{\imath\jmath\ell}\vec e_{\ell}$ for $\imath\neq\jmath$, $i^2=-1$ is scale-free. A central element $Q_te_t$ satisfies no equation with a numerical solution by O4; and the biquaternion norm is quadratic, so it rescales by the square of the element. No combination of the relations produces a number with the dimensions of a physical scale.

**Consequence.** The framework cannot explain the origin of mass or of any dimensionful parameter; masses enter through central coefficients such as $m e_t$.

**Remedy.** Import the scales as data, or obtain them from a structure external to the algebra — a dynamical mechanism, a boundary condition, or a symmetry-breaking sector. The catalogue records that they are not algebraic consequences of $\mathbb{B}$.

**What an imported scale does.** The non-commutative arena of *Maxwell's Theory on Non-Commutative Spaces and Quaternions* shows that an imported scale does not stay passive. The scale enters as the coordinate commutator, $[x_{\imath},x_{\jmath}]=i\mathring{g}_{\imath\jmath}$ with $\theta$ of dimension $(\text{length})^2$, and it immediately does work: it deforms the product of functions, makes the vacuum of the theory non-linear, breaks the dual symmetry, and produces a non-zero trace in the stress tensor at tree level. This is the closest thing the corpus holds to a **worked example of O20's remedy**, and it illustrates why the remedy is stated as an import rather than as a construction: the algebra supplies no scale, and the object that supplies one also changes the theory it is imported into. Note also that this single import answers **O12** at the same time — the same deformation supplies both the scale and the commutation relation — so the two obstructions are met together and at one price.

### O21. No stable classical sector under a generic dynamics

**Statement.** No maximal commutative subalgebra is invariant under a generic $*$-unitary evolution. Consequently no pointer basis is preserved by the dynamics.

**Proof.** Conjugation by a $*$-unitary element implements a rotation of the Bloch sphere; a generic rotation maps a given axis $\vec u$ to a different axis, and hence maps $\mathbb{A}_{\vec u}$ to $\mathbb{A}_{\vec u_2}$ with $\mathbb{A}_{\vec u_2}\neq\mathbb{A}_{\vec u}$ by O1. A subalgebra is invariant under a one-parameter $*$-unitary group only if its axis is fixed by the corresponding rotation, i.e. only if the axis is an eigenvector of the Hermitian generator, a non-generic condition.

**Consequence.** Classicality in this framework cannot be a permanent algebraic property of a subsystem; it must be emergent, contextual, or maintained by a mechanism external to the closed $*$-unitary evolution.

**Remedy.** Appeal to decoherence, coarse-graining, or a selected context, which are statistical or interpretive inputs. The companion articles on the quantum–classical divide and on the informational aspects treat these routes. The constructive form of the selected context is the declared-context dictionary: $\mathbb{A}_{\vec u}$, its Boolean idempotents, its state segment and the dephasing channel. It reproduces the formal skeleton of a classical record, and it is preserved exactly by the normalizer of $\mathbb{A}_{\vec u}$; a generic Hamiltonian moves the axis, which is O21. The dictionary is not a primitive classical domain ([The Classical Domain as a Declared Context](../articles_physics/the-classical-domain-as-a-declared-context-a-dictionary-for-copenhagens-formal-skeleton.html)). The normalizer is exact: $N(\mathbb{A}_{\vec u})=\mathbb{T}^2\rtimes\mathbb{Z}_2$ — the diagonal phases of the two projectors and the exchange of the two projectors; for $n$ qubits $\mathbb{T}^{2^n}\rtimes S_{2^n}$; a Hermitian $H$ generates a flow that keeps the axis iff $[H,i\vec u]=0$, i.e. $H$ is block-diagonal in the Peirce basis. **Stability is commutation**, and the set of evolutions preserving the context is a proper submanifold of the unitary group ([The Normaliser of a Declared Context: Which Evolutions Keep the Axis](the-normaliser-of-a-declared-context-which-evolutions-keep-the-axis.html)). O21 is therefore quantitative: the axis is kept by its normaliser and by nothing else.

## VI. Obstructions of the Action by Multiplication

### O22. Multiplication is value-blind

**Statement.** Every operation that $\mathbb{B}$ supplies is a **product** $\tilde{Q}\mapsto a\tilde{Q}b$, and a left multiplication acts by the same element on the two parts: $(a\tilde{Q})_L=a\tilde{Q}_L$ and $(a\tilde{Q})_R=a\tilde{Q}_R$. The parts here are the chirality parts of O17, the minimal left ideals at the declared direction, not the sector split $\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$. A left multiplication therefore cannot give the two parts inequivalent actions, and it cannot exchange them. The exchange exists, but only as a right multiplication by an element that anticommutes with the declared direction — by $\vec e_x$, when the direction is $\vec e_z$. What the algebra cannot supply is an element $a$ with $a\tilde{Q}=i\tilde{Q}\vec e_x$ for every $\tilde{Q}$: the parity-reflecting product is not a left multiplication, and neither is the chiral connection coupling that the electroweak theory requires, nor the internal operations of charge conjugation and parity, nor the energy-sign split. None of these is the action of an element on the left.

**Proof.** A left multiplication carries each part to itself multiplied on the left — that is the content of $(a\tilde{Q})_L=a\tilde{Q}_L$ and $(a\tilde{Q})_R=a\tilde{Q}_R$ — so the same element acts on both parts, and an inequivalent action would need two different elements. An exchange by left multiplication would need $a\tilde{Q}_L=\tilde{Q}_R$ for every element, hence $a\tilde{Q}_L=0$ whenever $\tilde{Q}_R=0$, so $a=0$. The right multiplication $\tilde{Q}\mapsto\tilde{Q}\vec e_x$ does exchange the two parts under the direction $\vec e_z$, since $\vec e_x$ anticommutes with $\vec e_z$; both facts were checked numerically on generic elements. The corpus records the consequence object by object: the central phase is vector-like so its cubic trace cancels (*Anomalies and Anomaly Cancellation*); the non-abelian action is a left multiplication and cannot give the two parts inequivalent actions (*Custodial Symmetry and the Rho Parameter*); the chiral coupling is the layer the framework does not reach (*The W and Z Bosons*); the internal operations of $C$ and $P$ are odd and have no representative in $\mathbb{B}$ (*The CPT Theorem*). These are one property, stated four times.

**Consequence.** The framework's entire apparatus — the gradient, the rotors, the connection actions, the mass, the phase — is multiplicative and left-acting, and therefore vector-like. The discrete operations and the energy-sign split are not defects of a particular realization but consequences of the mechanism that carries them. The Feynman contraction is the mildest instance: because $\mathbb{B}$ carries a first-order operator of its own, the even gradient $\tilde\nabla_\Phi$, the contraction's *role* is taken over inside the algebra, so it is a change of notation rather than a loss. The others have no such substitute.

**Remedy.** Separate the two mechanisms of *Element and Operator Representations: The Three Actions*: multiplication on the elements and conjugation on the algebra are what the algebra supplies, and both are available; anything that must exchange the two parts is carried by a right multiplication together with the declared direction, or not at all. The discrete operations remain outside the algebra, as the CPT article records, and the chiral structure is an import. The vector-like property is a fact about $\mathbb{B}$, not about any chosen symmetry group, and no choice of group removes it.

## VII. Obstructions of the Brackets

### O23. No conjugation-carrying bracket closes (the three Jacobi failures)

**Statement.** The four general products supply four antisymmetric parts. The plain bracket is $\tilde Q_1\wedge\tilde Q_2=\tfrac12(\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1)$, the antisymmetrisation of the plain product; **three** of the four fail the Jacobi identity: the antisymmetrised quaternionic product $\tilde Q_1\wedge_{\natural}\tilde Q_2=\tfrac12(\tilde Q_1^{\natural}\tilde Q_2-\tilde Q_2^{\natural}\tilde Q_1)$, its quaternionic sesquilinear companion $\wedge_{\natural*}$, and the plain sesquilinear bracket $\wedge_{*}$ carried by the state pairing. The plain bracket is the exception: it closes, and it is the one Lie product of the twelve, because its parent product is associative. But the plain bracket vanishes whenever either argument is central and carries no conjugation, so the three brackets that carry a conjugation — the ones the framework's interference and quantum pairings need — are exactly the three that fail. The algebra therefore supplies a Lie product only where no conjugation is involved.

**Proof.** The failure is the **associator defect** of the parent product and not an accident of the witness. The plain bracket is the antisymmetrisation of the only associative parent and closes; the other three carry a conjugation and do not. The counts over the $512$ triples of the basis are those of *Comparison of the Four Products, Their Forms and Their Halves*: $\wedge_{*}$ fails on $252$ triples, $\wedge_{\natural}$ on $144$, $\wedge_{\natural*}$ on $72$. The sparsest witness is that of $\wedge_{\natural*}$: on the triple $(\vec e_x,\vec e_x,i\vec e_y)$ the cyclic Jacobi sum is a non-zero multiple of $i\vec e_y$, and no real triple witnesses the failure, because on real elements $\wedge_{\natural*}=\wedge$, the plain Lie bracket $\tfrac12[\cdot,\cdot]$ (*Comparison of the Four Products*).

**Consequence.** The Lie structure the framework does carry is the **plain** bracket and its derived bracket on the vector subspace, where it is the cross product on $\mathbb{C}^3$, equivalently $\mathfrak{sl}(2,\mathbb{C})$. The bracket that must carry conjugation and interference does not close. For the quaternionic wedge the derived bracket still closes on $\mathbb{B}_{V}$ as $\mathfrak{sl}(2,\mathbb{C})$, the identity being carried by the rotations and the obstruction by the boost-like mixed terms $Q_{1t}\vec Q_2-Q_{2t}\vec Q_1$ (*The Physical Interpretation of the 12 Products*), so its failure is the extension of the derived bracket to the whole algebra and not a failure of the derived bracket itself. For the state pairing there is no derived rescue: interference has no Lie algebra, so the antisymmetric pairing of two states cannot be the generator of a group.

**Remedy.** Read the failure measurements as the low operations of a **higher structure**: the associator and the Jacobi defect are the first terms of an $A_\infty$ and an $L_\infty$ algebra, and the repair is to state the higher identities rather than to look for a bracket that closes (*The Physical Interpretation of the 12 Products*; *A-Infinity and L-Infinity Algebras*).

## Why There Are Exactly Three Charge Classes

**This entry of the catalogue is a classification rather than an impossibility, and it is the only one of its kind here.** Frobenius' theorem leaves exactly three finite-dimensional real division algebras — $\mathbb{R}$, $\mathbb{C}$ and $\mathbb{H}$ — so a charge that is a division ring is real, complex or quaternionic and nothing else. **A fourth class cannot exist**, and no construction inside the algebra can manufacture one.

**"Truly neutral" is not a fourth class; it is the real one.** A real charge is a central scalar, and the field it acts on is real, so the particle is its own antiparticle for the reason the class $\mathbb{R}$ gives and not for a reason of its own. The three names — charged, neutral, truly neutral — are the classes $\mathbb{C}$, $\mathbb{H}$ and $\mathbb{R}$ in that order, and the counting is exhaustive by theorem.

**Why this belongs in a catalogue of obstructions.** Every other entry says what the algebra cannot do; this one says what nothing can do, and the difference is worth keeping: the list is closed by a classical theorem, so a search for a fourth charge class is not hard but impossible.

## The Catalogue in One Table

| Obstruction | Algebraic locus | Remedy |
|---|---|---|
| O1 no canonical MASA | transitive action on the directions | choose a context: $C(\tilde H)\cong\mathbb{C}\oplus\mathbb{C}$, axes $\mathbb{RP}^2$ |
| O2 no central split | the only central elements equal to their square are $0$ and $e_t$ | adjoin a label algebra |
| O3 centre acts trivially on states | $Z(\mathbb{B})\cong\mathbb{C}$ | none needed |
| O4 parameters not determined | centrality of the parameters | import the data |
| O5 biquaternion norm indefinite | inertia $(1,3)$ on $\mathbb{B}_{\Psi}$ | use the Hermitian form for positivity |
| O6 biquaternion norm vanishes on states | N-null cone of the boundary | read the metric from the second variation |
| O7 no form both canonical and positive | scale-free relations | state the normalization |
| O8 no Bures metric | flat quadratic form | import the Fisher metric |
| O9 no intrinsic norm | representation required | fix the representation once |
| O10 $G_N\neq \mathrm{U}(2)$ | multiplicativity of the norm | separate the two preservation problems |
| O11 zero divisors | the algebra is four-complex-dimensional | none needed |
| O12 no commutator with a central value | cyclicity of the trace | pass to function spaces |
| O13 no internal tensor factorisation | dimension count | use $\mathbb{B}^{\otimes n}$ |
| O14 unit forced central | norm preservation for all $\tilde Q_\Psi\in\mathbb{B}_{\Psi}$ | accept the complex scalar field |
| O15 sectors not an algebra grading | $\mathbb{B}_{\Psi}\mathbb{B}_{\Psi}\not\subseteq\mathbb{B}_{\Psi}$ | use commutators or the trace |
| O16 no complex structure on $\mathbb{B}_{\Psi}$ | $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$ | put it on the elements |
| O17 the two parts are not canonical | transitive action on the directions | declare the direction and check invariance |
| O18 no time and no selected Hamiltonian | inner derivations only; any Hermitian element is a Hamiltonian once declared | import the dynamics, and a channel semigroup for thermodynamics |
| O19 measurement problem untouched | O1, O2, O18 together | add interpretive structure |
| O20 no algebraic scale | scale-free relations | import the scales |
| O21 no stable classical sector | generic rotations move axes | decoherence, coarse-graining, or a declared context kept by $N(\mathbb{A}_{\vec u})=\mathbb{T}^2\rtimes\mathbb{Z}_2$ |
| O22 multiplication value-blind | a left multiplication acts by the same element on both parts | carry the exchange by a right multiplication and a direction |
| O23 no conjugation-carrying bracket closes | the associator defect of each conjugated product | read the defect as the first operation of a higher structure |

## What the Catalogue Does Not Say

Two clarifications prevent the catalogue from being read as a refutation of the framework.

**It does not say that the algebra lacks a classical domain.** The corpus can write a classical domain **inside** the algebra: for a declared unit direction $\vec u$, the maximal commutative subalgebra $\mathbb{A}_{\vec u}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u)$ with its two idempotents $\tilde\Pi_\pm(\vec u)=\tfrac12(e_t\pm i\vec u)$ is a Boolean bit, and its state segment $\mathcal D_{\vec u}=\{\tfrac12(e_t+s\,i\vec u):-1\le s\le1\}$ carries the Born weight $p_\pm=\tfrac12(1\pm s)$ and the dephasing channel ([The Classical Domain as a Declared Context](../articles_physics/the-classical-domain-as-a-declared-context-a-dictionary-for-copenhagens-formal-skeleton.html)). What the catalogue says is that this domain is **declared**, not primitive: it is not canonical (O1), not a central factor (O2), not preserved by a generic $*$-unitary evolution (O21), and it does not select an outcome (O19). The corpus's disagreement with the thesis that the classical domain is primitive is therefore **not a lack of algebraic apparatus**: the apparatus for a contextual Boolean skeleton is present. The apparatus has a name in the mathematics: it is the algebra of the reduced biquaternions, $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\oplus\mathbb{C}$, which is the centraliser of every non-scalar Hermitian element ([The Centraliser in the Biquaternion Algebra](../articles_maths/the-centraliser-in-the-biquaternion-algebra.html)). The corpus rejects the *thesis* that this domain is primitive — neither central in $\mathbb{B}$ (O2) nor canonical (O1) nor stable (O21) — and not the existence of the domain. The disagreement is with the thesis itself — a primitive classical sector would have to be adjoined, not read off $\mathbb{B}$. This is the constructive side of the catalogue's entry O2 and O21: the context can be declared, and the declaration is an input. The declared context now has a finite calculus: for $n$ declared axes $\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}\cong\mathbb{C}^{2^n}$, with $2^n$ atoms, the probability simplex as state space and $(\mathbb{RP}^2)^n$ copies; it is a finite Boolean algebra and not $C(X)$ — a macroscopic record space would need a limit, a field-theoretic local algebra or an adjoined classical factor ([The Boolean Algebra of n Declared Axes: The Classical Record of n Qubits](the-boolean-algebra-of-n-declared-axes-the-classical-record-of-n-qubits.html)). The same declared datum read in the two sectors is the measurement axis ($i\vec u$, $\tilde\Pi_{\mathrm{id},\pm\pm}$ in $\mathbb{B}_\Psi$) or the null ray (the two $N$-null elements $i\tilde\Pi_{\mathrm{id},\pm\pm}$ in $\mathbb{B}_\Phi$); the switch $i\cdot$ preserves neither product nor idempotence, so the two readings do not authenticate each other ([One Axis, Two Sectors: The Measurement Axis and the Null Ray](one-axis-two-sectors-the-measurement-axis-and-the-null-ray.html)).

**It does not say that the algebra's positive results are withdrawn.** The state space as the unit-weight slice of the future cone, the transition probability as the normalised Hermitian form, read through the trace, the Fubini–Study metric as the second variation of the biquaternion norm, the Kähler structure, the unitarity theorem and the identification of the centre as the classical sector all stand; they are the content of the preceding articles of the subcategory. The obstructions concern what those structures cannot additionally be asked to do, and every one of them is stated with its remedy.

**It does not say that the algebra has no state module, and it does not say that $\mathrm{SU}(3)$ or $\mathrm{SU}(4)$ is absent from the framework.** O17 says that the *split* of the regular module into two amplitude copies is not canonical; the module itself is. The algebra has exactly one simple module, $S\cong\mathbb{C}^2$, the defining module — the native qubit, fixed by the algebra and not chosen — and every unital module is a direct sum of copies of it. Likewise the intrinsic symmetry ceiling is $\mathrm{U}(2)$ acting on $\mathbb{B}$ itself; in the enlarged carrier $\operatorname{End}_{\mathbb{C}}(\mathbb{B})\cong M_4(\mathbb{C})$ the compact group is $\mathrm{U}(4)\supset\mathrm{SU}(4)\supset\mathrm{SU}(3)$, and the triplet $\mathbb{C}^3\subset\mathbb{C}^4$ is an $\mathrm{SU}(3)$ module. That is the sense in which the particle articles carry the strong group on an enlarged carrier and not as a reading of $\mathbb{B}$ alone (*The Regular Module in the Biquaternion Algebra*; *Expressing Lie Algebras via Biquaternions*).

**Most of the obstructions are shared with ordinary complex quantum physics, and only some are peculiar to the biquaternion setting.** The distinction matters for any assessment of the framework, and it is worth tabulating.

*Shared with complex quantum physics.* The absence of a canonical maximal commutative subalgebra and the absence of a preferred basis are generic facts about any non-commutative observable algebra. The measurement problem, the external status of the Hamiltonian and of the arrow of time, the absence of a derivation of dimensionful parameters, the need for a representation to define a norm, and the impossibility of canonical commutation relations inside a finite-dimensional algebra are equally generic; complex quantum physics meets all of them and answers them with an external Hilbert space, an external Hamiltonian, and an interpretation. An objection to the biquaternion framework on these grounds is an objection to quantum physics as such.

*Specific to the biquaternion framework.* What is distinctive is the coexistence of two quadratic forms with different invariance groups (O5–O10), the fact that the Hermitian sector is not a subalgebra and carries no complex structure (O15–O16), the forcing of the unit into the centre so that no genuinely biquaternionic norm-preserving quantum physics exists (O14), the non-canonicity of the split into the two parts (O17), the use of a two-real-dimensional centre as the whole classical sector, with the resulting absence of superselection structure (O2), and the value-blindness of every operation the algebra supplies (O22), which is the algebraic form of the framework's vector-like obstruction. These are the obstructions that a reader must weigh, and they are the ones that the framework's own discipline — fundamental versus derived — is designed to keep in view.

**A closing balance.** An algebra that could be asked to do everything would determine its own parameters, select its own bases, fix its own scales and contain its own time; no algebra does, and the demand to do so is not a standard of adequacy in physics. What a structural framework owes its reader is an exact account of the division of labour between what its algebra supplies and what must be supplied from outside. The list above is that account for $\mathbb{B}$: the algebra supplies the state space, the two forms, the unitarity group and the centre, and it supplies them exactly; everything else is named, with its remedy, and left where it belongs.

## Physical Readings

Each obstruction has a positive interpretation, and the catalogue is best read as the index of them. The zero divisors are not a defect but the light cone; the absence of a central split is not a defect but the absence of an intrinsic superselection structure (*The Material-Informational Split as a Superselection Structure in Biquaternionic Form*); the failure of commutativity is the orientation of the material composition; and the failure of the sesquilinear brackets to close is the absence of a Lie algebra for interference (O23). Read as a list of interpretations, the catalogue says what the algebra is for each time it says what it cannot do, and its entries are the framework's boundary conditions rather than its defects.

Read as a whole, the catalogue is the framework's **ledger of forbidden structures**: each entry is a structure the algebra cannot host, and the ledger is what a proposed addition must be checked against. It is a ledger of prohibitions and not a list of conservation laws — a forbidden structure is not a conserved quantity — and the interpretation is offered in that precise sense. A further reading of the catalogue as a whole can be named.

- **No-go set for internal symmetry.** The catalogue read as a no-go set says which internal structures the algebra cannot host, and among them is the localisation ceiling: the algebra reaches $SU(2)$ but not $SU(3)$, and it has no central split, so a Standard-Model-like internal group cannot be generated from the algebra alone and must be carried by an enlarged algebra. Boundary: the ceiling is the result of [The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$: No $\mathfrak{su}(3)$ Among the Operators](the-compact-subalgebra-of-the-biquaternions-is-u2.html), and the comparison of the catalogue with a Coleman–Mandula-type ceiling is an interpretation and not a theorem.
- **The spectral-triple obstruction as a worked case.** The entries above are algebraic and stated in the abstract; [The Spectral-Triple Obstruction: Why the Natural Candidate Fails](the-spectral-triple-obstruction-why-the-natural-candidate-fails.html) carries the catalogue's longest worked case. It assembles the framework's own algebra, Hilbert space and Dirac operator into the natural spectral-triple candidate and records the four axioms the candidate fails — self-adjointness for the Hermitian form, bounded commutators, the first-order condition, and the grading — together with the partial KO data that survive. Boundary: the case is an external programme read against the algebra's objects; it establishes no spectral triple and no KO-dimension.
- **Canonical-versus-positive interpretation.** The three quadratic obstructions O5–O7 are one trade-off: the form the algebra fixes canonically, the norm, is indefinite and vanishes on non-zero elements, while the positive form is fixed only up to its scale. Read physically, the canonical form of a relativistic element is indefinite — the norm is the interval, of inertia $(3,1)$ on the material sector — so a positive probability cannot be read from the algebra's own form and must be added, which is the algebraic shape of why a relativistic one-particle description needs an added positive structure rather than an available one. Boundary: the obstructions and the scale-relative repair are proved above and in *Algebra and Element Conventions*; the indefinite inner product of a quantised connection is imported, and whether its identification with the norm on $\mathbb{B}_{\Phi}$ has content beyond the coincidence of inertias is asked and not settled in *Canonical Quantization of the Biquaternion Maxwell Field*; the interpretation adds no derivation.
- **One-mode interpretation.** O12 and O13 read together say that the algebra carries one mode and no internal composition: it has no canonical commutation relation and no internal tensor factorisation, while the two-mode arena is $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$. Read physically, the biquaternion algebra is intrinsically a **one-mode (one-qubit) theory**: the single-mode truncation is exact, the many-mode theory is the tensor tower built over it, and the framework's finite content is exactly one fermionic mode (*Fock Space and Creation/Annihilation Operators in Biquaternionic Form*). Boundary: the interpretation names the mode count and does not supply a field algebra, whose brackets are imported (O12).
- **Basis-freedom interpretation.** O1, O16 and O17 are one statement read on the states: the algebra has no canonical maximal commutative subalgebra, the Hermitian sector no intrinsic complex structure, and an element no canonical split into two parts, so no basis is singled out. Read physically, the framework has no preferred classical frame and no pointer basis of its own — the basis of a measurement is a choice and not a datum of the algebra — which is the algebraic form of the basis-independence of quantum mechanics and the reason the classical sector is a limit or a declared context rather than a canonical subspace (*The Centre of the Biquaternion Algebra as the Classical Sector*; *The Classical Domain as a Declared Context*). The declared axis is not a coordinate: its copy is an $\mathbb{RP}^2$ of directions, one $*$-unitary conjugacy class, canonical only inside the reduced layer; it is kept by exactly its normaliser $\mathbb{T}^2\rtimes\mathbb{Z}_2$ (for $n$ qubits $\mathbb{T}^{2^n}\rtimes S_{2^n}$) and by a Hamiltonian iff $[H,i\vec u]=0$, and a generic $*$-unitary rotates it — stability is commutation ([The Normaliser of a Declared Context](the-normaliser-of-a-declared-context-which-evolutions-keep-the-axis.html)). Boundary: basis-independence is shared with ordinary quantum mechanics; the interpretation states its algebraic origin and does not address the selection rule (O19).
- **Mass is a breaking, not a product.** O22 read forwards: since a left multiplication acts by the same element on the two parts and cannot couple them, a mass term is not a left multiplication but a breaking, which the conventions realise as the right multiplication by $\tfrac12(i\vec e_x-\vec e_y)$. Boundary: the shape of the term is the algebra's, its mechanism and its value are not; the physical statement is developed in *The Quantum–Relativity Tension and the Biquaternion Framework*.
## Summary

The biquaternion algebra $\mathbb{B}$, of four complex dimensions, is the structural spine of the non-relativistic theory, and this article has catalogued its algebraic obstructions in seven groups. In commutativity and the centre: there is no canonical maximal commutative subalgebra, no non-trivial central split, no observable central data, and no internal determination of the theory's parameters, because the centre is the two-real-dimensional $\mathbb{C}e_t$ and it acts trivially on states. In the quadratic forms: the biquaternion norm is indefinite and vanishes on non-zero states, the Hermitian form is positive but fixed only up to its scale, no single form is both canonical and positive, and the statistically distinguished metric of mixed states is not the algebra's flat form; the invariance group of the biquaternion norm, $G_N=\mathrm{U}(1)\cdot SL(2,\mathbb{C})$, is strictly larger than the $*$-unitary group. In finite dimension and zero divisors: the algebra is not a division algebra, it carries no canonical commutation relation, it admits no internal tensor factorisation, and an invertible element that preserves the norm for every Hermitian generator is forced into the centre, so no genuinely biquaternionic quantum physics with a uniform norm-preserving evolution exists. In the sector structure: the split $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ grades the commutator but not the product, the Hermitian sector carries no intrinsic complex structure, and the split of an element into its two parts depends on a declared direction. In dynamics and interpretation: the algebra selects no time, no Hamiltonian, no preferred basis, no scale, and no stable classical sector under a generic evolution — the Hamiltonian and the arrow of time are imported, and a Hamiltonian is a Hermitian element $\tilde H_{\Psi,\mathrm{ham}}\in\mathbb{B}_{\Psi}$ once one is declared, not an object the algebra lacks. The selected context is $C(\tilde H)=\mathbb{C}[\tilde H]\cong\mathbb{C}\oplus\mathbb{C}$ for a declared non-scalar Hermitian $\tilde H$, canonical inside the reduced biquaternion layer and chosen in $\mathbb{B}$ (axes $\mathbb{RP}^2$), kept exactly by its normaliser $\mathbb{T}^2\rtimes\mathbb{Z}_2$ (for $n$ qubits $\mathbb{T}^{2^n}\rtimes S_{2^n}$), with the $n$-axis record the finite Boolean algebra $\mathbb{C}^{2^n}$ and not $C(X)$. In the action by multiplication: every operation the algebra supplies is a product, and a left multiplication acts by the same element on the two parts of an element, so the framework's apparatus is vector-like by construction and the chiral structure, the discrete operations and the energy-sign split are external. In the brackets: the one Lie product of the twelve is the plain bracket, and the three brackets that carry a conjugation fail, so no bracket the framework's interference and quantum pairings need is a Lie algebra, and the failures are read as the first operations of a higher structure.

Each obstruction is proved from the defining relations and is stated with its consequence and its remedy. The catalogue's purpose is not to fault the framework but to locate exactly where the algebra's resources end: at a chosen context, an extended space of functions, an imported statistical metric, or a physical posit. Most of the obstructions are shared with ordinary complex quantum physics and are not peculiar to the biquaternion setting; the distinctive ones concern the coexistence of two forms, the non-algebraic nature of the sector split, the centralisation of the unit, the minimality of the classical sector, and the value-blindness of left multiplication — and these are the items on which the framework should be judged.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ for $\imath\in\{x,y,z\}$ |
| $i$ | Central scalar imaginary, $i^2=-1$ |
| ${}^{*}={}^{\natural}\circ\bar{\cdot}$ | Hermitian conjugation |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | Hermitian and anti-Hermitian subspaces |
| $Z(\mathbb{B})=\mathbb{B}_{C}=\mathbb{C}e_t$ | Centre of $\mathbb{B}$; the series symbol is $\mathbb{B}_{C}$ |
| $2\,\mathrm{Sc}(\tilde{Q})=2Q_t$ | Doubled scalar part, $2\,\mathrm{Sc}(e_t)=2$ |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm; $\mathbb{B}^{\times}=\{\tilde{Q}:\langle\tilde{Q}\rangle_{\natural}\neq0\}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}=\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$ | Hermitian form, positive definite with $\langle e_t\rangle_{*}=1$ |
| $\tilde Q_{\mathrm{id}}(\vec u)=\tfrac12(e_t+i\vec u)$ | Pure state of the declared direction $\vec u$, null under $\langle\cdot\rangle_{\natural}$ |
| $\mathbb{A}_{\vec u}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u)$ | Maximal commutative subalgebra |
| $B^2=(\vec Q,\vec Q)=Q_x^2+Q_y^2+Q_z^2$ | Square of the vector part; $N=Q_t^2+B^2$, radiality $B^2\neq0$ |
| $\tilde{Q}_L$, $\tilde{Q}_R$ | The two parts of an element, the values $-1$ and $+1$ of the chirality of the declared direction; left multiplication keeps the letter |
| $\mathrm{U}(2)$ | Norm-preserving ($*$-unitary) group |
| $G_N=\mathrm{U}(1)\cdot SL(2,\mathbb{C})$ | Biquaternion-norm-preserving group, $\dim_\mathbb{R}=7$ |
| $\mathrm{ad}_{\tilde{Q}}$ | Inner derivation $[\tilde{Q},\cdot]$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | The plain bilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |

## Further Reading

- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- N. Jacobson, *Structure of Rings* (American Mathematical Society, 1956), for central simple algebras, their derivations, and their maximal commutative subalgebras.
- R. S. Pierce, *Associative Algebras* (Springer, 1982), for the structure of full matrix algebras and their simplicity.
- Y. A. Drozd and V. V. Kirichenko, *Finite Dimensional Algebras* (Springer, 1994), for zero divisors, the Wedderburn theorems, and the structure theory of finite-dimensional algebras.
- B. Farb and R. K. Dennis, *Noncommutative Algebra* (Springer, 1993), for central simple algebras, the tensor product of matrix algebras, and the inner derivation property.
- G. Birkhoff and J. von Neumann, "The logic of quantum mechanics", *Annals of Mathematics* **37**, 823 (1936), for the algebraic setting of quantum propositions and the role of the scalar field.
- H. Weyl, *The Theory of Groups and Quantum Mechanics* (Dover, 1950), for the algebraic treatment of quantum kinematics and the origin of the complex field.
- G. G. Emch, *Algebraic Methods in Statistical Mechanics and Quantum Field Theory* (Wiley-Interscience, 1972), for superselection sectors, central projections, and the algebraic formulation of the measurement problem.
- N. P. Landsman, *Foundations of Quantum Theory: From Classical Concepts to Operator Algebras* (Springer, 2017), for the quantum–classical divide, Gelfand duality, and the limitations of algebraic reformulations.
- S. Adler, *Quaternionic Quantum Mechanics and Quantum Fields* (Oxford University Press, 1995), for the quaternionic scalar-field programme, its unitarity conditions, and the obstructions it meets.
- E. Artin, *Geometric Algebra* (Interscience, 1957), for the biquaternion norm, its multiplicativity, and the identification of the unit-norm group with the double cover of the Lorentz group.
- M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information* (Cambridge University Press, 2000), for composite systems, the tensor product of qubits, and the Bloch-ball picture of a single qubit.

*The boundary in the general theory.* [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](../articles_maths/classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html) states the ten requirements and the minimal complex case, and all ten requirements hold at $\mathbb{B}\cong M_2(\mathbb{C})$; the obstructions of this catalogue are not failures of those requirements but the limits of what the algebra supplies once the theory they define is read on it.
