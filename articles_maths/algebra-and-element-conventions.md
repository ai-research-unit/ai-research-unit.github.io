# __Algebra and Element Conventions__

## Introduction

This article is the first of the ten conventions articles of the mathematical corpus, and the one that fixes the base: the base and its units, the shape of a generic element and its coefficients, the remarkable subspaces and the conjugations. It assumes nothing beyond the vocabulary of a set, a group and a ring, which it recalls only where a convention depends on it.

It states conventions only. The proofs and the properties of the objects it names belong to the articles cited beside them. A convention recorded here is not a claim that the alternative is wrong: several of these choices are freely made where either choice would be defensible, and what is not free is *consistency*, since every later article inherits them.

The word *metric* has one meaning in the corpus, and there is one metric. It is the **unit metric** $\delta_{\mu\nu}=(1,1,1,1)$: diagonal, all four coefficients $+1$, the matrix of the interval $\sum_\mu Q_\mu^2$. A frame carries a coordinate, not a metric. The minus of the material sector is not a metric: it is the square of the $i$ in $Q_t=iq'_t$, $i^2=-1$, made once on the time slot. The Clifford tool is a translation of the algebra and never a reason to change it.

The nine companion articles carry the rest, in dependency order, each in its own file; *Index and Notation Conventions* holds the map.

The order is the order of dependence. The base is read first; the products come before the forms, the forms before the norms; the special elements follow the base and precede the frames, which precede the representations, whose canonical frame is their Peirce frame; the calculus follows the products and the forms, the operator families follow the calculus; and the indices come last because they index the eight. The table at the end of the article is the index of the glyphs of the whole series.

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

## Groups, Rings and Operations

A group is written multiplicatively by default, with unit $e$ and inverse $x^{-1}$, and additively when it is the underlying group of a ring, with zero $0$ and inverse $-x$. A ring is a triple $(R, +, \cdot)$; a ring need not be commutative and need not have a unit, and the article that introduces it says which conventions it adopts. A field is a commutative ring with $1 \neq 0$ in which every nonzero element is invertible.

A module is written with its scalars on the left unless the article says otherwise, and the side matters as soon as the ring is non-commutative.

Products are written by juxtaposition: $ab$ for the product in a group or an algebra, $fv$ for the action of a scalar on a vector. The **symmetrised (Jordan) product** is written with a bullet, $x \bullet y = \tfrac{1}{2}(xy + yx)$, and the circle $\circ$ is kept for the **composition of maps**, as in $\mathrm{H}_{\tilde Q_1}\circ\mathrm{H}_{\tilde Q_2}$.

## The Base and Its Units

The base is written with the letter $e$, one unit to a direction. The scalar unit is $e_t = 1$ and the three vector units are $\vec e_x, \vec e_y, \vec e_z$; the arrow is the only mark that separates the scalar unit from the vector units.

**The three vector units are the quaternion units, the corpus's replacement for Hamilton's $i, j, k$.** A general element is written in the base,

$$
\tilde Q = Q_t e_t + Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z = \sum_{\mu\in\{t,x,y,z\}} Q_\mu e_\mu ,
$$

with $e_\mu$ the unit of the direction $\mu$. In the quaternion layers the three vector units square to the negative of the scalar unit, $\vec e_k^2 = -e_t$; the split-quaternion layer keeps $\vec e_x^2 = -e_t$ and takes $\vec e_y^2 = \vec e_z^2 = +e_t$ (§*The Conjugations*).

**The notation is the unit along the axis.** A coefficient carries the name of the direction it multiplies: $Q_x$ is the coefficient of $\vec e_x$, the label on the unit names the direction and the label on the coefficient names the same direction, so the coefficient and the unit read without ambiguity.

**The base letter is $e$ and the unit-element letter is $u$, and the two are never exchanged.** The base units carry $e$, so $e$ is not available for the exponential, which is written $\exp(\cdot)$; a unit element of a layer carries the glyph of the unit element, $\tilde u$ or $\tilde Q$ (*Norm and Unitary Conventions*, §*The Unitary Convention*).

**The replacement of Hamilton's $i, j, k$ by the base rests on three reasons:**

- **The letters $i$ and $j$ are already taken.** Hamilton's $i, j, k$ collides with the complex $i$, kept for the central imaginary, and with the hyperbolic unit $j$, so a vector unit written with either letter would be misread.
- **The base names the four directions.** The labels $t, x, y, z$ name the four directions of the base and carry no physical meaning; $e_\mu$ is the unit along the direction $\mu$.
- **The base spends no digit.** The labels carry no digit, so every digit stays free to count the generic objects: $Q_1, Q_2$, $\tilde Q_1, \tilde Q_2$ and $\tilde q_1, \tilde q_2$.

## The Elements and their Coefficients

The case and the tilde of the glyph are fixed first, and the element is written after. A generic element is written so that the glyph alone identifies its algebra, two features being read together: the **case** separates a real scalar from a complex one, and a **tilde** marks the quaternionic factor.

**The generic element of a layer of the algebra belongs to the Q family and to no other letter**: $\tilde q$ is the quaternion or split-quaternion element, $\tilde Q$ the biquaternion or split-biquaternion one, in every layer of the quaternion family. A letter outside the family is never a generic element of the algebra: it names an object, or an element bound at the point of use.

| System | Name | Generic element | Scalar part | Vector part |
|---|---|---|---|---|
| $\mathbf{2}$ | Booleans | $\alpha, \beta, \dots$ | — | — |
| $\mathbb{N}$ | Naturals | $n, m, \dots$ | — | — |
| $\mathbb{Z}$ | Integers | $n, m, \dots$ | — | — |
| $\mathbb{Q}$ | Rationals | $q, q_1, q_2, \dots$ | $q$, real | — |
| $\mathbb{R}$ | Reals | $q, q_1, q_2$ | $q$, real | — |
| $\mathbb{C}$ | Complex numbers | $Q = q + iq'$ | $q$, real; $q'$, real | — |
| $\mathbb{C}_{\mathrm{spl}}$ | Split-complex numbers | $Q = q + jq'$ | $q$, real; $q'$, real | — |
| $\mathbb{C}_{\mathrm{dln}}$ | Dual numbers | $Q = q + \varepsilon q'$ | $q$, real; $q'$, real | — |
| $\mathbb{C}^2$ | Complex two-dimensional space | $Q = (Q_1, Q_2)$ | $Q_1$, complex; $Q_2$, complex | — |
| $\mathbb{B}_{\mathrm{red}}$ | Reduced biquaternions | $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$ | $Q_t$, complex; $Q_r$, complex | one declared axis $\vec u_{\mathrm r}$ |
| $\mathbb{H}$ | Quaternions | $\tilde q = q_te_t + q_x\vec e_x + q_y\vec e_y + q_z\vec e_z$ | $q_t$, real | $q_x\vec e_x$, $q_y\vec e_y$, $q_z\vec e_z$, real |
| $\mathbb{H}_{\mathrm{spl}}$ | Split-quaternions | $\tilde q = q_te_t + q_x\vec e_x + q_y\vec e_y + q_z\vec e_z$ | $q_t$, real | $q_x\vec e_x$, $q_y\vec e_y$, $q_z\vec e_z$, real |
| $\mathbb{B}$ | Biquaternions | $\tilde Q = Q_te_t + Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z$ | $Q_t$, complex | $Q_x\vec e_x$, $Q_y\vec e_y$, $Q_z\vec e_z$, complex |
| $\mathbb{B}_{\mathrm{spl}}$ | Split-biquaternions | $\tilde Q = Q_te_t + Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z$ | $Q_t$, split-complex | $Q_x\vec e_x$, $Q_y\vec e_y$, $Q_z\vec e_z$, split-complex |

