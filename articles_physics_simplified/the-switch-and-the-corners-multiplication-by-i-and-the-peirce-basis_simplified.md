# __The Switch and the Corners: How Multiplication by $i$ Meets a Peirce Basis (simplified)__

----> <a href="../articles_physics/the-switch-and-the-corners-multiplication-by-i-and-the-peirce-basis.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The algebra is cut twice — into two sectors of four real dimensions by Hermitian conjugation, and into four corners of two real dimensions by an idempotent — and the two cuts intersect in a fixed way: every corner is a complex line that multiplication by $i$ rotates by $90^{\circ}$, the sector split cuts the two diagonal corners into two real lines each and cuts the two off-diagonal corners not at all.

**Why it matters.** It is the algebra's own answer to how "relativity in one sector and quantum physics in the other" relates to "a measurement basis": the axis of a basis is a **material** element, the projector it yields is an **informational** element, and multiplication by $i$ is the map between them.

## The Load-Bearing Ideas

### 1. Two cuts of one eight-dimensional space

The biquaternion algebra $\mathbb{B}$ (the complexified quaternions) has eight real dimensions. Hermitian conjugation ${}^{*}$ (conjugate the complex numbers and negate the vector units) splits it into

$$
\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi},\qquad \mathbb{B}_{\Psi}\ (\text{Hermitian, the informational sector}),\quad \mathbb{B}_{\Phi}\ (\text{anti-Hermitian, the material sector}),
$$

four real dimensions each. A **root** is an element whose square is $\pm$ the identity $e_t$; from a root $\tilde Z$ of $+e_t$ one builds the idempotent pair (elements squaring to themselves)

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t+\tilde Z\bigr),\qquad \tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,\qquad \tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0,
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t-\tilde Z\bigr),\qquad \tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,\qquad \tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0,
$$

and the **Peirce corners** $A_{ij}=\tilde\Pi_{\mathrm{id},i}\mathbb{B}\tilde\Pi_{\mathrm{id},j}$ split the same eight dimensions as $2+2+2+2$. Neither cut refines the other; the article's content is their intersection.

### 2. Every corner is a complex line, and $i$ is its quarter turn

Because $i$ is central (it commutes with everything), multiplying a corner element by $i$ keeps it in the same corner: $\tilde\Pi_{\mathrm{id},i}(i\tilde X)\tilde\Pi_{\mathrm{id},j}=i\tilde\Pi_{\mathrm{id},i}\tilde X\tilde\Pi_{\mathrm{id},j}$. Inside a corner $i^{2}=-1$, so the corner is a two-real-dimensional space with a complex structure and $i$ acts as a quarter turn. **The switch is therefore block-diagonal in any Peirce basis: four quarter turns, one per corner.** Verified to $0$ residual on all four corners, with $i^{2}\tilde X=-\tilde X$ exact.

Hermitian conjugation does something different: it fixes the two diagonal corners ($A_{11}$, $A_{00}$) and **swaps** the two mixed ones ($A_{10}\leftrightarrow A_{01}$), verified to $0$ residual.

### 3. The sector split cuts two corners and misses two

| corner | intersection with $\mathbb{B}_{\Psi}$ | with $\mathbb{B}_{\Phi}$ | image in each sector |
| --- | --- | --- | --- |
| $A_{11}$ (diagonal) | the line spanned by $\tilde\Pi_{\mathrm{id},++}$ | the line spanned by $i\tilde\Pi_{\mathrm{id},++}$ | $1$ real dimension |
| $A_{00}$ (diagonal) | the line spanned by $\tilde\Pi_{\mathrm{id},--}$ | the line spanned by $i\tilde\Pi_{\mathrm{id},--}$ | $1$ real dimension |
| $A_{10}$ (mixed) | only $0$ | only $0$ | $2$ real dimensions |
| $A_{01}$ (mixed) | only $0$ | only $0$ | $2$ real dimensions |

