# __Biquaternion Physical Interpretation of Operator Chirality (simplified)__

----> <a href="../articles_physics/biquaternion-physical-interpretation-of-operator-chirality.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Chirality is a side: a pure left multiplier carries the left slot, a pure right multiplier the right slot, a scalar both slots at once, and the remaining operators no single side — physics uses one basis operator $-iR_u$ (for a scalar-free $u$ with $u^2=-e_t$) which is an example of the right slot and never the definition of it, the Dirac operator is a pure left multiplier, the two therefore commute, and what carries a field from one value to the other is not the mass of the pair but a right multiplication by an element that anticommutes with $u$.

Two words, one used here. *Operator* chirality is the side on which an operator multiplies; *spinor* chirality is the value an element takes under the chirality operator, and belongs to the entry on the field. A value needs a declared axis; a side does not, and no statement below is about a value.

## The Load-Bearing Ideas

### 1. The definition, the dimensions, and what it costs

A basis operator has two slots — the left one, where $a$ multiplies, and the right one, where $b$ multiplies — and operator chirality is the slot: left for a pure left multiplier, right for a pure right multiplier, both for the scalars, and no single side otherwise. The definition names the two regular maps and nothing else: no element, root, idempotent, projection, module or axis is needed to state it.

The two families are four-dimensional each, they overlap in the scalars, and their sum is seven-dimensional inside the sixteen-dimensional endomorphism algebra: $L(\mathbb{B})$ has dimension $4$, $R(\mathbb{B})$ has $4$, $L\cap R$ is the $1$ of the scalars carrying the label *both slots*, $L+R$ has $7$, and $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ has $16$ — the other nine directions have no single side. What this buys physically: the object the older routes obtained after adjoining a root and complexifying the algebra is here one operator, reached without adjoining anything. What it costs: nothing is said about states; the slot is a property of an operator.

### 2. The basis operator and its four properties

For a single element $u$, scalar-free and with $u^2=-e_t$,

$$
-iR_u:\quad \tilde X\mapsto-i\tilde X u,
$$

seen by multiplying basis operators: $(-iR_u)^{2}=R_{u^{2}}\ \text{with a sign}=\mathrm I$; $\operatorname{tr}(-iR_u)=0$, because the trace of $R_u$ is four times the scalar part of $u$ and the hypothesis is exactly that this part vanishes; the spectrum is $+1$ and $-1$ with two dimensions each; and $[\,L(a),-iR_u\,]=0$ for every $a$, since a left multiplier and a right multiplier never fail to commute. Its side is not chosen but read: it is a pure right multiplier by construction, so it carries the right slot — the label is a membership in one of the two images, fixed with no element chosen, and the basis operator happens to lie in the right image. The twin on the other side shows that the slot, not the element, tells the two apart: for the same $u$, $iL_u$ also squares to the identity, also has trace zero, the same spectrum, and also splits the algebra in two, differing in one respect only — the slot. The physics does not single out an element; it singles out a side, and $u$ merely picks which member of that side is used.

### 3. How the sides read the field equation

The free field equation of a massive field is a pair of first-order lines, one member per side, both acting by left multiplication — one by the gradient $\tilde\nabla_\Phi$, the other by its quaternion conjugate $(\tilde\nabla_\Phi)^{\natural}$ — related by $\mathsf{C}\,L(a^{\natural})\,\mathsf{C}=R(a)$, so the conjugate member is the same operator read on the other side.

The two letters of the pair are not the two values of the basis operator: the pair is two equations for two elements and the mass is the number relating them, each element being the gradient of the other divided by the mass — a change of variable at nonzero mass; the two values of the basis operator are a second partition of the same algebra, cut by an operator the pair never uses. A reader who conflates them finds the pair has only the zero solution, the reason being one line: both members of every line are left multiplications, a left multiplication keeps the value, so each line would equate a field of one value with a field of the other.

The derivative carries each value into itself, because $L(a)R(b)=R(b)L(a)$ for all $a,b$ and hence $[\,L(a),-iR_u\,]=0$ for every $a$, the gradient included: if $\tilde\Xi$ has a value then so does $\tilde\nabla_\Phi\tilde\Xi$, and a field of definite value stays of definite value under differentiation. At zero mass the pair decouples: for a null gradient the solution space of either member is two-dimensional over $\mathbb{C}$, and $-iR_u$ acts on it with $+1$ and $-1$, one state each — so a massless biquaternion Dirac field carries one state of each value, the standard statement that a massless Dirac fermion has both helicities.

### 4. The mass: two appearances, two different statements

