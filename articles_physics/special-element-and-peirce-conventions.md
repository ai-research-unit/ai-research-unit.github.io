# __Special Element and Peirce Conventions__

----> <a href="../articles_physics_simplified/special-element-and-peirce-conventions_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

These are the conventions of the central map and of the special elements. The central map is the restriction of multiplication by the scalar imaginary $i$ to the remarkable subspaces, and the series reads it in four places under four names. The special glyphs — root, idempotent, nilpotent, value, spin and the two spinors — are notational, and the article fixes what each glyph promises about the object that carries it.

The article assumes the base and the subspaces of *Algebra and Element Conventions* and the norms of *Norm and Pairing Conventions*, where a class is defined by a norm.

No contravariant index appears in this article, and none appears anywhere in the series. The one metric is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$; a metric that is the identity raises nothing, so a raised index would name the same index twice. Every coefficient is written low, every contraction is written as a sum with the weight $\sum_{\imath}\varepsilon_{\imath}$, and no letter carries a raised spacetime index, in a display, in a table or in a definition.

**Scope, and the reading that is not fixed here.** This file fixes glyphs, case and indices. The passage from one declared direction to the oriented orthonormal basis and the Peirce basis — the reading in which those glyphs are used together — is stated once in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html), and this file legislates nothing about it.

## The Central Map and Its Restrictions

The scalar imaginary $i$ is central, so multiplication by it is one $\mathbb{C}$-linear map of the algebra, and the movements the series reads in four places are its restrictions to the subspaces. The generator satisfies $(ie_t)^2=-e_t$, so its powers close on four values and the group $\exp(i\theta_{\mathrm{cen}})e_t$ of the centre interpolates between them. The remarkable subspaces carry the restrictions.

Here $\theta_{\mathrm{cen}}$ is the central phase: it is the argument of a unit complex number, so it is real.

| Subspace | $i\,\cdot$ | The name |
|---|---|---|
| $\mathbb{B}_{C}$, the complex time sector | Itself | The global phase |
| $\mathbb{B}_{V}$, the complex space sector | Itself | The duality rotation |
| $\mathbb{B}_{H}$ and $\mathbb{B}_{iH}$ | Each other | The Wick rotation |
| $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ | Each other | The material–informational exchange |

The rule that ties the names is a rule about the generator and not about the subspaces: the map is central, so it acts the same way in every subspace, and it is a scalar that acts through the centre and never through the quaternion directions; a non-central generator would give one rotation per representation. It is a rotation and not a projection, a collapse or a measurement — a loss of information is a non-invertible map and belongs to *The Operators: One-Sided, Two-Sided, Two-Sided Operator*.

The relation to the Wick rotation. The coordinate continuation $r'_t \mapsto -i\tau$ of *Interpretation of the Wick Rotation in the Biquaternion Universe*, and the two senses in which the series uses the phrase *Wick rotation* — the exchange of the real and imaginary sectors, on the whole element, and the continuation of the time coordinate, a relabeling of one coordinate — are set out there. The two share one generator and one temporal sign flip, and they are not the same map.

The phase gate of the gate articles is a rotation about $\vec e_z$, a non-central generator, and it must not be identified with the central rotation.

## The Special Elements: Potencies and Roots

The special glyphs are notational. A root $\tilde{Ζ}$, an idempotent $\tilde Q_{\mathrm{id}}$ or a nilpotent $\tilde q_{\mathrm{nil}}$ is not a different kind of object from a generic $\tilde Q$: the glyph records what the element is known to be, at the point of use.

### Element Potencies

**The element is generic, and the potency is a tag.** An element of the algebra is written with the Q family, $\tilde Q$, $\tilde q$, $Q$, or $\breve Q$ by layer. Potency is a class of elements, and a **class potency** is written as an optional lowercase subscript on that generic glyph when the class is relevant; it is never a separate element glyph and never a coordinate label. *Potency* means the class or its tag and nothing else: the scalar $\alpha$ is the coefficient and its reciprocal $\alpha^{-1}$ is the rescaling scalar, not the potency. The four are four classes, or the four class potencies, and the classification of the algebra is a statement about the partition, not about four new objects.

#### The Four Class Potencies

Four classes partition the algebra $\mathbb{B}$. A class potency is a four-way class of elements, not a property of an element and not a scalar; the class is the definition, and the equivalent condition is a theorem (*The Potencies of the Four Strata*, §*Potency* and §*The Potency of Each Stratum*).

| tag | class | definition | equivalent condition | note |
|---|---|---|---|---|
| $\mathrm{apo}$ | apotent | no non-zero scalar multiple is a nilpotent, an idempotent or a unipotent | $N\neq0$, $B^2\neq0$ | the open dense class and the complement of the other three |
| $\mathrm{nil}$ | nilpotent | $\tilde Q^2=0$ | $N=0$, $B^2=0$ | includes $0$; scaling preserves the class |
| $\mathrm{sid}$ | scaled idempotent | $\tilde Q=\alpha p$, $\alpha\in\mathbb{C}^\times$, $p^2=p$, $p\notin\{0,e_t\}$ | $N=0$, $B^2\neq0$ | the scaled class |
| $\mathrm{sun}$ | scaled unipotent | $\tilde Q=\alpha u$, $\alpha\in\mathbb{C}^\times$, $(u-e_t)^2=0$ | $N\neq0$, $B^2=0$ | the scaled class; includes $e_t$ at $\alpha=1$ |

The idempotent shape excludes the two scalar solutions $0$ and $e_t$ of $p^2=p$. Thus $0$ is class $\mathrm{nil}$ even though $0^2=0$, and it is neither $\mathrm{sid}$ nor $\mathrm{id}$; $e_t$ is class $\mathrm{sun}$ and may be refined to $\mathrm{uni}$, and it is neither $\mathrm{sid}$ nor $\mathrm{id}$. **No scaled-nilpotent tag exists**: scaling preserves nilpotency, since $(\alpha\tilde Q)^2=\alpha^2\tilde Q^2=0$ for every $\alpha\in\mathbb{C}^\times$, so the nil class is already a cone. No property sense exists outside the class tags, and there is no separate roster of idempotents and nilpotents in the element vocabulary.

#### The Exact Potencies

