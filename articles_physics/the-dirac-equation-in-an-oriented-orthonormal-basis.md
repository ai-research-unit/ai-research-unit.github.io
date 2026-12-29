# __The Dirac Equation in an Oriented Orthonormal Basis__

## Introduction

**The question.** The Dirac equation of the corpus is written in a basis of the algebra built from a root of $+1$ and the two idempotents it defines. A second basis of the same algebra is available, and it contains no idempotent at all: the identity together with the three Hermitian units of an oriented orthonormal frame. What that basis is, what it should be called, and what the equation looks like in it are the subject of this article.

**What is taken as given.** The construction of the basis and the algebra around it are in the mathematical corpus. The frame and the four elements at an axis are *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*The Basis at an Axis*; the Hermitian sector and its intersection with the two closed subspaces is *The Polarized Module of the Biquaternion Algebra*, §*The Minimal Left Ideals and the Hermitian Sector*; the rotor that carries a frame from one axis to another is *Biquaternion Versors and the Orthogonal Group*, §*The Adjoint Action on the Peirce Data*.

**The results.** The four Hermitian units of a frame are the only basis of $\mathbb{B}$ named here that is orthonormal for both scalar forms and Hermitian element by element. What the equation says in that basis can be said without it: the operator squares to a scalar multiple of the identity, it anticommutes with right multiplication by $i\vec u_{\mathrm r}$, and therefore its massive solutions lie in neither of the two values while its massless ones split one apiece. *Read in the basis*, the mass is diagonal, the momenta are not, the zeros are the anti-diagonal, and each value is a pair of linear conditions on the four coordinates. No idempotent enters the construction of the basis; the two values are the eigenspaces of the involution $C=R_{i\vec u_{\mathrm r}}$, and only their projectors $\tfrac12(e_t\pm i\vec u_{\mathrm r})$ are idempotents. The comparison with the basis built from an idempotent, and the constant matrix that relates the two, are *Introduction to the Spin-Half Biquaternion Space*, §*The Closure Built from the Frame*.

## The Four Hermitian Units of a Frame

**The basis.** Let $\vec u_{\mathrm r}$ be a real unit pure element, $(\vec u_{\mathrm r},\vec u_{\mathrm r})=1$, and let $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ be a right-handed orthonormal pair completing it,

$$
(\vec u_{\mathrm r1},\vec u_{\mathrm r1})=(\vec u_{\mathrm r2},\vec u_{\mathrm r2})=1,\qquad
(\vec u_{\mathrm r},\vec u_{\mathrm r1})=(\vec u_{\mathrm r},\vec u_{\mathrm r2})=(\vec u_{\mathrm r1},\vec u_{\mathrm r2})=0,\qquad
\vec u_{\mathrm r}\times\vec u_{\mathrm r1}=\vec u_{\mathrm r2}.
$$

The four elements of the basis are

$$
e_t,\qquad U=i\vec u_{\mathrm r},\qquad U_1=i\vec u_{\mathrm r1},\qquad U_2=i\vec u_{\mathrm r2},
$$

the identity and the three Hermitian units of the frame.

**All four are Hermitian.** A real pure element satisfies $\vec u_k^{*}=-\vec u_k$, so $(i\vec u_k)^{*}=-i\vec u_k^{*}=i\vec u_k$, and $e_t^{*}=e_t$. The unit basis $e_t,\vec e_x,\vec e_y,\vec e_z$ lacks the property, three of its four elements being anti-Hermitian.

**The three units are a Clifford triple.** Each satisfies

$$
(i\vec u_k)^{2}=i^{2}\vec u_k^{2}=e_t,
$$

because $\vec u_k^{2}=-e_t$ for a unit real pure element, and they anticommute pairwise,

$$
\{i\vec u_j,i\vec u_k\}=-(\vec u_j\vec u_k+\vec u_k\vec u_j)=-2(\vec u_j,\vec u_k)e_t=0,\qquad j\ne k .
$$

**The triple generates the algebra.** Three mutually anticommuting involutions generate an algebra of real dimension eight, and the eight products

$$
e_t,\quad i\vec u_k,\quad (i\vec u_j)(i\vec u_k),\quad (i\vec u_{\mathrm r})(i\vec u_{\mathrm r1})(i\vec u_{\mathrm r2})
$$

are linearly independent over $\mathbb{R}$. So the triple generates $\mathbb{B}$, and the four elements above are simultaneously a real basis of the Hermitian sector and a complex basis of the algebra.

**The two readings, and they must not be confused.** The four elements are an $\mathbb{R}$-basis of $\mathbb{B}_{\Psi}$, the Hermitian sector, of real dimension four; and they are a $\mathbb{C}$-basis of $\mathbb{B}$, with determinant $-i$, four complex coefficients and therefore eight real coordinates. Both readings are used below: the first when a real frame is meant, the second when the field is expanded.

**The volume element of the frame.** The product of the three anti-Hermitian units of the frame is a scalar,

