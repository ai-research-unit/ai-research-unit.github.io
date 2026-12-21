# __The Rotation Factor in the Complexified Defining Representation__

## The Claim

**One sentence.** The rotation factor $\tilde u_{\mathrm r}$ of the polar decomposition of a biquaternion is an element of $SU(2)$, and the rotation it performs can be written instead as a real $3\times3$ matrix $R$, read over $\mathbb{C}$ inside $SU(3)$ and padded to $\operatorname{diag}(R,1)$ inside $SU(4)$; the second writing is direction-free, needs no covering group, and is exactly the bottom-right block of a matrix the corpus already prints.

**Why this is worth an article.** The corpus reads the rotation factor in one display only, the $2\times2$ block of the idempotent frame, and that display privileges one axis. The paper under reading develops a second display in the abstract, and the corpus has never written it down for the rotor. This article transposes the paper into the corpus's own objects, with the matrices written out, and states exactly what changes.

**The two writings in one line each.**

- The **spinor writing**: $\tilde u_{\mathrm r}$ itself, a unit real quaternion, an element of $SU(2)=S^3$, read in the $2\times2$ block of a frame.
- The **vector writing**: the matrix $R(\tilde u_{\mathrm r})$ of the map $\vec v\mapsto\tilde u_{\mathrm r}\vec v\tilde u_{\mathrm r}^{\natural}$ on the vector subspace, a real orthogonal matrix of determinant one, read with no frame at all.

**What the article establishes.** Five statements, each with a recomputation.

| statement | where |
|---|---|
| the vector image of the rotor is a real orthogonal matrix of determinant one, and it equals the Rodrigues matrix of the same axis and angle | §*The Vector Image of the Rotor* |
| its three generators have the same shape, none is diagonal, and a cyclic relabelling of the axes permutes them | §*The Three Generators, and What Makes the Display Direction-Free* |
| the same array read over $\mathbb{C}$ lies in $SU(3)$, and $\operatorname{diag}(R,1)$ lies in $SU(4)$ with the fourth entry forced to $1$ | §*The Complexification*, §*The Padding to SU(4)* |
| the padded matrix is the bottom-right block of the axis-free matrix of the two-sided operator $L_{\mathrm{axf}}(\tilde u_{\mathrm r})R_{\mathrm{axf}}(\tilde u_{\mathrm r}^{\natural})$, whose top-left block is $1$ | §*The Matrix the Corpus Already Prints* |
| the vector writing is two-to-one in $\tilde u_{\mathrm r}$, and the surviving kernel is the central sign $\pm e_t$, which the branch cut of the polar decomposition also produces | §*The Sign, and Where It Goes* |

**What the article does not claim.** It does not claim that the defining representation replaces $SU(2)$. It does not carry the double cover, and it cannot: a $3\times3$ real matrix has no half-angle and no sign under $2\pi$. It does not claim that the biquaternion should be abandoned for a matrix algebra: the division algebra, the quaternionic norm and the orientation are in the algebra and not in the matrix. It claims a division of labour: the vector writing for the vector sector, the spinor writing for the spinor sector.

**The conventions.** The algebra, the basis $e_t,\vec e_x,\vec e_y,\vec e_z$ and the four conjugations are those of *Algebra and Element Conventions* and *Introduction to the Algebra of Biquaternions*. The four-factor word is that of *The Complete Polar Decomposition of a Regular Biquaternion*, whose symbols this article keeps: $\Rho$, $r$, $\varkappa_{\mathrm{phs}}$, $\tilde U_{\mathrm b}$, $\tilde u_{\mathrm r}$. The two matrix frames are those of *$M_4(\mathbb{C})$ Axis-Free Representation* and *$M_4(\mathbb{C})$ Pauli Representation*, and the rule on the two legacy arrays is that of *Matrix Representations Conventions*, §*The Rule on Pauli and Gamma Matrices*. No legacy array is written in this article.

## The Object: the Word and Its Rotor

**The word.** On the invertible set, the element is written uniquely as four factors,

$$
\tilde Q=r\,\varkappa_{\mathrm{phs}}\,\tilde U_{\mathrm b}\,\tilde u_{\mathrm r},
$$

with $r>0$ the scale, $\varkappa_{\mathrm{phs}}$ the central phase of modulus one, $\tilde U_{\mathrm b}$ the boost, Hermitian positive definite of norm one, and $\tilde u_{\mathrm r}$ the rotor.

**The rotor.** It is

$$
\tilde u_{\mathrm r}=\tilde U_{\mathrm b}^{-1}\tilde U,\qquad \tilde U=\tilde Q/\Rho,
$$

and it has three properties at once: it is $*$-unitary, $\tilde u_{\mathrm r}\tilde u_{\mathrm r}^{*}=e_t$; it has quaternionic norm one, $\langle\tilde u_{\mathrm r}\rangle_{\natural}=1$; and its four coefficients are real. The third property follows from the first two, because the determinant of the $2\times2$ image is the quaternionic norm, so the two conditions say that the image is unitary of unit determinant: the versor group, and therefore a real quaternion of norm one.

**Its closed form.** With $s=\operatorname{Sc}(\tilde U\tilde U^{*})$,

$$
\tilde u_{\mathrm r}=\frac{(2s+1)e_t-\tilde U\tilde U^{*}}{\sqrt{2(1+s)}}\;\tilde U .
$$

The scalar $s$ is real and at least one, so the denominator is real and positive.

**What the rotor is, as a set.** The rotors are the unit sphere

$$
SU(2)=\{\tilde u\in\mathbb{H}_{\mathbb{B}}:\langle\tilde u\rangle_{\natural}=1\}=S^{3},
$$

of real dimension three. The scale and the phase are central; the boost and the rotor are not, and their order is part of the definition.

**The four dimensions.** They add to eight, $8=1+1+3+3$, the real dimension of the algebra. The word is a coordinate system on the group of invertibles, and the rotor is three of the eight coordinates.

**Why the rotor is the only factor that acts by conjugation.** The phase is central, so it multiplies every element of the algebra by one scalar; the boost is positive and its one-parameter subgroups are non-compact; the rotor is the only factor that moves the vector part relative to the scalar line, because it is the only factor that acts by conjugation. The polar article puts it this way: the circle inside the rotor is a one-parameter subgroup of $SU(2)$, it acts by conjugation, it fixes the scalar line and it acts on the vector part.

**The one fact this article takes from that sentence.** The action of the rotor on the vector subspace is already the object that the defining representation writes. Everything else in the article is the matrix form of that action.

**The notation of the paper.** The source paper writes $u_r$ and calls it the rotation factor. This article writes $\tilde u_{\mathrm r}$, as the corpus does, and keeps the word *rotor* where the group is meant and *rotation factor* where the word of the decomposition is meant. The two names are one object.

## The Vector Image of the Rotor

### The Map

**Definition.** Let $\tilde Q\in\mathbb{B}$ and let $\vec v\in\mathbb{B}_{V}$ be a vector. Put

$$
\digamma_{\mathrm{rotn},\tilde Q}(\vec v)=\tilde Q\,\vec v\,\tilde Q^{\natural}.
$$

This is a $\mathbb{C}$-linear map on the three-dimensional complex space $\mathbb{B}_{V}$, because $\natural$ is $\mathbb{C}$-linear and the coefficients are central.

**The scalar part vanishes.** For every $\tilde Q$ and every $\vec v\in\mathbb{B}_{V}$,

$$
\operatorname{Sc}\bigl(\tilde Q\vec v\tilde Q^{\natural}\bigr)=\operatorname{Sc}\bigl(\tilde Q^{\natural}\tilde Q\vec v\bigr)=\operatorname{Sc}\bigl(\langle\tilde Q\rangle_{\natural}\vec v\bigr)=\langle\tilde Q\rangle_{\natural}\operatorname{Sc}(\vec v)=0,
$$

the first equality by the cyclic invariance of the scalar part, the second by $\tilde Q^{\natural}\tilde Q=\langle\tilde Q\rangle_{\natural}e_t$, the third by $\vec v$ being pure. So the image of $\mathbb{B}_{V}$ lies in $\mathbb{B}_{V}$, and $\digamma_{\mathrm{rotn},\tilde Q}$ is a map of $\mathbb{B}_{V}$ into itself.

**Definition of the matrix.** Write $T(\tilde Q)$ for the matrix of $\digamma_{\mathrm{rotn},\tilde Q}$ in the basis $(\vec e_x,\vec e_y,\vec e_z)$ of $\mathbb{B}_{V}$,

$$
\digamma_{\mathrm{rotn},\tilde Q}(\vec v)=T(\tilde Q)\,\vec v,\qquad
T(\tilde Q)\in M_3(\mathbb{C}).
$$

The matrix is complex, and it is the $3\times3$ array this article is about.

**Multiplicativity.** For every pair,

$$
T(\tilde Q_1\tilde Q_2)=T(\tilde Q_1)T(\tilde Q_2).
$$

*Proof.* $(\tilde Q_1\tilde Q_2)\vec v(\tilde Q_1\tilde Q_2)^{\natural}=\tilde Q_1\tilde Q_2\vec v\tilde Q_2^{\natural}\tilde Q_1^{\natural}$, because $\natural$ reverses the order, and the right side is $\digamma_{\mathrm{rotn},\tilde Q_1}\bigl(\digamma_{\mathrm{rotn},\tilde Q_2}(\vec v)\bigr)$. Verified on one hundred random pairs with residual $5.1\times10^{-14}$.

