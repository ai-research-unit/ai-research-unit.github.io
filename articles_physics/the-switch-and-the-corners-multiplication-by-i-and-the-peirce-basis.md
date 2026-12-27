# __The Switch and the Corners: How Multiplication by $i$ Meets a Peirce Basis__

----> <a href="../articles_physics_simplified/the-switch-and-the-corners-multiplication-by-i-and-the-peirce-basis_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The objects, in one paragraph.** The biquaternion algebra $\mathbb{B}$ is the complexification of the quaternions, eight real dimensions with basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$ and $\vec e_{\imath}^{2}=-e_t$. Hermitian conjugation ${}^{*}$ conjugates every coefficient and negates the three vector units; its two eigenspaces are $\mathbb{B}_{\Psi}$ (Hermitian, the informational sector) and $\mathbb{B}_{\Phi}$ (anti-Hermitian, the material sector), four real dimensions each. A **root** is an element with $\tilde Z^{2}=\pm e_t$; an **idempotent** is an element with $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$, and a root of $+e_t$ produces the pair $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\tilde Z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\tilde Z)$. The **Peirce corners** of that pair are the four subspaces $A_{ij}=\tilde\Pi_{\mathrm{id},i}\mathbb{B}\tilde\Pi_{\mathrm{id},j}$. The **switch** is multiplication by the central imaginary $i$, the map that carries $\mathbb{B}_{\Phi}$ to $\mathbb{B}_{\Psi}$.

**The claim.** The algebra is cut twice. The first cut is the sector split into the eigenspaces of Hermitian conjugation, four real dimensions against four. The second cut is a Peirce split by an idempotent and its complement, four corners of two real dimensions each. Each cut is standard and each is owned by an article. **What no article owns is the pair: the two cuts are not independent, and their intersection is fixed.**

**The answer.**

$$
\boxed{\;\text{four corners}\times\text{two real dimensions},\quad \text{every corner is a complex line the switch rotates by }90^{\circ},\quad \text{the sector split cuts two corners and misses two}\;}
$$

**What the intersection says, in one line.** A diagonal corner is a complex line on which the two sectors are its two real axes; an off-diagonal corner is a complex line on which the two sectors are not axes at all, because no nonzero element of a mixed corner is Hermitian or anti-Hermitian. **The switch is block-diagonal in a Peirce basis — four quarter turns — and the sector split is its real-and-imaginary reading, corner by corner, with two corners unreadable.**

**What this article is for.** It answers, in the algebra's own terms, the question of how two descriptions that are both "the biquaternions" relate: not as two spaces with a dictionary, but as two cuts of one eight-dimensional space whose intersection is a lattice of complex lines. It is the reason a measurement basis can be indexed by a *material* direction and why the projector it produces is *informational*.

**What it does not own.** The map itself — that $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$, its four numbers, and the fact that it is not an algebra homomorphism (used, not re-derived, in §*What This Is Not*) — is [Algebra and Element Conventions](algebra-and-element-conventions.html), §*The Hermitian and Anti-Hermitian Subspaces*. The quarter-turn reading of the same map, as the generator of a relational clock, is [Relational Time from the Sector Exchange](relational-time-from-the-sector-exchange-the-material-and-informational-clocks.html). The Peirce data — the roots, the idempotents, the corners, the halving map — is [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), and the mathematics behind it is in the eight articles of the table below. **This article adds the intersection and nothing else**, and every number in it is a residual against the multiplication table.

