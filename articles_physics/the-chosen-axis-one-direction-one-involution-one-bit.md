# __The Chosen Axis: One Direction, One Involution, One Bit__

----> <a href="../articles_physics_simplified/the-chosen-axis-one-direction-one-involution-one-bit_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The datum.** The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$ marks no spatial line. A reading may nevertheless begin with one real unit pure element $\vec u_{\mathrm r}\in\mathbb{B}$,
$$
\vec u_{\mathrm r}^{2}=-e_t,\qquad \vec u_{\mathrm r}^{\natural}=-\vec u_{\mathrm r},\qquad \langle\vec u_{\mathrm r}\rangle_{\natural}=1,
$$
chosen once for the reading that follows. The choice is the reader's. **A chosen axis is chosen by the reader, for one reading, and by nothing in the algebra; the laws above it name none.** The dictionary writes the same element $\vec u$; this article writes $\vec u_{\mathrm r}$, the letter of the mathematics anchor, and the two are one object.

**What this article is.** The general theory of one declared datum: the chain from the axis to the Peirce basis, its three links and the price of each, the decomposition it changes, and the counts. It states the chain once; the articles that follow carry the individual algebra types and the physics. It is the opening article of the subcategory *Biquaternion Universe Reduced Quantum Physics*; its algebraic counterpart is [The Reduced Informational Theory on Biquaternions](../articles_maths/the-reduced-informational-theory-on-biquaternions-a-declared-axis-and-its-diagonal-layer.html).

**What this article does not do.** It does not re-derive the algebraic chain, which is [The Particular Spatial Direction: From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences](../articles_maths/the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html); it prices it. It states no Lagrangian, no action and no field equation, and it does not carry the conditional section that the physics articles on particular laws carry.

## 1. The Chain in Three Links and Three Prices

**One datum, three links, three prices.** Each link buys something the one before it did not, and each costs a strictly larger datum.

| link | the datum bought | the price | what is bought |
|---|---|---|---|
| 1. the axis | $i\vec u_{\mathrm r}$, an involution of square $+e_t$ | one point of $\mathbb{RP}^2$ | the two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$, the four Peirce corners, the two minimal left ideals, the $2+2$ |
| 2. the completion | the ordered pair $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ | one orientation bit | the two nilpotents $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$, the Peirce basis by name |
| 3. the coordinates | the ordered and right-handed triple | printing only | a $\mathbb{C}$-basis of $\mathbb{B}$ and an $\mathbb{R}$-basis of $\mathbb{B}_{\Psi}$ at once |