**Homogeneity, and the reason the map is not an algebra representation.** For a central scalar $\lambda$,

$$
T(\lambda\tilde Q)=\lambda^{2}T(\tilde Q),
$$

because $\lambda^{\natural}=\lambda$ and $\lambda$ passes through $\vec v$. So the map is quadratic in the element. It is a homomorphism of the multiplicative monoid and not a linear representation of the algebra: it respects products, it does not respect sums. This is the algebraic reason the vector picture sees the element only through its square, and §*The Sign, and Where It Goes* reads the consequence.

### The Rotor Case

**Proposition (the rotor gives a real orthogonal matrix).** Let $\tilde u$ be a rotor. Then $T(\tilde u)$ is a real $3\times3$ matrix and

$$
T(\tilde u)^{\mathsf T}T(\tilde u)=\mathrm I_3,\qquad \det T(\tilde u)=1 .
$$

*Proof.* The rotor is a real quaternion, so $\tilde u^{\natural}=\tilde u^{-1}$ and the map is $\vec v\mapsto\tilde u\vec v\tilde u^{-1}$. The coefficients of the result are real, because the product of three real quaternions is a real quaternion and the vector part of a product of real quaternions has real coefficients. For the orthogonality, use the real symmetric form on $\mathbb{B}_{V}$,

$$
b(\vec v_1,\vec v_2)=-\operatorname{Sc}(\vec v_1\vec v_2)=\vec v_1\cdot\vec v_2 ,
$$

which is positive definite on real vectors. Then

$$
b\bigl(\digamma_{\mathrm{rotn}}(\vec v_1),\digamma_{\mathrm{rotn}}(\vec v_2)\bigr)=-\operatorname{Sc}\bigl(\tilde u\vec v_1\vec v_2\tilde u^{-1}\bigr)=-\operatorname{Sc}\bigl(\vec v_1\vec v_2\bigr)=b(\vec v_1,\vec v_2),
$$

by the cyclic invariance of the scalar part. A real matrix that preserves $\vec v_1\cdot\vec v_2$ is orthogonal. The determinant is multiplicative and equals $1$ at $\tilde u=e_t$; the versor sphere is connected, so the determinant is constant on it and equals $1$ everywhere.

**The Rodrigues form.** Write the rotor by its axis and angle,

$$
\tilde u=\cos\frac{\theta}{2}\,e_t+\sin\frac{\theta}{2}\,\vec n,\qquad \vec n\in\mathbb{R}^{3},\quad \lvert\vec n\rvert=1 .
$$

Then

$$
T(\tilde u)=\mathrm I_3+\sin\theta\,K_{\vec n}+(1-\cos\theta)\,K_{\vec n}^{2},
\qquad K_{\vec n}=n_xK_x+n_yK_y+n_zK_z,
$$

with the three matrices of the next section. This is the Rodrigues formula, and it is the statement that the vector image of the rotor is the rotation of axis $\vec n$ and angle $\theta$.

**The check.** Over one hundred random rotors the largest entry of $T(\tilde u)$ minus the Rodrigues matrix is $4.4\times10^{-16}$.

**The Rodrigues matrix written out.** With $c_\theta=\cos\theta$, $s_\theta=\sin\theta$,

$$
T(\tilde u)=
\begin{pmatrix}
c_\theta+n_x^{2}(1-c_\theta)&n_xn_y(1-c_\theta)-n_zs_\theta&n_xn_z(1-c_\theta)+n_ys_\theta\\
n_yn_x(1-c_\theta)+n_zs_\theta&c_\theta+n_y^{2}(1-c_\theta)&n_yn_z(1-c_\theta)-n_xs_\theta\\
n_zn_x(1-c_\theta)-n_ys_\theta&n_zn_y(1-c_\theta)+n_xs_\theta&c_\theta+n_z^{2}(1-c_\theta)
\end{pmatrix}.
$$

The diagonal carries the squares of the components of the axis; the off-diagonal carries the products and the single terms in $s_\theta$. The symmetric part of the array depends on $\vec n$ only through $\vec n\vec n^{\mathsf T}$, which is the projector on the axis, and the antisymmetric part is $\sin\theta$ times the generator of the axis.

**The same formula as a map.** On a vector $\vec v$,

$$
R\vec v=\cos\theta\,\vec v+\sin\theta\,(\vec n\times\vec v)+(1-\cos\theta)(\vec n\cdot\vec v)\,\vec n,
$$

which is Rodrigues' formula in its usual form. The first term keeps the vector, the second turns it by a quarter turn about the axis, and the third restores its component along the axis.

**The three coordinate cases, written out.**

$$
T\Bigl(\cos\frac{\theta}{2}+\sin\frac{\theta}{2}\vec e_x\Bigr)=
\begin{pmatrix}
1&0&0\\
0&\cos\theta&-\sin\theta\\
0&\sin\theta&\cos\theta
\end{pmatrix},
$$

$$
T\Bigl(\cos\frac{\theta}{2}+\sin\frac{\theta}{2}\vec e_y\Bigr)=
\begin{pmatrix}
\cos\theta&0&\sin\theta\\
0&1&0\\
-\sin\theta&0&\cos\theta
\end{pmatrix},
$$

$$
T\Bigl(\cos\frac{\theta}{2}+\sin\frac{\theta}{2}\vec e_z\Bigr)=
\begin{pmatrix}
\cos\theta&-\sin\theta&0\\
\sin\theta&\cos\theta&0\\
0&0&1
\end{pmatrix}.
$$

Each is the elementary rotation about one coordinate axis, and each leaves one coordinate untouched. The three are the same matrix with the letters permuted: the first fixes the $x$ coordinate, the second the $y$, the third the $z$.

**The adjoint reading.** The same array acts on the Lie algebra. For every rotor and every $j$,

$$
R(\tilde u)\,K_j\,R(\tilde u)^{\mathsf T}=\sum_{i=1}^{3}R_{ij}(\tilde u)\,K_i,
$$

checked on one hundred random rotors with residual $4.4\times10^{-16}$. The defining representation and the adjoint representation coincide for $\mathrm{SO}(3)$, because the group is its own adjoint group: the conjugation that sends $\vec v$ to $R\vec v$ is the same formula as the conjugation that sends $K_j$ to $RK_jR^{\mathsf T}$. The two carriers differ and the array is one.

**The trace and the spectrum.** For a rotation of angle $\theta$,

$$
\operatorname{tr}T(\tilde u)=1+2\cos\theta,\qquad
\operatorname{spec}T(\tilde u)=\{1,e^{i\theta},e^{-i\theta}\}.
$$

The trace is checked on fifty random rotors against $1+2\cos\theta$ with residual $4.4\times10^{-16}$, and the spectrum at $\theta=0.5$ is $\{1,0.8776\pm0.4794i\}$, at $\theta=\pi/2$ it is $\{1,\pm i\}$, and at $\theta=2$ it is $\{1,-0.4161\pm0.9093i\}$.

**The eigenvalues are the character of the three-dimensional representation.** The trace $1+2\cos\theta$ is the character of the adjoint representation of $SU(2)$, the spin-one representation. The spinor trace is $2\cos(\theta/2)$, and the two are tied by

$$
\operatorname{tr}T(\tilde u)+1=\bigl\lvert\operatorname{tr}\mathsf M_2(\tilde u)\bigr\rvert^{2},
$$

checked on fifty random rotors with residual $4.4\times10^{-16}$, and by the symmetric-square identity

$$
\operatorname{tr}T(\tilde u)=\tfrac12\Bigl(\bigl(\operatorname{tr}\mathsf M_2(\tilde u)\bigr)^{2}+\operatorname{tr}\mathsf M_2(\tilde u^{2})\Bigr).
$$

The left side is the character of the symmetric square of the spinor; the right side is the standard formula for that character. The vector picture is therefore the spin-one representation and not a new object.

**The half-angle, visible in one line.** The spinor trace is $2\cos(\theta/2)$ and the vector trace is $1+2\cos\theta$. The half-angle of the spinor disappears in the vector picture, and with it the sign under $2\pi$: at $\theta=2\pi$ the spinor trace is $-2$ and the vector trace is $3$, the trace of the identity.

## The Three Generators, and What Makes the Display Direction-Free

### The Matrices

**The generators.** Put

$$
K_x=\begin{pmatrix}0&0&0\\0&0&-1\\0&1&0\end{pmatrix},\qquad
K_y=\begin{pmatrix}0&0&1\\0&0&0\\-1&0&0\end{pmatrix},\qquad
K_z=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&0\end{pmatrix}.
$$

Each is the matrix of the map $\vec v\mapsto\vec e_k\times\vec v$ in the basis $(\vec e_x,\vec e_y,\vec e_z)$, with the quaternion product $\vec e_x\vec e_y=\vec e_z$.

**The bracket.** They satisfy

$$
[K_x,K_y]=K_z,\qquad [K_y,K_z]=K_x,\qquad [K_z,K_x]=K_y,
$$

that is $[K_i,K_j]=\varepsilon_{ijk}K_k$, the relations of $\mathfrak{so}(3,\mathbb{R})$. All three residual entries are $0$ exactly.

**The exponentiation.**

$$
\exp(\theta K_{\vec n})=T\Bigl(\cos\frac{\theta}{2}\,e_t+\sin\frac{\theta}{2}\,\vec n\Bigr),
$$

checked on twenty-five values of $\theta$ with residual $8.9\times10^{-16}$.

