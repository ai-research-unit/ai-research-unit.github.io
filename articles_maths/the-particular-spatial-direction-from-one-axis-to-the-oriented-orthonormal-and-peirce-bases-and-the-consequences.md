# __The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences__

## Introduction

A **particular spatial direction** is not a property of the algebra. It is a datum: one direction, declared once, for one reading. The algebra is isotropic, a rotation carries any spatial unit to any other, and no line in it is marked. What the algebra does do is repay the declaration generously, and this article states the repayment in one chain and follows the chain to its consequences.

The chain has three links and they are not the same size. **The first link is the axis.** One real unit pure element $\vec u_{\mathrm r}$ fixes the two projectors $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, the four Peirce corners, the two minimal left ideals and the $2+2$ split. **The second link is the completion.** The axis does not fix an ordered pair of transverse directions, and the pair is what writes the two nilpotents $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ by name; it costs one orientation bit. **The third link is the coordinate basis.** The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r2},i\vec u_{\mathrm r3}$ are a $\mathbb{C}$-basis of $\mathbb{B}$ and an $\mathbb{R}$-basis of its Hermitian sector at the same time, and they are a way of printing the answer and not a new input.

The distinction between link one and link two is the article's own subject. The projectors cost the axis alone; the nilpotents cost the axis and the orientation bit. A text that says "the particular spatial direction gives the Peirce basis" has merged the two links, and a text that says "the oriented basis gives the decomposition" has merged link three into link one. **The chain is ordered: axis, then completion, then coordinates; and every later object is a consequence of the first.**

The consequences are what the last links buy: at the four Peirce elements the algebra carries a two-dimensional column, a shift of nilpotence index two on it, and a phase freedom with one discrete exchange. §*The Peirce Basis* states them, and §*The Chain, and the Size of Each Link* keeps the bookkeeping of what each link costs.

Nothing here is a field equation, a Lagrangian or a physics statement. The article ends at the algebra. It prints no gamma matrix, because a gamma display is a second display of the same frame and not a link of the chain; *Audit Peirce: Retiring the Peirce Basis, the Ideals, the Spinors, the Gamma Matrices and the 2+2 from the Physics and Internal Articles* is the record of why. The physical reading of the column stated in §*The Consequences* belongs to *The Dirac Field in a Particular Spatial Direction* and is not claimed here.

**The glyphs.** No element of the algebra in this article is written with a letter of its own. The projectors are $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, the nilpotents are $\vec\Pi_{\mathrm{nil},+-}$ and $\vec\Pi_{\mathrm{nil},-+}$, a generic element is $\tilde Q$ with the four complex Peirce coordinates $Q_{\varsigma\varsigma'}$, scalars and carrying no tilde, the two left ideals are $S_\pm$, and a scalar that is not one of the eight reserved glyphs takes $\digamma$ with a role label. The Peirce words are those of *Special Element and Peirce Conventions*, §*The General Peirce Convention*.

## The Axis and Its Consequences

**The datum.** Let $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ be the biquaternion algebra, with $e_t$ the identity, $\vec e_{\imath}$ the three real pure units, $\vec e_{\imath}^{2}=-e_t$, and $i$ the central imaginary. A **particular spatial direction** is a real unit pure element

$$
\vec u_{\mathrm r}\in\mathbb{B},\qquad \vec u_{\mathrm r}^{\natural}=-\vec u_{\mathrm r},\qquad \langle\vec u_{\mathrm r}\rangle_{\natural}=1,\qquad \vec u_{\mathrm r}^{2}=-e_t,
$$

declared once for the reading that follows. The declaration is free, the algebra selects none, and the declared object is a single direction and not a frame. **The axis is the first member of the frame it will be completed into**, so that the frame is the triple $\vec u_{\mathrm r1},\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ with $\vec u_{\mathrm r1}:=\vec u_{\mathrm r}$; the short name $\vec u_{\mathrm r}$ is what the prose uses for the same element, and no other index is ever written without its family.

**The two projectors come from the axis and from nothing else.** Adjoin the central $i$ to the axis: the complex span $\mathbb{C}\{e_t,i\vec u_{\mathrm r}\}$ is a two-dimensional commutative subalgebra isomorphic to $\mathbb{C}\oplus\mathbb{C}$, and its two primitive idempotents are

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t+ i\vec u_{\mathrm r}\bigr),\qquad
\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0,\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t .
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t- i\vec u_{\mathrm r}\bigr),\qquad
\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0,\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t .
$$

The proof is the eigenvalue statement $i\vec u_{\mathrm r}\tilde\Pi_{\mathrm{id},++}=+\tilde\Pi_{\mathrm{id},++},\quad i\vec u_{\mathrm r}\tilde\Pi_{\mathrm{id},--}=-\tilde\Pi_{\mathrm{id},--}$, which is one line: $(i\vec u_{\mathrm r})^{2}=e_t$, so $\tfrac12(e_t\pm i\vec u_{\mathrm r})$ is the spectral projector of the involution $i\vec u_{\mathrm r}$ onto its $\pm1$ eigenspace. **A single axis supplies an involution and an involution supplies two projectors.** That is the whole of link one.