The tags $\mathrm{id}$ and $\mathrm{uni}$ are the **exact potencies**: they mark the shapes at coefficient $\alpha=1$ inside the two scaled classes. They are optional refinements, not classes of their own; there are no exact-potency classes.

| tag | potency | class | condition | edge case |
|---|---|---|---|---|
| $\mathrm{id}$ | idempotent | $\mathrm{sid}$ | $\tilde Q^2=\tilde Q$ and $\tilde Q\notin\{0,e_t\}$ | $0$ is not tagged $\mathrm{id}$; it is class $\mathrm{nil}$ |
| $\mathrm{uni}$ | unipotent | $\mathrm{sun}$ | $(\tilde Q-e_t)^2=0$ | includes $e_t$; $e_t$ is class $\mathrm{sun}$ and may be tagged $\mathrm{uni}$ |

An element tagged $\mathrm{id}$ also has the class potency $\mathrm{sid}$, and an element tagged $\mathrm{uni}$ also has the class potency $\mathrm{sun}$. An exact potency is never used outside its class.

#### The Optional Subscript

**The tag is optional.** The generic element is $\tilde Q$, with the sector label when the sector matters: $\tilde Q_\Psi$, $\tilde Q_\Phi$. The potency tag is written only when the class is relevant — in a definition, in a classification statement, in a proof step that uses the class, or where a sentence would otherwise leave the class open — and it is dropped where the class is irrelevant or already fixed by the sentence. It is not a new element and not a new identity: $\tilde Q$ and $\tilde Q_{\mathrm{nil}}$ are the same kind of object, the second carrying a class subscript.

$$
\tilde Q_{\mathrm{apo}},\qquad
\tilde Q_{\mathrm{nil}},\qquad
\tilde Q_{\mathrm{sid}},\qquad
\tilde Q_{\mathrm{sun}},\qquad
\tilde Q_{\mathrm{id}},\qquad
\tilde Q_{\mathrm{uni}} .
$$

**The subscript order.** The potency tag follows the sector label and precedes the sign and the index, in the order **sector, potency, sign, index**:

$$
\tilde Q_{\Psi,\mathrm{id}},\qquad
\tilde Q_{\mathrm{id},j},\qquad
\tilde Q_{\mathrm{nil},ij},\qquad
\tilde Q_{\mathrm{sid},1},\qquad
\vec Q_{\mathrm{nil}} .
$$

A sign or an index written on a generic element is an ordinary sign or index of that element; it is not a Peirce corner. Peirce corners belong only to the basis glyph $\Pi$. The tag is never a coordinate label: in the tilde-free layers the coordinates are $Q_{++},Q_{+-},Q_{-+},Q_{--}$, and no coordinate is written $Q_{\mathrm{id}}$ or $Q_{\mathrm{nil}}$.

#### The Idempotent Convention

A solution of $p^2=p$ has class $\mathrm{sid}$ when $p\notin\{0,e_t\}$ and its exact tag is $\mathrm{id}$ at $\alpha=1$; the excluded scalars $0$ and $e_t$ are class $\mathrm{nil}$ and $\mathrm{sun}$ respectively. A free idempotent element is written with the generic glyph and the tag, $\tilde Q_{\mathrm{id}}$ in the biquaternion and split-biquaternion layers, $\tilde q_{\mathrm{id}}$ in the quaternion and split-quaternion layers, and $Q_{\mathrm{id}}$ in the complex, split-complex, dual and reduced-biquaternion layers. The diagonal units of the Peirce basis are $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ in the sign pair; a general family writes $\Pi_{n,ab}$.

#### The Nilpotent Convention

A nilpotent satisfies $Q^2=0$ and is class $\mathrm{nil}$; the square is read in a named product, the algebra product unless the statement names another, so the class is relative to the product. Scaling preserves the class and there is no scaled-nilpotent tag. A free nilpotent element is written $\tilde Q_{\mathrm{nil}}$ in the biquaternion layers, $\tilde q_{\mathrm{nil}}$ in the quaternion layers, and $Q_{\mathrm{nil}}$ in the tilde-free layers; a pure nilpotent carries the arrow and no tilde, $\vec Q_{\mathrm{nil}}$ or $\vec q_{\mathrm{nil}}$. On the Peirce basis the off-diagonal mixed units are $\vec\Pi_{\mathrm{nil},+-}$ and $\vec\Pi_{\mathrm{nil},-+}$ where pure; a basis idempotent has no arrow.

#### The Peirce-Basis Glyph

**$\Pi$ is the Peirce-basis glyph and nothing else.** It denotes the members of a complete orthogonal idempotent family and their mixed off-diagonal units. In the biquaternion sign pair the idempotent units are $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$, and the mixed units are $\vec\Pi_{\mathrm{nil},+-}$ and $\vec\Pi_{\mathrm{nil},-+}$ where pure; the basis tag $\mathrm{id}$ or $\mathrm{nil}$ is written on $\Pi$ with the sign corner. A general family labelled $n$ writes $\Pi_{n,ab}$ with the ordered pair of member labels $a,b$; for the two-member sign pair this gives $\Pi_{n,++}$, $\Pi_{n,--}$, $\Pi_{n,+-}$, $\Pi_{n,-+}$. A bare $\Pi$ is forbidden, and the ordinal corners $1,2,11,12,21,22$ are never written for the sign pair. The local product order fixes the off-diagonal labels. A basis idempotent has no arrow; a basis mixed unit carries the arrow when pure.

**The layers.** The generic element and the Peirce basis are written layer by layer, with the case rule of the layer:

| layer | generic free element | Peirce basis in the sign pair |
|---|---|---|
| $\mathbb{B}$, $\mathbb{B}_{\mathrm{spl}}$ | $\tilde Q$ | $\tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},--}$, $\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}$ where pure |
| $\mathbb{H}$, $\mathbb{H}_{\mathrm{spl}}$ | $\tilde q$ | $\tilde\pi_{\mathrm{id},++}$, $\tilde\pi_{\mathrm{id},--}$, $\vec\pi_{\mathrm{nil},+-}$, $\vec\pi_{\mathrm{nil},-+}$ where pure |
| $\mathbb{C}$, $\mathbb{C}_{\mathrm{dln}}$ | $Q$ | — |
| $\mathbb{C}_{\mathrm{spl}}$, reduced $\mathbb{B}$ | $Q$ | only the basis corners present, $\Pi_{\mathrm{id},++}$, $\Pi_{\mathrm{id},--}$ |

