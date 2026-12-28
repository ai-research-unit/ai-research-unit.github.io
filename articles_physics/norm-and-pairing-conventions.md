# __Norm and Pairing Conventions__

----> <a href="../articles_physics_simplified/norm-and-pairing-conventions_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

These are the conventions of the norms and of the pairings. The norm of a form is the form at its two equal arguments, so the four norms are fixed with the four forms; the article assumes the products and the forms of *Product and Form Conventions* and the base of *Algebra and Element Conventions*.

The order follows the reading. The four norms are named by one letter each, with two arities; the qualified words regular and degenerate are fixed; the unitary convention fixes what norm one means in each layer and separates it from the star-unitary condition. The polar word follows, with its four factors and its domain, the two norms it is read against, the four objects called a boost, the four-momentum, the trace and the normalised state, and the three pairings with their non-nested domains.

The article states conventions only; the existence and uniqueness of the word are proved in *The Complete Polar Decomposition of an N-Regular Biquaternion*, and the pairings in *The Complete Polar Decomposition of an N-Regular Biquaternion*.

No contravariant index appears in this article, and none appears anywhere in the series. The one metric is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$; a metric that is the identity raises nothing, so a raised index would name the same index twice. Every coefficient is written low, every contraction is written as a sum with the weight $\sum_{\imath}\varepsilon_{\imath}$, and no letter carries a raised spacetime index, in a display, in a table or in a definition.

## The Four Algebraic Norms and the Unitary Convention

The definition of a norm. The norm of a form is that form read at its two equal arguments,

$$
\mathrm{Norm}(\tilde{Q}) = \mathrm{Form}(\tilde{Q},\tilde{Q}) ,
$$

and the convention is one of **notation, not of substance**: the pair is the form and the norm of the statement at hand, and the four forms above and the four norms below are its instances.

Bars around a complex element are the ordinary complex modulus. For $Q=q+iq'$,

$$
\lvert Q\rvert=\sqrt{Q\bar Q}=\sqrt{q^2+q'{}^2},
$$

a real and non-negative number. The bars are the modulus and not a bracket of the layer: the algebraic norms keep their bracket, $\langle Q\rangle=Q^2$ and $\langle Q\rangle_{*}=Q\bar Q$. The same bars apply to a complex coefficient of a biquaternion, $\lvert Q_{\imath}\rvert=\sqrt{q_{\imath}^2+{q'_{\imath}}^2}$; over $\mathbb{C}$ the square of the modulus is the Hermitian norm, $\lvert Q\rvert^2=\langle Q\rangle_{*}$.

The argument of a complex element is written $\arg Q_t$. For $Q_t\neq0$ it is the angle of the polar form, the register angle $\theta_{\mathrm{pha}}=\arg Q_t$,

$$
Q_t=\lvert Q_t\rvert\,e^{i\theta_{\mathrm{pha}}},
$$

defined modulo $2\pi$; the angle is real because it is an argument, and the branch is stated where the argument is used, and the principal argument in $(-\pi,\pi]$ is written $\operatorname{Arg}Q_t$. The same letter applies to a complex coefficient of a biquaternion, $\arg Q_{\imath}$, with $\lvert Q_{\imath}\rvert$ the modulus above.

**The four algebraic norms.** Each pair gives one norm, the diagonal of its form. **One bracket, two arities:** the bracket names the form when it carries two arguments and the algebraic norm when it carries one, so the plain bracket is the form $\langle\tilde{Q}_1,\tilde{Q}_2\rangle = \mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ and the norm $\langle\tilde{Q}\rangle = \langle\tilde{Q},\tilde{Q}\rangle$, and the same holds for the Hermitian, the quaternionic and the Krein. Read with one argument, the value lies in $\mathbb{C}$ for the two bilinear norms and in $\mathbb{R}$ for the two sesquilinear norms, because a sesquilinear form has a real diagonal. The quaternionic norm has a second spelling, as the central element $\tilde{Q}\tilde{Q}^{\natural}=\langle\tilde{Q}\rangle_{\natural}e_t$; an article that writes $\langle\tilde{Q}\rangle_{\natural}=c\,e_t$ uses that spelling, with $\langle\tilde{Q}\rangle_{\natural}$ still the scalar coefficient $c$, and the two spellings name one value. The four names are those of the four forms with *norm* in place of *form*:

| bracket | form | letter | algebraic norm | value | realified inertia | role |
|---|---|---|---|---|---|---|
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle=\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ | plain | $P$ | $Q_t^2-Q_x^2-Q_y^2-Q_z^2$ | $\mathbb{C}$ | $(4,4)$ | complex cone |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}=\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$ | quaternionic | $N$ | $Q_t^2+Q_x^2+Q_y^2+Q_z^2$ | $\mathbb{C}$ | $(4,4)$ | multiplicative; zero-divisor cone |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}=\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$ | Hermitian | $H$ | $\lvert Q_t\rvert^2+\lvert Q_x\rvert^2+\lvert Q_y\rvert^2+\lvert Q_z\rvert^2$ | $\mathbb{R}$ | $(8,0)$ | definite; topology |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural*}=\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2^{*})$ | Krein | $\mathrm{Kr}$ | $\lvert Q_t\rvert^2-\lvert Q_x\rvert^2-\lvert Q_y\rvert^2-\lvert Q_z\rvert^2$ | $\mathbb{R}$ | $(2,6)$ | indefinite |

