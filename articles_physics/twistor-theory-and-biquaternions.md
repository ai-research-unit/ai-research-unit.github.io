# __Twistor Theory and Biquaternions__

----> <a href="../articles_physics_simplified/twistor-theory-and-biquaternions_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Twistor theory is the programme, initiated by Roger Penrose in the 1960s, that recasts spacetime physics in the complex geometry of a four-dimensional complex vector space, **twistor space** $T$ [Penrose 1967; Penrose and Rindler 1986]. Its elementary object, the **twistor**, is built from a pair of two-component Weyl spinors, and its central observation is that the conformal and null structure of complexified Minkowski space is encoded in the incidence geometry of twistors.

The biquaternion framework of this series is built on the complexified quaternion algebra $\mathbb{B} = \mathbb{C}\otimes_{\mathbb{R}}\mathbb{H} \cong M_2(\mathbb{C})$. The two programmes are often treated as distant relatives. This article places them side by side and says exactly where they agree and where they diverge. The claim is not that either is a version of the other: twistor theory is not biquaternions, and it is not subsumed by them. The two use some of the same algebra to answer different questions. What they share is a foundation — the spinor module $S=\mathbb{C}^2$ and the isomorphism $SL(2,\mathbb{C})\cong \mathrm{Spin}(1,3)$ — and that foundation is standard, older than either programme. What separates them is aim: twistors organise the **conformal group** and **null geometry** and work by complex-projective methods; this framework keeps the observable sector real and treats the complex structure itself as the physics.

The article first outlines the twistor construction, then exhibits the shared module, then distinguishes the several four-complex-dimensional objects that are easily confused, then explains why the twistor has two components and why it carries no product, then reads the reduced biquaternions as a module over twistor space, then compares the treatment of the null cone, and finally states the divergences in aim.

In the potency vocabulary the null cone shared by the two constructions is $\Sigma_{01}\cup\Sigma_{00}$: the scaled idempotents, with coefficient $\digamma_{\mathrm{scl}}=2Q_t$, and the nilpotents. The incidence geometry of the two is the incidence of the first family with its own polar.

## The Twistor Programme in Outline

A **twistor** is an element of $T \cong \mathbb{C}^4$. In two-spinor notation [Penrose and Rindler 1984] it is a pair

$$
Z = (\omega_A,\, \pi_{\bar A}), \qquad A, \bar A \in \{0,1\},
$$

where $\omega_A$ is a left-handed two-component spinor and $\pi_{\bar A}$ a right-handed one. **Projective twistor space** is $\mathbb{PT} = \mathbb{CP}^3$, whose points are complex lines of twistors. Thus a point of $\mathbb{PT}$ is represented by a pair of two-component spinors, not by a single one: the four components of $Z$ are two spinor components of each value.

Twistor space carries a nondegenerate Hermitian form of inertia $(2,2)$. Writing $T = S\oplus\bar{S}$ for the splitting into the left- and right-handed parts, the form is

$$
h(Z,Z_2) = \omega^{*} \pi_2 + \pi^\dagger \omega_2,
$$

and the group preserving it is $\mathrm{U}(2,2)$. Its determinant-one subgroup $SU(2,2)$ is the double cover of the conformal group $SO(2,4)$ of compactified Minkowski space. The conformal group acts **linearly** on $T$; this linearisation of an action that is nonlinear on spacetime is the technical heart of the programme.

The link to spacetime is the **incidence relation**. A point of complexified Minkowski space is a $2\times 2$ complex matrix $x_{A\bar A}$ — Hermitian exactly when the point is real — and it cuts out a two-dimensional complex subspace of $T$, hence a projective line $L_x \subset \mathbb{PT}$, by

$$
\boxed{\;\omega_A = i\sum_{\bar A} x_{A\bar A}\pi_{\bar A}\;}.
$$

For fixed $x$ this is two linear conditions on four unknowns, so the solution space is two-dimensional: a line. Two points $x, y$ are null-separated exactly when their lines meet, and this happens exactly when $\det(x-y) = 0$, the determinant of the $2\times2$ matrix being the Minkowski interval. Thus

$$
\text{points of complexified Minkowski space} \;\longleftrightarrow\; \text{lines in } \mathbb{PT},
$$

and the correspondence is the classical **Klein correspondence**: the space of lines in $\mathbb{CP}^3$ is the four-complex-dimensional Grassmannian $\mathrm{Gr}(2,4)$, which is the conformal compactification of complexified Minkowski space. Real Minkowski space is the family of lines invariant under the conjugation (the reality condition), a real four-dimensional slice inside it. Null geometry is not described by twistors as an afterthought; it is the incidence geometry of lines.

On this base the programme builds three things. The **Penrose transform** represents solutions of the massless free-field equations on spacetime — of each helicity — by elements of sheaf cohomology groups on twistor space, the twist of the sheaf being fixed by the helicity [Penrose 1969; Huggett and Tod 1985]. The **nonlinear graviton** construction represents a class of half-flat (one of the two self-duality conditions, the naming being a convention) Ricci-flat complex spacetimes by deformations of the holomorphic structure of twistor space [Penrose 1976]. The **Ward correspondence** does the same for self-dual Yang–Mills fields [Ward 1977]. The programme is conformally invariant and specific to four dimensions.

## The Shared Foundation: The Weyl Spinor and $SL(2,\mathbb{C})$

The read-list article *The Spinor Module in Biquaternionic Form and Its Lorentz Action* develops the following objects: the algebra $\mathbb{B}\cong M_2(\mathbb{C})$; its unique simple module $S=\mathbb{C}^2$, the **spinor module**; the left- and right-handed Weyl modules $(\tfrac12,0)$ and $(0,\tfrac12)$; the four-component Dirac module $\mathcal{S}_{\mathrm{rep}} = S\oplus\bar{S}$; the one-sided Lorentz action $\tilde{Ξ}\mapsto \tilde{U}\tilde{Ξ}$; the invariant symplectic form $\varepsilon$; and the two-to-one covering $SL(2,\mathbb{C})\to SO^+(1,3)$ whose kernel $\{\pm e_t\}$ acts as $\pm\mathrm{id}$ on spinors and trivially on four-vectors.

Every one of these objects is a twistor-theory object, and this is the honest common ground. In particular, the twistor module is

$$
\boxed{\;T = S\oplus\bar{S} = \left(\tfrac12,0\right)\oplus\left(0,\tfrac12\right) = \Delta_\Phi\;},
$$

which is exactly the Dirac spinor module of that article. A twistor is a Dirac spinor on which the conformal group, not merely the Lorentz group, acts; the extra structure distinguishing a twistor from a Dirac spinor is the Hermitian form $h$ of inertia $(2,2)$, which encodes the conformal metric.

The two programmes therefore start from the same representation-theoretic fact, and both inherit from it the same kinematics of the double cover: the Lorentz group acts projectively on null directions, the spinor is two-valued, and a rotation by $2\pi$ is $-e_t$ on a spinor but $e_t$ on a four-vector. Whatever the differences in aim, the spinor module is not a point of contrast but a point of contact.

## Three Module Structures on $\mathbb{C}^4$

Because $\mathbb{B}\cong M_2(\mathbb{C})$ and $T\cong\mathbb{C}^4$ are both four-dimensional over $\mathbb{C}$, it is tempting to identify them, and to say that twistor space "is" the biquaternion algebra $(\mathbb{P}(\mathbb{B})\cong \mathbb{PT})$ as projective spaces. The identification is misleading, and it is worth separating the three distinct $SL(2,\mathbb{C})$-module structures that live on a four-complex-dimensional space in this neighbourhood.

| Space | Action of $SL(2,\mathbb{C})$ | Isomorphism class |
|---|---|---|
| $\mathbb{B}$ | left multiplication, $\tilde{Q}\mapsto\tilde{U}\tilde{Q}$ | $S\oplus S = (\tfrac12,0)\oplus(\tfrac12,0)$ |
| $\mathbb{B}$ | conjugation, $\tilde{Q}\mapsto\tilde{U}\tilde{Q}\tilde{U}^{*}$ | $S\otimes\bar{S} = (\tfrac12,\tfrac12)$ |
| $T$ | fundamental representation of $SU(2,2)$, restricted | $S\oplus\bar{S} = (\tfrac12,0)\oplus(0,\tfrac12) = \Delta_\Phi$ |

