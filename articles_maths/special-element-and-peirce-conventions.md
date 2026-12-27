# __Special Element and Peirce Conventions__

## Introduction

A root, an idempotent and a nilpotent are not new kinds of object: each is an element of the algebra, and the glyph records what the element is known to be at the point of use. This article fixes those glyphs, their case rule, their coordinates and their subscripts, and then the Peirce convention, which fixes the words and the glyphs of the decomposition that a complete family of idempotents generates, and finally the three words of a spinor: the spin, the elementary spinor and the Dirac spinor.

The special elements are read after the base because their case rule is the case rule of the elements, and before the representations because the canonical frame of the matrix model is the Peirce frame of the standard pair. The order is: the root, the idempotent, the nilpotent, then the general Peirce convention and its biquaternion reading, and then the spin and the two spinors, which are read on the carriers the convention produces.

The article assumes *Algebra and Element Conventions*, whose §*The Conjugations* fixes the star that the Hermitian idempotent uses, and it is assumed by *Matrix Representations Conventions*, whose §*The 4×4 Regular Representation* writes the canonical frame in the standard pair and its mixed units.

**No contravariant index appears in this article, and none appears anywhere in the series.** The one metric is the unit metric $\delta_{\mu\nu}=(1,1,1,1)$; a metric that is the identity raises nothing, so a raised index would name the same index twice. Every coefficient is written low, every contraction is written as a sum with the weight $\sum_\mu\varepsilon_\mu$, and no letter carries a raised spacetime index, in a display, in a table or in a definition.

## The Two Bits: N-Regular and Radial

**The names of the two bits.** The strata of the biquaternion algebra use two orthogonal names, the first the norm bit and the second the discriminant bit:

| bit | condition | name | former synonym (article prose only) |
|---|---|---|---|
| norm $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | $N\neq0$ | **N-Regular** | Regular; N-regular; norm-regular |
| norm $N$ | $N=0$ | **N-Null** | Non-Regular; N-degenerate; norm-degenerate |
| discriminant $B^2=Q_x^2+Q_y^2+Q_z^2$ | $B^2\neq0$ | **Radial** | spectrally regular |
| discriminant $B^2$ | $B^2=0$ | **Non-Radial** | spectrally degenerate; circular |

In every stratum name and slug the N-Regular word comes first and the Radial word second: the N-Regular Radial Stratum, the N-Null Radial Stratum, the N-Regular Non-Radial Stratum, the N-Null Non-Radial Stratum. The symbols $N$, $B$, $B^2$ and $\Sigma_{ij}$ are unchanged. **Invertibility is a property of N-Regular biquaternions.** An element is invertible in the plain product when it has a two-sided inverse; for the plain product this holds if and only if the element is N-Regular, and the group of invertibles is the N-Regular set.

## The Special Elements: Potencies and Roots

**The special glyphs are notational.** A root $\tilde{Ζ}$, an idempotent $\tilde Q_{\mathrm{id}}$ or a nilpotent $\tilde Q_{\mathrm{nil}}$ is not a different kind of object from a generic $\tilde Q$: the glyph records what the element is known to be, at the point of use.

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

The idempotent shape excludes the two scalar solutions $0$ and $e_t$. Thus $0$ is class $\mathrm{nil}$ even though $0^2=0$, and it is neither $\mathrm{sid}$ nor $\mathrm{id}$; $e_t$ is class $\mathrm{sun}$ and may be refined to $\mathrm{uni}$, and it is neither $\mathrm{sid}$ nor $\mathrm{id}$. **No scaled-nilpotent tag exists**: scaling preserves nilpotency, since $(\alpha\tilde Q)^2=\alpha^2\tilde Q^2=0$ for every $\alpha\in\mathbb{C}^\times$, so the nil class is already a cone. No property sense exists outside the class tags, and there is no separate roster of idempotents and nilpotents in the element vocabulary.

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