The tilde marks the quaternion and biquaternion layers and nobody else; the capital marks the algebras with a complex or quaternionic factor; the tilde-free layers write the plain capital. A corner symbol is written only where that basis unit exists and is nonzero; a zero component is written $0$, not a decorated $\Pi$.

**Non-basis uses leave the glyph.** A $\Pi$ that is not a Peirce-basis unit is not kept: a generic idempotent or nilpotent becomes the tagged $Q$; a pure state becomes $\tilde Q_{\Psi,\mathrm{id}}$ or $\tilde\rho$ where the state convention applies; a measurement member becomes $\tilde Q_{\mathrm{id},j}$; an operator projection on a carrier follows the operator convention and carries no $\Pi$; and the frame-change matrix $C_\Pi$ is a matrix of the Peirce frame, not a basis element, and is renamed separately. No sentence reads one glyph in two roles. The glyph $U$, with $\tilde u$ and $\tilde U$, is fixed by *Norm and Pairing Conventions* for a norm-one element: a non-trivial idempotent and a non-zero nilpotent both have $N=0$, so neither can take the $U$ glyph.

#### The Rescaling Scalar

The coefficient $\alpha$ and the **rescaling scalar** $\alpha^{-1}$ are defined only on the two scaled classes $\mathrm{sid}$ and $\mathrm{sun}$. On those classes $\tilde Q=\alpha\cdot(\text{shape})$ and $\alpha^{-1}\tilde Q$ is the normalized shape; $\alpha=Q_t$ on $\mathrm{sun}$ and $\alpha=2Q_t$ on $\mathrm{sid}$. On $\mathrm{nil}$ and $\mathrm{apo}$ there is no coefficient, no rescaling scalar and no normalized shape. The word *potency* is not the scalar $\alpha^{-1}$; the scalar is the rescaling scalar, and *potency* is only the class tag.

#### The Root

The root keeps its own glyph, $\tilde{Ζ}$, $\tilde\zeta$ or $Ζ$ by layer, and stands outside the potency partition; it carries no potency tag. Its class, when needed, is said in words, by §*The Root Convention*.

### The Root Convention

The roots carry a symbol of their own, beside the idempotent $\tilde Q_{\mathrm{id}}$ (§*The Idempotent Convention*) and the nilpotent $\tilde q_{\mathrm{nil}}$ (§*The Nilpotent Convention*): the **root glyph**, in the two cases.

A **root of $1$** of the algebra is an element $\tilde{Ζ}$ with $\tilde{Ζ}^2 = 1$. More generally a **root of a central value** $Q_t$ is an element with $\tilde{Ζ}^2 = Q_te_t$. The roots of the three central values $-1, 0, +1$ are those of *Square Roots of Minus One, Zero and Plus One in the General Plain Algebra*, and the general root is that of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*; the roots the series uses are the roots of $1$.

**The square is read in a named product**, the algebra product unless the statement names another, as for the nilpotents (§*The Nilpotent Convention*), and the class is relative to the product; the roots of a value in the four general products are those of *Square Roots of a General Element in the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*.

The case rule splits the glyph, as it does for the elements, the idempotents and the nilpotents. The roots of the biquaternion and split-biquaternion layers carry the upper-case tilde, $\tilde{Ζ}$; those of the quaternion and split-quaternion layers carry the lower-case tilde, $\tilde{\zeta}$; those of the complex, split-complex and dual layers carry the plain capital, $Ζ$; and those of the reduced biquaternion layer carry the same plain capital, $Ζ$, no tilde being written where there is no quaternionic factor. The layer fixes the glyph.

The coordinates carry the letter of the root: in $\mathbb{B}$ the root is $\tilde{Ζ} = Ζ_te_t + Ζ_x\vec e_x + Ζ_y\vec e_y + Ζ_z\vec e_z$ with $Ζ_{\imath} = \zeta_{\imath} + i\zeta'_{\imath}$, its scalar part $Ζ_t$ and its vector part $\vec{Ζ} = \vec\zeta + i\vec\zeta'$; in $\mathbb{H}$ it is $\tilde\zeta = \zeta_te_t + \zeta_x\vec e_x + \zeta_y\vec e_y + \zeta_z\vec e_z$ with real $\zeta_{\imath}$.

It is allowed to add subscripts when several roots are used. The subscript of a root is numeric when it counts and a role label when it names. Where more than one occurs the roots are numbered, $\tilde{Ζ}_1, \tilde{Ζ}_2$, as for the nilpotents and for the idempotent pairs other than the complete sign pair of §*The Idempotent Convention*; where a root plays a named role, it carries the role in upright roman as its subscript. A sign is a subscript where the statement needs one.

The adjoined generator of the double carries the root glyph. The double $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{B}_{\mathbb{R}}$ carries a central root of $-1$ outside $\mathbb{B}_{\mathbb{R}}$; it is written $\tilde{Ζ}_{\mathrm{ad}}$, the biquaternion root glyph with the role subscript $\mathrm{ad}$ of the paragraph above. It is a root of the double, not an element of $\mathbb{B}$. The sign of the double is $\chi=i\tilde{Ζ}_{\mathrm{ad}}$, with $\chi^2=e_t$, and it is the central form of the fifth basis operator of a frame, $\mathsf{V}_{\mathrm{vol}}=-iR_{\vec e_z}$, written in the double. The basis operator is one example of the right slot and not the definition of the label, which is a side of an operator and needs no element; §*The Value Convention* states both, and neither is called chirality in this file. No other letter is used for either.

The root glyph is therefore split by the case rule, and the split is the reason the convention is stated:

| Symbol | Role |
|---|---|
| $Ζ$ | A root of $1$ of the complex, split-complex or dual layer, where no tilde is written |
| $Ζ_\pm$ | A root of $1$ of the reduced biquaternion layer, where no tilde is written |
| $\tilde{\zeta}$ | A root of $1$ of the quaternion or split-quaternion layer |
| $\tilde{Ζ}$ | A root of $1$ of the biquaternion or split-biquaternion layer |

### The Peirce Convention

#### The General Peirce Convention