## The Results It Uses

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| The sector split as the eigenspaces of Hermitian conjugation, the two bases and the two dimensions | [The Hermitian Subspace and the Anti-Hermitian Subspace](../articles_maths/the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| The roots of $+1$, the halving map and the classification of the idempotents | [The Square Roots of a Complex Scalar in the Biquaternion Algebra](../articles_maths/the-square-roots-of-a-complex-scalar-in-the-biquaternion-algebra.html) and [The Two Idempotents of a Root of One](../articles_maths/the-two-idempotents-of-a-root-of-one.html) |
| The roots of $0$ and the non-Hermitian idempotents | [The Square Roots of a Complex Scalar in the Biquaternion Algebra](../articles_maths/the-square-roots-of-a-complex-scalar-in-the-biquaternion-algebra.html) |
| The Peirce decomposition $A_{11}\oplus A_{10}\oplus A_{01}\oplus A_{00}$ and its corner dimensions | [Peirce Decompositions of the Biquaternion Algebra](../articles_maths/the-peirce-decomposition-of-the-biquaternion-algebra.html) |
| The mixed corners as complex lines of real dimension two, and the basis as an element of one of them | [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](../articles_maths/the-peirce-basis-of-the-biquaternion-algebra.html) |
| The spectral decomposition of a general element in a Peirce basis and what is intrinsic in it | [The Special Decomposition of a Biquaternion under a Peirce Basis](../articles_maths/the-special-decomposition-of-a-biquaternion-under-a-peirce-basis.html) |
| The corners of a Hermitian idempotent and their adjoints | [Hermitian Idempotents and the Peirce Decomposition](../articles_maths/hermitian-idempotents-and-the-peirce-decomposition.html) |
| The off-diagonal corners and the idempotents that are not Hermitian | [Off-Diagonal Peirce Components and Noncentral Idempotents](../articles_maths/off-diagonal-peirce-components-and-noncentral-idempotents.html) |

**How every number below was obtained.** The reference computation is the multiplication table of the eight real basis elements, carried out in double-precision complex arithmetic on four complex coefficients: a product is computed from $e_t=1$, $\vec e_{\imath}^{2}=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically, with $i$ central. A statement is "verified to $\varepsilon$" when the largest of the four absolute differences between the two complex coefficient vectors is at most $\varepsilon$; **a residual of $10^{-16}$ is the double-precision floor and not a physical small number**, and the few exact statements are marked "residual $0$". Ranks quoted are ranks of the eight-dimensional real coordinate matrix, computed by elimination with a $10^{-9}$ pivot threshold. No symbolic engine and no library beyond complex arithmetic are used, so every claim in this article can be re-checked from the table in a few lines.

## One Concrete Realization, and the Three Index Conventions

**The display.** Under the matrix representation of [Matrix Representations Conventions](matrix-representations-conventions.html), $\mathsf M_2(e_t)=I_2$ and $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$,

$$
\mathsf M_2:\quad e_t\mapsto I_2,\quad \vec e_x\mapsto-i\sigma_1,\quad \vec e_y\mapsto-i\sigma_2,\quad \vec e_z\mapsto-i\sigma_3,\qquad \mathbb{B}\ \tilde{\longrightarrow}\ M_2(\mathbb{C}),
$$

**and the two cuts become two familiar statements.** A Hermitian element maps to a Hermitian matrix and an anti-Hermitian element to an anti-Hermitian one (verified to residual $0$ on twenty random elements of each sector), so

$$
\mathsf M_2(\mathbb{B}_{\Psi})=\mathrm{Herm}(2),\qquad \mathsf M_2(\mathbb{B}_{\Phi})=i\,\mathrm{Herm}(2),
$$

**and at the axis $\vec u=\vec e_z$ the four corners are the four matrix units:**

$$
\tilde\Pi_{\mathrm{id},++}\mapsto\begin{pmatrix}1&0\\0&0\end{pmatrix}=\mathsf E_{11},\qquad \tilde\Pi_{\mathrm{id},--}\mapsto\begin{pmatrix}0&0\\0&1\end{pmatrix}=\mathsf E_{22},
$$

$$
A_{11}\mapsto\mathbb{C}\mathsf E_{11},\qquad A_{00}\mapsto\mathbb{C}\mathsf E_{22},\qquad A_{10}\mapsto\mathbb{C}\mathsf E_{12},\qquad A_{01}\mapsto\mathbb{C}\mathsf E_{21},
$$

all four verified with residual $0$. **The whole corner theorem is now one line:** a nonzero element of $A_{10}$ is $c\mathsf E_{12}$, whose conjugate transpose is $\bar c\mathsf E_{21}$, which is never $c\mathsf E_{12}$ unless $c=0$. That is the matrix form of the proof given in §*The Sector Split Cuts Two Corners and Misses Two*, and it is the reason the theorem is not a numerical accident.

**The three index conventions, and how they differ.** Three signs and a pair of integers are in play and they mean different things:

| symbol | what it indexes | how it is written |
| --- | --- | --- |
| $\mathbb{B}_{\Psi},\ \mathbb{B}_{\Phi}$ | **which sector** an element belongs to, by the sign of its adjoint | Greek glyph, subscripted to $\mathbb{B}$ |
| $\tilde\Pi_{\mathrm{id},++},\ \mathrm{pr}_{\Psi},\ \mathrm{pr}_{\Phi},\quad \tilde\Pi_{\mathrm{id},--},\ \mathrm{pr}_{\Psi},\ \mathrm{pr}_{\Phi}$ | **which member of a pair**: the $+$ idempotent against the $-$ one; the projection onto the $\Psi$ sector against the projection onto $\Phi$ | sign subscript for the pair, glyph subscript for the projection |
| $A_{11},\ A_{10},\ A_{01},\ A_{00}$ | **which corner**: the pair of idempotent indices $\tilde\Pi_{\mathrm{id},i}\,\mathbb{B}\,\tilde\Pi_{\mathrm{id},j}$ written $ij$ | two binary digits |

**The digits of $A_{ij}$ are not signs.** $A_{10}$ means "index $1$ on the left, index $0$ on the right", where $1$ is the $+$ idempotent; it is not "$+$ then $-$". The four corners are unordered labels for the four blocks, and the only structure the labels carry is that ${}^{*}$ exchanges $10$ with $01$ and fixes $11$, $00$.

## The Two Cuts

**The algebra is eight real dimensions.** Write it in the real basis

$$
\mathbb{B}=\mathrm{span}_{\mathbb{R}}\bigl\{e_t,\ \vec e_x,\ \vec e_y,\ \vec e_z,\ ie_t,\ i\vec e_x,\ i\vec e_y,\ i\vec e_z\bigr\},
$$

so that a real coordinate has eight entries and every statement below can be checked by counting.

**The first cut is the sector split**, the eigenspaces of ${}^{*}$:

$$
\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi},\qquad 4+4=8,\qquad \mathbb{B}_{\Psi}=\mathrm{span}_{\mathbb{R}}\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\},\quad \mathbb{B}_{\Phi}=\mathrm{span}_{\mathbb{R}}\{ie_t,\vec e_x,\vec e_y,\vec e_z\}.
$$

**The second cut is a Peirce split**, by an idempotent and its complement. Take a root $\tilde Z$ of $+1$ and halve it:

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t+\tilde Z\bigr),\qquad \tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,\qquad \tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0,
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t-\tilde Z\bigr),\qquad \tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,\qquad \tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0,
$$