The middle rows are the surprise: **no nonzero element of a mixed corner is Hermitian or anti-Hermitian.** Proof: if $\tilde X\in A_{10}$ and $\tilde X^{*}=\tilde X$ then $\tilde X=\tilde X^{*}\in A_{01}$, so $\tilde X\in A_{10}\cap A_{01}=\{0\}$. A coherence between two outcomes is neither material nor informational — it is a third thing, and the sector split has nothing to say about it. Verified: for $\tilde X=\tilde\Pi_{\mathrm{id},++}(i\vec w)\tilde\Pi_{\mathrm{id},--}$ with $\vec w\neq0$ perpendicular to the axis, neither $\tilde X$ nor $i\tilde X$ is Hermitian ($10^{-12}$).

The images in the last column still add up, because the two mixed corners are conjugate and share one image:

$$
\mathbb{B}_{\Psi}=\mathrm{pr}_{\Psi}(A_{11})\oplus\mathrm{pr}_{\Psi}(A_{00})\oplus\mathrm{pr}_{\Psi}(A_{10}),\qquad 1+1+2=4\ \text{(verified)} .
$$

**Each sector is assembled from three corners, not four**: two population lines and one coherence plane.

**The same theorem in matrices, in one line.** In the representation of [Matrix Representations Conventions](../articles_physics/matrix-representations-conventions.html), $e_t\mapsto I_2$ and $\vec e_{\imath}\mapsto-i\sigma_{\imath}$, the two sectors become the Hermitian and the anti-Hermitian matrices, and at the axis $\vec u=\vec e_z$ the four corners become the four matrix units $\mathbb{C}\mathsf E_{11}$, $\mathbb{C}\mathsf E_{22}$, $\mathbb{C}\mathsf E_{12}$, $\mathbb{C}\mathsf E_{21}$. A nonzero element of $A_{10}$ is then $c\mathsf E_{12}$, whose adjoint is $\bar c\mathsf E_{21}$ — never equal to it unless $c=0$. **The echo of the proof in matrix units is the reason the theorem is not a numerical accident.**

The one identity worth remembering: for $\vec w$ perpendicular to the axis, $\tilde\Pi_{\mathrm{id},++}(i\vec w)\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(i\vec w+\vec u\times\vec w\bigr)$, so the Hermitian part of a coherence is exactly half of $i\vec w$ (verified to $5.6\times10^{-17}$ on ten random cases).

### 4. Roots of $+1$ live in one sector only, and that is why the axis is material

