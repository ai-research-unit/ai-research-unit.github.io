# __The Element and the Conjugations in the Informational Sector__

----> <a href="../articles_physics_simplified/the-element-and-the-conjugations-in-the-informational-sector_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The informational sector is the Hermitian half of the biquaternion algebra. An element of it is a Hermitian biquaternion,

$$
\tilde Q_\Psi=s_0e_t+i\vec s,\qquad s_0\in\mathbb{R},\quad \vec s=s_x\vec e_x+s_y\vec e_y+s_z\vec e_z,\quad s_x,s_y,s_z\in\mathbb{R},
$$

and the slice it fills,

$$
\mathbb{B}_\Psi=\bigl\{\tilde Q\in\mathbb{B}\ :\ \tilde Q^{*}=\tilde Q\bigr\},
$$

is four real dimensional. It is the real form fixed by the Hermitian conjugation ${}^{*}$, one of the six remarkable subspaces of the algebra, and it is the space on which the quaternionic norm reads with a single negative direction and the scalar ledger reads real.

The algebra carries four maps that permute the coordinates: the identity, the quaternion conjugation ${}^{\natural}$, the coefficient conjugation $\bar{\cdot}$ and the Hermitian conjugation ${}^{*}$. On the whole algebra they form a Klein four-group. The question this article answers is what that group does *inside* the slice: which maps leave the slice invariant, which points each map fixes, how the orbits fall, and which algebraic structures the slice inherits and which it does not.

**The result in one line.** All four maps preserve $\mathbb{B}_\Psi$; on the slice ${}^{*}$ is the identity and $\bar{\cdot}$ and ${}^{\natural}$ coincide, so the group acts through its two-element quotient with kernel $\{1,{}^{*}\}$; the fixed set of the surviving involution is the real line $\mathbb{R}e_t$; the orbits have size $2$ off that line and size $1$ on it; the slice is closed under the anticommutator and not under the commutator; it is a Jordan algebra, contains idempotents (the pure states) and no non-zero square-zero element; and its two ledgers are the real scalar $2\,\mathrm{Sc}(\tilde Q_\Psi)=2s_0$ and the indefinite norm $N=s_0^{2}-\lvert\vec s\rvert^{2}$.

**Why a separate article is needed.** The group of involutions, the six subspaces and the coordinate rules are established once, on the complex algebra, in *The Four Conjugations* and *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*. What those articles do not state is the restriction to this particular real form: which involution acts as the identity here, which fixed sets collapse, which products stay inside, and where the intuition from the complex algebra fails. On the Hermitian slice the collapse is the opposite of the material one: there the group is faithful, here it is not. The material counterpart is [The Element and the Conjugations in the Material Sector](the-element-and-the-conjugations-in-the-material-sector.html); the two tables are not the same table with a sign changed.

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

and the equation $\tilde Q^{*}=\tilde Q$ reads, coefficient by coefficient, $\bar Q_t=Q_t$ and $-\bar Q_k=Q_k$ for $k=x,y,z$. The first says $Q_t$ is real and the second says the three vector coefficients are purely imaginary. So

$$
\mathbb{B}_\Psi=\bigl\{Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\ :\ Q_t\in\mathbb{R},\ Q_x,Q_y,Q_z\in i\mathbb{R}\bigr\},
$$

which is the form used in the Introduction, with $Q_t=s_0$ and $Q_k=i s_k$.

**The real basis and the two blocks.** Put

$$
A_1=\mathbb{R}e_t,\qquad B_2=\operatorname{span}_{\mathbb{R}}\{i\vec e_x,i\vec e_y,i\vec e_z\}.
$$

Then $\mathbb{B}_\Psi=A_1\oplus B_2$ as real vector spaces, of real dimensions $1$ and $3$. The four coordinate blocks of *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace* are

$$
A_1=\mathbb{R}e_t,\qquad A_2=\mathbb{R}(ie_t),\qquad B_1=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\},\qquad B_2=\operatorname{span}_{\mathbb{R}}\{i\vec e_x,i\vec e_y,i\vec e_z\},
$$