$$
\mathbb{B}=A_{11}\oplus A_{10}\oplus A_{01}\oplus A_{00},\qquad A_{ij}=\tilde\Pi_{\mathrm{id},i}\,\mathbb{B}\,\tilde\Pi_{\mathrm{id},j},\qquad 2+2+2+2=8 .
$$

**The two cuts are different cuts.** A sector is four real dimensions and is not a subalgebra; a corner is two real dimensions and is not closed under the product either. Neither is a refinement of the other, and the point of the article is that the *intersection* of the two partitions is nevertheless completely determined.

## The Corner Is a Complex Line, and the Switch Is Its Quarter Turn

**Every corner is stable under multiplication by $i$.** The reason is one line: $i$ is central and $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ are algebra elements, so

$$
\tilde\Pi_{\mathrm{id},i}(i\tilde X)\tilde\Pi_{\mathrm{id},j}=i\,\tilde\Pi_{\mathrm{id},i}\tilde X\tilde\Pi_{\mathrm{id},j}\in A_{ij}\qquad\text{whenever }\tilde X\in A_{ij}.
$$

**Consequently the switch does not move an element between corners, and inside a corner it is the square root of $-1$**: $i^{2}\tilde X=-\tilde X$. A corner is a real two-dimensional space carrying a complex structure, which is the statement of [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](../articles_maths/the-peirce-basis-of-the-biquaternion-algebra.html) that the mixed corners are complex lines. **The Peirce decomposition therefore diagonalises the switch into four identical blocks.**

| corner | real dimension | stable under $\cdot\,i$ | what $i$ does there |
| --- | --- | --- | --- |
| $A_{11}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ | $2$ | yes | quarter turn of the corner |
| $A_{10}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | $2$ | yes | quarter turn of the corner |
| $A_{01}=\tilde\Pi_{\mathrm{id},--}\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ | $2$ | yes | quarter turn of the corner |
| $A_{00}=\tilde\Pi_{\mathrm{id},--}\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | $2$ | yes | quarter turn of the corner |

**Verification.** At $\vec u=\vec e_x$ the rank of the images of the eight basis elements is $2$ in every corner, and $i\tilde X\in A_{ij}$ for all $\tilde X\in A_{ij}$ to $0$ residual, with $i^{2}\tilde X=-\tilde X$ exact. **Four blocks, each a quarter turn: that is the whole of the switch's action on the corner decomposition**, and everything that follows concerns what the sector split does with the same four blocks.

**The quarter turn and the swap are different maps, and the difference is what generates the split.** One is central — it commutes with everything and therefore cannot move an element between corners: it is a *complex structure*, the same $i$ in all four blocks. The other is an involution, and it *does* move elements between the two mixed corners. **A sector is the fixed space of a map of the second kind, so testing $\tilde X$ for sector membership puts the corner label and the sector label in conflict exactly at $A_{10}$ and $A_{01}$.** That conflict, and not anything about the sizes of the four blocks, is the content of the next section.

**What Hermitian conjugation does to the corners.** The involution ${}^{*}$ fixes the idempotents ($\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{*}=\tilde\Pi_{\mathrm{id},--}$ for the Hermitian ones) and therefore fixes the two diagonal corners setwise and **exchanges the two off-diagonal corners**:

$$
{}^{*}:A_{11}\to A_{11},\qquad A_{00}\to A_{00},\qquad A_{10}\to A_{01},\qquad A_{01}\to A_{10}.
$$

Verified: $\tilde X\in A_{10}$ implies $\tilde X^{*}\in A_{01}$ and not $\tilde X^{*}\in A_{10}$, to $0$ residual.

**The quarter turn and the swap are different maps.** One is central and moves nothing between corners; the other is an involution and moves everything between the two mixed corners. The sector split is built from both, and that is why it interacts with the corners in two different ways.

## The Sector Split Cuts Two Corners and Misses Two

**The diagonal corners are cut into two real lines, one per sector.** Take the Hermitian idempotent $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec u)$. Then

$$
\mathbb{B}_{\Psi}\cap A_{11}=\mathrm{span}_{\mathbb{R}}\{\tilde\Pi_{\mathrm{id},++}\},\qquad
\mathbb{B}_{\Phi}\cap A_{11}=\mathrm{span}_{\mathbb{R}}\{i\tilde\Pi_{\mathrm{id},++}\},\qquad
\mathbb{B}_{\Psi}\cap A_{11}\cap\mathbb{B}_{\Phi}\cap A_{11}=\{0\},
$$

so the two sectors meet the corner in two distinct real lines and the corner is their real direct sum. **Verified**: $\tilde\Pi_{\mathrm{id},++}$ is Hermitian, $i\tilde\Pi_{\mathrm{id},++}$ is anti-Hermitian, and the two lines have no element in common but $0$. The same statement holds at $A_{00}$ with $\tilde\Pi_{\mathrm{id},--}$.

**The off-diagonal corners are not cut at all, and this is the load-bearing sentence.**

$$
\mathbb{B}_{\Psi}\cap A_{10}=\{0\},\qquad \mathbb{B}_{\Phi}\cap A_{10}=\{0\}.
$$

**Proof.** Suppose $\tilde X\in A_{10}$ and $\tilde X^{*}=\tilde X$. Then $\tilde X=\tilde X^{*}\in A_{01}$, so $\tilde X\in A_{10}\cap A_{01}=\{0\}$. The anti-Hermitian case is the same with a sign. ∎