A plain solution of $p^2=p$ has class $\mathrm{sid}$ when $p\notin\{0,e_t\}$ and exact tag $\mathrm{id}$ at $\alpha=1$; the scalar solutions $0$ and $e_t$ are class $\mathrm{nil}$ and $\mathrm{sun}$ respectively and are not potency idempotents. A free idempotent element is written with the generic glyph and the tag, $\tilde Q_{\mathrm{id}}$ in the biquaternion and split-biquaternion layers, $\tilde q_{\mathrm{id}}$ in the quaternion and split-quaternion layers, and $Q_{\mathrm{id}}$ in the complex, split-complex, dual and reduced-biquaternion layers. The diagonal units of the Peirce basis are $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ in the sign pair; a general family writes $\Pi_{n,ab}$.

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

**Non-basis uses leave the glyph.** A $\Pi$ that is not a Peirce-basis unit is not kept: a generic idempotent or nilpotent becomes the tagged $Q$; a pure state becomes $\tilde Q_{\Psi,\mathrm{id}}$ or $\tilde\rho$ where the state convention applies; a measurement member becomes $\tilde Q_{\mathrm{id},j}$; an operator projection on a carrier follows the operator convention and carries no $\Pi$; and the frame-change matrix $C_\Pi$ is a matrix of the Peirce frame, not a basis element, and is renamed separately. No sentence reads one glyph in two roles. The glyph $U$, with $\tilde u$ and $\tilde U$, is fixed by *Norm and Unitary Conventions* for a norm-one element: a non-trivial idempotent and a non-zero nilpotent both have $N=0$, so neither can take the $U$ glyph.

#### The Rescaling Scalar

The coefficient $\alpha$ and the **rescaling scalar** $\alpha^{-1}$ are defined only on the two scaled classes $\mathrm{sid}$ and $\mathrm{sun}$. On those classes $\tilde Q=\alpha\cdot(\text{shape})$ and $\alpha^{-1}\tilde Q$ is the normalized shape; $\alpha=Q_t$ on $\mathrm{sun}$ and $\alpha=2Q_t$ on $\mathrm{sid}$. On $\mathrm{nil}$ and $\mathrm{apo}$ there is no coefficient, no rescaling scalar and no normalized shape. The word *potency* is not the scalar $\alpha^{-1}$; the scalar is the rescaling scalar, and *potency* is only the class tag.

#### The Root

The root keeps its own glyph, $\tilde{Ζ}$, $\tilde\zeta$ or $Ζ$ by layer, and stands outside the potency partition; it carries no potency tag. Its class, when needed, is said in words, by §*The Root Convention*.

### The Root Convention

The roots carry a symbol of their own, beside the idempotent $\tilde Q_{\mathrm{id}}$ and the nilpotent $\tilde Q_{\mathrm{nil}}$, both of §*Element Potencies*: the **root glyph**, in the two cases. The root is outside the potency classes and carries no tag.

A **root of $1$** of the algebra is an element $\tilde{Ζ}$ with $\tilde{Ζ}^2 = 1$. More generally a **root of a central value** $\lambda$ is an element with $\tilde{Ζ}^2 = \lambda e_t$; the roots of the three central values $-1, 0, +1$ are determined in *Square Roots of Minus One, Zero and Plus One in the General Plain Algebra*, and the general problem is *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*.

**The square is read in a named product**, the algebra product unless the statement names another, as for the nilpotents: the class is relative to the product, and the roots of a value are read product by product in *Square Roots of a General Element in the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*.

**The case rule splits the glyph, as it does for the elements, the idempotents and the nilpotents.** The roots of the biquaternion and split-biquaternion layers carry the upper-case tilde, $\tilde{Ζ}$; those of the quaternion and split-quaternion layers carry the lower-case tilde, $\tilde\zeta$; those of the complex, split-complex and dual layers carry the plain capital, $Ζ$; and those of the reduced biquaternion layer carry the same plain capital, $Ζ$, no tilde being written where there is no quaternionic factor.

**The coordinates carry the letter of the root**: in $\mathbb{B}$ the root is $\tilde{Ζ} = Ζ_te_t + Ζ_x\vec e_x + Ζ_y\vec e_y + Ζ_z\vec e_z$ with $Ζ_\mu = \zeta_\mu + i\zeta'_\mu$, its scalar part $Ζ_t$ and its vector part $\vec{Ζ} = \vec\zeta + i\vec\zeta'$; in $\mathbb{H}$ it is $\tilde\zeta = \zeta_te_t + \zeta_x\vec e_x + \zeta_y\vec e_y + \zeta_z\vec e_z$ with real $\zeta_\mu$.