$$
\vec u_{\mathrm r}\,\vec u_{\mathrm r1}\,\vec u_{\mathrm r2}=-e_t ,
$$

independently of the frame, and the reversed pair gives $+e_t$. The sign is the handedness, and it is the only place where the orientation of the pair enters: the axis alone does not fix it, and the two completions of an axis differ exactly in this sign.

**The same product in the Hermitian units.** Multiplying the three involutions instead gives $(i\vec u_{\mathrm r})(i\vec u_{\mathrm r1})(i\vec u_{\mathrm r2})=i^{3}(-e_t)=i\,e_t$, a central scalar of modulus one, whose sign reverses with the pair in the same way.

## Three Words, Each Doing Work

**Two bases of the same space, compared.** Let $\mathrm{Sc}$ be the scalar part, so that $\mathrm{Sc}(AB)$ is a symmetric bilinear form and $\mathrm{Sc}(A^{*}B)$ a Hermitian one. The Gram matrices separate the two bases.

| basis | every element Hermitian | Gram of $\mathrm{Sc}(AB)$ | Gram of $\mathrm{Sc}(A^{*}B)$ | normalised to one |
|---|---|---|---|---|
| unit $e_t,\vec e_x,\vec e_y,\vec e_z$ | no, three of four anti-Hermitian | $\mathrm{diag}(1,-1,-1,-1)$ | $I_4$ | yes |
| orthonormal Hermitian $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ | yes, four of four | $I_4$ | $I_4$ | yes |

**Orthonormal, and the word has content.** The second row is $I_4$ in both columns, and no basis of the algebra whose elements are all of unit norm is $I_4$ in both unless its elements are Hermitian and pairwise orthogonal for the symmetric form. Normalisation alone is not the point: the unit basis is normalised and indefinite.

**The signature shows what the substitution is.** On the real span of the unit basis the symmetric scalar form has signature $(1,3)$; on the Hermitian sector it has signature $(4,0)$; and the map $\vec e_k\mapsto i\vec e_k$, with $e_t$ fixed, carries one span onto the other. The substitution is not a change of basis inside one real space, it is the passage from the anti-Hermitian triple to the Hermitian one, and it multiplies the symmetric form by $-1$ on the three spatial directions.

**Oriented, and the orientation is data rather than decoration.** The axis $\vec u_{\mathrm r}$ does not fix the pair completing it: the unit tangent vectors at $\vec u_{\mathrm r}$ form a circle, and any two completions differ by a rotation of that circle. What the pair fixes is the handedness, and by §*The Four Hermitian Units of a Frame* the handedness is the sign of $\vec u_{\mathrm r}\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\mp e_t$. So the basis is not determined by the axis, and the extra datum is one bit.

**And it cannot be fixed once for all axes.** A continuous choice of a unit tangent vector at every axis would be a non-vanishing tangent field on the sphere, and none exists. Every frame is therefore local in the axis, and a global statement has to be made for an arbitrary pair and then shown independent of it — which is what the sections below do.

**Hermitian, and the word is the one that separates.** The first row is oriented and orthonormal too, with Gram $I_4$ in the Hermitian column; what it is not is Hermitian element by element. The word Hermitian names the property that survives the passage from one row to the other, and *sector* names the real span, which is $\mathbb{B}_{\Psi}$ and not the algebra.

## The Name

**The recommendation.** Say **the oriented orthonormal basis of the Hermitian sector**, and use **the orthonormal Hermitian basis** when the context has already fixed the axis and the orientation. Each word does work that no other word does.

| word | what it excludes |
|---|---|
| orthonormal | the indefinite normalisation of the unit basis for the symmetric form |
| Hermitian | the anti-Hermitian spatial part of the unit basis |
| oriented | the free circle of completions of the axis, reduced to one bit |
| sector | the algebra as a whole, which the four elements span only over $\mathbb{C}$ |

**The three names it must not take, with what each of them already means.** *Frame basis* already denotes the operator-level family $iL_{e_\mu}R_{\vec e_{\mathrm{spt}(\mu)}}$, which lives in $\operatorname{End}(\mathbb{B})$ and not in $\mathbb{B}$. *Hermitian frame* and *Hermitian basis* already denote variants of the basis built from an idempotent, in which two of the four elements are not Hermitian; both are fixed in the mathematical corpus, and neither is a set of four Hermitian units.

**The aliases, and they are the same basis at different axes.** The construction has one free parameter, the axis. At the axis of a quantisation direction it is the basis in which the spin component is diagonal on the frame; at the axis of a momentum it is the basis adapted to the momentum; at $\vec u_{\mathrm r}=\vec e_z$ it is the basis in which the two values are read as two blocks. All three are the same construction at three choices of $\vec u_{\mathrm r}$.

**And the relation to the basis built from an idempotent is a constant matrix.** The two sets are bases of the same complex space, and the passage between them is a matrix constant in $E$ and $\vec p$; the matrix, its determinant and its inverse are *Introduction to the Spin-Half Biquaternion Space*, §*The Closure Built from the Frame*. Nothing in the present article depends on that comparison.