**What the two projectors already carry.** From $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ and from no further choice — with $\varsigma,\varsigma'\in\{+,-\}$ the signs of the two members, the left one written first:

$$
\mathbb{B}_{\varsigma\varsigma'}=\tilde\Pi_{\mathrm{id},\varsigma}\mathbb{B}\tilde\Pi_{\mathrm{id},\varsigma'},\qquad
\mathbb{B}=\mathbb{B}_{++}\oplus\mathbb{B}_{+-}\oplus\mathbb{B}_{-+}\oplus\mathbb{B}_{--},\qquad
S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},
,\qquad 
\mathbb{B}_{\varsigma\varsigma'}=\tilde\Pi_{\mathrm{id},\varsigma}\mathbb{B}\tilde\Pi_{\mathrm{id},\varsigma'},\qquad
\mathbb{B}=\mathbb{B}_{++}\oplus\mathbb{B}_{+-}\oplus\mathbb{B}_{-+}\oplus\mathbb{B}_{--},\qquad
S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--},
$$

the four **Peirce corners**, the **Peirce decomposition**, the two **minimal left ideals** $S_\pm$, and the split $\mathbb{B}=S_+\oplus S_-$ that the broader corpus calls the **$2+2$**. Each corner has real dimension $2$; each ideal has real dimension $4$; the two diagonal corners span the axis plane $\mathbb{C}\{e_t,i\vec u_{\mathrm r}\}$, and the two mixed corners are the two real planes transverse to the axis. Every one of these is a consequence of $\vec u_{\mathrm r}$ alone.

**The index of a corner is the sign of its two members, which is the numeral of the general convention read in the pair.** §*The General Peirce Convention* indexes a family of $n$ idempotents by $1,\dots,n$, so its component is $A_{ij}=\Pi_{\mathrm{id},i}A\Pi_{\mathrm{id},j}$ and its coordinates are $Q_{ij}$. Here $n=2$ and the two members already carry names, $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$; **the index is the name**, $1$ being $+$ and $2$ being $-$, so the same component is written $\mathbb{B}_{\varsigma\varsigma'}$ and the same coordinate $Q_{\varsigma\varsigma'}$. Nothing is lost and no table is needed: $\mathbb{B}_{+-}$ says in one glyph what the general convention says with two numerals and a dictionary of positions, and it reads itself — the projector $+$ on the left and the projector $-$ on the right. **A sign names a member; two signs name a corner.** The numeral survives only where a family is counted and carries no signs, which is the general convention and not this pair.

**What the axis does not carry.** The axis does not distinguish $\vec u_{\mathrm r2}$ from any rotation of it in the transverse plane, and it does not distinguish the two mixed corners from one another up to that rotation. The objects of link two — a named element $\vec\Pi_{\mathrm{nil},+-}$ or $\vec\Pi_{\mathrm{nil},-+}$ in each mixed corner, and the two-dimensional column they span — are therefore **not** functions of the axis. They are functions of the axis together with one ordered completion.

## The Completion and the Orientation Bit

**The completion.** Let $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ be an ordered orthonormal pair transverse to the axis with a right-handed volume element,

$$
(\vec u_{\mathrm r2},\vec u_{\mathrm r2})=(\vec u_{\mathrm r3},\vec u_{\mathrm r3})=1,\qquad
(\vec u_{\mathrm r1},\vec u_{\mathrm r2})=(\vec u_{\mathrm r1},\vec u_{\mathrm r3})=(\vec u_{\mathrm r2},\vec u_{\mathrm r3})=0,\qquad
\vec u_{\mathrm r2}\vec u_{\mathrm r3}=\vec u_{\mathrm r1},\qquad \vec u_{\mathrm r1}\times\vec u_{\mathrm r2}=\vec u_{\mathrm r3}.
$$

The last two relations are the oriented product and the right-handedness of the triple $\vec u_{\mathrm r1},\vec u_{\mathrm r2},\vec u_{\mathrm r3}$; **The broader corpus numbers differently** — the axis there is $\vec u_{\mathrm r}$ and its two transverses are $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ — so a symbol carried from one to the other passes through $\vec u_{\mathrm r1}^{\mathrm{phys}}=\vec u_{\mathrm r2}$ and $\vec u_{\mathrm r2}^{\mathrm{phys}}=\vec u_{\mathrm r3}$, and no other translation is admitted. reversing it, $\vec u_{\mathrm r3}\vec u_{\mathrm r2}=-\vec u_{\mathrm r1}$, is the same vector with the opposite orientation. **The completion is one bit on top of the axis**: the axis fixes the transverse plane and the pair fixes a direction in it, and the two completions of one axis differ exactly in the sign of the volume element, $\vec u_{\mathrm r}\vec u_{\mathrm r2}\vec u_{\mathrm r3}=-e_t$ for the right-handed order and $+e_t$ for the reversed one.

