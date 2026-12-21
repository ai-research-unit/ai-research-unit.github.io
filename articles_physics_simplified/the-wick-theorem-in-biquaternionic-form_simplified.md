# __The Wick Theorem in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-wick-theorem-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For a single fermionic mode the Wick theorem is not an approximation or a statement about expectation values in a large space but an exact operator identity inside a four-real-dimensional subalgebra of $\mathbb{B}$ — $\mathcal{A}_{\mathrm{tr}}=\mathrm{span}_{\mathbb{R}}\{e_{t},i\vec e_{x},\vec e_{y},i\vec e_{z}\}\cong\mathrm{Cl}_{1,1}\cong M_{2}(\mathbb{R})$, a real form of the biquaternion algebra — because the mode operators are nilpotent and every word therefore reduces to at most two letters.

## The Load-Bearing Ideas

### 1. The standard theorem and the fermionic sign

Wick's theorem states that the time-ordered product of $n$ free fields equals the normal-ordered product plus the sums over single, double, … complete contractions, where a complete contraction partitions the $n$ labels into $n/2$ unordered pairs each replaced by its two-point function; odd $n$ has no complete contraction, and the vacuum expectation kills every normal-ordered term, leaving the sum over complete pairings of products of two-point functions — the Feynman propagators. For fermions the time-ordered product carries a graded sign,

$$
T\{\tilde\Xi_{\mathrm{fop},i}\tilde\Xi_{\mathrm{fop},j}\}=\Theta(r'_{t,i}-r'_{t,j})\tilde\Xi_{\mathrm{fop},i}\tilde\Xi_{\mathrm{fop},j}-\Theta(r'_{t,j}-r'_{t,i})\tilde\Xi_{\mathrm{fop},j}\tilde\Xi_{\mathrm{fop},i},
$$

with the minus present for fermions and absent for bosons, and the relative sign between pairings of a $2m$-point function is the parity of the permutation realizing the pairing:

$$
\bigl\langle T\,\xi_{\mathrm{fop},1}\cdots\xi_{\mathrm{fop},2m}\bigr\rangle_{t}=\sum_{\text{pairings }\pi}\mathrm{sgn}(\pi)\prod_{(i,j)\in\pi}\bigl\langle T\,\xi_{\mathrm{fop},i}\xi_{\mathrm{fop},j}\bigr\rangle_{t},
$$

with $\mathrm{sgn}(\pi)=+1$ for bosons; the theorem is proved by induction from the canonical (anti)commutation relations and is cited as standard. Normal ordering is fixed by the two requirements that its vacuum expectation vanish and that $\xi_{\mathrm{fop},i}\xi_{\mathrm{fop},j}={:}\xi_{\mathrm{fop},i}\xi_{\mathrm{fop},j}{:}+\mathcal{G}_{ij}e_{t}$ for $n=2$, with linearity — the second equation being the theorem at $n=2$ — and in the one-mode truncation the operation is realized by an element of $\mathbb{B}$: the normal-ordered product is obtained by anticommuting past $\tilde\Pi_{\mathrm{id},--}$, whose idempotent nature makes the result a finite polynomial.

### 2. The mode operators generate a real form of the algebra

The mode is prepared on the particular spatial direction $\vec u_{\mathrm r}$, the state's own axis, with an ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$ — supplied by the state and not by the algebra, which singles out no direction — and every structural statement is made there. The generators' real and imaginary parts give $\vec\Pi_{\mathrm{nil},+-}+\vec\Pi_{\mathrm{nil},-+}=i\vec u_{\mathrm r1}$ and $\vec\Pi_{\mathrm{nil},+-}-\vec\Pi_{\mathrm{nil},-+}=-\vec u_{\mathrm r2}$, and the number operator supplies $2\tilde\Pi_{\mathrm{id},--}-e_{t}=-i\vec u_{\mathrm r}$, so

$$
\mathcal{A}_{\mathrm{tr}}=\mathrm{span}_{\mathbb{R}}\{e_{t},i\vec u_{\mathrm r1},\vec u_{\mathrm r2},i\vec u_{\mathrm r}\}
$$

is contained in the generated algebra; conversely $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2})$ and $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$, so the generated algebra is exactly $\mathcal{A}_{\mathrm{tr}}$, relabelled and not changed when the axis is rotated. It is closed, and the closure table is printed at the worked example $\vec u_{\mathrm r1}=\vec e_x$, $\vec u_{\mathrm r2}=\vec e_y$, $\vec u_{\mathrm r}=\vec e_z$: with $\vec q_{x}=i\vec e_{x}$, $\vec q_{y}=\vec e_{y}$, $\vec q_{z}=i\vec e_{z}$,

