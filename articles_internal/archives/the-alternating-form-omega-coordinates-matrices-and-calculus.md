# __The Alternating Form $\omega$: Coordinates, Matrices, Calculus and the Two-Qubit Image__

## Introduction

**One form, written every way.** The corpus defines the holomorphic symplectic form $\omega$ on $\mathbb{C}^2$ in [The Three Canonical Forms on $\mathbb{C}^2$](../../articles_maths/the-three-canonical-forms-on-c2.html) and uses it in [The Duo-Complex Bridge](../../articles_physics/the-two-commuting-complex-triples.html) for the concurrence. Neither article prints it exhaustively. This one does: the coordinate expansion, twelve worked values, the four matrix images, the differential calculus, the symmetry group, and the tensor square with its sixteen terms set out one by one.

**Why a whole note for one two-by-two determinant.** Because $\omega$ is the form that behaves like nothing else in the corpus. It is complex-valued and it is a volume form; it vanishes on every complex line and it measures the real area of the parallelogram; its matrix is minus the Pauli image of $\vec e_y$; its exponential produces the Hamiltonian flows; and its tensor square is the concurrence. Each of those sentences is a different picture of the same object, and a reader who has only one of them will misread the other four.

**The claim of the note.** $\omega$ is the determinant, read on a pair of vectors. Every property below is a property of the determinant: $\omega$ is an element of $\Lambda^{2}(\mathbb{C}^{2})^{*}$, a one-dimensional complex space, and the choice of the basis $e_1,e_2$ identifies it with the number $1$.

**What is new here and what is not.** Nothing mathematical is new. The form, its Gram matrix, its isotropy and the identity $\omega\otimes\omega(\vartheta_{\mathrm{stt}},\vartheta_{\mathrm{stt}})=2\det c$ are all in the corpus. What this note adds is the exhaustive tabulation, the differential identities with their proofs, and the numerical checks that pin every constant. Where a statement is new to the corpus it is marked as an observation, and the observation is a reading of an identity and not a theorem.

**The order of the note.** *Conventions*. *What $\omega$ Is, Said Three Ways*. *Without Matrices*, the coordinate form with worked values. *With Matrices*, the four images. *Calculus*, the change-of-variables law, its infinitesimal form, the pullback, closedness, the Hamiltonian flow. *The Symmetry Group*. *Arity*, the tensor square and the parity. *What $\omega$ Is Not*. Then the summary, the notation and the reading.

**Every claim below was recomputed on at most a hundred random elements** in complex floating point, and the largest deviation is quoted where it is nonzero. The checks are of the form "two expressions agree to $10^{-13}$", which is what a correct identity gives and what a wrong sign does not.

## Conventions

**The space.** $\mathbb{C}^2=\{(Q_{\blacktriangle},Q_{\blacktriangledown})\}$ with the complex basis $e_1=(1,0)$, $e_2=(0,1)$. A point is $Q=Q_{\blacktriangle}e_1+Q_{\blacktriangledown}e_2$.

**The two real coordinate systems.** The first splits each complex coordinate, $Q_{\blacktriangle}=q_{\blacktriangle}+iq'_{\blacktriangle}$ and $Q_{\blacktriangledown}=q_{\blacktriangledown}+iq'_{\blacktriangledown}$, with real $q$'s. The real basis is $e_1,ie_1,e_2,ie_2$ in that order, so the real coordinate column is $(q_{\blacktriangle},q'_{\blacktriangle},q_{\blacktriangledown},q'_{\blacktriangledown})$. The second is the null system $u(Q)=Q_{\blacktriangle}+iQ_{\blacktriangledown}$, $v(Q)=Q_{\blacktriangle}-iQ_{\blacktriangledown}$, with dual basis $e_u=\tfrac12(e_1-ie_2)$ and $e_v=\tfrac12(e_1+ie_2)$, so that $u(e_u)=v(e_v)=1$ and $u(e_v)=v(e_u)=0$.

**The three companion forms.** $H(Q_1,Q_2)=Q_{1\blacktriangle}\overline{Q_{2\blacktriangle}}+Q_{1\blacktriangledown}\overline{Q_{2\blacktriangledown}}$, $\mathbb{C}$-sesquilinear and definite; $B(Q_1,Q_2)=Q_{1\blacktriangle}Q_{2\blacktriangle}+Q_{1\blacktriangledown}Q_{2\blacktriangledown}$, $\mathbb{C}$-bilinear and symmetric; $\omega$, defined in the next section, $\mathbb{C}$-bilinear and alternating. The letter $B$ is the $\mathbb{C}^2$ corpus's, and it is not the vector modulus of the biquaternion layer.

**The Pauli image.** $\mathsf M_2:\mathbb{B}\to M_2(\mathbb{C})$ sends $e_t\mapsto\mathrm I_2$, $\vec e_x\mapsto-i\sigma_1$, $\vec e_y\mapsto-i\sigma_2$, $\vec e_z\mapsto-i\sigma_3$, extended over $\mathbb{C}$ by linearity. Its determinant is the quaternionic norm, $\det\mathsf M_2(\tilde Q)=N(\tilde Q)=\sum_{\imath} Q_{\imath}^2$.