Under this framework, the **vector part** is the part carried by the three vector units $\vec e_x,\vec e_y,\vec e_z$; it exists only in the four quaternionic layers.

**The two part columns.** The fourth column gives the scalar part — the $\mathbb{C}$ scalar part in $\mathbb{B}$ and $\mathbb{B}_{\mathrm{red}}$, the split scalar part in $\mathbb{B}_{\mathrm{spl}}$ — and the fifth the vector part, each coefficient with its nature. In $\mathbb{C}$, $\mathbb{C}_{\mathrm{spl}}$, $\mathbb{C}_{\mathrm{dln}}$ and $\mathbb{C}^2$ there is no vector direction, so both coefficients are scalars of the coefficient field and the vector column is empty; in $\mathbb{B}_{\mathrm{red}}$ a single declared axis $\vec u_{\mathrm r}$ is carried, not the full three-direction vector sector.

**The row of $\mathbb{C}^2$ is the one space of the table**: its fourth column records the two complex coordinates of a point, $Q_1$ and $Q_2$, each a scalar of the coefficient field, and its fifth column is empty because the space has no vector directions.

**The two coordinates are the coefficients of the two basis vectors**, $e_1$ and $e_2$: the split is by basis vector, neither slot is distinguished, and the entry gives the nature of the two coefficients, which is $\mathbb{C}$, as it does for $\mathbb{B}_{\mathrm{red}}$.

**Several elements of one kind take subscripts.** Where a statement needs more than one element of the same kind, each occurrence takes a number: three generic biquaternions are $\tilde Q_1, \tilde Q_2, \tilde Q_3$, two quaternions are $\tilde q_1, \tilde q_2$, and two complex numbers are $Q_1 = q_1 + iq'_1$ and $Q_2 = q_2 + iq'_2$. The number counts the element and never names a direction; a letter names the direction.

**The unnumbered glyph is the single generic element**: a bare $\tilde Q$ stands alone, or leads the pair $\tilde Q, \tilde Q_2$; two numbered elements are $\tilde Q_1, \tilde Q_2$, and a third takes the next number. The numbers count the elements in the order the statement introduces them, $\tilde Q_1, \tilde Q_2, \tilde Q_3$, and the coefficients follow their element, $Q_{1t}, \vec Q_1$ for $\tilde Q_1$.

**The four coordinates are labelled $t, x, y, z$.** So that a sum over the coordinates of a quaternion, a split-quaternion, a biquaternion or a split-biquaternion shows at once which unit each term carries, the coefficients take the labels of the directions in place of the numbers: $Q_t$ with $e_t$, and $Q_x, Q_y, Q_z$ with $\vec e_x, \vec e_y, \vec e_z$. A sum over the four therefore runs over those labels,

$$
\tilde Q = \sum_{\mu \in \{t,x,y,z\}} Q_\mu e_\mu ,
$$

with $\mu$ the label and $e_\mu$ the unit it carries — the arrowless $e_t$ at $\mu = t$ and the arrowed $\vec e_\mu$ at $\mu = x, y, z$. The same rule reads a quaternion, $\tilde q = \sum_{\mu} q_\mu e_\mu$, and a four-vector of the algebra, and the primed coefficients follow the same labels, $Q_\mu = q_\mu + iq'_\mu$: the label marks the direction and the prime marks the slot that carries the $i$.

**A complex element carries a majuscule**, $Q$, the case naming the scalar sector: an upper-case glyph has a scalar sector larger than the reals, a lower-case one has the reals.

**The second coordinate of a complex element carries a prime**, $Q = q + iq'$, with $j$ in place of $i$ for the split-complex numbers and $\varepsilon$ for the dual numbers; a second and a third complex element are $Q_1 = q_1 + iq'_1$ and $Q_2 = q_2 + iq'_2$.

**The four quaternionic elements carry a tilde**: lower case for the quaternions and the split-quaternions, $\tilde q$, and upper case for the biquaternions and the split-biquaternions, $\tilde Q$. The reduced biquaternion element carries **no tilde but the breve**: its algebra has no quaternionic factor, being the commutative two-parameter system over the complex scalars, and it is written $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$, the subscript $t$ for the coefficient of $1$ and the subscript $r$ for the coefficient of $\vec u_{\mathrm r}$, with the two complex coordinates $Q_t = q_t + iq'_t$ and $Q_r = q_r + iq'_r$, the declared axis $\vec u_{\mathrm r}$ being the second square root of $-1$, $\vec u_{\mathrm r}^{2}=-1$ and $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$, so that the basis is $1, i, \vec u_{\mathrm r}, i\vec u_{\mathrm r}$.

**The arithmetic systems and the reals carry a letter that is theirs alone**: $\alpha, \beta$ the Booleans, $n, m$ the naturals and the integers, and $q, q_1, q_2$ the rationals and the reals — a letter, no prime, no tilde, no coefficient sector, since these elements are not written as linear combinations. Finally, **the element is a scalar part plus, where the layer has one, a vector part**: the scalar part is carried by the unit — $1$ in the commutative two-parameter systems, $e_t$ in the quaternionic ones — and the vector part, in the quaternionic layers alone, by the remaining basis directions, carrying the arrow, $\vec q$ or $\vec Q$, so that $\tilde Q = Q_te_t + \vec Q$ is written in the coefficients according to the system; in the commutative two-parameter systems the second term is an imaginary, hyperbolic or dual part and not a vector part; in the quaternionic layers the two are the fixed and the anti-fixed spaces of the intrinsic conjugate, and the arithmetic systems, which are not written as linear combinations, have no vector part.

**A pure element carries the arrow.** A pure element is one with no scalar part, a vector of its layer, and it is written with the arrow of the vector part: $\vec q$ and $\vec Q$ are the pure elements of the quaternion and of the biquaternion layers, standing by themselves (§*The Centre and the Vector Subspace*). The arrow names the vector part of a named element, $\vec Q$ in $\tilde Q = Q_te_t + \vec Q$, and it names the same object when the element is read on its own; the arrow and the tilde are never stacked.

For the biquaternions, whose basis is $e_t, \vec e_x, \vec e_y, \vec e_z$ with $e_t = 1$ the unit,

$$
\tilde Q = Q_te_t + Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z, \qquad Q_\mu = q_\mu + iq'_\mu,
$$

where the four coefficients $Q_\mu$ are complex, and each of them splits into a real part $q_\mu$ and an imaginary part $q'_\mu$.

**The two parts of a coefficient share its letter**, the imaginary part carrying a prime. The shape is the same in the quaternion systems; only the coefficient sector changes, and the table above gives the element and the coefficients of each system. The unit $e_t$ is the identity in the two quaternion systems, and the real and the imaginary part of a coefficient may be read off only where the scalar sector is larger than the reals, which is the case in $\mathbb{C}$ and $\mathbb{B}$ and not in $\mathbb{R}$ or $\mathbb{H}$.

The case and the tilde are read independently, and the glyph of a generic element is the two together: $q$ is real, $Q$ complex, split-complex or dual, $\breve Q$ reduced biquaternion — upper case, with the breve, no tilde, and two complex coordinates — $\tilde q$ quaternion or split-quaternion, $\tilde Q$ biquaternion or split-biquaternion.