and every remarkable subspace is a sum of two of them. The informational slice is the sum of the real scalar block and the imaginary vector block; the material slice is the sum of the other two, $\mathbb{B}_\Phi=A_2\oplus B_1$.

**Not a complex subspace.** Multiplication by the central unit is the complex structure $J(\tilde Q)=i\tilde Q$. It has $J^{2}=-\mathrm{id}$ and it carries $\mathbb{B}_\Psi$ onto $\mathbb{B}_\Phi$: if $\tilde Q$ is Hermitian then $(i\tilde Q)^{*}=(-i)\tilde Q^{*}=-i\tilde Q=-(i\tilde Q)$, so $i\tilde Q$ is anti-Hermitian. Hence

$$
i\mathbb{B}_\Psi=\mathbb{B}_\Phi,\qquad \mathbb{B}_\Psi\cap\mathbb{B}_\Phi=\{0\},\qquad \mathbb{B}=\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi
$$

as real vector spaces. The informational slice is a real form of the complex algebra, of real dimension four, not a complex two-dimensional subspace. Every statement below is a statement over $\mathbb{R}$.

**A check against the matrix image.** With $e_t\mapsto I_2$ and $\vec e_k\mapsto-i\sigma_k$, the element $\tilde Q_\Psi=s_0e_t+i\vec s$ has the image

$$
\tilde Q_\Psi\longmapsto s_0I_2+\vec s\cdot\vec\sigma=\begin{pmatrix}s_0+s_z&s_x-is_y\\ s_x+is_y&s_0-s_z\end{pmatrix}.
$$

Its trace is $2s_0$, the additive ledger; its determinant is $s_0^{2}-\lvert\vec s\rvert^{2}=N(\tilde Q_\Psi)$, the multiplicative ledger; and $\tfrac12\mathrm{tr}(M^{*}M)=s_0^{2}+\lvert\vec s\rvert^{2}=H(\tilde Q_\Psi)$, the Hermitian form. So the three functions are the trace, the determinant and the Hilbert–Schmidt square of the same image, exactly as on the material slice with the opposite sign on the determinant. The identification is checked in *Comparison of Element Representations and Matrix Models*.

## The Four Maps on the Slice

Write an informational element as $\tilde Q_\Psi=s_0e_t+i\vec s$ with $s_0$ and $\vec s$ real, and apply each map directly:

| map | action on $s_0e_t+i\vec s$ | signs on $(s_0;\vec s)$ | fixed set in $\mathbb{B}_\Psi$ | real dimension |
| --- | --- | --- | --- | ---: |
| $\mathrm{id}$ | $s_0e_t+i\vec s$ | $(+;\ \vec s)$ | the whole slice | $4$ |
| ${}^{\natural}$ | $s_0e_t-i\vec s$ | $(+;\ -\vec s)$ | $\mathbb{R}e_t$ | $1$ |
| $\bar{\cdot}$ | $s_0e_t-i\vec s$ | $(+;\ -\vec s)$ | $\mathbb{R}e_t$ | $1$ |
| ${}^{*}$ | $s_0e_t+i\vec s$ | $(+;\ \vec s)$ | the whole slice | $4$ |

Each row is a substitution in the definition of the map: ${}^{\natural}$ keeps the scalar and negates the vector; $\bar{\cdot}$ conjugates every coefficient, which fixes the real $s_0$ and negates the three purely imaginary $i s_k$; ${}^{*}={}^{\natural}\circ\bar{\cdot}$ does both, which is the identity on the slice. The table shows that every one of the four preserves $\mathbb{B}_\Psi$.