## The Field and the Equation

**What this section is.** The expansion and the four lines below are a reading in the basis of the previous section, and nothing else. §*The Invariant Content* states once the six statements they read; every coordinate sentence in the article is one of those six written in $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$.

**The field.** Every element of $\mathbb{B}$ over $\mathbb{C}$ is

$$
\tilde\Xi=a\,e_t+b\,i\vec u_{\mathrm r}+c\,i\vec u_{\mathrm r1}+d\,i\vec u_{\mathrm r2},\qquad a,b,c,d\in\mathbb{C},
$$

four complex coordinates, eight real ones. The coordinates are the components of the field along the identity and the three spin directions of the frame, which is the reading the basis was built for.

**The equation.** With the corpus's action at fixed momentum, $\mathcal{D}\tilde Q=iE\,\tilde Q\vec u_{\mathrm r1}-\sum_{\imath} ip_{\imath}\,\vec e_{\imath}\tilde Q\vec u_{\mathrm r2}$, the equation $\mathcal{D}\tilde\Xi=m\tilde\Xi$ written in the canonical frame $\vec u_{\mathrm r}=\vec e_z$, $\vec u_{\mathrm r1}=\vec e_x$, $\vec u_{\mathrm r2}=\vec e_y$ is four lines:

$$
\begin{aligned}
i p_2\,a+p_1\,b+(E-p_3)\,c&=m\,a,\\
-p_1\,a-i p_2\,b+i(p_3-E)\,d&=m\,b,\\
(E+p_3)\,a-i p_2\,c+i p_1\,d&=m\,c,\\
i(E+p_3)\,b+i p_1\,c+i p_2\,d&=m\,d.
\end{aligned}
$$

A rotated frame gives the same equation with the components taken along that frame; the four lines are the coordinate form of one operator.

**What the four lines show, read in this basis.** The mass term is $m\,\mathrm{id}$ and therefore sits on the diagonal $ma,mb,mc,md$; that much is a property of the scalar and not of the basis. Every off-diagonal entry is a momentum, so the mixing is entirely kinetic, which is the coordinate form of $\mathcal{D}:V_\pm\to V_\mp$. The zeros are the anti-diagonal, $(1,4),(2,3),(3,2),(4,1)$: no line couples $a$ directly to $d$, or $b$ to $c$. The pattern is the display of the grading in this coordinate order, and the next paragraph says why it is there.

**Why the zeros are where they are.** The action is the sum of two terms, $iE\,R_{\vec u_{\mathrm r1}}$ and $-\sum_{\imath} ip_{\imath} L_{\vec e_{\imath}}R_{\vec u_{\mathrm r2}}$. Right multiplication by $i\vec u_{\mathrm r1}$ and by $i\vec u_{\mathrm r2}$ moves a coordinate along the Clifford triple in a fixed way, and the two moves do not reach the pairs $(a,d)$ and $(b,c)$; hence the vanishing entries. The pattern is a property of the operator in this basis and not an accident of a momentum value.

## Any Oriented Orthonormal Basis, and Why the Coordinates Are Complex

**The claim, in two halves.** The field can be expanded in *any* oriented orthonormal basis of the algebra and the equation has the same content in every one; and the coordinates must be complex for the expansion to reach all of $\mathbb{B}$. The first half is linear algebra; the second is what makes "any basis" mean "the whole biquaternion space" rather than one real subspace of it. Neither half weakens the operator: §*The Operator* fixes $\mathcal D$ before any basis is named.

**The first half: the matrices are similar, the invariants transfer.** Let $B$ be the matrix whose columns are the coordinates of the chosen basis, so that a change of basis acts by $M\mapsto B^{-1}MB$ on the matrix of $\mathcal D$. Similar matrices share every invariant that is defined without coordinates:

| invariant | why it survives a change of basis |
|---|---|
| $\mathcal D^{2}=(E^{2}-\vec p^{\,2})\,\mathrm{id}$ | $B^{-1}\mathcal D^{2}B=(E^{2}-\vec p^{\,2})\,\mathrm{id}$ |
| the spectrum $\pm\sqrt{E^{2}-\vec p^{\,2}}$, each twice, and $\operatorname{tr}\mathcal D=0$ | similarity preserves eigenvalues and trace |
| $\{C,\mathcal D\}=0$ and $\mathcal D:V_\pm\to V_\mp$ | both are statements about operators, not entries |
| the mass shell and $\dim_{\mathbb C}\ker(\mathcal D-m)$ on it | kernel dimension is a similarity invariant |
| the mass as $m\,\mathrm{id}$ | a central scalar is the identity in every basis |