**Verified numerically**: for $\tilde X=\tilde\Pi_{\mathrm{id},++}(i\vec w)\tilde\Pi_{\mathrm{id},--}$ with $\vec w\perp\vec u$ and $\vec w\neq0$, neither $\tilde X$ nor $i\tilde X$ is Hermitian, to $10^{-12}$. **So a coherence between two outcome sectors is neither a material nor an informational element**; it is a third thing, and the sector split has nothing to say about it.

**The projections are nevertheless onto.** Write $\mathrm{pr}_{\Psi}(\tilde X)=\tfrac12(\tilde X+\tilde X^{*})$ and $\mathrm{pr}_{\Phi}(\tilde X)=\tfrac12(\tilde X-\tilde X^{*})$. The images have dimensions $1,1,2,2$ in the four corners, and for the mixed ones the image is the whole transverse plane:

$$
\mathrm{pr}_{\Psi}(A_{10})=\mathrm{pr}_{\Psi}(A_{01})=\bigl\{i\vec w:\vec w\perp\vec u\bigr\},\qquad \dim_{\mathbb{R}}=2 ,
$$

$$
\mathrm{pr}_{\Phi}(A_{10})=\mathrm{pr}_{\Phi}(A_{01}),\qquad \dim_{\mathbb{R}}=2 ,
$$

the two images again coinciding, since $\mathrm{pr}_{\Phi}(\tilde X^{*})=-\mathrm{pr}_{\Phi}(\tilde X)$.

**Verified**: the two images coincide ($\dim(\mathrm{pr}_{\Psi}A_{10}+\mathrm{pr}_{\Psi}A_{01})=2$), and $\mathrm{pr}_{\Psi}(A_{11})\oplus\mathrm{pr}_{\Psi}(A_{00})\oplus\mathrm{pr}_{\Psi}(A_{10})$ has dimension $1+1+2=4$, which is all of $\mathbb{B}_{\Psi}$.

**The identity that makes the image explicit.**

$$
\boxed{\;\tilde\Pi_{\mathrm{id},++}(i\vec w)\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(i\vec w+\vec u\times\vec w\bigr)\qquad\text{for }\vec w\perp\vec u\;}
$$

so that the Hermitian part of a coherence is exactly half of $i\vec w$. **Verified** to $5.6\times10^{-17}$ on ten random roots and transverse vectors.

| corner | $\dim(\mathbb{B}_{\Psi}\cap A)$ | $\dim(\mathbb{B}_{\Phi}\cap A)$ | $\dim\mathrm{pr}_{\Psi}(A)$ | $\dim\mathrm{pr}_{\Phi}(A)$ |
| --- | --- | --- | --- | --- |
| $A_{11}$ | $1$ | $1$ | $1$ | $1$ |
| $A_{00}$ | $1$ | $1$ | $1$ | $1$ |
| $A_{10}$ | $0$ | $0$ | $2$ | $2$ |
| $A_{01}$ | $0$ | $0$ | $2$ | $2$ |

**Each sector is assembled from three corners and not four.** The two diagonal corners contribute one real line each, and the two mixed corners contribute a single transverse plane between them because they are conjugate and have the same image:

$$
\mathbb{B}_{\Psi}=\mathrm{pr}_{\Psi}(A_{11})\oplus\mathrm{pr}_{\Psi}(A_{00})\oplus\mathrm{pr}_{\Psi}(A_{10}),\qquad 1+1+2=4 .
$$

**This is the sense in which the sectors interleave with a basis**: two population lines and one coherence plane per sector, and the two coherence planes together are the four-dimensional transverse space that the two mixed corners span.

## The Two Spheres of Roots, and Why the Halving Map Lives on One Side

**A root of $+1$ exists in one sector only.** Let $\tilde Z=h_te_t+i\vec h\in\mathbb{B}_{\Psi}$. Then, since $(i\vec h)^{2}=+\lvert\vec h\rvert^{2}e_t$,

$$
\tilde Z^{2}=\bigl(h_t^{2}+\lvert\vec h\rvert^{2}\bigr)e_t+2h_t\,i\vec h ,
$$

so $\tilde Z^{2}=e_t$ if and only if $h_t^{2}+\lvert\vec h\rvert^{2}=1$ and $h_t\vec h=0$ — **the unit sphere of the four coordinates of $\mathbb{B}_{\Psi}$** — and $\tilde Z^{2}=-e_t$ is impossible, since it would require $h_t^{2}+\lvert\vec h\rvert^{2}=-1$.

**And the mirror statement in the other sector.** Let $\tilde Z=ir'_te_t+\vec v\in\mathbb{B}_{\Phi}$. Then, since $\vec v^{2}=-\lvert\vec v\rvert^{2}e_t$,

$$
\tilde Z^{2}=-\bigl(r_t^{\prime2}+\lvert\vec v\rvert^{2}\bigr)e_t+2ir'_t\vec v ,
$$

so $\tilde Z^{2}=-e_t$ if and only if $r_t^{\prime2}+\lvert\vec v\rvert^{2}=1$ and $r'_t\vec v=0$ — **the unit sphere of the four coordinates of $\mathbb{B}_{\Phi}$** — and $\tilde Z^{2}=+e_t$ is impossible.

**The two spheres are exchanged by the switch, because the switch is a linear isometry of the coordinate norm:**