**Introduction.** A Peirce decomposition writes an algebra as a direct sum of Peirce components, one for each ordered pair of members of a complete family of orthogonal idempotents. This convention fixes the words and the glyphs for those components; the articles state the properties.

**Scope.** $A$ is an associative algebra with unit $1$ over a field. Every Peirce article uses the four levels below and no others.

**The family.** A family labelled $n$ has members $\Pi_{n,aa}$ indexed by declared member labels $a$; it is **complete, orthogonal and idempotent** when

$$
\Pi_{n,aa}^2=\Pi_{n,aa},\qquad \Pi_{n,aa}\Pi_{n,bb}=0\ (a\ne b),\qquad \sum_a\Pi_{n,aa}=1 .
$$

The family label $n$ names the family and the ordered pair $(a,b)$ names the two members; a numeral in a corner is a declared member label, not an ordinal position. The family is unordered. A family that does not sum to $1$ is not a Peirce family; adjoining the complement is a construction of the articles, not part of this convention. The sign pair $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ belongs to §*The Idempotent Convention* and is the two-member case with member labels $+$ and $-$.

**The decomposition.** The Peirce decomposition relative to the family is

$$
A=\bigoplus_{a,b}A_{ab},\qquad A_{ab}=\Pi_{n,aa}A\Pi_{n,bb} .
$$

The left label is written first. The summands are **Peirce components**, and the array of them is the **Peirce table**. The components multiply by the rule: the second label of the first factor must equal the first label of the second, otherwise the product is zero. So $A_{ab}A_{bc}\subseteq A_{ac}$, and $A_{ab}A_{cd}=0$ when $b\ne c$.

The decomposition is **canonical**: it depends on the family and on nothing else. A component is called a **line** when it is one-dimensional. The word **fine** is used only for a maximal family, when every component is a line. The word **complete** refers only to $\sum_a\Pi_{n,aa}=1$. The word **full** is not used.

**The basis and the frame group.** A **Peirce basis** is a choice of one nonzero element in each line, with

$$
E_{ab}E_{bc}=E_{ac},\qquad E_{aa}=\Pi_{n,aa} .
$$

It exists only when the components are lines, it is not canonical, and every statement using it says so: "in a Peirce basis", "in the basis adapted to the family".

The **Peirce frame group** is the replacement

$$
E_{ab}\longmapsto t_at_b^{-1}E_{ab},\qquad t_a\ne0,
$$

which leaves the family, the components and the products fixed. With a star, $\lvert t_a\rvert=1$ and the frame group is a torus of phases.

A **Peirce frame** is a Peirce basis together with the data that selects it.

**Coordinates and spinors.** The **Peirce coordinates** of an element $Q\in A$ are the numbers $Q_{ab}$ in $Q=\sum_{a,b}Q_{ab}E_{ab}$. **A coordinate is a scalar of the coefficient field, so it carries the case and no tilde**: $q_{ab}$ for a real element, $Q_{ab}$ for a complex, split-complex or dual one. The tilde marks the quaternionic factor of the *element* and is never written on a coordinate, by *Algebra and Element Conventions*, §*The Elements and their Coefficients*, where the biquaternion is $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with $Q_\mu$ complex and no tilde, and by §*The Root Convention*, where the root $\tilde{Ζ}$ carries the coordinates $Ζ_\mu$. No separate letter is used for a coordinate. The tags $\mathrm{id}$ and $\mathrm{nil}$ are never coordinate labels.

A **spinor** is the tuple of coordinates of one row of the table, at fixed left label,

$$
(Q_{ab})_b\quad\text{at fixed } a .
$$

When a spinor is treated as an object of its own, its entries are the coordinates $Q_{ab}$ of one row, in the glyph of the element. The frame group acts on a spinor by $Q_{ab}\mapsto t_bQ_{ab}$, up to the common factor $t_a$, which is its overall phase. The word at this level names the tuple and never an element of $A$; the carrier element is the elementary spinor of §*The Spinor Convention*, and the tuple is its coordinate form.

**Glyphs of the invertibles.**

| Unit | Glyph |
|---|---|
| Diagonal unit | The idempotent, $\Pi_{n,aa}$ |
| Off-diagonal unit, abstract algebra | The mixed unit, $\Pi_{n,ab}$ ($a\ne b$), with the tilde in the quaternionic layers and the arrow where pure |
| Off-diagonal unit, in $M_n$ | The matrix unit, $E_{ab}$ |
| Several units in one component | Counting subscript, $\Pi_{n,ab,1},\dots,\Pi_{n,ab,m}$ |

$E_{ab}$ is written only when the objects are matrices. In an abstract algebra the generic letter $E$ is not used.

**What is not a Peirce notion.** A root of unity, an eigenvalue, a grading, a weight, a Cartan subalgebra. A root may produce a family, through its Lagrange idempotents; the family is then a Peirce family like any other, and the root adds nothing to the Peirce vocabulary. Nor is a chirality a Peirce notion: the chirality of an operator is the side on which it multiplies (*Special Element and Peirce Conventions*, §*The Value Convention*); the Peirce sign of the third axis, $iR_{\vec e_z}$, is minus the chirality operator of the frame, a coincidence of arrays at that one root and not an identity of notions (*Operator Chirality on the Biquaternion Algebra*, §*What Operator Chirality Is Not*). Neither is an ordered or nested reading of the family: an order on the indices, a sequence of cuts, a cumulative sum of the members. When an article reads the family step by step, it says so there, and the reading is called there what it is.

**Excluded vocabulary.** Left ideal, right ideal, minimal left ideal, carrier, module and representation are not used at the levels of the family and of the decomposition, and are not used to define a spinor here; the one place where a spinor is defined through an ideal is §*The Spinor Convention*, and it says so. A sum $\bigoplus_bA_{ab}$ or $\bigoplus_aA_{ab}$ is a **row** or a **column** of the Peirce table, never a component and never a carrier. If another article needs an ideal, it names it there, under its own name, with an explicit pointer.

**Symbols.**

| Symbol | Meaning |
|---|---|
| $\Pi_{n,aa}$ | A member of the complete orthogonal family labelled $n$ |
| $A_{ab}$ | A Peirce component, left label first |
| $\Pi_{n,ab}$ | An off-diagonal Peirce unit ($a\ne b$); the tilde in the quaternionic layers and the arrow where pure |
| $E_{ab}$ | A matrix unit, only in $M_n$ |
| $Q_{ab}$ | A Peirce coordinate, the entry of a spinor |
| $Ζ$ | A root of unity, by the case rule |