The first line is the statement that the algebra is a module over itself; the second is the vector representation carried by the material sector $\mathbb{B}_{\Phi}$; the third is the twistor (Dirac) module. All three are four-complex-dimensional, and they are pairwise non-isomorphic: $S\otimes\bar{S}$ is irreducible of dimension four, while the other two are reducible and their simple summands have different multiplicities or different values. Dimension alone does not identify twistor space with the algebra, and no $SL(2,\mathbb{C})$-equivariant isomorphism does.

The concrete form of the third line is worth recording, because it is the precise sense in which the twistor module is the Dirac module written with the conformal action. If $\tilde{U}\in SL(2,\mathbb{C})$ has image $A=\mathsf{M}_2(\tilde{U})$, then on $Z=(\omega,\pi)$ the Lorentz action is

$$
\boxed{\;\omega \longmapsto A\,\omega, \qquad \pi \longmapsto (A^\dagger)^{-1}\,\pi\;}.
$$

The second factor is the conjugate defining representation in disguise: with $\epsilon$ the invariant form of the spinor-module article, $(A^\dagger)^{-1} = \epsilon\,\bar{A}\,\epsilon^{-1}$. Under $SU(2,2)$ this block-diagonal action is completed by the off-diagonal generators — translations and special conformal transformations — that mix $\omega$ and $\pi$ and thereby move the point $x$; the Lorentz group is the part that preserves the metric.

A related caution concerns the symbol $i$. In the framework, $i$ is the **scalar imaginary** of $\mathbb{B}$, and its appearance in the time coordinate $i r'_t$ is what makes the signs Lorentzian. In the incidence relation $\omega = ix\pi$, $i$ is the complex unit of twistor space, and its role is to make the line $L_x$ a real line when $x$ is Hermitian. The two complex structures are not the same structure, and the projective coincidence $\mathbb{P}(\mathbb{B})\cong\mathbb{PT}$ does not equate them.

## Why Two Spaces

The pair $S\oplus\bar S$ is usually introduced as a fact of representation theory, and the two spaces are then read as two values. That interpretation is correct but incomplete, because two different reasons produce a pair, and in four dimensions they coincide.

The first reason is parity. $S=(\tfrac12,0)$ and $\bar S=(0,\tfrac12)$ are the two inequivalent conjugate representations of $SL(2,\mathbb{C})$, and parity and complex conjugation exchange them. A theory of a single Weyl spinor is therefore complete as a Lorentz representation and violates parity; it is the Standard Model's description of a massless chiral fermion. Two Weyl spinors are needed for a parity-invariant Dirac field or for a Dirac mass term, and a Majorana mass uses one again. The count is a fact about parity and mass, not a postulate of quantum theory. Quantum mechanics requires one complex Hilbert space per field, not two chiral spinors.

The second reason is incidence. In the twistor programme the two components are of opposite value, but they are not two independent chiral fields: the second is the dual of the first, and the pair is one incidence datum. A twistor is a pair
$$
Z=(\omega_A,\,\pi_{\bar A}),
$$
where $\pi_{\bar A}$ is a **co-spinor**. With $\varepsilon_{\bar A\bar B}$ the invariant form, the dual spinor space is $S^{*}$, so that
$$
\boxed{\;T\cong S\oplus S^{*}\;},
$$
the same splitting as before, because $S^{*}\cong\bar S$.
The incidence relation $\omega_A=i\sum_{\bar A}x_{A\bar A}\pi_{\bar A}$ then has a mechanical interpretation. The co-spinor $\pi$ fixes the null four-momentum of the ray, $p_{A\bar A}=\bar\pi_A\pi_{\bar A}$ — the flagpole; the spinor $\omega$ is the position contracted with that momentum — the flag. A twistor is a **classical phase-space pair**: a direction and a moment arm, not a particle. This is why a twistor carries a helicity and a total angular momentum and no mass.

The Hermitian form is the pairing of the two spaces. The form $h$ of the outline pairs them crosswise: the $\omega$ of one twistor with the $\pi$ of the other, and the $\pi$ of the first with the $\omega$ of the second. In the complex basis $(\omega_0,\omega_1,\pi_{\bar 0},\pi_{\bar 1})$ its matrix is
$$
\begin{pmatrix}0&I_2\\ I_2&0\end{pmatrix},
$$
with eigenvalues $+1,+1,-1,-1$: complex inertia $(2,2)$. On the underlying real space the same form has inertia $(4,4)$, each complex dimension contributing one positive and one negative real direction. The conformal metric therefore comes from the **pairing of the two spaces**, not from counting values. Remove either summand and the form has nothing to pair.

Why the two reasons coincide. In four dimensions with the $\varepsilon$ form, $S^{*}\cong\bar S$: the dual of a left-handed spinor is right-handed. That coincidence lets one object serve both purposes, and it is the technical trick of the programme. The biquaternion algebra encodes the same coincidence in its own way. A minimal left ideal is the column space $S$, a minimal right ideal is the row space $S^{*}$, and a row times a column is the scalar pairing whose conjugate gives the Hermitian form — one algebra carrying both spaces, where twistor theory carries two spaces and no product.

## No Product on Twistor Space

An algebra is a vector space **with** a product. Twistor space has the vector space and not the product: no product $T\times T\to T$ is defined or used, and there is no unit. Penrose's "twistor algebra" is built from tensor products of $T$: its products land in spaces of higher valence, not in $T$. $T$ is a **module** — over $SL(2,\mathbb{C})$, over $SU(2,2)$, and over the reduced biquaternions as the next section shows. This is the structural reason why no dictionary between twistor theory and the biquaternion algebra can exist at the level of products: on one side there is nothing to compare.

Four operations do the work that a product does elsewhere, and none of them multiplies two twistors into a twistor.

- The tensor product $S\otimes\bar S$. It is another four-dimensional module, the vector representation $(\tfrac12,\tfrac12)$ and the tangent space of spacetime; it is a product of two *spinor* spaces, not of two twistors. $T$ is the sum $S\oplus\bar S$.
- The exterior square $\wedge^{2}T$. A decomposable bivector $Z\wedge W$ determines a point of the Klein quadric in $\mathbb{P}(\wedge^{2}T)$ — complexified compactified Minkowski space — and this is the one binary operation on twistors that yields a point of spacetime. The Klein correspondence is the statement that the image is that quadric.
- The incidence composition $\omega=ix\pi$. This is not a product on $T$: the matrix $x$ acts on one factor and produces the other, so it is an off-diagonal action of the space of $2\times2$ matrices, external to $T$.
- The pointwise product of holomorphic functions on twistor space. The nonlinear graviton and the Ward correspondence deform the complex structure, and the deformed object is a sheaf of algebras of functions. The product is on functions, not on twistors.

**The bivector statement, checked.** For two points $x,y$ of complexified Minkowski space, the lines $L_x,L_y\subset\mathbb{PT}$ meet in a nonzero twistor exactly when $\det(x-y)=0$. On a hundred random pairs of $2\times2$ complex matrices the two conditions agreed in every case: the $4\times4$ matrix whose columns are two twistors of $L_x$ and two of $L_y$ dropped in rank exactly when the determinant vanished. So the operation that produces spacetime is $\wedge$, and null separation is the meeting of the corresponding lines.

**Consequence.** Every comparison in this article is a comparison of modules, of groups, or of null structures. None can be a comparison of products, and the absence is not a gap in twistor theory: it is the design. Twistor theory buys the linear action of the conformal group by giving up a product on $T$. The biquaternion framework keeps the product and pays for it: its null structure is the zero set of a norm, and its conformal group is not a group of algebra automorphisms.

## The Reduced Biquaternions as a Module

The algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\oplus\mathbb{C}$ — the reduced biquaternions of the mathematics article *Reduced Biquaternion Space* — is the four-real-dimensional commutative algebra of the family, and its relation to twistor space is exact and sharply limited. As a module, $T\cong\mathbb{B}_{\mathrm{red}}\oplus\mathbb{B}_{\mathrm{red}}$; in characters, $T\cong\xi_+^{\oplus2}\oplus\xi_-^{\oplus2}$, where $\xi_+,\xi_-$ are the two one-dimensional characters, and the two values are the two isotypic components, each of multiplicity two.

