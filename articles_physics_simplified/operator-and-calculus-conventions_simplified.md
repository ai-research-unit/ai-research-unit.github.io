# __Operator and Calculus Conventions (simplified)__

----> <a href="../articles_physics/operator-and-calculus-conventions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** An operator acting by multiplication *is* the element it multiplies by, so its glyph is that element's glyph and no mark is added to say "operator"; the calculus is then the biquaternionic gradient $\tilde\nabla_\Phi$ (the first-order operator on the four material parameters $r'_t,r_x,r_y,r_z$) with its quaternion conjugate $(\tilde\nabla_\Phi)^{\natural}$ and the d'Alembertian $\Box_\Phi=\Delta_\Phi-\partial^{2}/\partial{r'_{t}}^{2}$, and the dynamics of a massive field needs two first-order equations because no single gradient squares to the second-order operator.

The article assumes the algebra base, the twelve products and forms, and the four norms; the matrix models are in the matrix-representations article and the superscripts on operators in the index-and-notation article.

## The Load-Bearing Ideas

### 1. The operator is its element; the marks stay the element's

Every element acts on the algebra: on the left $L_{\tilde Q}$, on the right $R_{\tilde Q}$, or two-sidedly. The glyph of the operator is the glyph of its element, and the marks are read on it as on the element — the tilde marks the quaternionic element read with its scalar part, the short arrow the pure element read on its vector part alone. Neither mark says "operator", and no mark is added to say it.

| Operator | Glyph |
|---|---|
| left multiplication | $L_{\tilde Q_1}(\tilde Q_2)=\tilde Q_1\tilde Q_2$ |
| right multiplication | $R_{\tilde Q_1}(\tilde Q_2)=\tilde Q_2\tilde Q_1$ |
| two-sided | $L_{\tilde Q_4}R_{\tilde Q_1}(\tilde Q_2)=\tilde Q_4\tilde Q_2\tilde Q_1$ |
| two-sided operator | $\mathrm{Sd}_{\tilde Q}=L_{\tilde Q}R_{\tilde Q^{*}}=\mathrm{H}_{\tilde Q}$ |
| inner derivation | $\operatorname{ad}_{\tilde Q_4}(\tilde Q_1)=[\tilde Q_4,\tilde Q_1]$ |
| automorphism | $\operatorname{Ad}_{\tilde Q_4}$ |

The tilde sits in the subscript because it belongs to the element: $L_{\tilde Q}$ is an operator, $\tilde Q$ generates it. The units are written in the subscript, $L_{\mathrm{axf},e_{\imath}}$ and $R_{\mathrm{axf},e_{\imath}}$, and nowhere else — the short form $L_{\imath}$ is not used. In the coefficient basis the right family is read by transposition, $R_{\mathrm{axf},e_{\jmath}}=D(L_{\mathrm{axf},e_{\jmath}})^{\mathsf T}D$ with $D=\operatorname{diag}(1,-1,-1,-1)$; in the Peirce display by the exchange $\mathsf{S}$ of the two mixed Peirce units, $R=\mathsf{S}L^{\mathsf T}\mathsf{S}^{-1}$.

A trace is a cyclic linear functional, $\tau(xy)=\tau(yx)$, and the matrix trace is its standard carrier. An operator is never called traceless: the trace of an operator is the trace of a matrix chosen to represent it, and no matrix is attached to $L_{\tilde Q}$, $R_{\tilde Q}$ or $\operatorname{ad}_X$ by the object itself. The replacement is *derived*: an operator's value lies in the derived algebra $[\mathfrak{g},\mathfrak{g}]=\operatorname{im}\operatorname{ad}$, which for $M_n(\mathbb{C})$ is $\ker\operatorname{tr}\cong\mathfrak{sl}_n$ of dimension $n^{2}-1$; a statement about an operator's trace names the matrix in the same sentence, $\operatorname{tr}L_{\tilde Q}$.