**The doubling of the derivative.** The exponential of $SU(2)$ is $\exp(\vec v)=\cos\lvert\vec v\rvert+\frac{\vec v}{\lvert\vec v\rvert}\sin\lvert\vec v\rvert$, and the two exponentials are related by

$$
\exp\bigl(\theta K_{\vec n}\bigr)=T\Bigl(\exp\bigl(\tfrac{\theta}{2}\vec n\bigr)\Bigr).
$$

So the derivative of the covering map at the identity doubles: the tangent vector $\tfrac12\vec e_k$ of $SU(2)$ goes to the generator $K_k$. That factor $\tfrac12$ is the double cover, written as a scale in the Lie algebra and nowhere else. On the coordinates, $T(\exp(t\vec e_x/2))$ is the rotation of angle $t$ for $t=0.3$ and $t=1.2$, both checked to six decimals.

### Why No Direction Is Privileged

**The shape of the three.** Each of the three matrices has exactly two nonzero entries, $+1$ and $-1$, placed symmetrically about the diagonal in the plane of the two coordinates it moves, and a zero row and a zero column in the coordinate it fixes. Each has zero diagonal. Each is antisymmetric. The three are the same array with the letters permuted, and no one of them occupies a distinguished place in the page.

**The cyclic symmetry.** Conjugation by the cyclic permutation matrix

$$
P=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},
\qquad P^{-1}K_xP=K_z,\quad P^{-1}K_zP=K_y,\quad P^{-1}K_yP=K_x,
$$

permutes the three generators with no sign. The permutation is the relabelling $x\mapsto y\mapsto z\mapsto x$ of the three axes. Verified exactly.

**The transposition reverses the orientation.** Conjugation by the transposition

$$
S=\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix},
\qquad S^{-1}K_zS=-K_z,
$$

changes the sign of one generator, and only one. Verified exactly. The sign is not a defect of the display: it is the orientation of the quaternion product, which distinguishes a cyclic permutation from an anticyclic one. A display that made the three generators agree under transposition would have lost the orientation of $\mathbb{B}$.

**The comparison with the idempotent frame.** The corpus's canonical frame is the idempotent frame of the root $\vec Z=i\vec e_z$: the idempotents $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ and the mixed units $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y),\quad \vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y)$. That frame is generated by one direction, the $z$ direction, and the article that builds it says so: the root is one of the three coordinate directions, and the choice of $z$ is a genuine choice of direction.

**What the frame does to the display.** In the idempotent frame the rotor's $2\times2$ block is $\mathsf M_2(\tilde u_{\mathrm r})=c\,\mathrm I_2-s\,(n_x\mathsf M_2(\vec e_x)+n_y\mathsf M_2(\vec e_y)+n_z\mathsf M_2(\vec e_z))$, and the three summands are not of one shape: the $z$ summand is diagonal and the other two are not. A rotation about the privileged axis is a diagonal matrix,

$$
\mathsf M_2\Bigl(\cos\frac{\theta}{2}+\sin\frac{\theta}{2}\vec e_z\Bigr)=
\begin{pmatrix}
e^{-i\theta/2}&0\\
0&e^{i\theta/2}
\end{pmatrix},
$$

and a rotation about any other axis is not. That is the precise sense in which the spinor display in this frame writes one direction into the page: one of the three elementary rotations is diagonal and the other two are not.

**What the vector display does instead.** In $T$ the three elementary rotations are the three matrices of §*The Matrices*, all of one shape, and the rotation about $\vec e_z$ is no more diagonal than the other two. The display has no diagonal member, so the diagnosis that applies to the corner display does not apply to it.

**The cost of the change of frame, stated honestly.** The vector display is not a display of the same object in another frame. It is a different representation: the spinor carries the rotor itself, and the vector carries the rotation the rotor performs. The frame contrast is a contrast of frames on the spinor side; the vector side is a different carrier.

## The Complexification

### The Same Array over the Larger Field

**The map.** Let $R$ be a real $3\times3$ matrix. Complexify by keeping the entries and enlarging the scalars:

$$
\rho_{\mathbb{C}}:\mathrm{SO}(3,\mathbb{R})\longrightarrow GL_3(\mathbb{C}),\qquad R\longmapsto R .
$$

No new matrix is introduced. The array is the same, and the field of scalars is larger.

**Proposition.** $\rho_{\mathbb{C}}\bigl(\mathrm{SO}(3,\mathbb{R})\bigr)\subset\mathrm{SU}(3)$.

*Proof.* Let $R\in\mathrm{SO}(3,\mathbb{R})$. The conjugate transpose of a real matrix is its transpose, $R^{\dagger}=\bar R^{\mathsf T}=R^{\mathsf T}$, so unitarity and real orthogonality are the same equation:

$$
R^{\mathsf T}R=\mathrm I_3\quad\Longrightarrow\quad R^{\dagger}R=\mathrm I_3 .
$$

The determinant is the same polynomial in the entries whether it is evaluated over $\mathbb{R}$ or over $\mathbb{C}$, so

$$
\det R=1\quad\Longrightarrow\quad \det_{\mathbb{C}}R=1 .
$$

Hence $R$ is complex unitary and of complex determinant one.

**Injectivity and the homomorphism property.** The map is the identity on entries, so it is injective; matrix multiplication is the same operation over the two fields, so it is a homomorphism. It is therefore an injective homomorphism of real Lie groups, $\mathrm{SO}(3,\mathbb{R})\hookrightarrow\mathrm{SU}(3)$, of real dimension three.

**The corpus statement of the same fact.** The special unitary group of the complex article meets the complex orthogonal group in the real one,

$$
\mathrm{SU}(3)\cap\mathrm{SO}(3,\mathbb{C})=\mathrm{SO}(3,\mathbb{R}),
$$

and $\mathrm{SO}(3)$ is the real locus of $\mathrm{SU}(3)$, acting irreducibly on $\mathbb{R}^{3}$. The same article records the centraliser: the centraliser of that real locus in $\mathrm{SU}(3)$ is the scalar centre $\mathbb{Z}/3$, because a unitary matrix that normalises an irreducible real representation commutes with it by Schur's lemma.

**The consequence for the display.** There are three scalars in $SU(3)$ that commute with every real rotation, the matrices $\omega\mathrm I_3$ with $\omega^{3}=1$. They are in the centre and they carry no direction. The embedding is therefore determined up to a cube root of unity in the scalar slot, and no further freedom.

### What the Complexification Costs and Buys

**It buys nothing for the rotor itself.** A real rotation is already a complex rotation, so the complexification only names the ambient group in which the rotor's matrix is to be compared with other matrices.

**It buys the comparison with the biquaternion.** The biquaternion is a complex algebra, and its matrices are complex. The complexified defining representation is in the same field, so a sum and a product with the other matrices of the corpus are legal.

**It costs the real form.** Inside $SU(3)$ the real rotations are a three-dimensional real subgroup of an eight-dimensional real group. The quotient has five real dimensions, and none of them carries a rotation. A statement about the rotor must therefore name the real form, or it names nothing.

**The table.**

| object | real dimension | field | determinant | unitary |
|---|---|---|---|---|
| $\mathrm{SO}(3,\mathbb{R})$ | $3$ | $\mathbb{R}$ | $1$ | yes, orthogonality is unitarity |
| $\rho_{\mathbb{C}}(\mathrm{SO}(3,\mathbb{R}))$ | $3$ | $\mathbb{C}$ | $1$ | yes |
| $\mathrm{SU}(3)$ | $8$ | $\mathbb{C}$ | $1$ | yes |
| $\mathrm{SO}(3,\mathbb{C})$ | $6$ | $\mathbb{C}$ | $1$ | no |

**The last row is the warning.** The complex orthogonal group is not compact, and its elements do not preserve the Hermitian form. The complexified defining representation lands in the unitary group and not in the complex orthogonal group, and the difference is the Hermitian form, which a real orthogonal matrix preserves by accident of being real.

## The Padding to SU(4)

### The Embedding

**The padding.** Extend by a trivial summand,

$$
\iota:\mathrm{SU}(3)\hookrightarrow\mathrm{SU}(4),\qquad U\longmapsto\begin{pmatrix}U&0\\0&1\end{pmatrix}.
$$

Composing with the complexified defining representation,

$$
\iota\circ\rho_{\mathbb{C}}:\mathrm{SO}(3,\mathbb{R})\hookrightarrow\mathrm{SU}(4),\qquad
R\longmapsto\begin{pmatrix}R&0\\0&1\end{pmatrix}.
$$

**The three checks.** Injective, because the top-left block recovers $R$. A homomorphism, because block-diagonal multiplication multiplies the blocks. Unitary and of determinant one, because

$$
\begin{pmatrix}R&0\\0&1\end{pmatrix}^{\dagger}\begin{pmatrix}R&0\\0&1\end{pmatrix}
=\begin{pmatrix}R^{\dagger}R&0\\0&1\end{pmatrix}=\mathrm I_4,
\qquad
\det\begin{pmatrix}R&0\\0&1\end{pmatrix}=\det R\cdot1=1 .
$$

**So the group sits in $SU(4)$ and not merely in $PU(4)$.** There is no double cover and no quotient at this step: the map is one-to-one, the image is a three-dimensional real Lie subgroup of $SU(4)$ isomorphic to $\mathrm{SO}(3,\mathbb{R})$, and the whole of $\mathrm{SO}(3)$ is present.