**The named matrices.** On a single real coordinate pair $(q,q')$ the multiplication by $i$ is the block $J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$; the alternating matrix is $\Omega=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, so $\Omega=-J$ blockwise. On $\mathbb{C}^2$ read as a complex vector space, multiplication by $i$ is $i\mathrm I_2$, of complex determinant $i^{2}=-1$, and that is the operation which appears in the anti-invariance law. The two uses of $J$ — blockwise and complex — are kept apart below, and the distinction matters at exactly one place, the last row of the table of worked instances.

**Real and imaginary parts are taken coefficientwise**, on a complex number that is the value of a form. They are real-valued forms on the real four-space.

## What $\omega$ Is, Said Three Ways

**The definition.**

$$
\omega(Q_1,Q_2)=Q_{1\blacktriangle}Q_{2\blacktriangledown}-Q_{1\blacktriangledown}Q_{2\blacktriangle} .
$$

**First reading: it is a determinant.** Let $M$ be the $2\times2$ matrix whose two rows are $Q_1$ and $Q_2$,

$$
M=\begin{pmatrix}Q_{1\blacktriangle}&Q_{1\blacktriangledown}\\ Q_{2\blacktriangle}&Q_{2\blacktriangledown}\end{pmatrix}.
$$

Then $\omega(Q_1,Q_2)=\det M$. The first term of the definition is the product of the diagonal of $M$ and the second is the product of the antidiagonal, so the definition *is* the Leibniz formula in two dimensions. This reading is the reason $\omega$ measures area and the reason $\omega(Q,Q)=0$: the rows of $M$ coincide.

**Second reading: it is a two-form.** Write $\omega=dQ_{\blacktriangle}\wedge dQ_{\blacktriangledown}$ and evaluate the wedge product on the pair of vectors $Q_1,Q_2$ in the sense

$$
(dQ_{\blacktriangle}\wedge dQ_{\blacktriangledown})(Q_1,Q_2)=Q_{1\blacktriangle}Q_{2\blacktriangledown}-Q_{1\blacktriangledown}Q_{2\blacktriangle}.
$$

The two readings agree term by term: the wedge rule antisymmetrises the two orderings of the two coordinate functions.

**Third reading: it is the Levi-Civita contraction.** With the totally antisymmetric symbol $\varepsilon_{jk}$ in two indices, normalised by $\varepsilon_{12}=1$,

$$
\omega(Q_1,Q_2)=\varepsilon_{jk}Q_1^{\,j}Q_2^{\,k},
$$

where $Q^{\,1}=Q_{\blacktriangle}$ and $Q^{\,2}=Q_{\blacktriangledown}$. The three readings are one formula, and every statement below can be checked in whichever reading is shortest.

| reading | the object | what it makes obvious |
| --- | --- | --- |
| determinant | $\det(Q_1,Q_2)$ as rows | alternation, multiplicativity under change of basis, rank criterion |
| two-form | $dQ_{\blacktriangle}\wedge dQ_{\blacktriangledown}$ | closedness, exactness, wedge identities, holomorphic type $(2,0)$ |
| symbol | $\varepsilon_{jk}Q_1^{\,j}Q_2^{\,k}$ | the $2\times2$ matrix $\Omega$, the tensor square, index gymnastics |

**The one-line consequence.** The three readings make the same two facts immediate: $\omega(Q,Q)=0$ for every $Q$ (a vector spans no area with itself) and $\omega(Q_1,Q_2)=0$ whenever $Q_2=\lambda Q_1$ (a dependent pair spans none). The converse of the second is a theorem and is proved below.

## Without Matrices: The Coordinate Form

**The expansion onto real coordinates.** Put $Q_1=(a+ib,\,c+id)$ and $Q_2=(e+if,\,g+ih)$ with real $a,b,c,d,e,f,g,h$. Then

$$
\begin{aligned}
\omega(Q_1,Q_2)&=(a+ib)(g+ih)-(c+id)(e+if)\\
&=\bigl(ag-bh-ce+df\bigr)+i\bigl(ah+bg-cf-de\bigr).
\end{aligned}
$$

**The real and imaginary parts are two real symplectic forms.**

$$
\operatorname{Re}\omega=ag-ce-bh+df,\qquad \operatorname{Im}\omega=ah+bg-cf-de .
$$

Read as real two-forms on the four real coordinates,

$$
\operatorname{Re}\omega=dq_{\blacktriangle}\wedge dq_{\blacktriangledown}-dq'_{\blacktriangle}\wedge dq'_{\blacktriangledown},\qquad
\operatorname{Im}\omega=dq_{\blacktriangle}\wedge dq'_{\blacktriangledown}+dq'_{\blacktriangle}\wedge dq_{\blacktriangledown}.
$$

Both were recomputed from the expanded coordinates on a hundred random pairs, and the real matrices behind them are printed in the matrix part below. Both are nondegenerate of rank $4$; neither is the Kähler form.

**The nine basis values.** Every element of $\mathbb{C}^2$ is a complex combination of $e_1,e_2$, so bilinearity makes the four numbers $\omega(e_j,e_k)$ decisive. The nine values on the real basis pairs extend the table.

| pair | $\omega$ | pair | $\omega$ | pair | $\omega$ |
| --- | --- | --- | --- | --- | --- |
| $e_1,e_1$ | $0$ | $e_1,e_2$ | $1$ | $e_1,ie_1$ | $0$ |
| $e_2,e_1$ | $-1$ | $e_2,e_2$ | $0$ | $e_2,ie_2$ | $0$ |
| $e_1,ie_2$ | $i$ | $ie_1,e_2$ | $i$ | $ie_1,ie_2$ | $-1$ |

The values are read from bilinearity: $\omega(e_1,ie_2)=i\,\omega(e_1,e_2)=i$, $\omega(ie_1,e_2)=i\,\omega(e_1,e_2)=i$ because the first slot is linear, and $\omega(ie_1,ie_2)=i\cdot i\,\omega(e_1,e_2)=-1$. The two zeros on the imaginary pairs are the same computation with $\omega(e_1,e_1)=0$.

**Twelve worked values.** The following table is the whole arithmetic of the form on small vectors, and it was recomputed.

| $Q_1$ | $Q_2$ | $\omega(Q_1,Q_2)$ | check as a determinant |
| --- | --- | --- | --- |
| $(1,0)$ | $(0,1)$ | $1$ | $\det\left(\begin{smallmatrix}1&0\\0&1\end{smallmatrix}\right)=1$ |
| $(0,1)$ | $(1,0)$ | $-1$ | $\det\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)=-1$ |
| $(2,3)$ | $(0,1)$ | $2$ | $\det\left(\begin{smallmatrix}2&3\\0&1\end{smallmatrix}\right)=2$ |
| $(2,3)$ | $(1,4)$ | $5$ | $2\cdot4-3\cdot1=5$ |
| $(1,i)$ | $(1,i)$ | $0$ | equal rows |
| $(1,i)$ | $(1,-i)$ | $-2i$ | $1(-i)-i(1)=-2i$ |
| $(1+i,0)$ | $(0,1-i)$ | $2$ | $(1+i)(1-i)=2$ |
| $(3+2i,1-i)$ | $(2-i,4)$ | $11+11i$ | $(3+2i)4-(1-i)(2-i)$ |
| $(i,0)$ | $(0,1)$ | $i$ | one factor of $i$ |
| $(0,1)$ | $(0,i)$ | $0$ | equal up to a scalar |
| $(1,1)$ | $(1,-1)$ | $-2$ | $1(-1)-1(1)=-2$ |
| $(0,0)$ | $(7,5)$ | $0$ | a zero row |

The eighth row is worth doing in full, since it is the only one with two non-real coordinates:

$$
(3+2i)\cdot4-(1-i)(2-i)=12+8i-\bigl(2-i-2i+i^{2}\bigr)=12+8i-\bigl(1-3i\bigr)=11+11i .
$$

**Bilinearity, written out once.** For scalars $\lambda,\mu\in\mathbb{C}$ and vectors $Q_1,R_1,Q_2$,

$$
\omega(\lambda Q_1+\mu R_1,Q_2)=\lambda\bigl(Q_{1\blacktriangle}Q_{2\blacktriangledown}-Q_{1\blacktriangledown}Q_{2\blacktriangle}\bigr)+\mu\bigl(R_{1\blacktriangle}Q_{2\blacktriangledown}-R_{1\blacktriangledown}Q_{2\blacktriangle}\bigr)=\lambda\,\omega(Q_1,Q_2)+\mu\,\omega(R_1,Q_2),
$$

and the same expansion in the second slot gives $\omega(Q_1,\lambda Q_2)=\lambda\,\omega(Q_1,Q_2)$. Both hold with the scalar on the left, since there is no conjugation anywhere in the definition. That is the whole difference from $H$, where the second slot conjugates.

**Alternation, and why the diagonal vanishes.**

$$
\omega(Q,Q)=Q_{\blacktriangle}Q_{\blacktriangledown}-Q_{\blacktriangledown}Q_{\blacktriangle}=0 .
$$