In $\mathbb{B}_{\Psi}$, with $\tilde Z=h_te_t+i\vec h$ and $(i\vec h)^{2}=+\lvert\vec h\rvert^{2}e_t$, one gets $\tilde Z^{2}=(h_t^{2}+\lvert\vec h\rvert^{2})e_t+2h_t i\vec h$. So $\tilde Z^{2}=+e_t$ exactly on the unit sphere $h_t^{2}+\lvert\vec h\rvert^{2}=1$, and $\tilde Z^{2}=-e_t$ is impossible. In $\mathbb{B}_{\Phi}$, with $\tilde Z=ir'_te_t+\vec v$ and $\vec v^{2}=-\lvert\vec v\rvert^{2}e_t$, one gets $\tilde Z^{2}=-(r_t^{\prime2}+\lvert\vec v\rvert^{2})e_t+2ir'_t\vec v$: roots of $-e_t$ exactly on the unit sphere, roots of $+e_t$ impossible. **The switch maps one sphere onto the other**, since $i(ir'_te_t+\vec v)=-r'_te_t+i\vec v$ preserves the coordinate norm.

Hence a measurement axis is a **material** element — a real unit direction $\vec u$ with $\vec u^{2}=-e_t$ — and its projector is the switched, halved image:

$$
\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12\bigl(e_t+ i\vec u\bigr),\qquad \vec u\in\mathbb{B}_{\Phi}.
,\qquad 
\tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12\bigl(e_t- i\vec u\bigr),\qquad \vec u\in\mathbb{B}_{\Phi}.
$$

The form is **forced, not chosen**: a Hermitian $\tilde Q_{\mathrm{id}}=ae_t+i\vec v$ satisfies $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$ only if $a^{2}+\lvert\vec v\rvert^{2}=a$ and $2a\vec v=\vec v$, whose solutions are exactly $(0,0)$, $(1,0)$ and $(\tfrac12,\tfrac12)$ — so every non-trivial projector is $\tfrac12(e_t\pm i\vec u)$ with $\lvert\vec u\rvert=1$, and $i\vec u$ being Hermitian forces $\vec u$ to be material. The material sector supplies the direction and the informational sector the pair, and neither side of that sentence is optional. The switch does **not** transport the projector back: for $\tilde A=-i\tilde\Pi_{\mathrm{id},++}$ one has $\tilde A^{2}=-i\tilde A$ (residual $0$) and not $\tilde A^{2}=\tilde A$ (fails by $1/\sqrt2$ at $\vec u=\vec e_x$). No scalar repairs it, because the defect is exactly the $i$ that makes the switch non-multiplicative: $(i\vec e_x)(i\vec e_y)=-\vec e_z$ against $i(\vec e_x\vec e_y)=i\vec e_z$.

### 5. An observable in a basis: two populations and two coherences

With $\tilde H_\Psi=h_te_t+i\vec h_\Psi$, $h_\parallel=\vec h_\Psi\cdot\vec u$ and $\vec h_\perp=\vec h_\Psi-h_\parallel\vec u$,

$$
\tilde H_\Psi=\bigl(h_t+h_\parallel\bigr)\tilde\Pi_{\mathrm{id},++}+\bigl(h_t-h_\parallel\bigr)\tilde\Pi_{\mathrm{id},--}+\tilde\Pi_{\mathrm{id},++}\bigl(i\vec h_\perp\bigr)\tilde\Pi_{\mathrm{id},--}+\tilde\Pi_{\mathrm{id},--}\bigl(i\vec h_\perp\bigr)\tilde\Pi_{\mathrm{id},++}
$$

(verified to $4.4\times10^{-16}$ over twenty random roots and observables). The two diagonal numbers are the **populations** in that basis; the two mixed terms are the **coherences**. The populations equal the eigenvalues $h_t\pm\lvert\vec h_\Psi\rvert$ **only when the root is the observable's own axis** — for $h_t=1$, $\vec h_\Psi=(0.3,0.4,0.25)$ and $\vec u=\vec e_x$ the diagonal reads $1.3000,\ 0.7000$ while the spectrum is $0.4410,\ 1.5590$ (expansion residual $5.6\times10^{-17}$). A diagonal is a basis-dependent list; a spectrum is not.

For a state $\tilde\varrho_\Psi=\tfrac12(e_t+i\vec s)$ the same expansion gives diagonal entries $(1\pm\vec s\cdot\vec u)/2$, which are exactly the Born weights $p_+=\mathrm{Sc}(\tilde\varrho_\Psi\tilde\Pi_{\mathrm{id},++})/\mathrm{Sc}\tilde\varrho_\Psi,\quad p_-=\mathrm{Sc}(\tilde\varrho_\Psi\tilde\Pi_{\mathrm{id},--})/\mathrm{Sc}\tilde\varrho_\Psi$. For $\vec s=(0.3,0.4,0.25)$, $\vec u=\vec e_x$: $p_+=0.6500$, $p_-=0.3500$, coherence magnitude $\lvert\vec s_\perp\rvert/2=0.2358$, expansion residual $2.8\times10^{-17}$.

## What This Simplification Preserves

- The proof that mixed corners hold no sector element, and the dimension count $1+1+2=4$ per sector.
- Every residual quoted above; nothing is rounded or dropped.
- The qualifications: the switch is an isometry but not a homomorphism; the Peirce data depend on the chosen root while the sector split does not; no dynamics, no measurement postulate, and nothing claimed beyond a single algebra factor (the corpus's primordial carrier $\mathbb{B}\otimes\mathbb{B}_{\mathrm{opp}}$ is untouched).

## What This Simplification Omits

- The article's source table and its inventory of which article owns which Peirce fact.
- The three worked cases' arithmetic, the ledger table of the twelve preserved or reversed structures, and the discussion of the non-Hermitian idempotents, which lie in neither sector.
- The index-convention table, the provenance note on the residuals, the Section *What This Is Not* in full, and the Further Reading.

Kept: the two cuts with their dimensions; the corner table and the emptiness of the mixed corners, including the matrix-unit form of the proof; the two root spheres, the forcing of the projector's shape and the material axis; the population-versus-eigenvalue distinction with its numbers.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