**The forced spectator.** Suppose the fourth entry is a phase $\lambda$ instead of $1$. Unitarity gives $\lvert\lambda\rvert=1$, and the determinant gives $\det R\cdot\lambda=\lambda=1$. So $\lambda=1$: the padding entry is forced. Nothing else fills the slot in a unitary determinant-one way.

**The spectrum of the padded matrix.** For a rotation of angle $\theta$,

$$
\operatorname{spec}\begin{pmatrix}R&0\\0&1\end{pmatrix}=\{1,1,e^{i\theta},e^{-i\theta}\},\qquad
\operatorname{tr}\begin{pmatrix}R&0\\0&1\end{pmatrix}=2+2\cos\theta=4\cos^{2}\frac{\theta}{2}.
$$

The trace is the squared modulus of the spinor trace. The padding adds one eigenvalue $1$, and one only.

### The Spectator Is Not a Direction

**What the fourth coordinate is.** The padded matrix acts on $\mathbb{C}^{4}=\mathbb{C}^{3}\oplus\mathbb{C}$, and on the last summand it acts as the identity. The representation is $3\oplus1$: the vector and a scalar.

**Why it is not a spatial direction.** A spatial direction is a direction in the carrier of the defining representation, that is in the $\mathbb{C}^{3}$ block. The fourth coordinate is outside that block. The group acts on it by the identity, so no sense attaches to the phrase *the fourth axis is rotated*: there is nothing there to rotate.

**Why it is harmless.** Every statement about the rotation is a statement about the $3$ block, where the representation is faithful. The $1$ block carries no parameter and no invariant. Two paddings that differ only in the phase of the spectator differ by a scalar that the determinant kills, and no experiment and no computation can distinguish them.

**Why it is necessary on this route.** The biquaternion is four-dimensional, so a matrix of the algebra's own size is $4\times4$; the exterior algebra of the vector subspace is four-dimensional; and the two-sided display of the algebra is $4\times4$. The padding is the price of matching a four-slot object with a three-dimensional representation.

**If $SU(4)$ is not wanted, stop at $SU(3)$.** The chain $\mathrm{SO}(3)\hookrightarrow\mathrm{SU}(3)$ needs no spectator. The spectator is an artifact of the four-slot destination and of nothing else.

### The Slot Is a Frame Choice

**The two paddings.** The matrices

$$
A=\begin{pmatrix}R&0\\0&1\end{pmatrix}
\qquad\text{and}\qquad
B=\begin{pmatrix}1&0\\0&R\end{pmatrix}
$$

are both in $SU(4)$ for every $R\in\mathrm{SO}(3)$. They are not equal, and they are conjugate.

**The conjugation.** Let $P$ be the cyclic permutation of the four slots,

$$
P=\begin{pmatrix}0&0&0&1\\1&0&0&0\\0&1&0&0\\0&0&1&0\end{pmatrix},
\qquad \det P=-1 .
$$

Then $P^{-1}AP$ is a matrix with a trivial block in a slot other than the last and the rotated block in the remaining three, and the three coordinates inside the block are relabelled by the same permutation. Verified on a generic rotation of angle $0.83$ about the axis $(0.3,1,-0.7)$: the conjugated matrix has determinant $1$, one coordinate untouched, and the other three carrying the same rotation in the relabelled order.

**The parity of the permutation.** A four-cycle has determinant $-1$, so $P$ is not in $SU(4)$. The matrix $\lambda P$ is unitary for every $\lvert\lambda\rvert=1$ and has determinant $\lambda^{4}\det P=-\lambda^{4}$; the choice $\lambda=e^{i\pi/4}$ gives determinant $1$ and puts the conjugation inside $SU(4)$.

**So the slot of the spectator is a frame choice.** No slot is preferred by the group, and the parity of the permutation that moves it is absorbed by an eighth root of unity. What the group does prefer is the number of trivial summands, which is one.

## The Matrix the Corpus Already Prints

### The Two-Sided Operator of the Rotor

**The object.** The corpus's axis-free frame writes, for every element, the two families $L_{\mathrm{axf}}(\tilde Q)$ and $R_{\mathrm{axf}}(\tilde Q_2)$, whose product is the matrix of the two-sided operator

$$
X\longmapsto\tilde Q\,X\,\tilde Q_2 .
$$

For the rotor the two-sided operator with $\tilde Q_2=\tilde u_{\mathrm r}^{\natural}$ is exactly the map $\digamma_{\mathrm{rotn}}$ of §*The Vector Image of the Rotor*, extended to the whole algebra, and its matrix is

$$
L_{\mathrm{axf}}(\tilde u_{\mathrm r})\,R_{\mathrm{axf}}(\tilde u_{\mathrm r}^{\natural}).
$$

**Theorem (the block form).** For every $\tilde Q\in\mathbb{B}$,

$$
L_{\mathrm{axf}}(\tilde Q)\,R_{\mathrm{axf}}(\tilde Q^{\natural})=
\begin{pmatrix}
\langle\tilde Q\rangle_{\natural}&0\\
0&T(\tilde Q)
\end{pmatrix},
$$

with $T$ the $3\times3$ matrix of §*The Vector Image of the Rotor*, written in the coordinates $(\vec e_x,\vec e_y,\vec e_z)$.

*Proof.* The composite sends $e_t$ to $\tilde Qe_t\tilde Q^{\natural}=\langle\tilde Q\rangle_{\natural}e_t$, a scalar, so the first column is $(\langle\tilde Q\rangle_{\natural},0,0,0)^{\mathsf T}$. It sends a vector $\vec v$ to an element whose scalar part vanishes, by the computation of §*The Vector Image of the Rotor*, so the first row of the last three columns is zero. The remaining block is the matrix of the restriction to $\mathbb{B}_{V}$, which is the definition of $T(\tilde Q)$.

**The recomputation.** On sixty random complex elements the largest off-diagonal entry of the block form is $9.0\times10^{-16}$, the scalar slot minus $\langle\tilde Q\rangle_{\natural}$ is $2.0\times10^{-15}$, and the determinant of the $3\times3$ block minus $\langle\tilde Q\rangle_{\natural}^{3}$ is $8.4\times10^{-12}$.

**The consequence for the rotor.** For a rotor $\langle\tilde u_{\mathrm r}\rangle_{\natural}=1$, so

$$
L_{\mathrm{axf}}(\tilde u_{\mathrm r})\,R_{\mathrm{axf}}(\tilde u_{\mathrm r}^{\natural})=
\begin{pmatrix}1&0\\0&R(\tilde u_{\mathrm r})\end{pmatrix},
$$

which is the padded matrix of §*The Padding to SU(4)* with the spectator in the first slot rather than the last. Checked on one hundred random rotors with residual $4.4\times10^{-16}$.

**This is the point of the whole article.** The corpus already prints the complexified defining representation of the rotor. It prints it as the bottom-right block of the axis-free matrix of a two-sided operator, and it prints the spectator as the top-left block, which for the rotor is the scalar $1$ because the conjugation fixes the scalar line.

### Two Consequences of the Block Form

**The two factors are separately orthogonal.** For a rotor, $L_{\mathrm{axf}}(\tilde u_{\mathrm r})$ and $R_{\mathrm{axf}}(\tilde u_{\mathrm r}^{\natural})$ are both in $SO(4)$. The reason is the transpose identity of the axis-free frame,

$$
L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}=L_{\mathrm{axf}}(\tilde Q^{\natural}),
$$

which gives $L(\tilde u)^{\mathsf T}L(\tilde u)=L(\tilde u^{\natural}\tilde u)=L(e_t)=\mathrm I_4$, and $\det L(\tilde u)=\langle\tilde u\rangle_{\natural}^{2}=1$. The same computation on the other side gives $R(\tilde u^{\natural})\in SO(4)$.

**So the rotor appears in four displays.** As a versor in the algebra; as two rotations of $\mathbb{R}^{4}$, one on each side; and as one rotation of $\mathbb{R}^{3}$ in their product. Only the last three are matrices, of sizes $4$, $4$ and $3$.

| display | object | size | entries | determinant |
|---|---|---|---|---|
| the rotor | $\tilde u_{\mathrm r}$ | algebra | real coefficients | norm $1$ |
| the left matrix | $L_{\mathrm{axf}}(\tilde u_{\mathrm r})$ | $4\times4$ real | coefficients with the signs of the table | $1$ |
| the right matrix | $R_{\mathrm{axf}}(\tilde u_{\mathrm r}^{\natural})$ | $4\times4$ real | the same signs on the other side | $1$ |
| the two-sided product | $\operatorname{diag}(1,R)$ | $4\times4$ real | $1$ and the rotation | $1$ |
| the vector block | $R(\tilde u_{\mathrm r})$ | $3\times3$ real | the Rodrigues entries | $1$ |

### One Worked Case, Exactly

**A quarter turn about $\vec e_z$.** Take $\theta=\pi/2$, so $c=s=\tfrac{\sqrt2}{2}$ and $\tilde u_{\mathrm r}=c\,e_t+s\,\vec e_z$. The axis-free left matrix is

$$
L_{\mathrm{axf}}(\tilde u_{\mathrm r})=
\begin{pmatrix}
c&0&0&-s\\
0&c&-s&0\\
0&s&c&0\\
s&0&0&c
\end{pmatrix},
$$

and, since $\tilde u_{\mathrm r}^{\natural}=c\,e_t-s\,\vec e_z$, the axis-free right matrix of the conjugate is