The cancellation uses only that $\mathbb{C}$ is commutative and associative. There is no division and no square root, so the statement survives on any commutative ring. In particular $\omega$ is never a metric: a metric is positive, and a form that vanishes on every diagonal direction cannot be.

**The isotropic set is the set of complex lines.** This is the theorem that separates $\omega$ from $\operatorname{Im}H$, and it is proved in the corpus. Its content, in the coordinate language: for $Q_1\neq0$, the equation $\omega(Q_1,Q_2)=0$ is one linear equation in the two unknowns $Q_{2\blacktriangle},Q_{2\blacktriangledown}$, so its solution set is a complex line through the origin, and that line is the one spanned by $Q_1$. A worked instance: with $Q_1=(1,i)$, the equation reads $Q_{2\blacktriangledown}-iQ_{2\blacktriangle}=0$, so $Q_2=(Q_{2\blacktriangle},\,iQ_{2\blacktriangle})=Q_{2\blacktriangle}(1,i)$, which is the line of $Q_1$. The check on a hundred random pairs produced no accidental zero, which is the numerical shadow of the same statement.

**The null coordinates.** In the system $u,v$,

$$
\omega=\tfrac{i}{2}\bigl(u(Q_1)v(Q_2)-v(Q_1)u(Q_2)\bigr),
$$

verified to $1.5\times10^{-15}$ on a hundred random pairs. The factor $i/2$ is read from one instance: $Q_1=e_1$ has $u=1,v=1$ and $Q_2=e_2$ has $u=i,v=-i$, so the bracket gives $1\cdot(-i)-1\cdot i=-2i$ and the factor $i/2$ returns $1$, which is $\omega(e_1,e_2)$. In these coordinates the isotropic cone of $B$ is the pair of axes and $\omega$ is the area of the two coordinates — the two forms become the two elementary pairings of a pair of lines.

**The Lagrange identity.**

$$
B(Q_1,Q_2)^{2}+\omega(Q_1,Q_2)^{2}=B(Q_1,Q_1)\,B(Q_2,Q_2),
$$

verified to $1.7\times10^{-14}$ on a hundred random pairs. In real coordinates it is the multiplicativity of the complex modulus applied twice, $(ac+bd)^{2}+(ad-bc)^{2}=(a^{2}+b^{2})(c^{2}+d^{2})$. Its content for this note: $\omega$ and $B$ are not independent — the square of one plus the square of the other is a product of two norms. So the alternating form and the symmetric form are two halves of one complex multiplication.

**The real area, which is what $\lvert\omega\rvert$ measures.** On $\mathbb{C}^2$, read as $\mathbb{R}^{4}$ with the Euclidean metric of $H$, the squared area of the parallelogram spanned by $Q_1,Q_2$ is the Gram determinant,

$$
\operatorname{Area}^{2}=H(Q_1,Q_1)H(Q_2,Q_2)-\bigl\lvert H(Q_1,Q_2)\bigr\rvert^{2}=\bigl\lvert\omega(Q_1,Q_2)\bigr\rvert^{2},
$$

verified to $1.6\times10^{-14}$ on a hundred random pairs. **So $\lvert\omega\rvert$ is the Euclidean area in the four real dimensions, and the complex value of $\omega$ carries the orientation as well as the size.** This is the sharpest statement of what $\omega$ measures, and it is the reason $\omega$ vanishes exactly when the two vectors are complex-dependent: that dependence is exactly the collapsing of the parallelogram.

## With Matrices: The Four Images

**There are four arrays, and they are of four different kinds.** A $2\times2$ complex array $\Omega$ gives the form on two complex components. A $4\times4$ complex array gives it on the four real coordinates, and it splits into a real and an imaginary $4\times4$ array. A $4\times4$ array $\Omega\otimes\Omega$ gives it on the tensor square, and that one is symmetric. A change of basis to the null coordinates gives a fourth. Only the first and the third are ever used in the physics, and the other two are needed to keep the constant factors straight.

### The $2\times2$ Complex Image

**The identity.** For every pair,

$$
\omega(Q_1,Q_2)=Q_1^{\mathsf T}\,\Omega\,Q_2,\qquad \Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
$$

verified exactly. Expanding the right side gives $Q_{1\blacktriangle}\cdot 0\cdot Q_{2\blacktriangle}+Q_{1\blacktriangle}\cdot1\cdot Q_{2\blacktriangledown}+Q_{1\blacktriangledown}\cdot(-1)\cdot Q_{2\blacktriangle}+Q_{1\blacktriangledown}\cdot 0\cdot Q_{2\blacktriangledown}$, which is the definition.

**The four elementary properties of $\Omega$, each one a property of $\omega$.**

| property of $\Omega$ | property of $\omega$ |
| --- | --- |
| $\Omega^{\mathsf T}=-\Omega$ | alternation, $\omega(Q_2,Q_1)=-\omega(Q_1,Q_2)$ |
| $\det\Omega=1$ | nondegeneracy |
| $\operatorname{Pf}(\Omega)=\Omega_{12}=1$ | the normalisation $\omega(e_1,e_2)=1$ |
| $\Omega^{2}=-\mathrm I_2$ | the complex structure $J=-\Omega$ has $J^{2}=-\mathrm I_2$ |

**The Pfaffian is the invariant scalar.** For a $2\times2$ alternating matrix $A=\left(\begin{smallmatrix}0&a\\-a&0\end{smallmatrix}\right)$ the Pfaffian is $a$ and $\det A=a^{2}=\operatorname{Pf}(A)^{2}$. So the scalar invariant of an alternating form in two dimensions is not the determinant, which is a square, but its square root, the Pfaffian. Changing basis multiplies $\Omega$ by $\det S$ and multiplies the Pfaffian by $\det S$ as well, not by its square, which is why the Pfaffian is the natural normalisation and why the symplectic group must have determinant one: a form preserved up to the Pfaffian forces $\det g=1$.

**The Pauli image.** The matrix $\Omega$ is minus the Pauli image of the unit $\vec e_y$:

$$
\mathsf M_2(\vec e_y)=-i\sigma_2=\begin{pmatrix}0&-1\\1&0\end{pmatrix}=-\Omega ,
$$

verified entry by entry. Two checks travel with the identity. The determinant is $\det\mathsf M_2(\vec e_y)=1=N(\vec e_y)$, consistent with the corpus's $\det\mathsf M_2=N$. And $\vec e_y$ is the axis of the corpus's charge conjugation $\mathcal{C}[\tilde\Xi]=-\vec e_y\tilde\Xi^{*}\vec e_y$, which the Duo-Complex Bridge identifies with $\omega$ composed with conjugation; so the matrix of the alternating form is minus the Pauli image of the axis that carries charge conjugation. The identity $\mathsf M_2(\vec e_y)=-\Omega$ is exact and is a computation; the reading of it as physical belongs to the corpus and is recorded here as an observation.

### The Musical Map

**The map from vectors to covectors.** Fix $Q_1$ and read $\omega(Q_1,\cdot)$ as a linear functional. Its components are the row vector $Q_1^{\mathsf T}\Omega$, and in coordinates