**Link one: the axis buys the involution and the two projectors.** Since $(i\vec u_{\mathrm r})^{2}=+e_t$, the element $i\vec u_{\mathrm r}$ is a Hermitian involution and $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec u_{\mathrm r})$, $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec u_{\mathrm r})$ are the spectral projectors onto its $\pm1$ eigenspaces. The pair is complete ($\tilde\Pi_++\tilde\Pi_-=e_t$), orthogonal ($\tilde\Pi_+\tilde\Pi_-=0$), non-central in $\mathbb{B}$, and the four Peirce corners $\tilde\Pi_{\mathrm{id},\varsigma}\mathbb{B}\tilde\Pi_{\mathrm{id},\varsigma'}$, the two minimal left ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm\pm}$ and the split $\mathbb{B}=S_+\oplus S_-$ — the $2+2$ — all follow from the axis alone. A single axis supplies an involution and an involution supplies two projectors.

**Link two: the completion buys the two nilpotents.** The axis fixes the transverse plane and not a direction in it. An ordered pair $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ in the transverse plane, with the oriented product $\vec u_{\mathrm r2}\vec u_{\mathrm r3}=\vec u_{\mathrm r1}$ (the anchor's convention), writes the nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\vec u_{\mathrm r2}+i\vec u_{\mathrm r3})$ and $\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},+-}^{*}$ by name. The second nilpotent is the star of the first, so the completion adds one object and one sign; the sign is the orientation bit (article A7). **The completion costs one discrete datum**, not a continuous one.

**Link three: the coordinates buy the printing.** The four Hermitian units $e_t,i\vec u_{\mathrm r1},i\vec u_{\mathrm r2},i\vec u_{\mathrm r3}$ are simultaneously a $\mathbb{C}$-basis of $\mathbb{B}$ and an $\mathbb{R}$-basis of $\mathbb{B}_{\Psi}$; they are a way of printing the answer and add no input. The coordinates must be complex; the ordered triple fixes the volume element.

**Why the links are ordered.** Every object of link $k$ is a consequence of links $1,\dots,k$ and of no later datum. The reverse is false: the nilpotents do not follow from the axis, and the coordinates add no object to the Peirce basis. The chain is therefore not a list of equivalent choices; it is a strictly increasing price.

## 2. What the Axis Changes: From $1+3$ to $2+2$

**Two canonical decompositions, and no third.** Without an axis the algebra carries two decompositions that no choice is needed to name:

- the **sector cut** $\mathbb{B}=\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$ into the Hermitian and anti-Hermitian eigenspaces, four real dimensions against four;
- the **scalar–vector grading** $e_t$ plus the three vector directions — the $1+3$ of the four-vector, time and space.

Both are invariant under everything the algebra does. Neither is a $2+2$.

**Why the $2+2$ needs a tool.** The split into the two minimal left ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ and $S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ needs a non-trivial idempotent, and the only idempotents of $\mathbb{B}$ that exist without a choice are $0$ and $e_t$. **The chosen axis supplies the missing tool.** Since $(i\vec u_{\mathrm r})^{2}=+e_t$, the axis produces the projectors, the four corners (two real dimensions each), the two ideals and the split $\mathbb{B}=S_+\oplus S_-$ that the corpus calls the $2+2$. The diagonal corners span the axis plane $\mathbb{C}\{e_t,i\vec u_{\mathrm r}\}$; the two mixed corners, two complex dimensions (four real), are the complexification of the transverse two real directions.

**What that $2+2$ is as an algebra.** The diagonal corners give a copy of the reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\oplus\mathbb{C}$ (article A2); the two columns are duo-complex carriers (article A3); the two nilpotents, with their products, are the Morita glue (article A4). The declared context of the dictionary is the diagonal part of this structure and one consequence of it, not its whole. **The axis therefore does more than supply a basis for printing the answer: it changes the decomposition of the algebra from $1+3$ to $2+2$.**

## 3. The Counts

**The axis.** The axis is a point of $\mathbb{RP}^2$: the direction is fixed under $\vec u_{\mathrm r}\mapsto-\vec u_{\mathrm r}$, and that sign is a phase of the pair and not the orientation bit. The fan of axis-generated contexts is two-real-dimensional and is a proper subfamily of the semisimple maximal commutative subalgebras, which is four-real-dimensional; the extra two parameters are the non-Hermitian parts of the idempotent.

**The copy.** Every axis-generated context is one $*$-unitary conjugacy class: $\tilde U\mathbb{A}_{\vec u}\tilde U^{*}=\mathbb{A}_{R\vec u}$. The copy is chosen by the axis.

**The completion.** Two completions of one axis, and they differ in the sign of the volume element, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}\vec u_{\mathrm r3}=-e_t$ for the right-handed order and $+e_t$ for the reversed one. The completion's datum is one bit, and the axis does not fix it.

## 4. What This Article Does Not Claim

It does not claim that the algebra chooses an axis, that an axis is preferred, or that the choice is derived from anything in $\mathbb{B}$. It does not claim that the axis is a frame: it is one direction, the first member of the triple. It does not claim that the chain is new: it is the anchor's, priced. It does not claim that the $2+2$ is intrinsic — the invariant decomposition attached to the axis is the four-corner one, and the $2+2$ is its grouping by value. It carries no banner: it states no Lagrangian and no equation of motion.

## Summary

- A chosen axis is one real unit pure element $\vec u_{\mathrm r}$ with $\vec u_{\mathrm r}^{2}=-e_t$, chosen by the reader for one reading, by nothing in the algebra.
- One axis buys the involution $i\vec u_{\mathrm r}$, the two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$, the four Peirce corners, the two minimal left ideals and the $2+2$.
- One ordered transverse pair buys the two nilpotents and costs one orientation bit.
- One ordered right-handed triple buys the coordinate basis and adds no input.
- The axis changes the decomposition of the algebra from the canonical $1+3$ to the $2+2$; the declared context is the diagonal part of that $2+2$, not its whole.
- The axis family is $\mathbb{RP}^2$, a proper two-real-dimensional subfamily of a four-real-dimensional semisimple family; the copy is one $*$-unitary conjugacy class.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\vec u_{\mathrm r}$ | the chosen real unit pure element, $\vec u_{\mathrm r}^{2}=-e_t$; the dictionary's $\vec u$ |
| $\vec u_{\mathrm r1},\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ | the oriented orthonormal triple; $\vec u_{\mathrm r1}:=\vec u_{\mathrm r}$ |
| $i\vec u_{\mathrm r}$ | the Hermitian involution, $(i\vec u_{\mathrm r})^{2}=+e_t$ |
| $\tilde\Pi_{\mathrm{id},\pm}$ | the two projectors $\tfrac12(e_t\pm i\vec u_{\mathrm r})$ |
| $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm\pm}$ | the two minimal left ideals; the $2+2$ is $\mathbb{B}=S_+\oplus S_-$ |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | the two nilpotents $\tfrac12(\vec u_{\mathrm r2}+i\vec u_{\mathrm r3})$, $\tfrac12(-\vec u_{\mathrm r2}+i\vec u_{\mathrm r3})$ |
| $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\oplus\mathbb{C}$ | the reduced biquaternion algebra, the type of the diagonal corners |
| $\mathbb{RP}^2$ | the count of axes: $\vec u_{\mathrm r}\sim-\vec u_{\mathrm r}$ |

