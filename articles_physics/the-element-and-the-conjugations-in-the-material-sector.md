# __The Element and the Conjugations in the Material Sector__

----> <a href="../articles_physics_simplified/the-element-and-the-conjugations-in-the-material-sector_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The material sector is the anti-Hermitian half of the biquaternion algebra. An element of it is a four-momentum,

$$
\tilde P_\Phi=i p_0e_t+\vec p,\qquad p_0\in\mathbb{R},\quad \vec p=p_x\vec e_x+p_y\vec e_y+p_z\vec e_z,\quad p_x,p_y,p_z\in\mathbb{R},
$$

and the slice it fills,

$$
\mathbb{B}_\Phi=\bigl\{\tilde Q\in\mathbb{B}\ :\ \tilde Q^{*}=-\tilde Q\bigr\},
$$

is four real dimensional. It is the real form fixed by the sign-twisted adjoint $\flat=-{}^{*}$, one of the six remarkable subspaces of the algebra, and it is the space on which the quaternionic norm reads with the Lorentzian signature.

The algebra carries four maps that permute the coordinates: the identity, the quaternion conjugation ${}^{\natural}$, the coefficient conjugation $\bar{\cdot}$ and the Hermitian conjugation ${}^{*}$. On the whole algebra they form a Klein four-group. The question this article answers is what that group does *inside* the slice: which maps leave the slice invariant, which points each map fixes, how the orbits fall, and which algebraic structures the slice inherits and which it does not.

**The result in one line.** All four maps preserve $\mathbb{B}_\Phi$ and act on it by the four sign patterns of two blocks, the imaginary scalar line $i\mathbb{R}e_t$ and the real vector triple $\mathbb{R}^{3}$; the action is faithful; the only point fixed by the whole group is the origin; the slice is closed under the commutator and not under the product, contains no non-zero idempotent and no non-zero square-zero element; and its two ledgers are the imaginary scalar $2i p_0$ and the real Lorentzian norm $N=-p_0^{2}+\lvert\vec p\rvert^{2}$.

**Why a separate article is needed.** The group of involutions, the six subspaces and the coordinate rules are established once, on the complex algebra, in *The Four Conjugations* and *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*. What those articles do not state is the restriction to this particular real form: which involution acts as the identity here, which fixed sets are complementary, which products stay inside, and where the intuition from the complex algebra fails. That restriction is the subject here. The informational counterpart is [The Element and the Conjugations in the Informational Sector](the-element-and-the-conjugations-in-the-informational-sector.html).

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the element, the coordinates and the four conjugations | [The Four Conjugations](../articles_maths/the-four-conjugations.html) |
| the two conjugations, the Klein four-group, the three splittings and the orbits | [The Four Conjugations](../articles_maths/the-four-conjugations.html) |
| the six remarkable subspaces, the four coordinate blocks and the three decompositions | [The Centre Subspace and the Vector Subspace](../articles_maths/the-centre-subspace-and-the-vector-subspace.html) |
| the restriction of the general products, forms and norms to the six subspaces | [Comparison of the Four Products, Their Forms and Their Halves](../articles_maths/comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the multiplicative norm and the criterion for invertibility | [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html) |
| the square of an element, its nilpotent and idempotent strata | [The Squaring Map and Its Fibres in the Biquaternion Algebra](../articles_maths/the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html) |

## The Slice as a Real Form

**Definition by the conjugation.** The Hermitian conjugation is

$$
\tilde Q^{*}=\bar Q_te_t-\bar Q_x\vec e_x-\bar Q_y\vec e_y-\bar Q_z\vec e_z,
$$

and the equation $\tilde Q^{*}=-\tilde Q$ reads, coefficient by coefficient, $\bar Q_t=-Q_t$ and $\bar Q_k=Q_k$ for $k=x,y,z$. The first says $Q_t$ is purely imaginary and the second says the three vector coefficients are real. So

$$
\mathbb{B}_\Phi=\bigl\{Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\ :\ Q_t\in i\mathbb{R},\ Q_x,Q_y,Q_z\in\mathbb{R}\bigr\},
$$

which is the form used in the Introduction, with $Q_t=i p_0$ and $Q_k=p_k$.

**Definition by the sign-twisted adjoint.** Beside the four maps the algebra carries $\flat=-{}^{*}$. The equation $\tilde Q^{\flat}=\tilde Q$ is $-\tilde Q^{*}=\tilde Q$, which is exactly $\tilde Q^{*}=-\tilde Q$. So $\mathbb{B}_\Phi$ is at once the *anti-fixed* space of ${}^{*}$ and the *fixed* space of $\flat$. This double description is the reason the slice is easy to misread: a fixed space of a map usually suggests an automorphism, and $\flat$ is not one. It reverses the product only up to the central sign, $(\tilde Q_1\tilde Q_2)^{\flat}=-\tilde Q_2^{\flat}\tilde Q_1^{\flat}$, and it is not in the Klein group. The slice is fixed pointwise by an anti-automorphism up to sign, not by a conjugation.

**The real basis and the two blocks.** Put

$$
A_2=\mathbb{R}(ie_t),\qquad B_1=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}.
$$