**The two nilpotents carry the sign pair, and the sign is the symmetry.** The completion gives **one** nilpotent,

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12\bigl(\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}\bigr),
$$

and the second is its star, which the star delivers and nobody declares:

$$
\vec\Pi_{\mathrm{nil},+-}^{*}=\tfrac12\bigl(-\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}\bigr)=:\vec\Pi_{\mathrm{nil},-+}.
$$

**The subscript is $+$ or $-$ and not a numeral, because the pair is a pair and not a list.** The four units of the Peirce basis are ordered as

$$
\tilde\Pi_{\mathrm{id},++},\qquad \vec\Pi_{\mathrm{nil},+-},\qquad \vec\Pi_{\mathrm{nil},-+},\qquad \tilde\Pi_{\mathrm{id},--},
$$

and the sign records the place in that order. The idempotents $+,-$ and the nilpotents $+,-$ are the two ends of **one symmetric quadruple**, and a numeral would break the symmetry by numbering one end and naming the other. Two symmetries read the quadruple in its own signs and in no numeral. **The star** fixes the two idempotents, $\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{*}=\tilde\Pi_{\mathrm{id},--}$, and exchanges the two nilpotents, $\vec\Pi_{\mathrm{nil},+-}^{*}=\vec\Pi_{\mathrm{nil},-+}$ — which is why one nilpotent is declared and the other follows. **The reversal of the product**, the anti-automorphism $x\mapsto x^{\mathrm{rev}}$ with $(\tilde Q\tilde P)^{\mathrm{rev}}=\tilde P^{\mathrm{rev}}\tilde Q^{\mathrm{rev}}$ and $(\vec u_{\mathrm r\imath})^{\mathrm{rev}}=-\vec u_{\mathrm r\imath}$, reads the quadruple backwards: it exchanges the two idempotents, $\tilde\Pi_{\mathrm{id},++}^{\mathrm{rev}}=\tilde\Pi_{\mathrm{id},--}$, and sends each nilpotent to minus itself, $\vec\Pi_{\mathrm{nil},+-}^{\mathrm{rev}}=-\vec\Pi_{\mathrm{nil},+-},\quad \vec\Pi_{\mathrm{nil},-+}^{\mathrm{rev}}=-\vec\Pi_{\mathrm{nil},-+}$, the minus being the frame freedom $t_it_j^{-1}=-1$ of the Peirce basis. The reversed quadruple is therefore the same quadruple with its two ends exchanged, and the ends are $+$ and $-$; a numeral has no such reading. **A numeral is the glyph of a count, and this pair is not counted**; an arbitrary set of nilpotents is counted and keeps the numerals $1,2$, while the standard pair carries the signs of the quadruple it belongs to.

**What the star costs, and what it does not.** The pair **share their imaginary part and carry opposite real parts**, and that is why the second is not $\tfrac12(\vec u_{\mathrm r2}-i\vec u_{\mathrm r3})$: the mirror in the real part is the star, the mirror in the imaginary part is a different pair and not this one. Since the two are exchanged by the star, the datum is one element and one corner; the second corner, the second nilpotent and the Hermitian normalization all follow.

**Nilpotence is one line.** With $\vec u_{\mathrm r2}\vec u_{\mathrm r3}=\vec u_{\mathrm r1}$ and $\vec u_{\mathrm r3}\vec u_{\mathrm r2}=-\vec u_{\mathrm r1}$,

$$
\vec\Pi_{\mathrm{nil},+-}^{2}=\tfrac14\bigl(\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}\bigr)^{2}
=\tfrac14\bigl(\vec u_{\mathrm r2}^{2}-\vec u_{\mathrm r3}^{2}+i(\vec u_{\mathrm r2}\vec u_{\mathrm r3}+\vec u_{\mathrm r3}\vec u_{\mathrm r2})\bigr)
=\tfrac14\bigl(-e_t+e_t+i(\vec u_{\mathrm r1}-\vec u_{\mathrm r1})\bigr)=0,
$$

and the same for $\vec\Pi_{\mathrm{nil},-+}$. The two products are the projectors of link one,

$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}.
$$

**These are the identities of the corpus, and nothing is added.** The pair written here is the pair of *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*The Basis at an Axis*, where the star, the nilpotence and the two products are proved from $\vec u_{\mathrm r2}\vec u_{\mathrm r3}=\vec u_{\mathrm r1}$; the only things this article supplies are the signs of the pair and its place in the chain. Reversing the orientation, $\vec u_{\mathrm r2}\mapsto-\vec u_{\mathrm r2}$, sends the projectors to themselves and exchanges the two nilpotents; that is the content of the bit.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. The completion fixes the orientation bit and the two transverse members; the oriented orthonormal basis is then a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector, and the Peirce basis is the same frame written in its four idempotent-induced units. Both are readings of the algebra at one declared direction, and nothing in this section is a law. **This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

### The Oriented Orthonormal Basis

**The four units.** With the completion the four elements