**The second half: complex coordinates are necessary, and that is the point.** The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are an $\mathbb{R}$-basis of the Hermitian sector $\mathbb{B}_\Psi$, of real dimension four, and a $\mathbb{C}$-basis of the whole algebra, of determinant $\pm i$. With **real** coefficients they span only $\mathbb{B}_\Psi$; with **complex** coefficients they span $\mathbb{B}$, four complex coordinates, eight real. The massive Dirac field is not in $\mathbb{B}_\Psi$ — the mass term carries a Hermitian element out of the sector, as *The Dirac Field Is in $\mathbb{B}$* records — so the coordinates that cover the field are necessarily complex. "Any oriented orthonormal basis" therefore means "any oriented orthonormal basis **with complex coordinates**", and that is exactly the statement that the expansion covers all of $\mathbb{B}$.

**What a change of basis does and does not change.** The operator, its spectrum, its kernel, the grading, and the mass are fixed. The *reading* is not:

| fixed by the algebra | a reading in a particular basis |
|---|---|
| $\mathcal D$, $C$, the two values $V_\pm$ | the conditions $b=\pm a$, $d=\mp ic$ on the four coordinates |
| the mass as $m\,\mathrm{id}$ | "the mass is the four diagonal entries" |
| $\{C,\mathcal D\}=0$ | the *pattern* of vanishing entries (here the anti-diagonal) |
| the Born weight $2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ | a plain sum of squares $\sum_i\lvert a_i\rvert^{2}$ in every basis orthonormal for $\mathrm{Sc}(A^{*}B)$ — the unit basis and this one both qualify; in a general basis it carries the Gram $G_{ij}=\mathrm{Sc}(B_i^{*}B_j)$ |

The value conditions and the zero pattern are the readings that this basis simplifies; the norm is not one of them, because the unit basis already gives a plain sum of squares for it.

**What the two bases differ in, and what nothing differs in.** The unit basis is not a poorer basis; it is a different display. Three things separate the two, and none of them is the equation:

| | unit basis $e_t,\vec e_x,\vec e_y,\vec e_z$ | Hermitian basis $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ |
|---|---|---|
| $\mathbb{C}$-basis of $\mathbb{B}$, complex coordinates | yes | yes |
| Gram of $\mathrm{Sc}(A^{*}B)$ — the Born weight | $I_4$ | $I_4$ |
| Gram of $\mathrm{Sc}(AB)$ — the symmetric form | $\mathrm{diag}(1,-1,-1,-1)$ | $I_4$ |
| real coordinates span | the real quaternions $\mathbb{H}$, a subalgebra | the Hermitian sector $\mathbb{B}_\Psi$, not a subalgebra |
| every element Hermitian | no: the three spatial units are anti-Hermitian | yes: all four |

The equation, its spectrum, its mass shell and the Born weight are identical in both. What changes is (i) which of the two scalar forms is the identity — the symmetric form is indefinite on the unit basis, with signature $(1,3)$, which is the Minkowski signature of the four coordinate directions and is why the corpus reserves the word *orthonormal* for the basis that is $I_4$ in both; and (ii) which real form the real coordinates cut out — the unit basis's real span is the quaternion subalgebra $\mathbb{H}$, while the Hermitian basis's is $\mathbb{B}_\Psi$. A Hermitian element $Q=Q^{*}$ has real coordinates in the second and coordinates $(\text{real},\ i\,\text{real},\ i\,\text{real},\ i\,\text{real})$ in the first; the set of Hermitian elements is the same, only the bookkeeping of which coordinates are real changes.

**The comparison, carried out on three solved problems.** §*The Invariant Content* says the equation is the same in every basis; §*The Solution in the Coefficient Basis* of each of the three worked cases shows it. There the boost, the step and the trembling are solved in the unit basis itself, with $\mathcal D$ unchanged, and every four-number answer comes back to the last printed digit while the structures exchange places: the boost array becomes $S(\omega)$ entry for entry, the value conditions become the relations $c=\mp ib$ (value $L$, value $R$), the current becomes the spatial pair of coordinates against the time-axis pair, and the trembling becomes the transfer of weight from one pair to the other. That is what a basis change can do and all it can do: it moves the trivialities, not the numbers.

**"Any basis", not "any axis".** The one thing a change of basis does not supply is a change of axis. The value split is $C=R_{i\vec u_{\mathrm r}}$, built from the axis and its oriented completion; a basis change at fixed $\vec u_{\mathrm r}$ leaves $C$ and the two values alone, while a change of axis carries them to different subspaces. The free data are the axis $\vec u_{\mathrm r}$ and the one bit of handedness of $(\vec u_{\mathrm r1},\vec u_{\mathrm r2})$; the basis is a display on top of them, and choosing it freely is not the same as choosing the axis freely.

## The Invariant Content

**Six statements, and no basis enters any of them.** The rest of the article reads them in the frame basis, and every reading is marked as such.

**1. The field.** $\tilde\Xi\in\mathbb{B}$, $\dim_{\mathbb{C}}\mathbb{B}=4$, $\dim_{\mathbb{R}}\mathbb{B}=8$, with the star ${}^{*}$, the scalar part $\mathrm{Sc}$ and the norm of *Algebra and Element Conventions*.