| Term | Multiplier | Slot | What it does to the value |
|---|---|---|---|
| $\tilde\nabla_\Phi\tilde\Xi_R$ | left by $\tilde\nabla_\Phi$ | left | keeps it |
| $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L$ | left by the conjugate | left | keeps it |
| $m\tilde\Xi$ | central scalar | both slots, hence no single side | keeps it |
| $\tilde\Xi v$, $uv+vu=0$ | right by $v$ | right | exchanges it |

The mass of the pair is a number, and a number has both slots: $m$ is central, a left multiplier and a right multiplier at once, so it holds both slots and has no single side; being in both slots it acts on the two values alike, and a term that acts on them alike does not move a field from one to the other — in the projectors $P_\pm=\tfrac12(\mathrm I\mp iR_u)$ the mass term, being central, acts as a scalar on each line of that decomposition, so no projector carries a field from one value to the other. The mass is the constant of proportionality that lets the pair say each component is the derivative of the other, and a constant of proportionality is not a carrier.

What carries a field from one value to the other is a right-slot operation whose condition is anticommutation with $u$:

$$
uv+vu=0\ \Longrightarrow\ R_v(-iR_u)=-(-iR_u)R_v,
$$

since $R_vR_u=R_{uv}$ and $R_uR_v=R_{vu}$; when $v$ is invertible perpendicular to $u$ the exchange is isometric, $\langle R_vP_+\rangle_*^{1/2}=\langle P_+\rangle_*^{1/2}=\sqrt2$ with $P_+$ a rank-two projector, and for $-iR_{\vec e_z}$ the elements that work are the complex combinations $a\vec e_x+b\vec e_y$, not the two units alone.

The corpus's operator form of the mass is a breaking, not the $m$ of the pair: since a left multiplication acts by the same element on the two parts and cannot couple them, a mass term is not a left multiplication but a breaking, realised in the conventions as right multiplication by $\tfrac12(i\vec e_x-\vec e_y)$ — which anticommutes with $\vec e_z$ and is nilpotent, $\bigl(\tfrac12(i\vec e_x-\vec e_y)\bigr)^{2}=0$, so the map is one-way: it carries the $-1$ part onto the $+1$ part and applying it twice gives zero. The word breaking is a computation: the carrier is nilpotent, the term is one-way, and it sits in the right slot.

Two readings of one word, kept apart: a mass shell, a dispersion relation or a plane wave uses the pair, because the value plays no part in them; a chiral current, an axial rotation, a condensate or an anomaly coefficient uses the right multiplier, because there the value is the whole subject. The anticommutation a reader will expect is a statement about the display's derivative and not about the algebra's left multiplier: on $\mathbb{B}$ the basis operator multiplies on the right and the derivative on the left, so they commute, and the commutation says the basis operator preserves each of its own eigenspaces; in a matrix display the basis operator is diagonal and the derivative off-diagonal, and their anticommutation is that display's way of saying the derivative carries one eigenspace into the other — a property of the display's four frame basis operators $iL_{e_a}R_{e_{\mathrm{spt}(a)}}$, each of which anticommutes with the basis operator. The conclusion for a solution is the same in either account: if $\tilde\Xi$ is massless then $-iR_u\tilde\Xi$ is massless too.

### 5. Two words for one operator, and only one is basis-invariant

An operator is chiral **by its side** (left, right, both). A field is chiral **by its light-cone component**. The light basis is four N-null elements $\vec q,\vec q^{*},N,\bar N$ with $\vec q\vec q^{*}=N$, $\vec q^{*}\vec q=\bar N$, $N^2=N$, $N\bar N=0$ — a basis of zero divisors, in which the product is a table of coordinate pairings. **A change of basis can exchange $\vec q$ with $\vec q^{*}$ and rotate the null direction; it cannot move a side.** So operator chirality is a structural invariant and light-cone chirality is a coordinate, and "the chiral part of the field" means one of two different things depending on which is meant.

### 6. The eleven objects the physics does not need