**It is allowed to add subscripts when several roots are used.**

**The subscript of a root is numeric when it counts and a role label when it names.** Where more than one occurs the roots are numbered, $\tilde{Ζ}_1, \tilde{Ζ}_2$, as for the nilpotents and for the idempotent pairs other than the complete sign pair of §*The Idempotent Convention*; where a root plays a named role, it carries the role in upright roman as its subscript. A sign is a subscript where the statement needs one.

The root glyph is therefore **split by the case rule**, and the split is the reason the convention is stated:

| Symbol | Role |
|---|---|
| $Ζ$ | A root of $1$ of the complex, split-complex or dual layer, where no tilde is written |
| $Ζ_\pm$ | A root of $1$ of the reduced biquaternion layer, where no tilde is written |
| $\tilde\zeta$ | A root of $1$ of the quaternion or split-quaternion layer |
| $\tilde{Ζ}$ | A root of $1$ of the biquaternion or split-biquaternion layer |

## The Peirce Convention

### The General Peirce Convention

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

**What is not a Peirce notion.** A root of unity, an eigenvalue, a grading, a weight, a Cartan subalgebra. A root may produce a family, through its Lagrange idempotents; the family is then a Peirce family like any other, and the root adds nothing to the Peirce vocabulary. Nor is a chirality a Peirce notion: the chirality of an operator is the side on which it multiplies (*Operator Family Conventions*, §*The Slot Label, Which Is the Chirality*); the Peirce sign of the third axis, $iR_{\vec e_z}$, is minus the chirality operator of the frame, a coincidence of arrays at that one root and not an identity of notions (*Operator Chirality on the Biquaternion Algebra*, §*What Operator Chirality Is Not*). Neither is an ordered or nested reading of the family: an order on the indices, a sequence of cuts, a cumulative sum of the members. When an article reads the family step by step, it says so there, and the reading is called there what it is.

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

### The Biquaternion Peirce Convention

**Introduction.** The general Peirce convention read in the biquaternion algebra $\mathbb{B}$. It adds nothing to the family and fixes nothing about it; it fixes only the glyphs and the case rule of the layer.

**Scope.** $A=\mathbb{B}$, with unit $e_t$. The upper-case tilde is written in this layer, and a pure element carries the arrow and no tilde. At the sign pair the corners are named by the member labels of the basis unit they carry (§*The Decomposition*). The coordinates are the complex scalars $Q_{++},Q_{+-},Q_{-+},Q_{--}$, with no tilde (§*The General Peirce Convention*, §*Coordinates and spinors*). The four levels of §*The General Peirce Convention* are used, and no others.

**The family.** The complete, orthogonal and idempotent family is the sign pair $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ in $\mathbb{B}$, with ordered member labels $+$ and $-$. The canonical frame of the matrix model is written in the standard pair and its mixed units, $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec e_z)$, $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec e_z)$ and $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y)$, $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y)$; that is a choice of frame, owned by *Matrix Representations Conventions*, §*The Matrix Models*, and it fixes nothing here. The glyph is governed by §*The Idempotent Convention*.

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

**The index pair is also a pair of weights.** The Peirce label is a position and a spectrum at once: on $\mathbb{B}_{\mathrm{id},++}$ the left and right multipliers by the imaginary axis have eigenvalues $(+,+)$; on $\mathbb{B}_{\mathrm{nil},+-}$ they have $(+,-)$; on $\mathbb{B}_{\mathrm{nil},-+}$ they have $(-,+)$; and on $\mathbb{B}_{\mathrm{id},--}$ they have $(-,-)$. The one-sided weights are $\lambda_L=\pm\tfrac12$ and $\lambda_R=\pm\tfrac12$, and the difference is the weight of the conjugation. No second notation is introduced: **the label carries the weight**, read on the corner. The per-unit table and the two readings are [The Peirce Index as a Pair of Weights](the-peirce-index-as-a-pair-of-weights.html).

## The Spin and Spinor Convention