**The summary sentence.** The family gives the components, the decomposition is canonical, the basis is chosen, the frame group is its freedom, and the spinor is a tuple of coordinates in that basis.

#### The Biquaternion Peirce Convention

**Introduction.** The general Peirce convention read in the biquaternion algebra $\mathbb{B}$. It adds nothing to the family and fixes nothing about it; it fixes only the glyphs and the case rule of the layer.

**Scope.** $A=\mathbb{B}$, with unit $e_t$. The upper-case tilde is written in this layer, and a pure element carries the arrow and no tilde. At the sign pair the corners are named by the member labels of the basis unit they carry (§*The Decomposition*). The coordinates are the complex scalars $Q_{++},Q_{+-},Q_{-+},Q_{--}$, with no tilde (§*The General Peirce Convention*, §*Coordinates and spinors*). The four levels of §*The General Peirce Convention* are used, and no others.

**The family.** The complete, orthogonal and idempotent family is the sign pair $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ in $\mathbb{B}$, with ordered member labels $+$ and $-$. The canonical frame of the matrix model is written in the standard pair and its mixed units, $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec e_z)$, $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec e_z)$ and $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y)$, $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y)$; that is a choice of frame, owned by *Matrix Representations Conventions*, §*The Peirce Frame*, and it fixes nothing here. The glyph is governed by §*The Idempotent Convention*.

**The decomposition.**

$$
\mathbb{B}=A_{++}\oplus A_{+-}\oplus A_{-+}\oplus A_{--},\qquad A_{ab}=\tilde\Pi_{\mathrm{id},a}\mathbb{B}\tilde\Pi_{\mathrm{id},b},\quad a,b\in\{+,-\} .
$$

The left index is written first. The summands are Peirce components and the array is the Peirce table. The components multiply by the rule: the second label of the first factor must equal the first label of the second, otherwise the product is zero. So $A_{ab}A_{bc}\subseteq A_{ac}$, and $A_{ab}A_{cd}=0$ when $b\ne c$. The decomposition is canonical: it depends on the family and on nothing else.

**The label is the ordered pair of member labels.** At the sign pair of §*The Idempotent Convention* — the pair $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ — the four corners are labelled $\mathbb{B}_{\mathrm{id},++},\mathbb{B}_{\mathrm{nil},+-},\mathbb{B}_{\mathrm{nil},-+},\mathbb{B}_{\mathrm{id},--}$ and the four coordinates are $Q_{++},Q_{+-},Q_{-+},Q_{--}$. No ordinal corner label is written; a numeral appears only as a declared member label in a general family.

**The basis and the frame group.** The diagonal units are the idempotents themselves,

$$
\tilde\Pi_{\mathrm{id},++}\in A_{++},\qquad \tilde\Pi_{\mathrm{id},--}\in A_{--},
$$

and the mixed units carry the nilpotent glyph, with the arrow where the element is pure,

$$
\vec\Pi_{\mathrm{nil},+-}\in A_{+-},\qquad \vec\Pi_{\mathrm{nil},-+}\in A_{-+}.
$$

A Peirce basis is a choice of these two units, and every statement using it says so. The frame group is

$$
\vec\Pi_{\mathrm{nil},ab}\longmapsto t_at_b^{-1}\vec\Pi_{\mathrm{nil},ab},\qquad t_+,t_-\ne0,
$$

which leaves the family, the components and the products fixed. With a star, $\lvert t_a\rvert=1$ and the frame group is a torus of phases.

**Coordinates and spinors.** An element is

$$
\tilde Q=Q_{++}\tilde\Pi_{\mathrm{id},++}+Q_{+-}\vec\Pi_{\mathrm{nil},+-}+Q_{-+}\vec\Pi_{\mathrm{nil},-+}+Q_{--}\tilde\Pi_{\mathrm{id},--},
$$

with the arrow where the basis at an axis is the one meant.

The four coefficients $Q_{++},Q_{+-},Q_{-+},Q_{--}$ are the **Peirce coordinates**: complex scalars, no tilde, each attached to the corner of the basis unit it multiplies. A spinor is a pair of coordinates in one row:

$$
(Q_{++},Q_{+-})\quad\text{and}\quad(Q_{-+},Q_{--}).
$$

The frame group scales a mixed unit by $t_i t_j^{-1}$ and its coordinate by the inverse, $Q_{ij}\mapsto t_j t_i^{-1}Q_{ij}$, which leaves $\tilde Q$ fixed; the common factor of a row is its overall phase. The word spinor belongs to this level only.

**Glyphs of the invertibles.**

| Unit | Glyph |
|---|---|
| Diagonal, $A_{++}$, $A_{--}$ | $\tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},--}$ |
| Mixed, $A_{+-}$, $A_{-+}$ | $\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}$, with the arrow where pure |
| Several units in one line | Counting subscript, $\vec\Pi_{\mathrm{nil},+-,1},\dots$ |
| Quaternion or split-quaternion layer | $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$ and $\vec\pi_{\mathrm{nil},+-},\vec\pi_{\mathrm{nil},-+}$ |
| Complex, split-complex or dual layer | $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ and $\Pi_{\mathrm{nil},+-},\Pi_{\mathrm{nil},-+}$, with no tilde |
| Matrix model of $\mathbb{B}$ | $E_{ij}$, 1-based, only there |

No generic $E$ is written outside the matrix model, and no tilde on a pure element.

**Symbols.**

| Symbol | Meaning |
|---|---|
| $\tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},--}$ | The complete orthogonal pair |
| $A_{ab}$; $\mathbb{B}_{\mathrm{id},++},\mathbb{B}_{\mathrm{nil},+-},\mathbb{B}_{\mathrm{nil},-+},\mathbb{B}_{\mathrm{id},--}$ | A Peirce component, labelled by the ordered pair of member signs |
| $\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}$ | The mixed Peirce units, nilpotents |
| $E_{ij}$ | A matrix unit, only in the matrix model |
| $Q_{++},Q_{+-},Q_{-+},Q_{--}$ | A Peirce coordinate, a complex scalar and the entry of a spinor, no tilde |
| $t_+$, $t_-$ | The frame parameters |