The dagger is the general adjoint of an operator, never of an element: $(L_a)^{\dagger}=L_{a^{*}}$. Several adjoints arise at once — one per form and one per two-sided operator — and the dagger covers them all; it is not a fifth conjugation and belongs to the operators, not the algebra. A dagger on an element is an abuse for the star (Hermitian conjugation) or $\natural$ (quaternion conjugation) according to the conjugation in view. The dagger is added to the glyph and does not replace the element's mark, since the adjoint preserves purity and scalar-part reading. A Kraus operator is an element, not an array: each $\tilde M_{\mathrm{kraus},l}$ in $Ξ(\tilde{Ϛ}_{\Psi})=\sum_{l}\tilde M_{\mathrm{kraus},l}\tilde{Ϛ}_{\Psi}\tilde M_{\mathrm{kraus},l}^{*}$ carries the element's tilde; read as an array it is $\mathsf{M}_2(\tilde M_{\mathrm{kraus},l})$, which carries none. A Fock operator is not an element of the algebra at all.

### 2. The two sides and the renaming theorem

With $L_D\tilde{Ξ}:=D\tilde{Ξ}$ and $R_D\tilde{Ξ}:=\tilde{Ξ}D$ on a field $\tilde{Ξ}\in\mathbb{B}$,

$$
R_D=\natural\circ L_{D^{\natural}}\circ\natural,\qquad L_D=\natural\circ R_{D^{\natural}}\circ\natural,\qquad (\tilde{Ξ}D)^{\natural}=D^{\natural}\tilde{Ξ}^{\natural}.
$$

Three properties of $\natural$ carry it — involutive, $\mathbb{C}$-linear and an anti-automorphism — and the third does the work: the order of a product reverses. An involution preserving the order would identify the two sides; one reversing it exchanges them. So a right action on $\tilde{Ξ}$ is a left action on $\tilde{Ξ}^{\natural}$: the side is not a property of the equation but of the field it is written on.

What it does not say: not that the two operators are equal — on $D=-5e_t+3i\vec e_x$ the arrays $R_D$ and $L_{D^{\natural}}$ differ, and neither may be substituted for the other at sight — only that the solution sets agree after renaming. Where it does not reach: with more than one field the anti-automorphism reverses the whole order, $(\tilde{Ξ}D\xi)^{\natural}=\xi^{\natural}D^{\natural}\tilde{Ξ}^{\natural}$, so the fields exchange places and renaming alone does not move the side (this is why the integration articles carry the superscript $R$ on the derivative); on a column $\tilde{Ξ}\in\mathbb{C}^{4}$ there is no quaternion conjugation, only the antilinear Dirac adjoint; and in a two-sided action $a\tilde{Ξ}b$ conjugating the field destroys what is displayed. The consequence for the corpus: every equation acting on a single biquaternion field is written on the left, and the chiral pair $\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R}$ is complete as written, both acting from the left, with $\natural$ separating them.

### 3. Derivations: subscripts are components, the prime is the imaginary part

Subscripts denote vector components or labels, never partial derivatives as in the PDE convention. Every partial derivative is written explicitly with $\partial$ and its variable named, $\partial/\partial r'_t$ for the fourth slot and $\partial/\partial r_{\imath}$ for a space slot; a parameter is never left under the $\partial$, and no subscript is ever attached to that $\partial$. A subscript on an operator names its degree, place, argument or sector — the chain boundary $\partial_n:C_n\to C_{n-1}$, the covariant gradient $\tilde\nabla_{\mathrm{gco},\Phi}$ — and never a derivative.