**A matrix carries no tilde, and neither does an array of elements.** The tilde marks the element, never the array that holds it: $\mathsf{M}_2(\tilde Q)$ keeps the tilde inside the argument, $I_n$, $\mathsf{M}_{4L}$ and $\mathsf{M}_{4R}$ carry none, and an array of biquaternions, $\mathsf{Q}=(\tilde Q_{pq})\in\mathbb{B}^{n\times m}$, carries none either, its entries carrying theirs. A tilde on a matrix or on an array is forbidden: it is a defect, not a variant. A matrix of a model takes a letter of its own and never a glyph of the Q family: the matrix of an element is written $\mathsf{M}_2(\tilde Q)$ or $\mathsf{M}_{4L}(\tilde Q)$, and a matrix parameter is written $A$, $B$ or $M$, the letter $Q$ staying with the element.

**The generic element of the biquaternion algebra is written $\tilde{Q}$, and only the Q family is generic there.** No letter outside the family, at any case, with any subscript, in any article, stands for an arbitrary element of the algebra: a letter outside the family names a specific object, or an element bound where it is introduced. A statement that holds for every element is written with $\tilde Q$; a statement that needs two writes them $\tilde Q_1$ and $\tilde Q_2$, and a third takes the next number. The plain pairing is $2\operatorname{Sc}(\tilde Q_1\tilde Q_2)$; the commutator bracket $[\tilde Q_1, \tilde Q_2] = \tilde Q_1\tilde Q_2 - \tilde Q_2\tilde Q_1$, the general plain bilinear form $\langle\tilde Q_1, \tilde Q_2\rangle$ and the multiplicativity $\langle\tilde Q_1\tilde Q_2\rangle_{\natural} = \langle\tilde Q_1\rangle_{\natural}\langle\tilde Q_2\rangle_{\natural}$, inherited from *Idempotents of the General Plain Algebra* and its companions, which write the generic element $\tilde Q$ beside the idempotent $\tilde Q_{\mathrm{id}}$. The argument of an operator, the dummy of an annihilator, the second entry of a bracket and the element a map is applied to carry the same glyph: $L_{\tilde Q_1}(\tilde Q_2) = \tilde Q_1 \bullet \tilde Q_2$, $\{\tilde Q_2 : \tilde Q_1 \star \tilde Q_2 = 0\}$, $[\tilde Q_1, \tilde Q_2]$. The letters $X$, $Y$, $Z$ and $W$ name no element of the algebra: $X$ is kept for the universal cover $X_{\mathrm{cov}}$ and the left-invariant field, and $Y$, $Z$, $W$ are free of any element role.

**In the layers of the biquaternion family the glyph $Q$ belongs to the element and never to an operator.** An operator generated by an element carries the structural capital and the element's own glyph in the subscript, $L_{\tilde Q}$, $R_{\tilde Q}$, $\mathrm{Sd}_{\tilde Q}$; an operator that is not the multiplication by an element takes the matrix letter $A$, with $T$ for its argument, so that a two-sided operator reads $H_A(T)=ATA^{\dagger}$. A bare $Q$ is never written for such an operator.

Where the constructions that share a glyph must be told apart — the complex from the split-complex and the dual, the quaternion from the split-quaternion, the biquaternion from the split-biquaternion — the glyph is qualified by a superscript, as in $\mathbb{H}$, $\mathbb{H}_{\mathrm{spl}}$ and $\mathbb{B}_{\mathrm{spl}}$.

**The letters of the mathematical quantities.** The glyphs of the elements are kept for the algebra, and a quantity that would borrow one is written with a letter of its own. The **quadratic form** takes the Fraktur $\mathfrak{Q}$ — Fraktur is already the script of a distinguished object here, as in $\mathfrak{a}$, $\mathfrak{p}$ and $\mathfrak{k}$, and the letter is free of every other use — so that the plain $q$ and $Q$ stay with the elements; its polarisation is written with the bracket $\langle\cdot,\cdot\rangle$, with $\mathfrak{Q}(v)=\langle v,v\rangle$, so that no letter is spent on it. The **null quadric** takes the calligraphic $\mathcal{Q}$, as in $\mathcal{Q}^{n+1}$, and the **inertia indices** take $n$ and $m$, as in $\mathrm{Cl}_{n,m}$ and $O(n,m)$; the table of §*Summary of Notation* lists the three with the other quantities, and where a quantity is itself an element of the algebra it carries the glyph of an element.

**A logarithm carries the glyph of its element and the subscript $\log$.** The logarithm is not a new kind of object: it is a solution of the exponential equation in the same algebra, so it carries the glyph of that algebra and the subscript, and the definition reads $\exp(Q_{\log}) = Q$. The glyph is $Q_{\log}$ for a complex, split-complex or dual element, $\tilde q_{\log}$ for a quaternion or split-quaternion, $\tilde Q_{\log}$ for a biquaternion or split-biquaternion, and $\breve Q_{\log}$ for a reduced biquaternion. The subscript is a word, not a letter, so it competes neither with the direction labels, $Q_t$ and $Q_x$, nor with the counts, $Q_1$; a numbered element keeps its number in front of the subscript, $\tilde Q_{1\log}$ and $\breve Q_{2\log}$, as its coefficients keep theirs. The subscript is dropped when the logarithm is written as an operator, $\log Q$ or $\operatorname{Log}Q$, because an operator carries no subscript.

**The coordinates of a logarithm follow the coefficient rule**: the element $Q_{\log}=q_{\log}+iq'_{\log}$ has real part $q_{\log}$ and imaginary part $q'_{\log}$, with $j$ in place of $i$ in the split-complex case. The prime marks the imaginary coordinate and nothing else. The logarithm of a real number is the ordinary real logarithm and takes no glyph of an algebra, so it is written $\log q$; the glyph $q_{\log}$ is the real coordinate of $Q_{\log}$, not the logarithm of $q$.

**Information-theory state and measurement conventions.** In the Informational Theory on Biquaternions articles the state element is written $\tilde\rho$, with reductions $\tilde\rho_A,\tilde\rho_{AB}$, and its average in an ensemble is $\tilde\rho_{\mathrm{avg}}$; the barred form $\bar\rho$ is not used for the average. We do not use ket–bra conventions: states are positive Hermitian elements, and pure states are rank-one Hermitian idempotents. The state lives in the Hermitian slice $\mathbb{B}_\Psi$ (and in the corresponding tensor-power algebra for registers), not in the spinor module $S=\mathbb{C}^2$: it is a positive Hermitian element $\tilde\rho$ normalised by $2\,\mathrm{Sc}\tilde\rho=1$, and a pure state is a rank-one Hermitian idempotent of that algebra, never a vector or a bracket. A module vector $v\in S$ is only an auxiliary amplitude representative; it is never called the state and is written as a vector, not as a ket. It enters the state through the rank-one image $vv^*/(v^*v)$ in the algebra, which is unchanged by a central phase; a module pairing is written as an ordinary bracket $\langle v,w\rangle$ or $v^*w$, never as a bra–ket. A measurement effect is $\widetilde E_y$ (or $\widetilde E_i$), a POVM is a complete family of such effects, and the idempotent members of a measurement are written $\widetilde Q_{\mathrm{id},j}$. A generic element of a channel, instrument or feedback map stays in the Q family, $\tilde Q$, and the channel and instrument maps carry their own calligraphic letters. The pairing is $2\,\mathrm{Sc}$ throughout; the trace belongs to the named matrix image.

### The Points of the Complex Two-Dimensional Space