**One letter, two arities.** The four also carry one letter each, $P$ for the plain, $N$ for the quaternionic, $H$ for the Hermitian and $\mathrm{Kr}$ for the Krein, the letter naming the form with two arguments and the algebraic norm with one: $P(\tilde{Q}_1,\tilde{Q}_2)$ is the plain form and $P(\tilde{Q})$ the plain norm, and the same holds for the other three. The plain norm is written $P$ and not $B$, because $B$ is the complex modulus of the vector part, $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$. The letters and the four qualified notions of a regular and a degenerate biquaternion are those of *The Table of the Four Algebraic Norms*, §*The Qualified Letter Conditions*.

The quaternionic norm is the determinant in the $2\times2$ image and is the multiplicative one, vanishing exactly on the zero-divisor cone; the Hermitian norm is the definite one and carries the topology. The inertia column is that of the realified form on the eight real parameters; on the material sector the restrictions are those stated above. Read on one argument the four are the plain norm, the Hermitian norm, the quaternionic norm and the Krein norm. The other sense of the word, the **topological norm**, is the square root of the definite one, $\lVert\tilde{Q}\rVert = \bigl(\langle\tilde{Q}\rangle_{*}\bigr)^{1/2}$, written with the bars and ruled on in §*The Four Algebraic Norms and the Unitary Convention*; the article of that norm is *The Norm Defined by a Form*. The four products, their forms and their norms go together, one to a row:

| Product | Form | Letter | Norm |
|---|---|---|---|
| the general plain bilinear | $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | $P$ | the plain norm $\langle\tilde{Q}\rangle$ |
| the general quaternionic bilinear | $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | $N$ | the quaternionic norm $\langle\tilde{Q}\rangle_{\natural}$ |
| the general plain sesquilinear | $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | $H$ | the Hermitian norm $\langle\tilde{Q}\rangle_{*}$ |
| the general quaternionic sesquilinear | $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural*}$ | $\mathrm{Kr}$ | the Krein norm $\langle\tilde{Q}\rangle_{\natural*}$ |

The base bar is the square root of the Hermitian norm. Of the four norms one is real and non-negative on every element, the Hermitian norm $H(\tilde{Q})=\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$ of inertia $(8,0)$. Its root is the base norm of the corpus:

$$
\lVert\tilde{Q}\rVert=\bigl(\langle\tilde{Q}\rangle_{*}\bigr)^{1/2}=\Bigl(\sum_{\imath}\lvert Q_{\imath}\rvert^{2}\Bigr)^{1/2}.
$$

The bars are not a fifth object beside the four. They are the Hermitian norm under a root, and the other three never take them: the plain and the quaternionic norms are complex, $P(e_t+(1+i)\vec e_x)=1-2i$ and $N(e_t+(1+i)\vec e_x)=1+2i$, and the Krein norm takes both signs, $\mathrm{Kr}(e_t+\vec e_x)=0$ and $\mathrm{Kr}(\vec e_x+\vec e_y+\vec e_z)=-3$. A root of such a value is not a norm.

The base bar carries no label. The root is unique among the four, so a label on an element would separate nothing that a reader could confuse, and $\lVert\tilde{Q}\rVert$ is written bare. A label stands on the bar only for a norm that is **not** this one, and the corpus keeps four of them: the nuclear norm $\lVert A\rVert_{\mathrm{nuc}}$, the spectral norm $\lVert f\rVert_{\mathrm{sp}}$, the sup norm $\lVert f\rVert_{\mathrm{sup}}$ and the operator norm $\lVert A\rVert_{\mathrm{op}}$. The last is the one a physical article needs, because there the bare bar is the Hermitian root and the operator norm would otherwise have no spelling.

A matrix or an operator takes the bracket, not the bar. For $\mathsf M\in M_n(\mathbb{C})$ the Hermitian form is the trace form, $\langle\mathsf M_1,\mathsf M_2\rangle_{*}=\operatorname{tr}(\mathsf M_1^{*}\mathsf M_2)$, and the norm written on it is the same object as the bar:

$$
\langle\mathsf M\rangle_{*}^{1/2}=\bigl(\operatorname{tr}(\mathsf M^{*}\mathsf M)\bigr)^{1/2}.
$$

The two spellings differ by the normalisation of the scalar part, $\mathrm{Sc}=\tfrac12\operatorname{tr}$ on the $2\times2$ image, so

$$
\langle\mathsf M_2(\tilde Q)\rangle_{*}=2\langle\tilde Q\rangle_{*},\qquad \lVert\mathsf M_2(\tilde Q)\rVert=\sqrt2\,\lVert\tilde Q\rVert .
$$

This factor is the dimension of the carrier and nothing else. It is the reason the matrix norm is written with the bracket: the bar belongs to the element, where the scalar part is the one half of the trace.

The qualified regular and the qualified degenerate. For a letter $Ξ$ of the four, a biquaternion is **$Ξ$-regular** when $Ξ(\tilde{Q})\neq0$ and **$Ξ$-degenerate** when $Ξ(\tilde{Q})=0$. Only $N$ decides invertibility: $\{N=0\}$ is the origin together with the zero divisors, so N-Regular is the group of invertibles and N-Null the non-invertibles. $P$-degenerate and $\mathrm{Kr}$-degenerate contain units, $P(e_t+\vec e_x)=\mathrm{Kr}(e_t+\vec e_x)=0$ with $N(e_t+\vec e_x)=2$, and $H$-degenerate is the origin alone. The unqualified *Radial* is the spectral one, $B^{2}\neq0$, of *The Spectrum of a Biquaternion*, so the letter is never omitted when the norm bit is meant.

