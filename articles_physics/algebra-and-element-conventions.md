# __Algebra and Element Conventions__

----> <a href="../articles_physics_simplified/algebra-and-element-conventions_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A framework built on a non-standard algebra, and on a non-standard choice of which part of it counts as "real", is a framework in which a reader will repeatedly find things that look wrong and are not. Two examples fix the idea. The series takes the anti-Hermitian subspace as the material sector, where the more familiar convention would take the Hermitian one. And the series' d'Alembertian carries a sign opposite to the one used in the articles on Weyl spinors. In both cases it is the "correction" that is the error.

This article opens the conventions of the series. It states the conventions of the base: the algebra and its basis, the units, the element and its coefficients, the remarkable subspaces and the conjugations. The conventions of the products and the forms, of the norms and the pairings, of the special elements, of the frames, of the matrix models, of the operators and the calculus, of the indices and the notation, and of the physical units and the common elements are carried by the eight companion articles of the category, in that order, and the reserved letters by the last of the nine, *Reserved Letters Conventions*. The split follows the dependency order and introduces no new convention: each article states what it needs and cites the one before it, and together they hold what one article held before.

It states conventions only: the proofs, the properties and the physical interpretations of the objects it names belong to the articles cited beside them. It is meant to be read before any other article is edited, and its reader is anyone writing or revising an article of the series, for whom the conventions are load-bearing — a change that looks local, a sign or a factor of $i$, generally propagates into a dozen dependent articles.

The word *metric* has one meaning in the series, and there is one metric. It is the **unit metric** $\delta_{\imath\jmath}=(1,1,1,1)$: diagonal, all four coefficients $+1$, the matrix of the interval $\sum_{\imath} Q_{\imath}^2$. A frame carries a coordinate, not a metric. The minus of the material sector is not a metric: it is the square of the $i$ in $Q_t=i q'_t$, $i^2=-1$, made once on the time slot. The Clifford tool is a translation of the algebra and never a reason to change it. The biquaternion norm and the four forms are set out in *Comparison of the Four Products, Their Forms and Their Halves* and *The Table of the Four Algebraic Norms*.

One warning applies throughout. A convention recorded here is not a claim that the alternative is wrong. Several of these choices are freely made where either choice would be defensible; they are conventions, not theorems. What is not free is *consistency*: once a convention is fixed, the dependent articles inherit it, and a change to it is a change to all of them. Where a convention is instead forced — where the alternative leads to a demonstrable contradiction — the article says so explicitly, and that distinction is the difference between a convention and a result.

No contravariant index appears in this article, and none appears anywhere in the series. The one metric is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$; a metric that is the identity raises nothing, so a raised index would name the same index twice. Every coefficient is written low, every contraction is written as a sum with the weight $\sum_{\imath}\varepsilon_{\imath}$, and no letter carries a raised spacetime index, in a display, in a table or in a definition.

## The Algebra and Its Basis

The framework is set in the **biquaternion algebra**

$$
\mathbb{B} = \mathbb{C} \otimes_\mathbb{R} \mathbb{H},
$$

the complexification of the quaternions. Every element is written in the basis

$$
\tilde{Q} = Q_t e_t + Q_x \vec e_x + Q_y \vec e_y + Q_z \vec e_z,
$$

where $e_t = 1$ and $\vec e_x, \vec e_y, \vec e_z$ are the quaternion units,

$$
\vec e_x^2 = \vec e_y^2 = \vec e_z^2 = -e_t, \qquad \vec e_x \vec e_y = -\vec e_y \vec e_x = \vec e_z,
$$

and the four coefficients $Q_{\imath}$ are **complex** numbers. The scalar imaginary, denoted $i$, is the complex unit of the complexification:

$$
i^2 = -1.
$$

Everything that follows turns on how each complex coefficient is split, so the split is fixed here, at the outset. Writing every coefficient as a real part plus $i$ times a real part,

$$
Q_t = q_t + iq'_t, \qquad Q_x = q_x + iq'_x, \qquad Q_y = q_y + iq'_y, \qquad Q_z = q_z + iq'_z, \qquad q_{\imath}, q'_{\imath} \in \mathbb{R},
$$

replaces the four complex coefficients of the point by **eight real parameters**: $q_{\imath}$ is the real part of $Q_{\imath}$, the coefficient of $e_{\imath}$, and $q'_{\imath}$ its imaginary part, the coefficient of $ie_{\imath}$, so the prime marks the parameter that carries the $i$. **The prime stays on the parameter letter and the slot goes into the subscript**: the coefficient is written $q'_t$, never the old $t'$ written as a superscript on the slot, because the prime qualifies the parameter and not the slot. The four coefficients are lengths and no factor stands on any of them: the temporal slot is a length like the three spatial ones, so $q_t$ and $q'_t$ are lengths, and $Q_x, Q_y, Q_z$ are read the same way.

The eight parameters are generic, and their physical readings are these, stated once: the informational time is $q_t=h_t$, the material time is $q'_t=r'_t$, the material space is $q_{\imath}=r_{\imath}$ and the informational space is $q'_{\imath}=h'_{\imath}$. As a real vector space $\mathbb{B}$ is eight-dimensional, and the remarkable subspaces below are what the eight parameters are grouped into. The full set of parametrisations, and the two conventions they embody, are in *The Elements and their Coefficients* and *Remarkable Subspaces* below; nothing in them changes the split stated here.

One structural fact governs the whole series, so it is worth isolating. The scalar unit $i$ is central: it commutes with every element of $\mathbb{B}$, because it belongs to the $\mathbb{C}$ factor of the tensor product, while the quaternion units belong to the $\mathbb{H}$ factor. Multiplication by a *central* phase $\exp(i\theta_{\mathrm{pha}})$ therefore commutes with every operator constructed from the algebra — in particular with the biquaternionic gradient $\tilde\nabla_\Phi$ — and this is why the central phase is the algebra's natural continuous symmetry. The articles on Noether's theorem and on minimal coupling rest on it.

The central phase is carried by the first coordinate. The phase is the angle $\theta_{\mathrm{cen}}$, carried by the unit complex number $\exp(i\theta_{\mathrm{cen}})$ multiplying $e_t$, and it acts on an element by left multiplication, $\tilde Q\mapsto\exp(i\theta_{\mathrm{cen}})e_t\tilde Q=\exp(i\theta_{\mathrm{cen}})\tilde Q$. On the coefficients this is $Q_t\mapsto\exp(i\theta_{\mathrm{cen}})Q_t$ and, with the same factor, $Q_x\mapsto\exp(i\theta_{\mathrm{cen}})Q_x$, $Q_y\mapsto\exp(i\theta_{\mathrm{cen}})Q_y$, $Q_z\mapsto\exp(i\theta_{\mathrm{cen}})Q_z$. The first line is the definition: the phase acts on $Q_t$, the coefficient of $e_t$, the first coordinate of the element, and there it rotates the two parameters $q_t$ and $q'_t$ of the centre $\mathbb{B}_{C}=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$. The other three coordinates follow, with the same factor, because the multiplication is $\mathbb{C}$-linear and $e_t$ is the unit. The action is therefore fixed by its value on one coordinate, and there is no second choice to make. The element carries one complex structure, $J=L_{ie_t}$, of which the phase is the exponential, $\exp(i\theta_{\mathrm{cen}})e_t=\exp(i\theta_{\mathrm{cen}} J)$; a second complex structure exists in the double $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{B}_{\mathbb{R}}$ and in no element of $\mathbb{B}$. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

A statement about the phase is a statement about the first coordinate and its forced extension. It is never a statement about one summand of a decomposition of the carrier. The words *on one half*, *on the other half* and *on both halves* are not written of the phase, because the element is not a sum of halves.

The split is not written on the element. No definition, no field and no carrier is written "in $S_+(\vec u)\oplus S_-(\vec u)$". Each coefficient splits as $Q_{\imath}=q_{\imath}+iq'_{\imath}$, so the coefficient split has two halves: the quaternion subspace $\mathbb{B}_{H}$, carried by $e_t,\vec e_x,\vec e_y,\vec e_z$, and the antiquaternion subspace $\mathbb{B}_{iH}$, carried by $ie_t,i\vec e_x,i\vec e_y,i\vec e_z$. The word *halves* is reserved for those two. A decomposition of the algebra into two minimal left ideals is **the polarization**, it is a point of the projective line of directions, and the two carriers it selects are **the two planes**. The two planes are not halves, they are not fixed, and they are named with the direction that defines them: a sentence that needs them says *the two planes at $\vec u$*, and a sentence that wants a decomposition without a direction has none.

The split is also a split of roles, and the two roles belong to the two factors of the tensor product and cannot be exchanged. The central unit $i$ is the scalar imaginary: it is what enters the phase $\exp(i\theta_{\mathrm{act}})$, and it multiplies a whole element from inside the centre. The three units $\vec e_x,\vec e_y,\vec e_z$ are the vector directions: they are the relativistic and rotational structure, and they enter through the quaternion factor. A central scalar and a vector direction are different kinds of object — one commutes with everything, the other rotates — so no product of the four general products may read $i$ through the quaternion direction or an invertible element through the scalar one. The mirror statement, that the two conjugations act on the two factors separately, is the subject of *The Four General Products: Composition, Probability, Causality and the Indefinite Form*.