**The group collapses to a quotient.** On the slice ${}^{*}$ is the identity and ${}^{\natural}=\bar{\cdot}$: two of the four maps coincide, and the composition table of $V_4$ restricts to $V_4/\{1,{}^{*}\}\cong\mathbb{Z}/2$. The kernel of the action is $\{1,{}^{*}\}$; the surviving involution is the reflection $\vec s\mapsto-\vec s$ of the imaginary vector triple with the scalar line fixed. This is the opposite of the material slice, where the action is faithful and the four maps are distinct as functions. The collapse is a property of the slice and not a claim that the algebra loses its involutions: on the full algebra the four maps are distinct and $V_4$ is faithful.

**The action is a sign action on two blocks.** The surviving involution acts on the pair of blocks $(A_1,B_2)$ by

$$
\mathrm{id}:(+,\ +),\qquad {}^{\natural},\bar{\cdot}: (+,\ -),\qquad {}^{*}:(+,\ +).
$$

So the quotient acts as the sign change of the vector block alone, leaving the scalar block fixed pointwise. There is no independent sign on the scalar line: the character $\mathrm{id}\mapsto+$, ${}^{\natural}\mapsto-$ is the only non-trivial one, and the scalar line is the common fixed set of the whole group.

**The orbits.** The orbit of an element is the set of its images:

$$
\operatorname{Orb}(s_0,\vec s)=\bigl\{\,s_0e_t+i\vec s,\quad s_0e_t-i\vec s\,\bigr\},
$$

two points symmetric through the real line $\mathbb{R}e_t$. The orbit has

- size $1$ on $\mathbb{R}e_t$, that is $\vec s=0$: the whole fixed line, not a single point;
- size $2$ on the open dense set $\vec s\neq0$.

Compare the general statement for the complex algebra, where orbit size $1$ occurs on the real line $\mathbb{R}e_t$ and orbit size $2$ on the three fixed spaces off that line. On the informational slice the line $\mathbb{R}e_t$ lies entirely inside the slice, so the small orbit is a line and not the origin; the material slice meets that line only at $0$. The generic orbit size is $2$ here and $4$ there, because the kernel absorbs the other two images.

**Example.** For $\tilde Q_\Psi=2e_t+3i\vec e_x$ the images are $2e_t+3i\vec e_x$ and $2e_t-3i\vec e_x$: two distinct points, orbit size $2$. For $\tilde Q_\Psi=2e_t$ the orbit is $\{2e_t\}$, size $1$. For $\tilde Q_\Psi=i\vec e_y$ the orbit is $\{\pm i\vec e_y\}$, size $2$: the centre is fixed and the traceless directions are reflected.

## The Two Ledgers on the Slice

**The scalar part.** The scalar part of an informational element is $s_0$: real. The additive ledger is the real number

$$
2\,\mathrm{Sc}(\tilde Q_\Psi)=2s_0.
$$

It is additive, $\mathrm{Sc}(\tilde Q_1+\tilde Q_2)=\mathrm{Sc}\tilde Q_1+\mathrm{Sc}\tilde Q_2$, and it is the coefficient on the central line $A_1$. On the slice it is real, so it can be a physical observable directly: it is the trace of the matrix image, in units where the trace of $e_t$ is $2$. The factor $2$ is the matrix trace convention.

**The norm.** The quaternionic norm of an element is $N(\tilde Q)=\sum_{\mu}Q_\mu^{2}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$. On the slice,

$$
N(\tilde Q_\Psi)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=s_0^{2}-s_x^{2}-s_y^{2}-s_z^{2}=s_0^{2}-\lvert\vec s\rvert^{2}.
$$

It is real, *not* positive definite: $N(e_t)=+1$, $N(i\vec e_x)=-1$, $N(e_t+i\vec e_x)=0$. It is multiplicative, $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$, and it is the only multiplicative quadratic form of the algebra. So the norm is the multiplicative ledger, and the scalar part is the additive one.

**The identity that binds them.** With $Q_t=s_0$ and writing $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}=-\lvert\vec s\rvert^{2}$ for the square of the imaginary vector part,