$$
\vec q_{x}^{2}=e_{t},\quad \vec q_{y}^{2}=-e_{t},\quad \vec q_{z}^{2}=e_{t},\quad \vec q_{x}\vec q_{y}=\vec q_{z},\quad \vec q_{y}\vec q_{z}=\vec q_{x},\quad \vec q_{z}\vec q_{x}=-\vec q_{y},
$$

every product landing back in the span, so

$$
\mathcal{A}_{\mathrm{tr}}\cong\mathrm{Cl}_{1,1}\cong M_{2}(\mathbb{R}),\qquad \mathcal{A}_{\mathrm{tr}}\otimes_{\mathbb{R}}\mathbb{C}=\mathbb{B}.
$$

This is a *real form* of the biquaternion algebra, fixed by a Majorana-like reality condition on the module rather than by retaining the complex ladder, with generators the two anticommuting real combinations of the ladder ($\vec q_{x}=\vec\Pi_{\mathrm{nil},+-}+\vec\Pi_{\mathrm{nil},-+}$, $\vec q_{x}^{2}=+e_{t}$; $\vec q_{y}=\vec\Pi_{\mathrm{nil},-+}-\vec\Pi_{\mathrm{nil},+-}$, $\vec q_{y}^{2}=-e_{t}$). A numerical check confirms closure: every product of the three basis elements lies in the real span with residual below $10^{-16}$ and with exactly the coefficients above — in particular $\vec q_{x}\vec q_{y}=\vec q_{z}$ with coordinates $(0,0,0,1)$ and $\vec q_{y}^{2}=-e_{t}$ with $(-1,0,0,0)$ in the basis $(e_{t},\vec q_{x},\vec q_{y},\vec q_{z})$ — and the real dimension is $4$, as $\mathrm{Cl}_{1,1}$ requires. The vacuum idempotent $\tilde\Pi_{\mathrm{id},++}=e_{t}-\tilde\Pi_{\mathrm{id},--}$ lies in the same subalgebra, since $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_{t}-i\vec u_{\mathrm r})$, and the vacuum expectation $\langle\tilde Q\rangle_{t}=2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde Q)$ is an $\mathbb{R}$-linear functional on it.

### 3. The one-mode identity, and why the higher ones are exact

In $\mathcal{A}_{\mathrm{tr}}$ the identity

$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}={:}\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}{:}+\langle\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_{t}\,e_{t},\qquad
{:}\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}{:}=-\tilde\Pi_{\mathrm{id},--},\qquad
\langle\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_{t}=1
$$

holds as an algebra identity, not merely in expectation: the contraction is $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=e_{t}-\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=e_{t}-\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},++}$ with vacuum expectation $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}^{2})=1$, while normal ordering moves the creation operator left and gives $-\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=-\tilde\Pi_{\mathrm{id},--}$; adding back the contraction gives the left-hand side. No induction is needed for the higher identities: the vanishing squares say any word with two adjacent equal letters vanishes, and any alternating word reduces by $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=e_{t}-\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}$ and its reverse to a repeated pair plus a contraction times a shorter word; iterating produces exactly the sum over complete pairings with the fermionic signs, and the vacuum expectation kills the remainder — so the one-mode theorem is the algebraic skeleton of the field theorem, with reduction by anticommutation playing the role of the induction. The elementary contractions are $\langle\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_{t}=1$, $\langle\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\rangle_{t}=0$, and both squares zero, and every $2m$-point one-mode contraction is the signed pairing sum; the four-point table was computed twice, directly as $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde Q_{1}\tilde Q_{2}\tilde Q_{3}\tilde Q_{4})$ in explicit matrices and by the pairing sum, all entries agreeing to machine precision ($1,0,0,0,0,0$), and the single nonvanishing six-point contraction is $\langle(\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+})^{3}\rangle_{t}=\langle\tilde\Pi_{\mathrm{id},++}^{3}\rangle_{t}=1$. Two entries need the sign: for $\langle\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},-+}\rangle$ the pairings $(1,3)(2,4)$ and $(1,4)(2,3)$ carry $-1$ and $+1$, giving $-1+1=0$ in agreement with $\vec\Pi_{\mathrm{nil},+-}^{2}=0$.

### 4. The contraction is the propagator, and the contraction is central

For a field the contraction is the Feynman propagator: on the spinor module the Dirac propagator satisfies $(\mathcal{D}-m)S_{F}(x-y)=\delta^{(4)}(x-y)$, and its biquaternion content is that of the scalar $D_{F}$ — four-momentum space a function of the wave biquaternion $\tilde P_{\Phi}=i(E)e_{t}+\vec p$, with the pole on the mass shell