The angle is $\theta_{\mathrm{act}}$, the real action over $\frac{1}{2\pi}$: real by construction.

The opposite algebra is written with three letters. The opposite of the biquaternion algebra, with the product reversed, is $\mathbb{B}_{\mathrm{opp}}$, with $a\cdot_{\mathrm{opp}}b=ba$; the same three-letter superscript is used for any algebra, $A_{\mathrm{opp}}$.

The opposite algebra is a mark of an algebra, and never of an operator. The superscript $\mathrm{opp}$ belongs to algebras and to the spaces built on them: $\mathbb{B}_{\mathrm{opp}}$, $A_{\mathrm{opp}}$, $M_n(D)_{\mathrm{opp}}$, a module of one of them. Written on an element it means the same element read in that algebra, $e_{\mathrm{opp},\jmath}$, which is how the tensor factor is named in $\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}_{\mathrm{opp}}$ and in the two-sided operators $T_{\imath\jmath}$ built on it; the element is not thereby an operator, and the mark says nothing about a side. An operator is named by its own letter, $L_{\tilde Q}$, $R_{\tilde Q}$, $L_{\tilde Q_1}R_{\tilde Q_2}$, and carries no $\mathrm{opp}$. The token is fixed for algebras in *Index and Notation Conventions*, §*The Labels*, which states the same rule from the other side: $\mathbb{B}_{\mathrm{opp}}$ is never an operator.

The named objects of the source disciplines are written as roman words when their letter is taken. The letter $L$ is the left multiplication and the letter $R$ the right multiplication, so the four symbols of the neighbouring disciplines that would otherwise be read for them carry the roman word: $\mathrm{Ric}_{\imath\jmath}$ and $\mathrm{Ric}$ for the Ricci tensor and its trace, $\mathrm{Riem}_{\imath\jmath\rho\sigma}$ for the Riemann tensor, $\mathrm{Lag}$ for the Lagrangian and its derivative, and $\mathrm{lor}$ for the Lorentz rotor and for anything labelled by the Lorentz action. A two-letter or three-letter roman glyph is admitted on exactly the rule stated above, that it separates two things a reader would otherwise take for one another: $R_{\imath\jmath}$ and $R_{\mathrm{axf},e_{\jmath}}$ differ by one letter, and so do $L$ the Lagrangian and $L_{\mathrm{axf},e_{\imath}}$ the operator.

The rank decides between the two curvature words. A four-index object is $\mathrm{Riem}$ and a two-index one is $\mathrm{Ric}$. The trace over a pair takes both its indices with it, so a contraction is written with the two-index word, $\delta_{\rho\sigma}\mathrm{Riem}_{\imath\rho\jmath\sigma}=\mathrm{Ric}_{\imath\jmath}$; where the trace is the point of the display it is left index by index, as in $\delta_{\imath\jmath}\mathrm{Riem}_{\alpha\imath\alpha\jmath}$, and the result is read as the scalar $\mathrm{Ric}$. The Lagrangian and its density keep their two letters. The mechanical or point Lagrangian is $\mathrm{Lag}$ and the field density is $\mathcal{L}$, so a line that relates them reads $\mathrm{Lag}=\int d^3r\,\mathcal{L}$; the calligraphic letter is available because the multiplication operator has taken the roman one. The roman word is never a mark on a biquaternion; it names an object of the algebra's applications.

As a complex algebra $\mathbb{B}$ is isomorphic to the full matrix algebra,

$$
\boxed{\;\mathbb{B} \cong M_2(\mathbb{C})\;},
$$

and this identification is used constantly. It is fixed by a single isomorphism, written $\mathsf{M}_2$; its four basis images, and the rule that neither the factor $i$ nor the sign is a free choice, are stated in *Matrix Representations Conventions*, §*The $2\times2$ Pauli Representation*, and the development of the representation — the general element, the remarkable subspaces as matrices, the conjugations, the trace and the determinant — is in the companion article *The Element and Operator Representations*. Its two **carrier spaces**, the two minimal left ideals in this display, are two copies of the spinor module $S$ — a copy index, not a chirality. Chirality is the side on which an operator multiplies, and one basis operator realises it: the fifth basis operator, whose eigenspaces in this display are $S$ and $S_{\mathrm{c}}$. Three different objects are called a copy index in the corpus and only the last is gauged: this carrier copy (inert under every generator); a multiplicity (an inert label on a multiplet above the stage); and the weak index, the two-valued slot of the stage doublet $\Delta_R\in(\mathbf4,\mathbf1,\mathbf2)$, one value a doublet of $\mathrm{SU}(2)_L$ and the other of $\mathrm{SU}(2)_R$. Hypercharge takes a rung subscript where the two rungs could collide: $Y_{\mathrm{stage}}=\tfrac12(B-L)$ at the stage and $Y_{\mathrm{interval}}=T_{3R}+\tfrac12(B-L)$ in the interval. A bare $Y$ is the Standard Model hypercharge $Y_{\mathrm{interval}}$, used in the Standard-Model-only articles where only one rung exists; in the primordial-model articles the subscript is written. The label needs no basis operator, and the basis operator is one example of one of its four cases. The spinor module and the mass term a field equation builds on that structure are the subject of *The Free Dirac Equation in Biquaternionic Form*.

## The Base and Its Units

The base is written with the letter $e$, one unit to a direction. The scalar unit is $e_t = 1$ and the three vector units are $\vec e_x, \vec e_y, \vec e_z$; the arrow is the only mark that separates the scalar unit from the vector units. The three vector units are the quaternion units, the series' replacement for Hamilton's $i, j, k$. A general element is written in the base,

$$
\tilde Q = Q_t e_t + Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z = \sum_{\imath\in\{t,x,y,z\}} Q_{\imath} e_{\imath} ,
$$

with $e_{\imath}$ the unit of the direction $\imath$ — the arrowless $e_t$ at ${\imath} = t$ and the arrowed $\vec e_{\imath}$ at $\imath = x, y, z$. The three vector units close on the scalar unit and on one another,

$$
e_t = 1, \qquad \vec e_x^2 = \vec e_y^2 = \vec e_z^2 = -e_t , \qquad \vec e_x \vec e_y = -\vec e_y \vec e_x = \vec e_z ,
$$

and cyclically, the space index running over $k=x,y,z$. The notation is the unit along the axis. A coefficient carries the name of the direction it multiplies, as in $\vec v = v_x\vec e_x + v_y\vec e_y + v_z\vec e_z$ of the vector calculus: $Q_x$ is the coefficient of $\vec e_x$, the label on the unit names the direction and the label on the coefficient names the same direction, so $q_x = x$ reads without ambiguity. **The base letter is $e$ and the unit-element letter is $u$, and the two are never exchanged.** The base units carry $e$, so $e$ is not available for the exponential, which is written $\exp(\cdot)$; a unit element of a layer carries the glyph of the unit element, $\tilde u$ or $\tilde Q$ (§*The Unitary Convention*).

The replacement of Hamilton's $i, j, k$ by the base rests on three reasons:

- The letters $i$ and $j$ are already taken. Hamilton's $i, j, k$ collides with the complex $i$, kept for the central imaginary, and with the hyperbolic unit $j$, so a vector unit written with either letter would be misread.
- The base names the directions of spacetime. The labels $t, x, y, z$ name the four directions of spacetime, so the base states the physics directly, and $e_{\imath}$ remains an acceptable notation in mathematics, the unit along the axis $\imath$.
- The base spends no digit. The labels carry no digit, so every digit stays free to count the generic objects: $Q_1, Q_2$, $\tilde Q_1, \tilde Q_2$ and $\tilde q_1, \tilde q_2$.

## The Elements and their Coefficients

The case and the tilde of the glyph are fixed first, and the element is written after. A generic element is written so that the glyph alone identifies its algebra, two features being read together: the **case** separates a real scalar from a complex one, and a **tilde** marks the quaternionic factor. **The generic element belongs to the Q family and to no other letter**: $\tilde q$ is the quaternion or split-quaternion element, $\tilde Q$ the biquaternion or split-biquaternion one, in every layer of the quaternion family. A letter outside the family is never generic: it names an object, or an element bound at the point of use. The generic element is never $\tilde A$, $\tilde B$ or $\tilde C$: a family of generic elements is $\tilde Q_1,\tilde Q_2,\tilde Q_3$, as in $L_{\tilde Q_1}L_{\tilde Q_2}=L_{\tilde Q_1\tilde Q_2}$, because $\tilde A$ is the four-potential, $\tilde B$ the magnetic biquaternion, and $\tilde C$ the Majorana mode and the curvature.