### The Unitary Convention

The convention is the unit-element convention, and the heading keeps its old name because the corpus cites it by that name. The glyphs $U$, $\tilde u$ and $\tilde U$, in the three cases of the case rule, mark an element of **norm one**; for the biquaternion algebra that norm is $N$ and only $N$. It does not mark a $*$-unitary element: the $*$-unitary condition is a different condition, stated at the end of the section.

A unit element carries its own glyph, the **$u$** in the two cases, beside the root $\tilde{Ζ}$, the idempotent $\tilde Q_{\mathrm{id}}$ and the nilpotent $\tilde q_{\mathrm{nil}}$, as in the mathematical corpus (§*The Unitary Convention* of *Norm and Unitary Conventions*): the letter $u$ is reserved for a unit element, and a general element is $\tilde q$ or $\tilde Q$. **The exponential is written $\exp(\cdot)$**, never $e^{\cdot}$, the letter $e$ being the base $e_t,\vec e_x,\vec e_y,\vec e_z$.

"Norm one" is fixed layer by layer. The glyph names no set by itself. The layers used in the physics are these, and the norm of each is the one in the table:

| Layer | Glyph | The norm | The condition | The norm-one elements |
|---|---|---|---|---|
| $\mathbb{C}$ | $U$ | $\lvert Q\rvert=(Q\bar Q)^{1/2}$, the modulus | $\lvert Q\rvert=1$ | $\mathrm{U}(1)=S^{1}$ |
| $\mathbb{H}$, quaternion | $\tilde u$ | $\langle\tilde q\rangle_{\natural}=\tilde q\tilde q^{\natural}$ | $\langle\tilde q\rangle_{\natural}=1$ | $Sp(1)=S^{3}=\mathrm{SU}(2)$ |
| $\mathbb{H}_{\mathrm{spl}}$, split-quaternion | $\tilde u$ | $\langle\tilde q\rangle_{\natural}$ | $\langle\tilde q\rangle_{\natural}=1$ | $\mathrm{SL}_{2}(\mathbb{R})$ |
| $\mathbb{B}$, biquaternion | $\tilde U$ | $\langle\tilde Q\rangle_{\natural}$ and no other | $\langle\tilde Q\rangle_{\natural}=e_t$ | $\mathbb{B}^{\times}_{1}\cong\mathrm{SL}(2,\mathbb{C})$ |

The real, split-complex, dual, reduced-biquaternion and split-biquaternion layers are tabulated in *Norm and Unitary Conventions*, §*The Unitary Convention*. In the quaternion layer the level set is $Sp(1)=\{\tilde u\in\mathbb{H}:\tilde u\tilde u^{\natural}=e_t\}=S^{3}=\mathrm{SU}(2)$, and **the rotors are these elements**: an orientation rotor, of norm $e_t$, is a unit real quaternion and is written $\tilde u$.

For the biquaternion layer the norm is $N$ and no other. The glyph $\tilde U$ is the $N$-norm-one element,

$$
\mathbb{B}^{\times}_{1}=\{\tilde Q:\langle\tilde Q\rangle_{\natural}=e_t\}\cong\mathrm{SL}(2,\mathbb{C}),
$$

and the other three norms of the layer are not unit-element conditions. Their level sets are named for completeness and carry no glyph:

| Letter | Norm | The level set | What it is | Defines $\tilde U$ |
|---|---|---|---|---|
| $P$ | $\langle\tilde Q\rangle$ | $Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}=e_t$ | the complex hyperboloid of the plain norm | no |
| $N$ | $\langle\tilde Q\rangle_{\natural}$ | $Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=e_t$ | $\mathbb{B}^{\times}_{1}$, the norm-one units | yes |
| $H$ | $\langle\tilde Q\rangle_{*}$ | $\lvert Q_t\rvert^{2}+\lvert Q_x\rvert^{2}+\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2}=1$ | the unit sphere of the Hermitian norm | no |
| $\mathrm{Kr}$ | $\langle\tilde Q\rangle_{\natural*}$ | $\lvert Q_t\rvert^{2}-\lvert Q_x\rvert^{2}-\lvert Q_y\rvert^{2}-\lvert Q_z\rvert^{2}=1$ | the indefinite level set of the Krein norm | no |

Only $N$ decides invertibility, which is the reason it is the norm of the glyph: $\{N=0\}$ is the origin together with the zero divisors, while the other three degenerate sets contain units. The phrase "the norm in view" belongs to the polar decompositions, where the author names the norm in the text and takes its level set; it is not a licence to read one glyph under four norms.

$*$-Unitary is not norm one. The $*$-unitary group is

$$
\mathrm{U}(\mathbb{B})=\{\tilde Q:\tilde Q^{*}\tilde Q=e_t\}\cong\mathrm{U}(2)=S^{1}\cdot S^{3},
$$

of real dimension four, written upright because it is a group. Its elements are $*$-unitary elements, not unit elements, and the two conditions are independent:

- neither set contains the other: $\mathrm{U}(2)\cap\mathrm{SL}(2,\mathbb{C})=\mathrm{SU}(2)=S^{3}$, the unit quaternions;
- the Hermitian level set $\{H=1\}$ contains $\mathrm{U}(2)$ strictly, since it is the unit sphere of $\mathbb{R}^{8}$ of dimension seven and $\mathrm{U}(2)$ has dimension four;
- the $N$-norm-one set $\mathbb{B}^{\times}_{1}$ does not contain $\mathrm{U}(2)$, because $\mathrm{U}(2)\not\subset\mathrm{SL}(2,\mathbb{C})$.