$$
\omega(Q_1,X)=-Q_{1\blacktriangledown}X_{\blacktriangle}+Q_{1\blacktriangle}X_{\blacktriangledown},\qquad\text{so}\qquad Q_1\mapsto\bigl(-Q_{1\blacktriangledown},\;Q_{1\blacktriangle}\bigr).
$$

Worked: $Q_1=(3,5)$ gives the covector $(-5,3)$, and its value on $X=(1,0)$ is $-5$, which is $\omega((3,5),(1,0))=3\cdot0-5\cdot1=-5$.

**The inverse map and the bivector.** The matrix of the inverse map is $\Omega^{-1}=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)=-\Omega$, since $\Omega^{2}=-\mathrm I$. That inverse is the bivector of the form. The bracket is built from it, with the overall sign fixed once and for all by the convention that $Q_{\blacktriangle}$ plays the role of position and $Q_{\blacktriangledown}$ the role of momentum:

$$
\{f,g\}=\partial_{\blacktriangle}f\,\partial_{\blacktriangledown}g-\partial_{\blacktriangledown}f\,\partial_{\blacktriangle}g .
$$

The check is by substitution, $\{Q_{\blacktriangle},Q_{\blacktriangledown}\}=1\cdot1-0\cdot0=1$, which is the canonical bracket of a position and its conjugate momentum. The bracket is the inverse of $\Omega$ up to that conventional sign, and the sign is the only place where a convention enters the whole of this note.

### The $4\times4$ Image on the Real Coordinates

**The full array.** In the real basis $e_1,ie_1,e_2,ie_2$ and with the form read on the complex values, the matrix is

$$
\Omega_{\mathbb{R}}=\begin{pmatrix}0&0&1&i\\ 0&0&i&-1\\ -1&-i&0&0\\ -i&1&0&0\end{pmatrix}.
$$

Its four independent entries are read from the basis table above: $\omega(e_1,e_2)=1$, $\omega(e_1,ie_2)=i$, $\omega(ie_1,e_2)=i$, $\omega(ie_1,ie_2)=-1$, up to alternation.

**Its real part.**

$$
\operatorname{Re}\Omega_{\mathbb{R}}=\begin{pmatrix}0&0&1&0\\ 0&0&0&-1\\ -1&0&0&0\\ 0&1&0&0\end{pmatrix}=\begin{pmatrix}0&A\\ -A&0\end{pmatrix},\qquad A=\operatorname{diag}(1,-1).
$$

**Its imaginary part.**

$$
\operatorname{Im}\Omega_{\mathbb{R}}=\begin{pmatrix}0&0&0&1\\ 0&0&1&0\\ 0&-1&0&0\\ -1&0&0&0\end{pmatrix}=\begin{pmatrix}0&B\\ -B&0\end{pmatrix},\qquad B=\begin{pmatrix}0&1\\ 1&0\end{pmatrix}.
$$

The two match the table of real pictures in [The Three Canonical Forms on $\mathbb{C}^2$](../../articles_maths/the-three-canonical-forms-on-c2.html). Both blocks are alternating and both have rank $4$; the rank was recomputed for each.

**Why the real part is a difference of two coordinate areas.** $\operatorname{Re}\omega$ pairs $q_{\blacktriangle}$ with $q_{\blacktriangledown}$ with the sign $+1$ and $q'_{\blacktriangle}$ with $q'_{\blacktriangledown}$ with the sign $-1$. It is therefore the area in the two real planes with opposite orientations. That is the real picture of the complex value: the real part sees the real part of the determinant and the imaginary part sees the cross terms.

### The $4\times4$ Image on the Tensor Square

**The array.** On $\mathbb{C}^2\otimes\mathbb{C}^2$ with basis ordered $e_1\otimes e_1,e_1\otimes e_2,e_2\otimes e_1,e_2\otimes e_2$, the matrix of the bilinear form $\omega\otimes\omega$ is the Kronecker product

$$
\Omega\otimes\Omega=\begin{pmatrix}0&0&0&1\\ 0&0&-1&0\\ 0&-1&0&0\\ 1&0&0&0\end{pmatrix}.
$$

**It is symmetric.** $(\Omega\otimes\Omega)^{\mathsf T}=\Omega^{\mathsf T}\otimes\Omega^{\mathsf T}=(-\Omega)\otimes(-\Omega)=\Omega\otimes\Omega$. So the tensor square of an alternating form at two factors is a *symmetric* form: the two sign flips cancel. That single line is the reason a quadratic entanglement measure exists at two qubits and not at one.

**Its characteristic polynomial is $(\lambda^{2}-1)^{2}$.** The power sums are $p_1=0$, $p_2=4$, $p_3=0$, $p_4=16$, and the determinant is $1$; Newton's identities give $\lambda^{4}-2\lambda^{2}+1$. So the eigenvalues are $+1$ and $-1$ with multiplicity two each, and the inertia is $(2,2)$. This is the same inertia the corpus records for the concurrence form, and it is not an accident of the Bell basis: it is the eigenvalue list of $\Omega\otimes\Omega$.

**The eigenvectors are the Bell vectors.**

| vector | eigenvalue of $\Omega\otimes\Omega$ |
| --- | --- |
| $\tfrac{1}{\sqrt2}(\lvert00\rangle+\lvert11\rangle)$ | $+1$ |
| $\tfrac{1}{\sqrt2}(\lvert00\rangle-\lvert11\rangle)$ | $-1$ |
| $\tfrac{1}{\sqrt2}(\lvert01\rangle+\lvert10\rangle)$ | $-1$ |
| $\tfrac{1}{\sqrt2}(\lvert01\rangle-\lvert10\rangle)$ | $+1$ |

Verified on all four. Hence in the Bell basis the array is $\operatorname{diag}(1,-1,-1,1)$, which is the corpus's $2D=b_1^{2}-b_2^{2}-b_3^{2}+b_4^{2}$ read as a matrix.

### The Image in the Null Coordinates

**The array.** In the null basis, ordered $e_u,e_v$, the form has matrix

$$
\tfrac{i}{2}\,\Omega=\begin{pmatrix}0&i/2\\ -i/2&0\end{pmatrix},
$$

read from $\omega(e_u,e_v)=i/2$. In the same basis $B$ has matrix $\tfrac12\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$. So in the null coordinates the alternating array is $i$ times the antisymmetric part of the symmetric one, and the factor $i/2$ of the one is the antisymmetrisation of the factor $1/2$ of the other. That is the matrix form of the Lagrange identity.

## Calculus

**The change-of-variables law, and it is the whole of the calculus.** Let $A\in GL_2(\mathbb{C})$ act on points. Then

$$
\omega(AQ_1,AQ_2)=(\det A)\,\omega(Q_1,Q_2).
$$

*Proof.* Both sides are $\mathbb{C}$-bilinear and alternating in $Q_1,Q_2$, and the space of alternating $\mathbb{C}$-bilinear forms on $\mathbb{C}^2$ is one-dimensional, so they are proportional. The constant is fixed at $Q_1=e_1,Q_2=e_2$, where the right side is $\det A$ and the left side is $\omega(Ae_1,Ae_2)$, the determinant of the $2\times2$ array whose rows are $Ae_1$ and $Ae_2$, which is $\det A$.