**A point of $\mathbb{C}^2$ is written $Q$, and its two coordinates are $Q_1,Q_2$.** In coordinates,
$$
Q=(Q_1,Q_2),\qquad Q_j=q_j+iq'_j\quad(j=1,2),
$$
with the four real parameters $q_1,q'_1,q_2,q'_2$, the prime marking the slot that carries the $i$ as in every complex coefficient.

**The index marks the coordinate and the basis vector.** In the standard basis $e_1,e_2$ the point is
$$
Q=Q_1e_1+Q_2e_2,
$$
so $Q_1$ is the coefficient of $e_1$ and $Q_2$ the coefficient of $e_2$. A coordinate subscript is never written on a basis vector, and the pair is read in the standard basis unless the article names another. The case rule is that of the Q family: the scalar sector is $\mathbb{C}$, larger than the reals, so the glyph is upper case.

**The duo-complex algebra is an algebra on this carrier.** Its element is written
$$
Q=Q_{++}\Pi_{\mathrm{id},++}+Q_{--}\Pi_{\mathrm{id},--},\qquad Q_{++},Q_{--}\in\mathbb{C},
$$
with the basis $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ of *Duo-Complex Numbers*. Its coordinates use the sign pairs $++$ and $--$, not the space coordinates $Q_1,Q_2$ and not triangles. The reduced biquaternion algebra *Reduced Biquaternions* is a different commutative algebra on the same underlying pair; its own coordinate notation is the one of that category.

**Several points of the space are written with distinct glyphs.** Two points are $Q=(Q_1,Q_2)$ and $P=(P_1,P_2)$, with $Q_j=q_j+iq'_j$ and $P_j=p_j+ip'_j$; the number counts the coordinate, while a second point takes a new glyph. A numbered element of an algebra keeps its number before the subscript, as in $Q_{1++}$ and $Q_{2--}$.

**The operations are componentwise, and a form takes two points as two arguments.** The sum and the scalar multiple are
$$
Q+P=(Q_1+P_1,\,Q_2+P_2),\qquad \lambda Q=(\lambda Q_1,\,\lambda Q_2),
$$
and a form on two points is written with two arguments, $H(Q,P)$, as *Product and Form Conventions*, §*The Form Convention* requires.

**A point of the space is not written $z$.** The articles of the Space $\mathbb{C}^2$ category write a point as $Q$ and do not use $z$ for it, in agreement with *Several Complex Variables*, which writes a point of $\mathbb{C}^n$ as $Q$. The glyph of the point and the glyph of the complex element are the same, and the coordinates tell them apart: a point of $\mathbb{C}^2$ is written as the pair $(Q_1,Q_2)$, while a complex number is $Q=q+iq'$. The duo-complex algebra uses the same capital $Q$ with sign-pair coordinates $Q_{++},Q_{--}$.

**A trace is a cyclic linear functional, and the matrix trace is its standard carrier.** A linear functional $\tau$ on the algebra is a trace when $\tau(xy)=\tau(yx)$; on a matrix the same functional is $\operatorname{tr}X=\sum_iX_{ii}$, and the carrier is named in the sentence. The algebra is fixed before any representation is chosen. An element has a scalar part, $\operatorname{Sc}\tilde Q$, and the trace is carried on the matrix image, where $\operatorname{tr}\mathsf M_2(\tilde Q)=2\operatorname{Sc}\tilde Q$, the factor $2$ being the dimension of the image. The corpus writes *trace* where the carrier is named in the sentence. An element is read in $\operatorname{Sc}$; a module carries a pairing. The element-level reading is $\operatorname{Sc}$, and the name *scalar-free* replaces *traceless* on an element. The *trace form* of the classification articles is the trace form of the matrix image, $\beta(\tilde Q_1,\tilde Q_2)=2\operatorname{Sc}(\tilde Q_1\tilde Q_2)$, and the factor $2$ is the dimension of the image; it cancels in every ratio.

**An operator is never called traceless.** There is no tolerance here. A left or right multiplication $L_{\tilde Q}$, a two-sided operator $L_{\tilde Q}R_{\tilde P}$, an inner derivation $L_{\tilde Q}-R_{\tilde Q}$, an adjoint action $\operatorname{ad}_X$, a derivation, an endomorphism and a multiplier are not matrices, and no matrix is fixed by the object: the trace of $L_{\tilde Q}$ is the trace of an array chosen for it. The corpus writes *the matrix of $L_{\tilde Q}$ has zero trace*, and it never writes *$L_{\tilde Q}$ is traceless*, *a traceless derivation*, *a traceless operator* or *tracelessness of an operator*. When the content is a statement about elements, the element-level name carries it: *the inner derivation of a scalar-free element*. When the content is membership of an operator's value in a bracket-closed subspace, the name is *derived*, because the condition is the derived algebra and the derived algebra is the image of the inner derivations: for $M_n(k)$, $\operatorname{im}\operatorname{ad}=\operatorname{InnDer}M_n(k)=[M_n(k),M_n(k)]=\ker\operatorname{tr}=\mathfrak{sl}_n(k)$, of dimension $n^2-1$. The corpus writes *the derived algebra* for $\ker\operatorname{tr}$, and *a derived generator*, *a derived direction* for a member of it; these are the two names, *scalar-free* for an element and *derived* for an operator or a subspace, and neither is a synonym for a matrix word. When the content is the vanishing of the trace, the sentence writes the trace symbol on the named array, $\operatorname{tr}L_{\tilde Q}$, and it never turns the operator into an adjective.

**A rank-two tensor keeps the word.** This is the one tolerance, and it is a case of the rule and not an exception to it: the components $T_{ij}$ of a rank-two tensor form a matrix, the contraction $g^{ij}T_{ij}$ is the trace of that matrix of components, and the sentence names the tensor. *Transverse-traceless*, *traceless Ricci part*, *traceless quadrupole* and *symmetric traceless rank-$s$* therefore stand, with *trace-free* as the accepted variant. A tensor of rank other than two does not carry the word, and neither does a tensor whose components are not named.

**A determinant is the multiplicative norm of the algebra, and the matrix determinant is its standard carrier.** On an algebra that has a degree $n$ — a central simple algebra or a Jordan algebra — the determinant is the multiplicative homogeneous polynomial of degree $n$ with $\det\mathrm I=1$; without the degree and the normalisation the word is not pinned, since $\det^{k}$ and $\chi\circ\det$, with $\chi$ a field automorphism, are multiplicative too. On a central simple algebra it is the reduced norm of *Hermitian Forms over Algebras and Norms*; on a Jordan algebra it is the generic norm of *The Jordan Algebra $\operatorname{Sym}_n(\mathbb R)$* and its companions. It is defined before any representation is chosen. The matrix determinant, equivalently the action on the top exterior power, is the carrier, and the exponent is the multiplicity of the carrier: $1$ on the $2\times2$ image, $\det\mathsf M_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$; $2$ on the regular representation as a complex $4\times4$ matrix, $\det L_{\tilde Q}=\langle\tilde Q\rangle_{\natural}^{2}$; $4$ on its $8\times8$ realification. An element of $\mathbb B$ is read in the quaternionic norm $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$; its zero-divisor cone is $\{\langle\tilde Q\rangle_{\natural}=0\}$, the instance of the vanishing determinant. The word is written where the carrier is named in the sentence: the determinant of a matrix of $M_n(\mathbb C)$, of a linear map, of a Jacobian, of a symbol, of a metric, of a fluctuation operator. Three other objects carry the word and are not this one: the determinant of a matrix over a division ring, which is the Study determinant or the Dieudonné determinant valued in $\mathbb H^{\times}/[\mathbb H^{\times},\mathbb H^{\times}]$; the determinant line bundle $\det E=\Lambda^{\mathrm{top}}E$ of a bundle, with $\det T^{1,0}M=K_M^{*}$ and the $\operatorname{Spin}^c$ determinant line; and the determinant character of a group. A fourth is the functional determinant of an operator, the regularised eigenvalue product defined by zeta regularisation, $\zeta_A(s)=\operatorname{tr}A^{-s}$ and $\log\det A=-\zeta_A'(0)$. Multiplicativity belongs to this reading and not to the trace.