$$
N(\tilde Q_\Psi)=Q_t^{2}+B^{2}=\bigl(\mathrm{Sc}\,\tilde Q_\Psi\bigr)^{2}-\lvert\vec s\rvert^{2},\qquad B^{2}=-\lvert\vec s\rvert^{2}\le0.
$$

Hence $N(\tilde Q_\Psi)\le(\mathrm{Sc}\,\tilde Q_\Psi)^{2}$ on the whole slice, with equality exactly on the scalar line $\vec s=0$. The inequality is the statement that the vector block is negative definite, while the scalar block is positive definite. The pair (real scalar; negative imaginary vector square) is the signature $(1,3)$ written on the two blocks: the scalar line is the one positive direction and the imaginary vector triple the three negative ones. The material slice has the sign pattern reversed, $(3,1)$.

**Nothing here is a convention of units.** Hermiticity forces the scalar coefficient to be real and the vector coefficients to be purely imaginary. The signature of $N$ is a consequence of those two facts and of the multiplication of the basis: each imaginary vector unit satisfies $(i\vec e_k)^{2}=-\vec e_k^{2}$, while the quaternionic norm is the sum of the *coefficients* squared, so $Q_t^{2}=s_0^{2}$ and $Q_k^{2}=(is_k)^{2}=-s_k^{2}$. The plus on $s_0^{2}$ is the realness of the scalar coefficient; the minus on $s_k^{2}$ is the $i^{2}$ inside the vector coefficient.

**The four forms on the slice.** The four forms restrict to two quadratics up to sign, with the opposite signs to the material case:

$$
P=s_0^{2}+\lvert\vec s\rvert^{2},\qquad N=s_0^{2}-\lvert\vec s\rvert^{2},\qquad
H=s_0^{2}+\lvert\vec s\rvert^{2}=P,\qquad \mathrm{Kr}=-s_0^{2}+\lvert\vec s\rvert^{2}=-N .
$$

So on the informational slice $P=H$ with a plus sign and $\mathrm{Kr}=-N$; the material slice has $P=-H$ and $\mathrm{Kr}=-N$. The collapse is the same phenomenon and the sign is different, because the definite pair here is built on the real scalar line and the positive real sums, there on the imaginary scalar line. The forms are read in [The Forms, the Norms and the State Slice in the Informational Sector](the-forms-the-norms-and-the-state-slice-in-the-informational-sector.html).

## The State Slice

**Normalisation.** The condition $2\,\mathrm{Sc}(\tilde Q_\Psi)=1$ fixes $s_0=\tfrac12$. In the corpus convention a state is written

$$
\tilde\rho_\Psi=\tfrac12\bigl(e_t+i\vec s_{\mathrm B}\bigr),\qquad \lvert\vec s_{\mathrm B}\rvert\le 1,\qquad N(\tilde\rho_\Psi)=\tfrac14\bigl(1-\lvert\vec s_{\mathrm B}\rvert^{2}\bigr),
$$

where $\vec s_{\mathrm B}$ is the Bloch vector and the vector coefficient of the general element is $\vec s=\vec s_{\mathrm B}/2$. The scalar ledger has become the trace. The slice is the affine hyperplane $2s_0=1$ in $\mathbb{B}_\Psi$, of real dimension three, and the norm restricted to it reads as $N=\tfrac14(1-\lvert\vec s_{\mathrm B}\rvert^{2})$.

**The positivity cone.** In the matrix image the state is $M=\tfrac12(I_2+\vec s_{\mathrm B}\cdot\vec\sigma)$, with eigenvalues $\tfrac12(1\pm\lvert\vec s_{\mathrm B}\rvert)$. It is positive semidefinite exactly when $\lvert\vec s_{\mathrm B}\rvert\le1$; it is positive definite when $\lvert\vec s_{\mathrm B}\rvert<1$. The cone of positive Hermitian elements is therefore $s_0\ge0$ and $N\ge0$, which in the slice $2s_0=1$ is the closed unit ball:

- $\lvert\vec s_{\mathrm B}\rvert<1$: the mixed states, the interior of the ball;
- $\lvert\vec s_{\mathrm B}\rvert=1$: the pure states, the boundary sphere, where $N=0$;
- $\vec s_{\mathrm B}=0$: the maximally mixed state, the centre, where $N=\tfrac14$ is maximal on the slice;
- $\lvert\vec s_{\mathrm B}\rvert>1$: $N<0$, not a state.

So the quaternionic norm is the purity ledger: it vanishes exactly on the pure states and takes its maximum at the centre. The inversion $N\mapsto-N$ exchanges the two sectors' readings of the same function: on the material slice $N=0$ is the light cone and $N<0$ is the mass shell (with the sign convention of *Relativity*); on the informational slice $N=0$ is the pure boundary and $N>0$ is the interior.

**Idempotents.** The pure states are the rank-one idempotents $\tilde Q_{\mathrm{id}}(\vec n)=\tfrac12(e_t+i\vec n)$ with $\lvert\vec n\rvert=1$: indeed $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$ and $N(\tilde Q_{\mathrm{id}})=0$. The slice therefore contains non-zero idempotents, unlike the material slice. It contains no non-zero square-zero element: the square of a Hermitian element is Hermitian, and if $\tilde Q_\Psi^{2}=0$ then its image $M$ is a Hermitian matrix with $M^{2}=0$, which forces $M=0$ since a Hermitian matrix is diagonalisable with real eigenvalues. This is the nilpotent-stratum contrast with the material side.

**The product and the anticommutator.** For two Hermitian elements the product is not Hermitian in general: its commutator is anti-Hermitian,

$$
\tilde Q_\Psi\tilde Q'_\Psi+\tilde Q'_\Psi\tilde Q_\Psi\in\mathbb{B}_\Psi,\qquad
\tilde Q_\Psi\tilde Q'_\Psi-\tilde Q'_\Psi\tilde Q_\Psi\in\mathbb{B}_\Phi .
$$

So $\mathbb{B}_\Psi$ is closed under the anticommutator (Jordan product) and not under the commutator; the commutator lands in the material slice. The material slice has the opposite closure: closed under the commutator, not the product. The two slices are the two halves of the same Jordan–Lie pair.

## The Slice Among the Six Subspaces

The six remarkable subspaces of the algebra are the fixed and anti-fixed spaces of the three non-identity involutions: the centre $\mathbb{B}_C=\mathbb{C}e_t$, the vector subspace $\mathbb{B}_V$, the quaternion subspace $\mathbb{B}_H$, the anti-quaternion subspace $\mathbb{B}_{iH}$, the Hermitian elements $\mathbb{B}_\Psi$ and the anti-Hermitian elements $\mathbb{B}_\Phi$. Their intersections with the informational slice are read off the block decompositions:

| subspace | real basis blocks | intersection with $\mathbb{B}_\Psi$ | real dimension |
| --- | --- | --- | ---: |
| centre $\mathbb{B}_C$ | $A_1\oplus A_2$ | $A_1=\mathbb{R}e_t$ | $1$ |
| vector subspace $\mathbb{B}_V$ | $B_1\oplus B_2$ | $B_2=i\mathbb{R}^{3}$ | $3$ |
| quaternion $\mathbb{B}_H$ | $A_1\oplus B_1$ | $A_1=\mathbb{R}e_t$ | $1$ |
| anti-quaternion $\mathbb{B}_{iH}$ | $A_2\oplus B_2$ | $B_2=i\mathbb{R}^{3}$ | $3$ |
| Hermitian $\mathbb{B}_\Psi$ | $A_1\oplus B_2$ | $\mathbb{B}_\Psi$ | $4$ |
| anti-Hermitian $\mathbb{B}_\Phi$ | $A_2\oplus B_1$ | $\{0\}$ | $0$ |