No derivative is written with a dot. A total derivative is a fraction with the parameter named, $\frac{d}{dt'}$, $\frac{d}{dh_t}$, $\frac{d}{d\tau}$, $\frac{d}{dt'_{\mathrm{ret}}}$, or inline $d\xi/dt'$; against the material coordinate it is a rate, $d\xi/dr'_t$, since $r'_t=t'$. A higher derivative is $\frac{d^{2}}{d{r'_{t}}^{2}}$ or $\frac{\partial^{2}}{\partial{r'_{t}}^{2}}$, and the derivative binds to its whole argument, so a power stands outside a bracket, $\left(\frac{d\xi}{dr'_t}\right)^{2}$, never $\frac{d\xi^{2}}{dr'_t}$.

The prime marks the imaginary part of a coefficient and nothing else: $r'_{\imath}$ in $R_{\imath}=r_{\imath}+ir'_{\imath}$ is the part carrying the $i$, as $q'_t=r'_t$ in $Q_t=q_t+iq'_t$; on a whole glyph it names the antiquaternion part, $\tilde q'$ in $\tilde Q=\tilde q+i\tilde q'$. It is not a derivative mark, not a frame label, not a source point and not a label of a transformed element — those take a numeric or role subscript, and a derivative is $df/dx$, never $f'$. Labels that are not derivatives: the second Lorentz label $\bar l$, a conjugate spinor index $\bar\alpha$, the conjugate matrix $\bar\Pi$.

No contravariant index is printed anywhere in the series, because the one metric is the identity; a contraction is an explicit sum naming the index and its set, $\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\,\partial/\partial r_{\imath}$, never a repeated index left to the summation convention. A caret marks a power or a name ($e^{\varsigma_{\mathrm{exm}}}$, $\mathrm{Cl}_{i}$, $M_{4,\sigma}$), never a frame slot.

### 4. The gradient, the Laplacian and the d'Alembertian

The two derivative operators of the series are $\tilde\nabla_\Phi$ and $\Box_\Phi$; every other partial derivative is written with $\partial$. Both carry the subscript $\Phi$, the name of the material parameters they differentiate — $r'_t$ and the three real space numbers $r_{\imath}$ — and no derivative glyph stands alone: a derivative mark without the subscript belongs to another subject. The other four real parameters ($h_t$ and $h'_{\imath}$) are never written under a $\partial$.