A boost is a unit element and is not $*$-unitary: $\tilde U_{\Psi,\mathrm b}$ is $N$-norm one and $\tilde U_{\Psi,\mathrm b}^{*}\tilde U_{\Psi,\mathrm b}\neq e_t$. A $*$-unitary element whose norm is not one is $*$-unitary and is not an invertible element. The glyph asserts the first and never the second; an article that needs a $*$-unitary element states $\tilde Q^{*}\tilde Q=e_t$ on it.

The norm and the group condition exist only where their involution does: the bar alone over $\mathbb{C}$ and the split-complex numbers, the quaternion sign alone over $\mathbb{H}$ and the split-quaternions, all four marks over $\mathbb{B}$ and the split-biquaternions.

The case rule splits the glyph, as for the elements: $\tilde U$ in the biquaternion and split-biquaternion layers, $\tilde u$ in the quaternion and split-quaternion ones, $U$ in the complex, split-complex, dual and reduced biquaternion ones. The pure case carries the arrow, $\vec u$ and $\vec U$.

The coordinates carry the letter of the unit element: in $\mathbb{B}$ it is $\tilde U = U_te_t + U_x\vec e_x + U_y\vec e_y + U_z\vec e_z$ with $U_{\imath} = u_{\imath} + iu'_{\imath}$ and vector part $\vec U = \vec u + i\vec u'$; in $\mathbb{H}$ it is $\tilde u = u_te_t + u_x\vec e_x + u_y\vec e_y + u_z\vec e_z$ with real $u_{\imath}$. A coordinate carries the label of its direction, as the base does: the scalar coordinate is $U_t$ and the vector coordinates are $U_x, U_y, U_z$, and likewise $u_t, u_x, u_y, u_z$ for the quaternion-layer element $\tilde u$; a role label is written in the upright roman where the statement names a role. It is allowed to add subscripts when several unit elements are used, $\tilde U_1, \tilde U_2$.

The letter $u$ names a unit element and nothing else. A velocity, a speed, a Lorentz factor and a rapidity are never written $u$ or $U$: the letter of a motion is $v$, and the four-velocity is the element $\tilde V_{\Phi}$. A $*$-unitary group is written $\mathrm{U}(1)$, $\mathrm{SU}(2)$, $\mathrm{SU}(3)$, and its Lie algebra in Fraktur, $\mathfrak u(1)$, $\mathfrak{su}(2)$, $\mathfrak{su}(3)$.

The boost is a unit element, not a letter. The boost of rapidity $\theta_{\mathrm{rap}}$, its rotor written at the half-angle, along the unit $\vec u_{\mathrm b}$ is
$$
\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}\,e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b},
$$
a Hermitian element of norm one; it carries the glyph $\tilde U$ of every unit element. It is the **frame rotor**; the four-vector factor $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}^{-2}$ is a different object, and §*The Polar Word and the Three Pairings* separates the four objects called a boost. Where an infinitesimal generator is needed it is read from the exponential as the pure element $\tfrac12 i\vec u_{\mathrm b}$, and the Lorentz brackets are written on the pure elements $\tfrac12\vec e_{\imath}$ and $\tfrac12 i\vec e_{\imath}$. No letter $\mathrm{Kr}$ is introduced for the Lorentz boost.

## The Polar Word and the Three Pairings

The series writes one polar word and reads it in three bracketings. The word, its factors and the three readings are fixed here once: the polar-decomposition articles of the *Biquaternions* category prove the statements and the physics articles interpret them, but all of them use these symbols with these meanings.

### The Word and Its Factors

**The domain.** The word exists on the complement of the zero-divisor cone, $\langle\tilde Q\rangle_{\natural}\neq0$, and on no larger set. The existence and uniqueness are those of *The Complete Polar Decomposition of an N-Regular Biquaternion*.

**The word.** Every element off the cone is the ordered product

$$
\tilde Q=\varrho\,\exp(i\theta_{\mathrm{pha}})\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
\qquad \varrho>0,\qquad \theta_{\mathrm{pha}}\in(-\tfrac{\pi}{2},\tfrac{\pi}{2}],\qquad \theta_{\mathrm{rap},w}\ge0,\qquad \theta_{\mathrm{rot}}\in[0,2\pi],
$$

Here $\theta_{\mathrm{pha}}$ is the phase of the polar form: it is the argument of the central complex scalar, a real angle taken modulo a full turn, and the exponential that carries it is $\exp(i\theta_{\mathrm{pha}})$.

with the factors of the table. The order is forced: the scale and the phase are central, the Hermitian positive boost stands on the left of the real rotor, and the rotor is what remains after the Hermitian part is divided out.

| # | factor | glyph | range | type | action on the algebra |
| --- | --- | --- | --- | --- | --- |
| 1 | scale | $\varrho$ | $\varrho>0$ | real central scalar | dilation by $\varrho^2$ |
| 2 | central phase | $\exp(i\theta_{\mathrm{pha}})$ | $\theta_{\mathrm{pha}}\in(-\tfrac{\pi}{2},\tfrac{\pi}{2}]$ | central unit | scalar multiplication |
| 3 | boost | $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap},w})=\cosh\frac{\theta_{\mathrm{rap},w}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rap},w}}{2}\vec u_{\mathrm b}$ | $\theta_{\mathrm{rap},w}\ge0$, $\vec u_{\mathrm b}$ a unit real vector | Hermitian positive, $\det=1$ | congruence $X\mapsto\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap},w})X\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap},w})^{*}$ |
| 4 | rotor | $\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}e_t+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ | $\theta_{\mathrm{rot}}\in[0,2\pi]$, $\vec u_{\mathrm r}$ a unit real vector | real unit quaternion | conjugation $X\mapsto\tilde u_{\mathrm r}X\tilde u_{\mathrm r}^{*}$ |