The pattern is the block pattern: a subspace that contains $A_1$ meets the slice in at least $A_1$, one that contains $B_2$ meets it in at least $B_2$, and the material slice, which contains neither, meets it only in $0$. The two Hermitian slices are the only two four-dimensional remarkable subspaces that are complementary; the other four meet the slice in a proper block.

**The signatures.** The quaternionic norm restricted to the four four-dimensional remarkable subspaces has the signatures

| subspace | $N$ on the subspace | signature |
| --- | --- | ---: |
| $\mathbb{B}_H$ (real quaternions) | $q_t^{2}+q_x^{2}+q_y^{2}+q_z^{2}$ | $(4,0)$ |
| $\mathbb{B}_{iH}$ (imaginary quaternions) | $-(q_t^{2}+q_x^{2}+q_y^{2}+q_z^{2})$ | $(0,4)$ |
| $\mathbb{B}_\Phi$ (material) | $-p_0^{2}+p_x^{2}+p_y^{2}+p_z^{2}$ | $(3,1)$ |
| $\mathbb{B}_\Psi$ (informational) | $q_t^{2}-(q_x^{\prime\,2}+q_y^{\prime\,2}+q_z^{\prime\,2})$ | $(1,3)$ |

Only the two Hermitian sectors carry an indefinite norm; the two quaternion halves carry a definite one. The informational signature is $(1,3)$ with the positive direction on the real scalar line; the material signature is $(3,1)$ with the negative direction on the imaginary scalar line. This is the algebraic reason the two sectors, and not the quaternion or anti-quaternion subspaces, are the physical arenas.

## The Limits

- The slice is an element-level object. It carries no dynamics, no selection of the Born weight and no measurement; the identification of the state slice as a probability space belongs to *Biquaternion Universe Informational Quantum Physics*.
- The collapse of the conjugation group is a property of the slice and not a claim that the algebra loses its involutions. On the full algebra the four maps remain distinct and the Klein group remains faithful.
- The idempotents in the informational slice are rank-one Hermitian projections; the name *idempotent* is shared with the complex algebra, but the absence of material idempotents is a statement about the other slice and not about this one.
- The identification of $2\,\mathrm{Sc}$ with a matrix trace uses the two-by-two matrix model, $e_t\mapsto I_2$, $\vec e_k\mapsto-i\sigma_k$; it is a representation statement and not an identity of the abstract algebra.
- The positivity cone $N\ge0$ is read on the Hermitian slice; on the full algebra the same inequality is not a cone of an element-wise order without a *-structure.
- The state slice is the affine hyperplane $2s_0=1$, not a level set of $N$. This is the structural difference from the material mass shell, $N=-m^{2}$.

## The Interpretations

### I.17.a — An Informational Element Is a Hermitian Matrix and the Slice Is the Space of Hermitian Matrices

With $s_0$ real and $\vec s$ real, the element reads as a Hermitian $2\times2$ matrix $s_0I_2+\vec s\cdot\vec\sigma$:

$$
\tilde Q_\Psi=s_0e_t+i\vec s\longmapsto \begin{pmatrix}s_0+s_z&s_x-is_y\\ s_x+is_y&s_0-s_z\end{pmatrix}.
$$

The identification is not an analogy imposed on the algebra: the basis $e_t,i\vec e_x,i\vec e_y,i\vec e_z$ has one coordinate whose square in the norm is positive and three whose square is negative, so the quaternionic norm is $s_0^{2}-\lvert\vec s\rvert^{2}$, the signature of a Hermitian form. The word *Hermitian* reads the invariances: the slice is the fixed set of ${}^{*}$ and its elements are the observables and states of the quantum reading.

### I.17.b — On the Informational Slice the Klein Group Acts Through a Two-Element Quotient