**The summary sentence.** The family gives the four components, the decomposition is canonical, the two mixed units are chosen, the frame group is their freedom, and the spinor is a pair of coordinates in one row.

**The index pair is also a pair of weights.** The Peirce label is a position and a spectrum at once: on $\mathbb{B}_{\mathrm{id},++}$ the left and right multipliers by the imaginary axis have eigenvalues $(+,+)$; on $\mathbb{B}_{\mathrm{nil},+-}$ they have $(+,-)$; on $\mathbb{B}_{\mathrm{nil},-+}$ they have $(-,+)$; and on $\mathbb{B}_{\mathrm{id},--}$ they have $(-,-)$. The one-sided weights are $\lambda_L=\pm\tfrac12$ and $\lambda_R=\pm\tfrac12$, and the difference is the weight of the conjugation. No second notation is introduced: **the label carries the weight**, read on the corner. The per-unit table and the two readings are [The Peirce Index as a Pair of Weights — The One-Sided and Two-Sided Readings of a Peirce Basis](../articles_maths/the-peirce-index-as-a-pair-of-weights.html).

### The Value Convention

The word, on an operator. Operator chirality is the side on which an operator multiplies: the left slot for a pure left multiplier, $\,L_{\tilde Q}$; the right slot for a pure right multiplier, $\,R_{\tilde P,\Phi}$; both slots for a basis operator whose two multipliers are both occupied. The label is read from the basis operator and from nothing else: no root, no idempotent, no ideal, no spinor and no Clifford relation enters it. The vocabulary is *Operator Family Conventions*, §*The Slot Label, Which Is the Chirality*, and the properties of the two one-sided families and of the label are *Operator Chirality on the Biquaternion Algebra*, both in the mathematical corpus. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

The word, on a spinor. Spinor chirality is the value: which eigenspace of the chirality operator an element occupies, left-handed or right-handed. It is a property of a field and not of an operator, and it is the reading a physicist gives the bare word. The two words are not rivals. A field's spinor chirality is read with the operator chirality of the operator that splits it: the operator's side says how it acts, the field's value says which half it lives in. A value needs an axis, because the eigenspaces are the ideals of a declared $\vec u$; a side needs none.

One basis operator that realises the split. The side is the convention, and one operator shows it. For any scalar-free $u$ with $u^2=-e_t$ the operator
$$
-iR_u:\quad \tilde Q\mapsto-i\tilde Qu
$$
is a pure right multiplier; it squares to the identity, its scalar part is zero, and its two eigenspaces are of equal size. It is therefore an example of the right slot, and an example is never the definition of the label. Choose another $u$ and the basis operator changes while every label of every operator stays where it was.

The glyph is a name for one such basis operator. Where the corpus prints the basis operator of the third direction it writes $\mathsf{V}_{\mathrm{vol}}=-iR_{\vec e_z}$, and the subscript names that one operator and carries no part of the label. The definition of that operator is in *Operator Chirality on the Biquaternion Algebra*, and its gamma display is in *The AXF Matrices*, §*Why the Pauli and the Gamma Displays Are Refused*.

The subscript on an element. A basis operator acts on an element by right multiplication, and its spectrum is $+1,+1,-1,-1$, so the subscript of the element takes the two values $L$ and $R$: $\tilde Q_L$ is the $-1$ part and $\tilde Q_R$ the $+1$ part, in the letters of the Dirac literature. A product takes the letter of its right factor, and left multiplication keeps the letter. The subscript is a function of the element and of the basis operator chosen; the choice fixes which basis operator is used and not which value is called left. Chirality is the subscript: an element is $L$ or $R$, and those are the two values. The chirality of an operator is its slot, and the basis operator that reads the subscript is $\mathsf{V}_{\mathrm{vol}}$ of §*The Value Convention*, printed $\gamma_5$ in the gamma display. In the Peirce display $\gamma_5=\operatorname{diag}(-I_2,I_2)$, so $\tilde Q_L$ is the upper block, which is $\tilde{\Xi}=(\tilde{\Xi}_{L},\tilde{\Xi}_{R})$; a display moves the entries and not the values. Every element is a sum of one of each, only the zero element is both, a product takes the letter of its right factor, and left multiplication keeps the letter. The subscript is a function of the element and of the declared frame, so an invertible element, a product and a general element carry it as well as a state.

**The three uses of the two letters.** $L_a$ and $R_b$ are the left and the right multiplier, an operator. $\mathsf M_{4L}$ and $\mathsf M_{4R}$ are the left and the right regular matrix, an array. $\tilde Q_L$, $\tilde Q_R$, $\tilde{\Xi}_{L}$ and $\tilde{\Xi}_{R}$ are the chirality of an element, and only the third applies to every element of the algebra.

What the word does not name. Three other objects are routinely offered and none is the label. The central form of the double, fixed in §*The Root Convention*, is a sign of an adjoined layer; a Peirce sign, $R_{\mathrm{axf},i\vec e_z}=iR_{\mathrm{axf},\vec e_z}$, is a copy index of two ideals; and the basis operator itself is an example of a side. The agreements between them hold only where the same element is used twice, and they are recorded as coincidences in *Operator Chirality on the Biquaternion Algebra*, §*What Operator Chirality Is Not*.

### The Spin Convention

**Spin is the intrinsic angular momentum of a particle.** In the rest frame the one-particle states satisfy $\tilde S_{\Psi}^2=\frac{1}{4\pi^{2}}\,s\,(s+1)$ and $\tilde S_{\Psi,z}=\frac{1}{2\pi}\,s_{z}$, with $s$ an integer or half-integer and $s_z=-s,\dots,s$; relativistically $s$ labels the little-group $SU(2)$ representation, and for a massless particle the label is helicity. The algebra supplies the rotation action and the weights of its generator on a representation, but neither the rest-frame one-particle space nor the unit $\frac{1}{2\pi}$: those are physical inputs. A classical vector is a **spin vector**, or intrinsic angular momentum, and the continuous $2+1$ parameter is a **statistics parameter**; neither is a second definition.