The scalars that are not elements are the reserved letters, gathered in *Reserved Letters Conventions*: an angle is $\theta$, a scale is $\varrho$, a wave number is $\nu$, a wavelength is $\lambda$, an eigenvalue is $\eta$, the scalar imaginary is $i$, and the two sectors are the uppercase $\Phi$ and $\Psi$. Every other scalar takes $\digamma$ with a subscript that names its sense. The element glyphs are reserved in the same article: $Q$ for the generic element, $Ζ$ for the roots, and $\Pi$ for the Peirce-basis units.

## The Remarkable Subspaces of Biquaternions

The eight real parameters of a general element group into **remarkable subspaces**: the centre, the vector subspace, the quaternion and antiquaternion halves, and the Hermitian and anti-Hermitian halves. Each is cut out by a conjugation:

| Subspace | Defining condition | Dimension over $\mathbb{R}$ |
|---|---|---|
| $\mathbb{B}_{C}$, the centre | $\tilde{Q}^{\natural} = \tilde{Q}$ | $2$ |
| $\mathbb{B}_{V}$, the vector subspace | $\tilde{Q}^{\natural} = -\tilde{Q}$ | $6$ |
| $\mathbb{B}_{H}$, the quaternion subspace | $\bar{\tilde{Q}} = \tilde{Q}$ | $4$ |
| $\mathbb{B}_{iH}$, the antiquaternion subspace | $\bar{\tilde{Q}} = -\tilde{Q}$ | $4$ |
| $\mathbb{B}_{\Psi}$, the Hermitian subspace | $\tilde{Q}^{*} = \tilde{Q}$ | $4$ |
| $\mathbb{B}_{\Phi}$, the anti-Hermitian subspace | $\tilde{Q}^{\flat} = \tilde{Q}$ | $4$ |

The four marks are those of §*The Conjugations*. The first pair is the split of the scalar direction $e_t$ from the three vector directions; the second pair, the split by the coefficient conjugation; the third, the split by the star.

### The Centre and the Vector Subspace

The algebra is the direct sum

$$
\mathbb{B} = \mathbb{B}_{C} \oplus \mathbb{B}_{V},
$$

the centre with the scalar-free part.

**The centre and the vector subspace carry a glyph each.** The centre is written with the tilde-free coefficient of $e_t$, $Q_te_t$, a complex scalar times the unit; the vector subspace is written $\vec Q$, the pure element, with the arrow and without the tilde.

A **pure element** is an element with no scalar part. The notion belongs to the four quaternionic layers alone. In these layers the scalar part is carried by $e_t$, so a pure element is one whose $e_t$-coefficient vanishes and which is carried by the three vector directions alone. The pure elements are exactly the elements of the **vector subspace** $\mathrm{Vect}$, the anti-fixed space of the intrinsic conjugate,

$$
\vec q^{\natural} = -\vec q, \qquad \vec Q^{\natural} = -\vec Q,
$$

so a pure real quaternion is a vector of $\mathbb{R}^{3}$ and a pure biquaternion an element of a complex vector space of real dimension six.

**The layers $\mathbb{C}$, $\mathbb{C}_{\mathrm{spl}}$, $\mathbb{C}_{\mathrm{dln}}$ have no vector part, and $\mathbb{B}_{\mathrm{red}}$ carries only its one declared axis** rather than a three-direction vector sector, so they have no pure element in the quaternionic sense: their element is a scalar part beside an imaginary, hyperbolic, dual or declared-axis part — in $\mathbb{B}_{\mathrm{red}}$, the axis part $Q_r\vec u_{\mathrm r}$ — and that second part is not a vector of a three-dimensional sector.

**The glyph drops the tilde and carries the arrow.** The tilde marks the quaternionic factor of an element that is read with its scalar part beside its vector part; a pure element is read on its vector part alone, so it is written with the arrow and without the tilde, $\vec q$ in the quaternion and split-quaternion layers and $\vec Q$ in the biquaternion and split-biquaternion ones. The case is unchanged, and the arrow is the only mark: the vector part of a named element and a pure element standing by itself are one object, written with the one glyph, so a pure element is never written with a tilde.

**The arrow is reserved for pure elements.** Three rules follow from this. First, **the arrow marks a pure element and nothing else**: an element with a nonzero scalar part is never written with an arrow, whatever its magnitude or its role. Second, **a unit element carries the arrow only if it is pure**: the unit pure quaternion $\vec u$ and the unit pure biquaternion $\vec U$ carry it, whereas a unit element that has a scalar part — a rotor $\tilde q$ of unit norm, say — carries no arrow, its unit length being carried by the construction that names it. Third, **a unit in the direction of an element takes that element as a subscript**, written $\vec u_{e}$ as in $\vec u_B$ for the unit along the field $B$; the subscript names the element whose direction is taken, and the arrow on $\vec u$ records that the unit is pure.

| System | Name | Pure element | Pure unit element | Scalar part | Coefficients |
|---|---|---|---|---|---|
| $\mathbb{H}$ | Quaternions | $\vec q = q_x\vec e_x + q_y\vec e_y + q_z\vec e_z$ | $\vec u$ | $q_t = 0$ | Real, $q_\mu$ |
| $\mathbb{H}_{\mathrm{spl}}$ | Split-quaternions | $\vec q = q_x\vec e_x + q_y\vec e_y + q_z\vec e_z$ | $\vec u$ | $q_t = 0$ | Real, $q_\mu$ |
| $\mathbb{B}$ | Biquaternions | $\vec Q = Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z$ | $\vec U$ | $Q_t = 0$ | Complex, $Q_\mu = q_\mu + iq'_\mu$ |
| $\mathbb{B}_{\mathrm{spl}}$ | Split-biquaternions | $\vec Q = Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z$ | $\vec U$ | $Q_t = 0$ | Split-complex, $Q_\mu = q_\mu + jq'_\mu$ |

Three rules are read off the table.

**A pure element is the vector part of an element read on its own.** For $\tilde q = q_te_t + \vec q$ the vector part $\vec q$ is a pure quaternion, and for $\tilde Q = Q_te_t + \vec Q$ the vector part $\vec Q$ is a pure biquaternion; the vector part of a named element and a pure element standing by itself are one object, and the arrow names both.

**A pure element is anti-fixed by the intrinsic conjugate**, $\vec q^{\natural} = -\vec q$, having no scalar part to be fixed; the quaternionic layers are the only ones where this splitting leaves three directions to be pure in.

**The arrow marks purity, not magnitude.** A pure element is of arbitrary magnitude; a unit pure element — a unit pure quaternion $\vec u$ — carries no second mark, its unit length being carried by the construction.

**The pure glyphs.** The arrow is laid on the glyph of a special element on the same case rule that governs the layer: the pure root is $\vec{Ζ}$ in the biquaternion and split-biquaternion layers and $\vec\zeta$ in the quaternion and split-quaternion ones, and the pure nilpotent is $\vec Q_{\mathrm{nil}}$ in the biquaternion and split-biquaternion layers and $\vec q_{\mathrm{nil}}$ in the quaternion and split-quaternion ones.