**The action.** An element of $\mathbb{B}_{\mathrm{red}}$ is a pair $(\digamma_{\mathrm{chr}},\imath)$ of complex numbers, its two characters, the values at the idempotents $\Pi_\pm=\tfrac12(1\pm j)$. It acts on $(\omega,\pi)$ by
$$
(\digamma_{\mathrm{chr}},\imath)\cdot(\omega,\pi)=(\digamma_{\mathrm{chr}}\,\omega,\ \imath\,\pi).
$$
On the invertible elements $\digamma_{\mathrm{chr}}\mu\neq0$ this is the two-dimensional torus of independent rescalings of the two summands. On projective twistor space only the ratio survives: writing $\digamma_{\mathrm{chr}}=t\mu$, the factor $\mu$ is the overall twistor scale that projectivisation removes and $t$ is a dilation, $x\mapsto tx$. So the conformal content of the torus is one dilation. The idempotents act as the value projectors, $\Pi_+(\omega,\pi)=(\omega,0)$ and $\Pi_-(\omega,\pi)=(0,\pi)$.

**What is verified.** On a hundred random elements and vectors, additivity of the action holds to $2\times10^{-15}$; the idempotent relations $\Pi_+^{2}=\Pi_+$, $\Pi_-\Pi_+=0$ and $\Pi_++\Pi_-=1$ hold; and the action is commutative to $7\times10^{-15}$, as it must be since the algebra is.

**What is absent.** For every $y\in\mathbb{B}_{\mathrm{red}}$ both off-diagonal blocks vanish, $\Pi_-y\Pi_+=\Pi_+y\Pi_-=0$. The algebra cannot move a twistor from one value to the other. But a generator of the twistor's geometry is precisely such a move: a translation $x\mapsto x+a$ acts as $\omega\mapsto\omega+ia\pi$, a map from $\pi$ to $\omega$, whose $\Pi_+(\cdot)\Pi_-$ block is nonzero. The reduced algebra supplies the two scales, whose ratio is the dilation, and not the mixing.

This is not a defect of the reduced case. The same holds for the full algebra. There $\mathbb{B}\cong\mathrm{End}(S)$ acts on $T=S\oplus\bar S$ without mixing the factors, and the off-diagonal generators of the conformal algebra are not in $\mathrm{End}(S)$ either. In both cases the mixing is external; what differs is how much of the diagonal action the algebra supplies. What the reduced case adds is the sharpest form of the statement: $T$ is two copies of the algebra as a module, and the mixing is supplied from outside.

**The caveat.** As bare complex vector spaces, $T\cong\mathbb{C}^{4}\cong\mathbb{B}_{\mathrm{red}}\oplus\mathbb{B}_{\mathrm{red}}$ is trivial, since every four-dimensional complex space is $\mathbb{C}^{4}$. All the content is in the module statement, and that statement concerns the torus, not $SL(2,\mathbb{C})$. The reduced algebra is a commutative shadow: it keeps the idempotent pair and loses the spinor action.

## The Null Cone: A Genuine Agreement

The two programmes do agree on one substantive geometric fact: the null cone is the fundamental object, and it is controlled by the two-component spinor.

On the biquaternion side, the biquaternion norm $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2 = \det\mathsf{M}_2(\tilde{Q})$ vanishes exactly on the zero divisors, and the nonzero null elements are exactly the rank-one matrices. Projectivising, the null cone of $\mathbb{B}$ is a cone over the **Segre quadric** $\mathbb{P}^1\times\mathbb{P}^1 \subset \mathbb{PT}$, and its two rulings are the two families of chiral spinor lines — the right- and left-handed spinor lines. This is the content of the mathematics articles *The Forms, the Norms and the Singular Set of $M_4(\mathbb{C})$*, §*The Factorisation*, and *The Topology of the Zero-Divisor Cone*, and it is not repeated here.

On the twistor side, the same projective space and the same spinor lines appear, now carrying the metric. The incidence relation makes the null separation of two points a statement about the intersection of two lines: the null cone at $x$ is swept out by the points $y$ whose lines $L_y$ meet $L_x$, and this is exactly the condition $\det(x-y)=0$. The Klein correspondence is the dictionary between the two descriptions of the same projective geometry.

Two qualifications keep the agreement honest. First, the quadrics are different objects. The biquaternion norm $\langle\cdot\rangle$ is a **general plain bilinear** (symmetric) form on $\mathbb{B}\cong\mathbb{C}^4$, and its null cone is a complex quadric; the twistor form $h$ is **Hermitian** of inertia $(2,2)$, and its null set is the real cone that defines the conformal structure. They agree in being governed by the spinor and its two values, not in being the same equation. Second, the agreement is at the level of the algebra of spinors and null directions, which is standard; neither programme owns it.

Interpretation (the celestial sphere and the helicity winding). The null directions of the light cone projectivise to the **celestial two-sphere** $S^2=\mathbb{C}\mathbb{P}^1$, and the two chiral spinor lines of the Segre quadric are its two spinor parametrisations; a massless field lives on the null cone and its direction datum is a point of that sphere, with the helicity the weight of the little-group $\mathrm{U}(1)$ phase at the point. The phase over the real sphere is a circle bundle — the unit spinors over $S^2$, the Hopf fibration $S^1\to S^3\to S^2$ — and the helicity is read as the **winding** of that fibre over the sphere; over the complexified cone the parallel object is the **link**, an $S^1$-bundle over the pair of chiral spheres, $S^1\to L\to S^2\times S^2$. The object is developed in *The Celestial Sphere of the Null Cone: Null Directions, Chirality and the Phase*; the boundary here is that the algebra supplies the two spinor lines and the sphere of directions, while the bundle and the winding are the standard little-group structure and are not a new derivation of the helicities.

## Where the Aims Diverge

The differences are not algebraic errors on either side; they are differences in what the algebra is for.

**Group.** Twistor theory is conformally invariant, and its group is the fifteen-dimensional conformal group $SO(2,4)$, linearly realized on $T$ by $SU(2,2)$. The Lorentz group is its six-dimensional subgroup preserving the metric. The biquaternion framework, by contrast, is organised around the Lorentz group $SL(2,\mathbb{C})$ itself: its material sector carries the vector representation, its symmetry is Lorentz invariance, and conformal transformations are not part of its structure. (The companion article on the null quadric observes that $SO^+(1,3)\cong PSL_2(\mathbb{C})$ is "the conformal group of the projective null cone"; that is the conformal group of the celestial two-sphere, not of Minkowski space, and it is a different statement from the one used here.)

**Complexification.** In the framework the observable sector $\mathbb{B}_{\Phi}$ is **real** — imaginary scalar part $i r'_t$, real spatial part $r_x,r_y,r_z$ — and the complex structure is a physical object: it is the $i r'_t$ convention, and in a medium the scale $c=1/\sqrt{\epsilon\mu}$ makes it **local**, varying from point to point. The complexification is in the time direction and is physical. In twistor theory spacetime is complexified globally to $\mathbb{C}^4$; real Minkowski space is a reality condition (a real slice) on that complex manifold, and the work is done by holomorphic and projective methods — sheaves, cohomology, deformations of complex structure. The two complexes are different in kind: one is a physical, local, metric-level structure; the other is a global complex structure used as a computational and conceptual engine.

**Field equations.** The framework writes wave equations in the algebra: the biquaternion Maxwell and Dirac equations, with mass terms, at a point of $\mathbb{B}_{\Phi}$ or of the full $\mathbb{B}$. Twistor theory's native transform is the **massless** one: the Penrose transform represents helicity-$h$ massless fields by sheaf cohomology on twistor space, and the conformal invariance is essential to it. Massive fields require additional twistor machinery and are not the natural home of the method.

**Self-duality and operators.** Twistor theory's deepest result is the nonlinear graviton, which reduces half-flat Ricci-flat complex spacetimes to deformed twistor spaces; the framework's representation theory contains the decomposition of the field strength into self-dual $(1,0)$ and anti-self-dual $(0,1)$ parts, but the framework has no analogous curved-space construction. Conversely, the framework carries the **informational sector** $\mathbb{B}_{\Psi}$ with its operator algebra and the reduction formula, for a state $\tilde{Ϛ}_{\Psi}$ and an observable $\tilde Q_\Psi$, $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde Q_\Psi^{*})=2\langle\tilde{Ϛ}_{\Psi},\tilde Q_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde Q_\Psi^{*})$, the biquaternion form of the Born rule. Twistor theory has no counterpart of this Hermitian operator algebra: its Hermitian form $h$ is a fixed conformal structure, not a space of states and observables. The two programmes are asymmetric in what they provide: twistors give conformal and null geometry and a transform; the framework gives a real material sector and an operator sector on the same algebra.