Because ${}^{*}$ is the identity on $\mathbb{B}_\Psi$ and ${}^{*}={}^{\natural}\circ\bar{\cdot}$, the two involutions $\bar{\cdot}$ and ${}^{\natural}$ coincide there: both act as $\vec s\mapsto-\vec s$ with the scalar fixed. The four maps are therefore distinct on the complex algebra and only two distinct functions on the slice; the kernel is $\{1,{}^{*}\}$. The fixed set of the surviving involution is the real line $\mathbb{R}e_t$, so the orbits have size $1$ on that line and size $2$ off it. The collapse is structural and not a loss of information about the algebra: the algebra still has four conjugations; the slice sees two.

### I.17.c — The Scalar Ledger Is the Trace and the Norm Is the Determinant

The additive ledger is $2\,\mathrm{Sc}(\tilde Q_\Psi)=2s_0$, the trace of the matrix image; the multiplicative ledger is $N=s_0^{2}-\lvert\vec s\rvert^{2}$, the determinant. The identity $N=(\mathrm{Sc}\,\tilde Q_\Psi)^{2}-\lvert\vec s\rvert^{2}$ says the imaginary vector square is the deficit of the determinant from the square of the half-trace. The two ledgers are not independent: the trace fixes the centre, the determinant fixes the difference $s_0^{2}-\lvert\vec s\rvert^{2}$; together they recover $s_0$ and $\lvert\vec s\rvert$ separately, which is why $(s_0,\lvert\vec s\rvert)$ is a coordinate system on the slice.

### I.17.d — The Positivity Cone Is the Bloch Ball and the Pure States Are Its Zero-Divisor Boundary

Inside the slice the positive Hermitian elements are $s_0\ge0$ and $N\ge0$, which in the matrix image is the pair of eigenvalues $s_0\pm\lvert\vec s\rvert\ge0$. On the trace-one slice $2s_0=1$ this is the closed unit ball $\lvert\vec s_{\mathrm B}\rvert\le1$. The boundary $\lvert\vec s_{\mathrm B}\rvert=1$ is exactly the zero set of $N$, the rank-one idempotents $\tilde Q_{\mathrm{id}}(\vec n)$. So the zero-divisor cone of the algebra cuts the state slice in the pure-state sphere: the boundary of the ball is the set of states of unit purity.

### I.17.e — On the Informational Slice the Four Forms Collapse With Plus Signs

Because an informational element has a real scalar coefficient and purely imaginary vector coefficients, coefficient conjugation acts on it by a sign on the vector part alone. The bilinear/sesquilinear distinction collapses, and the four forms become $P=H=s_0^{2}+\lvert\vec s\rvert^{2}$ and $N=s_0^{2}-\lvert\vec s\rvert^{2}$, $\mathrm{Kr}=-N$. The inertias are $(4,0)$ for $P=H$, $(1,3)$ for $N$ and $(3,1)$ for $\mathrm{Kr}=-N$. The definite pair is the plain and the Hermitian form, the indefinite pair the quaternionic and the Krein; this is the same collapse as on the material slice with the definite pair exchanged ($P=-H$ there).

### I.17.f — The Slice Is a Jordan Algebra, Not a Lie Algebra

For two Hermitian elements the anticommutator is Hermitian and the commutator is anti-Hermitian:

$$
\tilde Q_\Psi\tilde Q'_\Psi+\tilde Q'_\Psi\tilde Q_\Psi\in\mathbb{B}_\Psi,\qquad
\tilde Q_\Psi\tilde Q'_\Psi-\tilde Q'_\Psi\tilde Q_\Psi\in\mathbb{B}_\Phi .
$$

So $\mathbb{B}_\Psi$ is closed under the Jordan product and not under the commutator; the commutator lands in the material slice. The material slice is closed under the commutator and not under the product: it is a Lie algebra, this one a Jordan algebra. The pair is the same algebra read on its two real forms; the closure statements are dual.

### I.17.g — The Slice Meets the Real Line in a Whole Line, Not Only the Origin

The intersection of the informational slice with the real line $\mathbb{R}e_t$ is the whole line: a real scalar is Hermitian, so every $s_0e_t$ lies in $\mathbb{B}_\Psi$. This is why the orbit of size one is the line $\mathbb{R}e_t$ and not the origin, and why the fixed set of the surviving involution is a line. The material slice meets the same real line only at $0$, because a scalar cannot be both real and purely imaginary; the contrast is the signature contrast in its simplest form.