The generic field belongs to the $\xi$ family. A field is not an element, so it takes its own letter and the same two features decide its form. The case carries the coefficient: $\xi$ is real and $Ξ$ is complex. Every field is this letter, and each named field below is the letter with a caret that names its role. The tilde carries the vector part: $\xi$ is a scalar at each point, and the field whose value carries a vector part takes the tilde, $\tilde\xi$ in the quaternion layer and $\tilde{Ξ}$ in the biquaternion one. A field that stays in the centre carries no vector part and therefore takes no tilde, whatever unit its central value is written with. The four forms are one letter and one field.

| form | what it is | where |
|---|---|---|
| $\xi$ | a real scalar field | the central coefficient when it is real |
| $Ξ$ | a complex scalar field | the central coefficient when it is complex, the majuscule following the case rule |
| $\tilde\xi$ | a field whose value is a quaternion | the central case beside a real scalar, the layer $\mathbb{B}_{H}$ |
| $\tilde{Ξ}$ | a field whose value is a biquaternion with a vector part | the general algebra-valued field; the central case takes no tilde and is written $Ξ$, with $Ξ=\xi_{\mathrm{scl}}e_t$ when the central value is displayed |

The majuscule is written as the glyph, not as the command. The upper-case xi is written directly, `Ξ`, U+039E, and the command that prints it, `\Xi`, is not used, so that the majuscule of the field is a glyph of its own at reading speed and never a capital to be resolved against the element $X$. The precedent is the stigma: the majuscule of rho is taken by the four-momentum, so the state is written `Ϛ`, U+03DA, *Reserved Letters Conventions*, §*The State: $Ϛ$*. The minuscule $ξ$ carries its command, `\xi`, since nothing collides with it.

**The two families do not overlap.** $Q$ is the element, a quantity with four coefficients, and $\xi$ is the field, a quantity defined at each point of space-time. An article that needs a field with a vector part writes the tilde, $\tilde{Ξ}$, and an article that needs a number writes the case, $\xi$ or $Ξ$; the central field is the case alone. The field operator, the Grassmann variable and the second state are carets on the same letter, never a second letter. The letter therefore stands once for the field and for every named field: the complex scalar field is $Ξ$, the algebra-valued one $\tilde{Ξ}$, the Dirac field $\tilde{Ξ}$, the field operator $\tilde{Ξ}_{\mathrm{fop}}$, and the case and the tilde alone separate them.

**The tilde marks an element, and nothing else.** A matrix — the image of an element, an array of biquaternions or a triplet matrix — carries no tilde; a tensor is not an element, so its components $T_{\imath\jmath}$ and $T_{k,\imath}$ carry no tilde; a pure element is written with the arrow and no tilde; and the tilde-free reduced layers, such as $\Pi_\pm$ and $Ζ_\pm$, are outside the tilde glyphs. A free element written $\tilde T$ is a defect corrected to the Q family. A base glyph counts every numbered and subscripted variant of it, and no glyph is invented for an operator: the operator takes a label on an existing glyph instead of a letter of its own.

| System | Name | Generic element | Scalar part | Vector part |
|---|---|---|---|---|
| $\mathbb{R}$ | Reals | $q$ | $q$, real | — |
| $\mathbb{C}$ | Complex numbers | $Q = q + iq'$ | $q$, real; $q'$, real | — |
| $\mathbb{C}^2$ | Complex two-dimensional space | $Q = (Q_1, Q_2)$ | $Q_1$, complex; $Q_2$, complex | — |
| $\mathbb{B}_{\mathrm{red}}$ | Reduced biquaternions | $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$ | $Q_t$, complex; $Q_r$, complex | one declared axis $\vec u_{\mathrm r}$ |
| $\mathbb{H}$ | Quaternions | $\tilde q = q_te_t + q_x\vec e_x + q_y\vec e_y + q_z\vec e_z$ | $q_t$, real | $q_x\vec e_x$, $q_y\vec e_y$, $q_z\vec e_z$, real |
| $\mathbb{B}$ | Biquaternions | $\tilde Q = Q_te_t + Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z$ | $Q_t$, complex | $Q_x\vec e_x$, $Q_y\vec e_y$, $Q_z\vec e_z$, complex |

Under this framework, the **vector part** is the part carried by the three vector units $\vec e_x,\vec e_y,\vec e_z$; it exists only in the four quaternionic layers.

The two part columns. The fourth column gives the scalar part — the $\mathbb{C}$ scalar part in $\mathbb{B}$ and $\mathbb{B}_{\mathrm{red}}$ — and the fifth the vector part, each coefficient with its nature. In $\mathbb{C}$ and $\mathbb{C}^2$ there is no vector direction, so both coefficients are scalars of the coefficient field and the vector column is empty; in $\mathbb{B}_{\mathrm{red}}$ a single declared axis $\vec u_{\mathrm r}$ is carried, not the full three-direction vector sector.

The reals come first, written $q$. The reals have no vector part and carry no tilde and no prime: the generic real element is the lower-case $q$, and it is the glyph every coefficient of the layers is a real parameter of — the $q_{\imath}$ of the quaternions, and the real part of $Q_{\imath} = q_{\imath} + iq'_{\imath}$ of the biquaternions.

Several elements of one kind take subscripts. Where a statement needs more than one element of the same kind, each occurrence takes a number: three generic biquaternions are $\tilde Q_1, \tilde Q_2, \tilde Q_3$, two quaternions are $\tilde q_1, \tilde q_2$, and two complex numbers are $Q_1 = q_1 + iq'_1$ and $Q_2 = q_2 + iq'_2$. The number counts the element and never names a direction; a letter names the direction. Every element of a numbered statement is numbered: a bare $\tilde Q$ stands alone, in a statement about one element, and never beside $\tilde Q_1$ or $\tilde Q_2$. The numbers count the elements in the order the statement introduces them, $\tilde Q_1, \tilde Q_2, \tilde Q_3$, and the coefficients follow their element, $Q_{1t}, \vec Q_1$ for $\tilde Q_1$.

The coefficient index is the label of its unit. The four slots are labelled $t,x,y,z$, and a coefficient takes the label of the unit it multiplies: $Q_t$ with $e_t$, and $Q_x,Q_y,Q_z$ with $\vec e_x,\vec e_y,\vec e_z$. A sum over the four runs over those labels,

$$
\tilde Q=\sum_{\imath\in\{t,x,y,z\}}Q_{\imath} e_{\imath},
$$

with $e_t$ at ${\imath}=t$ and $\vec e_{\imath}$ at $\imath=x,y,z$. The same rule reads a quaternion, $\tilde q=\sum_{\imath} q_{\imath} e_{\imath}$. The label names the unit, not the time coordinate: the material time is $r'_t$ and the informational time is $t$.

The coefficient prime marks the slot that carries the $i$. Each complex coefficient is a real part plus $i$ times a real part,

$$
Q_{\imath} = q_{\imath} + iq'_{\imath}, \qquad q_{\imath}, q'_{\imath} \in \mathbb{R}, \qquad \imath \in \{t, x, y, z\},
$$

so $q_{\imath}$ multiplies $e_{\imath}$ and $q'_{\imath}$ multiplies $ie_{\imath}$, the same rule for the four slots:

| Coefficient | Real part | Attached to | Imaginary part | Attached to |
|---|---|---|---|---|
| $Q_t$ | $q_t$ | $e_t$ | $q'_t$ | $ie_t$ |
| $Q_x$ | $q_x$ | $\vec e_x$ | $q'_x$ | $i\vec e_x$ |
| $Q_y$ | $q_y$ | $\vec e_y$ | $q'_y$ | $i\vec e_y$ |
| $Q_z$ | $q_z$ | $\vec e_z$ | $q'_z$ | $i\vec e_z$ |

The element is a scalar part plus, where the layer has one, a vector part. The scalar part is carried by $1$ in $\mathbb{C}$ and $\mathbb{B}_{\mathrm{red}}$ and by $e_t$ in $\mathbb{H}$ and $\mathbb{B}$; the vector part exists in the quaternionic layers alone and carries the arrow, $\tilde Q = Q_te_t + \vec Q$ with $\vec Q = Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z$. In $\mathbb{C}$ the second term $iq'$ is the imaginary part of a single coefficient, and in $\mathbb{B}_{\mathrm{red}}$ the second term $Q_r\vec u_{\mathrm r}$ is its axis part, neither being a three-direction vector part. The reduced biquaternion layer writes $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$, with complex $Q_t$ and $Q_r$; the breve tells it from the complex element $Q$ of the same capital, its algebra $\mathbb{B}_{\mathrm{red}} = \mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ is commutative and has no quaternionic factor, and its declared axis is $\vec u_{\mathrm r}$ with $\vec u_{\mathrm r}^{2} = -1$, $i\vec u_{\mathrm r} = \vec u_{\mathrm r}i$, the hyperbolic product $i\vec u_{\mathrm r}$ having square $+1$, on the basis $1, i, \vec u_{\mathrm r}, i\vec u_{\mathrm r}$.