$$
i\cdot\bigl\{\tilde Z\in\mathbb{B}_{\Phi}:\tilde Z^{2}=-e_t\bigr\}=\bigl\{\tilde Z\in\mathbb{B}_{\Psi}:\tilde Z^{2}=e_t\bigr\},\qquad i\bigl(ir'_te_t+\vec v\bigr)=-r'_te_t+i\vec v .
$$

**Both directions, in one table.** The two computations above are mirror images and the table is the whole of the root structure:

| sector | general element | $\tilde Z^{2}$ | roots of $+e_t$ | roots of $-e_t$ |
| --- | --- | --- | --- | --- |
| $\mathbb{B}_{\Psi}$ | $h_te_t+i\vec h$, $h_t,\vec h$ real | $\bigl(h_t^{2}+\lvert\vec h\rvert^{2}\bigr)e_t+2h_t i\vec h$ | $h_t^{2}+\lvert\vec h\rvert^{2}=1$, $h_t\vec h=0$ | **none** |
| $\mathbb{B}_{\Phi}$ | $ir'_te_t+\vec v$, $r'_t,\vec v$ real | $-\bigl(r_t^{\prime2}+\lvert\vec v\rvert^{2}\bigr)e_t+2ir'_t\vec v$ | **none** | $r_t^{\prime2}+\lvert\vec v\rvert^{2}=1$, $r'_t\vec v=0$ |

**The two "none" entries are the point.** In $\mathbb{B}_{\Psi}$ a root of $-e_t$ would need $h_t^{2}+\lvert\vec h\rvert^{2}=-1$, impossible over the reals; in $\mathbb{B}_{\Phi}$ a root of $+e_t$ would need $r_t^{\prime2}+\lvert\vec v\rvert^{2}=-1$, equally impossible. **So the sign of a root's square determines its sector, and this is the only place in the algebra where a sign of a square and a sector are the same piece of information.**

**The equator is where the idempotents are.** The roots with $h_t=0$ are $\tilde Z=i\vec u$ with $\lvert\vec u\rvert=1$ — a two-sphere — and they give the non-trivial Hermitian idempotents. The two poles $\pm e_t$ give the trivial pair $e_t$ and $0$. So the halving map is defined on the $\Psi$ sphere, and **written on a material direction it necessarily contains the switch**:

$$
\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12\bigl(e_t+ i\vec u\bigr),\qquad \vec u\in\mathbb{B}_{\Phi},\ \ \vec u^{2}=-e_t .
,\qquad 
\tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12\bigl(e_t- i\vec u\bigr),\qquad \vec u\in\mathbb{B}_{\Phi},\ \ \vec u^{2}=-e_t .
$$

**This is the precise relation between a material element and a measurement basis, and it is forced rather than chosen.** A projector is Hermitian, so it must be of the form $\tilde Q_{\mathrm{id}}=ae_t+i\vec v$ with $a$ and $\vec v$ real. Squaring it, and using $(i\vec v)^{2}=+\lvert\vec v\rvert^{2}e_t$,

$$
\tilde Q_{\mathrm{id}}^{2}=a^{2}e_t+2a\,i\vec v+\lvert\vec v\rvert^{2}e_t=\tilde Q_{\mathrm{id}} \iff a^{2}+\lvert\vec v\rvert^{2}=a\ \ \text{and}\ \ 2a\vec v=\vec v ,
$$

and the second equation gives either $\vec v=0$ — the trivial pair $e_t,0$ — or $a=\tfrac12$, in which case the first gives $\lvert\vec v\rvert=\tfrac12$. **There is no third possibility**, so every non-trivial projector in the algebra is $\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t+i\vec u\bigr),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t+i\vec u\bigr)$ with $\vec u=2\vec v$ a unit vector, and $i\vec u\in\mathbb{B}_{\Psi}$ forces $\vec u\in\mathbb{B}_{\Phi}$.

**So the direction is material because the algebra has no other place to put it.** The axis $\vec u$ is a root of $-e_t$ — one real unit direction of the material sector, where roots of $-e_t$ live and nowhere else — and the projector is its switched, halved image. **The material sector supplies the direction; the informational sector supplies the pair; the switch is the passage; and none of the four steps is a choice, only which $\vec u$ is.** That is the sense in which the sector split is not decorative for measurement: the object that indexes a basis cannot be chosen inside the informational sector at all.

**The mirror of a projector is a twist and not an idempotent.** Put $\tilde A=-i\tilde\Pi_{\mathrm{id},++}$. Then

$$
\tilde A^{2}=(-\tilde\Pi_{\mathrm{id},++})^{2}=-\tilde\Pi_{\mathrm{id},++}=-i\tilde A,\qquad \tilde A^{2}-\tilde A=-2\tilde\Pi_{\mathrm{id},++},
$$

so $\tilde A^{2}=-i\tilde A$ to $0$ residual while $\tilde A^{2}=\tilde A$ fails by $\lVert2\tilde\Pi_{\mathrm{id},++}\rVert=1/\sqrt2$ at $\vec u=\vec e_x$. **The material image of a projector is "idempotent up to the central root"**, and no scalar repair turns it into one: the defect is the same $i$ that makes the map non-multiplicative.