$$
\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=-m^{2}
$$

in the $ir'_{t}$ coordinate — and the algebra names the axis of the $i\epsilon$ deformation (the $ir'_{t}$ direction of $\mathbb{B}_{\Phi}$) but does not choose its orientation, which is the choice of Feynman contour: the Wick theorem uses the propagator and does not produce it. Within the one-mode truncation the contraction is a central scalar times $e_{t}$ — $\langle\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_{t}=1\in\mathbb{B}_{C}$ — the algebraic shadow of the field statement that a contraction is a $c$-number, which is why the contracted products in the table are scalars; and the mode algebra's contractions are the entries of a positive semidefinite matrix, the covariance of the state.

### 5. The sign is the grading, and the field gap

The relative sign is implemented by the fermion-parity grading

$$
(-1)^{F}=i\vec u_{\mathrm r}=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}=e_{t}-2\tilde\Pi_{\mathrm{id},--}\in\mathcal{A}_{\mathrm{tr}},
$$

Hermitian, squaring to $e_{t}$, with $(-1)^{F}\vec\Pi_{\mathrm{nil},+-}(-1)^{F}=-\vec\Pi_{\mathrm{nil},+-}$ and the same for $\vec\Pi_{\mathrm{nil},-+}$: exchanging two odd operators produces a minus sign, the eigenvalue of $(-1)^{F}$ on the odd sector, since the anticommutator of two odd elements is even and the transposition sign is the image of that parity. For a field the parity operator is the infinite tensor product of one-mode parities (up to a regularisation) and is *not* an element of $\mathbb{B}$, because it acts on the Fock space, a module over $\mathbb{B}$ rather than a subalgebra of it — the same gap the Fock and $S$-matrix articles record; what survives is the $\mathbb{Z}_{2}$ grading of the operator algebra into even and odd parts, exhibited concretely for the one mode the algebra contains. The Dyson series $S=T\exp(-i\int d^{4}r\,\mathcal{H}_{I}(x))$ is contracted by precisely this theorem, its terms being time-ordered products of interaction Hamiltonians; nothing in it requires a biquaternion-specific theorem — the algebra's contribution is the sign, the central-scalar nature of the contraction, and the one-mode exactness.

## What the Article Does Not Claim

- It does not re-derive the field theorem, which is standard and cited; and it does not claim the algebra produces the propagator — only its wave biquaternion and the axis of the $i\epsilon$ deformation, not the orientation of the contour.
- It does not claim $(-1)^{F}$ is an algebra element for a field: it is an infinite tensor product acting on the module.
- It does not claim the one-mode identity extends beyond the scalar and single-fermion-mode columns: at a rung with an index every contraction is that rung's two-point function and the index is kept.
- It does not settle whether the one-mode contraction algebra being a *real* form of $\mathbb{B}$ has consequences for Majorana fields.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the coordinates in which the article's objects are printed.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. The field Wick theorem reduces time-ordered products to signed sums over complete pairings of propagators, and its sign is the parity of the pairing permutation.
2. For one fermionic mode the theorem becomes an exact algebra identity, because the nilpotent generators terminate every word at two letters.
3. The mode operators generate the four-real-dimensional real form $\mathcal{A}_{\mathrm{tr}}\cong\mathrm{Cl}_{1,1}\cong M_{2}(\mathbb{R})$, in which the vacuum idempotent also lies.
4. The contraction is a central scalar equal to one, the algebraic shadow of a $c$-number propagator whose pole sits on the mass shell.
5. The fermionic sign is the parity element $(-1)^{F}=i\vec u_{\mathrm r}$ of that subalgebra, which for a field becomes an infinite product outside the algebra.

## One-Sentence Version

Inside the four-real-dimensional real form of the biquaternion algebra generated by one fermionic mode, Wick's theorem is an exact operator identity with a central scalar contraction, and the fermionic sign is the algebra's own parity element.

## What This Simplification Omits

- The introduction's summary of contributions, the detailed inductive proof of the field theorem, the full contraction table with the alternative notation, the discussion of the S-matrix article's role, the section separating established results from interpretation, the open questions, the summary, the summary of notation, and the further reading.

Kept: the standard theorem with both displays and the sign formula; the two normal-ordering requirements and the anticommute-past-the-idempotent picture; the subalgebra derivation with the six product relations, the closure check at $10^{-16}$, the real-form reading and the vacuum functional; the exact identity with both proofs, the elementary contractions, the four-point agreement and the six-point value with the sign discussion; the propagator with the mass-shell condition and the $i\epsilon$ orientation caveat, and the central-scalar reading; the grading element with its anticommutation; and the field gap with the Dyson series.