A point of $\mathbb{C}^2$ and a duo-complex element are different objects on the same four-real-dimensional carrier. **The space** has the point $Q=(Q_1,Q_2)$, with $Q_j=q_j+iq'_j$ and $Q=Q_1e_1+Q_2e_2$ in the standard basis $e_1,e_2$; it carries no product. **The duo-complex algebra** carries a product, with basis $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ and generic element $Q=Q_{++}\Pi_{\mathrm{id},++}+Q_{--}\Pi_{\mathrm{id},--}$, with complex coordinates $Q_{++},Q_{--}$; a numbered element is $Q_{1++}$ or $Q_{2--}$. **The reduced biquaternion algebra** is a different commutative algebra on the same carrier, with declared axis $\vec u_{\mathrm r}$ and generic element $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$. The digits mark space coordinates and basis vectors, the signs $++$ and $--$ mark duo-complex coordinates and the sign-pair corners of the basis, and `t` and `r` mark reduced-biquaternion coefficients.

A pure element carries the arrow. A pure element is one with no scalar part, a vector of its layer, written $\vec q$ or $\vec Q$ without the tilde; the arrow names the vector part of a named element and the element read on its own, the two never stacked (§*The Centre and the Vector Subspace*).

**No hat accents.** The series writes no hatted glyph, on an element of the algebra or anywhere else, and no hatted glyph is inherited from a neighbouring discipline. A unit direction carries the arrow, $\vec u_p$ along the momentum and $\vec e_x$ along the axis. A hat is not available for a new object, and an existing hatted symbol is rewritten without it: the positive polar factor is $\tilde Q_H$, the $*$-unitary polar factor is $\tilde Q_0=\tilde Q_H^{-1}\tilde Q$, and the normalised amplitude is $\tilde Q_{\mathrm n}=\tilde Q_H/\sqrt{2\langle\tilde Q_H,\tilde Q_H\rangle_{*}}$. The mathematical articles write Tate cohomology and profinite completions as $H^n_{\mathrm{Tate}}(G,M)$ and $G_{\mathrm{pf}}$.

The forms and the operators are written on the Q family. Two elements of one statement are $\tilde Q_1$ and $\tilde Q_2$, a third taking the next number. The plain form is $\langle\tilde{Q}_1,\tilde{Q}_2\rangle = \operatorname{Sc}(\tilde{Q}_1\tilde{Q}_2)$, with plain norm $\langle\tilde{Q}\rangle=\langle\tilde{Q},\tilde{Q}\rangle$ and unit $\langle e_t\rangle=1$; the bilinear pairing $2\langle\tilde{Q}_1,\tilde{Q}_2\rangle = 2\,\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ is its $2\times2$ reading, the commutator bracket $[\tilde{Q}_1,\tilde{Q}_2] = \tilde{Q}_1\tilde{Q}_2 - \tilde{Q}_2\tilde{Q}_1$, the general quaternionic bilinear form $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ and the multiplicativity $\langle\tilde{Q}_1\tilde{Q}_2\rangle_{\natural} = \langle\tilde{Q}_1\rangle_{\natural}\,\langle\tilde{Q}_2\rangle_{\natural}$. The argument of an operator, the dummy of an annihilator, the second entry of a bracket and the element a field or a map is applied to carry the same glyph: $L_{\tilde Q_1}(\tilde Q_2) = \tilde Q_1 \bullet \tilde Q_2$, $\{\tilde Q_2 : \tilde Q_1 \star \tilde Q_2 = 0\}$, $[\tilde Q_1, \tilde Q_2]$. The letter $\tilde P_{\Phi}$ is never a generic element; it is the four-momentum, $\tilde P_{\Phi} = m\tilde V_{\Phi}$. In the layers of the biquaternion family the glyph $Q$ belongs to the element and never to an operator: an operator generated by an element carries the structural capital and the element in the subscript, $L_{\tilde Q}$, and an operator that is not the multiplication by an element takes a letter of its own.

A trace is a cyclic linear functional, $\tau(xy)=\tau(yx)$, and the matrix trace is its standard carrier, $\operatorname{tr}X=\sum_iX_{ii}$. An element of $\mathbb{B}$ has a scalar part before any representation is chosen, and the corpus writes it $\mathrm{Sc}\tilde Q$. The number the matrix trace gives is twice that, $2\,\mathrm{Sc}\tilde Q$, and the factor is the dimension of the image. The word *trace* is applied where the carrier is named in the same sentence, and an element is read in $\mathrm{Sc}$: the trace of the $2\times2$ image, the trace of the matrix of components of the stress tensor, the trace of the matrix of the regular representation.

The carrier of a trace is named in the sentence: the element is read in $\mathrm{Sc}$, the operator and the tensor in the matrix that represents them, and the module in its pairing. Three words follow the same rule. *Traceless* has two replacements, one for each kind of carrier. On an element it is written *scalar-free*, because the condition is $\mathrm{Sc}\tilde Q=0$ and it is stated before any matrix is chosen. On an operator, on a Lie algebra, and on the space a connection is valued in it is written *derived*, because the condition is membership in the derived algebra $[\mathfrak g,\mathfrak g]=\operatorname{span}_k\{[X,Y]\}$, the smallest subspace closed under the bracket, which is the image of a derivation: $\operatorname{im}\operatorname{ad}_X=[\mathfrak g,\mathfrak g]$ and, for $M_n(\mathbb C)$, $[\mathfrak g,\mathfrak g]=\ker\operatorname{tr}\cong\mathfrak{sl}_n$ of dimension $n^2-1$. The corpus therefore writes the *derived algebra* $\mathfrak{sl}(2,\mathbb C)_{\mathbb R}=\operatorname{span}_{\mathbb R}\{\vec e_{\imath},i\vec e_{\imath}\}$, the *derived generators*, the *derived directions* and the *derived subspace*, and the adjective belongs to the derivation rather than to a matrix. The word *traceless* survives where a carrier of the other two kinds is named in the same sentence: a matrix, the matrix of components of a rank-two tensor, or the $\gamma$-matrix of a spinor constraint. The pairing that a trace would compute is the *plain pairing* or the *Hermitian pairing*, never a trace pairing. The element reading of a trace is written $2\,\mathrm{Sc}$, and the factor cancels in every ratio, which is why no probability carries it. The full statement, with the factor and the ratios it cancels in, is *Norm and Pairing Conventions*, §*The Trace and the Normalised State*.

**A determinant is the multiplicative norm of the algebra, and the matrix determinant is its standard carrier.** An element carries a norm before any representation is chosen, $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$, and the corpus writes that name and that symbol. The determinant of the $2\times2$ image is the same number at exponent $1$ (no multiplicity), $\det\mathsf M_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$, because the norm is the reduced norm of the image; the exponent is the multiplicity of the carrier, $1$ on the image, $2$ on the regular representation and $4$ on its realification. The corpus writes *the quaternionic norm*, or *the interval* where the physical reading is meant (the table row `the quaternionic norm, the interval` of *The Element and the Conjugations in the Material Sector*, *The Sector Map and Its Exact Parts* and *Energy and Information: Four Conservation Laws from One Identity*), and $\langle\tilde Q\rangle_{\natural}$ for the symbol, and it writes *determinant* wherever the carrier is named in the sentence. The functional determinant of a path integral is a different object, the regularised eigenvalue product defined by zeta regularisation.

The exponent is $1$ here and the trace's factor is $2$, and the asymmetry is the point: a sum of diagonal entries is $n$ times the scalar part, a product of eigenvalues is the norm itself. The null condition follows the same rule. The zero-divisor cone is $\{\langle\tilde Q\rangle_{\natural}=0\}$, the vanishing of the determinant of the $2\times2$ image. The word stays wherever a carrier carries it, and the carrier is named in the same sentence: the determinant of the metric, of a Jacobian, of a symbol matrix, of a transfer matrix, of a mass matrix, of a fluctuation operator. Multiplicativity is what separates this reading from the trace, $\langle\tilde Q_1\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1\rangle_{\natural}\langle\tilde Q_2\rangle_{\natural}$, and it is why the norm survives the congruence that moves the scalar part. The four norms and their ratios are *Norm and Pairing Conventions*, §*The Four Algebraic Norms and the $*$-Unitary Convention*.

The letters of the physical quantities. The glyphs are fixed one to a quantity, so that a reader meets the same letter for the same thing in every article; *Correspondences between the Common Elements of the Material and the Informational Sectors*, *Reserved Letters Conventions* and §*Summary of Notation* below list them.

A logarithm carries the glyph of its element and the subscript $\log$. The logarithm is a solution of the exponential equation in the same algebra, not an object of a new kind, so it carries the glyph of the element and the subscript, and the definition reads $\exp(\tilde Q_{\log}) = \tilde Q$. The glyph is $\tilde Q_{\log}$ in this algebra, $\tilde q_{\log}$ in the quaternion and split-quaternion layers, $\breve Q_{\log}$ in the reduced biquaternions, and $Q_{\log}$ in the complex, split-complex and dual ones. The subscript is a word, so it competes neither with the direction labels, $Q_t$ and $Q_x$, nor with the counts, $Q_1$; a numbered element keeps its number in front of the subscript, $\tilde Q_{1\log}$.