## Two Further Senses of the Word: Algebraic and Congruence Twistors

The word "twistor" also occurs in the framework's literature in two further senses: once with a meaning unrelated to the one above, and once with the classical meaning in a complexified setting. The two are taken in turn, because the first is the more easily confused with Penrose's. In a four-part series on the **differential algebra of biquaternions**, L. A. Alexeyeva studies the biquaternionic wave equation

$$
\vec\nabla_{+} B + F \circ B = G(\tau, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z),
\qquad
\vec\nabla_{-} B + F \circ B = G(\tau, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z),
$$
$$
\vec\nabla_{+} = \partial/\partial \tau + i\,\vec\nabla_\Phi ,
\qquad
\vec\nabla_{-} = \partial/\partial \tau - i\,\vec\nabla_\Phi ,
$$

where $\tau$ is time measured in units of length, $\vec\nabla_\Phi$ the spatial gradient, $\circ$ the biquaternion product, $G$ a given source, and $F = f + \vec F$ a **constant** biquaternion — the **structural coefficient**, with scalar part $f$ and vector part $\vec F$ [Alexeyeva 2014]. She calls it a **biwave** equation, because it is of hyperbolic type and each component of its solution solves a wave equation. The naming is justified by two specialisations the corpus already knows: $F = 0$ reproduces the biquaternionic Maxwell system and $F = f$, a complex scalar, the biquaternionic Dirac system. The fourth paper takes the coefficient **vector-valued**, and its remark is that the equation, written in matrix (tensor) form, then belongs to the class of Yang–Mills equations. That comparison belongs to *The Yang–Mills Equation in Biquaternionic Form*; what matters here is the object the paper builds.

Twistors, in this second sense, are the solutions of the homogeneous biwave equation. Split the coefficient into real vectors,

$$
\vec F = -E - iH, \qquad E, H \in \mathbb{R}^3 ,
$$

and take the upper sign of the equation, $\vec\nabla_{+} B + \vec F\circ B = 0$. Its elementary solutions are labelled by a wave vector $\vec\zeta$ and built from the plane harmonic wave