The proportionality argument is the reason everything in this section is one line: there is only one alternating form, so every natural operation on it is a multiple of it and only the constant needs computing. The law was verified on a hundred random pairs of vectors and random invertible $A$, the ratio being $1$ to $10^{-15}$.

**Worked instances of the law.**

| $A$ | $\det A$ | $\omega(Ae_1,Ae_2)$ |
| --- | --- | --- |
| $\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$, shear | $1$ | $1$ |
| $\left(\begin{smallmatrix}2&0\\0&1/2\end{smallmatrix}\right)$, stretch | $1$ | $1$ |
| $\left(\begin{smallmatrix}2&0\\0&3\end{smallmatrix}\right)$, dilation | $6$ | $6$ |
| $\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$, swap | $-1$ | $-1$ |
| $i\mathrm I_2$, multiplication by $i$ | $i^{2}=-1$ | $-1$ |

The last row is the anti-invariance law of the corpus, $\omega(iQ_1,iQ_2)=-\omega(Q_1,Q_2)$: one factor of $i$ in each slot, and $i^{2}=-1$ agrees with the determinant of $i\mathrm I_2$ in two complex dimensions. The row above it is the check that the same law holds for a real operation of determinant $-1$.

**The infinitesimal form of the law.** Let $X\in M_2(\mathbb{C})$ and $A(t)=e^{tX}$. Differentiating $\omega(A(t)Q_1,A(t)Q_2)=(\det A(t))\omega(Q_1,Q_2)$ at $t=0$ and using $\frac{d}{dt}\det e^{tX}\big|_{0}=\operatorname{tr}X$ gives

$$
\frac{d}{dt}\Big|_{t=0}\omega\bigl(e^{tX}Q_1,e^{tX}Q_2\bigr)=(\operatorname{tr}X)\,\omega(Q_1,Q_2).
$$

Verified with a central difference on fifty random $X$ to the finite-difference floor. The content is one sentence: **the trace is the infinitesimal generator of the scale of the area**, and the trace-zero matrices are exactly the ones that preserve it.

**The derivative of the determinant, in the form used above.** For any $A$ invertible and any $B$,

$$
\frac{d}{d\varepsilon}\Big|_{\varepsilon=0}\det(A+\varepsilon B)=\det A\;\operatorname{tr}\bigl(A^{-1}B\bigr),
$$

verified to $10^{-9}$ on a hundred random pairs, the residual being the finite-difference truncation. Setting $B=XA$ recovers $\operatorname{tr}X\,\det A$ and hence the previous display. The identity says that $\log\det$ is a primitive of the trace, which is why the scale of the area and the trace of the transformation are the same function.

**The pullback under a holomorphic map.** Let $F:\mathbb{C}^2\to\mathbb{C}^2$ be holomorphic with Jacobian $DF(Q)$. Then

$$
(F^{*}\omega)(Q_1,Q_2)\mathrel{:=}\omega\bigl(DF(Q)Q_1,\,DF(Q)Q_2\bigr)=\bigl(\det DF(Q)\bigr)\,\omega(Q_1,Q_2),
$$

which is the linear law with $A=DF(Q)$. Verified to $3.6\times10^{-14}$ on a hundred random base points and tangent pairs, with $F(Q)=(Q_{\blacktriangle}^{2}+Q_{\blacktriangledown},\,Q_{\blacktriangle}Q_{\blacktriangledown}+2Q_{\blacktriangledown}^{2})$. So $\omega$ is multiplied by the complex Jacobian, and $\omega$ is the holomorphic Jacobian determinant in the form of a two-form. A holomorphic map preserves $\omega$ exactly when its Jacobian is unimodular at every point.

**Closedness and exactness.** $\omega=dQ_{\blacktriangle}\wedge dQ_{\blacktriangledown}$ is exact, hence closed, $d\omega=0$, and it is the exterior derivative of the one-form $Q_{\blacktriangle}\,dQ_{\blacktriangledown}$. This is the reason the Hamiltonian flows of the next paragraphs preserve it without any computation.

**The wedge identities.** The square vanishes,

$$
\omega\wedge\omega=0,
$$

because a $2$-form in two complex variables has no room for a fourth holomorphic direction. The product with the conjugate does not:

$$
\omega\wedge\overline{\omega}=2\,\Omega^{2}=4\,dq_{\blacktriangle}\wedge dq'_{\blacktriangle}\wedge dq_{\blacktriangledown}\wedge dq'_{\blacktriangledown},
$$

where $\Omega$ on the right is now the Kähler two-form $\Omega=dq_{\blacktriangle}\wedge dq'_{\blacktriangle}+dq_{\blacktriangledown}\wedge dq'_{\blacktriangledown}$. Expanded from $\omega=A+iB$ with $A=\operatorname{Re}\omega$ and $B=\operatorname{Im}\omega$, the product is $A^{2}+B^{2}$, and each term contributes $2$ times the real volume form, giving $4$. So $\omega\wedge\overline{\omega}$ and not $\omega\wedge\omega$ is the real volume form, and the complex volume is the square root of the real one.

**The Hamiltonian flow.** Given a function $H$, the Hamiltonian vector field is $\dot Q=\Omega\,\nabla H$, which in coordinates reads $\dot Q_{\blacktriangle}=\partial_{\blacktriangledown}H$ and $\dot Q_{\blacktriangledown}=-\partial_{\blacktriangle}H$. Equivalently $\dot f=\{f,H\}$ with the bracket of the preceding section: substituting $f=Q_{\blacktriangle}$ and then $f=Q_{\blacktriangledown}$ returns exactly those two equations, which is the check that the two displays above use one convention and not two.

**Every Hamiltonian flow preserves $\omega$, and here is why in one line.** The linearisation of the field at a point is $\Omega\,\operatorname{Hess}H$, and

$$
\operatorname{tr}\bigl(\Omega\,\operatorname{Hess}H\bigr)=\sum_{j,k}\Omega_{jk}\,\partial_j\partial_kH=0,
$$

because $\Omega$ is alternating and the Hessian is symmetric, so the sum pairs each term with its negative. By the infinitesimal law the area is preserved. This is the standard proof written in these coordinates, and it is the reason classical mechanics is symplectic.

**A worked flow.** For $H=\tfrac12(Q_{\blacktriangle}^{2}+Q_{\blacktriangledown}^{2})$ the equations are $\dot Q_{\blacktriangle}=Q_{\blacktriangledown}$, $\dot Q_{\blacktriangledown}=-Q_{\blacktriangle}$, whose flow is the rotation $Q(t)=\left(\begin{smallmatrix}\cos t&\sin t\\-\sin t&\cos t\end{smallmatrix}\right)Q(0)$, of determinant $1$. A direct evaluation of $\omega(Q_1(t),Q_2(t))$ against $\omega(Q_1(0),Q_2(0))$ on a hundred random pairs and three values of $t$ gave agreement to $1.8\times10^{-15}$. The flow is a one-parameter subgroup of $SL_2(\mathbb{C})$, as the trace-zero generator requires.

**Two observations that follow, and are offered as observations.**