$$
R_{\mathrm{axf}}(\tilde u_{\mathrm r}^{\natural})=
\begin{pmatrix}
c&0&0&s\\
0&c&-s&0\\
0&s&c&0\\
-s&0&0&c
\end{pmatrix}.
$$

**The product is exact and integral.**

$$
L_{\mathrm{axf}}(\tilde u_{\mathrm r})\,R_{\mathrm{axf}}(\tilde u_{\mathrm r}^{\natural})=
\begin{pmatrix}
1&0&0&0\\
0&0&-1&0\\
0&1&0&0\\
0&0&0&1
\end{pmatrix}
=
\begin{pmatrix}
1&0\\
0&R
\end{pmatrix},
\qquad
R=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix}.
$$

Every entry is an integer. The half-angle square roots of the two factors cancel in the product, and what remains is the exact quarter turn.

**The padded form of the paper.** In the paper's slot order the same rotation is

$$
\begin{pmatrix}
0&-1&0&0\\
1&0&0&0\\
0&0&1&0\\
0&0&0&1
\end{pmatrix}\in\mathrm{SU}(4).
$$

The two arrays are the same element with the spectator at opposite ends.

**The spinor display of the same rotor.** In the idempotent frame the $2\times2$ block is diagonal,

$$
\mathsf M_2(\tilde u_{\mathrm r})=
\begin{pmatrix}
e^{-i\pi/4}&0\\
0&e^{i\pi/4}
\end{pmatrix},
$$

with trace $\sqrt2=2\cos(\pi/4)$ and determinant one. The trace identity of §*The Rotor Case* reads, at this angle,

$$
\operatorname{tr}R+1=1+1=2=\bigl\lvert\operatorname{tr}\mathsf M_2(\tilde u_{\mathrm r})\bigr\rvert^{2}=(\sqrt2)^{2}.
$$


**The same rotor at twice the angle.** At $\theta=2\pi$ the rotor is $-e_t$, the spinor block is $-\mathrm I_2$ of trace $-2$, and the vector block is

$$
T(-e_t)=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix},
$$

of trace $3$. The half-angle and the sign are gone, and the trace identity still holds: $3+1=4=(-2)^{2}$.

### A Second Worked Case, the Letters Permuted

**A quarter turn about $\vec e_x$.** Take $\tilde u_{\mathrm r}=c\,e_t+s\,\vec e_x$ with $c=\cos(\theta/2)$ and $s=\sin(\theta/2)$. The two axis-free factors are block-diagonal in this case, with the same $2\times2$ block in both planes,

$$
L_{\mathrm{axf}}(\tilde u_{\mathrm r})=
\begin{pmatrix}
c&-s&0&0\\
s&c&0&0\\
0&0&c&-s\\
0&0&s&c
\end{pmatrix},
\qquad
R_{\mathrm{axf}}(\tilde u_{\mathrm r}^{\natural})=
\begin{pmatrix}
c&s&0&0\\
-s&c&0&0\\
0&0&c&-s\\
0&0&s&c
\end{pmatrix}.
$$

**The product.** The block in the first two slots cancels, because the two factors turn that plane in opposite senses; the block in the last two doubles the angle,