The word is not the exponential. The four factors are a section of the word map, not of the exponential map; the two coincide only when the exponents commute. The defect is the Baker–Campbell–Hausdorff term, and it is recorded in *The Exponential Word and Its Boundary*.

### The Two Norms of the Word

The modulus is the square root of the **quaternionic** norm, and it is not the square root of the Hermitian norm. The two norms measure different things, and the corpus uses both.

| bracket | name | value | role in the word |
| --- | --- | --- | --- |
| $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$ | quaternionic norm | $Q_t^2+Q_x^2+Q_y^2+Q_z^2$, complex | the modulus, $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{\langle\tilde Q\rangle_{\natural}}$ on the principal branch; multiplicative; vanishing is the cone |
| $\langle\tilde Q\rangle_{*}=\mathrm{Sc}(\tilde Q\tilde Q^{*})$ | Hermitian norm | $\lvert Q_t\rvert^2+\lvert Q_x\rvert^2+\lvert Q_y\rvert^2+\lvert Q_z\rvert^2$, real and non-negative | the total size; it carries the topology and never enters the existence condition of the word |

**Two warnings.** First, a square root of the Hermitian norm is the **topological norm**, not the polar modulus: the polar modulus is complex and the topological norm is real, so the two are not interchangeable. Second, the polar articles write $E^2=\sum_{\imath}\lvert Q_{\imath}\rvert^2$ for the Hermitian norm. That $E$ is not the physical energy: for a four-momentum it is $m^2\cosh 2\theta_{\mathrm{rap}}$ in the notation below, not $m^2\cosh^2\theta_{\mathrm{rap}}$. A formula that needs the energy takes it from the four-momentum, not from this $E^2$.

### The Four Objects Called a Boost

Four different objects carry the word *boost*, and the factor of two between them is the most common error in the corpus. They are separated here once. The kinematic rapidity is $\theta_{\mathrm{rap}}$; the word's parameter is $\theta_{\mathrm{rap},w}$.

| object | glyph | formula | exponent angle | what it is |
| --- | --- | --- | --- | --- |
| frame rotor | $\tilde U_{\Psi,\mathrm b}(\frac{\theta_{\mathrm{rap}}}{2})$ | $\cosh\frac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ | $\frac{\theta_{\mathrm{rap}}}{2}$ | the Lorentz rotor, written at the half-angle; its congruence is the boost of rapidity $\theta_{\mathrm{rap}}$; linear in the spinor |
| four-vector factor | $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}(\frac{\theta_{\mathrm{rap}}}{2})^{-2}$ | $\cosh\theta_{\mathrm{rap}}\,e_t-i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm b}$ | $-\theta_{\mathrm{rap}}$ | the inverse square of the frame rotor; the factor a four-vector element carries |
| generator | $\tfrac12 i\theta_{\mathrm{rap}}\vec u_{\mathrm b}$ | — | — | the Hermitian element whose exponential is $\tilde U_{\Psi,\mathrm b}(\frac{\theta_{\mathrm{rap}}}{2})$ |
| rapidities | $\theta_{\mathrm{rap}},\ \theta_{\mathrm{rap},w}$ | real, $\theta_{\mathrm{rap}}\ge0$ | — | $\theta_{\mathrm{rap}}$ kinematic; $\theta_{\mathrm{rap},w}=2\theta_{\mathrm{rap}}$ for a four-vector element, whose word axis is opposite the frame axis |

The fourth factor of the word, $\tilde u_{\mathrm r}$, is a rotation and not a boost. The word *boost* alone is not a name: a statement must say whether it means the frame rotor, the four-vector factor, the generator or a rapidity. In the word table the letter $\vec u_{\mathrm b}$ names the axis of the word's factor; for a transformation it coincides with the frame axis, and for a four-vector it is opposite it.

**The dictionary.** One parameter, three readings, with $c=1$:

$$
\lvert\vec v\rvert=\tanh\theta_{\mathrm{rap}},\qquad
\gamma=\cosh\theta_{\mathrm{rap}},\qquad
\sinh\theta_{\mathrm{rap}}=\gamma\lvert\vec v\rvert,\qquad
\frac{d\theta_{\mathrm{rap}}}{d\lvert\vec v\rvert}=\gamma^{2},\qquad
\frac{\lvert\vec v\rvert}{v'_t}=\tanh\theta_{\mathrm{rap}} .
$$

The boost is the hyperbolic rotation of the $(t,x)$ plane by arc length $\theta_{\mathrm{rap}}$, so a composition of collinear boosts adds the angles, $\theta_1+\theta_2$, and the velocity-addition formula is the theorem $\tanh(\theta_1+\theta_2)=(\tanh\theta_1+\tanh\theta_2)/(1+\tanh\theta_1\tanh\theta_2)$ rather than the definition. The speed $\lvert\vec v\rvert$, the ratio $\tanh\theta_{\mathrm{rap}}$ and the factor $\gamma$ are readings of the parameter, kept wherever a measured number is printed; the parameter is the rapidity.

**Linear and bilinear.** The frame rotor acts on a spinor by left multiplication, $\xi\mapsto\tilde U_{\Psi,\mathrm b}(\frac{\theta_{\mathrm{rap}}}{2})\xi$, and on a four-vector by the congruence $X\mapsto\tilde U_{\Psi,\mathrm b}(\frac{\theta_{\mathrm{rap}}}{2})X\tilde U_{\Psi,\mathrm b}(\frac{\theta_{\mathrm{rap}}}{2})^{*}$. A four-vector is bilinear in the spinor, so the factor that the four-vector element itself carries is the inverse square, $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}(\frac{\theta_{\mathrm{rap}}}{2})^{-2}=e^{-i\theta_{\mathrm{rap}}\vec u_{\mathrm b}}$: the same boost, read twice. The word stores the boost in the frame rotor and deposits it twice in the four-vector; its parameter is $\theta_{\mathrm{rap},w}=2\theta_{\mathrm{rap}}$.

### The Lorentz Rotor and the Evolution Rotors

The Lorentz rotor is the product of the frame rotor and the real rotor, in that order:

| glyph | name | formula | what it is |
| --- | --- | --- | --- |
| $\tilde U_{\mathrm{lor}}$ | Lorentz rotor | $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r}$, with $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t$ | the product of the boost and the rotor, in that order; the element is a Lorentz rotor and the transformation is its congruence, so a bare boost is a Lorentz rotor as well. The series fixes this order, the factors do not commute, and the decomposition is unique when the boost is positive definite |
| $\tilde u_H$ | evolution rotor | $\exp(-i\theta_{\mathrm{evo}})=\exp(-\frac{\theta_{\mathrm{rat}}}{2}\vec u_R)$ | the same rotor for the evolution inside that frame: axis $\vec u_R$, angle $\theta_{\mathrm{rat}}$ |
| $\tilde U_{\mathrm{int}}$ | Thomas interval rotor | $\tilde U_{\mathrm{int}}=\tilde U_{\vec v+d\vec v}\tilde U_{\vec v}^{-1}$ | the unit-norm biquaternion that carries the rest frame at $r'_t$ to the rest frame at $r'_t+dr'_t$; it takes the glyph of the U family because it is of norm one, and the role label $\mathrm{int}$ fixes it |

**The two polar orders.** The word fixes the Hermitian positive boost on the left, $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$. The opposite word is equally valid and is used where the right polar decomposition is the natural one:
$$
\tilde U_{\mathrm{lor}}=\tilde u_{\mathrm r}B_{\mathrm{right}},
\qquad
B_{\mathrm{right}}=\sqrt{\tilde U_{\mathrm{lor}}{}^{*}\tilde U_{\mathrm{lor}}}=\tilde u_{\mathrm r}^{-1}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}\neq\tilde U_{\Psi,\mathrm b}.

$$

The two words are the left and the right polar decompositions of the same rotor. They share the rotation factor $\tilde u_{\mathrm r}$ and the Wigner angle; they differ in the boost, which has the same rapidity magnitude and the axis $\tilde u_{\mathrm r}^{-1}\vec u_{\mathrm b}\tilde u_{\mathrm r}$. Only the rotation factor and the Wigner angle are independent of the word, so a statement about "the boost factor" must name the word. The symbols $\tilde U_{\Psi,\mathrm b}$ and $B_{\mathrm{right}}$ are not interchangeable when the rotation axis is not parallel to the boost axis.

### The Four-Momentum

Let $\tilde P_{\Phi}=i(E)e_t+\vec p_\Phi$ with $E=m\cosh\theta_{\mathrm{rap}}$ and $\vec p=m\sinh\theta_{\mathrm{rap}}\,\vec u_p$, so that $\theta_{\mathrm{rap}}$ is the kinematic rapidity. Then

$$
\tilde P_{\Phi}=im\,\mathcal B_{\Psi},\qquad \mathcal B_{\Psi}=e^{-i\theta_{\mathrm{rap}}\vec u_p},\qquad \varrho\,e^{i\theta_{\mathrm{pha}}}=im,\qquad \Theta=-i\theta_{\mathrm{rap}},\qquad \vec U=\vec u_p,
$$

with $B=\sqrt{\langle\vec Q,\vec Q\rangle_{\natural}}=\lvert\vec p\rvert$, and the eigenvalues are

$$
\eta_{\pm}=Q_t\pm iB=im\,e^{\pm\theta_{\mathrm{rap}}}=\varrho\,e^{i\theta_{\mathrm{pha}}}\,e^{\pm i\Theta}.
$$

The factor $\mathcal B_{\Psi}=e^{-i\theta_{\mathrm{rap}}\vec u_p}$ is not a phase either, and the eigenvalues just written say so: with $\vec u_p^2=-e_t$ the argument squares to $+\theta_{\mathrm{rap}}^2e_t$, so

$$
\mathcal B_{\Psi}=\cosh\theta_{\mathrm{rap}}\,e_t-i\sinh\theta_{\mathrm{rap}}\,\vec u_p .
$$

Its scalar part is $\cosh\theta_{\mathrm{rap}}$, real and at least one, and the magnitude $e^{\pm\theta_{\mathrm{rap}}}$ of the two eigenvalues is that scalar part read on the axis. The $i$ sits only on the bivector term.