$$
e_t,\qquad i\vec u_{\mathrm r1},\qquad i\vec u_{\mathrm r2},\qquad i\vec u_{\mathrm r3}
$$

are simultaneously a $\mathbb{C}$-basis of $\mathbb{B}$ and an $\mathbb{R}$-basis of the Hermitian sector $\mathbb{B}_\Psi$, and each of them is Hermitian, $(i\vec u_k)^{*}=i\vec u_k$, which the real pure units $\vec e_{\imath}$ are not. This is the **oriented orthonormal basis**: orthonormal because the four are mutually orthogonal under the quaternionic norm, oriented because the order of $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ fixes the volume element, and Hermitian because each basis element is its own star. It is set out, with the proof that any oriented orthonormal basis does the same work and that the coordinates must be complex, in *The Dirac Equation in an Oriented Orthonormal Basis*; the present article takes it as given.

**What the basis is for, and what it is not.** The basis is the way to *write* the algebra: a $\mathbb{C}$-linear map from $\mathbb{B}$ to $\mathbb{C}^{4}$ that carries the product to a matrix product, the star to a conjugate transpose, and the norm to a determinant. It is a **coordinate choice on objects link one has already fixed**. Every projector, corner, ideal and split above is defined before a coordinate is chosen, and the coordinates compute them; the reverse reading, that the basis is the datum and the decomposition its consequence, inverts the chain.

**The two readings of the same four units.** As a $\mathbb{C}$-basis the four units give a complex column to every element; as an $\mathbb{R}$-basis of $\mathbb{B}_\Psi$ they give a real four-vector to every Hermitian element. The two readings are not two bases: they are the same four elements read over two coefficient fields, and the passage between them is the passage between the element and its Hermitian part. The **coefficient basis** $e_t,\vec e_x,\vec e_y,\vec e_z$ is the other choice, and it is not Hermitian: the price of real coefficients is a non-Hermitian basis, and the price of a Hermitian basis is complex coefficients.

**The three spaces read in the frame.** The four units are one involution and three anticommuting partners, and the commutant of the involution is what cuts the algebra. The two multipliers $L_{i\vec u_{\mathrm r1}}$ and $R_{i\vec u_{\mathrm r1}}$ are commuting involutions, and the plane, the two ideals and the four corners are their joint eigenspaces:

$$
\mathbb{C}\tilde\Pi_{\mathrm{id},++}=\ker\bigl(L_{i\vec u_{\mathrm r1}}-1\bigr)\cap\ker\bigl(R_{i\vec u_{\mathrm r1}}-1\bigr),\qquad
S_\pm=\ker\bigl(R_{i\vec u_{\mathrm r1}}\mp1\bigr),\qquad
\mathbb{B}_{\varsigma\varsigma'}=\ker\bigl(L_{i\vec u_{\mathrm r1}}-\varsigma\bigr)\cap\ker\bigl(R_{i\vec u_{\mathrm r1}}-\varsigma'\bigr),\qquad \varsigma,\varsigma'=\pm1 .
$$

**The two signs in the kernels are two weights.** The equations above are spectral and not merely set-theoretic: $\varsigma$ is the eigenvalue of the left multiplier and $\varsigma'$ that of the right one, so the same axis that gives the four lines gives their four weights, $\lambda_L=\tfrac{\varsigma}{2}$ and $\lambda_R=\tfrac{\varsigma'}{2}$. The conjugation, which is left times the inverse right, reads their difference,

$$
\lambda_{\mathrm{Ad}}=\lambda_L-\lambda_R=\frac{\varsigma-\varsigma'}{2},
$$

so the diagonal corners carry the weight $0$ and the mixed ones $\pm1$. This is the sense in which one declared axis and one oriented basis serve both spins: the axis $\vec u_{\mathrm r1}$ is the same datum for the half-integral one-sided readings and for the integral two-sided one, and $L-R$ is the operator that converts one into the other. The per-unit table and the two readings are [The Peirce Index as a Pair of Weights](the-peirce-index-as-a-pair-of-weights.html).

That reading, the base-change matrix between the two orders and the reason the corpus writes physics in the frame are §*The Closure Built from the Frame* of *The Spin-Half Biquaternion Space*; nothing below depends on it.

**The frame is returned.** The oriented basis and the ordered Peirce basis determine each other. From the four Peirce elements,

$$
\vec u_{\mathrm r}=-i\bigl(\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}\bigr),\qquad
\vec u_{\mathrm r2}=\vec\Pi_{\mathrm{nil},+-}-\vec\Pi_{\mathrm{nil},-+},\qquad
\vec u_{\mathrm r3}=-i\bigl(\vec\Pi_{\mathrm{nil},+-}+\vec\Pi_{\mathrm{nil},-+}\bigr),
$$