$$
L_{\mathrm{axf}}(\tilde u_{\mathrm r})\,R_{\mathrm{axf}}(\tilde u_{\mathrm r}^{\natural})=
\begin{pmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&\cos\theta&-\sin\theta\\
0&0&\sin\theta&\cos\theta
\end{pmatrix}
=\begin{pmatrix}1&0\\0&R_x(\theta)\end{pmatrix},
\qquad
R_x(\theta)=\begin{pmatrix}1&0&0\\0&\cos\theta&-\sin\theta\\0&\sin\theta&\cos\theta\end{pmatrix}.
$$

**The quarter turn, in integers.**

$$
\begin{pmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&0&-1\\
0&0&1&0
\end{pmatrix},
\qquad
R_x\Bigl(\frac{\pi}{2}\Bigr)=\begin{pmatrix}1&0&0\\0&0&-1\\0&1&0\end{pmatrix}.
$$

**The comparison with the $z$ case.** The scalar slot is the first in both products, and the difference is which coordinate of the rotation is left untouched: $z$ for the rotation about $\vec e_z$, $x$ for the rotation about $\vec e_x$. Because a rotation about $\vec e_x$ leaves the $x$ row and column of the $3\times3$ block trivial, the product happens to split into two $2\times2$ blocks; for a general axis it does not.

## The Sign, and Where It Goes

### Two-to-One

**The kernel.** For every element,

$$
T(-\tilde Q)=T(\tilde Q),
$$

because $(-\tilde Q)\vec v(-\tilde Q)^{\natural}=\tilde Q\vec v\tilde Q^{\natural}$. Verified exactly on a random complex element. So the map factors through the antipodal identification, and on the rotor sphere it is the standard two-to-one cover

$$
SU(2)\longrightarrow SO(3),\qquad \tilde u_{\mathrm r}\longmapsto R(\tilde u_{\mathrm r}),\qquad \ker=\{\pm e_t\}.
$$

**The period of the two objects.** The rotor has period $4\pi$ in the angle and the rotation has period $2\pi$:

$$
\tilde u_{\mathrm r}(\theta+2\pi)=-\tilde u_{\mathrm r}(\theta),\qquad
R(\theta+2\pi)=R(\theta).
$$

Verified on random axes with residuals $1.4\times10^{-16}$ and $3.3\times10^{-16}$.

**The quarter-turn check.** At $\theta=\pi/2$ the rotor is $c+s\vec e_z$ and at $\theta=\pi/2+2\pi$ it is its negative; the two vector images are entrywise equal. At the angle $4\pi$ the rotor returns to itself exactly, with residual $6.9\times10^{-17}$.

### The Kernel Is Central, and This Is the New Fact

**What survives.** The kernel of the vector picture is not a spinorial sign. It is the central element $-e_t$, and the square of the scalar is what the map sees:

$$
T(\lambda\tilde Q)=\lambda^{2}T(\tilde Q),\qquad T(-e_t)=\mathrm I_3 .
$$

**The comparison with the spinor side.** On the spinor side the surviving ambiguity is the sign of the element itself: $\tilde u_{\mathrm r}$ and $-\tilde u_{\mathrm r}$ are different points of $S^3$ and different matrices, and the two matrices differ by the scalar $-\mathrm I_2$. The spinor carries that scalar; the rotation does not.

**On the vector side the ambiguity is a scalar and nothing else.** So the vector picture is still two-to-one, and the two-to-one is *central*: the pair $\{\tilde u_{\mathrm r},-\tilde u_{\mathrm r}\}$ maps to one rotation, and the difference of the pair is the scalar $-1$.

**The consequence for the whole word.** The phase is central, so

$$
T(\varkappa_{\mathrm{phs}}\tilde u_{\mathrm r})=\varkappa_{\mathrm{phs}}^{2}\,R(\tilde u_{\mathrm r}),
$$

checked on a random phase and a random rotor with residual $1.5\times10^{-16}$. The vector picture of the compact part of the group of invertibles is the pair (phase squared, rotation), inside $U(3)$.

**The kernel of the compact part.** The map $U(2)\to U(3)$ so defined has kernel $\{\pm e_t\}$: an element is in the kernel when $\varkappa_{\mathrm{phs}}^{2}R=\mathrm I_3$, that is $R=\varkappa_{\mathrm{phs}}^{-2}\mathrm I_3$, and a scalar rotation is the identity rotation only for the scalar $1$, since $-1$ has determinant $-1$ in odd dimension; then $\varkappa_{\mathrm{phs}}^{2}=1$. The four solutions in $U(1)\times SU(2)$ have two images in $U(2)$, the pair $\pm e_t$. So the compact group keeps a double cover in the vector picture, and the cover is the central one.

### The Branch Cut

**The discontinuity of the word.** The modulus $\Rho$ is a square root of the norm, so when the norm crosses the negative real axis the branch of the square root jumps and $\Rho$ changes sign. Then $\varkappa_{\mathrm{phs}}$ and $\tilde u_{\mathrm r}$ both change sign, while their product does not. The four-factor word is discontinuous there, although the Cartan pair is continuous.

**What the vector picture does with it.** The vector picture sees the product of the two signs, and the product does not change:

$$
T\bigl((-\varkappa_{\mathrm{phs}})(-\tilde u_{\mathrm r})\bigr)=T(\varkappa_{\mathrm{phs}}\tilde u_{\mathrm r}).
$$

So the vector image of the compact part is continuous across the cut, while the rotor is not. The discontinuity is a central sign, and the vector picture quotients it away.

**The statement to keep.** The sign jump of the four-factor word is not a geometric event in the vector sector. It is the double cover showing through the spinor writing, and it disappears in the vector writing.

## The Rest of the Word under the Same Map

### The Four Factors

**The scale.** Central, so $T(r\,e_t)=r^{2}\mathrm I_3$, through the substitution $\lambda\mapsto\lambda^{2}$.

**The phase.** Central of modulus one, so $T(\varkappa_{\mathrm{phs}}e_t)=\varkappa_{\mathrm{phs}}^{2}\mathrm I_3$, a scalar of modulus one.

**The boost.** Hermitian positive definite of norm one. Its image is a Hermitian positive definite $3\times3$ matrix of determinant one, and it is not orthogonal: the boost is not a rotation and has no place in $\mathrm{SO}(3)$.

**The rotor.** Real orthogonal of determinant one, as above.

**The table.**

| factor | algebra object | $T$, the $3\times3$ image | lies in | determinant |
|---|---|---|---|---|
| scale $r$ | $re_t$ | $r^{2}\mathrm I_3$ | positive scalars | $r^{6}$ |
| phase $\varkappa_{\mathrm{phs}}$ | $\varkappa_{\mathrm{phs}}e_t$ | $\varkappa_{\mathrm{phs}}^{2}\mathrm I_3$ | scalar circle | $\varkappa_{\mathrm{phs}}^{6}$ |
| boost $\tilde U_{\mathrm b}$ | Hermitian positive, norm $1$ | Hermitian positive, norm $1$ | $H^{3}\subset SL_3(\mathbb{C})$ | $1$ |
| rotor $\tilde u_{\mathrm r}$ | unit real quaternion | real orthogonal | $SO(3)\subset SU(3)$ | $1$ |

### The Split Is the Polar Decomposition of the Image

**Theorem.** Let $\tilde U$ be of norm one and let $\tilde U=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ be its boost–rotor split. Then

$$
T(\tilde U)=T(\tilde U_{\mathrm b})\,T(\tilde u_{\mathrm r}),
$$

with $T(\tilde U_{\mathrm b})$ Hermitian positive definite of determinant one and $T(\tilde u_{\mathrm r})$ orthogonal of determinant one. The right side is the polar decomposition of the complex $3\times3$ matrix $T(\tilde U)$, and $T(\tilde U)\in SL_3(\mathbb{C})$.

*Proof.* The multiplicativity is the multiplicativity of $T$. The two factors are Hermitian positive and orthogonal by the two propositions above. The decomposition of an invertible matrix into a Hermitian positive factor and a unitary factor is unique, so this pair is the polar pair of $T(\tilde U)$. The determinant is one because each factor has determinant one.

**The recomputation.** On sixty random unit factors the largest entry of $T(\tilde U)-T(\tilde U_{\mathrm b})T(\tilde u_{\mathrm r})$ is $1.0\times10^{-13}$; on the same sixty, $\lvert\det T(\tilde U)-1\rvert$ is at most $8.2\times10^{-14}$; the Hermiticity of $T(\tilde U_{\mathrm b})$ is exact at $8.9\times10^{-16}$, its determinant is one at $8.0\times10^{-14}$, and its smallest eigenvalue over the sample is $0.404$, so it is positive definite; the reality of $T(\tilde u_{\mathrm r})$ is at $2.2\times10^{-15}$ and its orthogonality at $8.5\times10^{-15}$.

**The general element.** For the whole word,

$$
T(\tilde Q)=\langle\tilde Q\rangle_{\natural}\,T(\tilde U_{\mathrm b})\,T(\tilde u_{\mathrm r}),
$$

checked on the same sixty elements at $3.2\times10^{-14}$. The complex number $\langle\tilde Q\rangle_{\natural}$ is the top-left slot, and the two remaining factors are the polar pair of the bottom-right block divided by it.

**So the vector picture of the polar decomposition is the polar decomposition of a matrix.** The four factors of the word become: a scalar on the scalar line, a scalar multiple of the identity, a Hermitian positive matrix of determinant one, and a real rotation. The first two are the modulus, the third is the Cartan Hermitian factor, the fourth is the compact factor. The structure survives the change of carrier, and the names do not have to change.

### The Boost under the Map, Written Out

**A boost along $\vec e_z$.** Take $\tilde U_{\mathrm b}=a\,e_t+ib\,\vec e_z$ with $a^{2}-b^{2}=1$, $a>0$. Its image is

$$
T(\tilde U_{\mathrm b})=
\begin{pmatrix}
a^{2}+b^{2}&-2iab&0\\
2iab&a^{2}+b^{2}&0\\
0&0&1
\end{pmatrix}.
$$

With $a=\cosh 0.7$ and $b=\sinh 0.7$ the numerical matrix is

$$
\begin{pmatrix}
2.1509&-1.9043i&0\\
1.9043i&2.1509&0\\
0&0&1
\end{pmatrix},
$$

Hermitian, positive definite, of eigenvalues $4.0552$, $1$ and $0.2466$, that is $e^{2\sigma}$, $1$ and $e^{-2\sigma}$. The boost stretches the plane transverse to its axis by the two factors $e^{2\sigma}$ and $e^{-2\sigma}$, and fixes the axis exactly.

**The choice of conjugation on the second factor.** The operator written in this article is the two-sided product with $\natural$ on the right. For a rotor the two conjugations agree, because the coefficients are real and $\tilde u_{\mathrm r}^{\natural}=\tilde u_{\mathrm r}^{*}=\tilde u_{\mathrm r}^{-1}$; for the boost they do not, and the block above is the block of the $\natural$ version. Every rotor section of the article is therefore independent of the choice, and the boost section is not: the Lorentz action of the algebra on a four-vector is the subject of *Biquaternion Rotations and Lorentz Transformations*, and it is a different operator.

**The general boost.** For $\tilde U_{\mathrm b}=a\,e_t+i\vec w$, the image is complex, Hermitian, positive definite and of determinant one, and its eigenvalues are $e^{\pm2\sigma}$ and $1$ with $\sigma$ the rapidity. The three real parameters of the boost survive as three parameters of a positive Hermitian matrix, a three-dimensional slice of the eight-dimensional space $SL_3(\mathbb{C})/SU(3)$ of positive Hermitian matrices of determinant one.

**The consequence, stated plainly.** The vector picture carries the boost as well as the rotor, but the boost is not a rotation and the chain $\mathrm{SO}(3)\hookrightarrow\mathrm{SU}(3)\hookrightarrow\mathrm{SU}(4)$ does not contain it. The chain writes the compact factor. The boost needs the Hermitian cone, and the Hermitian cone is a different object from the unitary group.

### One Formula for the Rotation and the Boost

**The single-axis element.** Let $\tilde Q=t\,e_t+z\,\vec e_z$ with $t,z$ complex. Then

$$
T(\tilde Q)=
\begin{pmatrix}
t^{2}-z^{2}&-2tz&0\\
2tz&t^{2}-z^{2}&0\\
0&0&t^{2}+z^{2}
\end{pmatrix}.
$$

Checked on fifty random complex pairs with residual $1.3\times10^{-15}$, and $\det T(\tilde Q)=(t^{2}+z^{2})^{3}$ with residual $1.8\times10^{-13}$.

**The two real forms of the same formula.**

| choice | parameter | the plane block | its character |
|---|---|---|---|
| rotor | $t=\cos(\theta/2)$, $z=\sin(\theta/2)$ real | the rotation by $\theta$ | orthogonal, determinant $1$, unitary |
| boost | $t=\cosh\sigma$, $z=i\sinh\sigma$ | the hyperbolic block of rapidity $2\sigma$ | Hermitian, positive, not unitary |

**The two blocks written out.** For the rotor,

$$
\begin{pmatrix}
t^{2}-z^{2}&-2tz\\
2tz&t^{2}-z^{2}
\end{pmatrix}
=
\begin{pmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{pmatrix},
$$

and for the boost,

$$
\begin{pmatrix}
t^{2}-z^{2}&-2tz\\
2tz&t^{2}-z^{2}
\end{pmatrix}
=
\begin{pmatrix}
\cosh2\sigma&-i\sinh2\sigma\\
i\sinh2\sigma&\cosh2\sigma
\end{pmatrix}.
$$

**What the table says.** The rotation and the boost are the same formula with a real and with an imaginary parameter. The passage $z\mapsto iz$ is the analytic continuation that turns the compact real form into the Hermitian one, and it leaves the unitary group: the boost matrix has eigenvalues $e^{\pm2\sigma}$ and is not unitary for $\sigma\neq0$.

**Why this matters for the paper's argument.** The complexification of the defining representation is not decoration. One complex family $t^{2}-z^{2}$, $2tz$, $t^{2}+z^{2}$ contains both the rotation of the vector sector and the boost of the Hermitian cone, and the two are told apart by which real slice of $z$ is taken. The group $\mathrm{SO}(3,\mathbb{R})$ is the compact slice and nothing else; the rest of the complex family is the boost, and it is not in the unitary group.

## What Is Lost

**The list, with the reason for each entry.**

| lost | why it cannot be recovered |
|---|---|
| the double cover, and the two signs of the rotor | a real $3\times3$ matrix has no half-angle, and $R(\theta+2\pi)=R(\theta)$ |
| the spinor | the carrier of the defining representation is $\mathbb{C}^{3}$, and no irreducible summand of it is two-dimensional |
| the division algebra | $M_3(\mathbb{C})$ has zero divisors, and no quaternionic inverse or norm lives in it |
| the natural complex structure | the central $i$ of $\mathbb{B}$ multiplies the algebra; in the defining representation the $i$ only multiplies vectors |
| the quaternionic orientation as a multiplication table | the determinant of $R$ records the orientation of $\mathbb{R}^{3}$, and the table $\vec e_x\vec e_y=\vec e_z$ is not in the matrix |
| the structure-constant entries | the entries of $T$ are quadratic in the coefficients of the element, not the constants $\varepsilon_{{\imath}{\jmath},\rho}$ |
| the element itself | $T(\tilde Q)$ is quadratic, so the element is recovered only up to sign, and for a rotor only up to $\pm\tilde u_{\mathrm r}$ |

**The first entry is the serious one.** The whole point of the spinor sector of the corpus is the double cover: the sign under $2\pi$, the two sheets, the topology of the boosts, the reality conditions. None of it is in a $3\times3$ real matrix. A reader who replaces the rotor by $R$ everywhere loses those articles, and the loss is not repairable inside the matrix.

**The second entry follows from the first.** A spinor is a vector of the module $S=\mathbb{C}^{2}$ on which the rotor acts by left multiplication. No such module exists for $\mathrm{SO}(3)$ inside $M_3(\mathbb{C})$; the modules of $M_3(\mathbb{C})$ are sums of copies of $\mathbb{C}^{3}$.

**The third entry is the division algebra.** The quaternion inverse, the norm $q q^{\natural}=\lvert q\rvert^{2}e_t$, and the identity $q^{-1}=q^{\natural}/\lvert q\rvert^{2}$ are statements in a division algebra. The matrix $R$ has an inverse because it is orthogonal, and the inverse is the transpose; that is orthogonality and not division.

**The fourth entry is the role of $i$.** In the biquaternion the central $i$ is an element of the algebra and multiplies every element. In the defining representation the $i$ belongs to the field of the carrier and multiplies vectors only. The two roles coincide numerically and differ structurally, and the article that reads the two halves of $\mathbb{B}$ depends on the first role.

**The fifth entry is the orientation.** The quaternion product distinguishes $\vec e_x\vec e_y=\vec e_z$ from $\vec e_y\vec e_x=-\vec e_z$ by a sign in the multiplication table. The determinant distinguishes the two orientations of $\mathbb{R}^{3}$ by a sign in $\pm1$. The two signs agree, and the quaternionic one is the finer object: it tells a cyclic permutation of the axes from a transposition, which the permutation matrix records only through the sign of its determinant.

**The sixth entry is the shape of the display.** The axis-free matrices have entries in $\{0,\pm1\}$ and the coefficients, and their determinant is $\langle\tilde Q\rangle_{\natural}^{2}$. The matrix $T(\tilde Q)$ has entries quadratic in the coefficients and determinant $\langle\tilde Q\rangle_{\natural}^{3}$. Neither reading gives the structure constants of the algebra, because the defining representation is not the regular representation.

## What Is Gained

**The list.**

| gained | how |
|---|---|
| no privileged axis | the three generators have one shape, and none is diagonal |
| no cover on $\mathrm{SO}(3)$ | the map is one-to-one from the rotation group |
| real entries | every entry of $R(\tilde u_{\mathrm r})$ is real, and the entries are integers for the quarter turn, the half turn and the third of a turn |
| the exponential is the ordinary one | $\exp(\theta K_{\vec n})=R(\theta,\vec n)$, the matrix exponential of a real antisymmetric matrix |
| the composition is matrix multiplication | the group law is the multiplication of the arrays |
| the character is readable | $1+2\cos\theta$ is the trace, and the spectrum is $\{1,e^{\pm i\theta}\}$ |
| the polar decomposition survives | $T$ carries the boost–rotor split to the Hermitian–unitary split |

**The gain that matters most.** The display has no privileged axis. The idempotent frame singles out the $z$ direction by construction, and the spinor display written in it has one diagonal elementary rotation. The vector display has none, and its three elementary rotations are the same matrix with the letters permuted.

**The gain that matters second.** The vector display carries no frame at all in its definition: the map $\vec v\mapsto\tilde u_{\mathrm r}\vec v\tilde u_{\mathrm r}^{\natural}$ uses the multiplication table and the vector subspace, and the matrix is read in any orthonormal basis of that subspace. A change of orthonormal basis conjugates $R$ by an orthogonal matrix, which is a symmetry of the set of rotations and not a change of the display's content.

**The gain that is easy to miss.** The trace identity $\operatorname{tr}R+1=\lvert\operatorname{tr}\mathsf M_2\rvert^{2}$ gives a numerical bridge between the two writings that uses no frame and no basis. Both sides are invariants, and the identity holds for every rotor.

## The Two Sectors Side by Side

**The table.**

| | spinor sector | vector sector |
|---|---|---|
| carrier | $\mathbb{C}^{2}$ | $\mathbb{C}^{3}$ |
| element | $\tilde u_{\mathrm r}\in SU(2)$ | $R(\tilde u_{\mathrm r})\in SO(3)$ |
| dimension of the group | $3$ | $3$ |
| Lie algebra | $\mathfrak{su}(2)$, the vector subspace with the cross product | $\mathfrak{so}(3)$, the antisymmetric matrices |
| generators | $3$, one diagonal in the idempotent frame | $3$, none diagonal |
| kernel of the map to the rotation | $\{\pm e_t\}$ | $\{\pm e_t\}$, central |
| trace | $2\cos(\theta/2)$ | $1+2\cos\theta$ |
| spectrum | $\{e^{\pm i\theta/2}\}$ | $\{1,e^{\pm i\theta}\}$ |
| period in $\theta$ | $4\pi$ | $2\pi$ |
| frame needed | yes, the idempotent frame or another | no |
| padded size | $2$ | $4$, with one spectator |
| ambient group of the display | $SU(2)$ | $SU(4)$ |
| what it carries | the rotor and its sign | the rotation the rotor performs |

**The two traces are not independent.** The vector trace is the sum of the squares of the spinor eigenvalues, which is the character of the symmetric square:

$$
1+e^{i\theta}+e^{-i\theta}=1+2\cos\theta,\qquad
\bigl(e^{i\theta/2}\bigr)^{2}=e^{i\theta},\qquad
\bigl(e^{-i\theta/2}\bigr)^{2}=e^{-i\theta}.
$$

So the vector display is the spinor display *squared*, in the representation-theoretic sense: it is $\operatorname{Sym}^{2}$ of the spinor. That is the precise relation, and it explains both the loss of the sign and the absence of a cover on the rotation group.

## The Strongest Objection

**The objection.** The defining representation cannot replace $SU(2)$, because it does not contain the spinors, and the biquaternion is a spinorial object. The corpus's whole reading of the rotation factor uses the double cover, the half-angle and the two signs. A $3\times3$ real matrix has none of the three, so the proposal is a step backwards.

**The answer, in three parts.**

**First, the proposal is not a replacement.** The vector writing is offered for the vector sector, where the object that acts is a rotation of $\mathbb{R}^{3}$ and where no spinor is involved. The polar decomposition's rotor acts on the vector part by a rotation; that action is the vector object. The rotor itself remains a spinor, and the spinor articles keep it.

**Second, the vector writing is already in the corpus.** It is the bottom-right block of $L_{\mathrm{axf}}(\tilde u_{\mathrm r})R_{\mathrm{axf}}(\tilde u_{\mathrm r}^{\natural})$, with the scalar $1$ in the top-left block. The article adds no object; it names a block that the axis-free article prints and reads it as the defining representation of the rotation group. A reader who computes the two-sided operator of a rotor has already computed $R$.

**Third, the loss is the double cover and only the double cover.** Everything else of the biquaternion survives in the vector picture: the four factors, the order of the word, the polar structure, the Cartan split, the determinant, the trace, the spectrum. What does not survive is the sign, and the sign is exactly what the spinor sector is for.

**The second objection, and its answer.** The objection says that the paper's $\mathrm{SU}(4)$ is a contrivance, because the fourth coordinate is nothing. The answer is that the fourth slot is not nothing in the corpus: it is the scalar line of the algebra, the line that the conjugation fixes. The paper pads by hand; the corpus finds the slot already there, carrying the scalar part of the element, and for a rotor that scalar part is $1$.

**The third objection.** The objection says that the padded matrix is not a faithful record of the element, because $\operatorname{diag}(R,1)$ and $\operatorname{diag}(R',1)$ can agree for different elements. The answer is that this is true and is the point: the vector writing records the rotation and not the element, and the element is recorded by the rotor up to sign. A display that recorded the element would have to be two-dimensional over $\mathbb{C}$ and would have to be the spinor.

## The Verdict

**What the article establishes.** The rotation factor of the polar decomposition can be written in three ways that carry the same information: as the versor $\tilde u_{\mathrm r}$ in $SU(2)$; as the real orthogonal matrix $R(\tilde u_{\mathrm r})$ of the conjugation action on the vector subspace; and as the padded matrix $\operatorname{diag}(R,1)$ in $SU(4)$, which is the bottom-right block of the axis-free two-sided matrix of the rotor.

**What each writing costs.** The spinor writing costs a frame and carries a privileged axis in the corner display. The vector writing loses the double cover and carries a spectator slot. The two-sided writing costs nothing beyond the axis-free frame and prints both blocks: the scalar $1$ and the rotation.

**What to use when.** Use the spinor writing when the sign matters, that is in the spinor sector, in the reality conditions, in the two sheets and in the topology of the boosts. Use the vector writing when the rotation is the object, that is in the geometry of the vector sector, in the trace and spectrum computations, and wherever a direction-free display is wanted.

**One sentence to close.** The rotor is a spinor that performs a rotation; the defining representation writes the rotation and forgets the spinor; the axis-free frame of the corpus writes both, in one $4\times4$ matrix, as $\operatorname{diag}(1,R)$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q$ | a biquaternion, $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the coefficient basis, with $\vec e_x\vec e_y=\vec e_z$ |
| $\mathbb{B}_{V}$ | the vector subspace, the $\mathbb{C}$-span of the three vector units |
| $\natural$ | the quaternion conjugation, fixing $e_t$ and negating the vector part |
| $*$ | the Hermitian conjugation, $\bar{\cdot}\circ\natural$ |
| $\langle\tilde Q\rangle_{\natural}$ | the quaternionic norm, $Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ |
| $r,\varkappa_{\mathrm{phs}},\tilde U_{\mathrm b},\tilde u_{\mathrm r}$ | scale, central phase, boost, rotor |
| $T(\tilde Q)$ | the matrix of $\vec v\mapsto\tilde Q\vec v\tilde Q^{\natural}$ on $\mathbb{B}_{V}$ |
| $R(\tilde u_{\mathrm r})$ | $T(\tilde u_{\mathrm r})$, real orthogonal, the rotation of the rotor |
| $K_x,K_y,K_z$ | the three generators of $\mathfrak{so}(3,\mathbb{R})$ |
| $L_{\mathrm{axf}},R_{\mathrm{axf}}$ | the axis-free left and right matrices |
| $\mathsf M_2$ | the $2\times2$ image of the element |
| $\digamma_{\mathrm{rotn},\tilde Q}$ | the map $\vec v\mapsto\tilde Q\vec v\tilde Q^{\natural}$ |
| $\mathrm{SU}(3),\mathrm{SU}(4)$ | the special unitary groups over $\mathbb{C}$ |

## Further Reading

- [The Complete Polar Decomposition of a Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-a-regular-biquaternion.html), for the four-factor word, the rotor and the branch cut.
- [The Polar Decomposition of a Biquaternion](../articles_maths/the-polar-decomposition-of-a-biquaternion.html), for the Cartan pair without the regular assumption.
- [The Polar Word and the General Solution in the Biquaternionic Schrödinger Equation](Archives/the-polar-word-and-the-general-solution.html), for the same word applied to a field rather than to an element.
- [The Quaternion Versors and the Unitary Group](../articles_maths/the-quaternion-versors-and-the-unitary-group.html), for $SU(2)=S^{3}$ and the two double covers.
- [The Rotor as a Square Root of a Rotation: the Two Signs and the Double Cover](../articles_maths/the-rotor-as-a-square-root-of-a-rotation-the-two-signs-and-the-double-cover.html), for the sign of the rotor.
- [$M_4(\mathbb{C})$ Axis-Free Representation](../articles_maths/m4c-axis-free-representation.html), for $L_{\mathrm{axf}}$, $R_{\mathrm{axf}}$, the transpose identity and the structure constants.
- [$M_4(\mathbb{C})$ Pauli Representation](../articles_maths/m4c-pauli-representation.html), for the idempotent frame and the root $\vec Z=i\vec e_z$.
- [Matrix Representations Conventions](../articles_maths/matrix-representations-conventions.html), for the two frames and the rule on the legacy arrays.
- [The Unitary Group of the Biquaternion Algebra](../articles_maths/the-unitary-group-of-the-biquaternion-algebra.html), for $U(2)$ as the phase times the rotor.
- [The Special Unitary Groups: $\mathrm{SU}(1)$, $\mathrm{SU}(2)$, $\mathrm{SU}(3)$, $\mathrm{SU}(4)$, $\mathrm{SU}(5)$, $\mathrm{SU}(6)$, $\mathrm{SU}(7)$, $\mathrm{SU}(8)$, $\mathrm{SU}(n)$](Structures/structure-su-n-over-the-complexes.html), for $\mathrm{SU}(3)\cap\mathrm{SO}(3,\mathbb{C})=\mathrm{SO}(3,\mathbb{R})$ and the centraliser $\mathbb{Z}/3$.
- [The Special Orthogonal Groups over the Reals: $\mathrm{SO}(1)$, $\mathrm{SO}(2)$, $\mathrm{SO}(3)$, $\mathrm{SO}(4)$, $\mathrm{SO}(5)$, $\mathrm{SO}(6)$, $\mathrm{SO}(7)$, $\mathrm{SO}(8)$, $\mathrm{SO}(n)$](Structures/structure-so-n-over-the-reals.html), for the ladder and the covering at $n=3$.
- [Biquaternion Rotations and Lorentz Transformations](../articles_maths/biquaternion-rotations-and-lorentz-transformations.html), for the action of the rotor on the vector part.

## The Verification

**The rule.** Every claim is recomputed on at most one hundred elements, and the largest residual is quoted. The scripts are throwaway and are not kept.

| claim | elements | residual |
|---|---|---|
| $T(\tilde u)$ equals the Rodrigues matrix of the same axis and angle | $100$ | $4.4\times10^{-16}$ |
| $T(\tilde u)^{\mathsf T}T(\tilde u)=\mathrm I_3$ and $\det T(\tilde u)=1$ | $100$ | $1.1\times10^{-15}$ |
| $L_{\mathrm{axf}}(\tilde u)R_{\mathrm{axf}}(\tilde u^{\natural})=\operatorname{diag}(1,R)$ | $100$ | $4.4\times10^{-16}$ |
| $\operatorname{tr}T(\tilde u)=1+2\cos\theta$ | $50$ | $4.4\times10^{-16}$ |
| $\operatorname{tr}T(\tilde u)+1=\lvert\operatorname{tr}\mathsf M_2(\tilde u)\rvert^{2}$ | $50$ | $4.4\times10^{-16}$ |
| the symmetric-square character identity | $50$ | $4.4\times10^{-16}$ |
| $R K_j R^{\mathsf T}=\sum_i R_{ij}K_i$ | $100$ | $4.4\times10^{-16}$ |
| $L_{\mathrm{axf}}(\tilde u)$ and $R_{\mathrm{axf}}(\tilde u^{\natural})$ both in $SO(4)$ | $100$ | $7.8\times10^{-16}$ |
| the single-axis formula for $T(t\,e_t+z\,\vec e_z)$ | $50$ | $1.3\times10^{-15}$ |
| $\exp(\theta K_{\vec n})=T(\exp(\tfrac{\theta}{2}\vec n))$ | $25$ | $8.9\times10^{-16}$ |
| $[K_i,K_j]=\varepsilon_{ijk}K_k$ and the same after padding | $3$ | $0$ |
| the cyclic permutation permutes the generators without sign | $1$ | $0$ |
| the transposition changes the sign of one generator | $1$ | $0$ |
| $T(\tilde Q_1\tilde Q_2)=T(\tilde Q_1)T(\tilde Q_2)$ | $100$ | $5.1\times10^{-14}$ |
| the block form with $\langle\tilde Q\rangle_{\natural}$ in the scalar slot | $60$ | $2.0\times10^{-15}$ |
| $\det T(\tilde Q)=\langle\tilde Q\rangle_{\natural}^{3}$ | $60$ | $8.4\times10^{-12}$ |
| $T(-\tilde Q)=T(\tilde Q)$ | $1$ | $0$ |
| $T(\lambda\tilde Q)=\lambda^{2}T(\tilde Q)$ | $1$ | $0$ |
| $R(\theta+2\pi)=R(\theta)$ and $\tilde u_{\mathrm r}(\theta+2\pi)=-\tilde u_{\mathrm r}(\theta)$ | $25$ | $3.3\times10^{-16}$ |
| $\operatorname{diag}(R,1)$ is unitary of determinant one | $100$ | $2.2\times10^{-16}$ |
| $T(\tilde U)=T(\tilde U_{\mathrm b})T(\tilde u_{\mathrm r})$ | $60$ | $1.0\times10^{-13}$ |
| $T(\tilde U_{\mathrm b})$ Hermitian, positive, determinant one | $60$ | $8.0\times10^{-14}$ |
| $T(\tilde u_{\mathrm r})$ real and orthogonal | $60$ | $8.5\times10^{-15}$ |
| $\det T(\tilde U)=1$ for a unit factor | $60$ | $8.2\times10^{-14}$ |
| $T(\varkappa_{\mathrm{phs}}\tilde u_{\mathrm r})=\varkappa_{\mathrm{phs}}^{2}R$ | $1$ | $1.5\times10^{-16}$ |
| $u^{3}=-e_t$ and $T(u)^{3}=\mathrm I_3$ for $u=\tfrac12(e_t+\vec e_x+\vec e_y+\vec e_z)$ | $1$ | $0$ |

**The exact cases.** The quarter turn about $\vec e_z$ and the third of a turn about $(1,1,1)$ are computed in exact arithmetic, and every entry of the result is a rational number. The quarter turn gives $\operatorname{diag}(1,R)$ with $R$ integral, and the third of a turn gives $\operatorname{diag}(1,P)$ with $P$ the cyclic permutation matrix.

**The third-of-a-turn case, for the record.** With $u=\tfrac12(e_t+\vec e_x+\vec e_y+\vec e_z)$,

$$
u^{2}=-\tfrac12e_t+\tfrac12\vec e_x+\tfrac12\vec e_y+\tfrac12\vec e_z,\qquad
u^{3}=-e_t,\qquad
u^{6}=e_t,
$$

and

$$
T(u)=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},\qquad
T(u)^{3}=\mathrm I_3 .
$$

The rotor has order six and its rotation has order three: the double cover is visible as the ratio of the two orders. The two-sided matrix is

$$
L_{\mathrm{axf}}(u)R_{\mathrm{axf}}(u^{\natural})=
\begin{pmatrix}
1&0&0&0\\
0&0&0&1\\
0&1&0&0\\
0&0&1&0
\end{pmatrix}
=\begin{pmatrix}1&0\\0&P\end{pmatrix},
$$

with every entry an integer.