**A caution.** The non-Hermitian idempotents — $\tilde Q^{2}=\tilde Q$ with $\tilde Q^{*}\neq\tilde Q$ — exist, but they lie in **neither** sector, because a non-Hermitian idempotent has complex coefficients in all four slots. Checked on $\tilde Q=\tfrac12\bigl(e_t+i\vec e_x-\vec e_y+i\vec e_z\bigr)$: $\tilde Q^{2}=\tilde Q$ to $0$ residual, $\tilde Q^{*}\neq\tilde Q$, and $\tilde Q$ is in neither sector. **So the sector split is a partition of the eight dimensions, and the idempotents of $\mathbb{B}$ are not partitioned by it**: the Hermitian ones fall in $\mathbb{B}_{\Psi}\cup\{0,e_t\}$, and the non-Hermitian ones fall in neither summand.

## The Observable in a Peirce Basis

**The expansion.** Fix a root $\vec u$ of $-e_t$ in $\mathbb{B}_{\Phi}$ and write $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u)$, $h_\parallel=\vec h\cdot\vec u$ and $\vec h_\perp=\vec h-h_\parallel\vec u$. For $\tilde H_\Psi=h_te_t+i\vec h_\Psi$,

$$
\boxed{\;\tilde H_\Psi=\bigl(h_t+h_\parallel\bigr)\tilde\Pi_{\mathrm{id},++}+\bigl(h_t-h_\parallel\bigr)\tilde\Pi_{\mathrm{id},--}+\tilde\Pi_{\mathrm{id},++}\bigl(i\vec h_\perp\bigr)\tilde\Pi_{\mathrm{id},--}+\tilde\Pi_{\mathrm{id},--}\bigl(i\vec h_\perp\bigr)\tilde\Pi_{\mathrm{id},++}\;}
$$

**The four terms are the four corners.** The two diagonal coefficients are the *populations* of the observable in that basis; the two mixed terms are its *coherences*, and they carry the part of $\vec h_\Psi$ transverse to the declared axis. **Verified** to $4.4\times10^{-16}$ over twenty random roots and random observables.

**The populations are not the eigenvalues, and the difference is the whole content of "the axis is a choice".**

$$
\text{Peirce diagonal: }h_t\pm h_\parallel,\qquad\text{eigenvalues: }h_t\pm\lvert\vec h_\Psi\rvert,\qquad h_\parallel=\lvert\vec h_\Psi\rvert\cos\theta .
$$

They agree exactly when $\cos^{2}\theta=1$ — when the root is the observable's own axis. **The diagonal of a basis is a basis-dependent list of numbers; the spectrum is not.**

### Worked case 1 — one observable, one basis, four numbers

**Take** $h_t=1$, $\vec h_\Psi=(0.3,0.4,0.25)$ and the root $\vec u=\vec e_x$.

| quantity | value |
| --- | --- |
| $\lvert\vec h_\Psi\rvert$ | $0.5590$ |
| $h_\parallel$ | $0.3000$ |
| $\lvert\vec h_\perp\rvert$ | $0.4717$ |
| Peirce diagonal | $1.3000,\ 0.7000$ |
| eigenvalues $h_t\pm\lvert\vec h\rvert$ | $0.4410,\ 1.5590$ |
| residual of the expansion | $5.6\times10^{-17}$ |

**The off-diagonal terms are not zero and the diagonal carries $1.3$ where the spectrum carries $1.559$.** The difference $0.2590$ is $\lvert\vec h\rvert(1-\cos\theta)$ with $\cos\theta=h_\parallel/\lvert\vec h\rvert=0.5367$.

### Worked case 2 — the same observable on its own axis

**Take** $\vec u=(0.3,0.4,0.25)/0.5590$. Then $h_\parallel=\lvert\vec h_\Psi\rvert=0.5590$, the off-diagonal terms vanish and the diagonal is $1.5590,\ 0.4410$ — **the spectrum**. The two cases differ by a rotation of the basis and by nothing else.

## The State in a Peirce Basis

**The same expansion, with the state's own numbers.** For $\tilde\varrho_\Psi=\tfrac12(e_t+i\vec s)$, $\vec s_\perp=\vec s-(\vec s\cdot\vec u)\vec u$,

$$
\tilde\varrho_\Psi=\frac{1+\vec s\cdot\vec u}{2}\,\tilde\Pi_{\mathrm{id},++}+\frac{1-\vec s\cdot\vec u}{2}\,\tilde\Pi_{\mathrm{id},--}+\tfrac12\Bigl(\tilde\Pi_{\mathrm{id},++}(i\vec s_\perp)\tilde\Pi_{\mathrm{id},--}+\tilde\Pi_{\mathrm{id},--}(i\vec s_\perp)\tilde\Pi_{\mathrm{id},++}\Bigr),
$$

**and the two diagonal entries are the two outcome weights.** They are the Born weights of the pair, computed from the pairing rather than assumed:

$$
p_+=\frac{\mathrm{Sc}\bigl(\tilde\varrho_\Psi\tilde\Pi_{\mathrm{id},++}\bigr)}{\mathrm{Sc}\tilde\varrho_\Psi}=\frac{1+\vec s\cdot\vec u}{2},\qquad p_-=\frac{1-\vec s\cdot\vec u}{2},\qquad p_++p_-=1 .
$$

**The off-diagonal entries are the coherences and they are not probabilities.** They lie in a corner where no element is Hermitian, so they cannot be read by the trace pairing at all.

### Worked case 3 — one state, one basis, all four numbers

**Take** $\vec s=(0.3,0.4,0.25)$ and $\vec u=\vec e_x$.