## Summary

- The informational slice is $\mathbb{B}_\Psi=\{\tilde Q:\tilde Q^{*}=\tilde Q\}$, of real dimension four, with real basis $e_t,i\vec e_x,i\vec e_y,i\vec e_z$ and the block splitting $A_1\oplus B_2$.
- All four maps of the Klein group preserve the slice; ${}^{*}$ is the identity and $\bar{\cdot}={}^{\natural}$, so the group acts through a two-element quotient with kernel $\{1,{}^{*}\}$.
- The fixed set of the surviving involution is the real line $\mathbb{R}e_t$; the orbits have size $1$ on that line and size $2$ off it.
- The two ledgers are the real trace $2s_0$ (additive) and the real norm $N=s_0^{2}-\lvert\vec s\rvert^{2}$ (multiplicative), with $N\le(\mathrm{Sc}\,\tilde Q_\Psi)^{2}$.
- On the state slice $2s_0=1$: $N=\tfrac14(1-\lvert\vec s_{\mathrm B}\rvert^{2})$, the positivity cone is the closed unit ball $\lvert\vec s_{\mathrm B}\rvert\le1$, the boundary is the pure-state sphere of rank-one idempotents, and the centre is maximally mixed.
- The slice is closed under the anticommutator (Jordan) and not under the commutator; the commutator lands in $\mathbb{B}_\Phi$.
- On the slice the four forms collapse to $P=H=s_0^{2}+\lvert\vec s\rvert^{2}$, $N=s_0^{2}-\lvert\vec s\rvert^{2}$, $\mathrm{Kr}=-N$.
- Among the six remarkable subspaces only the two Hermitian ones carry an indefinite norm; the informational signature is $(1,3)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}_\Psi$ | the informational (Hermitian) slice |
| $\tilde Q_\Psi=s_0e_t+i\vec s$ | an informational element |
| $\bar{\cdot}$, ${}^{\natural}$, ${}^{*}$ | coefficient, quaternion and Hermitian conjugation |
| $A_1,A_2,B_1,B_2$ | the real blocks $\mathbb{R}e_t$, $\mathbb{R}(ie_t)$, the real vector triple, the imaginary vector triple |
| $N=s_0^{2}-\lvert\vec s\rvert^{2}$ | the quaternionic norm, the determinant |
| $\tilde\rho_\Psi=\tfrac12(e_t+i\vec s_{\mathrm B})$ | the state element with $2\,\mathrm{Sc}(\tilde\rho_\Psi)=1$ |
| $\tilde Q_{\mathrm{id}}(\vec n)=\tfrac12(e_t+i\vec n)$ | the rank-one idempotent, a pure state |
| $\operatorname{Orb}$ | the set of images under the Klein group |

## Further Reading

[The Element and the Conjugations in the Material Sector](the-element-and-the-conjugations-in-the-material-sector.html) gives the parallel tables on $\mathbb{B}_\Phi$. [The Complex Four-Dimensional Space: Results Used in the Biquaternion Algebra](the-complex-four-dimensional-space-results-used-in-the-biquaternion-algebra.html) states the vocabulary on the full algebra. [The Forms, the Norms and the State Slice in the Informational Sector](the-forms-the-norms-and-the-state-slice-in-the-informational-sector.html) reads the four forms on this slice. [The Carriers, the Operators and the Zero-Divisor Cone in the Informational Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-informational-sector.html) carries the same slice into the operators.

*The series this entry reads.* [The Informational Sector of the Biquaternions](../articles_maths/the-informational-sector-of-the-biquaternions.html) is the instance article of the informational series; [Informational-Material Theory on Biquaternions: The Common Setting](../articles_maths/informational-material-theory-on-biquaternions.html) is the parent lead of the block.