so an **ordered** Peirce basis of the Hermitian family is the same datum as an oriented orthonormal frame, and without the order only the axis is recovered. This is the precise sense in which link two and link three carry the same information: both cost the orientation bit, and neither costs more.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.** **The four elements are a basis.** The four elements of §*The Completion and the Orientation Bit* — $\tilde\Pi_{\mathrm{id},++}$, $\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}$, $\tilde\Pi_{\mathrm{id},--}$ — are $\mathbb{C}$-linearly independent: they are four elements in a space of complex dimension four. They are therefore a basis of $\mathbb{B}$, and they are a **Peirce basis** in the sense of *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, whose §*The Basis at an Axis* is this construction. The basis is a choice of one nonzero element in each of the four lines of §*The General Peirce Convention*, normalized so that the two products are the two projectors; at an axis the normalized choice is the four written here, and the freedom that remains is a phase. **This is the chain read at the level of multiplication: the four units print the algebra, and the printing is the decomposition.**

**The table is already in the corpus, and it is not repeated.** The multiplication table of the four elements is the matrix-unit table of *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*The Basis at an Axis*, and every entry of it is an entry of that table: the two projectors are idempotent and annihilate each other, the two nilpotents are square-zero, their two products are the two projectors, and each mixed unit is absorbed on one side by the projector of its corner. Read on the components it is the corner rule of *Special Element and Peirce Conventions*, §*The General Peirce Convention*, $\mathbb{B}_{\varsigma\varsigma'}\mathbb{B}_{\varrho\varrho'}=\delta_{\varsigma'\varrho}\mathbb{B}_{\varsigma\varrho'}$, which is why the corners reach one another from one side only and never from both. **What the chain adds is not the table but the cost of its entries: the diagonal ones are bought by the axis and the off-diagonal ones by the orientation bit.**

#### The Coordinates

**Every element, in four coordinates.** The **Peirce coordinates** of a generic element are the coefficients of the four units, and they carry the case of the coefficient field and no tilde, so that a biquaternion reads

$$
\tilde Q=Q_{++}\tilde\Pi_{\mathrm{id},++}+Q_{+-}\vec\Pi_{\mathrm{nil},+-}+Q_{-+}\vec\Pi_{\mathrm{nil},-+}+Q_{--}\tilde\Pi_{\mathrm{id},--},
$$

one coefficient in each corner; the coefficient multiplies the unit of its corner, and the projection onto that corner, $\tilde\Pi_{\mathrm{id},\varsigma}\tilde Q\tilde\Pi_{\mathrm{id},\varsigma'}$, is the product. **The four coordinates $Q_{\varsigma\varsigma'}$ are complex scalars, and they carry no tilde**: the tilde marks the quaternionic factor of the element $\tilde Q$, not its coefficient, by *Algebra and Element Conventions*, §*The Elements and their Coefficients*, where $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ has complex $Q_\mu$ and no tilde. There are four of them because the complex dimension of $\mathbb{B}$ is four; their eight real parts are the real dimension. The diagonal part $Q_{++}\tilde\Pi_{\mathrm{id},++}+Q_{--}\tilde\Pi_{\mathrm{id},--}$ is the axis plane $\mathbb{C}\{e_t,i\vec u_{\mathrm r}\}$, of complex dimension $2$; the off-diagonal part $Q_{+-}\vec\Pi_{\mathrm{nil},+-}+Q_{-+}\vec\Pi_{\mathrm{nil},-+}$ is the transverse summand, also of complex dimension $2$. **The coordinates of an element are the coefficients of the corners, not the coefficients of a frame.**

**The three levels, as a nesting of coordinate subspaces.** The plane is the first coordinate axis, the ideal is two of them, the algebra is all four:

$$
\mathbb{C}\tilde\Pi_{\mathrm{id},++}\ \subset\ S_+=\mathbb{C}\bigl\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\bigr\}\ \subset\ \mathbb{B}=\mathbb{C}\bigl\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--}\bigr\},
$$

of complex dimensions $1,2,4$ — the spinor plane, the spinor space, the bispinor space of *The Three Levels of the Spin-Half Carrier*. The nesting is the three closures of *The Spin-Half Biquaternion Space* read in the Peirce coordinates: to pass from the algebra to $S_+$ drop the coordinates $Q_{+-}$ and $Q_{--}$, and to pass from $S_+$ to the plane drop $Q_{-+}$.

**The $2+2$ is this list of four lines cut in two.** $S_+=\mathbb{C}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\}$ and $S_-=\mathbb{C}\{\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}\}$ are the two pairs of columns of the decomposition, and $\mathbb{B}=S_+\oplus S_-$ is the cut. The other cut of the same four corners is diagonal against transverse, $\mathbb{C}\{\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}\}\oplus\mathbb{C}\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}$, which is the invariant one of §*The Chain, and the Size of Each Link*. **A basis carries both readings, and the coordinates are what show they are two groupings of one thing.**

#### The Consequences

**Four entries, and the sum that reads them.** The two nilpotents and the two projectors satisfy

$$
\vec\Pi_{\mathrm{nil},+-}^{2}=0,\qquad
\vec\Pi_{\mathrm{nil},-+}^{2}=0,\qquad
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},
$$