**2. The operator.** $\mathcal{D}=iE\,R_{\vec u_{\mathrm r1}}-\sum_{\imath} ip_{\imath}\,L_{\vec e_{\imath}}R_{\vec u_{\mathrm r2}}$, a sum of left and right multiplications of the algebra by fixed elements. The axis and its pair are data; no basis of $\mathbb{B}$ is named.

**3. Its square.** $\mathcal{D}^{2}=(E^{2}-\vec p^{\,2})\,\mathrm{id}$ and $\operatorname{tr}\mathcal{D}=0$, so the spectrum is $\pm\sqrt{E^{2}-\vec p^{\,2}}$, each twice. The cross terms vanish because $R_{\vec u_{\mathrm r1}}$ and $R_{\vec u_{\mathrm r2}}$ commute with one another and with every $L$, and because $\vec u_{\mathrm r1}^{2}=\vec u_{\mathrm r2}^{2}=-e_t$.

**4. The value operator.** Put $C=R_{i\vec u_{\mathrm r}}$. Since $\vec u_{\mathrm r}^{2}=-e_t$ and $i^{2}=-e_t$, the *product* squares to $(i\vec u_{\mathrm r})^{2}=(-e_t)(-e_t)=+e_t$, so $C^{2}=\mathrm{id}$; the two values are its eigenspaces,

$$
V_+=\ker(C-\mathrm{id})=\mathbb{B}P_+,\qquad V_-=\ker(C+\mathrm{id})=\mathbb{B}P_-,\qquad P_\pm=\tfrac12\bigl(e_t\pm i\vec u_{\mathrm r}\bigr).
$$

This is the definition of the two values. It names the axis and nothing else.

**5. The grading.** $\{C,\mathcal{D}\}=0$ at every momentum, because $i\vec u_{\mathrm r}$ anticommutes with $\vec u_{\mathrm r1}$ and with $\vec u_{\mathrm r2}$:

$$
\{R_{i\vec u_{\mathrm r}},R_{\vec u_{\mathrm r1}}\}=R_{\,i\vec u_{\mathrm r}\vec u_{\mathrm r1}+i\vec u_{\mathrm r1}\vec u_{\mathrm r}}=0,\qquad
\{R_{i\vec u_{\mathrm r}},R_{\vec u_{\mathrm r2}}\}=0 .
$$

Hence $\mathcal{D}:V_\pm\to V_\mp$, and then $\ker(\mathcal{D}-m)\cap V_\pm=0$ for $m\ne0$: no massive solution lies in a value. For $m=0$ the kernel meets each value in one complex dimension, which is the invariant content of the sentence that the mass couples the two values.

**6. The mass.** $m\,\mathrm{id}$ commutes with $\mathcal{D}$, with $C$ and with everything else, so a sentence that calls the mass diagonal states nothing about the field.

**Every sentence below that names a coordinate is a reading of one of these six in $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$.**

## The Two Values

**The split, as the eigenspaces of one operator.** The two values are not two blocks of this basis, and they are not primarily a pair of conditions. They are the eigenspaces of $C=R_{i\vec u_{\mathrm r}}$, statement 4 above: $V_\pm=\ker(C\mp\mathrm{id})=\mathbb{B}P_\pm$. The operator is built from the axis alone, so the two spaces are defined at every axis.

**The same two spaces, read in this basis.** Written out in $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$, the eigenvalue equation $C\tilde\Xi=\pm\tilde\Xi$ becomes a pair of linear conditions on the four coordinates,

$$
V_+:\ b=a,\quad d=-ic;\qquad V_-:\ b=-a,\quad d=ic .
$$

These are a reading of $\ker(C\mp\mathrm{id})$ and not its definition, and **they are not covariant as written**: $a,b,c,d$ are the coordinates at *this* axis in *this* basis, and the same two spaces read in another basis are a different pair of conditions. What is the same in every basis is $C$.

**The recovery, and it is two additions.** What is being inverted is the identity $\tilde\Xi=\tilde\Xi P_++\tilde\Xi P_-$, which holds in every basis; in this one it reads

$$
\tilde\Xi_{V_+}=a_+\bigl(e_t+i\vec u_{\mathrm r}\bigr)+c_+\bigl(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2}\bigr),\qquad
\tilde\Xi_{V_-}=a_-\bigl(e_t-i\vec u_{\mathrm r}\bigr)+c_-\bigl(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}\bigr),
$$

$$
a_\pm=\tfrac12(a\pm b),\qquad c_\pm=\tfrac12(c\pm id),
$$

and the two values sum back to $\tilde\Xi$ exactly. So the two values are the even and odd parts of $(a,b)$ and of $(c,d)$: nothing is hidden, and nothing is missing.

**Where the value sits.** In a basis in which the value is an address, two coordinates belong to one value and two to the other. Here the value is a relation among the coordinates: two linear conditions, one pair in the first two and one pair in the last two. The price of the other reading is paid in this one, and neither is the value itself.

## What the Name Does Not Buy

**No reduction.** A Dirac field has eight real coordinates in every basis of $\mathbb{B}$, this one included. The basis makes each coordinate point along an observable direction; it does not make the field an observable.