**Three words.** A **spin** is a scalar label of a carrier; an **elementary spinor** is an element of a carrier; a **Dirac spinor** is an element of $\mathbb{B}$ read as a pair of elementary spinors. The three words are fixed here, as names with their glyphs. The theorems that produce the carriers, that fix the weights and the dimension, and that separate the two parts are *From the Spin to the Carriers and the Closures* and *The Three Levels of the Spin-Half Carrier*.

### The Spin Convention

**The definition.** Let $(W,\rho)$ be an irreducible unitary carrier of the rotation algebra generated by $\tilde S_k=\tfrac12 i\vec e_k$. For an invertible element $\vec u$ the operator $\rho(\vec u\cdot\vec S)$ is self-adjoint and its spectrum does not depend on $\vec u$. The **spin** of the carrier is its largest eigenvalue,
$$
s=\max\operatorname{spec}\bigl(\rho(\vec u\cdot\vec S)\bigr)\in\tfrac12\mathbb{Z}_{\ge0},
$$
a scalar label and not a vector. The generator is $\tilde S_k$, the label $s$, the projection $s_z$; a total of several parts carries the role subscript $s_{\mathrm{tot}}$ (*Index and Notation Conventions*, §*The Subscripts*).

**The group.** The rotation algebra is the Lie algebra of the **rotor group** $S^3=\mathrm{Spin}(3)$, the unit quaternions under quaternion multiplication. Its elements are the rotors. A rotor acts on space by the two-sided product $v\mapsto RvR^{-1}$, which is the spatial rotation, and on a carrier by the one-sided product $\tilde\Xi_{\mathrm{sp}}\mapsto R\tilde\Xi_{\mathrm{sp}}$, which is the spin action; the two actions use one rotor and are not the same representation. As groups $S^3=\mathrm{Spin}(3)\cong SU(2)$, and $SU(2)$ is the name of the standard $2\times2$ complex display, which is a choice of display and not a second group.

**Every spin of the biquaternion layer is the label of a carrier of this group**: spin is the rotor action read on a carrier, and the rotor action is the quaternion product. The general case, where the rotor group of $\mathbb{R}^n$ is the larger $\mathrm{Spin}(n)$, is *Spin Geometry* of the Geometry part; the quaternion name and the $SU(2)$ name belong to $n=3$.

**The two carriers of $\mathbb{B}$.** The minimal left ideals are
$$
S_+(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},++}(\vec u),\quad S_-(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},--}(\vec u),\qquad \tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12\bigl(e_t+i\vec u\bigr),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12\bigl(e_t-i\vec u\bigr),
$$
for a unit real vector $\vec u$; each is a complex two-dimensional space on which the left multiplications act irreducibly, and $\vec u\mapsto S_+(\vec u)$ is a bijection from the unit sphere onto the minimal left ideals. Each carries spin $\tfrac12$, Casimir $\tfrac34$ and dimension $2s+1=2$. The idempotents are the sign pair $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ of §*The Idempotent Convention* at the declared axis.

### The Spinor Convention

**Definition (elementary spinor).** An **elementary spinor** is an element of a complex two-dimensional space on which the left multiplications act irreducibly with weights $+\tfrac12$ and $-\tfrac12$, so that a rotation through $\theta$ about $\vec u$ multiplies it by $e^{-i\theta\vec u\cdot\vec S}$. In $\mathbb{B}$ such a space is a minimal left ideal $S_+(\vec u)$ or $S_-(\vec u)$, and the axis $\vec u$ is part of the datum.

**The coordinates.** An element of $S_+(\vec u)$ is $d_0\tilde\Pi_{\mathrm{id},++}(\vec u)+d_1\vec q_{\mathrm{nil}}(\vec u)$ with $d_0,d_1\in\mathbb{C}$ and $\vec q_{\mathrm{nil}}$ the companion nilpotent, so an elementary spinor is a pair $(d_0;d_1)$. A column of two components is that pair written in a chosen carrier and is not a second definition; the tuple of Peirce coordinates is its form at the array level, §*The General Peirce Convention*.