the four entries of the table of *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*The Basis at an Axis*, cited and not reprinted. Two of them add to

$$
\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}+\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,
$$

and the anticommutator is that sum: it is a consequence of the two products on the mixed corners and not a fifth entry beside them. With $\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},+-}^{*}$, $\vec\Pi_{\mathrm{nil},+-}+\vec\Pi_{\mathrm{nil},-+}=i\vec u_{\mathrm r3}$ and $\vec\Pi_{\mathrm{nil},+-}-\vec\Pi_{\mathrm{nil},-+}=\vec u_{\mathrm r2}$, so the four entries and the sum are four statements and their consequence on two elements.

**The sign of the pair is a labelling, and the corpus carries two of them.** The standard pair of *Matrix Representations Conventions*, §*The Peirce Frame*, is $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x+\vec e_y),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x-\vec e_y)$ and declares $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},--}$; in the same frame the pair here is $\tfrac12(\pm\vec e_x+i\vec e_y)$ and its product is $\tilde\Pi_{\mathrm{id},++}$. The two are related by $\vec\Pi_{\mathrm{nil},+-}^{\mathrm{std}}=-i\vec\Pi_{\mathrm{nil},-+}$ and $\vec\Pi_{\mathrm{nil},-+}^{\mathrm{std}}=+i\vec\Pi_{\mathrm{nil},+-}$, so **the same two elements are labelled oppositely** and every product is the same product with the two values exchanged. A reader who meets the reverse of the four entries in a physics file is meeting the other labelling and not an error of sign; a file that quotes both names the one it uses, and a result is never carried from one to the other without the exchange.

**The column.** The projector $\tilde\Pi_{\mathrm{id},++}$ and the nilpotent $\vec\Pi_{\mathrm{nil},-+}$ are one diagonal and one off-diagonal unit of the system, so they span

$$
\mathbb{C}\bigl\{\tilde\Pi_{\mathrm{id},++},\,\vec\Pi_{\mathrm{nil},-+}\bigr\}=S_+,
$$

the minimal left ideal of §*The Axis and Its Consequences*, of complex dimension $2$. It is invariant under left multiplication by $\vec\Pi_{\mathrm{nil},+-}$, by $\vec\Pi_{\mathrm{nil},-+}$ and by the two projectors, and it is the smallest left-invariant space that contains a projector and a nilpotent of the pair; **in the coordinates of §*The Coordinates* it is the column at the left index $+$, and the ideal and the column are one space under two names.**

**The action, element by element.**

$$
\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},++}=0,\qquad
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}=\vec\Pi_{\mathrm{nil},-+},\qquad
\vec\Pi_{\mathrm{nil},-+}^{2}=0 .
$$

The first is $\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$; the second and the fourth are the identities above; the third holds because $\vec\Pi_{\mathrm{nil},-+}$ lies in the corner $\mathbb{B}_{-+}$ — the projector $-$ on the left, the projector $+$ on the right — and $\tilde\Pi_{\mathrm{id},++}$ is a right identity on that corner. In the ordered pair $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$ the two left multipliers are the two off-diagonal units of that pair: $L_{\vec\Pi_{\mathrm{nil},-+}}$ carries the first element onto the second and kills the second, $L_{\vec\Pi_{\mathrm{nil},+-}}$ carries the second back onto the first and kills the first, and **the shift has exactly two steps**. The two products are the two projectors on the column, $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}$ onto $\mathbb{C}\vec\Pi_{\mathrm{nil},-+}$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}$ onto $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$, which is $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ read on the column: the column splits as $\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},-+}$, and the two summands are the two values.

**The chain stops at two, and this is the nilpotence index.** $\vec\Pi_{\mathrm{nil},+-}^{2}=\vec\Pi_{\mathrm{nil},-+}^{2}=0$ is not a normalization accident. A nilpotent of the algebra is square-zero by the corner rule — it maps a corner into the next and there is no third corner on the same row — so on the column no third step exists: $\vec\Pi_{\mathrm{nil},-+}^{2}\tilde\Pi_{\mathrm{id},++}=0$ and $\vec\Pi_{\mathrm{nil},+-}^{2}\vec\Pi_{\mathrm{nil},-+}=0$. A three-step shift would need a nilpotent of index $3$, hence off-diagonal units of size $3$, hence a Peirce decomposition with three idempotents; the algebra has $\dim_{\mathbb{C}}\mathbb{B}=4$ and its Hermitian families are pairs, so **inside $\mathbb{B}$ the shift is exactly two steps and no relabelling extends it.**

**The phase, and the bit.** Another completion of the same axis, at the angle $\theta_{\mathrm{frm}}$, is

$$
\vec u_{\mathrm r2}'=\cos\theta_{\mathrm{frm}}\,\vec u_{\mathrm r2}+\sin\theta_{\mathrm{frm}}\,\vec u_{\mathrm r3},\qquad
\vec u_{\mathrm r3}'=-\sin\theta_{\mathrm{frm}}\,\vec u_{\mathrm r2}+\cos\theta_{\mathrm{frm}}\,\vec u_{\mathrm r3},
$$