**The arrow has priority over the tilde.** Where an element is pure, the arrow is written whatever else the element is, and the tilde of a special glyph is dropped: a pure root is $\vec{Ζ}$ and a pure nilpotent is $\vec Q_{\mathrm{nil}}$ (or $\vec\zeta$ and $\vec q_{\mathrm{nil}}$ in the quaternion layers), never $\tilde{Ζ}$ or $\tilde Q_{\mathrm{nil}}$. The tilde belongs to the general element, read with its scalar part beside its vector part, and a pure element has no scalar part to be read against; purity therefore decides the mark. The special conventions that write the root $\tilde{Ζ}$ or the nilpotent $\tilde Q_{\mathrm{nil}}$ name the **general** element of that class, which need not be pure, and an element that is at once special and pure is written with the arrow and only the arrow.

**The two marks are never stacked.** The arrow replaces the tilde rather than being laid on it, so no glyph of the corpus carries both: the general element is $\vec Q$ and not an arrowed $\tilde Q$, and an idempotent has no arrowed form at all, and no arrowed idempotent is written. The spin generator is the case that occurs in every formula of the rotation theory: its components are $\tilde S_k=\tfrac12 i\vec e_k$, each a pure element, and the vector they form is $\vec S$, written with the arrow and without the tilde, so that $\vec u\cdot\vec S=u_k\tilde S_k$.

**The arrowed $\vec S$ is the spin generator and nothing else.** Its components are $\tilde S_k$, and this is its only meaning in the mathematics articles; the Poynting flux of the electromagnetic field also writes $\vec S$, and that second sense is confined to the companion articles, with the role subscript $\vec S_{\mathrm P}$ wherever the two could stand together.

A pure glyph is given from the quaternions to the biquaternions only. The layers with no quaternionic factor carry no full vector subspace, hence no pure element of the quaternionic kind and no arrow: their second term is an imaginary, hyperbolic, dual or declared-axis part carried by one coefficient — real in $\mathbb{C}$, $\mathbb{C}_{\mathrm{spl}}$ and $\mathbb{C}_{\mathrm{dln}}$, complex in $\mathbb{B}_{\mathrm{red}}$ — and written $Q = q + iq'$, with $j$ or $\varepsilon$ in place of $i$, in the two-dimensional layers; in $\mathbb{B}_{\mathrm{red}}$ the second term is the declared-axis part $Q_r\vec u_{\mathrm r}$.

### The Quaternion and Antiquaternion Subspaces

The algebra is the direct sum

$$
\mathbb{B} = \mathbb{B}_{H} \oplus \mathbb{B}_{iH},
$$

the quaternion subspace $\mathbb{B}_{H}$, whose elements carry real coefficients throughout, with the antiquaternion subspace $\mathbb{B}_{iH}$, whose elements carry purely imaginary ones: the two are the **real and imaginary halves** of the algebra. The prime splits the element into the two parts,

$$
\tilde Q = \tilde q + i\tilde q',\qquad
\tilde q = q_t\,e_t + q_x\vec e_x + q_y\vec e_y + q_z\vec e_z \in \mathbb{B}_{H},\qquad
\tilde q' = q'_t\,e_t + q'_x\vec e_x + q'_y\vec e_y + q'_z\vec e_z \in \mathbb{B}_{H}.
$$

The split is uniform: $\tilde q$ takes the unprimed parameters and $\tilde q'$ the primed ones (§*Index and Notation Conventions*, §*Marks That Are Not Indices*).

### The Hermitian and Anti-Hermitian Subspaces

The algebra is the direct sum

$$
\mathbb{B} = \mathbb{B}_{\Psi} \oplus \mathbb{B}_{\Phi},
$$

the Hermitian subspace with the anti-Hermitian one. The element splits across the coefficient slots,