$$
\tilde{Ξ}_{\vec\zeta,\pm}(\tau, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \exp(\pm i\theta_{\mathrm{twt}})\exp(i\theta_{\mathrm{twv}}),
\qquad
\varpi = \sqrt{|\vec\zeta - E|^2 - |H|^2},\quad \theta_{\mathrm{twt}}:=\tau\varpi,\quad \theta_{\mathrm{twv}}:=-(\vec r,\vec K),
$$

The two angles are real in the travelling regime: $\theta_{\mathrm{twt}}$ because $\tau$ and $\varpi$ are real there, $\theta_{\mathrm{twv}}$ because it is a scalar product of two real vectors. The wave vector $\vec K$ is the family's own: $\vec\zeta$ here, $H+\vec u_E\sqrt{\omega^2+|E|^2}$ for the $\omega$-twistors, $E+H$ for the static ones and $E$ for the $H$-twistor. The formula is a solution of the same homogeneous scalar equation whenever $|\vec\zeta - E| > |H|$. Applying the complementary operator to it gives the **elementary $\vec\zeta$-twistor**

$$
\tilde{Ξ}_{\vec\zeta,\pm} = \frac{1}{\sqrt{2}\,|\vec\zeta - E|}\left(\pm i\varpi - (\vec\zeta - E) + iH\right)\tilde{Ξ}_{\vec\zeta,\pm},
\qquad \vec\zeta \neq E ,
$$

a complex-vector-valued field on Minkowski space. Writing $\lVert\tilde{Q}\rVert^2 = \sum_{\imath} |Q_{\imath}|^2$ for the Euclidean norm of a biquaternion, so that its **Euclidean difference** is $|Q_t|^2 - \sum_{\imath\in\{x,y,z\}} |Q_{\imath}|^2$, the elementary twistor is characterised by the two invariants

$$
\lVert\tilde{Ξ}_{\vec\zeta,\pm}\rVert = 1 ,
\qquad
\langle \tilde{Ξ}_{\vec\zeta,\pm}\rangle = i\,\frac{|H|}{|\vec\zeta - E|} ,
$$

in which the second is the source's **pseudonorm** and not the Euclidean difference: with the amplitude above, that difference is $-|H|^2/|\vec\zeta - E|^2$, and the printed value is $i$ times the square root of its negative. The two agree only at $H = 0$. This is stated once here and used in the table below: its pseudonorm column carries the source's values in that convention, except the static entry, which is the Euclidean difference itself.

Its energy–momentum biquaternion $Ζ = \tilde{Ξ} \circ \tilde{Ξ}^* = W + iP$ has scalar part $1$ — unit energy density — and a purely imaginary vector part carrying the flux:

$$
Ζ = 1 + i\,\frac{\varpi\,\vec u_e - \vec u_e \times H}{|\vec\zeta - E|},
\qquad
\vec u_e = \frac{\vec\zeta - E}{|\vec\zeta - E|} .
$$

With $\gamma$ the angle between $\vec u_e$ and $H$, its norm is $\sqrt{1 + c}$ and its pseudonorm $\sqrt{1 - c}$, where $c = (|\vec\zeta - E|^2 - |H|^2\cos^2\gamma)/|\vec\zeta - E|^2$; so at $\gamma = \pm\pi/2$ the energy–momentum biquaternion is null in the pseudonorm, $\langle Ζ \rangle = 0$, with $\lVertΖ\rVert = \sqrt{2}$. This is the printed form of $Ζ$: the printed numerator is $[\vec u_e, H] \pm \varpi\vec u_e$, and the paper's bracket here is taken in the **reverse** order from the corpus's $[\vec Q, \vec R] = \vec Q\times\vec R$, so that in this formula $[\vec u_e, H] = H \times \vec u_e = -\vec u_e\times H$. Norm, pseudonorm and both invariants agree with a hundred random coefficients and wave vectors to better than $8\times 10^{-15}$. The symbol $Ζ$ is overloaded in the source: it denotes the biquaternion and, in the same formulas, its two invariants, so the source's "$Ζ = 1 + c$" and "$Ζ = 1 - c$" are the *squared* norm and the Euclidean difference of the biquaternion $Ζ = 1 + i(\varpi\vec u_e - \vec u_e\times H)/|\vec\zeta - E|$ displayed just above; the corpus keeps the biquaternion for $Ζ$ and names the two invariants in words. The overload matters in exactly one place, the $H$-twistor below, where "$Ζ = 2$" is the squared norm and $Ζ$ itself is $1 - i\vec u_H$. (In this article $\mathcal{S}_{\mathrm{rep}}$ continues to denote the Dirac module $S\oplus\bar{S}$.)

The cases of the same family. The label $\vec\zeta$ is unrestricted, and the character of the solution changes with $|\vec\zeta - E|$:

- $|\vec\zeta - E| > |H|$: $\varpi$ is real; the potentials are travelling plane waves of wave vector $\vec\zeta$, wavelength $2\pi/|\vec\zeta|$ and phase velocity $\varpi/|\vec\zeta|$, and the twistors above are the elementary ones.
- $|\vec\zeta - E| < |H|$: $\varpi$ is imaginary and the potential becomes $\alpha_{\pm,\vec\zeta} = \exp(\pm\kappa_{\mathrm{twv}}\tau)\exp(i\theta_{\mathrm{twv}})$ with $\kappa_{\mathrm{twv}}:=\sqrt{|H|^2-|\vec\zeta-E|^2}=|\varpi|$ real because the radicand is positive here. A standing harmonic wave with exponentially growing or decaying amplitude. A field built from such potentials is a driven or dissipative field rather than a travelling one.
- $|\vec\zeta - E| = |H|$: $\varpi = 0$; the two signs of the potential coincide and the amplitude is time-independent.
- $\vec\zeta = E$: the potential degenerates to a phase and the twistor is the separate $H$-twistor $\tilde{Ξ}_{H,\pm} = \frac{\mp 1 + i\vec u_H}{\sqrt{2}}\exp(\mp\kappa_{\mathrm{twg}}\tau)\exp(i\theta_{\mathrm{twv}})$ with $\kappa_{\mathrm{twg}}:=|H|$ real, of unit norm and vanishing pseudonorm. Its amplitude is $\mp\sqrt{2}$ times a rank-one idempotent: writing $\tilde\Pi_{\mathrm{id},1,2}(\vec u) = \tfrac12(e_t \pm i\vec u)$ for the corpus's Hermitian idempotents, the upper sign gives the amplitude $-\sqrt{2}\,\tilde\Pi_{\mathrm{id},2}(\vec u_H)$ and the lower $+\sqrt{2}\,\tilde\Pi_{\mathrm{id},1}(\vec u_H)$, the two idempotents being complex conjugates of one another. This is the one member of the family whose amplitude is an idempotent — Hermitian, hence in the informational sector $\mathbb{B}_{\Psi}$ — and it is null under the algebra's bilinear norm, $\langle \tilde{Ξ}_{H}\rangle = 0$. Its energy–momentum biquaternion follows: $Ζ = 1 - i\vec u_H = 2\tilde\Pi_{\mathrm{id},2}(\vec u_H)$, the same idempotent again, with squared norm $2$ — the source's printed "$Ζ = 2$", read as the squared norm — and vanishing Euclidean difference. The general twistor is not of this form: $\langle \tilde{Ξ}_{\vec\zeta}\rangle = -\varpi^2/|\vec\zeta - E|^2$ for the travelling family, so $\vec\zeta = E$ is the only member that is a zero divisor and the only one whose amplitude is a pure state of the algebra. This is the counterpart, on the informational side, of the finding recorded in *Bispinor Fields and the Fundamental Solution of the Generalized Maxwell–Dirac Equation*, where the harmonic amplitude is $i\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta)$ and lies in the material sector instead.

**Twistor fields.** The homogeneous solution is not exhausted by one $\vec\zeta$. Convolution with arbitrary biquaternionic fields $C_j$ — regular or singular, provided the convolution exists — gives the polarised twistor field $B_{\vec\zeta} = \tilde{Ξ}_{\vec\zeta}^+ * C_1 + \tilde{Ξ}_{\vec\zeta}^- * C_2$, and integrating over the admissible $\vec\zeta$ with an arbitrary integrable weight $\xi_{\mathrm{scl}}$ gives the unpolarised field $B^0 = \sum \tilde{Ξ}_{\xi_{\mathrm{scl}}} * C^0$ with $\tilde{Ξ}_{\xi_{\mathrm{scl}}}(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \int_{S_{\cap}} \xi_{\mathrm{scl}}(\vec\zeta)\,\tilde{Ξ}_{\vec\zeta}(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\,dS_{\cap}(\vec\zeta)$. The twistor is thus a kernel, not a state.

The space the solutions live in. The source's solutions are *generalized* ones, and it names the space: they are constructed in the space of **tempered generalized functions**, the weights required to be integrable on the admissible surface, $\xi_{\mathrm{scl}} \in L^1(S_{\cap})$, and the arbitrary fields $C_j$ required only to admit the convolution. The general theorem behind the construction is not the source's, and the corpus states it in *Distributions and Fundamental Solutions*: a constant-coefficient operator with a fundamental solution $E$ solves $Pu = f$ by $u = E * f$ for $f$ of compact support, and that solution is the unique one in $\mathcal{S}^{*}$ provided the homogeneous equation has no non-zero tempered solution. It is the proviso that carries the physics here. The travelling twistors are bounded, hence tempered, so the homogeneous equation *does* have non-zero tempered solutions, the proviso fails, and no uniqueness follows: the source's solution $B = (\vec\nabla_{-} - \vec F)(\tilde{Ξ} * G) + B^0$ is a family, free by exactly the twistor space built above. The arbitrary $B^0$ and the arbitrary weight $\xi_{\mathrm{scl}}$ are the same freedom seen twice.

The names the source uses. The series states the same construction in a journal-published English paper, where the vector-coefficient equation is called the **generalized Dirac equation** — the generalization being from a complex-scalar coefficient to a vector one — and the family is introduced as **biwave equations of general type**. The corpus uses the second name, because it is the descriptive one, and records the first here so that a reader who arrives looking for a "generalized Dirac equation" finds this object rather than concluding the corpus lacks it. Nothing in the object changes with either name.

The biwave equation in its own right. The equation $\vec\nabla_{+} B + F \circ B = G$ — and the same with $\vec\nabla_{-}$ — with a constant coefficient $F = f + \vec F$ is one equation whose specialisations are the biquaternionic Maxwell ($F = 0$) and Dirac ($F = f$) systems and whose vector-coefficient case the author places in the Yang–Mills class by its matrix form. Its solution theory — the operator composition, the fundamental solution, the characteristic surface by case, and the matrix-form claim with what it does and does not say — is in *The Yang–Mills Equation in Biquaternionic Form*, and the second-order operator it produces is in *The Free Klein–Gordon Equation in Biquaternionic Form*. This article owns the solutions.

**Stationary and static twistors.** Separating a harmonic time dependence, $B = B(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\exp(-i\theta_{\mathrm{mat}})$, replaces the mutual bigradients by $\omega+\vec\nabla_\Phi$ and $\omega-\vec\nabla_\Phi$ and turns the biwave equation into an elliptic one for the complex amplitude. Its elementary solutions are the **$\omega$-twistors**, built on the potential $\tilde{Ξ}_{\omega}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \exp(i\theta_{\mathrm{twv}})$ with $\vec K=H + \vec u_E\sqrt{\omega^2 + |E|^2}$, with $\vec u_E \perp E$ and unit modulus: a plane wave of wave vector $P_{\mathrm{pw}} = H + \vec u_E\sqrt{\omega^2 + |E|^2}$, wavelength $2\pi/|P_{\mathrm{pw}}|$ and phase velocity $\omega/|P_{\mathrm{pw}}|$, of unit norm and pseudonorm $i|E|/\sqrt{\omega^2 + |E|^2}$. Letting $\omega \to 0$ gives the **static twistors**. The source prints their elementary potential as the sinusoid $\tilde{Ξ}_(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \exp(i\theta_{\mathrm{twv}})$ with $\vec K=E+H$, of period $2\pi/|E+H|$, with elementary twistor $\tilde{Ξ}^{0+} = \frac{-1+i}{\sqrt{2}}\tilde{Ξ}\,\vec u_E$ of unit norm and pseudonorm $-1$. That printed wave vector does not satisfy the source's own generating equation, and it is corrected below; it is the one entry of the table not carried as printed. The families are collected below, and every other entry was recomputed to machine precision.

Throughout, $\theta_{\mathrm{mat}}:=\omega_n\tau$ is the Matsubara angle: $\omega_n=2\pi n/\mathcal{B}$ is real, so the thermal factor $\exp(-i\theta_{\mathrm{mat}})$ is a phase of modulus one even though it lives on the Euclidean circle. It carries the periodicity and no decay.

| Family | Generating potential | Wave vector | Norm | Pseudonorm |
|---|---|---|---|---|
| non-stationary, $\lVert\vec\zeta-E\rVert > \lVert H\rVert$ | $\exp(\pm i\tau\varpi - i(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,\vec\zeta))$ | $\vec\zeta$ | $1$ | $i\,\lVert H\rVert/\lVert\vec\zeta-E\rVert$ |
| non-stationary, $\lVert\vec\zeta-E\rVert < \lVert H\rVert$ | $\exp(\pm\tau\sqrt{\lVert H\rVert^2-\lVert\vec\zeta-E\rVert^2} - i(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,\vec\zeta))$ | $\vec\zeta$ | $\lVert H\rVert/\lVert\vec\zeta-E\rVert$ | $i$ |
| $H$-twistor, $\vec\zeta = E$ | $\exp(\mp\tau\lVert H\rVert - i(E,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z))$ | $E$ | $1$ | $0$ |
| stationary, $\omega \neq 0$ | $\exp(-i(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,P_{\mathrm{pw}}))$ | $P_{\mathrm{pw}} = H + \vec u_E\sqrt{\omega^2+\lVert E\rVert^2}$ | $1$ | $i\,\lVert E\rVert/\sqrt{\omega^2+\lVert E\rVert^2}$ |
| static, $\omega = 0$ | $\exp(-i(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,\,H+\lVert E\rVert\,\vec u_e)),\ \ \vec u_e\perp E,\ \lVert\vec u_e\rVert=1$ | $H+\lVert E\rVert\,\vec u_e$ | $1$ | $-1$ |

A slip in the printed static entry. At $\omega = 0$ the surface is $S^0 = \{\vec\zeta : \lVert\vec\zeta-H\rVert = \lVert E\rVert,\ (\vec\zeta-H,E) = 0\}$ — a circle of radius $\lVert E\rVert$ centred at $H$ in the plane perpendicular to $E$ — so the elementary static potentials are $\exp(-i(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,\,H + \lVert E\rVert\,\vec u_e))$ with $\vec u_e$ a **unit vector perpendicular to $E$**, and each of them solves the generating equation exactly (recomputed to $3\times10^{-15}$ over random $E$, $H$ and $\omega$). The source's printed $\exp(-i(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,E+H))$ takes the direction along $E$ instead of perpendicular to it. It satisfies the sphere half of the condition — since $\vec\zeta-H = E$ gives $\lVert\vec\zeta-H\rVert = \lVert E\rVert$ — but it fails the plane half $(\vec\zeta-H,E) = 0$, which for this $\vec\zeta$ reads $\lVert E\rVert^2 = 0$. Substituted into the generating equation it leaves the residual $-2i\lVert E\rVert^2$ (verified to $10^{-15}$), so it is an elementary static potential only in the limit $E = 0$. That limit is not arbitrary: it is the purely imaginary coefficient $\vec F = iH$ that the source treats two paragraphs earlier, where it correctly gives $\tilde{Ξ}_ = a\exp(-i(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,H))$, and the two printed forms agree there. The family is the same circle in both interpretations; only the representative the source prints is wrong. The stationary entry above is unaffected and was verified as printed.

The energy–momentum biquaternions of the two later families. The paper computes $Ζ$ for the stationary and static twistors as it does for the travelling one, and the stationary case is clean. With the corpus's product and the corpus's bracket $[q_x,q_y] = q_x\times q_y$,

$$
Ζ_\omega = \tilde{Ξ}_{\omega}^+ \circ (\tilde{Ξ}_{\omega}^+)^\dagger = 1 + i\,\frac{\omega\,\vec u_e + \vec u_e\times E}{\sqrt{\omega^2 + \lVert E\rVert^2}},
\qquad
\vec u_e = \vec u_E ,
$$

of unit weight, squared norm $2$ and vanishing Euclidean difference — $\lVertΖ_\omega\rVert = \sqrt2$, $\langleΖ_\omega\rangle = 0$, so $\langle Ζ_\omega\rangle = 0$ and the energy–momentum biquaternion is itself a zero divisor, as the $H$-twistor's is — and it was checked on four hundred random coefficients and directions to machine precision. The source prints the numerator as $\omega\vec u_e + [\vec u_e, E]$ with the invariants $\sqrt2$ and $0$, so this is its printed form under the corpus's bracket. The three printed energy–momentum biquaternions do not share one bracket, and the collision is worth recording because each is correct in a different one. The travelling formula's printed $[\vec u_e, H]$ is the reverse of the corpus's bracket, $[\vec u_e, H] = H\times\vec u_e = -\vec u_e\times H$, as the note above records; the stationary formula's printed $[\vec u_e, E]$ is the corpus's bracket itself, $[\vec u_e, E] = \vec u_e\times E$, as here. Nothing but the bracket distinguishes them, so a reader checking the two against one another must pin it first. The static entry is a different matter: the source prints it as $Ζ_t = 1 + i[\vec u_e, \vec u_E]$ with $\lVertΖ_t\rVert = \sqrt2$ and vanishing pseudonorm, but the amplitude it prints, $\tilde{Ξ}^{0+} = \frac{-1+i}{\sqrt2}\tilde{Ξ}\,\vec u_E$, is a **pure vector** — a complex scalar times a real unit vector, with no scalar part — and the product of a pure vector with its own ${}^{*}$-conjugate is the real scalar $\lVert v\rVert^2$ with vanishing vector part. The static energy–momentum is therefore a further symptom of the static section, beside the printed potential, and the corpus carries $Ζ_\omega$ above and not a derived $Ζ_t$.

**Generating scalar potentials.** The structural finding of the paper is that the twistors are not constructed by trial: they possess **generating scalar potentials**. The elementary potentials above solve a single scalar equation — in the non-stationary case $(\Box_A + (\vec F,\vec F) + 2i(\vec F,\vec\nabla_\Phi))\tilde{Ξ} = 0$ and in the stationary case

$$
\left(\Delta_\Phi \pm 2(\vec F,\vec\nabla_\Phi) + \omega^2 + (\vec F,\vec F)\right)\tilde{Ξ} = 0 ,
$$

with $\Box_A = \partial^2/\partial\tau^2 - \Delta_\Phi$, the operator that *The Free Klein–Gordon Equation in Biquaternionic Form* treats and relates to this series' $\Box_\Phi$ — and the twistor is recovered from its potential by one first-order operator. The solutions of that equation are represented as **surface integrals** $\tilde{Ξ}_(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \int_{S_{\omega}} \xi_{\mathrm{scl}}(\vec\zeta)\exp(-i(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,\vec\zeta))\,dS_{\omega}(\vec\zeta)$ over the surface

$$
S_{\omega} = \left\{\vec\zeta : (\vec\zeta + i\vec F, \vec\zeta + i\vec F) = \omega^2\right\},
$$

with $\xi_{\mathrm{scl}}$ an arbitrary locally integrable weight. Writing $\vec F = A + iB$ for its real and imaginary parts, the surface is the circle of radius $\sqrt{\omega^2 + \lVert A\rVert^2}$ centred at $B$ in the plane through $B$ perpendicular to $A$; when $A = 0$ it is the sphere of radius $|\omega|$ centred at $B$, and when $B = 0$ the centre is the origin. Because the weight $\xi_{\mathrm{scl}}$ is free, the solution space is a large family rather than a finite-dimensional module, and choosing $\xi_{\mathrm{scl}}$ to match the integral representations of the Bessel functions and the spherical harmonics reduces it to a **countable** family of still more elementary twistors — the algebraic analogue of a partial-wave expansion, carried out with the special functions of *Biquaternion Higher Special Functions*.

The distinction that must be kept. Nothing in this section is a Penrose twistor. Alexeyeva's twistor is a solution of a wave equation on Minkowski space, with values in the biquaternion algebra or its complex-vector part; it is not a point of $T = S\oplus\bar{S}$, it carries no incidence relation, no conformal action and no transform, and its characteristic structure is the light cone of a partial differential operator, not the twistor quadric. The paper's own description of the series confirms this: it treats biquaternionic wave equations equivalent to Maxwell, Dirac and Yang–Mills-type systems, all of them field equations on spacetime. The shared word is a coincidence of vocabulary, and the corpus records it as such.

A third usage, and there the word is the classical one. A neighbouring biquaternionic programme attaches the word to an object that *is* a Penrose twistor, on complexified Minkowski space. In V. V. Kassandrov's *algebrodynamics* the generalized Cauchy–Riemann conditions of the biquaternion field force each matrix component of the fundamental field to satisfy the **complex eikonal equation**, and a solution of the complex eikonal equation generates a congruence of complex null rays, one family of which is shear-free. For the congruence generated by a "virtual" point charge moving along a world line $Z = Z(\kappa)$, $\kappa \in \mathbb{C}$, the projective **twistor field** $\{\zeta,\tau\}$ of the congruence at a point $Z$ is fixed by the condition

$$
\bigl(Z - \mathcal{Z}(\kappa)\bigr)\zeta = 0
\qquad\Longleftrightarrow\qquad
\tau = Z\zeta = \mathcal{Z}(\kappa)\zeta ,
$$

which is the Penrose incidence relation written over complexified rather than real Minkowski space: the field is constant along each complex null ray, and the world line of the charge is the focal line — the caustic — of the congruence. The charge that "affects" the point $Z$ is selected by the **complex null cone** condition $\det\lvert Z-\mathcal{Z}(\kappa)\rvert=0$ — the vanishing of the biquaternion norm of a difference, that is, the complexified form of the zero-divisor cone of the mathematics article *The Topology of the Zero-Divisor Cone* — and over $\mathbb{C}$ that equation has generically many roots $\kappa_n$, so a point is reached by an *ensemble* of source positions. Everything the programme builds on that multiplicity — the correlated particle-like singularities it calls *duplicons*, the induced interval of the diagonal route and its invariant phase, the "observable" space-time — is recorded, once, in *The Algebrodynamical Programme: Nonlinear Cauchy–Riemann and Self-Quantized Charge*, which owns the programme; it is not restated here. What belongs to this article is the sense of the word.

Three usages of one word, then, and only two of them are the same object. Penrose's twistor and Kassandrov's twistor field are the classical incidence data, the second deployed for a congruence over complexified Minkowski space rather than for the conformal structure of real Minkowski space; Alexeyeva's twistor is a solution of a biquaternionic wave equation and is unrelated to both. The corpus records the incidence relation and does not adopt the programme's **physical interpretation**, which is kept in the article that owns it. The group-theoretic side of the same programme — the algebra automorphisms $SO(3,\mathbb{C}) \cong PGL(2,\mathbb{C})$ as the proper Lorentz group acting on bilinearly induced real coordinates — is treated in *The Lorentz Group as Biquaternion Norm Automorphisms*.

## What Is Not Claimed

It is worth stating the negative claims as plainly as the positive ones.

1. Twistor theory is not biquaternions. Twistor space and the biquaternion algebra are both four-complex-dimensional, and their projectivisations are both $\mathbb{CP}^3$, but as $SL(2,\mathbb{C})$-modules they are distinct ($\mathcal{S}_{\mathrm{rep}}$ versus $(\tfrac12,\tfrac12)$), and their complex structures play different roles. No equivariant identification is claimed or available.
2. This framework does not reproduce twistor results. Nothing here derives the Penrose transform, the nonlinear graviton, or the Ward correspondence, and no attempt is made to.
3. The agreement is not a coincidence to be explained. The Weyl spinor and $SL(2,\mathbb{C})$ are common to all four-dimensional relativistic formalisms; that two of them use the same module is not evidence for either.
4. The name "twistor" is used in three senses, of which two are the classical object. Penrose's twistor is a point of the conformal-module $T = S\oplus\bar{S}$; Alexeyeva's twistor is a solution of a biquaternionic wave equation on spacetime, tied to the first sense by vocabulary alone; Kassandrov's twistor field is a Penrose twistor — the incidence data of a complex null line — but deployed for the congruence generated by a complex world line rather than for the conformal structure of real Minkowski space, and accompanied by caustic-multiplicity vocabulary ("duplicons") that the corpus does not adopt. The first and the third sense are the same object in different settings; the second is a homonym. None is a special case of another in a way that yields a dictionary, and the corpus keeps them apart by context.
5. Neither programme is a limit of the other. The framework is not the real slice of twistor theory, and twistor theory is not the conformal completion of the framework.
6. Twistor space carries no algebra structure. No product $T\times T\to T$ is defined or used, and there is no unit; Penrose's "twistor algebra" is built from tensor products, whose results land in higher-valence spaces. The operations that return geometry are the exterior square $\wedge^{2}T$ and the incidence composition, neither of which multiplies two twistors into a twistor. Comparisons with $\mathbb{B}$ are therefore comparisons of modules, of groups and of null structures, never of products.
7. The reduced biquaternions are a shadow, not a model. As modules $T\cong\mathbb{B}_{\mathrm{red}}\oplus\mathbb{B}_{\mathrm{red}}$, but the action is the torus $(\digamma_{\mathrm{chr}},\imath)$ and $\Pi_-y\Pi_+=\Pi_+y\Pi_-=0$: the algebra supplies two scales, whose ratio is a dilation, and not the mixing that translations generate. It has no two-dimensional simple module and no spinor action, and its plain-product null cone is the degenerate pair of hyperplanes $T_1T_2=0$, not the Segre quadric.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the axis of the twistor's null direction, and the projection read is the helicity.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},\pm}^{2}=0$ and $\vec\Pi_{\mathrm{nil},\pm}\vec\Pi_{\mathrm{nil},\mp}=\tilde\Pi_{\mathrm{id},\pm}$, and $\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$ is the sum of the two products; they cut the ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},+}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

Twistor theory and the biquaternion framework share a precise foundation: the two-component Weyl spinor module $S=\mathbb{C}^2$ and the covering $SL(2,\mathbb{C})\to SO^+(1,3)$. Twistor space is $T = S\oplus\bar{S}$, which is exactly the Dirac spinor module $\mathcal{S}_{\mathrm{rep}}$ of the spinor-module article, equipped with a Hermitian form $h$ of inertia $(2,2)$ whose isometry group $SU(2,2)$ is the double cover of the conformal group $SO(2,4)$. A point of complexified Minkowski space corresponds to a line in $\mathbb{PT}$ by the incidence relation $\omega = ix\pi$, and null separation becomes the intersection of lines — the Klein correspondence. Twistor theory uses this to organise conformal invariance, null geometry, massless fields (the Penrose transform), and half-flat solutions (the nonlinear graviton).

The biquaternion algebra $\mathbb{B}\cong M_2(\mathbb{C})$ carries three distinct four-complex-dimensional module structures — $S\oplus S$ under left multiplication, $S\otimes\bar{S}=(\tfrac12,\tfrac12)$ under conjugation, and (for $T$) $S\oplus\bar{S}$ — and it is the same spinor module, not the same space, that the two programmes share. The material sector $\mathbb{B}_{\Phi}$ and the informational sector $\mathbb{B}_{\Psi}$, with the reduction formula $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})=2\langle\tilde{Ϛ}_{\Psi},\tilde H_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})$, have no twistor counterparts, while the conformal group and the twistor transform have no counterpart here. The two programmes agree on the spinor and the null cone and diverge on what they build from them; neither contains the other.

Three structural points complete the comparison. **Twistor space carries no product**: it is a module, and the only binary operation on twistors that yields a point of spacetime is the exterior square, whose image is the Klein quadric — checked here on a hundred random pairs, where the two incidence lines met exactly when $\det(x-y)$ vanished. **The two spaces have two reasons**: parity, which needs $S\oplus\bar S$ for a Dirac field and only $S$ for a Weyl one, and incidence, which needs a spinor and a co-spinor because $\omega$ is a transverse position and $\pi$ a null momentum. The two reasons coincide because $S^{*}\cong\bar S$ with the $\varepsilon$ form, and the Hermitian form $h$ is the pairing of the two, of inertia $(2,2)$. Finally, the reduced biquaternions act on $T$ through the two characters $(\digamma_{\mathrm{chr}},\imath)$, so that $T\cong\mathbb{B}_{\mathrm{red}}\oplus\mathbb{B}_{\mathrm{red}}$ as a module; but $\Pi_-y\Pi_+=\Pi_+y\Pi_-=0$, so they supply two scales, whose ratio is a dilation, and not the mixing that translations generate.

The word "twistor" carries a second, independent sense in the framework's literature: the algebraic twistors of Alexeyeva, which are solutions of the homogeneous biquaternionic biwave equation $\vec\nabla_{+} B+\vec F\circ B=0$ with a constant complex vector structural coefficient $\vec F=-E-iH$. They come in non-stationary, $H$-, stationary and static families, are unit-norm elements of the algebra with pseudonorm $i|H|/|\vec\zeta-E|$ in the generic non-stationary case (the source's convention, defined where the families are described), and possess generating scalar potentials from which they are recovered by one first-order operator. One member is distinguished algebraically: the $H$-twistor's amplitude is a rank-one Hermitian idempotent of the algebra, $-\sqrt{2}\,\tilde\Pi_{\mathrm{id},2}(\vec u_H)$, making it the only one of the four families whose amplitude is a pure state — the informational-sector counterpart of the harmonic amplitude $i\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta)$ in *Bispinor Fields and the Fundamental Solution of the Generalized Maxwell–Dirac Equation*. They are field configurations on spacetime, not points of a conformal module, and the sense must not be conflated with the classical one.