The word's parameter here is $\theta_{\mathrm{rap},w}=2\theta_{\mathrm{rap}}$, and the third factor of the word is $\mathcal B_{\Psi}$, whose axis is $-\vec u_p$. The frame rotor $\tilde U_{\Psi,\mathrm b}(\frac{\theta_{\mathrm{rap}}}{2})$ has the axis $+\vec u_p$.

**Three errors to avoid.** Writing $\Theta=+i\theta_{\mathrm{rap}}$ swaps the two eigenvalues. Writing $\theta_{\mathrm{rap}}$ for the word parameter when the element is a four-vector halves the word's rapidity, because $\theta_{\mathrm{rap},w}=2\theta_{\mathrm{rap}}$. Taking the frame rotor $\tilde U_{\Psi,\mathrm b}(\frac{\theta_{\mathrm{rap}}}{2})$ for the four-vector factor gives $im\,\tilde U_{\Psi,\mathrm b}(\frac{\theta_{\mathrm{rap}}}{2})$, a four-vector of rapidity $\theta_{\mathrm{rap}}$. The Hamilton axis $\vec U=\vec Q/B$ points along the momentum; the word's axis in $\mathcal B_{\Psi}$ points opposite it, because $\mathcal B_{\Psi}=e^{-i\theta_{\mathrm{rap}}\vec u_p}$ is a boost of rapidity $\theta_{\mathrm{rap}}$ about $-\vec u_p$.

### The Trace and the Normalised State

The trace in this series is read on the $2\times2$ image,

$$
\operatorname{tr}\mathsf M_2(\tilde Q)=2\,\mathrm{Sc}\,\tilde Q=2Q_t.
$$

The word *trace* is used for the trace of a carrier named in the sentence: the matrix image in this series, or a cyclic functional on the algebra, $\tau(xy)=\tau(yx)$; the carrier is named and the factor is its dimension. An element is read in $\mathrm{Sc}$, a module in its pairing, and *traceless* on an element is written *scalar-free*. An operator is never called traceless, and no representing matrix is fixed for it; a rank-two tensor keeps the word, because its components form a matrix and the sentence names the tensor. The factor $2$ is forced by $\mathsf M_2(e_t)=I_2$ and cannot be divided out. It cancels in every ratio, and the Born weight is a ratio:

$$
p=\frac{\langle\tilde{Ϛ}_{\Psi},\tilde H_\Psi\rangle_{*}}{\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}}=\frac{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi)}{2\,\mathrm{Sc}\tilde{Ϛ}_{\Psi}},
\qquad 2\,\mathrm{Sc}\tilde{Ϛ}_{\Psi}=1\iff\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12 .
$$

A normalised state therefore has matrix trace one; the factor $2$ belongs in the definition of the trace and cancels in the probability. Dropping it from the trace or inserting it in the ratio are the two opposite mistakes.

The determinant and the norm. The companion rule holds here. A determinant is the multiplicative norm of the algebra, the matrix determinant its standard carrier, and the determinant of the $2\times2$ image is the quaternionic norm at exponent $1$,

$$
\det\mathsf M_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2},
$$

so an element is read in $\langle\cdot\rangle_{\natural}$, the norm of which the determinant of the image is the carrier statement, exactly as it is read in $\mathrm{Sc}$. The exponent one is the multiplicity of the image, where the trace's factor is $2$, because a product of eigenvalues needs no dimension count. The word *determinant* is written where the carrier is named in the sentence: the metric, a Jacobian, a symbol matrix, a transfer matrix, a mass matrix, a fluctuation operator. The functional determinant of a path integral is a different object, the regularised eigenvalue product defined by zeta regularisation. The condition $\langle\tilde Q\rangle_{\natural}=0$ is the zero-divisor cone, and the corpus names it as a norm condition.

**The pairing formula.** The ratio is called the *pairing formula* in the exercises and in the summaries: two elements in, one normalised number out, with the star on the second slot. It is the Born weight written as a pairing, and it carries no trace word, because neither slot is a matrix. Where a table says *pairing formula*, this ratio is meant.

### The Domains of the Three Pairings

The three pairings are three bracketings of the same word, and their domains differ. The table records the condition for the **factorisation** and the condition for the **construction**, which are not the same statement.

| pairing | factorisation | factorisation exists | construction exists | witness of failure |
| --- | --- | --- | --- | --- |
| word | $\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | $\langle\tilde Q\rangle_{\natural}\neq0$ | same | any element of the cone |
| quaternion | $\tilde q\,e^{i\theta_{\mathrm{rap}}}$ | $\langle\tilde Q\rangle_{\natural}\neq0$ | $\tilde q_r\neq0$ (on this domain) | $i\vec e_x+i\vec e_y$: $\langle\tilde Q\rangle_{\natural}=-2$ but $\tilde q_r=0$ |
| Hamilton | $\varrho\,e^{i\theta_{\mathrm{pha}}}\,e^{\vec U\Theta}$ | $\langle\tilde Q\rangle_{\natural}\neq0$ and $\langle\vec Q,\vec Q\rangle_{\natural}\neq0$ | same | $e_t+\vec e_x+i\vec e_y$: $\langle\tilde Q\rangle_{\natural}=1$ but $\langle\vec Q,\vec Q\rangle_{\natural}=0$ |
| Cartan | $\tilde Q_H\tilde Q_0$ | $\langle\tilde Q\rangle_{\natural}\neq0$ | same | $e_t+i\vec e_x$: on the cone; the generalized form gives a partial isometry |