**Definition (Dirac spinor).** A **Dirac spinor** is an element $\tilde\Xi_{\mathrm{sp}}=\tilde\Xi_{\mathrm{sp},L}+\tilde\Xi_{\mathrm{sp},R}$ of $\mathbb{B}$, the two parts being its two components in the decomposition of $\mathbb{B}$ into minimal left ideals,
$$
\mathbb{B}=S_+(\vec u)\oplus S_-(\vec u),\qquad \tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12\bigl(e_t+i\vec u\bigr),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12\bigl(e_t-i\vec u\bigr),
$$
for a declared unit imaginary direction $\vec u$, and each part is an elementary spinor of complex dimension two.

**The two parts are the two eigenspaces of the chirality operator.** The decomposition is a decomposition into the two values of the chirality: the basis operator $-iR_{\vec u}$ is $-1$ on $S_+(\vec u)$ and $+1$ on $S_-(\vec u)$, so $\tilde\Xi_{\mathrm{sp},L}\in S_+(\vec u)$ is the $L$ part and $\tilde\Xi_{\mathrm{sp},R}\in S_-(\vec u)$ the $R$ part, in the letters of §*The Slot Label, Which Is the Chirality* of *Operator Family Conventions*. At $\vec u=\vec e_z$ the basis operator is $\mathsf{V}_{\mathrm{vol}}$. Exchanging the two letters is the substitution $\vec u\mapsto-\vec u$, because $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tilde\Pi_{\mathrm{id},--}(-\vec u)$; the pair is unordered and the definition orders it only to name the parts.

**What the three words do not name.** No Clifford relation, no gamma basis operator, no Pauli array, no volume element and no second rotation triple. The elementary spinor names the axis that selects its carrier, the Dirac spinor names one axis and nothing else, and a change of axis changes the decomposition and nothing beside it.
## Summary