The word carries a third sense, and that one is the classical object. In Kassandrov's algebrodynamics the complex eikonal equation of the generalized Cauchy–Riemann conditions generates shear-free congruences of complex null rays, and the **twistor field** $\{\zeta,\tau\}$ of the congruence generated by a point charge on a complex world line $Z(\kappa)$ is fixed by $(Z-\mathcal{Z}(\kappa))\zeta=0$, $\tau=Z\zeta$ — the Penrose incidence relation over complexified Minkowski space, with the charge's world line as the caustic. The **complex null cone** equation $\det|Z-\mathcal{Z}(\kappa)|=0$ fixes $\kappa$; it is the complexified zero-divisor cone, and over $\mathbb{C}$ it has many roots. So of the three senses, the first and the third are the same object — the incidence data of a complex null line — used in different settings, and only the second is a homonym. What the programme builds on the multiplicity of the roots belongs to the article that owns the programme, *The Algebrodynamical Programme: Nonlinear Cauchy–Riemann and Self-Quantized Charge*. The group-theoretic side of the third sense, in which the algebra automorphisms $SO(3,\mathbb{C})\cong PGL(2,\mathbb{C})$ act as the proper Lorentz group on bilinearly induced real coordinates, is treated in *The Lorentz Group as Biquaternion Norm Automorphisms*.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$ | Matrix realization; $\mathsf{M}_2(e_t)=I_2$, $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$ (read list) |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian subspace (material sector), fixed points of $\flat$ |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (informational sector), fixed points of ${}^{*}$ |
| $\mathbb{B}_{H}$ | Real-quaternion subspace, fixed points of complex conjugation |
| $\mathbb{B}_{C}$ | Complex subspace, fixed points of quaternion conjugation |
| $[\vec Q, \vec R]=\vec Q\times\vec R$ | Complex bilinear cross-product bracket of vector parts (corpus convention; the source's printed $[\cdot,\cdot]$ reverses it in its travelling formula) |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}=\sum_{\imath} Q_{\imath}^2$ | Biquaternion norm |
| $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde Q_\Psi^{*})=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde Q_\Psi)=2\langle\tilde{Ϛ}_{\Psi},\tilde Q_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde Q_\Psi^{*})$ | Scalar-part reading at normalisation (Born rule) |
| $S=\mathbb{C}^2$ | Spinor module, unique simple module of $\mathbb{B}$ |
| $(\tfrac12,0)=S$, $(0,\tfrac12)=\bar{S}$ | Left- and right-handed Weyl modules |
| $\Delta_\Phi=S\oplus\bar{S}$ | Dirac spinor module |
| $T=S\oplus\bar{S}$ | Twistor space, $\cong\mathbb{C}^4$ |
| $S^{*}$ | Dual spinor space; $S^{*}\cong\bar S$ through $\varepsilon_{\bar A\bar B}$ |
| $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\oplus\mathbb{C}$ | Reduced biquaternions; acting on $T$ through the two characters $(\digamma_{\mathrm{chr}},\imath)$ |
| $\xi_+,\xi_-$ | The two one-dimensional characters of $\mathbb{B}_{\mathrm{red}}$, the values at $\Pi_\pm$ |
| $\Pi_\pm=\tfrac12(1\pm j)$ | Idempotents of $\mathbb{B}_{\mathrm{red}}$, acting as the chirality projectors on $T$ |
| $\wedge^{2}T$ | Exterior square; a decomposable bivector determines a point of the Klein quadric, complexified compactified Minkowski space |
| $Z=(\omega_A,\pi_{\bar A})$ | Twistor: a left-handed spinor and a right-handed co-spinor |
| $\mathbb{PT}=\mathbb{CP}^3$ | Projective twistor space |
| $h(Z,Z_2)=\omega^{*}\pi_2+\pi^\dagger\omega_2$ | Hermitian form of complex inertia $(2,2)$ on $T$ |
| $SU(2,2)$ | Double cover of the conformal group $SO(2,4)$ |
| $x_{A\bar A}$ | $2\times2$ matrix of a point of complexified Minkowski space |
| $\omega_A=i\sum_{\bar A}x_{A\bar A}\pi_{\bar A}$ | Twistor incidence relation |
| $L_x\subset\mathbb{PT}$ | Twistor line of the point $x$ |
| $\mathrm{Gr}(2,4)$ | Grassmannian of lines in $\mathbb{CP}^3$ (Klein correspondence) |
| $\vec F=-E-iH$ | Constant complex-vector structural coefficient of the biwave equation (Alexeyeva); $E,H$ real vectors |
| $\vec\nabla_{+}=\partial/\partial \tau+i\vec\nabla_\Phi$, $\vec\nabla_{-}=\partial/\partial \tau-i\vec\nabla_\Phi$ | The source's two mutual bigradients of the biwave equation, written one by one; her $\Box_A=\partial^2/\partial \tau^2-\Delta_\Phi$ is minus this series' $\Box_\Phi$ |
| $\tilde{Ξ}_{\vec\zeta,\pm},\ \tilde{Ξ}_{\vec\zeta,\pm}$ | Elementary $\vec\zeta$-twistor's generating scalar potential and the twistor itself |
| $Ζ=\tilde{Ξ}\circ\tilde{Ξ}^*=W+iP$ | Energy–momentum biquaternion of a twistor |
| $\lVert\tilde{Q}\rVert^2$ | Euclidean norm $\sum_{\imath} \lvert Q_{\imath}\rvert^2$; the Euclidean difference $\lvert Q_t\rvert^2 - \sum_{\imath\in\{x,y,z\}} \lvert Q_{\imath}\rvert^2$; the source's pseudonorm is $i\sqrt{\sum_{\imath\in\{x,y,z\}} \lvert Q_{\imath}\rvert^2 - \lvert Q_t\rvert^2}$ |
| $\tilde\Pi_{\mathrm{id},1,2}(\vec u)=\tfrac12(e_t\pm i\vec u)$ | Rank-one Hermitian idempotents; the $H$-twistor's amplitude is a real multiple of one |
| $Z(\kappa)$, $\kappa\in\mathbb{C}$ | World line of the "virtual" charge generating a shear-free null congruence (Kassandrov) |
| $\{\zeta,\tau\}$, $(Z-\mathcal{Z}(\kappa))\zeta=0$, $\tau=Z\zeta$ | Twistor field of the congruence; the Penrose incidence relation over complexified Minkowski space |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |

## Further Reading

- Roger Penrose, "Twistor algebra," *Journal of Mathematical Physics* 8 (1967) 345–366, for the original construction of twistor space and its algebra.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1: *Two-Spinor Calculus and Relativistic Fields* (Cambridge, 1984), for the two-component spinor calculus and the Weyl spinors.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 2: *Spinor and Twistor Methods in Space-Time Geometry* (Cambridge, 1986), for the twistor correspondence, the conformal group, and the geometry of null lines.
- Roger Penrose, "Solutions of the zero-rest-mass equations," *Journal of Mathematical Physics* 10 (1969) 38–39, for the Penrose transform.
- Roger Penrose, "Nonlinear gravitons and curved twistor theory," *General Relativity and Gravitation* 7 (1976) 31–52, for the half-flat construction.
- Roger Penrose and Malcolm A. H. MacCallum, "Twistor theory: an approach to the quantisation of fields and space-time," *Physics Reports* 6 (1973) 241–315, for the programme as a whole.
- S. A. Huggett and K. P. Tod, *An Introduction to Twistor Theory* (Cambridge, 1985), for a textbook treatment of the Penrose transform and the sheaf-cohomological formulation.
- R. S. Ward, "On self-dual gauge fields," *Physics Letters A* 61 (1977) 81–82, for the Ward correspondence.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the spinor modules and the double cover of the Lorentz group.
- L. A. Alexeyeva, "Differential algebra of biquaternions. 4. Twistors and twistor fields," arXiv:1406.5347 [math-ph] (2014), *Mathematical Journal* 13 (2013), for the algebraic twistors of a biquaternionic biwave equation, their invariants, their generating scalar potentials, and the energy–momentum biquaternions of the travelling, stationary and static families, whose bracket inconsistency is recorded above. The stationary kernel of the same paper is in *The Yang–Mills Equation in Biquaternionic Form*.
- L. A. Alexeyeva, "Generalized Dirac equation with vector structural coefficient and its generalized solutions in biquaternions algebra," *Journal of Mathematics and System Science* 5 (2015) 309–314 (doi:10.17265/2159-5291/2015.08.001), for the journal-published English statement of the same construction: the space of tempered generalized functions in which its solutions are built, the case analysis of the structural coefficient, the standing twistors, and the source's own names for the equation and for the family.
- V. V. Kassandrov, "Algebrodynamics in Complex Space-Time and the Complex-Quaternionic Origin of Minkowski Geometry", arXiv:gr-qc/0602088 (2006), for the shear-free null congruences generated by the complex eikonal equation, the twistor field of the congruence and its incidence relation, the complex null cone equation, the ensemble of its roots (the "duplicons"), and the observable space-time that the programme builds from them. The group-theoretic side — the algebra automorphisms $SO(3,\mathbb{C})$ as the proper Lorentz group on bilinearly induced real coordinates — is in *The Lorentz Group as Biquaternion Norm Automorphisms*.