No root (the basis operator needs one element with a stated square and trace, not a root with an idempotent beside it); no idempotent (the basis operator is an involution, a sign, not a projection — a projection is a state preparation); no spectrum as the definition (chirality is not the two eigenvalues $+1$ and $-1$: the label has four cases, a spectrum is a list of numbers, and two of the four cases have no spectrum at all; what the spectrum supplies is the balance, two of each sign); no Peirce decomposition or basis (four one-dimensional corners are not the same partition as two two-dimensional halves); no spinor and no module $S$ (a spinor is an element of a minimal left ideal, a subspace of $\mathbb{B}$, and the label is not in that space at all — a spinor is an object the algebra multiplies, the label a property of the thing that multiplies); no ideal (the label is a membership in the sixteen-dimensional operator space, an ideal a subspace of the four-dimensional algebra acted on, and the ideals are indexed by the points of a projective line besides, so a definition routed through one would carry that choice, while the basis operator selects nothing); no Clifford algebra (the anticommutation identity holds here as a fact about five basis operators, not an axiom, and a Clifford algebra fixes a dimension and an inertia while the two images exist for every algebra in every dimension — a display of the algebra, and a correct display, but not a foundation); no matrix unit (written in any display the basis operator is a sum of four matrix units, and $4$ is the display's number, not the algebra's); and not the basis operator itself as the definition — it is an example of the right slot, and an example cannot be the definition.

Why no anticommutation can give the sign: if the sign were characterised by anticommuting with the generators it would have to anticommute with $L(e_t)$, which is the identity, and an operator anticommuting with the identity is zero — there is no such operator. The sign is not produced by an anticommutator; it is produced by the side.

## What the Article Does Not Claim

- No derivation of the symmetry group: the algebra supplies the sign, not the Standard Model group, its representations or its breaking pattern.
- No second kind of field: the two values belong to fields of one kind — every left multiplier commutes with the basis operator and acts on both alike, so the algebra is vector-like, and the Standard Model's distinction between the left-handed field and its conjugate is not an operator distinction of $\mathbb{B}$.
- No matter content and no generations: the number of copies is an input.
- No mass value and no spectrum: the algebra fixes the slot of the mass term (the right slot) and the element that can carry it (any $v$ with $uv+vu=0$); the number $m$ is dynamical.
- No dynamics: the algebra names the term that carries a field from one value to the other, not when it acts or with what coefficient beyond $m$.
- The element is a choice: another scalar-free $u$ gives another basis operator with the same four properties and the same slot, while every label stays where it was — the choice is invisible to the physics, which uses the side.

## Five-Sentence Summary

1. Operator chirality is the slot in which an operator multiplies, with four cases — left, right, both (the scalars) and none — inside a sixteen-dimensional operator space whose one-sided part is seven-dimensional.
2. The basis operator $-iR_u$ for scalar-free $u$ with $u^2=-e_t$ squares to the identity, has trace zero, has spectrum $\pm1$ two-fold, and commutes with every left multiplier, and it is an example of the right slot rather than the definition of chirality.
3. Because the Dirac operator is a left multiplier and the basis operator a right one, they commute, so differentiation keeps a field's value and a massless field carries one state of each value.
4. The mass appears twice: as the central coefficient $m$ it holds both slots and keeps the value, while as a right multiplication by a $v$ anticommuting with $u$ it exchanges the values, isometrically when $v$ is invertible and one-way when $v$ is nilpotent like $\tfrac12(i\vec e_x-\vec e_y)$.
5. None of the eleven usual objects is needed to reach the operator, and the limit is exact: the two values separate fields of one kind, so the algebra is vector-like and cannot supply the Standard Model's second kind of field.

## One-Sentence Version

Chirality is the side on which an operator multiplies, so one basis operator reaching the sign without adjoining anything is an example of the right slot, commuting with the left-multiplying Dirac operator, while only a right multiplication anticommuting with $u$ — not the central mass — can carry a field from one value to the other.

## What This Simplification Omits

- The article's order-of-sections and conventions paragraphs, the eleven-object table's full rows (summarised above), the detailed no-Clifford and no-matrix-unit paragraphs beyond their conclusions, the Summary of Notation and Further Reading.

Kept: the definition with its four cases and its cost; all five dimensions with the nine sidelong directions; the basis operator's display and all four properties with their reasons; its side-read-not-chosen status and the $iL_u$ twin; the pair's structure, the conjugate identity and the two letters versus the two values with the zero-solution argument; the commutation and the derivative's value-preservation; the massless two-state statement; the term table with all four rows; the mass-both-slots argument and $P_\pm$; the anticommutation exchange with both relations and the $\sqrt2$ isometry; the $\tfrac12(i\vec e_x-\vec e_y)$ breaking with its nilpotency and one-way action; the two readings kept apart; the display-versus-algebra anticommutation; the eleven objects with their physical reasons; the identity-anticommutation impossibility; every listed limit including vector-likeness and the choice of $u$.

*The frame is a double cover: a rotation by $2\pi$ is $U(2\pi)=-e_t$, which acts as $-1$ in the left slot and $+1$ in the right slot.*

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis the chirality operator is written against, and the projection read is the letter.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