$$
\tilde\nabla_\Phi=-i\,e_t\frac{\partial}{\partial r'_t}+\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial}{\partial r_{\imath}},\qquad
(\tilde\nabla_\Phi)^{\natural}=-i\,e_t\frac{\partial}{\partial r'_t}-\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial}{\partial r_{\imath}},
$$

$$
\vec\nabla_\Phi=\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial}{\partial r_{\imath}},\qquad
\Delta_\Phi=\sum_{\imath\in\{x,y,z\}}\frac{\partial^{2}}{\partial r_{\imath}^{2}},\qquad
\Box_\Phi:=\langle\tilde\nabla_\Phi\rangle_{\natural}=\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\bigr)=\Delta_\Phi-\frac{\partial^{2}}{\partial{r'_{t}}^{2}}.
$$

The coefficient of the fourth slot is $-i$ and of each space slot $1$; the vector part of the glyph is the three space slots together, which is why it carries the tilde and not the arrow. The sign of $\Box_\Phi$ is the algebra's: the temporal term enters twice with $(-i)^{2}=-1$, each spatial term twice with $\vec e_{\imath}\vec e_{\imath}=-e_t$, and the conjugate factor supplies the opposite sign, so the product is $e_t$ times $\Delta_\Phi-\partial^{2}/\partial{r'_{t}}^{2}$, whose scalar part is that bracket and whose four coefficients are $(-,+,+,+)$. The operator is scalar: it multiplies by $e_t$ and acts coefficient by coefficient, and no article of the series defines a second d'Alembertian. A real field has a purely imaginary time derivative and real space derivatives, and that one fact is what turns the gradient into the Maxwell pair and the chiral pair.

Conjugates are read on the units at fixed parameter: the derivative symbols are held fixed, so $\tilde\nabla_\Phi^{*}=(\tilde\nabla_\Phi)^{\natural}$ term by term, and this fixes the scope of the star without claiming $\partial/\partial r'_t$ is real. A Wick rotation $r'_t\mapsto-i\tau$ is a change of coordinate, not of operator: the four terms are untouched and only the sign of $\partial^{2}/\partial{r'_{t}}^{2}$ in $\Box_\Phi$ moves, and the glyph keeps $\Phi$ in both charts. The low slot spells a distinct operator ($\tilde\nabla_{\mathrm{gco},\Phi}$, and at most one component index after it) and never a number ($\tilde\nabla_\Phi+\kappa$ is written out), a sign or factor ($i\tilde\nabla_\Phi$, $-\Box_\Phi$ are written as they stand), a subspace, a chart or the variable differentiated. A pair of mutual operators is two glyphs, $\vec\nabla_{+}=i\tilde\nabla_\Phi$ and $\vec\nabla_{-}=i(\tilde\nabla_\Phi)^{\natural}$, never one glyph with a plus-or-minus.

One letter, one operator, one subscript: $\Delta_\Phi$ is the spatial Laplacian and nothing else, and there is no chart Laplacian, no subspace Laplacian and no unmarked Laplacian in a derivative sense. A bare capital is an increment — $\Delta t$, $\Delta r'_t$, $\Delta\nu_{\Phi}$, $\Delta S$ — with no subscript and so unreadable as $\Delta_\Phi$; a variation carries the stroke, $\delta\xi$, $\delta S$, as do the Dirac delta $\delta^{(4)}$ and the Kronecker $\delta_{ij}$. A named object that would otherwise take the letter takes a calligraphic letter with a spelling subscript instead ($\mathcal{W}_{\mathrm{dim}}$, $\mathcal{J}_{\mathrm{FP}}$, $\mathcal{M}_{\mathrm{mod}}$, $\mathcal{P}_{\mathrm{PJ}}$ and the like), so the operator and the object stay in different alphabets and no subscript redeems the letter.

### 5. The two first-order equations, and no pair operator

The pair operator is not allowed. No letter gathers the two chiral equations into one object on $\mathbb{B}\oplus\mathbb{B}$ — no $\mathbb{D}$, no two-by-two array, no subscripted glyph. Such a letter hides four statements; its adjoint is a single sign, so it cannot hold an anti-Hermitian derivative term and a Hermitian mass term, and $\mathbb{D}^{\dagger}=-\mathbb{D}$ covers the massless case only; its metric is chosen silently; its signs are invisible because the square reports one scalar for two members; and its carrier is ambiguous, eight complex dimensions or four.

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L},\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R},\qquad
\nu_m=m,
$$

with $\nu_m$ (the mass wave number, the inverse mass length) real, central, commuting with both gradients, and the only term of either line that names the other part. The massless limit is the same two lines at $\nu_m=0$, each then involving one part alone.

Neither gradient squares to the d'Alembertian, and their composition does. $\tilde\nabla_\Phi^{2}$ is not $\Box_\Phi$, because $e_t$ commutes with the three spatial units so the mixed derivatives survive; only $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Box_\Phi$. That is why the massive dynamics needs two lines: one gradient on one field is first order and cannot equal a second-order operator, so no one-field first-order massive equation exists in this algebra; the free equation stays first order, and the mass is what needs the second field. Composing each line with the conjugate of the other gives $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde{Ξ}_{R}=0$ and the same for $\tilde{Ξ}_{L}$: each part obeys the Klein–Gordon equation on its own.

On a plane wave the gradient acts as left multiplication by the wave element, $\tilde\nabla_\Phi\mapsto 2\pi i\tilde\Upsilon_{\Phi}$ with $h\tilde\Upsilon_{\Phi}=\tilde P_{\Phi}=i(E)e_t+\vec p$, so $-h^{2}\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=E^{2}-\lvert\vec p\rvert^{2}=-N$. The symbol is the two lines with $2\pi$ divided out, $i\tilde\Upsilon_{\Phi}w_R=\nu_mw_L$ and $i\tilde\Upsilon_{\Phi}^{\natural}w_L=\nu_mw_R$, whose composition returns $E^{2}-\lvert\vec p\rvert^{2}=m^{2}$ — so the symbol is singular exactly on $N=-m^{2}$ and nowhere else. With $G$ the Green's function, $(\Box_\Phi-4\pi^{2}\nu_m^{2})G=\delta$, the inverse is the pair of kernels $S_L=i(\tilde\nabla_\Phi+2\pi\nu_m)G$ and $S_R=i((\tilde\nabla_\Phi)^{\natural}+2\pi\nu_m)G$, and substitution returns $i\delta$ in each line because the cross terms cancel; the inverse introduces no new object. The two lines are written in the letters $r'_t$ and $r_{\imath}$, and the corpus writes no informational twin of them.