The subscript is dropped when the logarithm is written as an operator, $\log\tilde Q$ or $\operatorname{Log}\tilde Q$. The coordinates of a logarithm follow the coefficient rule: in the complex, split-complex and dual layers, $Q_{\log}=q_{\log}+iq'_{\log}$ has real part $q_{\log}$ and imaginary part $q'_{\log}$, with $j$ in place of $i$ in the split-complex case, and the prime marks the imaginary coordinate alone. The logarithm of a real number is the ordinary real logarithm, written $\log q$; the glyph $q_{\log}$ is the real coordinate of $Q_{\log}$, not the logarithm of $q$.

The scalars that are not elements are the reserved letters, gathered in *Reserved Letters Conventions*: an angle is $\theta$, a scale is $\varrho$, a wave number is $\nu$, a wavelength is $\lambda$, an eigenvalue is $\eta$, the scalar imaginary is $i$, the two sectors are the uppercase $\Phi$ and $\Psi$, the speed of light is $c$, the proper time is $\tau$ and the mass is $m$. Every other scalar takes $\digamma$ with a subscript that names its sense. The element glyphs are reserved in the same article: $Q$ for the generic element, $Ζ$ for the roots, and $\Pi$ for the Peirce-basis units.

**Information-theory state and measurement conventions.** In the Informational Theory on Biquaternions articles the state element is written $\tilde\rho$, with reductions $\tilde\rho_A,\tilde\rho_{AB}$, and its average in an ensemble is $\tilde\rho_{\mathrm{avg}}$; the barred form $\bar\rho$ is not used for the average. We do not use ket–bra conventions: states are positive Hermitian elements, and pure states are rank-one Hermitian idempotents. The state lives in the Hermitian slice $\mathbb{B}_\Psi$ (and in the corresponding tensor-power algebra for registers), not in the spinor module $S=\mathbb{C}^2$: it is a positive Hermitian element $\tilde\rho$ normalised by $2\,\mathrm{Sc}\tilde\rho=1$, and a pure state is a rank-one Hermitian idempotent of that algebra, never a vector or a bracket. A module vector $v\in S$ is only an auxiliary amplitude representative; it is never called the state and is written as a vector, not as a ket. It enters the state through the rank-one image $vv^*/(v^*v)$ in the algebra, which is unchanged by a central phase; a module pairing is written as an ordinary bracket $\langle v,w\rangle$ or $v^*w$, never as a bra–ket. A measurement effect is $\widetilde E_y$ (or $\widetilde E_i$), a POVM is a complete family of such effects, and the idempotent members of a measurement are written $\widetilde Q_{\mathrm{id},j}$. A generic element of a channel, instrument or feedback map stays in the Q family, $\tilde Q$, and the channel and instrument maps carry their own calligraphic letters. The pairing is $2\,\mathrm{Sc}$ throughout; the trace belongs to the named matrix image.

## The Remarkable Subspaces of Biquaternions

The eight real parameters of a general element group into **remarkable subspaces**: the centre, the vector subspace, the two halves of the coefficient split, and the two sectors. Each is cut out by a conjugation:

| Subspace | Defining condition | Dimension over $\mathbb{R}$ |
|---|---|---|
| $\mathbb{B}_{C}$, the centre | $\tilde{Q}^{\natural} = \tilde{Q}$ | $2$ |
| $\mathbb{B}_{V}$, the vector subspace | $\tilde{Q}^{\natural} = -\tilde{Q}$ | $6$ |
| $\mathbb{B}_{H}$, the quaternion subspace | $\bar{\tilde{Q}} = \tilde{Q}$ | $4$ |
| $\mathbb{B}_{iH}$, the antiquaternion subspace | $\bar{\tilde{Q}} = -\tilde{Q}$ | $4$ |
| $\mathbb{B}_{\Psi}$, the Hermitian subspace | $\tilde{Q}^{*} = \tilde{Q}$ | $4$ |
| $\mathbb{B}_{\Phi}$, the anti-Hermitian subspace | $\tilde{Q}^{\flat} = \tilde{Q}$ | $4$ |

### The Basis, the Parameters and the Coordinates

There is one alphabet, and it is the Q family. The parameters are the coordinates, so the dictionary that once mapped one set of letters onto another is not restated: it is deleted. The slot names the coordinate, the prime marks the half of the coefficient that carries the $i$, and no conversion stands between the length coordinate and the second: the coordinate is the time. The eight real parameters are therefore read as

$$
(q_t,\ q_x,\ q_y,\ q_z) \quad \text{and} \quad (q'_t,\ q'_x,\ q'_y,\ q'_z),
$$

the unprimed set the real halves and the primed set the imaginary halves, with the four coefficients $Q_t = q_t+iq'_t$, $Q_x = q_x+iq'_x$, $Q_y = q_y+iq'_y$, $Q_z = q_z+iq'_z$. The physical reading names the same eight and adds no letter of its own: the material temporal coordinate is $q'_t=r'_t$ and the material space is $q_{\imath}=r_{\imath}$; the informational temporal coordinate is $q_t=h_t$ and the informational space is $q'_{\imath}=h'_{\imath}$. All eight are lengths, and the speed of light is not in the element: no conversion stands between the length coordinate and the second, and where a medium is named its speed is $c=1/\sqrt{\epsilon\mu}$.

| Subspace | Algebraic name | Physical name | Basis | Parameters | Coordinates |
|---|---|---|---|---|---|
| $\mathbb{B}_{C}$ | The centre | Complex time sector | $e_t,\ ie_t$ | $q_t,\ q'_t$ | $q_t,\ i q'_t$ |
| $\mathbb{B}_{V}$ | Vector | Complex space sector | $\vec e_x,\ \vec e_y,\ \vec e_z,\ i\vec e_x,\ i\vec e_y,\ i\vec e_z$ | $q_x,\ q_y,\ q_z,\ q'_x,\ q'_y,\ q'_z$ | $q_x,\ q_y,\ q_z,\ i q'_x,\ i q'_y,\ i q'_z$ |
| $\mathbb{B}_{H}$ | Quaternion | Real sector | $e_t,\ \vec e_x,\ \vec e_y,\ \vec e_z$ | $q_t,\ q_x,\ q_y,\ q_z$ | $q_t,\ q_x,\ q_y,\ q_z$ |
| $\mathbb{B}_{iH}$ | Antiquaternion | Imaginary sector | $ie_t,\ i\vec e_x,\ i\vec e_y,\ i\vec e_z$ | $q'_t,\ q'_x,\ q'_y,\ q'_z$ | $i q'_t,\ i q'_x,\ i q'_y,\ i q'_z$ |
| $\mathbb{B}_{\Psi}$ | Hermitian | Informational sector | $e_t,\ i\vec e_x,\ i\vec e_y,\ i\vec e_z$ | $q_t,\ q'_x,\ q'_y,\ q'_z$ | $q_t,\ i q'_x,\ i q'_y,\ i q'_z$ |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian | Material sector | $ie_t,\ \vec e_x,\ \vec e_y,\ \vec e_z$ | $q'_t,\ q_x,\ q_y,\ q_z$ | $i q'_t,\ q_x,\ q_y,\ q_z$ |

Each subspace carries an algebraic name, taken from the involution that defines it, and a physical name, taken from the role it plays; the companion articles are titled by the physical name.

### The Centre and the Vector Subspace

The algebra is the direct sum

$$
\mathbb{B} = \mathbb{B}_{C} \oplus \mathbb{B}_{V},
$$

the centre with the scalar-free part.

The centre and the vector subspace carry a glyph each. The centre is written with the tilde-free coefficient of $e_t$, $Q_te_t$, a complex scalar times the unit; the vector subspace is written $\vec Q$, the pure element, with the arrow and without the tilde.

A **pure element** is an element with no scalar part. The notion belongs to $\mathbb{H}$ and $\mathbb{B}$ alone: $\mathbb{C}$ has no vector part and $\mathbb{B}_{\mathrm{red}}$ carries one declared axis, their second term being an imaginary or declared-axis part carried by a single coefficient. In $\mathbb{B}$ the scalar part is carried by $e_t$, so a pure element is one whose $e_t$-coefficient vanishes, $\mathrm{Sc}(\tilde{Q}) = Q_t = 0$, and which is carried by the three vector directions alone. The pure elements are exactly the elements of the **vector subspace** $\mathbb{B}_{V}$, the anti-fixed space of quaternion conjugation,

$$
\vec{Q}^{\natural} = -\vec{Q},
$$

of real dimension six; the pure quaternions of the quaternion layer are the vectors of $\mathbb{R}^{3}$.