$$
\tilde Q = \tilde Q_\Psi + \tilde Q_\Phi,\qquad
\tilde Q_\Psi = q_t\,e_t + i\bigl(q'_x\vec e_x + q'_y\vec e_y + q'_z\vec e_z\bigr)\in\mathbb{B}_{\Psi},\qquad
\tilde Q_\Phi = iq'_t\,e_t + q_x\vec e_x + q_y\vec e_y + q_z\vec e_z\in\mathbb{B}_{\Phi}.
$$

$\tilde Q_\Psi$ takes the real scalar slot with the imaginary vector slots, and $\tilde Q_\Phi$ the imaginary scalar slot with the real vector slots. The two tokens are those of the two sectors — $\Psi$ informational, $\Phi$ material — and not two fields, so no label passes into the coefficients.

## The Conjugations

The biquaternion algebra carries three involutions — coefficient, natural and Hermitian — and the reversal $\flat=-{}^{*}$ beside them. The three give the six subspaces; $\flat$ repeats the two of ${}^{*}$ with the signs exchanged. All four are used in the series:

| Map | Mark | What it is |
|---|---|---|
| Complex conjugation | $\bar{\cdot}$ | The involution of the base, extended to the element |
| Quaternion conjugation | ${}^{\natural}$ | The intrinsic conjugate: it fixes the scalars and negates the vectors |
| Hermitian conjugation | ${}^{*}$ | The involution of the algebra, $\bar{\cdot}\circ{}^{\natural}$ |
| Anti-Hermitian conjugation | ${}^{\flat} = -{}^{*}$ | The negative of the star |

Outside the quaternionic layers there is no full vector part; $\mathbb{B}_{\mathrm{red}}$ carries one declared axis. In $\mathbb{C}$, $\mathbb{C}_{\mathrm{spl}}$ and $\mathbb{C}_{\mathrm{dln}}$ the imaginary, hyperbolic and dual units are the coefficient sector itself, conjugated by the bar, so the intrinsic conjugation is the identity and the star is the bar, $*=\bar{\cdot}$. $\mathbb{B}_{\mathrm{red}}$ is commutative and carries only its one declared axis as well, but its second line is not the coefficient sector: the coefficients are complex and the bar leaves $i\vec u_{\mathrm r}$ fixed, so the bar and the identity do not exhaust the involutions, the intrinsic conjugation has no sense and is not written. The intrinsic conjugation of the layer is the **tessarine sign** ${}_{\mathrm{ts}}$, $\breve Q_{\mathrm{ts}} = Q_t - Q_r\vec u_{\mathrm r}$, $\mathbb{C}$-linear and of square one, and the star is its composite with the bar, ${}^{*}=\bar{\cdot}\circ{}_{\mathrm{ts}}$, $\breve Q^{*} = \bar Q_t + \vec u_{\mathrm r}\bar Q_r$.

Which of the marks has a sense depends on the system, since a mark degenerates wherever the structure it conjugates is absent. The examples below fix it system by system.

**The complex numbers $\mathbb{C}$.** Only the bar has a sense, the algebra carrying a single non-trivial involution:

$$
\bar Q = q - iq' .
$$

**The split-complex numbers $\mathbb{C}_{\mathrm{spl}}$.** Only the bar has a sense:

$$
\bar Q = q - jq' , \qquad j^2 = +1 .
$$

**The quaternions $\mathbb{H}$ and the split-quaternions $\mathbb{H}_{\mathrm{spl}}$.** Only the quaternion sign has a sense, the coefficients being real and the conjugation intrinsic to the quaternion factor, and the same formula is read on the basis of each algebra:

$$
\tilde q^{\natural} = q_te_t - q_x\vec e_x - q_y\vec e_y - q_z\vec e_z , \qquad \vec e_k^2 = -e_t \ (\mathbb{H}) , \qquad \vec e_x^2 = -e_t , \ \vec e_y^2 = \vec e_z^2 = +e_t \ (\mathbb{H}_{\mathrm{spl}}) .
$$

**The biquaternions $\mathbb{B}$ and the split-biquaternions.** All four have a sense, the bar conjugating the coefficient, complex in $\mathbb{B}$ and split-complex in the split-biquaternions:

$$
\bar{\tilde Q} = \bar Q_te_t + \bar Q_x\vec e_x + \bar Q_y\vec e_y + \bar Q_z\vec e_z , \qquad \tilde Q^{\natural} = Q_te_t - Q_x\vec e_x - Q_y\vec e_y - Q_z\vec e_z ,
$$

$$
\tilde Q^{*} = \overline{\tilde Q^{\natural}} = \bar Q_te_t - \bar Q_x\vec e_x - \bar Q_y\vec e_y - \bar Q_z\vec e_z , \qquad \tilde Q^{\flat} = -\tilde Q^{*} .
$$

**The reduced biquaternions $\mathbb{B}_{\mathrm{red}}$.** The coefficients are complex, so the bar has a sense; the layer carries one declared axis rather than a three-direction vector sector, so the quaternion conjugation has no quaternionic sense, and the intrinsic conjugation is the tessarine sign:

$$
\breve Q_{\mathrm{ts}} = Q_t - Q_r\vec u_{\mathrm r},  \qquad \breve Q^{*} = \bar{\breve Q_{\mathrm{ts}}} = \bar Q_t + \vec u_{\mathrm r}\bar Q_r,  \qquad \breve Q_{\mathrm{ts}}\breve Q = Q_t^{2} + Q_r^{2}.
$$

The maps of the layer are the bar, the tessarine sign, the star that is their composite, and the derived anti-Hermitian sign; the intrinsic conjugation is not written on it.

**The star on the graded envelope.** The star of $\mathbb B$ has two extensions to the Clifford algebra $\mathrm{Cl}(1,3)$ that are parity-preserving involutive anti-automorphisms: on the frame $e_0,e_1,e_2,e_3$ they act as $e_0\mapsto+e_0$, $e_{\imath}\mapsto-e_{\imath}$ (the convention of the physics series) and as $e_0\mapsto-e_0$, $e_{\imath}\mapsto+e_{\imath}$ (its composite with the grade involution); on a basis monomial $e_m$ of degree $k$ they are $(-1)^{[e_0\in m]+\frac{k(k+1)}2}$ and $(-1)^{[e_0\in m]+\frac{k(k-1)}2}$. Both restrict to the star on the even slot, and they differ by the sign on the whole odd slot. Neither is the Clifford conjugation $c(e_m)=(-1)^{\frac{k(k+1)}2}e_m$, which negates every vector and fixes the pseudoscalar: on the odd frame the star fixes $e_0$ and negates $e_{\imath}$, the graded extension negates $e_0$ and fixes $e_{\imath}$, and $c$ negates both. Only the first extension gives the positive-definite graded form $\langle x,y\rangle=\mathrm{Sc}(x^{*}y)$ on $\mathrm{Cl}(1,3)$; the second gives its split form; the computation is §*The Graded Hermitian Form* of *Jordan Superalgebras*.

## The Polar Words

**A polar word is a factorisation of an element, and its names are fixed here.** The modulus–unit pair $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U$ holds off the algebraic null cone, with $\varrho\,e^{i\theta_{\mathrm{pha}}}$ the principal square root of the norm and $\tilde U$ of norm one. The Cartan pair $\tilde Q=\tilde Q_H\tilde Q_0$ holds on every element, with $\tilde Q_H$ Hermitian positive semidefinite and $\tilde Q_0$ a partial isometry.

**The four-factor refinement has one name and it is the complete polar decomposition.** On the N-regular elements $\langle\tilde Q\rangle_{\natural}\neq0$ the pair refines into

$$
\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\mathrm b}\,\tilde u_{\mathrm r},
$$

with the scale $\varrho>0$, the central phase $e^{i\theta_{\mathrm{pha}}}$ of modulus one on the branch $\theta_{\mathrm{pha}}\in(-\pi/2,\pi/2]$, the Hermitian positive boost $\tilde U_{\mathrm b}$ of norm one and the unit real quaternion rotor $\tilde u_{\mathrm r}$. The plain name is kept for the pair: *the polar decomposition* is the two-factor word, and *complete* marks the refinement into four factors, one per slot, $1+1+3+3$ real parameters. The word is defined and proved in *The Complete Polar Decomposition of an N-Regular Biquaternion*.

**The word on the three closures, and the one place it fails.** The closures of *The Carriers, the Representation, the Spin and the Closure* carry the word with slots fixed by their reality conditions, and the fixed slots are the closures' dimensions read off the word. On the centre $\mathbb{C}e_t$ the boost is the identity and the rotor is a sign, so only $\varrho$ and $\theta_{\mathrm{pha}}$ are live, $1+1=2$. On the material sector $\mathbb{B}_\Phi$ the phase is confined to $\{0,\pi/2\}$ and the rotor is fixed by the element, so the boost is the only free unit, $1+3=4$. On the minimal left ideals the norm is identically zero, so no element is N-Regular, the word does not exist, and the Hermitian form supplies the modulus instead; the count there is $1+1+2=4$ and the unit factor is a unit spinor rather than a boost or a rotor. The failure is that the form is entirely null and not a defect of the chart, and it is the one closure of the three to which the algebraic word does not apply.

**A qualifier names the form the word is written in, and never the number of factors.** *Modulus–unit* names the pair with $\varrho\,e^{i\theta_{\mathrm{pha}}}$ first; *exponential* names the logarithm form $\tilde Q=\exp(\tilde Q_{\log})$; *rational-chart* names the coordinates in which the unit factor is a ratio of polynomials, with one unit missed. The adjective *complete* is the one exception, and it counts factors.

**The three pairings of the word are regroupings of it, and each carries its own name.** The quaternion pairing, the Hamilton root pairing and the Cartan Hermitian pairing bracket the four factors into a product of two; none of them is a second decomposition, and none of them is called complete.
## Summary

The base is written with the letter $e$, one unit to a direction: the scalar unit $e_t=1$ and the three vector units. A generic element is $\tilde Q=\sum_\mu Q_\mu e_\mu$ with $Q_\mu=q_\mu+iq'_\mu$, a coefficient carrying the name of the direction it multiplies. The **case** records whether the scalar sector is larger than the reals, the **tilde** the presence of the quaternionic factor, and the two are read independently; a matrix and an array carry no tilde. The algebra splits into the centre and the vector subspace, into the quaternion and antiquaternion halves, and into the Hermitian and anti-Hermitian subspaces. It carries three involutions — the bar, the quaternion sign and the star — with the reversal beside them, and which mark has a sense depends on the layer. The angle follows its own rule: it is real, and the $i$ of a rotation sits in the exponential.

## Summary of Notation

The glyphs this article fixes. Standard notation that the corpus does not redefine is not listed.