and it sends the two nilpotents to

$$
\vec\Pi_{\mathrm{nil},+-}'=\digamma_{\mathrm{frm}}\,\vec\Pi_{\mathrm{nil},+-},\qquad
\vec\Pi_{\mathrm{nil},-+}'=\digamma_{\mathrm{frm}}^{-1}\,\vec\Pi_{\mathrm{nil},-+},\qquad
\lvert\digamma_{\mathrm{frm}}\rvert=1,\qquad \digamma_{\mathrm{frm}}=e^{-i\theta_{\mathrm{frm}}},
$$

which is the Peirce frame group $\vec\Pi_{\mathrm{nil},+-}\mapsto t_1t_2^{-1}\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}\mapsto t_2t_1^{-1}\vec\Pi_{\mathrm{nil},-+}$ of *Special Element and Peirce Conventions*, §*The General Peirce Convention*, restricted to the Hermitian normalization $\lvert t_1\rvert=\lvert t_2\rvert=1$, where it is a torus of phases and $t_1t_2^{-1}=\digamma_{\mathrm{frm}}$. The products, the projectors and the column are unchanged, and only the two off-diagonal units turn. The orientation bit exchanges the two nilpotents, hence exchanges the two summands of the column. **So the column is a function of the axis and the completion, its splitting into two summands is a function of the bit, and the naming of the two nilpotents is defined up to the phase of the frame group.**

**The physical reading is not claimed here.** On the column the shift has one non-zero step away from the projector and none back beyond it, and what that step means is not an algebraic question. The reading is stated, with the field equation that decides it, in *The Dirac Field in a Particular Spatial Direction*, §*The Peirce Basis*; the present article proves the column and stops.

## The Chain, and the Size of Each Link

**The theorem.** *The projectors, the corners, the ideals and the $2+2$ are functions of the axis alone. The two named nilpotents, the column and the two-step shift on it are functions of the axis together with the ordered completion. The four coordinates are functions of the axis together with the completion, and a different completion gives different coordinates for the same element.*

| object | datum needed | invariant under the other choices |
|---|---|---|
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, the corners, $S_\pm$, the $2+2$ | the axis $\vec u_{\mathrm r}$ | yes: no completion enters |
| $\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}$, the column and its shift | the axis and the ordered pair | no: the two units turn by a phase and the bit exchanges them |
| $e_t,i\vec u_{\mathrm r1},i\vec u_{\mathrm r2},i\vec u_{\mathrm r3}$ | the axis and the ordered pair | no: the coordinates move with the pair |

**Every product is invariant, and only the two units turn.** Since each product of two of them is one of the other two, the multiplication table of §*The Basis at an Axis* is invariant under the phase and the two projectors are invariant; only the two named nilpotents turn. **A statement that depends on the choice of completion is a statement about a representative, and it is a statement about the algebra only after the phase cancels.**

**The orientation bit is the reflection.** The completion has two signs, and the reflection $\vec u_{\mathrm r3}\mapsto-\vec u_{\mathrm r3}$ is not a rotation: it sends $\vec\Pi_{\mathrm{nil},+-}\mapsto-\vec\Pi_{\mathrm{nil},-+}$ and $\vec\Pi_{\mathrm{nil},-+}\mapsto-\vec\Pi_{\mathrm{nil},+-}$, hence exchanges the two products. It is the exchange of the two mixed corners and it is exactly the discrete freedom the axis leaves. The phase is continuous and the sign is discrete, and together they are the frame group of the pair.

**What the axis fixes element by element is the diagonal summand, and the $2+2$ is a reading.** The adjoint action of the rotor $\tilde u_{\mathrm r}=\cos\theta+\sin\theta\,\vec u_{\mathrm r}$ fixes the complex axis plane $\mathbb{C}\{e_t,i\vec u_{\mathrm r}\}$ element by element — the diagonal summand $\mathbb{B}_{++}\oplus\mathbb{B}_{--}$, of real dimension $4$ — and rotates the complementary transverse summand $\mathbb{B}_{+-}\oplus\mathbb{B}_{-+}$, also of real dimension $4$, with no fixed vector at any angle that is not a multiple of $\pi$. Verified on the rotor: of the eight real directions $e_t,ie_t,\vec u_{\mathrm r},i\vec u_{\mathrm r},\vec u_{\mathrm r2},i\vec u_{\mathrm r2},\vec u_{\mathrm r3},i\vec u_{\mathrm r3}$, the first four are fixed at every $\theta$ and the last four move, each with a displacement of $\lvert\sin\theta\rvert$ in the display. What the axis fixes is therefore the four-corner Peirce decomposition, and the $2+2$ is one grouping of the four corners into two pairs by value; **another grouping of the same corners is diagonal against transverse, and a page that treats the $2+2$ as the invariant structure has read off a grouping and not a theorem.**

## What the Article Does Not Do