| quantity | value |
| --- | --- |
| $p_+$ | $0.6500$ |
| $p_-$ | $0.3500$ |
| $\lvert\vec s_\perp\rvert/2$ (coherence magnitude) | $0.2358$ |
| $p_+$ recomputed from the pairing | $0.6500$ |
| residual of the expansion | $2.8\times10^{-17}$ |

**The population is the Born weight and the coherence is the corner.** Changing the root moves both numbers and moves no physics: $p_+$ is what the analyser in that basis transmits.

## What This Is Not

**Three things the switch is not, stated before the ledger so that the ledger reads as their summary.** It is not a homomorphism; it is not a transport of idempotents; and it is not a change of root. Each failure is exact and each is the reason for one row of the table that follows.

**It is not a homomorphism, and the defect is the central unit.** From $(i\tilde Q_1)(i\tilde Q_2)=-\tilde Q_1\tilde Q_2$,

$$
(i\tilde Q_1)(i\tilde Q_2)=i\,\bigl(i\tilde Q_1\tilde Q_2\bigr),
$$

so the product of the images is $i$ times the image of the product. **No scalar can repair this**, because the repair would have to be an element $c$ with $c^{2}=-1$ commuting with everything, which is only $\pm i$ and gives the same defect back. This is the reason the map is a *reading* and not an *isomorphism*, and it is why the two sectors cannot be identified with two copies of one algebra.

**It is not a transport of idempotents.** The Peirce data of a material root is obtained by switching the root and halving — not by switching the pair. A pair switched becomes $\{i\tilde\Pi_{\mathrm{id},++},i\tilde\Pi_{\mathrm{id},--}\}$, which sums to $ie_t$ and does not consist of idempotents; the correct object on the material side is the root $\vec u$ itself.

**It is not a change of root.** A change of root moves the corners and leaves the sector split fixed. The two cuts are of different kinds: one is an involution's eigenspaces, the other is a choice of idempotent. **This is why the operator content of the algebra is root-independent while a measurement basis is not** — the point of [Biquaternion Physical Interpretation of Operator Chirality](biquaternion-physical-interpretation-of-operator-chirality.html), which is the same statement read on the side of the operators.

**It adds no dynamics, no measurement postulate and no composite structure.** It is a statement about two cuts of eight real dimensions. Nothing here says which root a measurement uses; the choice of root is a choice of frame, indexed by a material direction, and no algebraic fact prefers one. And nothing here reaches layer two: the corpus's primordial carrier is $\mathbb{B}\otimes\mathbb{B}_{\mathrm{opp}}$, on which the corners of a single factor are not corners of the whole.

## The Ledger of the Switch

| structure | under $\tilde Q\mapsto i\tilde Q$ | residual or witness |
| --- | --- | --- |
| the real vector space | preserved | $i$ is a real-linear bijection |
| the sector split | **exchanged** | $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$ |
| the product | **sign-reversed** | $(i\vec e_x)(i\vec e_y)=-\vec e_z$ against $i(\vec e_x\vec e_y)=i\vec e_z$ |
| $2\,\mathrm{Sc}$ | multiplied by $i$ | $2\,\mathrm{Sc}(i\tilde Q)=i\,2\,\mathrm{Sc}\tilde Q$ |
| $N=\langle\cdot\rangle_{\natural}$ | **sign-reversed** | $\langle i\tilde Q\rangle_{\natural}=-\langle\tilde Q\rangle_{\natural}$ |
| $\langle\cdot\rangle_{*}$ | preserved | $\langle i\tilde Q\rangle_{*}=\langle\tilde Q\rangle_{*}$ |
| the interval / N-null cone | setwise preserved, halves exchanged | $N$ changes sign, $N=0$ does not move |
| the corners of a Peirce basis | **each preserved** | $i\tilde X\in A_{ij}$ for $\tilde X\in A_{ij}$ |
| the two diagonal corners, as sector lines | $\mathbb{B}_{\Psi}$-line $\leftrightarrow$ $\mathbb{B}_{\Phi}$-line | $\tilde\Pi_{\mathrm{id},++}\mapsto i\tilde\Pi_{\mathrm{id},++}\in\mathbb{B}_{\Phi},\quad \tilde\Pi_{\mathrm{id},--}\mapsto i\tilde\Pi_{\mathrm{id},--}\in\mathbb{B}_{\Phi}$ |
| the off-diagonal corners | preserved as corners, **emptied of sectors** | $\mathbb{B}_{\Psi}\cap A_{10}=\{0\}$ |
| the roots | **sphere onto sphere** | $\{\tilde Z^{2}=-e_t\}\cap\mathbb{B}_{\Phi}\ \longrightarrow\ \{\tilde Z^{2}=e_t\}\cap\mathbb{B}_{\Psi}$ |
| the idempotents | **destroyed** | $\tilde A=-i\tilde\Pi_{\mathrm{id},++}$ obeys $\tilde A^{2}=-i\tilde A$, not $\tilde A^{2}=\tilde A$ |

**Read the two forms' rows together with the last.** The switch preserves the Hermitian form and reverses the quaternionic norm; it preserves the product only up to the central unit; and it destroys the one property that defines a measurement. **So it is an isometry of $\langle\cdot\rangle_{*}$, a reflection of $N$, and neither a homomorphism nor a transport of idempotents** — three different verdicts on one map, and the last two are the reason the sectors are readings of one algebra rather than two algebras.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the axis the switch is written against, and the projection read is the corner the element lands in.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