| Symbol | Meaning |
|---|---|
| Lower case, upper case | The scalar sector is the reals, or larger than the reals |
| Tilde, arrow | The quaternionic factor; the vector part of a named element, and a pure element standing alone |
| $\theta$, $\varrho$, $\nu$, $\lambda$, $\eta$, $i$, $\Phi$, $\Psi$, $\digamma$ | The reserved letters: angle, scale, wave number, wavelength, eigenvalue, scalar imaginary, the two sectors, and the fallback (*Reserved Letters Conventions*) |
| $Q$, $Ζ$, $\Pi$ | The reserved element glyphs: the generic element, the roots, and the Peirce-basis units |
| $\mathbb{C}_{\mathrm{spl}}$, $\mathbb{C}_{\mathrm{dln}}$ | The split-complex numbers $\mathbb{R}[x]/(x^2-1)$ and the dual numbers $\mathbb{R}[x]/(x^2)$ |
| $\mathbb{B}_{\mathrm{red}}$ | The reduced biquaternions, $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\oplus\mathbb{C}$, the tessarines; its intrinsic conjugation is the tessarine sign ${}_{\mathrm{ts}}$ |
| $\mathbb{H}$, $\mathbb{H}_{\mathrm{spl}}$ | The real quaternions, and the split-quaternions $\mathrm{Cl}_{1,1}\cong M_2(\mathbb{R})$ |
| $\mathbb{B}$, $\mathbb{B}_{\mathrm{spl}}$ | The biquaternions $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, and the split-biquaternions |
| $\mathbb{B}_L$, $\mathsf{M}_{4L}(\tilde Q)$, $\mathsf{M}_{4R}(\tilde Q)$ | The left regular image in $M_4(\mathbb{C})$, and the matrices of left and right multiplication |
| $Q = q + iq'$ | The generic element of a commutative two-parameter system, with $j$ or $\varepsilon$ in place of $i$; numbered $Q_1,Q_2,\dots$ where several occur |
| $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$ | The generic element of $\mathbb{B}_{\mathrm{red}}$, breve and no tilde, on $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ with $\vec u_{\mathrm r}^2=-1$ and $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$ |
| $Q = (Q_1, Q_2)$ | A point of $\mathbb{C}^2$, the complex two-dimensional space, with coordinates $Q_1,Q_2$ |
| $Q=Q_{++}\Pi_{\mathrm{id},++}+Q_{--}\Pi_{\mathrm{id},--}$ | A duo-complex number, an element of the duo-complex algebra with basis $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ |
| $\tilde q$, $\tilde Q$ | The generic element of the quaternion layer, and of the biquaternion layer |
| $\vec q$, $\vec Q$ | A pure element of those layers, with no scalar part |
| $Q_{\log}$ | A logarithm of $Q$, a solution of $\exp(Q_{\log})=Q$, in every layer with its own case |
| $n$, $m$ | The generic naturals and integers, and the inertia counts of a real form |
| $\mathbb{B}_{C}$, $\mathbb{B}_{V}$ | The centre and the vector subspace, the fixed and anti-fixed spaces of the intrinsic conjugate |
| $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$ | The quaternion and antiquaternion subspaces |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | The Hermitian and anti-Hermitian subspaces |
| $\tilde Q_\Psi$, $\tilde Q_\Phi$ | The informational and material parts, $\tilde Q=\tilde Q_\Psi+\tilde Q_\Phi$ |
| $P$, $N$, $H$, $\mathrm{Kr}$ | The four forms and norms of the biquaternion layer: plain, quaternionic, Hermitian, Krein; $P$ and not $B$, which is the complex modulus of the vector part |
| N-Regular, N-Null | The norm condition: $N\neq0$, respectively $N=0$; $N$ is the quaternionic norm. For a letter, the words *regular* and *degenerate* are qualified by $P$, $H$ or $\mathrm{Kr}$ |
| $\mathfrak{Q}$, $\mathcal{Q}$ | The quadratic form of a quadratic space, in Fraktur; the Lie or null quadric, in calligraphic |
| $\bullet$, $\wedge$ | The symmetrised and antisymmetrised products, with the slot subscripts ${}_{*}$, ${}_{\natural}$, ${}_{\natural*}$ marking the four symmetric and four antisymmetric products; $\circ$ is composition, and $\wedge$ on forms is the exterior product |
| $\bar{\cdot}$, ${}^{\natural}$, ${}_{\mathrm{ts}}$, ${}^{*}$, ${}^{\flat}$, ${}^{\dagger}$ | The conjugations — bar, quaternion sign, tessarine sign, star, anti-Hermitian sign — and the adjoint of an operator |
| $\tilde Q_{\mathrm{id}}$, $\tilde q_{\mathrm{id}}$, $Q_{\mathrm{id}}$ | A generic idempotent, layer by layer, with the optional potency tag; sign-pair basis units are $\tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},--}$ and $\Pi_{\mathrm{id},++}$, $\Pi_{\mathrm{id},--}$ |
| $\tilde{Ζ}$, $\tilde\zeta$, $Ζ$ | A root of $1$, layer by layer; $\vec{Ζ}$ is the pure case |
| $Q_{\mathrm{nil}}$, $\tilde Q_{\mathrm{nil}}$, $\tilde q_{\mathrm{nil}}$ | A nilpotent, layer by layer, with $\vec Q_{\mathrm{nil}}$ and $\vec\zeta$ for the pure ones |
| $\tilde u$, $\vec u$, $\tilde U$, $\vec U$, $U$ | A unit element, layer by layer, and the pure case $\vec u$, the axis of a rotation |
| $F_{\mathrm{fn}}$, $g_{\mathrm{spin}}$ | A function into the algebra, and an element of $\mathrm{Spin}(n)$ or $\mathrm{Pin}(n)$, which is not an element of the algebra |
| $\tilde\nabla_\Phi$ | The biquaternionic gradient, $\sum_\mu e_\mu\partial/\partial Q_\mu$ |
| $_{\mathrm{fop}}$ | A Fock operator, an operator and not an element of the algebra; the opposite algebra takes $A_{\mathrm{opp}}$, and the short form $\mathrm{op}$ is not a token of the corpus |
| $\mathrm{Form}$, $\mathrm{Norm}$, $\langle\ ,\ \rangle$ | The form symbol and its norm, and the bracket, whose subscript records the pair of slots |

## Further Reading

- William Rowan Hamilton, *Lectures on Quaternions* (1853). The original formulation, and the source of the quaternion conjugation and its notation.
- James Cockle, "On a new imaginary in algebra", *Philosophical Magazine* **34** (1849) 37–47. The tessarines, the commutative algebra $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ that the corpus records as the reduced biquaternions, and the earliest occurrence of the hyperbolic versor.
- S. J. Sangwine, T. A. Ell and N. Le Bihan, "Fundamental representations and algebraic properties of biquaternions or complexified quaternions", *Advances in Applied Clifford Algebras* **21** (2011) 607–636. The biquaternion conjugations and the conventions of the complexified algebra in the applied literature.
- Soo-Chang Pei, Ja-Han Chang and Jian-Jiun Ding, "Commutative reduced biquaternions and their Fourier transform for signal and image processing applications", *IEEE Transactions on Signal Processing* **52** (2004) 2012–2022. The reduced biquaternion algebra of the engineering literature, its idempotent decomposition, its ring-valued norm and its transform.
- Max-Albert Knus, Alexander Merkurjev, Markus Rost and Jean-Pierre Tignol, *The Book of Involutions*, Colloquium Publications 44 (American Mathematical Society, 1998). Algebras with involution, the first and the second kind, and the classification of their involutions.
- Nicolas Bourbaki, *Éléments de mathématique* (Hermann, then Springer). The model for a notation fixed once and used without variation.