Then $\mathbb{B}_\Phi=A_2\oplus B_1$ as real vector spaces, of real dimensions $1$ and $3$. The four coordinate blocks of *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace* are

$$
A_1=\mathbb{R}e_t,\qquad A_2=\mathbb{R}(ie_t),\qquad B_1=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\},\qquad B_2=\operatorname{span}_{\mathbb{R}}\{i\vec e_x,i\vec e_y,i\vec e_z\},
$$

and every remarkable subspace is a sum of two of them. The material slice is the sum of the imaginary scalar block and the real vector block; the Hermitian slice is the sum of the other two, $\mathbb{B}_\Psi=A_1\oplus B_2$.

**Not a complex subspace.** Multiplication by the central unit is the complex structure $J(\tilde Q)=i\tilde Q$. It has $J^{2}=-\mathrm{id}$ and it carries $\mathbb{B}_\Phi$ onto $\mathbb{B}_\Psi$: if $\tilde Q$ is anti-Hermitian then $(i\tilde Q)^{*}=(-i)\tilde Q^{*}=i\tilde Q$, so $i\tilde Q$ is Hermitian. Hence

$$
i\mathbb{B}_\Phi=\mathbb{B}_\Psi,\qquad \mathbb{B}_\Phi\cap\mathbb{B}_\Psi=\{0\},\qquad \mathbb{B}=\mathbb{B}_\Phi\oplus\mathbb{B}_\Psi
$$

as real vector spaces. The material slice is a real form of the complex algebra, of real dimension four, not a complex two-dimensional subspace. Every statement below is a statement over $\mathbb{R}$.

## The Four Maps on the Slice

Write a material element as $\tilde P_\Phi=i p_0e_t+\vec p$ with $p_0$ and $\vec p$ real, and apply each map directly:

| map | action on $ip_0e_t+\vec p$ | signs on $(p_0;\vec p)$ | fixed set in $\mathbb{B}_\Phi$ | real dimension |
| --- | --- | --- | --- | ---: |
| $\mathrm{id}$ | $ip_0e_t+\vec p$ | $(+;\ \vec p)$ | the whole slice | $4$ |
| ${}^{\natural}$ | $ip_0e_t-\vec p$ | $(+;\ -\vec p)$ | $\{ \vec p=0 \}=i\mathbb{R}e_t$ | $1$ |
| $\bar{\cdot}$ | $-ip_0e_t+\vec p$ | $(-;\ \vec p)$ | $\{ p_0=0 \}=\mathbb{R}^{3}$ | $3$ |
| ${}^{*}$ | $-ip_0e_t-\vec p=-\tilde P_\Phi$ | $(-;\ -\vec p)$ | $\{0\}$ | $0$ |

Each row is a substitution in the definition of the map: ${}^{\natural}$ keeps the scalar and negates the vector; $\bar{\cdot}$ conjugates every coefficient, which negates $ip_0$ and fixes the three real $p_k$; ${}^{*}={}^{\natural}\circ\bar{\cdot}$ does both. The table shows that every one of the four preserves $\mathbb{B}_\Phi$.