**No diagonal operator.** The mass is a scalar, so it is diagonal in every coordinate system and says nothing; the mixing is kinetic, and no basis of the algebra makes the whole operator diagonal, since its four lines couple every coordinate to some momentum.

**No block form.** A block form would need a splitting of the four coordinates into two pairs that the operator respects, and this basis does not supply one: its zeros are single entries and not whole blocks.

**No global frame without a connection.** Made momentum-dependent, the frame varies from point to point, and differentiating coordinates taken in it produces a connection term. The structure is not eliminated by the choice of basis.

**And one thing it does buy.** For one fermion with a definite spin axis there is one axis and one pair to choose, the basis exists, and the four coordinates are the field's components along the identity and the three spin directions. That is the whole gain, and it is the reason the basis is the one the corpus prefers.

## The Operator

**The matrix.** In the basis $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ the action is

$$
\mathcal{D}=\begin{pmatrix}
ip_2 & p_1 & E-p_3 & 0\\
-p_1 & -ip_2 & 0 & i(p_3-E)\\
E+p_3 & 0 & -ip_2 & ip_1\\
0 & i(E+p_3) & ip_1 & ip_2
\end{pmatrix}.
$$

**Its square.** The matrix satisfies

$$
\mathcal{D}^{2}=(E^{2}-\vec p^{2})\,\mathrm{id},
$$

so the four lines are the Dirac equation and its companion; the verification is one multiplication.

**Its spectrum.** The characteristic polynomial is

$$
\det(\mathcal{D}-\lambda\,\mathrm{id})=\bigl(\lambda^{2}-(E^{2}-\vec p^{\,2})\bigr)^{2},
$$

so the spectrum is $\pm\sqrt{E^{2}-\vec p^{\,2}}$, each eigenvalue twice, and the trace vanishes. The four lines are therefore the Dirac equation and its conjugate in one matrix, and the doubling is the doubling of the two values.

**What the matrix shows and what it does not.** It shows the momenta mixing and the anti-diagonal zeros, and it shows the mass on the diagonal, which every basis would show since the mass is a scalar. It does not show the two values as blocks, and it cannot: the values are the eigenspaces of $C$, and a split of four coordinates into two pairs is not one of them.

## Structural Facts

**All of the following hold at every real unit axis $\vec u_{\mathrm r}$ and every right-handed completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$.** Each is an identity in the axis and the pair, checked in exact arithmetic at the canonical frame and at a one-parameter rotated frame. None is an example. Rows that name coordinates are readings in that frame; the rest are identities in the algebra and hold in every basis.

| statement | holds |
|---|---|
| $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ is a $\mathbb{C}$-basis with $\det=-i$ and an $\mathbb{R}$-basis of $\mathbb{B}_{\Psi}$ | yes |
| $(i\vec u_k)^{*}=i\vec u_k$ and $e_t^{*}=e_t$ | yes |
| $(i\vec u_k)^{2}=e_t$ and $\{i\vec u_j,i\vec u_k\}=0$ for $j\ne k$ | yes |
| $\vec u_{\mathrm r}\vec u_{\mathrm r1}\vec u_{\mathrm r2}=-e_t$, and $+e_t$ for the reversed pair | yes |
| the Gram matrix of $\mathrm{Sc}(AB)$ is $I_4$ on this basis and $\mathrm{diag}(1,-1,-1,-1)$ on the unit basis; that of $\mathrm{Sc}(A^{*}B)$ is $I_4$ on both | yes |
| $\mathcal{D}^{2}=(E^{2}-\vec p^{\,2})\,\mathrm{id}$ and $\det(\mathcal{D}-\lambda)=(\lambda^{2}-E^{2}+\vec p^{\,2})^{2}$ | yes |
| in $\tilde\Xi=a\,e_t+b\,i\vec u_{\mathrm r}+c\,i\vec u_{\mathrm r1}+d\,i\vec u_{\mathrm r2}$ the mass is a scalar coefficient and every mixing entry is a momentum | yes |
| the zeros of $\mathcal{D}$ in this coordinate order are exactly the anti-diagonal $(1,4),(2,3),(3,2),(4,1)$ | yes |
| value $+$ $\Leftrightarrow b=a$ and $d=-ic$; value $-$ $\Leftrightarrow b=-a$ and $d=ic$ | yes |
| $a_\pm=\tfrac12(a\pm b)$ and $c_\pm=\tfrac12(c\pm id)$ recover $\tilde\Xi_{V_\pm}$ and sum back to $\tilde\Xi$ | yes |
| the four component lines of §*The Field and the Equation* equal $(\mathcal{D}-m\,\mathrm{id})$ applied to the coordinate column | yes |
| the basis at $\vec u_{\mathrm r}$ is carried to the basis at a rotated axis by the adjoint action of the rotor | yes |

## The Count, in Exact Arithmetic