- **The two coordinates of a duo-complex number are canonically conjugate.** With $q=Q_{\blacktriangle}$ and $p=Q_{\blacktriangledown}$ one has $\omega=dq\wedge dp$ and $\{q,p\}=1$. So the alternating form of the duo-complex space *is* the canonical symplectic form of one degree of freedom, once the two coordinates are named position and momentum. The corpus's *Symplectic Forms and Poisson Brackets* is the general theory; this is the two-dimensional instance.
- **Liouville's theorem is the change-of-variables law.** A Hamiltonian flow is area preserving because its generator is trace-free, and that is the only reason. Volume preservation in four real dimensions is then the statement $\omega\wedge\overline{\omega}$ invariant, which follows because each factor is.

## The Symmetry Group

**The isometry group is the unimodular group.** By the change-of-variables law, $A$ preserves $\omega$ exactly when $\det A=1$. So

$$
\operatorname{Isom}(\omega)=\{A:\det A=1\}=SL_2(\mathbb{C}),
$$

of complex dimension $3$ and real dimension $6$.

**The matrix condition, and its expansion.**

$$
A^{\mathsf T}\Omega A=(\det A)\,\Omega .
$$

For $A=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ the left side has entries $A^{\mathsf T}\Omega A=\left(\begin{smallmatrix}0&ad-bc\\-(ad-bc)&0\end{smallmatrix}\right)$, which is the right side identically. So the condition is the definition of the determinant and nothing further; there is no extra equation. The three-parameter family is the whole of it.

**Three one-parameter subgroups, each with its generator.**

| flow | generator $X$ | $\operatorname{tr}X$ | what it does to area |
| --- | --- | --- | --- |
| $\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)$ | $\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)$ | $0$ | shears, preserves |
| $\left(\begin{smallmatrix}e^{t}&0\\0&e^{-t}\end{smallmatrix}\right)$ | $\left(\begin{smallmatrix}1&0\\0&-1\end{smallmatrix}\right)$ | $0$ | stretches one axis, squeezes the other, preserves |
| $\left(\begin{smallmatrix}\cos t&\sin t\\-\sin t&\cos t\end{smallmatrix}\right)$ | $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)=\Omega$ | $0$ | rotates, preserves |
| $\left(\begin{smallmatrix}e^{t}&0\\0&e^{t}\end{smallmatrix}\right)$ | $\mathrm I_2$ | $2$ | dilates area by $e^{2t}$, does not preserve |

The fourth row is the one that fails, and it is the whole content of the trace law: only the traceless directions preserve the area.

**The Lie algebra.** $\mathfrak{sl}_2(\mathbb{C})=\{X:\operatorname{tr}X=0\}$ is three complex dimensional, spanned by the three traceless generators above. [Symplectic Forms and Poisson Brackets](../../articles_maths/symplectic-forms-and-poisson-brackets.html), §*The Lie Algebra $\mathrm{Sp}(2n,K)$*, states the condition in general, and in two dimensions that condition is $\operatorname{tr}X=0$, so $\mathfrak{sp}_2=\mathfrak{sl}_2$. The equality is a low-dimensional accident, and it is the reason the two-qubit measures are built on $SL_2$ and not on a general symplectic group.

**Why the group matters for the two-qubit physics.** Under local operations $A_1\otimes A_2$ the tensor square scales by $\det A_1\det A_2$. So the concurrence is invariant under $SL_2\times SL_2$ and scales otherwise, which is the exact statement of what local-unitary invariance means for this measure on unnormalised states. That computation is in the Duo-Complex Bridge article; the point here is that it is one application of the law proved above, twice.

## Arity: The Tensor Square

**The definition of the tensor power.** On the $n$-fold tensor product, $\omega^{\otimes n}$ is the $n$-fold tensor product of the form, evaluated by

$$
\omega^{\otimes n}(\vartheta_{\mathrm{stt},1},\vartheta_{\mathrm{stt},2})=\sum_{j_1,\dots,j_n}\sum_{k_1,\dots,k_n}\Bigl(\prod_{r=1}^{n}\Omega_{j_rk_r}\Bigr)\,c^{(1)}_{j_1\cdots j_n}\,c^{(2)}_{k_1\cdots k_n},
$$

for coefficient arrays $c^{(1)},c^{(2)}$. Each factor contributes a sign or nothing, and the product structure is what makes the degree-two invariants tensor.

**The sixteen terms at two factors, written out.** For a single state $\vartheta_{\mathrm{stt}}$ with array $c$, the sum has sixteen terms of which twelve vanish because $\Omega$ is alternating. The four survivors are these.

| $i$ | $j$ | $k$ | $l$ | $\Omega_{ij}\Omega_{kl}$ | term |
| --- | --- | --- | --- | --- | --- |
| $0$ | $1$ | $0$ | $1$ | $1\cdot 1=+1$ | $c_{00}c_{11}$ |
| $0$ | $1$ | $1$ | $0$ | $1\cdot(-1)=-1$ | $-c_{01}c_{10}$ |
| $1$ | $0$ | $0$ | $1$ | $(-1)\cdot 1=-1$ | $-c_{10}c_{01}$ |
| $1$ | $0$ | $1$ | $0$ | $(-1)(-1)=+1$ | $c_{11}c_{00}$ |

The sum is $2c_{00}c_{11}-2c_{01}c_{10}=2\det c$. With $c=\left(\begin{smallmatrix}2&3\\5&7\end{smallmatrix}\right)$ the four terms are $+14,-15,-15,+14$, summing to $-2$, and $2\det c=2(14-15)=-2$. So the factor two is the two orderings of the two index families, counted separately, and it is not a normalisation.

**The identity.**

$$
\boxed{\;\omega\otimes\omega(\vartheta_{\mathrm{stt}},\vartheta_{\mathrm{stt}})=2\det c\;}
$$

with $C=2\lvert\det c\rvert$ the concurrence of a normalised pure two-qubit state.

**Three worked states.**

| state | $c$ | $\omega\otimes\omega(\vartheta_{\mathrm{stt}},\vartheta_{\mathrm{stt}})$ | $C$ |
| --- | --- | --- | --- |
| $\lvert00\rangle$ | $\left(\begin{smallmatrix}1&0\\0&0\end{smallmatrix}\right)$ | $0$ | $0$ |
| $\tfrac{1}{\sqrt2}(\lvert01\rangle-\lvert10\rangle)$ | $\tfrac{1}{\sqrt2}\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ | $+1$ | $1$ |
| $c=\left(\begin{smallmatrix}1&2i\\3&1\end{smallmatrix}\right)$ normalised | $\tfrac{1}{\sqrt{15}}\left(\begin{smallmatrix}1&2i\\3&1\end{smallmatrix}\right)$ | $(2-12i)/15$ | $2\sqrt{37}/15\approx0.811$ |

The third row is the instructive one: the determinant is $1-6i$, of modulus $\sqrt{37}$, so the unnormalised concurrence is $2\sqrt{37}$ and dividing by the squared norm $15$ gives $0.811$. The state is entangled, and it is entangled in a direction the Bell states do not span, which is why the value is not $\pm1$.