## Further Reading

- [The Particular Spatial Direction: From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences](../articles_maths/the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html), the mathematics anchor whose chain this article prices.
- [The Dirac Field in a Particular Spatial Direction: The Oriented Orthonormal Basis and the Peirce Basis](the-dirac-field-in-a-particular-spatial-direction.html), the chain as a physics article.
- [The Particular Null Direction: One Declared Axis, Its Idempotent and the Light Ray It Names](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html), the same datum read in the material sector.
- [The Switch and the Corners: How Multiplication by $i$ Meets a Peirce Basis](the-switch-and-the-corners-multiplication-by-i-and-the-peirce-basis.html), for the sector split read on the corners.
- [The Declared Context Is the Reduced Biquaternion Algebra](the-declared-context-is-the-reduced-biquaternion-algebra.html), the type of the diagonal corners.
- [One Axis, Two Sectors: The Measurement Axis and the Null Ray](one-axis-two-sectors-the-measurement-axis-and-the-null-ray.html), the same datum read in the two sectors.
- [The Duo-Complex Carrier: A Spinor Space and Its Algebra](the-duo-complex-carrier-a-spinor-space-and-its-algebra.html), the type of the two columns.
- [The Glue of the Two Carriers: The Morita Context of a Chosen Axis](the-glue-of-the-two-carriers-the-morita-context-of-a-chosen-axis.html), the algebra of the whole $2+2$.
- [The Reduced Informational Theory on Biquaternions: A Declared Axis and Its Diagonal Layer](../articles_maths/the-reduced-informational-theory-on-biquaternions-a-declared-axis-and-its-diagonal-layer.html), the self-contained algebraic counterpart of this subcategory.