**Every number in this article was recomputed in exact arithmetic on the algebra**, with $\mathrm{Sc}$ the scalar part and the canonical frame $\vec u_{\mathrm r}=\vec e_z$, $\vec u_{\mathrm r1}=\vec e_x$, $\vec u_{\mathrm r2}=\vec e_y$.

| quantity | value | residual |
|---|---|---|
| $(i\vec u_k)^{2}-e_t$ on the three units | $0$ | $0$ |
| $\{i\vec u_j,i\vec u_k\}$, $j\ne k$ | $0$ | $0$ |
| $(i\vec u_k)^{*}-i\vec u_k$ | $0$ | $0$ |
| Gram of $\mathrm{Sc}(AB)$ on $e_t,\vec e_x,\vec e_y,\vec e_z$ | $\mathrm{diag}(1,-1,-1,-1)$ | $0$ |
| Gram of $\mathrm{Sc}(A^{*}B)$ on the unit basis | $I_4$ | $0$ |
| Gram of $\mathrm{Sc}(AB)$ and of $\mathrm{Sc}(A^{*}B)$ on the orthonormal Hermitian basis | $I_4$, $I_4$ | $0$ |
| $\vec u_{\mathrm r}\vec u_{\mathrm r1}\vec u_{\mathrm r2}+e_t$ | $0$ | $0$ |
| $(i\vec u_{\mathrm r})(i\vec u_{\mathrm r1})(i\vec u_{\mathrm r2})-i e_t$ | $0$ | $0$ |
| $\mathcal{D}^{2}-(E^{2}-\vec p^{\,2})\,\mathrm{id}$ | $0$ | $0$ |
| $\det(\mathcal{D}-\lambda\,\mathrm{id})-(\lambda^{2}-E^{2}+\vec p^{\,2})^{2}$ | $0$ | $0$ |
| the zeros of $\mathcal{D}$ in the frame coordinate order | the anti-diagonal $(1,4),(2,3),(3,2),(4,1)$ | $0$ |
| $\det$ of the basis matrix of $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ | $-i$ | $0$ |
| $a_\pm=\tfrac12(a\pm b)$, $c_\pm=\tfrac12(c\pm id)$ recovered and summed | $\tilde\Xi_{V_+}+\tilde\Xi_{V_-}=\tilde\Xi$ | $0$ |
| the four component lines minus $(\mathcal{D}-m\,\mathrm{id})$ applied to the column | $0$ | $0$ |

**What the table says.** The two Gram rows are the content of §*Three Words, Each Doing Work*: the unit basis is orthonormal for one form and indefinite for the other, and only the Hermitian frame is orthonormal for both. The remaining rows are the operator: one square, one characteristic polynomial, one pattern of zeros, no parameter entering.

## What the Basis Does Not Claim

- **It does not replace the operator.** $\mathcal{D}$ is fixed from its definition, as the two products $R_{\vec u_{\mathrm r1}}$ and $L_{\vec e_{\imath}}R_{\vec u_{\mathrm r2}}$; no coordinate choice enters.
- **It does not diagonalise anything.** The mass is a scalar and hence diagonal in any coordinates; the momenta are not, and no basis of the algebra makes the whole operator diagonal.
- **It does not fix the handedness.** Reversing the pair $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ changes the sign of the two transverse coordinates and the sign of the volume element; only the axis and the partition of the plane into two oriented circles are canonical.
- **It does not reduce the field.** Eight real coordinates, no second kind of field.
- **It supplies no dynamics, no mass value and no species count.**

## Summary