### 6. The transposition of the gradient

A gradient acts on the factor written to its right, $\tilde\nabla_\Phi\tilde Q_1$; the long arrow over the glyph marks the other reading, the operator acting on the factor written to its left, and the arrow points at that factor:

$$
\tilde Q_1\overleftarrow{\tilde\nabla_\Phi}:=-i\frac{\partial\tilde Q_1}{\partial r'_t}e_t+\sum_{\imath\in\{x,y,z\}}\frac{\partial\tilde Q_1}{\partial r_{\imath}}\vec e_{\imath},\qquad
\bigl(\tilde Q_1\overleftarrow{\tilde\nabla_\Phi}\bigr)^{\natural}=(\tilde\nabla_\Phi)^{\natural}\tilde Q_1^{\natural}.
$$

The mark belongs to the operator and not to the field, and it is not the short arrow of the pure part. The integration articles write this object $\vec\nabla_{\Phi,R}$ and use it wherever a derivative has to be moved off a product. It is not a second operator: it is the gradient with its two factors exchanged, and the identity above computes the exchange.

## Five-Sentence Summary

1. An operator acting by multiplication is its element, so its glyph is the element's glyph, the tilde lives in the subscript, no operator is called traceless, and the dagger is the operator's adjoint while the Kraus operator is an element.
2. The renaming theorem $R_D=\natural\circ L_{D^{\natural}}\circ\natural$ makes a right action on a field a left action on its conjugate, exchanging the sides without equating the operators, and it fails where more than one field, a column, or a two-sided action is in play.
3. Derivations name their parameter explicitly with $\partial$ and a full variable, never a dot and never a subscript-as-derivative, and the prime marks only the imaginary part of a coefficient.
4. The gradient $\tilde\nabla_\Phi=-ie_t\partial/\partial r'_t+\sum\vec e_{\imath}\partial/\partial r_{\imath}$ has the conjugate $(\tilde\nabla_\Phi)^{\natural}$, the parts $\vec\nabla_\Phi$ and $\Delta_\Phi$, and the d'Alembertian $\Box_\Phi=\Delta_\Phi-\partial^{2}/\partial{r'_{t}}^{2}$ with coefficients $(-,+,+,+)$, every glyph carrying $\Phi$.
5. The massive dynamics is the two chiral lines with coupling $\nu_m=m$, because only the composition of the gradient with its conjugate is the d'Alembertian, and the symbol is singular exactly on $N=-m^{2}$.

## One-Sentence Version

Operators are their elements with the marks unchanged, the right side is the left side of the conjugate field, and the calculus is one first-order gradient and one d'Alembertian — so a massive field needs two first-order equations whose composition, not whose square, is the second-order operator.

## What This Simplification Omits

- The four product-form-norm readings of the gradient (plain, quaternionic, Hermitian, Krein) with their divergence, gradient and curl clauses, the covariant gradient, and the full wording of the no-pair-operator argument.
- The Summary of Notation, the Further Reading, and the tabulated operator definitions.

Kept: the operator table, the tilde-in-subscript rule, the no-traceless and derived-algebra replacement, the dagger and Kraus rules, the renaming theorem with its three limits, the derivative and prime rules including explicit sums and no raised index, the gradient with its conjugate and the $(-,+,+,+)$ d'Alembertian, the only-delta rule against increments and calligraphic names, the two chiral equations with $\nu_m=m$, $4\pi^{2}\nu_m^{2}$, the $E^{2}-\lvert\vec p\rvert^{2}=m^{2}$ symbol condition, the two kernels, and the transposition identity.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