A **root** is an element with $\tilde{Ζ}^2=1$, or $\tilde{Ζ}^2=\lambda e_t$ for a central value $\lambda$, the square read in a named product. An **idempotent** is an element with $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ and $\tilde Q_{\mathrm{id}}\notin\{0,e_t\}$; the two scalar solutions $0$ and $e_t$ satisfy the equation but are nilpotent and unipotent and excluded, and the rank-one Hermitian idempotents of $\mathbb{B}_{\Psi}$ are the **pure states**. A **nilpotent** is an element whose square vanishes. Every element is written with the Q family; the four **class potencies** $\mathrm{apo}$, $\mathrm{nil}$, $\mathrm{sid}$, $\mathrm{sun}$ and the two **exact potencies** $\mathrm{id}$, $\mathrm{uni}$ are optional subscripts on that glyph, in the order sector, potency, sign, index. The coefficient $\alpha$ and the rescaling scalar $\alpha^{-1}$ are defined on the two scaled classes only. The glyph $\Pi$ is the Peirce-basis glyph only. Each glyph is split by the case rule, layer by layer, and the subscript counts when it distinguishes and names when it is a role. The **Peirce convention** fixes four levels — family, components, multiplication rule and array — the left label first, $A_{ab}A_{bc}\subseteq A_{ac}$. A **spin** is a scalar in $\tfrac12\mathbb{Z}_{\ge0}$, the carriers of $\mathbb{B}$ are the minimal left ideals $S_\pm(\vec u)$ of spin $\tfrac12$, and an element of one is an **elementary spinor**.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Ζ$, $\tilde\zeta$, $\tilde{Ζ}$ | A root of $1$ in the tilde-free, quaternion and biquaternion layers |
| $Ζ_\pm$ | A root of $1$ of the reduced biquaternion layer, the two signs |
| $\mathrm{apo}$, $\mathrm{nil}$, $\mathrm{sid}$, $\mathrm{sun}$ | The four class potencies, the tags $\mathrm{apo}$, $\mathrm{nil}$, $\mathrm{sid}$ and $\mathrm{sun}$ of the four-way partition of $\mathbb{B}$ |
| $\mathrm{id}$, $\mathrm{uni}$ | The exact potencies at $\alpha=1$ inside the scaled classes $\mathrm{sid}$ and $\mathrm{sun}$ |
| $\tilde Q_{\mathrm{apo}}$, $\tilde Q_{\mathrm{nil}}$, $\tilde Q_{\mathrm{sid}}$, $\tilde Q_{\mathrm{sun}}$, $\tilde Q_{\mathrm{id}}$, $\tilde Q_{\mathrm{uni}}$ | The tagged generic element; the tag is an optional subscript, written only when the class is relevant |
| $\alpha$; $\alpha^{-1}$ | The coefficient and the rescaling scalar, defined on the scaled classes $\mathrm{sid}$ and $\mathrm{sun}$ only |
| $\tilde Q_{\Psi,\mathrm{id}}$ | A pure state, the Hermitian rank-one idempotent of $\mathbb{B}_{\Psi}$; or $\tilde\rho$ where the state convention applies |
| $Q_{\mathrm{id}}$, $\tilde q_{\mathrm{id}}$, $\tilde Q_{\mathrm{id}}$ | A free idempotent in the tilde-free, quaternion and biquaternion layers, tagged by the optional potency subscript |
| $\Pi_{n,ab}$ | A Peirce-basis corner of a general family labelled $n$, with ordered member labels $a,b$ |
| $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ | The two members of a complete sign pair of idempotents |
| $Q_{\mathrm{nil}}$, $\tilde Q_{\mathrm{nil}}$, $\tilde q_{\mathrm{nil}}$ | A nilpotent of the tilde-free layers with the plain capital, of the biquaternion and split-biquaternion layers with the tilde, and of the quaternion layers in the lower case |
| $\vec{Ζ}$, $\vec q_{\mathrm{nil}}$, $\vec Q_{\mathrm{nil}}$ | A pure root and a pure nilpotent |
| $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ | The complete sign pair of idempotents |
| $A_{ab}=\tilde\Pi_{\mathrm{id},a}\mathbb{B}\tilde\Pi_{\mathrm{id},b}$ | A Peirce component; the left label first |
| $A_{ab}A_{bc}\subseteq A_{ac}$ | The multiplication rule of the components |
| $\tilde S_k=\tfrac12 i\vec e_k$ | The generator of the rotation algebra |
| $\vec S$ | The generator read as one vector, $\vec u\cdot\vec S=u_k\tilde S_k$; pure, so arrowed and without the tilde |
| $s$, $s_z$, $s_{\mathrm{tot}}$ | The spin, its projection and the total of several parts |
| $S_+(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},++}(\vec u)$, $S_-(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},--}(\vec u)$ | The two carriers, minimal left ideals of complex dimension two |
| $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12(e_t+i\vec u)$, $\tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12(e_t-i\vec u)$ | The idempotents of the two carriers, at the declared axis $\vec u$ |
| $\tilde\Xi_{\mathrm{sp}}$, $\tilde\Xi_{\mathrm{sp},L}$, $\tilde\Xi_{\mathrm{sp},R}$ | A Dirac spinor and its two parts, the $L$ part in $S_+$ and the $R$ part in $S_-$ |

## Further Reading

- Benjamin Peirce, "Linear Associative Algebra", *American Journal of Mathematics* **4** (1881) 97–229. The original Peirce decomposition, from which the components and the multiplication rule of §*The General Peirce Convention* take their name.
- Soo-Chang Pei, Ja-Han Chang and Jian-Jiun Ding, "Commutative reduced biquaternions and their Fourier transform for signal and image processing applications", *IEEE Transactions on Signal Processing* **52** (2004) 2012–2022. The reduced biquaternion algebra of the engineering literature, its idempotent decomposition, its ring-valued norm and its transform.
- [From the Spin to the Carriers and the Closures](the-carriers-the-representation-the-spin-and-the-closure.html). The rotation algebra, the criterion, the quadratic element, the definition of spin and the classification of the carriers.
- [The Three Levels of the Spin-Half Carrier](the-three-levels-of-the-spin-half-carrier.html). The two definitions, the weights, the dimension and the multiplicity of the two parts.
- Max-Albert Knus, Alexander Merkurjev, Markus Rost and Jean-Pierre Tignol, *The Book of Involutions*, Colloquium Publications 44 (American Mathematical Society, 1998). Algebras with involution, the first and the second kind, and the classification of their involutions.