The glyph drops the tilde and carries the arrow. The tilde marks the quaternionic factor of an element that is read with its scalar part beside its vector part; a pure element is read on its vector part alone, so it is written with the arrow and without the tilde, $\vec q$ in the quaternion layer and $\vec Q$ in the biquaternion layer. The case is unchanged, and the arrow is the only mark: the vector part of a named element and a pure element standing by itself are one object, written with the one glyph, so a pure element is never written with a tilde.

The arrow is reserved for pure elements. Three rules follow from this. First, the arrow marks a pure element and nothing else: an element with a nonzero scalar part is never written with an arrow, whatever its magnitude or its role. Second, a unit element carries the arrow only if it is pure: the unit pure quaternion $\vec u$ and the unit pure biquaternion $\vec U$ carry it, whereas a unit element that has a scalar part — a rotor $\tilde q$ of unit norm, say — carries no arrow, its unit length being carried by the construction that names it. Third, a unit in the direction of an element takes that element as a subscript, written $\vec u_{e}$ as in $\vec u_B$ for the unit along the field $B$; the subscript names the element whose direction is taken, and the arrow on $\vec u$ records that the unit is pure.

| System | Name | Pure element | Pure unit element | Scalar part | Coefficients |
|---|---|---|---|---|---|
| $\mathbb{H}$ | Quaternions | $\vec q = q_x\vec e_x + q_y\vec e_y + q_z\vec e_z$ | $\vec u$ | $q_t = 0$ | Real, $q_{\imath}$ |
| $\mathbb{B}$ | Biquaternions | $\vec{Q} = Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z$ | $\vec U$ | $Q_t = 0$ | Complex, $Q_{\imath} = q_{\imath} + iq'_{\imath}$ |

Three rules are read off the table. A pure element is the vector part of an element read on its own. For $\tilde{Q} = Q_te_t + \vec{Q}$ the vector part $\vec{Q}$ is a pure biquaternion, and for $\tilde q = q_te_t + \vec q$ the vector part $\vec q$ is a pure quaternion; the vector part of a named element and a pure element standing by itself are one object, and the arrow names both. A pure element is anti-fixed by quaternion conjugation, $\vec{Q}^{\natural} = -\vec{Q}$, having no scalar part to be fixed. The arrow marks purity, not magnitude. A pure element is of arbitrary magnitude; a unit pure element — a unit pure quaternion $\vec u$ — carries no second mark, its unit length being carried by the construction.

The pure glyphs. The arrow is laid on the glyph of a special element on the same case rule that governs the layer: the pure root is $\vec{Ζ}$ in the biquaternion layer and $\vec\zeta$ in the quaternion layer, and the pure nilpotent is $\vec Q_{\mathrm{nil}}$ in the biquaternion layer and $\vec q_{\mathrm{nil}}$ in the quaternion layer.

The arrow has priority over the tilde. Where an element is pure, the arrow is written whatever else the element is, and the tilde of a special glyph is dropped: a pure root is $\vec{Ζ}$ and a pure nilpotent is $\vec Q_{\mathrm{nil}}$ (or $\vec\zeta$ and $\vec q_{\mathrm{nil}}$ in the quaternion layer), never $\tilde{Ζ}$ or $\tilde Q_{\mathrm{nil}}$. The tilde belongs to the general element, read with its scalar part beside its vector part, and a pure element has no scalar part to be read against; purity therefore decides the mark. The special conventions that write the root $\tilde{Ζ}$ or the nilpotent $\tilde Q_{\mathrm{nil}}$ name the general element of that class, which need not be pure, and an element that is at once special and pure is written with the arrow and only the arrow.

The two marks are never stacked. The arrow replaces the tilde rather than being laid on it, so no glyph of the corpus carries both: the general element is $\vec Q$ and not an arrowed $\tilde Q$, and an idempotent has no arrowed form at all, and no arrowed idempotent is written. The spin generator is the case that occurs in every formula of the rotation theory: its components are $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$, each a pure element, and the vector they form is $\vec S$, written with the arrow and without the tilde, so that $\vec u\cdot\vec S=u_{\imath}\tilde S_{\Psi,k}$.

The field glyphs. Three objects, three glyphs. The real field is $\vec E$, $\vec H$ and $\vec B=\mu\vec H$, and it is real in every article. The complex combination is $\vec N=\vec E+i\vec B$, with components $N_{\imath}$, and every complex statement about the field is written on it: self-duality is $\vec N=0$, the null condition is $\vec N\cdot\vec N=0$, and the invariants are its self-product. The biquaternion is $\tilde F=i\vec N$. A field that is complex in its own right keeps its plain glyph and is stated in words to be complex, as the complex potential's $\vec E$ and $\vec H$ are; a complexified *field strength* takes the subscript $\mathbb C$, $\tilde F_{\mathbb C}$, as in *The Self-Dual and Anti-Self-Dual Split*. No field glyph carries a tilde.

The arrowed $\vec S$ carries two meanings, separated by scope. In the rotation and spin articles it is the spin generator, with components $\tilde S_{\Psi,k}$. In the electromagnetic articles it is the Poynting flux, $\vec S=\vec E\times\vec H$, and the spin generator does not occur there. No article uses both senses, and where the two would stand together the flux takes the role subscript, $\vec S_{\mathrm P}$.

A pure glyph is given from the quaternions to the biquaternions only, the layers this convention reaches; the commutative layers carry their imaginary part in a single coefficient, $Q = q + iq'$.

### The Quaternion and Antiquaternion Subspaces

The algebra is the direct sum

$$
\mathbb{B} = \mathbb{B}_{H} \oplus \mathbb{B}_{iH},
$$

the quaternion subspace $\mathbb{B}_{H}$, whose elements carry real coefficients throughout, with the antiquaternion subspace $\mathbb{B}_{iH}$, whose elements carry purely imaginary ones: the two are the real and imaginary halves of the algebra. The prime splits the element into the two parts,

$$
\tilde Q = \tilde q + i\tilde q',\qquad
\tilde q = q_t\,e_t + q_x\vec e_x + q_y\vec e_y + q_z\vec e_z \in \mathbb{B}_{H},\qquad
\tilde q' = q'_t\,e_t + q'_x\vec e_x + q'_y\vec e_y + q'_z\vec e_z \in \mathbb{B}_{H}.
$$

The prime marks the second glyph and the split is uniform: $\tilde q$ takes the unprimed parameters and $\tilde q'$ the primed ones.

### The Hermitian and Anti-Hermitian Subspaces

The algebra is the direct sum

$$
\mathbb{B} = \mathbb{B}_{\Psi} \oplus \mathbb{B}_{\Phi},
$$

the Hermitian subspace with the anti-Hermitian one; without qualification, *the sectors* in this series are these two, and the relativistic articles are written in terms of this split. The element splits a second time, across the coefficient slots,

$$
\tilde Q = \tilde Q_\Psi + \tilde Q_\Phi,\qquad
\tilde Q_\Psi = q_t\,e_t + i\bigl(q'_x\vec e_x + q'_y\vec e_y + q'_z\vec e_z\bigr),\qquad
\tilde Q_\Phi = i q'_t\,e_t + q_x\vec e_x + q_y\vec e_y + q_z\vec e_z.
$$

$\tilde Q_\Psi$ is the **informational part**: it takes the real scalar slot with the imaginary vector slots. $\tilde Q_\Phi$ is the **material part**: the imaginary scalar slot with the real vector slots. The primed set therefore holds the material time $q'_t$ and the three informational spaces $q'_{\imath}$; the unprimed set holds the informational time $q_t$ and the three material spaces $q_{\imath}$. The halves are the halves of a general element and carry no physical name of their own; the letters of the physical objects are in §*Three letters for three objects*.

The two letters are reserved for the two sectors. $\Phi$ marks the material sector and $\Psi$ the informational one, and each letter serves twice: as the subscript of the sector itself, $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$, and as the sector label of every glyph whose sector is fixed. No other object in the series may take either letter for any other purpose. Each subscript is the label of the sector its element lives in, since $\tilde R_\Phi\in\mathbb{B}_{\Phi}$ and $\tilde Q_\Psi\in\mathbb{B}_{\Psi}$, so the subscript and the sector cannot drift apart. The capitals are held free for exactly this use, and the rest of the Greek set is in service, so a half named with any other letter would collide with a symbol already in use.

A glyph with a fixed sector carries it first. The sector is the coarsest label, so it stands before the role and the index: $\tilde S_{\Psi,\mathrm{tot},k}$ reads sector, role, index, and $\tilde\Lambda_{\Phi,\mathrm{ret}}$ reads sector, role. The label does not pass into the coefficients, for the reason given below for $\tilde H_\Psi$ and $\tilde R_\Phi$: $\tilde J_\Phi$ keeps the components $J_{\jmath}$. The label is idempotent — for an element already in a sector, $\tfrac12(\tilde Q\pm\tilde Q^{*})$ returns the element itself, so $\tilde P_\Phi=\tilde P$ is a theorem and not a new axiom. A glyph whose sector depends on its value takes no label: $\tilde Q$, $\tilde U$ and $\tilde F$ carry none, and the reader computes the sector from that same line. The mnemonic survives the capital: $\Phi$ opens the word *physics* and $\Psi$ is the letter a quantum state is written with. **The definitions are the authority**: the halves are the $\pm1$ eigenspaces of the Hermitian conjugation,

$$
\tilde Q_\Psi = \tfrac12\bigl(\tilde Q + \tilde{Q}^{*}\bigr) \in \mathbb{B}_{\Psi},\qquad
\tilde Q_\Phi = \tfrac12\bigl(\tilde Q - \tilde{Q}^{*}\bigr) \in \mathbb{B}_{\Phi},
$$

and a reader who does not know the letters computes either half from that line.

Multiplication by the central $i$ exchanges the sectors. It is a real-linear bijection, because $i$ is central and $i^{*}=-i$:

$$
(i\tilde Q)^{*}=-i\,\tilde Q^{*},
\qquad
i\,\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi},
\qquad
i\,\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}.
$$