- **One basis, four Hermitian elements.** $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are four Hermitian involutions, the three units pairwise anticommuting, an $\mathbb{R}$-basis of the Hermitian sector and a $\mathbb{C}$-basis of the algebra.
- **The name, each word spent.** *Oriented orthonormal basis of the Hermitian sector*: orthonormal for both scalar forms, Hermitian element by element, oriented by the handedness of the pair, and a sector and not the algebra over $\mathbb{R}$.
- **The equation in four lines.** The operator squares to $(E^{2}-\vec p^{\,2})\,\mathrm{id}$ and anticommutes with $C=R_{i\vec u_{\mathrm r}}$, so it is off-diagonal in the $C$-grading; read in this basis, the mass is diagonal, the momenta off-diagonal, and the zeros are the anti-diagonal.
- **The two values are eigenspaces.** $V_\pm=\ker(C\mp\mathrm{id})$. Read in this basis they are the relations $b=\pm a$, $d=\mp ic$, recovered by two additions; the value is not an address in this basis.
- **What the basis does not buy.** No reduction of the eight real coordinates, no diagonal operator, no block form, no global frame without a connection.
- **Any orthonormal basis with complex coordinates.** The operator, its spectrum, the grading and the mass are the same in every such basis, and the unit basis $e_t,\vec e_x,\vec e_y,\vec e_z$ is one of them. The three worked cases solve their problems in it: the four numbers come back unchanged while the boost array, the value conditions, the current and the trembling change their display — the trivialities move, the numbers do not.
- **Nothing projected in the basis.** The basis is built from the frame alone. The value projectors $P_\pm=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ are built from the axis, and at $\vec u_{\mathrm r}=\vec e_z$ they are the ones the residual coordinates use, so the *split into two values* is not projector-free; what is projector-free is the *coordinate basis*. The basis built from a projector and the constant matrix relating the two are *Introduction to the Spin-Half Biquaternion Space*, §*The Closure Built from the Frame*.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong\mathsf{M}_2(\mathbb{C})$, and $\mathrm{Cl}_{3,0}$ over $\mathbb{R}$ |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | the anti-Hermitian and Hermitian sectors, the $\mp1$ eigenspaces of the Hermitian adjoint |
| ${}^{*}$ | the Hermitian adjoint: antilinear, an algebra antihomomorphism, fixing $\mathbb{B}_{\Psi}$ |
| ${}^{\natural}$, $\bar{\cdot}$ | the quaternion conjugation and the complex conjugation, with ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ |
| $\vec u_{\mathrm r}$ | the axis: real, unit, anti-Hermitian, $\vec u_{\mathrm r}^{\,2}=-e_t$ |
| $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ | the right-handed orthonormal pair completing the axis, $\vec u_{\mathrm r}\times\vec u_{\mathrm r1}=\vec u_{\mathrm r2}$ |
| $U,U_1,U_2$ | the three Hermitian units $i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$, each squaring to $e_t$ |
| $\tilde u_{\mathrm r}$ | the rotor $\cos\frac{\theta}{2}e_t+\sin\frac{\theta}{2}\vec n$, unitary, $\tilde u_{\mathrm r}\tilde u_{\mathrm r}^{*}=e_t$ |
| $\mathrm{Sc}$ | the scalar part, giving the symmetric form $\mathrm{Sc}(AB)$ and the Hermitian form $\mathrm{Sc}(A^{*}B)$ |
| $2\,\mathrm{Sc}$ | twice the scalar part, the trace in the $2\times2$ image |
| $\mathcal{D}$ | the Dirac action at fixed momentum, $iE\,R_{\vec u_{\mathrm r1}}-\sum_{\imath} ip_{\imath}\,L_{\vec e_{\imath}}R_{\vec u_{\mathrm r2}}$ |
| $C$ | the value operator $R_{i\vec u_{\mathrm r}}$, an involution anticommuting with $\mathcal{D}$ |
| $V_\pm$ | the two values, $\ker(C\mp\mathrm{id})=\mathbb{B}P_\pm$; read in this basis as $b=\pm a$, $d=\mp ic$ |
| $\tilde\Upsilon_\Phi$ | the Dirac symbol on the modes, $i\nu'_t e_t+\vec\nu_\Phi\!\cdot\!\vec e$ |
| $\tilde\varrho$ | the density element $\tfrac12(e_t+i\vec s)$ with $\lvert\vec s\rvert\le1$ |

## Further Reading

- [Worked Case: A Boosted Spin-Half State](worked-case-a-boosted-spin-half-state.html), for the boost solved in the four notations of this article, the last of them in the unit basis.
- [Worked Case: A Fermion at a Potential Step](worked-case-a-fermion-at-a-potential-step.html), for the step solved in the four notations, and for the four regimes.
- [Worked Case: The Velocity of a Dirac Electron](worked-case-the-velocity-of-a-dirac-electron.html), for the trembling of the current read off the two block norms, and for the same answer in the unit basis, where the blocks are the coordinate pairs.
- [The Dirac Field Is in $\mathbb{B}$, Not in $\operatorname{End}(\mathbb{B})$](the-dirac-field-is-in-b-not-in-end-b-the-dirac-operator-is-in-end-b.html), for the level at which the field and the operator live.
- [Introduction to the Spin-Half Biquaternion Space](../articles_maths/the-spin-half-biquaternion-space.html), for the carrier built from the frame, the carrier built from an idempotent, and the constant matrix between them.
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](../articles_maths/the-peirce-basis-of-the-biquaternion-algebra.html), for the four elements at an axis and the frame group.
- [Biquaternion Versors and the Orthogonal Group](../articles_maths/biquaternion-versors-and-the-orthogonal-group.html), for the rotor whose adjoint action carries one frame to another.
- [The Polarized Module of the Biquaternion Algebra](../articles_maths/the-polarized-module-of-the-biquaternion-algebra.html), for the Hermitian sector and its intersection with the two minimal left ideals.
- [The Two Halves over $\mathbb{C}$: Hermitian and Anti-Hermitian](../articles_maths/the-two-halves-over-c-hermitian-and-anti-hermitian.html), for the sectors that the star separates.
- [The Free Dirac Equation in Biquaternionic Form](the-free-dirac-equation-in-biquaternionic-form.html), for the chiral pair, the value rule and the massless case.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), for the state set and the Born weight.
- [Operator Chirality on the Biquaternion Algebra](biquaternion-physical-interpretation-of-operator-chirality.html), for the involution $-iR_{\vec u}$ and the argument that the lab chirality is an operator.