**The matrix and the eigenvalues.** The $4\times4$ array $\Omega\otimes\Omega$ printed above has eigenvalues $\pm1$ with multiplicity two each, so the quadratic form $\omega\otimes\omega$ has inertia $(2,2)$. Its positive and negative directions are the four Bell vectors, as tabulated. So the two-qubit module carries two quadratic forms of different inertia: the quaternionic norm $N$, of inertia $(4,0)$ and definite, and this one, of inertia $(2,2)$ and indefinite. The two are independent, and the reason is that one is definite and the other is not, which no change of real basis can alter.

**The parity at each arity.** Since $\Omega^{\mathsf T}=-\Omega$,

$$
\bigl(\omega^{\otimes n}\bigr)^{\mathsf T}=\bigl(\Omega^{\otimes n}\bigr)^{\mathsf T}=\bigl(\Omega^{\mathsf T}\bigr)^{\otimes n}=(-1)^{n}\,\omega^{\otimes n},
$$

verified for $n=1,2,3,4$ with zero deviation.

| $n$ | dimension | symmetry of $\omega^{\otimes n}$ | value on the diagonal |
| --- | --- | --- | --- |
| $1$ | $2$ | alternating | $0$ identically |
| $2$ | $4$ | symmetric | $2\det c$, nonzero |
| $3$ | $8$ | alternating | $0$ identically |
| $4$ | $16$ | symmetric | nonzero |

The $n=3$ vanishing was recomputed on a hundred random normalised states and on the GHZ and $W$ states, the largest value being $10^{-15}$. Note that $\omega^{\otimes3}$ itself is *not* the zero form: its matrix has rank $8$, the full rank, and it is only the diagonal evaluation that vanishes. That distinction is worth keeping, because it is the difference between "the form is degenerate" and "the form has no quadratic invariant".

**The consequence at three qubits.** The entanglement invariant of degree two from this route is zero, so the first nonzero one along the alternating route appears at degree four. That statement concerns this route and not a classification of all three-qubit invariants.

## What $\omega$ Is Not

**Not $\operatorname{Im}H$.** Both are alternating and both nondegenerate; they differ in field, in type, in behaviour under multiplication by $i$, and in their isotropic sets.

| property | $\operatorname{Im}H$ | $\omega$ |
| --- | --- | --- |
| valued in | $\mathbb{R}$ | $\mathbb{C}$ |
| type | $(1,1)$ | $(2,0)$ |
| under multiplication by $i$ | invariant | anti-invariant |
| on $(e_1,ie_1)$ | $-1$ | $0$ |
| on $(e_1,e_2)$ | $0$ | $1$ |
| isotropic subspaces | the $\Omega$-Lagrangian planes, totally real | the complex lines, $\mathbb{CP}^{1}$ |
| role | the Kähler form, up to sign | the holomorphic volume form |

The two rows of values are the discriminator, and they were recomputed: $\operatorname{Im}H((e_1,ie_1))=-1$ against $\omega=0$, and $\operatorname{Im}H((e_1,e_2))=0$ against $\omega=1$. A proportional pair cannot take a zero and a nonzero value on the same pair, so no constant relates them.

**Not a metric.** $\omega(Q,Q)=0$ for every $Q$, so it is neither positive nor negative and it gives no distance. The topology of the space is carried by $H$ alone. A reader who wants a distance on $\mathbb{C}^2$ takes $\sqrt{H(Q,Q)}$ and never $\lvert\omega\rvert$; the second is an area and scales quadratically.

**Not $B$.** The one is symmetric and the other is alternating. On $e_1,e_2$ they give $B=0$ and $\omega=1$; on $e_1,e_1$ they give $B=1$ and $\omega=0$. The Lagrange identity ties the two, so neither is a function of the other.

**Not the concurrence, but half of it.** The concurrence is $\lvert\omega\otimes\omega(\vartheta_{\mathrm{stt}},\vartheta_{\mathrm{stt}})\rvert=2\lvert\det c\rvert$. So $\omega$'s tensor square is the concurrence amplitude up to a factor two, and it is complex, so it also carries a phase that the concurrence discards. For a normalised state, the phase of $2\det c$ is twice the global phase, which is exactly the reason the amplitude is not an expectation of an algebra element.

**Not the volume form.** The volume form is $\omega\wedge\overline{\omega}$, real and of top degree; $\omega$ itself is a holomorphic two-form whose square vanishes. Confusing the two gives a factor of $2\Omega^{2}$ and a wrong sign.

## Summary

The alternating form $\omega(Q_1,Q_2)=Q_{1\blacktriangle}Q_{2\blacktriangledown}-Q_{1\blacktriangledown}Q_{2\blacktriangle}$ is the determinant of the two vectors read as rows, the two-form $dQ_{\blacktriangle}\wedge dQ_{\blacktriangledown}$, and the Levi-Civita contraction $\varepsilon_{jk}Q_1^{\,j}Q_2^{\,k}$; the three are one formula. On the real coordinates it splits into the two real symplectic forms $\operatorname{Re}\omega=dq_{\blacktriangle}\wedge dq_{\blacktriangledown}-dq'_{\blacktriangle}\wedge dq'_{\blacktriangledown}$ and $\operatorname{Im}\omega=dq_{\blacktriangle}\wedge dq'_{\blacktriangledown}+dq'_{\blacktriangle}\wedge dq_{\blacktriangledown}$, each of rank $4$. It vanishes on every diagonal pair, on every complex line, and on every dependent pair; the converse of the last is a theorem. In the null coordinates it is $\tfrac{i}{2}(u_1v_2-v_1u_2)$. Its modulus is the Euclidean area of the parallelogram in $\mathbb{R}^{4}$, and the Lagrange identity $B^{2}+\omega^{2}=B(Q_1,Q_1)B(Q_2,Q_2)$ ties it to the symmetric form.

Its four matrix images are $\Omega=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ on the complex components, with $\det\Omega=1$, $\operatorname{Pf}\Omega=1$, $\Omega^{2}=-\mathrm I$ and $\Omega=-\mathsf M_2(\vec e_y)$, the last being minus the Pauli image of the charge-conjugation axis; the real $4\times4$ array $\Omega_{\mathbb{R}}$ with real and imaginary parts $\left(\begin{smallmatrix}0&A\\-A&0\end{smallmatrix}\right)$ and $\left(\begin{smallmatrix}0&B\\-B&0\end{smallmatrix}\right)$; the symmetric Kronecker product $\Omega\otimes\Omega=\left(\begin{smallmatrix}0&0&0&1\\0&0&-1&0\\0&-1&0&0\\1&0&0&0\end{smallmatrix}\right)$ with characteristic polynomial $(\lambda^{2}-1)^{2}$ and Bell eigenvectors; and $\tfrac{i}{2}\Omega$ in the null basis. The musical map $Q\mapsto\omega(Q,\cdot)$ sends $Q$ to $(-Q_{\blacktriangledown},Q_{\blacktriangle})$ and its inverse $-\Omega$ is the bivector of the Poisson bracket, in which $\{Q_{\blacktriangle},Q_{\blacktriangledown}\}=1$.