The two results are the two **readings**, and there are two of them. The **material reading** is the reading of an element of $\mathbb{B}_{\Phi}$; the **informational reading** is the reading of an element of $\mathbb{B}_{\Psi}$. A reading belongs to the element read and not to the writer: the writer chooses which element to form, and the multiplication is the construction of the second one. The **informational reading of a material element** is the element formed in this way, $\tilde Q_\Phi\mapsto i\tilde Q_\Phi\in\mathbb{B}_{\Psi}$, with the opposite orientation $-i\tilde Q_\Phi$; it is the central exchange, not a movement of the material element out of its sector. The word *transfer* is not used for this map.

The element $i\tilde Q$ is a second element and not the same element read twice, and four numbers say so:

$$
2\,\mathrm{Sc}(i\tilde Q)=i\,2\,\mathrm{Sc}\tilde Q,
\qquad
\langle i\tilde Q\rangle_{\natural}=-\langle\tilde Q\rangle_{\natural},
\qquad
\langle i\tilde Q\rangle_{*}=\langle\tilde Q\rangle_{*} .
$$

The multiplication acts on the whole element. It is never applied to one coefficient, and a map that multiplies the time coefficient alone is the Wick coefficient map $W$ of *Interpretation of the Wick Rotation in the Biquaternion Universe*, not this one. It is multiplicative in the sense $i(\tilde Q_1\tilde Q_2)=(i\tilde Q_1)\tilde Q_2=\tilde Q_1(i\tilde Q_2)$, which is what lets it be applied to an equation; it is not an algebra homomorphism, since $(i\tilde Q_1)(i\tilde Q_2)=-\tilde Q_1\tilde Q_2$, and neither sector is a subalgebra.

The direction of the multiplication is fixed by the complex structure of the carrier, $J(\tilde Q)=i\tilde Q$, and its restriction to $\mathbb{B}_{\Phi}$ is the informational reading, $\tilde Q_\Phi\mapsto i\tilde Q_\Phi$. The opposite orientation $-J$ is the same exchange: $i\tilde Q_\Phi$ and $-i\tilde Q_\Phi$ are both Hermitian, have the same eigenprojectors and Born weights, and opposite eigenvalues. Where positivity is wanted, the **positive representative** of a future-timelike material four-vector is $-i\tilde Q_\Phi$, the sign that makes its scalar part positive: for the four-momentum, $i\tilde P_\Phi=-Ee_t+i\vec p_\Phi$ is the informational reading and $-i\tilde P_\Phi=Ee_t-i\vec p_\Phi$ is the positive representative. Where the material element is a generator, the Hermitian representative selected by the generator sign is the informational reading $+i$ times it, $\tilde H_{\Psi,\mathrm{ham}}=i\tilde Q_\Phi$ with $\tilde Q_\Phi=-i\tilde H_{\Psi,\mathrm{ham}}$, and $\tilde S_{\Psi,k}=i(s\vec e_{\imath})$; that representative is the observable in the generator role. A sign in an article names the representative, not a second definition of the exchange. The comparison with the Wick coefficient map is in *Interpretation of the Wick Rotation in the Biquaternion Universe*; the gradient and its slices are in *Operator and Calculus Conventions*.

The glyph of the observable. The observable is $\tilde H_\Psi$, one element of $\mathbb{B}_{\Psi}$ and not the generic half of anything, and its coefficients are the informational letters,

$$
\tilde H_\Psi = h_t\,e_t + i\vec h_\Psi, \qquad \vec h_\Psi = h'_x\vec e_x + h'_y\vec e_y + h'_z\vec e_z ,
$$

with $r'_t$ and $h_t$ the material and informational temporal coordinates, both lengths. Under the unit images of *Matrix Representations Conventions*, §*The $2\times2$ Pauli Representation* ($\mathsf{M}_2(e_t) = I_2$ and the vector units $-i$ times the Pauli matrices $\sigma_1, \sigma_2, \sigma_3$), the matrix image is the general Hermitian $2\times2$ matrix $h_t I_2 + h'_x\sigma_1 + h'_y\sigma_2 + h'_z\sigma_3$ of *The Native Qubit and the Defining Module of the Biquaternion Algebra*. The coefficient of $e_t$ is a length, $h_t$, and it is read as an energy only when $\frac{1}{2\pi}\,c$ is carried in the reading, in the exponent $\exp(-i\theta_{\mathrm{evo}})$ and not in the coefficient.

The angle is $\theta_{\mathrm{evo}}$, the scalar part of $\tilde H_{\Psi,\mathrm{ham}}$ times the interval over $\frac{1}{2\pi}$: the generator is anti-Hermitian, so its scalar part is purely imaginary and the angle is real. The same element is written $\tilde H_{\Psi,\mathrm{ham}}$ when it generates the evolution; $\tilde H_\Psi$ is the element read as an arbitrary observable.

Four letters, and two objects beside the halves. The general biquaternion is $\tilde Q$, and its halves are $\tilde Q_\Psi$ and $\tilde Q_\Phi$. Two particular elements take letters of their own: the material coordinate $\tilde R_\Phi=i r'_t\,e_t+\vec r_\Phi$, one element of $\mathbb{B}_{\Phi}$, and the observable $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$, one element of $\mathbb{B}_{\Psi}$. Neither is the generic half of the other, and neither is added to the other to make a general element. The subscript carries the sector and the letter the glyph: $q$ for $\tilde Q$, $r$ for $\tilde R_\Phi$, $h$ for $\tilde H_\Psi$. Reading a particular element in the generic slots is a dictionary and not an identity: when the element is the coordinate, $q'_t=r'_t$ and $q_{\imath}=r_{\imath}$; when it is the observable, $q_t=h_t$ and $q'_{\imath}=h'_{\imath}$. A bare $h$ without a subscript remains the Planck constant, and $\vec h_\Psi$ stays distinct from the Bloch vector $\vec s_{\Psi}$ of the state $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$.

## The Conjugations

The biquaternion algebra carries three quaternion involution and the anti-Hermitian sign derived from them, all of them used in the series:

| Map | Mark | What it is |
|---|---|---|
| Complex conjugation | $\bar{\cdot}$ | The involution of the base, extended to the element |
| Quaternion conjugation | ${}^{\natural}$ | The intrinsic conjugate: it fixes the scalars and negates the vectors |
| Hermitian conjugation | ${}^{*}$ | The involution of the algebra, $\bar{\cdot}\circ{}^{\natural}$ |
| Anti-Hermitian conjugation | ${}^{\flat} = -{}^{*}$ | The negative of the star |

Which of the marks has a sense depends on the system, since a mark degenerates wherever the structure it conjugates is absent. The examples below fix it system by system.

The complex numbers $\mathbb{C}$. Only the bar has a sense, the algebra carrying a single non-trivial involution:

$$
\bar Q = q - iq' .
$$

The quaternions $\mathbb{H}$. Only the quaternion sign has a sense, the coefficients being real and the conjugation intrinsic to the quaternion factor:

$$
\tilde q^{\natural} = q_te_t - q_x\vec e_x - q_y\vec e_y - q_z\vec e_z .
$$

The biquaternions $\mathbb{B}$. All four have a sense, the bar conjugating the coefficient, which is complex:

$$
\bar{\tilde Q} = \bar Q_te_t + \bar Q_x\vec e_x + \bar Q_y\vec e_y + \bar Q_z\vec e_z, \qquad \tilde Q^{\natural} = Q_te_t - Q_x\vec e_x - Q_y\vec e_y - Q_z\vec e_z,
$$

$$
\tilde Q^{*} = \overline{\tilde Q^{\natural}} = \bar Q_te_t - \bar Q_x\vec e_x - \bar Q_y\vec e_y - \bar Q_z\vec e_z, \qquad \tilde Q^{\flat} = -\tilde Q^{*} .
$$