The algebraic definition, on a representation space. Let $(W,\rho)$ be an irreducible unitary representation of the rotation algebra generated by $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$. For an invertible element $\vec u$ the operator $\rho(\vec u\cdot\vec S)$ is self-adjoint and its spectrum does not depend on $\vec u$, so the representation has one spin and not one per axis:
$$
s=2\pi \max\operatorname{spe}\bigl(\rho(\vec u\cdot\vec S)\bigr)\in\tfrac12\mathbb{Z}_{\ge0},
$$
a scalar label and not a vector. The definition is the dimension of the representation space, $2s+1$; the maximum weight is the same number read off the generators, and that is the sentence an article computes with. The two agree on every representation the corpus uses (*From the Spin to the Carriers and the Closures*, §*The Spin Table*, in the mathematical corpus). The label is $s$ and the projection $s_z$. The half-angle is the exponential coordinate of the rotor, the Peirce index is a copy label, and the chirality is the side on which an operator multiplies, the fifth basis operator of §*The Value Convention* being the example of it that a frame writes down.

### The Spinor Convention

**Definition (elementary spinor).** An **elementary spinor** is an element of a complex two-dimensional space on which the left multiplications act irreducibly with weights $+\tfrac12$ and $-\tfrac12$, so that a rotation through $\theta_{\mathrm{cen}}$ about $\vec u$ multiplies it by $\exp(-2\pi i\,\theta_{\mathrm{cen}}\,\vec u\,\vec S)$. In $\mathbb{B}$ that module is a minimal left ideal,
$$
S_+(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},++}(\vec u),\quad S_-(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},--}(\vec u),\qquad \tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12\bigl(e_t+i\vec u\bigr),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12\bigl(e_t-i\vec u\bigr),
$$
with $\vec u$ a unit real vector; each is of complex dimension two and of spin $\tfrac12$, and the axis $\vec u$ is part of the datum. An element of $S_+(\vec u)$ is $d_0\tilde\Pi_{\mathrm{id},++}(\vec u)+d_1\mathrm{spt}(\vec u)$ with $d_0,d_1\in\mathbb{C}$, so an elementary spinor is a pair of complex numbers in a chosen module.

**Definition (Dirac spinor).** A **Dirac spinor** is an element $\tilde{Ξ}=\tilde{Ξ}_{L}+\tilde{Ξ}_{R}$ of $\mathbb{B}$, the two parts being its two components in the decomposition of $\mathbb{B}$ into minimal left ideals,
$$
\mathbb{B}=S_+(\vec u)\oplus S_-(\vec u),\qquad \tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12\bigl(e_t+i\vec u\bigr),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12\bigl(e_t-i\vec u\bigr),
$$
for a declared unit imaginary direction $\vec u$, and each part is an elementary spinor of complex dimension two. Every element of the algebra is a Dirac spinor and only the zero element has both parts zero, so the definition costs one declared axis and nothing else.

The two parts carry the chirality letters. The decomposition is the decomposition into the two values of the chirality: the basis operator $-iR_{\vec u}$ of §*The Value Convention* is $-1$ on $S_+(\vec u)$ and $+1$ on $S_-(\vec u)$, so $\tilde{Ξ}_{L}\in S_+(\vec u)$ is the $L$ part and $\tilde{Ξ}_{R}\in S_-(\vec u)$ the $R$ part, and at $\vec u=\vec e_z$ the basis operator is $\mathsf{V}_{\mathrm{vol}}=-iR_{\vec e_z}$. Exchanging the two letters is the substitution $\vec u\mapsto-\vec u$, because $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tilde\Pi_{\mathrm{id},--}(-\vec u)$: the pair is unordered, and the definition orders it only to name the two parts.

A column is a writing, not a definition. A column of two components is an elementary spinor written in a chosen module, and a column of four is a Dirac spinor written in a matrix model, one pair per part. The count $4=2\times2$ multiplies the spin dimension by the number of parts, and the two factors have different origins. Neither column is a second definition, and the definitions need no Clifford relation, no gamma basis operator and no extra rotation triple.

## Summary

Multiplication by $i$ is one map. On the centre it is the global phase; on the complex space sector it is the duality rotation; on the real and imaginary halves it is the Wick rotation, and on the two sectors it is the material–informational exchange. The generator satisfies $(ie_t)^2=-e_t$, and the group $\exp(i\theta_{\mathrm{cen}})e_t$ of the centre interpolates between the four values. The map is a rotation and not a projection, a collapse or a measurement, and it acts through the centre rather than through the quaternion directions.

The special glyphs are notational: a root $\tilde{Ζ}$, an idempotent $\tilde Q_{\mathrm{id}}$ and a nilpotent $\tilde q_{\mathrm{nil}}$ or $\tilde Q_{\mathrm{nil}}$ are generic elements whose glyph records what they are known to be. Every element is written with the Q family; the four **class potencies** $\mathrm{apo}$, $\mathrm{nil}$, $\mathrm{sid}$, $\mathrm{sun}$ and the two **exact potencies** $\mathrm{id}$, $\mathrm{uni}$ are optional subscripts on that glyph, in the order sector, potency, sign, index. The coefficient $\alpha$ and the rescaling scalar $\alpha^{-1}$ are defined on the two scaled classes only, and the glyph $\Pi$ is the Peirce-basis glyph only. A root is a root in the product the statement names; an idempotent squares to itself; a nilpotent squares to zero. The case rule applies to each, the coordinates carry the letter of the glyph, and several occurrences take subscripts by the rule of *Index and Notation Conventions*. The standard Peirce pair carries the arrow and not the tilde, because its members are pure.

Chirality is the side on which an operator multiplies, and not an element of the algebra: the left slot, the right slot, or both. The basis operator that shows it on a frame is the fifth basis operator, $\mathsf{V}_{\mathrm{vol}}=-iR_{\vec e_z}$, a pure right multiplier and hence an example of the right slot, $i$ times the product of the four basis operators of the frame, of spectrum $+1,+1,-1,-1$ on the elements. The subscript of an element takes the two values $L$ and $R$, read from that basis operator and from the declared frame. The central form of the chirality is the sign of the double, and a Peirce sign is neither the basis operator nor its central form.