The calculus is one law, $\omega(AQ_1,AQ_2)=(\det A)\omega(Q_1,Q_2)$, because the space of alternating forms is one-dimensional. Its infinitesimal form is the trace, the derivative of the determinant is $\det A\operatorname{tr}(A^{-1}B)$, the pullback under a holomorphic map is the complex Jacobian, and the form is exact, so closed. Every Hamiltonian flow is trace-free, hence preserves $\omega$, and the harmonic-oscillator flow was checked to $10^{-15}$. The isometry group is $SL_2(\mathbb{C})$, three complex dimensional; with the two coordinates of a duo-complex number taken as position and momentum, the form is the canonical symplectic form of one degree of freedom.

At two factors the sixteen-term expansion collapses to four terms and sums to $2\det c$, whose modulus is the concurrence; the matrix is $\Omega\otimes\Omega$ with eigenvalues $\pm1$ twice, so the inertia is $(2,2)$ and the form is independent of the quaternionic norm of inertia $(4,0)$. The parity rule $(\omega^{\otimes n})^{\mathsf T}=(-1)^{n}\omega^{\otimes n}$ makes the odd powers alternating, hence zero on the diagonal, which is why no degree-two entanglement invariant exists at three qubits. $\omega$ is not $\operatorname{Im}H$, not a metric, not $B$, not the concurrence, and not the volume form.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\omega(Q_1,Q_2)=Q_{1\blacktriangle}Q_{2\blacktriangledown}-Q_{1\blacktriangledown}Q_{2\blacktriangle}$ | the alternating form; the determinant of the two vectors as rows |
| $\Omega=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ | its $2\times2$ matrix; $\Omega^{\mathsf T}=-\Omega$, $\det\Omega=1$, $\operatorname{Pf}\Omega=1$, $\Omega^{2}=-\mathrm I_2$ |
| $i\mathrm I_2$ | multiplication by $i$ on $\mathbb{C}^{2}$; $\det(i\mathrm I_2)=-1$; $\omega(iQ_1,iQ_2)=-\omega(Q_1,Q_2)$ |
| $\operatorname{Re}\omega$, $\operatorname{Im}\omega$ | the two real symplectic forms on $\mathbb{R}^{4}$, each of rank $4$ |
| $\Omega_{\mathbb{R}}$ | the $4\times4$ complex array on the real basis, with the blocks $A=\operatorname{diag}(1,-1)$ and $B=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ |
| $\Omega\otimes\Omega$ | the symmetric $4\times4$ array on the tensor square; char. poly $(\lambda^{2}-1)^{2}$; inertia $(2,2)$ |
| $\tfrac{i}{2}\Omega$ | the array in the null coordinates $u,v$ |
| $u(Q)=Q_{\blacktriangle}+iQ_{\blacktriangledown}$, $v(Q)=Q_{\blacktriangle}-iQ_{\blacktriangledown}$ | the null coordinates; $\omega=\tfrac{i}{2}(u_1v_2-v_1u_2)$, $B=\tfrac12(u_1v_2+u_2v_1)$ |
| $\lvert\omega(Q_1,Q_2)\rvert^{2}=H(Q_1,Q_1)H(Q_2,Q_2)-\lvert H(Q_1,Q_2)\rvert^{2}$ | $\lvert\omega\rvert$ is the Euclidean area in $\mathbb{R}^{4}$ |
| $B^{2}+\omega^{2}=B(Q_1,Q_1)B(Q_2,Q_2)$ | the Lagrange identity |
| $\omega(AQ_1,AQ_2)=(\det A)\omega(Q_1,Q_2)$ | the change-of-variables law; the whole calculus |
| $\operatorname{tr}X$ | the infinitesimal scale of the area |
| $\Omega^{-1}=-\Omega$ and $\{Q_{\blacktriangle},Q_{\blacktriangledown}\}=1$ | the bivector of the bracket; the two coordinates are canonically conjugate |
| $\operatorname{Isom}(\omega)=SL_2(\mathbb{C})$ | the unimodular group; three complex dimensional |
| $\omega\otimes\omega(\vartheta_{\mathrm{stt}},\vartheta_{\mathrm{stt}})=2\det c$ | the tensor square; its modulus is the concurrence $C=2\lvert\det c\rvert$ |
| $(\omega^{\otimes n})^{\mathsf T}=(-1)^{n}\omega^{\otimes n}$ | the parity rule; odd powers vanish on the diagonal |
| $\omega\wedge\overline{\omega}=2\Omega^{2}$ | the real volume form; $\omega\wedge\omega=0$ |

## Further Reading

**The form itself.** [The Three Canonical Forms on $\mathbb{C}^2$](../../articles_maths/the-three-canonical-forms-on-c2.html) defines $\omega$, proves alternation and nondegeneracy, proves the complex lines are its Lagrangian subspaces, and prints the real pictures used above. [Duo-Complex Numbers](../../articles_maths/duo-complex-numbers.html) fixes the space and names the three forms. [The Realification of $\mathbb{C}^2$](../../articles_maths/the-realification-of-c2.html) computes the real and imaginary parts of $H$ and the Kähler form.

**The general theory.** [Symplectic Forms and Poisson Brackets](../../articles_maths/symplectic-forms-and-poisson-brackets.html) is the module-theoretic account of alternating forms, the symplectic group, the Pfaffian, the Lagrangian Grassmannian and the bracket. [The Subspaces of $\mathbb{C}^2$](../../articles_maths/the-subspaces-of-c2.html) collects the lines and planes and their isotropy. [The Isotropic Cone of the Bilinear Form on $\mathbb{C}^2$](../../articles_maths/the-isotropic-cone-of-the-bilinear-form-on-c2.html) is the contrast with $B$. [The Classical Groups of $\mathbb{C}^2$](../../articles_maths/the-classical-groups-of-c2.html) is the isometry-group side.

**The tensor square and the physics.** [The Duo-Complex Bridge](../../articles_physics/the-two-commuting-complex-triples.html) proves $\omega\otimes\omega(\vartheta_{\mathrm{stt}},\vartheta_{\mathrm{stt}})=2\det c$, the group action $SL_2\times SL_2$, and the parity boundary. [The Multi-Qubit Split, II](../../articles_physics/the-informational-sector-composition-entanglement-and-entropy.html) computes the concurrence form and proves it is not an expectation. [The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$](Standard Model Approximations/the-native-qubit-and-the-defining-module-of-the-biquaternion-algebra.html) gives the Bell vectors used as the eigenvectors above.

**The algebra side.** [Remarkable Subspaces and the Four General Products, Forms and Norms](../../articles_maths/remarkable-subspaces-and-the-four-general-products-forms-and-norms.html) carries the alternating forms on $\mathbb{B}$ as the imaginary parts of the two Hermitian forms, of rank $8$; those are the analogues of $\omega$ one dimension up, and they are distinct from it by field and by rank. [The Four Forms and the Four Algebraic Norms over the Biquaternion Algebra](../../articles_maths/the-four-forms-and-the-four-algebraic-norms-over-the-biquaternion-algebra.html) is the inventory of scalar parts, in which no alternating form appears, for the reason given there.