**No gamma matrices.** A gamma set is five basis operators of $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ fixed by a frame; it is a second display of the same four coordinates and it is retired in the broader corpus. This article prints none, and the chain needs none: every object of the chain is an element of $\mathbb{B}$ or a product of elements.

**No physics.** There is no field equation and no Lagrangian here, and the column of §*The Consequences* is not a state space: it is the minimal left ideal $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ read in the Peirce coordinates, and the reading of its two summands is left to *The Dirac Field in a Particular Spatial Direction*. The mass term, the dispersion relation and the reading of a field as an element of $\mathbb{B}$ belong to that article, which cites this one for the algebra.

**No claim that the direction is selected.** The algebra selects no axis. The declaration is made by the problem that is being read, and the article's whole content is what the declaration buys once it is made.

## Summary

A particular spatial direction is one declared real unit pure element $\vec u_{\mathrm r}$. From it alone come the two projectors $\tfrac12(e_t\pm i\vec u_{\mathrm r})$, the four Peirce corners, the two minimal left ideals and the $2+2$ split. From it and one ordered transverse pair come one nilpotent $\tfrac12(\vec u_{\mathrm r2}+i\vec u_{\mathrm r3})$ and its star $\tfrac12(-\vec u_{\mathrm r2}+i\vec u_{\mathrm r3})$, the Peirce basis with its multiplication table cited and not reprinted, the four Peirce coordinates, and the column $S_+=\mathbb{C}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\}$ on which the two nilpotents are the two off-diagonal units. The chain is ordered — axis, completion, coordinates — and each link costs a strictly larger datum than the one before. On the column the shift stops after two steps because the nilpotence index in $M_2(\mathbb{C})$ is two, the transverse rotation is a torus of phases that leaves every projector and every product invariant, and the orientation bit exchanges the two summands of the column. The invariant decomposition attached to the axis is the four-corner one, and the $2+2$ is its grouping by value.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec u_{\mathrm r}=\vec u_{\mathrm r1}$ | The declared real unit pure element: the particular spatial direction, the first member of the frame triple |
| $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ | The ordered orthonormal completion of the triple, $\vec u_{\mathrm r2}\vec u_{\mathrm r3}=\vec u_{\mathrm r1}$, with $\vec u_{\mathrm r1}\times\vec u_{\mathrm r2}=\vec u_{\mathrm r3}$ |
| $\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--},\quad \tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ | The two projectors of the axis, $\tfrac12(e_t\pm i\vec u_{\mathrm r1})$, numbered 1 for $+$ and 2 for $-$ |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | One nilpotent of the transverse pair, $\tfrac12(\vec u_{\mathrm r2}+i\vec u_{\mathrm r3})$, and its star $\tfrac12(-\vec u_{\mathrm r2}+i\vec u_{\mathrm r3})$; numerals count, signs belong to the idempotents |
| $\mathbb{B}_{\varsigma\varsigma'}$; $\mathbb{B}_{++},\mathbb{B}_{+-},\mathbb{B}_{-+},\mathbb{B}_{--}$ | The Peirce corner $\tilde\Pi_{\mathrm{id},\varsigma}\mathbb{B}\tilde\Pi_{\mathrm{id},\varsigma'}$, the index being the sign of the member |
| $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | The minimal left ideal of each value |
| $\tilde Q$; $Q_{\varsigma\varsigma'}$ | A generic element and its four Peirce coordinates, complex scalars with no tilde, one per corner |
| $\theta_{\mathrm{frm}}$; $\digamma_{\mathrm{frm}}$ | The angle of the transverse completion and the phase it turns the two nilpotents by |
| $L_{\vec\Pi_{\mathrm{nil},+-}}$, $L_{\vec\Pi_{\mathrm{nil},-+}}$ | Left multiplication by a nilpotent, the off-diagonal unit on the column |
| $\langle\cdot\rangle_{\natural}$ | The quaternionic norm |

## Further Reading

- [The Spin-Half Biquaternion Space](the-spin-half-biquaternion-space.html), for the plane, the two ideals, and §*The Closure Built from the Frame*, which reads the same three spaces in the four units.
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the basis, the frame group and the basis at an axis.
- [The Peirce Decomposition of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the four corners and their dimensions.
- [The Polarized Module of the Biquaternion Algebra](the-polarized-module-of-the-biquaternion-algebra.html), for the two minimal left ideals and the coordinates.
- [The Three Levels of the Spin-Half Carrier](the-three-levels-of-the-spin-half-carrier.html), for the plane, the spinor space and the bispinor space.
- [The Companion Nilpotents of the Biquaternion Algebra](the-companion-nilpotents-of-the-biquaternion-algebra.html), for the two nilpotents and their products without an axis.
- [Special Element and Peirce Conventions](special-element-and-peirce-conventions.html), for the potency tags, the Peirce basis and the frame group used here.
- [Reserved Letters Conventions](reserved-letters-conventions.html), for the element families and the fallback glyph $\digamma$.