Spin is defined once, on a representation space: it is the largest eigenvalue of $\vec u\cdot\vec S$ in units of $\frac{1}{2\pi}$, a scalar in $\tfrac12\mathbb{Z}_{\ge0}$ that does not depend on the axis, and physically it is the intrinsic angular momentum of a particle, with $\tilde S_{\Psi}^2=\frac{1}{4\pi^{2}}\,s\,(s+1)$, $\tilde S_{\Psi,z}=\frac{1}{2\pi}\,s_{z}$ and helicity in the massless case. The algebra supplies the rotation action and the weights of its generator; it supplies neither the one-particle space nor the unit $\frac{1}{2\pi}$.

An elementary spinor is an element of a module, a minimal left ideal $S_+(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},++}(\vec u)$, $S_-(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},--}(\vec u)$ of complex dimension two with weights $\pm\tfrac12$; a Dirac spinor is an element $\tilde{Ξ}=\tilde{Ξ}_{L}+\tilde{Ξ}_{R}$ of $\mathbb{B}$, its two parts being the components in $\mathbb{B}=S_+(\vec u)\oplus S_-(\vec u)$ for a declared axis $\vec u$. The two parts are the two values of the chirality, $\tilde{Ξ}_{L}$ in $S_+$ and $\tilde{Ξ}_{R}$ in $S_-$, and a column of two or of four components is a carrier element written in a basis and not a second definition.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $i\,\cdot$ | One central complex-linear map; its restrictions are the global phase, the duality rotation, the Wick rotation and the sector exchange |
| $\tilde{Ζ}$ | A root, $\tilde{Ζ}^2=e_t$ in the product the statement names |
| $\mathrm{apo}$, $\mathrm{nil}$, $\mathrm{sid}$, $\mathrm{sun}$ | The four class potencies, the tags $\mathrm{apo}$, $\mathrm{nil}$, $\mathrm{sid}$ and $\mathrm{sun}$ of the four-way partition of $\mathbb{B}$ |
| $\mathrm{id}$, $\mathrm{uni}$ | The exact potencies at $\alpha=1$ inside the scaled classes $\mathrm{sid}$ and $\mathrm{sun}$ |
| $\tilde Q_{\mathrm{apo}}$, $\tilde Q_{\mathrm{nil}}$, $\tilde Q_{\mathrm{sid}}$, $\tilde Q_{\mathrm{sun}}$, $\tilde Q_{\mathrm{id}}$, $\tilde Q_{\mathrm{uni}}$ | The tagged generic element; the tag is an optional subscript, written only when the class is relevant |
| $\alpha$; $\alpha^{-1}$ | The coefficient and the rescaling scalar, defined on the scaled classes $\mathrm{sid}$ and $\mathrm{sun}$ only |
| $\tilde Q_{\Psi,\mathrm{id}}$ | A pure state, the Hermitian rank-one idempotent of $\mathbb{B}_{\Psi}$; or $\tilde\rho$ where the state convention applies |
| $\Pi_{n,ab}$ | A Peirce-basis corner of a general family labelled $n$, with ordered member labels $a,b$ |
| $\tilde Q_{\mathrm{id}}$ | A free idempotent, $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$; the Peirce-basis diagonal units are $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ |
| $Q_{\mathrm{nil}}$ | A nilpotent of the complex, split-complex or dual layer, $Q_{\mathrm{nil}}^2=0$, written with the plain capital and no tilde |
| $\tilde Q_{\mathrm{nil}}$, $\tilde q_{\mathrm{nil}}$ | A nilpotent, $\tilde Q_{\mathrm{nil}}^2=0$; the capital in the biquaternion and split-biquaternion layers, the lower case in the quaternion and split-quaternion layers |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | The standard Peirce pair, $\tfrac12(i\vec e_x\mp\vec e_y)$, pure and written with the arrow; the signs of the quadruple, not numerals |
| $s$, $s_z$ | Spin and its projection, $\tilde S_{\Psi}^2=\frac{1}{4\pi^{2}}\,s\,(s+1)$ and $\tilde S_{\Psi,z}=\frac{1}{2\pi}\,s_{z}$; $s_{\mathrm{tot},z}$ for a total |
| left slot, right slot, both slots | Operator chirality: the side on which an operator multiplies, read from the basis operator |
| $\mathsf{V}_{\mathrm{vol}}$ | The chirality basis operator of a frame, $-iR_{\vec e_z}$ in the axis-free frame, a pure right multiplier; the Dirac display writes it $\gamma_5$ |
| $\tilde Q_L$, $\tilde Q_R$ | The two parts of an element named by the subscript; the value is returned by the chirality basis operator |
| $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$ | The generator of the rotation algebra |
| $\vec S$ | The generator read as one vector, $\vec u\cdot\vec S=u_{\imath}\tilde S_{\Psi,k}$; pure, so arrowed and without the tilde |
| $S_+(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},++}(\vec u)$, $S_-(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},--}(\vec u)$ | An elementary spinor's module, a minimal left ideal of complex dimension two |
| $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12(e_t+i\vec u)$, $\tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12(e_t-i\vec u)$ | The idempotents that generate the two modules, at the declared axis $\vec u$ |
| $\tilde{Ξ}$, $\tilde{Ξ}_{L}$, $\tilde{Ξ}_{R}$ | A Dirac spinor and its two parts, the $L$ part in $S_+$ and the $R$ part in $S_-$ |

## Further Reading

- [Conventions in the Biquaternion Universe](algebra-and-element-conventions.html), for the subspaces the central map acts on.
- [Conventions of the Norms and the Pairings](norm-and-pairing-conventions.html), for the norms that define the regular elements.
- [Index and Notation Conventions](index-and-notation-conventions.html), for the subscript rules these glyphs use.
- [The Operators of the Peirce Decomposition of $M_4(\mathbb{C})$](../articles_maths/the-operators-of-the-peirce-decomposition-of-m4c.html), for the Peirce family these elements generate.
- [Operator Chirality on the Biquaternion Algebra](../articles_maths/operator-chirality-on-the-biquaternion-algebra.html), for the two one-sided families, the properties of the chirality basis operator, and the objects the notion does not need.
- [The Carriers, the Representation, the Spin and the Closure](../articles_maths/the-carriers-the-representation-the-spin-and-the-closure.html), for the rotation algebra, the quadratic element and the definition of spin.
- [The Three Levels of the Spin-Half Carrier](../articles_maths/the-three-levels-of-the-spin-half-carrier.html), for the two definitions, the weights and the multiplicity of the two parts.