**The group remains the Klein group and acts faithfully.** On the slice the four maps are distinct as functions: the identity and ${}^{\natural}$ differ on every element with $\vec p\neq0$; the identity and $\bar{\cdot}$ differ on every element with $p_0\neq0$; ${}^{*}$ is the negation, which differs from the identity on every non-zero element, and from the other two likewise. The composition table of the four maps restricts from the complex algebra without change, so the group acting is still $V_4$. There is no kernel: a map of the group that is the identity on the slice is the identity. This is a property of the material slice and not of the algebra as a whole; the informational slice behaves differently.

**The action is a sign action on two blocks.** Reading the sign column, the group acts on the pair of blocks $(A_2,B_1)$ by

$$
\mathrm{id}:(+,\ +),\qquad {}^{\natural}:(+,\ -),\qquad \bar{\cdot}:(-,\ +),\qquad {}^{*}:(-,\ -).
$$

So the Klein group acts as the full group of independent sign changes of the two blocks. In particular the scalar block $A_2$ receives the character $\mathrm{id},{}^{\natural}\mapsto+$, $\bar{\cdot},{}^{*}\mapsto-$, and the vector block $B_1$ receives $\mathrm{id},\bar{\cdot}\mapsto+$, ${}^{\natural},{}^{*}\mapsto-$. The two characters are independent: knowing the sign on the scalar line and the sign on the vector triple identifies the map. This is the concrete form, on this slice, of the abstract statement that the Klein group is the product $\{\mathrm{id},{}^{\natural}\}\times\{\mathrm{id},{}^{*}\}$.

**The orbits.** The orbit of an element is the set of its four images:

$$
\operatorname{Orb}(p_0,\vec p)=\bigl\{\,i p_0e_t+\vec p,\quad i p_0e_t-\vec p,\quad -i p_0e_t+\vec p,\quad -i p_0e_t-\vec p\,\bigr\}.
$$

The four points form a rectangle of side lengths $2\lvert p_0\rvert$ and $2\lvert\vec p\rvert$ in the plane spanned by $ie_t$ and $\vec p$. The orbit has

- size $1$ only at $p_0=0$ and $\vec p=0$, the origin;
- size $2$ on $\{p_0=0,\ \vec p\neq0\}$ (two points $\pm\vec p$) and on $\{\vec p=0,\ p_0\neq0\}$ (two points $\pm ip_0e_t$);
- size $4$ on the open dense set $\{p_0\neq0,\ \vec p\neq0\}$.

Compare the general statement for the complex algebra, where orbit size $1$ occurs on the whole real line $\mathbb{R}e_t$ and orbit size $2$ on the three fixed spaces off that line. On the material slice the real line $\mathbb{R}e_t$ meets the slice only at $0$ (its scalar coefficient would have to be simultaneously real and purely imaginary) and the three fixed spaces are cut down to the line $i\mathbb{R}e_t$, the triple $\mathbb{R}^{3}$ and the origin. The generic orbit size four is inherited; the smaller orbits are the coordinate planes minus the origin.

**Example.** For $\tilde P_\Phi=3ie_t+4\vec e_x$ the images are $3ie_t+4\vec e_x$, $3ie_t-4\vec e_x$, $-3ie_t+4\vec e_x$ and $-3ie_t-4\vec e_x$: four distinct points, orbit size $4$, the corners of a rectangle of sides $6$ and $8$. For $\tilde P_\Phi=4\vec e_x$ the orbit is $\{\pm4\vec e_x\}$, size $2$. For $\tilde P_\Phi=3ie_t$ the orbit is $\{\pm3ie_t\}$, size $2$. For $0$ the orbit is $\{0\}$, size $1$.

## The Two Ledgers on the Slice

**The scalar part.** The scalar part of a material element is $i p_0$: purely imaginary. The additive ledger is the imaginary number

$$
2\,\mathrm{Sc}(\tilde P_\Phi)=2i p_0.
$$

It is additive, $\mathrm{Sc}(\tilde P_1+\tilde P_2)=\mathrm{Sc}\tilde P_1+\mathrm{Sc}\tilde P_2$, and it is the coefficient on the central line $A_2$. On the slice it is not real, so it cannot be a physical observable directly; what is real is its part divided by $i$, namely $p_0$. The factor $2$ is the matrix trace convention: in the two-by-two image the element has trace $2Q_t=2ip_0$.