The domains are not nested. The quaternion construction fails at $\tilde q_r=0$; the Hamilton pairing fails when the vector part is null; the Cartan pairing is the widest and is total off the cone. The generalized polar decomposition extends the Cartan pairing to the cone with a partial isometry, and it is *The Polar Decomposition of a Biquaternion*.

The tangent equation on the domain of the word. The equation $\tan\theta_{\mathrm{rap}}=\tilde q_r^{-1}\tilde q_i$ fails to have a real solution in exactly one case, when $\tilde q_r^{-1}\tilde q_i$ is a unit pure quaternion. That case forces $\langle\tilde Q\rangle_{\natural}=0$: writing $\tilde q_i=\tilde q_rT$ with $T$ a unit pure quaternion makes the real inner product of $\tilde q_r$ and $\tilde q_i$ vanish and their norms equal, so the difference of the squared norms and the cross term both vanish. On the complement of the cone, therefore, the construction exists exactly when $\tilde q_r\neq0$. The condition $\tilde q_r\neq0$ alone is not sufficient on the whole algebra: $e_t+i\vec e_x$ has $\tilde q_r=e_t$ and lies on the cone, where the word does not exist. The article's "exactly" is correct on the word's domain; its claim that the set $\{\tilde q_r\neq0\}$ lies inside that domain is not.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

Each form has a norm, and each norm takes one letter, $P$, $N$, $H$ or $\mathrm{Kr}$, used with two arguments for the form and with one for the norm. N-Regular and degenerate are qualified by the letter, because only the $N$ pair gives the unit partition, and the unqualified word Radial is the spectral one. Norm one is fixed layer by layer by the unitary convention, and for the biquaternion layer it is $N$ and no other; the star-unitary condition is a different condition, and only $N$ decides invertibility. The letter $u$ names a unit element and nothing else.

The polar word is $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ on the complement of the zero-divisor cone. It is a section of the word map, not of the exponential. The modulus is the square root of the quaternionic norm, not of the Hermitian one; the Hermitian norm is the topological norm and never enters the existence condition. Four objects carry the word *boost*, and the factor of two between the frame rotor and the four-vector factor is the most common error in the corpus; for a four-momentum $\varrho\,e^{i\theta_{\mathrm{pha}}}=im$, $\Theta=-i\theta_{\mathrm{rap}}$ and the word parameter is $\theta_{\mathrm{rap},w}=2\theta_{\mathrm{rap}}$.

The trace of the $2\times2$ image is $2\,\mathrm{Sc}\tilde Q=2Q_t$, and the factor two is forced and cancels in the Born ratio; a normalised state has normalised. The three pairings are three bracketings of one word, and their domains are not nested: the quaternion construction can fail where the word exists, the Hamilton pairing can fail where both exist, and the Cartan pairing is the widest off the cone.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $P$, $N$, $H$, $\mathrm{Kr}$ | The four norms, the diagonals of the plain, quaternionic, Hermitian and Krein forms |
| $N(\tilde Q)=\tilde Q\tilde Q^{\natural}$ | The biquaternion norm, the multiplicative one; its zero set is the zero-divisor cone |
| $H(\tilde Q)=\mathrm{Sc}(\tilde Q\tilde Q^{*})$ | The Hermitian norm, real and non-negative |
| $\lVert\tilde Q\rVert$ | The base norm, the square root of the Hermitian norm; bare on an element, and replaced by $\langle\mathsf M\rangle_*^{1/2}$ on a matrix |
| $Ξ$-regular, $Ξ$-degenerate | $Ξ(\tilde Q)\neq0$ and $Ξ(\tilde Q)=0$; only the $N$ pair is the unit partition |
| $\varrho\,e^{i\theta_{\mathrm{pha}}},\Theta,\vec U,B$ | The Hamilton data of the complete polar decomposition; $\varrho\,e^{i\theta_{\mathrm{pha}}}=im$, $\Theta=-i\theta_{\mathrm{rap}}$, $\vec U=\vec u_p$, $B=\lvert\vec p\rvert$ for a four-momentum |
| $\theta_{\mathrm{rap}}$, $\theta_{\mathrm{rap},w}$ | The kinematic rapidity and the word parameter, $\theta_{\mathrm{rap},w}=2\theta_{\mathrm{rap}}$ for a four-vector |
| $\tilde U_{\Psi,\mathrm b}$, $\mathcal B_{\Psi}$ | The frame rotor and the four-vector factor $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}^{-2}$ |
| $\tilde U_{\mathrm{lor}}$, $\tilde u_H$, $\tilde U_{\mathrm{int}}$ | The Lorentz rotor $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, its opposite polar order $\tilde U_{\mathrm{lor}}=\tilde u_{\mathrm r}B_{\mathrm{right}}$, the evolution rotor $\tilde u_H$ and the Thomas interval rotor $\tilde U_{\mathrm{int}}$ |
| $p=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi)/2\,\mathrm{Sc}\tilde{Ϛ}_{\Psi}$ | The Born weight, a ratio in which the factor two cancels |

## Further Reading

- [Conventions in the Biquaternion Universe](algebra-and-element-conventions.html), for the algebra and the element glyphs.
- [Conventions of the Products and the Forms](product-and-form-conventions.html), for the four forms whose diagonals are these norms.
- [Conventions of the Matrix Models](matrix-representations-conventions.html), for the $2\times2$ image whose trace is used here.
- [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html), for the domains and the proofs.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the existence and uniqueness of the word.