**The fourth mark is a sign, not a fourth conjugation.** $\flat=-{}^{*}$ is the negative of the star, it reverses products with a twist, $(\tilde Q_1\tilde Q_2)^{\flat}=-\tilde Q_2^{\flat}\tilde Q_1^{\flat}$, and it is an involution of the underlying real space only, not of the ring. Its fixed space is the material sector $\mathbb{B}_{\Phi}$, and the sector split is its work in the series. It is retained for that split, for the bilinear pairings built on it, and for the real-form question of Dirac against Majorana fermions. It is not the mass, and it is not the charge conjugation of the module, the operation defined in *Charge Conjugation and the Division Ring: Charged, Neutral and Truly Neutral Particles in Biquaternionic Form*. Here $\nu_m=m$ is the mass wave number, the inverse of the mass length.

The biquaternion norm. The quaternion sign carries the algebra's **biquaternion norm**,

$$
\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = Q_t^2 + Q_x^2 + Q_y^2 + Q_z^2 ,
$$

used throughout the series and read on the four forms and their norms in *Product and Form Conventions*, §*The Involutions and the Four Forms* and *Norm and Pairing Conventions*, §*The Four Algebraic Norms and the $*$-Unitary Convention*. It is **multiplicative** and complex-valued in general, and it is not an analytic norm; its group of invertibles and its invertibility reading are *Introduction to the Four Strata of N-Regularity and Radiality*, §*The N-Regular Case: The Group of Invertibles*.

Each of the four marks has a fixed space, and each of these is one of the **remarkable subspaces** of the algebra. Which involution defines which subspace, and which of them are anti-fixed, is recorded with the subspaces themselves, in *The Remarkable Subspaces* above.

## Summary

The base conventions are one object read in order. The algebra is $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, with basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$ satisfying $\vec e_{\imath}^2=-e_t$, over complex coefficients; the scalar unit $i$ is central, and multiplication by it is one map whose restrictions are read in *Special Element and Peirce Conventions*. The element is written with its case and its tilde, and its coefficients $Q_{\imath}=q_{\imath}+iq'_{\imath}$ split it into a quaternion part and an antiquaternion part.

The conjugations cut the algebra into the remarkable subspaces, and the subspaces carry the two sector names. Multiplication by $i$ is the bijection between the two sectors, and it fixes the names of the two readings, the material reading on $\mathbb{B}_{\Phi}$ and the informational reading on $\mathbb{B}_{\Psi}$. **There is no dictionary**, because there is nothing to map: the parameters are the coordinates, $(q_t,\ i q'_t)$ on the time slot and $(q_x,q_y,q_z)$ with $(i q'_x,i q'_y,i q'_z)$ on the space slots, and the physical reading names them once, $q_t=h_t$, $q'_t=r'_t$, $q_{\imath}=r_{\imath}$, $q'_{\imath}=h'_{\imath}$. The only conversion in the scheme is $c$, between the length coordinate and the second. The pure elements — those with no scalar part — are written with the arrow and without the tilde, $\vec Q$. A point of $\mathbb{C}^2$ is written $Q=(Q_1,Q_2)$, two complex coordinates with no product; a duo-complex element is $Q=Q_+Q_{++}+Q_-Q_{--}$; and the reduced biquaternion is $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$ on the same carrier, with declared axis $\vec u_{\mathrm r}$ and $\vec u_{\mathrm r}^{2}=-1$.

The angle is real and is one letter: $\theta$, with a subscript naming it, the $i$ of a rotation sitting in the exponential; the central phase is the real argument and the boost is the imaginary one, $i\theta_{\mathrm{rap}}$. The rest of the conventions is in the companion articles — products and forms, norms and pairings, special elements, frames, matrix models, operators and calculus, indices and notation, physical units, and the reserved letters — each stated after the one it depends on.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | The biquaternion algebra, isomorphic to $M_2(\mathbb{C})$ |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Central scalar imaginary, $i^2 = -1$ |
| $\exp(i\theta_{\mathrm{cen}})e_t=\exp(i\theta_{\mathrm{cen}} J)$ | The central phase, carried by the first coordinate $Q_t$ and extended to the four by $\mathbb{C}$-linearity |
| $\theta$, $\varrho$, $\nu$, $\lambda$, $\eta$, $i$, $c$, $\Phi$, $\Psi$, $\tau$, $m$, $\digamma$ | The reserved letters — angle, scale, wave number, wavelength, eigenvalue, scalar imaginary, speed of light, the two sectors, proper time, mass — and the fallback glyph of every other scalar (*Reserved Letters Conventions*) |
| $Q$, $Ζ$, $\Pi$ | The reserved element glyphs — the generic element, the roots, and the Peirce-basis units (*Reserved Letters Conventions*) |
| $J=L_{ie_t}$ | The one complex structure of $\mathbb{B}$, of which the phase is the exponential |
| $S_+(\vec u)\oplus S_-(\vec u)$ | The polarization, the two planes; a frame datum, not a pair of halves |
| $\tilde Q = \tilde q + i\tilde q'$ | The element and its split into a quaternion part and an antiquaternion part |
| $\vec Q$ | The vector part of an element, a pure element when read on its own, $\mathrm{Sc}(\vec Q)=0$ |
| $\vec q$ | A pure element of the quaternion layer, $\vec q=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$; the position is the pure biquaternion $\vec r_\Phi=r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ |
| $\mathbb{B}_{C} = \{Q_t e_t\}$ | Centre subspace, the complex time sector |
| $\mathbb{B}_{V}$ | The vector subspace, the complex space sector, real dimension six |
| $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$ | Real-quaternion and antiquaternion subspaces, the real and imaginary halves |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace, the informational sector |
| $\mathbb{B}_{\Phi} = \{\tilde Q : \tilde Q^\flat=\tilde Q\}$ | Anti-Hermitian subspace, the material sector; $\flat=-{}^{*}$ |
| $i\,\cdot$ | Multiplication by the central $i$, $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$ and $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$; multiplicative in the sense $i(\tilde Q_1\tilde Q_2)=(i\tilde Q_1)\tilde Q_2$ |
| material reading; informational reading | The reading of an element of $\mathbb{B}_{\Phi}$ and the reading of an element of $\mathbb{B}_{\Psi}$; the informational reading of a material element is $i\tilde Q_\Phi\in\mathbb{B}_{\Psi}$, the opposite orientation $-i\tilde Q_\Phi$ giving the same projectors and the opposite sign |
| $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$ | The reduced biquaternion, a commutative algebra on the same carrier with declared axis $\vec u_{\mathrm r}$ |
| $\xi$; $Ξ$ | The generic field, real and complex: $\xi$ a real scalar field, $Ξ$ a complex one, the case following the coefficient, §*The Elements and their Coefficients* |
| $\tilde\xi$; $\tilde{Ξ}$ | The generic field as an element, quaternion layer and biquaternion layer, $\tilde{Ξ}=Ξ e_t$ when central; the caret names the role, `scl` the scalar, `sp` the spinor, `fop` the field operator |
| $\theta_{\mathrm{rap}}$ | The boost's rapidity, the real angle whose imaginary value $i\theta_{\mathrm{rap}}$ is the boost rotor's argument |
| $\theta_{\mathrm{rap}}$ | The element's own rapidity, the same real number read on the four-velocity, the four-momentum or the density, $\gamma=\cosh\theta_{\mathrm{rap}}$ |

## Further Reading

- [Conventions of the Products and the Forms](product-and-form-conventions.html), for the twelve products and the four forms.
- [Conventions of the Norms and the Pairings](norm-and-pairing-conventions.html), for the four norms, the unitary convention, the polar word and the three pairings.
- [Special Element and Peirce Conventions](special-element-and-peirce-conventions.html), for the central map, the root, the idempotent, the nilpotent and spin.
- [Conventions of the Frames](frame-and-metric-conventions.html), for the $\mathbb{B}$ frame, the $\mathbb{B}_{\Phi}$ frame, the Clifford map and the one metric they share.
- [Conventions of the Matrix Models](matrix-representations-conventions.html), for the $2\times2$ isomorphism, the $4\times4$ regular representation and the Clifford structure.
- [Operator and Calculus Conventions](operator-and-calculus-conventions.html), for the operators and for the derivative marks, the gradient and the d'Alembertian.
- [Physics Units and the Original Planck Units](physics-units-and-the-original-planck-units.html), for the SI units and the two writings of the temporal slot.
- [Index and Notation Conventions](index-and-notation-conventions.html), for the two superscript tokens and the rules of the subscripts.
- [Reserved Letters Conventions](reserved-letters-conventions.html), for the letters spent once and the fallback glyph of every other scalar.
- [The Complex Four-Dimensional Space: Results Used in the Biquaternion Algebra](the-complex-four-dimensional-space-results-used-in-the-biquaternion-algebra.html), companion article, for the relations among the subspaces defined here — their coordinate blocks, intersections, spans, gradings and biquaternion norms.
- W. R. Hamilton, *Lectures on Quaternions* (Hodges and Smith, 1853), for the original quaternion algebra and its units.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for idempotents, minimal left ideals and the conjugations of a Clifford algebra.
- F. Reese Harvey, *Spinors and Calibrations* (Academic Press, 1990), for real structures and real forms on Clifford algebras.