**The norm.** The quaternionic norm of an element is $N(\tilde Q)=\sum_{\mu}Q_\mu^{2}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$. On the slice,

$$
N(\tilde P_\Phi)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=-p_0^{2}+p_x^{2}+p_y^{2}+p_z^{2}=-p_0^{2}+\lvert\vec p\rvert^{2}.
$$

It is real, *not* positive definite: $N(ie_t)=-1$, $N(\vec e_x)=+1$, $N(ie_t+\vec e_x)=0$. It is multiplicative, $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$, and it is the only multiplicative quadratic form of the algebra. So the norm is the multiplicative ledger, and the scalar part is the additive one.

**The identity that binds them.** With $Q_t=ip_0$, and writing $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}=\lvert\vec p\rvert^{2}$ for the vector square,

$$
N(\tilde P_\Phi)=Q_t^{2}+B^{2}=\bigl(\mathrm{Sc}\,\tilde P_\Phi\bigr)^{2}+\lvert\vec p\rvert^{2},\qquad B^{2}=\lvert\vec p\rvert^{2}\ge0.
$$

Hence $N(\tilde P_\Phi)\ge(\mathrm{Sc}\,\tilde P_\Phi)^{2}$ on the whole slice, with equality exactly on the scalar line $\vec p=0$. The inequality is not an accident: it is the statement that the vector square is a sum of three real squares and therefore definite, while the scalar square is negative definite. The pair (imaginary scalar; positive vector square) is the signature $(-,+,+,+)$ written on the two blocks.

**Nothing here is a convention of units.** Anti-Hermiticity forces the scalar coefficient to be imaginary and the vector coefficients to be real. The signature of $N$ is a consequence of those two facts and of the multiplication of the basis: the imaginary scalar unit satisfies $(ie_t)^{2}=-e_t$ and each real vector unit satisfies $\vec e_k^{2}=-e_t$, while the quaternionic norm is the sum of the *coefficients* squared, $Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$, so $Q_t^{2}=(ip_0)^{2}=-p_0^{2}$ while $Q_k^{2}=p_k^{2}$. The minus on $p_0^{2}$ is the central $i^{2}$; the plus on $p_k^{2}$ is because the vector coefficients are real.

**A check against the matrix image.** With $e_t\mapsto I_2$ and $\vec e_k\mapsto-i\sigma_k$, a material element has the image
$$
\tilde P_\Phi\longmapsto i\bigl(p_0I_2-\vec p\cdot\vec\sigma\bigr)=\begin{pmatrix}ip_0-ip_z&-ip_x-p_y\\ -ip_x+p_y&ip_0+ip_z\end{pmatrix}.
$$
Its trace is $2ip_0$, the scalar ledger; its determinant is $-p_0^{2}+\lvert\vec p\rvert^{2}=N(\tilde P_\Phi)$, the Lorentzian norm; and $\tfrac12\mathrm{tr}(M^{*}M)=p_0^{2}+\lvert\vec p\rvert^{2}=H(\tilde P_\Phi)$, the positive-definite form of the next article. So the three functions are the trace, the determinant and the Hilbert–Schmidt square of the same image. The identification is checked in *Comparison of Element Representations and Matrix Models*.

## The Product Leaves the Slice

The slice is a real subspace, not a subalgebra. The product of two material elements is computed with the quaternion product $\vec p\,\vec q=-(\vec p,\vec q)+\vec p\times\vec q$:

$$
\tilde P_\Phi\tilde P'_\Phi
=(ip_0e_t+\vec p)(iq_0e_t+\vec q)
=-(p_0q_0+\vec p\cdot\vec q)+i(p_0\vec q+q_0\vec p)+\vec p\times\vec q.
$$

The three pieces are: a *real* scalar, an *imaginary* vector, and a *real* vector. The Hermitian slice is the space of real scalar plus imaginary vector; the material slice is the space of imaginary scalar plus real vector. So the product has one foot in each sector unless the cross term vanishes.

**Symmetric and antisymmetric parts.** Adding and subtracting the reversed product gives

$$
\tilde P_\Phi\tilde P'_\Phi+\tilde P'_\Phi\tilde P_\Phi=-2(p_0q_0+\vec p\cdot\vec q)+2i(p_0\vec q+q_0\vec p)\in\mathbb{B}_\Psi,
$$