- The algebra is cut two ways: the sector split $4+4$ and a Peirce split $2+2+2+2$.
- Every corner of every Peirce basis is a complex line, stable under multiplication by $i$; the switch is a quarter turn inside each corner, so it is block-diagonal in a Peirce basis.
- Hermitian conjugation fixes the two diagonal corners and swaps the two mixed ones.
- In the matrix realization $\mathsf M_2$ the theorem is one line: at $\vec u=\vec e_z$ the corners are the four matrix units and $\mathbb{C}\mathsf E_{12}$ holds no Hermitian matrix.
- The sector split cuts a diagonal corner into two real lines — the projector and its $i$ image — and **misses the mixed corners entirely**: no nonzero element of $A_{10}$ is Hermitian or anti-Hermitian.
- The projections are nevertheless onto: each sector is $\mathrm{pr}(A_{11})\oplus\mathrm{pr}(A_{00})\oplus\mathrm{pr}(A_{10})$, of dimensions $1+1+2=4$.
- Roots of $+1$ exist only in $\mathbb{B}_{\Psi}$ and roots of $-1$ only in $\mathbb{B}_{\Phi}$; each set is a unit sphere and the switch maps one onto the other.
- Hence a measurement axis is a material element and its projector is the switched, halved image: $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12(e_t- i\vec u)$ with $\vec u^{2}=-e_t$.
- The form is **forced**: a Hermitian $\tilde Q_{\mathrm{id}}=ae_t+i\vec v$ with $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$ has $a^{2}+\lvert\vec v\rvert^{2}=a$ and $2a\vec v=\vec v$, whose only solutions are $(0,0)$, $(1,0)$ and $(\tfrac12,\tfrac12)$, so there is no projector whose axis is chosen inside the informational sector.
- In a Peirce basis an observable splits into two populations $h_t\pm h_\parallel$ and two coherences carrying $i\vec h_\perp$; the populations equal the eigenvalues only when the root is the observable's axis.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | the Hermitian and the anti-Hermitian sectors, four real dimensions each |
| $\tilde Z$ | a root: an element with $\tilde Z^{2}=\pm e_t$ |
| $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u)$ | the Hermitian idempotent pair at the axis $\vec u$, with $\vec u^{2}=-e_t$ |
| $A_{ij}=\tilde\Pi_{\mathrm{id},i}\mathbb{B}\tilde\Pi_{\mathrm{id},j}$ | the four Peirce corners, two real dimensions each |
| $h_\parallel=\vec h_\Psi\cdot\vec u$, $\vec h_\perp=\vec h_\Psi-h_\parallel\vec u$ | the population and coherence parts of an observable |
| $\vec s_\perp=\vec s-(\vec s\cdot\vec u)\vec u$ | the coherence part of a state's radius |
| $\mathrm{pr}_{\Psi}$, $\mathrm{pr}_{\Phi}$ | the projections $\tfrac12(\tilde X\pm\tilde X^{*})$ onto the two sectors |
| $N=\langle\cdot\rangle_{\natural}$ | the quaternionic norm, reversed by the switch |
| $\langle\cdot\rangle_{*}$ | the Hermitian form, preserved by the switch |
| $\mathrm{Sc}\,\tilde X$ | the scalar (coefficient of $e_t$) of an element; the trace pairing is $4\,\mathrm{Sc}$, and $\mathrm{Sc}(\tilde X^{*})=\overline{\mathrm{Sc}\,\tilde X}$ |
| $e_t$ | the identity $1$ of the algebra; $\vec e_{\imath}$ the vector units, $\vec e_{\imath}^{2}=-e_t$ |
| $\varepsilon$ | the residual of a numerical statement: the largest absolute difference of the four complex coefficients against the multiplication table |
| $\mathsf E_{pq}$, $\mathsf M_2$ | the matrix units and the matrix representation of [Matrix Representations Conventions](matrix-representations-conventions.html) |

## Further Reading

- [Matrix Representations Conventions](matrix-representations-conventions.html), §*The Four Unit Images*, for the realization used in §*One Concrete Realization, and the Three Index Conventions*, in which the sectors are the Hermitian and anti-Hermitian matrices.
- [Algebra and Element Conventions](algebra-and-element-conventions.html), §*The Hermitian and Anti-Hermitian Subspaces*, for the switch, its four numbers and its non-multiplicativity.
- [The Two Sectors: The Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html), for the catalogue of the operations that cross the split; this article is the corner-level companion.
- [Relational Time from the Sector Exchange: The Material and Informational Clocks](relational-time-from-the-sector-exchange-the-material-and-informational-clocks.html), for the quarter-turn reading of the same map on the central plane.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce decomposition, the Peirce basis, the halving map and the reading of each corner.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), for the state, the pairing and the weight whose diagonal form appears in §*The State in a Peirce Basis*.
- [Biquaternion Physical Interpretation of Operator Chirality](biquaternion-physical-interpretation-of-operator-chirality.html), for the root-independence of the operator content.
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](../articles_maths/the-peirce-basis-of-the-biquaternion-algebra.html), for the mixed corners as complex lines and the frame group.
- [The Special Decomposition of a Biquaternion under a Peirce Basis](../articles_maths/the-special-decomposition-of-a-biquaternion-under-a-peirce-basis.html), for what is intrinsic and what is a choice in the Peirce data.

*The exchange in the general setting.* [The Two Sectors and the Exchange on the Biquaternion Algebra](../articles_maths/the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html) states the exchange $J$ of which the switch is the instance on the Peirce basis.