$$
\tilde P_\Phi\tilde P'_\Phi-\tilde P'_\Phi\tilde P_\Phi=2\,\vec p\times\vec q\in\mathbb{B}_\Phi .
$$

The anticommutator of two anti-Hermitian elements is Hermitian; the commutator is anti-Hermitian. This is the general fact $(XY)^{*}=Y^{*}X^{*}$ applied with $X^{*}=-X$ and $Y^{*}=-Y$: $XY+YX$ is fixed by ${}^{*}$ and $XY-YX$ is anti-fixed. The **commutator** of two material elements is $[\,\tilde P_\Phi,\tilde P'_\Phi\,]=2\vec p\times\vec q$: it depends only on the vector parts, it vanishes when the vector parts are parallel, and it lies in the spin-one carrier $\mathbb{R}^{3}$.

**Consequences.**

1. $\mathbb{B}_\Phi$ is not closed under the product. With $\tilde P_\Phi=ie_t+\vec e_x$,

$$
(ie_t+\vec e_x)^{2}=(ie_t)^{2}+2ie_t\vec e_x+\vec e_x^{2}=-e_t+2i\vec e_x-e_t=-2e_t+2i\vec e_x,
$$

a Hermitian element: its scalar part $-2$ is real. Writing the unit as $1$, the same computation is $(i+\vec e_x)^{2}=-2+2i\vec e_x$.
2. $\mathbb{B}_\Phi$ is closed under the commutator: $[\,\mathbb{B}_\Phi,\mathbb{B}_\Phi\,]\subseteq\mathbb{B}_\Phi$, and in fact equals the vector block $B_1$, because every real vector is a cross product (for instance $2\vec e_x\times\vec e_y=2\vec e_z$, and cyclically).
3. The kernel of the bracket is the centre of the slice, $A_2=i\mathbb{R}e_t$: $[\,ie_t,\tilde P_\Phi\,]=0$ for every $\tilde P_\Phi$.
4. The quotient $\mathbb{B}_\Phi/A_2$ is $\mathbb{R}^{3}$ with bracket $2(\vec p\times\vec q)$, so the derived algebra of the slice is the spin-one carrier.

**No non-zero idempotent.** Suppose $\tilde P_\Phi^{2}=\tilde P_\Phi$ and $\tilde P_\Phi^{*}=-\tilde P_\Phi$. Apply ${}^{*}$ to the square: $(\tilde P_\Phi^{2})^{*}=(\tilde P_\Phi^{*})^{2}=(-\tilde P_\Phi)^{2}=\tilde P_\Phi^{2}$, while $\tilde P_\Phi^{2}=\tilde P_\Phi$ and $\tilde P_\Phi^{*}=-\tilde P_\Phi$. Hence $\tilde P_\Phi=-\tilde P_\Phi$ and $\tilde P_\Phi=0$. So the only idempotent in the material slice is $0$.

**No non-zero square-zero element.** Suppose $\tilde P_\Phi^{2}=0$ with $\tilde P_\Phi=ip_0e_t+\vec p$. The square is

$$
(ip_0e_t+\vec p)^{2}=-(p_0^{2}+\lvert\vec p\rvert^{2})e_t+2ip_0\vec p .
$$

The vector part is $2ip_0\vec p=0$, so $p_0=0$ or $\vec p=0$. If $p_0=0$ the scalar part is $-\lvert\vec p\rvert^{2}=0$ and $\vec p=0$; if $\vec p=0$ the scalar part is $-p_0^{2}=0$ and $p_0=0$. In both cases $\tilde P_\Phi=0$. So there is no non-zero nilpotent of index two on the material slice.

**The contrast with the complex algebra.** On the complex algebra there are non-zero idempotents (the rank-one projectors $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12(e_t+i\vec u)$ and $\tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12(e_t-i\vec u)$ for a unit real axis $\vec u$), non-zero square-zero elements (the nilpotents of the minimal ideals) and a nilpotent stratum of real dimension four. None of them is material. The reason is the definite vector square: the idempotent equation has no solution on the slice because ${}^{*}$ acts as $-\mathrm{id}$ there, and the nilpotent equation has only the origin because $B^{2}=\lvert\vec p\rvert^{2}$ is a sum of real squares. Both obstructions are algebraic, not physical.

## The Slice Among the Six Subspaces

The six remarkable subspaces of the algebra are the fixed and anti-fixed spaces of the three non-identity involutions: the centre $\mathbb{B}_C=\mathbb{C}e_t$, the vector subspace $\mathbb{B}_V$, the quaternion subspace $\mathbb{B}_H$, the anti-quaternion subspace $\mathbb{B}_{iH}$, the Hermitian elements $\mathbb{B}_\Psi$ and the anti-Hermitian elements $\mathbb{B}_\Phi$. Their intersections with the material slice are read off the block decompositions:

| subspace | real basis blocks | intersection with $\mathbb{B}_\Phi$ | real dimension |
| --- | --- | --- | ---: |
| centre $\mathbb{B}_C$ | $A_1\oplus A_2$ | $A_2=i\mathbb{R}e_t$ | $1$ |
| vector subspace $\mathbb{B}_V$ | $B_1\oplus B_2$ | $B_1=\mathbb{R}^{3}$ | $3$ |
| quaternion $\mathbb{B}_H$ | $A_1\oplus B_1$ | $B_1=\mathbb{R}^{3}$ | $3$ |
| anti-quaternion $\mathbb{B}_{iH}$ | $A_2\oplus B_2$ | $A_2=i\mathbb{R}e_t$ | $1$ |
| Hermitian $\mathbb{B}_\Psi$ | $A_1\oplus B_2$ | $\{0\}$ | $0$ |
| anti-Hermitian $\mathbb{B}_\Phi$ | $A_2\oplus B_1$ | $\mathbb{B}_\Phi$ | $4$ |

The pattern is the one the block decomposition predicts: a subspace that contains $A_2$ meets the slice in at least $A_2$, a subspace that contains $B_1$ meets it in at least $B_1$, and the Hermitian slice, which contains neither, meets it only in $0$. The material slice and its Hermitian complement are the only two *four-dimensional* remarkable subspaces that are complementary; the other four are sums of one block from each pair and meet the slice in a proper block.

**Why the two Hermitian slices are the physical arenas.** The quaternionic norm restricted to the four four-dimensional remarkable subspaces has the signatures

| subspace | $N$ on the subspace | signature |
| --- | --- | ---: |
| $\mathbb{B}_H$ (real quaternions) | $q_t^{2}+q_x^{2}+q_y^{2}+q_z^{2}$ | $(4,0)$ |
| $\mathbb{B}_{iH}$ (imaginary quaternions) | $-(q_t^{2}+q_x^{2}+q_y^{2}+q_z^{2})$ | $(0,4)$ |
| $\mathbb{B}_\Phi$ (material) | $-p_0^{2}+p_x^{2}+p_y^{2}+p_z^{2}$ | $(3,1)$ |
| $\mathbb{B}_\Psi$ (informational) | $q_t^{2}-(q_x^{\prime\,2}+q_y^{\prime\,2}+q_z^{\prime\,2})$ | $(1,3)$ |

Only the two Hermitian sectors carry an indefinite norm; the two quaternion halves carry a definite one. An interval with a signature needs the indefinite reading, and this is the algebraic reason the two sectors — and not the quaternion or anti-quaternion subspaces — are the physical arenas. The material signature is $(3,1)$ with the negative direction on the imaginary scalar line; the informational signature is $(1,3)$ with the positive direction on the real scalar line.

## The Limits

- The slice is an element-level object. It carries no dynamics, no selection of future over past, and no scale. The four-momentum reading assigns $p_0$ to energy and $\vec p$ to momentum only after a unit and a sign convention are chosen.
- The conjugations are algebraic maps. Saying that ${}^{\natural}$ reverses the spatial vector is a reading of the coordinate table, not a spacetime operation. The group is the symmetry group of the coordinate blocks and not a group of physical transformations; the general group is stated in *The Lorentz Transformation* under *Biquaternion Universe Relativity*, where its action on the slice is read.
- The statement "no material idempotent" concerns strict idempotents of this slice; it does not say that the algebra has no idempotents and it does not say the informational sector has none (it has the pure states). The slice does carry scaled idempotents, the N-null elements $2iq'_t\tilde\Pi_{\mathrm{id}}(\pm\vec n)$: purely imaginary multiples of Hermitian projections, which satisfy $\tilde Q^{2}=\lambda\tilde Q$ with $\lambda=2iq'_t$ and are not projections. The spectral resolution of a material element is likewise borrowed from the other sector: its projectors are Hermitian elements of $\mathbb B_\Psi$ and its coefficients are purely imaginary (see [The Modes of a Four-Vector Are in the Other Sector](four-vectors-and-the-interval.html)).
- The two ledgers are not independent observables. The scalar part is imaginary and additive; the norm is real and multiplicative. A real scalar ledger would require a different slice.
- Every claim above is proved for the anti-Hermitian slice alone. The analogous tables for the informational slice are in [The Element and the Conjugations in the Informational Sector](the-element-and-the-conjugations-in-the-informational-sector.html); they are not the same tables with a sign changed.

## The Interpretations

### I.15.x — A Material Element Is a Four-Momentum and the Slice Is the Space of Four-Momenta

With $Q_t=ip_0$ and the three real vector coefficients collected into $\vec p$, the element reads as a four-component object with one timelike coordinate and three spacelike ones:

$$
\tilde P_\Phi=i p_0e_t+p_x\vec e_x+p_y\vec e_y+p_z\vec e_z.
$$

The identification is not an analogy imposed on the algebra: the basis $ie_t,\vec e_x,\vec e_y,\vec e_z$ has exactly one coordinate whose square in the norm is negative and three whose square is positive, so the quaternionic norm is the interval $N=-p_0^{2}+\lvert\vec p\rvert^{2}$. The word "momentum" reads the invariances: a unit-norm element acts by congruence and preserves $N$.

### I.15.y — The Four Conjugations Act as the Four Sign Choices of Time and Space

On the slice the four maps act by the sign patterns $(+,+)$, $(+,-)$, $(-,+)$, $(-,-)$ on the scalar line and the vector triple. Read physically, ${}^{\natural}$ reverses the spatial vector and keeps the energy; $\bar{\cdot}$ reverses the sign of the energy coordinate and keeps the momentum; ${}^{*}$ reverses both; the identity does nothing. The Klein group is therefore the group of independent reversals of the time and space coordinates of a four-momentum. It has order four and not eight because there are two blocks, not four.

### I.15.z — The Energy Coordinate Is the Imaginary Scalar and the Invariant Is the Real Norm

The scalar part of a material element is $ip_0$, purely imaginary (its trace is $2ip_0$), and the quaternionic norm is $-p_0^{2}+\lvert\vec p\rvert^{2}$, real. The imaginary trace is the additive ledger; the real norm is the multiplicative one. The identity $N=(\mathrm{Sc}\,\tilde P_\Phi)^{2}+\lvert\vec p\rvert^{2}$ says the vector square is the excess of the norm over the square of the scalar part, and its sign says the excess is non-negative. Energy and invariant are not two readings of one number: one is additive and imaginary, the other multiplicative and real.

### I.15.aa — The Slice Is a Lie Algebra, Not an Associative Subalgebra

The product of two material elements has a Hermitian symmetric part and an anti-Hermitian commutator part, $[\,\tilde P_\Phi,\tilde P'_\Phi\,]=2\vec p\times\vec q$. So the slice is closed under the commutator — it is a Lie subalgebra of $(\mathbb B,[\ ,\ ])$, with derived algebra the real vector triple — but it is not an associative subalgebra and, since its symmetrised product lands in $\mathbb B_\Psi$, not a Jordan subalgebra either. The reading is the adjoint action: the infinitesimal generators of the frame changes of a four-momentum are the vector cross products, and the energy line is central. This is why the algebra of rotations appears on the material slice without being put in by hand.

### I.15.ab — No Material Idempotent and No Material Nilpotent

The equations $\tilde P_\Phi^{2}=\tilde P_\Phi$ and $\tilde P_\Phi^{2}=0$ have only the zero solution in the slice, the first because ${}^{*}$ acts as $-\mathrm{id}$ on the slice and the second because the real vector square is definite. Every idempotent and every non-zero nilpotent of the algebra is non-material. The absence is structural: it follows from the signature of the slice and not from a choice of parameters. The ways the material slice meets the exceptional locus of the algebra are computed in [The Carriers, the Operators and the Zero-Divisor Cone in the Material Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-material-sector.html).

### I.15.ac — The Slice Meets the Real Line Only at the Origin

The intersection of the material slice with the real line $\mathbb{R}e_t$ is $\{0\}$: a scalar that is both real (for the real line) and purely imaginary (for anti-Hermiticity) is zero. This is why the orbit of size one occupies the origin alone and not a line, and why the fixed line of the group on the material slice is the imaginary scalar line, a different line. In the informational slice the real line is fixed pointwise; the comparison of the two orbit charts is in the informational article.

## Summary

- The material slice is $\mathbb{B}_\Phi=\{\tilde Q:\tilde Q^{*}=-\tilde Q\}=\{\tilde Q:\flat(\tilde Q)=\tilde Q\}$, of real dimension four, with real basis $ie_t,\vec e_x,\vec e_y,\vec e_z$ and the block splitting $A_2\oplus B_1$.
- All four maps of the Klein group preserve the slice and act faithfully: the four sign patterns of the scalar line and the vector triple.
- The fixed sets are the whole slice for $\mathrm{id}$, the line $i\mathbb{R}e_t$ for ${}^{\natural}$, the triple $\mathbb{R}^{3}$ for $\bar{\cdot}$, and $\{0\}$ for ${}^{*}$.
- The orbits have size $4$ generically, size $2$ on the two coordinate planes minus the origin, and size $1$ only at the origin.
- The two ledgers are the imaginary trace $2i p_0$ (additive) and the real norm $N=-p_0^{2}+\lvert\vec p\rvert^{2}$ (multiplicative), with $N\ge(\mathrm{Sc}\,\tilde P_\Phi)^{2}$.
- The slice is closed under the commutator $[\,\tilde P_\Phi,\tilde P'_\Phi\,]=2\vec p\times\vec q$ and not under the product; it has no non-zero idempotent and no non-zero square-zero element.
- Among the six remarkable subspaces only the two Hermitian ones carry an indefinite norm; the material signature is $(3,1)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}_\Phi$ | the material (anti-Hermitian) slice, fixed by $\flat=-{}^{*}$ |
| $\tilde P_\Phi=ip_0e_t+\vec p$ | a material element, a four-momentum |
| ${}^{\natural},{}^{*},\bar{\cdot}$ | quaternion, Hermitian and coefficient conjugation |
| $\flat=-{}^{*}$ | the sign-twisted adjoint, identity on $\mathbb{B}_\Phi$ |
| $A_1,A_2,B_1,B_2$ | the real blocks $\mathbb{R}e_t$, $\mathbb{R}(ie_t)$, the real vector triple, the imaginary vector triple |
| $N=-p_0^{2}+\lvert\vec p\rvert^{2}$ | the quaternionic norm, the interval |
| $B^{2}=\lvert\vec p\rvert^{2}$ | the vector square, the momentum squared |
| $\operatorname{Orb}$ | the set of the four images under the Klein group |

## Further Reading

[The Element and the Conjugations in the Informational Sector](the-element-and-the-conjugations-in-the-informational-sector.html) gives the parallel tables on $\mathbb{B}_\Psi$. [The Complex Four-Dimensional Space: Results Used in the Biquaternion Algebra](the-complex-four-dimensional-space-results-used-in-the-biquaternion-algebra.html) states the vocabulary on the full algebra. [The Forms, the Norms and the Mass Shell in the Material Sector](the-forms-the-norms-and-the-mass-shell-in-the-material-sector.html) reads the four forms on this slice. [The Carriers, the Operators and the Zero-Divisor Cone in the Material Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-material-sector.html) takes up the action of the unit-norm elements and the cone. [The Two Sectors: The Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html) owns the split and the bridges between the two sectors.

*The series this group reads.* [Material Theory on Biquaternions: The Material Sector, Forms and Strata](../articles_maths/material-theory-on-biquaternions-the-material-sector-forms-and-strata.html) is the lead of the material series; [The Element, the Conjugations, the Lie Algebra and the Adjoint Action in the Material Sector](../articles_maths/material-theory-element-conjugations-and-the-lie-algebra.html) is the mathematics article this entry reads.
