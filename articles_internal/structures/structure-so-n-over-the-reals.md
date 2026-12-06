# __The Special Orthogonal Groups over the Reals: $\mathrm{SO}(1)$, $\mathrm{SO}(2)$, $\mathrm{SO}(3)$, $\mathrm{SO}(4)$, $\mathrm{SO}(5)$, $\mathrm{SO}(6)$, $\mathrm{SO}(7)$, $\mathrm{SO}(8)$, $\mathrm{SO}(n)$__

## The Plan

**One equation, nine rungs.** The whole ladder is cut by the single equation $A^{\mathsf T}A=\mathrm I$ together with $\det A=1$. This article walks that equation up the dimensions, and at every rung it asks the same four questions: what is the dimension, what is the centre, which elements are conjugate to which, and what is the topology. The rungs one to four are the classical ones; the rungs five to eight are the ones where the accidents run out; the general rung $\mathrm{SO}(n)$ closes the ladder.

**Why the four questions.** They are the four things that change with $n$, and each changes for its own reason. The dimension is quadratic and grows without surprise. The centre changes with the parity of $n$, because $-I$ is a rotation exactly in even dimension. The conjugacy classes change with the parity too, but for a different reason: an odd-dimensional real matrix always has a real eigenvalue, and on the unit circle that eigenvalue is forced to be $+1$. The topology changes at $n=3$, where the group stops being simply connected.

**The two small dimensions are degenerate, and the article says so.** $\mathrm{SO}(1)$ is trivial. $\mathrm{SO}(2)$ is abelian, so every element is its own class, and the interesting structure of the higher rungs collapses. The reader who knows only $\mathrm{SO}(3)$ will be surprised twice: by $\mathrm{SO}(2)$, which has no axis and no angle classes, and by $\mathrm{SO}(4)$, which is the only non-simple case and the only one whose Lie algebra splits.

**The one rung that is exceptional.** $\mathrm{SO}(4)$ is the only member of the ladder that is neither abelian nor simple. Its Lie algebra splits as $\mathfrak{so}(3)\oplus\mathfrak{so}(3)$, its universal cover is $S^3\times S^3$, and its fundamental group is still $\mathbb{Z}/2$ although its third homotopy group doubles to $\mathbb{Z}\oplus\mathbb{Z}$. Everything else in the ladder is simple from $n=3$ on, except that $\mathfrak{so}(2)$ is a line.

**The upper rungs are where the accidents stop.** Dimension five returns the fixed axis and fuses the two isoclinic families, because the Hodge star pairs $\Lambda^{2}$ with $\Lambda^{3}$ and splits neither. Dimension six gives the last accidental isomorphism, $\mathfrak{so}(6)\cong\mathfrak{su}(4)$, and a complex structure on the three-forms. Dimension seven puts $G_{2}$ inside the rung as the stabiliser of a three-form, and its algebra is not the symplectic algebra of the same dimension, rank and root count. Dimension eight has triality: an outer automorphism of order three that permutes the vector representation with the two half-spinors and does not descend to $\mathrm{SO}(8)$.

**What is taken as known and what is proved.** The orthogonal group, its isometry property and the Cartan–Dieudonné theorem are *Isometries and Orthogonal Transformations* and *The Rotation Group and Orientation* of Part II. The Lie algebra $\operatorname{Skew}_n$ with its Killing form is *The Lie Algebra $\operatorname{Skew}_n\cong\mathfrak{so}(n)$*. This article proves the statements that are specific to the ladder: the dimension count from the equations, the axis theorem in dimension three, the split in dimension four, the conjugacy theorem with its sign criterion, the count of the classes of involutions, and the surjectivity of the exponential. Each is either proved in the text or recomputed in the closing verification.

## The Defining Equation

### The Two Products

Let $A$ be a real $n\times n$ matrix. The orthogonality condition is written in two ways, and the two writings are equivalent:

$$
A^{\mathsf T}A=\mathrm I
\qquad\Longleftrightarrow\qquad
AA^{\mathsf T}=\mathrm I .
$$

The equivalence is a general fact about square matrices: a right inverse is a left inverse. Each writing has a reading. The first says that the columns are orthonormal for the standard inner product, since the entry $(i,j)$ of $A^{\mathsf T}A$ is the inner product of the $i$-th and $j$-th columns. The second says the same of the rows.

**Proposition.** For a real square matrix the following are equivalent: $A^{\mathsf T}A=\mathrm I$; $AA^{\mathsf T}=\mathrm I$; $A$ is invertible with $A^{-1}=A^{\mathsf T}$; $A$ preserves the inner product, that is $\langle Ax,Ay\rangle=\langle x,y\rangle$ for all $x,y$; $A$ preserves the norm, that is $\lVert Ax\rVert=\lVert x\rVert$ for all $x$.

**Proof.** The first three are the same statement, by $A^{-1}=A^{\mathsf T}$. If $A^{\mathsf T}A=\mathrm I$ then $\langle Ax,Ay\rangle=x^{\mathsf T}A^{\mathsf T}Ay=x^{\mathsf T}y$. Conversely if $A$ preserves the inner product, polarisation gives $x^{\mathsf T}A^{\mathsf T}Ay=x^{\mathsf T}y$ for all $x,y$, so $A^{\mathsf T}A=\mathrm I$. Norm preservation is the case $x=y$ of inner-product preservation by polarisation, and inner-product preservation follows from norm preservation by the same identity.

The set of such matrices is a group, written $\mathrm O(n)$. The determinant is a homomorphism onto $\{\pm1\}$, because $\det(A)^{2}=\det(A^{\mathsf T}A)=1$, and the kernel is by definition the **special orthogonal group**:

$$
\mathrm{SO}(n)=\{A\in M_n(\mathbb R):A^{\mathsf T}A=\mathrm I,\ \det A=1\}.
$$

The other coset is $\mathrm{SO}(n)^-=\{A\in\mathrm O(n):\det A=-1\}$, the orientation-reversing isometries, and it is nonempty for every $n$ because $\operatorname{diag}(-1,1,\dots,1)$ lies in it.

### The Determinant and the Two Cosets

The determinant is the only thing that separates the two cosets, and the separation is total: no continuous path inside $\mathrm O(n)$ joins them, because the determinant is continuous and takes only the two values $\pm1$, so it is constant on a path. The two cosets are therefore the two connected components of $\mathrm O(n)$, and $\mathrm{SO}(n)$ is the identity component.

The two readings of the determinant are worth keeping apart. Algebraically, $\det A=1$ says that $A$ preserves the alternating $n$-form $e_1\wedge\dots\wedge e_n$, that is, the volume form with its sign. Geometrically, it says that $A$ preserves orientation. Both readings are the same statement, and the corpus records it as the split of $\mathrm O(n)$ by its two orientations; the details are *The Rotation Group and Orientation*, §*Orientation*.

The two cosets are interchanged by any single reflection, so $\mathrm O(n)=\mathrm{SO}(n)\sqcup\mathrm{SO}(n)S$ for any fixed $S\in\mathrm O(n)$ with $\det S=-1$. Writing $S_0=\operatorname{diag}(-1,1,\dots,1)$ gives the semidirect product $\mathrm O(n)=\mathrm{SO}(n)\rtimes\{\mathrm I,S_0\}$, because conjugating a rotation by a reflection is again a rotation.

### What the Equation Does Not Say

Three things are absent from the equation, and each absence is a structure the later sections use.

**No scale.** Every $A$ in $\mathrm O(n)$ has $n$ columns of norm one, so the group is bounded. The equation says nothing about stretch, and the stretch lives in the symmetric half of $M_n(\mathbb R)$; the polar decomposition $M=QP$ of *The Polar Decomposition from the Two Halves and the Sign of the Determinant* is the exact statement that an arbitrary invertible matrix is a rotation times a stretch.

**No translation.** The equation is linear and homogeneous, so the group fixes the origin. The affine isometries need the semidirect product with $\mathbb{R}^n$, recorded in *List of Affine and Euclidean Groups*.

**No preferred axis.** Nothing in the equation distinguishes a direction, so $\mathrm{SO}(n)$ acts transitively on the unit sphere; that transitivity is the first fact of the topology section.

## The Lie Algebra and the Dimension

### The Tangent Space

Differentiate the path $t\mapsto A(t)$ of orthogonal matrices at $A(0)=\mathrm I$. From $A^{\mathsf T}A=\mathrm I$,

$$
\dot A^{\mathsf T}A+A^{\mathsf T}\dot A=0
\quad\Longrightarrow\quad
\dot A(0)^{\mathsf T}+\dot A(0)=0 .
$$

So the tangent space at the identity is the space of antisymmetric matrices, and it is a Lie algebra under the commutator:

$$
\mathfrak{so}(n)=\{X\in M_n(\mathbb R):X^{\mathsf T}=-X\},
\qquad
[X,Y]=XY-YX .
$$

**Lemma.** $\mathfrak{so}(n)$ is closed under the commutator.

**Proof.** If $X^{\mathsf T}=-X$ and $Y^{\mathsf T}=-Y$ then $[X,Y]^{\mathsf T}=Y^{\mathsf T}X^{\mathsf T}-X^{\mathsf T}Y^{\mathsf T}=YX-XY=-[X,Y]$.

The same computation at a general point $A$ gives the tangent space $A\,\mathfrak{so}(n)$, which is the statement that $\mathrm{SO}(n)$ is a Lie group with that algebra and that left translation moves the algebra around.

**The dimension is then the count of antisymmetric matrices.** An antisymmetric matrix is free above the diagonal and determined below it, and its diagonal vanishes. So

$$
\dim\mathrm{SO}(n)=\dim\mathfrak{so}(n)=\frac{n(n-1)}{2}.
$$

The same number comes out of the equations. Orthogonality is a symmetric matrix equation, so it imposes $n(n+1)/2$ scalar conditions on the $n^{2}$ entries, and the determinant is then constant on the solutions; hence $n^{2}-n(n+1)/2=n(n-1)/2$. The two counts must agree, and they do, which is the standard verification that the $n(n+1)/2$ equations are independent.

### The Basis and the Count

Write $E_{ij}$ for the matrix with a single $1$ in row $i$, column $j$. The antisymmetric matrices have the basis

$$
X_{ij}=E_{ij}-E_{ji},\qquad 1\le i<j\le n,
$$

and the number of pairs is $n(n-1)/2$. At $n=2,3,4$ the bases are explicitly

$$
\mathfrak{so}(2):\ \Bigl\{\begin{pmatrix}0&-1\\1&0\end{pmatrix}\Bigr\},
$$

$$
\mathfrak{so}(3):\ \Bigl\{\begin{pmatrix}0&-1&0\\1&0&0\\0&0&0\end{pmatrix},
\begin{pmatrix}0&0&-1\\0&0&0\\1&0&0\end{pmatrix},
\begin{pmatrix}0&0&0\\0&0&-1\\0&1&0\end{pmatrix}\Bigr\},
$$

$$
\mathfrak{so}(4):\ \bigl\{X_{12},X_{13},X_{14},X_{23},X_{24},X_{34}\bigr\}.
$$

The brackets are read off the product rule $E_{ij}E_{kl}=\delta_{jk}E_{il}$:

$$
[X_{ij},X_{kl}]=\delta_{jk}X_{il}-\delta_{ik}X_{jl}-\delta_{jl}X_{ik}+\delta_{il}X_{jk}.
$$

The Killing form is $\kappa(X,Y)=(n-2)\operatorname{tr}(XY)$ for $n\ge3$, negative definite because $\operatorname{tr}(XY)=-\operatorname{tr}(X^{\mathsf T}Y)$ is minus the Hilbert–Schmidt product on antisymmetric matrices. Negative definiteness of the Killing form is the algebraic form of compactness, and it is one of the two reasons the ladder behaves so well over $\mathbb{R}$.

### The Exponential

The exponential of an antisymmetric matrix is a rotation, and at $n=1,2,3$ the whole of the section rests on this map:

$$
\exp:\mathfrak{so}(n)\to\mathrm{SO}(n),
\qquad
\exp(X)=\sum_{k\ge0}\frac{X^{k}}{k!}.
$$

**Proposition.** $\exp$ maps $\mathfrak{so}(n)$ into $\mathrm{SO}(n)$, and it is onto.

**Proof of the first part.** Put $A(t)=\exp(tX)$ with $X^{\mathsf T}=-X$. Then $A(t)^{\mathsf T}=\exp(tX^{\mathsf T})=\exp(-tX)=A(t)^{-1}$, so $A(t)$ is orthogonal; and $\det A(t)=\exp(t\operatorname{tr}X)=1$ because an antisymmetric matrix is traceless. The same computation gives the stronger statement that $t\mapsto A(t)$ is a one-parameter subgroup.

**Proof of the second part.** Every real matrix has a real Jordan form, and for an orthogonal matrix every block is a rotation block $R(\theta)$ or a block of signs $\pm1$; the signs come in pairs when $n$ is even, because $\det=1$. Each rotation block is $\exp(\theta J)$ with $J$ the two-dimensional generator, and each pair of $-1$ signs is $\exp(\pi J)$ in the plane of the pair. Summing the logarithms of the blocks in an orthonormal basis gives an antisymmetric matrix whose exponential is $A$. The verification below carries this construction out on one hundred random elements at $n=2,\dots,6$ and closes the error at $10^{-15}$.

The exponential is not injective. At $n=2$ the kernel of the exponential is $2\pi\mathbb{Z}J$; in general two antisymmetric matrices with the same exponential differ by a sum of integral multiples of $2\pi J$, taken inside one maximal torus when the rotation angles are distinct, and the degenerate cases escape every single torus — a rotation by $\pi$ in several planes has logarithms whose planes need not be the planes of the rotation. Surjectivity is therefore a statement about images of lines, not about injectivity.

## The Dimension Ladder

The count $n(n-1)/2$ at the first rungs, with the general formula beside it:

| $n$ | $\dim\mathrm{SO}(n)$ | the algebra | first occurrence |
|---|---|---|---|
| $1$ | $0$ | $0$ | the trivial group |
| $2$ | $1$ | a line | the circle, abelian |
| $3$ | $3$ | $\mathfrak{so}(3)$ | the first simple case, $\mathbb{RP}^{3}$ |
| $4$ | $6$ | $\mathfrak{so}(3)\oplus\mathfrak{so}(3)$ | the only non-simple case |
| $5$ | $10$ | $\mathfrak{so}(5)\cong\mathfrak{sp}(2)$ | rank two |
| $6$ | $15$ | $\mathfrak{so}(6)\cong\mathfrak{su}(4)$ | the last exceptional isomorphism |
| $7$ | $21$ | $\mathfrak{so}(7)$ | the first non-simply-laced rung, $G_{2}$ inside |
| $8$ | $28$ | $\mathfrak{so}(8)$ | triality and the three eights |
| $n$ | $n(n-1)/2$ | $\mathfrak{so}(n)$ | simple for $n\ge3$, $n\ne4$ |

## $\mathrm{SO}(1)$: The Trivial Group

At $n=1$ the equation $A^{\mathsf T}A=1$ on a real scalar reads $a^{2}=1$, so $\mathrm O(1)=\{1,-1\}$ and the determinant condition selects the identity:

$$
\mathrm{SO}(1)=\bigl\{(1)\bigr\}.
$$

Every question has the empty answer, and each empty answer is the base of an induction.

**Dimension.** Zero. The Lie algebra is the zero space, spanned by no matrix, and the bracket is the zero bracket.

**Centre.** The whole group, trivially, and also $\{I\}$, since the group has one element.

**Conjugacy.** One class. The class equation is $1=1$.

**Topology.** One point. It is connected, simply connected, compact, and its only homotopy groups vanish. $\pi_0=1$, $\pi_1=0$.

**What is absent.** No rotation, no reflection, no axis, no angle. The empty product of reflections is the identity, which is the base case of the Cartan–Dieudonné count. The exponential is the constant map $0\mapsto1$ on the zero algebra, hence a bijection onto the group: the only rung where the exponential is injective.

**Why the rung is worth recording.** Three later statements are true at $n=1$ and false for some larger $n$, so the ladder has to start here to show that they are not vacuous. Every element is central; every element is a square; the exponential is a bijection. At $n=2$ the first and third survive, the second survives, and at $n\ge3$ the exponential fails to be injective.

## $\mathrm{SO}(2)$: The Circle

### The Matrices

At $n=2$ orthogonality is two conditions on four entries, so the group is one-dimensional. Write $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. The columns are orthonormal: $a^{2}+c^{2}=1$, $b^{2}+d^{2}=1$, $ab+cd=0$. The last two normalised columns are therefore related by a rotation of the pair, and with $\det A=1$ the solution is

$$
A=\begin{pmatrix}a&-b\\b&a\end{pmatrix},\qquad a^{2}+b^{2}=1 .
$$

Putting $a=\cos\theta$, $b=\sin\theta$ gives the whole group:

$$
R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix},
\qquad \theta\in\mathbb{R}/2\pi\mathbb{Z}.
$$

The other coset of $\mathrm O(2)$ is the set of reflections. Two representatives are

$$
\sigma_1=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad
\sigma_1R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\-\sin\theta&-\cos\theta\end{pmatrix},
$$

and every element of $\mathrm O(2)$ is $R(\theta)$ or $\sigma_1R(\theta)$.

### The Exponential and the Angle

The generator is

$$
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad J^{2}=-\mathrm I_2,
$$

and the exponential of $tJ$ is computed from the two series of $\cos$ and $\sin$:

$$
\exp(tJ)=\cos t\,\mathrm I_2+\sin t\,J=R(t).
$$

So the Lie algebra is the line $\mathbb{R}J$, the exponential is onto, and the kernel is $2\pi\mathbb{Z}J$. The angle is the coordinate on the algebra, the exponential is the wrap, and the fibre of the exponential over a rotation is a copy of $\mathbb{Z}$:

$$
\exp^{-1}\bigl(R(\theta)\bigr)=\{(\theta+2\pi k)J:k\in\mathbb{Z}\}.
$$

Three identities follow at once and are the whole arithmetic of the circle:

$$
R(\theta)R(\theta_{\mathrm{axr}})=R(\theta+\theta_{\mathrm{axr}}),
\qquad
R(\theta)^{-1}=R(-\theta)=R(\theta)^{\mathsf T},
\qquad
R(\theta)^{k}=R(k\theta).
$$

### The Cayley Chart

The stereographic coordinate of the circle makes the group rational in the angle. Put $t=\tan(\theta/2)$, so that the point $(a,b)$ of the circle becomes

$$
R(t)=\frac{1}{1+t^{2}}\begin{pmatrix}1-t^{2}&-2t\\2t&1-t^{2}\end{pmatrix},
\qquad t\in\mathbb{R},
$$

with the inverse $t=b/(1+a)$ and the missing point $t=\infty$, which is $R(\pi)=-\mathrm I_2$. The chart is the two-dimensional case of the general Cayley transform, read backwards:

$$
X=(\mathrm I-A)(\mathrm I+A)^{-1}=\frac{1}{1+a}\begin{pmatrix}0&-b\\ b&0\end{pmatrix}
=\frac{t}{1+t^{2}}\begin{pmatrix}0&-1\\1&0\end{pmatrix},
$$

which for a general $n$ sends the group onto the antisymmetric matrices by a rational map, defined on the open dense set $\{\det(\mathrm I+A)\ne0\}$ and therefore missing exactly the rotations with eigenvalue $-1$. The coordinate $t$ is $\tan(\theta/2)$, since $\sin\theta/(1+\cos\theta)=\tan(\theta/2)$. *Rational-Chart Polar Decomposition of Complex Numbers* works the same chart on the unit circle of $\mathbb{C}$, and the two charts are the same map read in two algebras.

### The Group Is Abelian, and Every Element Is Its Own Class

$R(\theta)R(\theta_{\mathrm{axr}})=R(\theta+\theta_{\mathrm{axr}})=R(\theta_{\mathrm{axr}})R(\theta)$, so $\mathrm{SO}(2)$ is abelian. Three consequences follow, and all three are warnings to the reader who knows only dimension three.

**The centre is the whole group.** There is no shortage of central elements; there are no others.

**Every element is its own conjugacy class.** Conjugation inside an abelian group is trivial, so the number of classes equals the number of elements and the class space is the circle itself. This is the exact opposite of dimension three, where the class space is the interval $[0,\pi]$.

**No element has an axis in the sense of dimension three.** The fixed set of $R(\theta)$ for $0<\theta<\pi$ is the origin alone, and there is no invariant line. The axis appears only from $n=3$ on.

### The Two Readings: $\mathrm U(1)$ and $\mathbb{C}^{\times}$

The circle is the group of invertibles of the complex field, and the identification is exact:

$$
\mathbb{C}\supset U(1)=\{z:|z|=1\}\longrightarrow \mathrm{SO}(2),
\qquad e^{i\theta}\longmapsto R(\theta),
$$

and it is an isomorphism of groups, because multiplication of phases adds exponents exactly as the matrices add angles. Reading $R(\theta)$ as multiplication by the complex number $\cos\theta+i\sin\theta$ is the same statement, and it is the reason the two-dimensional rotation needs no axis, no angle convention and no ordering: complex multiplication is already a rotation.

This is the base of the ladder of identifications. The circle is $\mathrm{SO}(2)$, it is $\mathrm U(1)$, and it is the unit sphere $S^{1}$; the three descriptions differ only in which structure is being used. The unit sphere of $\mathbb{R}^{2}$ carries a group law because $\mathbb{R}^{2}$ carries the algebra $\mathbb{C}$.

**The place of the circle in the unitary ladder.** $\mathrm U(1)$ is the maximal torus of $\mathrm{SU}(2)$, so the smallest nontrivial rung of this ladder is the Cartan subgroup of the smallest nontrivial rung of the unitary ladder. Two inclusions follow and both are recorded in §*The Dictionary with the Special Unitary Groups*. First, $\mathrm U(2)=(\mathrm{SU}(2)\times\mathrm U(1))/\mathbb{Z}_{2}$, so the circle is half of the maximal compact group of $\mathrm{GL}_{2}(\mathbb{C})$. Second, the chain $\mathrm{SO}(2)\subset\mathrm U(2)\subset\mathrm{SO}(4)$ has dimensions $1<4<6$, which is the smallest case of the nesting $\mathrm U(n)\subset\mathrm{SO}(2n)$.


### What Dimension Two Cannot Do

Four structures are impossible here, and naming them fixes what each higher rung adds.

**No two angles.** The group is one-dimensional, so one number, the angle, is the whole element.

**No conjugation classes as an interval.** Because the group is abelian, the trace does not classify: $\operatorname{tr}R(\theta)=2\cos\theta$ is two-to-one on the circle and does not separate $R(\theta)$ from $R(-\theta)$, which are different elements.

**No covering of low degree other than the universal one.** The exponential is a covering of degree countable, $\mathbb{R}\to S^{1}$; there is no finite double cover distinct from the identity, because a double cover of a circle is again a circle.

**No nonabelian simplicity.** The algebra is a line, and a line is abelian.

## $\mathrm{SO}(3)$: The Rotation Group of Space

### The Lie Algebra Is $\mathbb{R}^{3}$ with the Cross Product

Write an antisymmetric matrix as the adjoint of a vector:

$$
\mathrm{ad}_{u}=\begin{pmatrix}0&-u_3&u_2\\u_3&0&-u_1\\-u_2&u_1&0\end{pmatrix},
\qquad u=(u_1,u_2,u_3)\in\mathbb{R}^{3}.
$$

The three coordinate adjoints are the basis of $\mathfrak{so}(3)$, and the map $u\mapsto\mathrm{ad}_{u}$ is a linear isomorphism onto the whole algebra because an antisymmetric $3\times3$ matrix has three free entries above the diagonal. Two identities make the algebra computable:

$$
\mathrm{ad}_{u}\,v=u\times v,
\qquad
[\mathrm{ad}_{u},\mathrm{ad}_{v}]=\mathrm{ad}_{u\times v}.
$$

The first says that $\mathrm{ad}_{u}$ is the matrix of the cross product by $u$; the second says that the commutator of the algebra is the cross product of the vectors. The second is the exact statement that the Lie algebra isomorphism $\mathbb{R}^{3}\to\mathfrak{so}(3)$ is an isomorphism of algebras with the cross product as bracket, and it is the reason $\mathfrak{so}(3)$ is simple: the cross product has no invariant line.

**Proof of the two identities.** The first is a direct expansion in coordinates. For the second, take the trace of the Jacobi identity of the cross product, or expand $\mathrm{ad}_{u}\mathrm{ad}_{v}-\mathrm{ad}_{v}\mathrm{ad}_{u}$ and compare with $\mathrm{ad}_{u\times v}$; both matrices are antisymmetric, and the three free entries agree.

The Killing form is $\kappa(X,Y)=\operatorname{tr}(XY)$, since $n-2=1$, and on adjoints it is

$$
\operatorname{tr}(\mathrm{ad}_{u}\mathrm{ad}_{v})=-2\,u\cdot v ,
$$

so the algebra is negative definite and the group is compact. The same computation gives the invariant inner product $-\tfrac12\operatorname{tr}(\mathrm{ad}_{u}\mathrm{ad}_{v})=u\cdot v$, which is the statement that the cross-product structure is compatible with the Euclidean metric.

### The Rodrigues Formula

Because $\mathrm{ad}_{u}^{2}=uu^{\mathsf T}-\lVert u\rVert^{2}\mathrm I_3$, the powers of an adjoint close on three terms, and the exponential collapses to a quadratic polynomial. For a unit vector $u$ and an angle $\theta$,

$$
\exp(\theta\mathrm{ad}_{u})=\mathrm I_3+\sin\theta\,\mathrm{ad}_{u}+(1-\cos\theta)\,\mathrm{ad}_{u}^{2}
=R(u,\theta),
$$

which written out entry by entry is

$$
R(u,\theta)=
\begin{pmatrix}
\cos\theta+u_1^{2}(1-\cos\theta)& u_1u_2(1-\cos\theta)-u_3\sin\theta& u_1u_3(1-\cos\theta)+u_2\sin\theta\\[2pt]
u_2u_1(1-\cos\theta)+u_3\sin\theta& \cos\theta+u_2^{2}(1-\cos\theta)& u_2u_3(1-\cos\theta)-u_1\sin\theta\\[2pt]
u_3u_1(1-\cos\theta)-u_2\sin\theta& u_3u_2(1-\cos\theta)+u_1\sin\theta& \cos\theta+u_3^{2}(1-\cos\theta)
\end{pmatrix}.
$$

Three special cases are worth writing because they are the matrices every other article in the corpus uses.

The rotation about the first axis:

$$
R(e_1,\theta)=\begin{pmatrix}1&0&0\\0&\cos\theta&-\sin\theta\\0&\sin\theta&\cos\theta\end{pmatrix}.
$$

The rotation about the third axis, which is the circle of dimension two sitting inside dimension three:

$$
R(e_3,\theta)=\begin{pmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{pmatrix}.
$$

The rotation by $\pi$ about $e_1$, which is the diagonal sign matrix of determinant one:

$$
R(e_1,\pi)=\begin{pmatrix}1&0&0\\0&-1&0\\0&0&-1\end{pmatrix}.
$$

The three matrices $R(e_1,\theta_{\mathrm{axr}})$, $R(e_2,\theta_{\mathrm{axr}}')$, $R(e_3,\theta_{\mathrm{axr}}'')$ are the elementary rotations, and the three angles are the Euler angles of the mechanics texts.

### Every Element Has an Axis

**Theorem.** Every $A\in\mathrm{SO}(3)$ fixes a line, that is, there is a unit vector $u$ with $Au=u$.

**Proof.** The characteristic polynomial has real coefficients and odd degree three, so it has a real root $\lambda$. Orthogonality forces every root to have modulus one, so $\lambda=\pm1$. The determinant is the product of the three roots, and the other two are either real and equal or a conjugate pair, so the product of the other two is positive; since $\det A=1$ and the product is $\lambda$ times that positive number, $\lambda=1$. An eigenvector for the eigenvalue $1$ is the axis.

**The axis is the same "odd degree" argument that fails in even dimension.** At $n=4$ the characteristic polynomial has even degree, the real roots can both be $-1$, and there is no fixed line: the matrix $\operatorname{diag}(R(\theta),R(\pi))$ at $\theta\ne0$ has fixed set the origin. This is the first and sharpest difference between the two even and odd rungs.

### The Angle, the Trace and the Classes

On the axis $u$ the matrix acts as the identity, and on the orthogonal plane it acts as a rotation by some angle $\theta$, so every element is a rotation about its axis and the pair $(u,\theta)$ is a coordinate, with the ambiguity $(-u,-\theta)$ giving the same matrix and $u$ fixed while $\theta$ runs over $[0,\pi]$ giving each class once.

**The trace reads the angle.** Taking the trace of the Rodrigues formula and using $\operatorname{tr}\mathrm{ad}_{u}=0$ and $\operatorname{tr}\mathrm{ad}_{u}^{2}=-2$,

$$
\operatorname{tr}R(u,\theta)=1+2\cos\theta,
\qquad
\cos\theta=\frac{\operatorname{tr}A-1}{2}.
$$

The trace therefore lies in $[-1,3]$, and the endpoints are the identity at $\theta=0$ and the half-turns at $\theta=\pi$, where $\operatorname{tr}=-1$.

**Theorem.** Two elements of $\mathrm{SO}(3)$ are conjugate if and only if they have the same trace, that is, the same angle.

**Proof.** The angle is conjugation-invariant, so equal angles give conjugate elements by rotating one axis onto the other. Conversely, if the traces agree then $\cos\theta=\cos\theta'$, and since both angles lie in $[0,\pi]$ they are equal.

The class space is therefore the closed interval $[0,\pi]$: the identity at $\theta=0$, the generic class at each interior angle, and the half-turns at $\theta=\pi$ forming a single class, the class of the reflections-through-a-line of the plane, which in space are half-turns about a line. The class of a half-turn is the real projective plane, a single class with a nontrivial topology; the generic class is a sphere.

### The Double Cover by $\mathrm{SU}(2)$

The group $\mathrm{SU}(2)$ of *Quaternion Rotations and Reflections* is the unit sphere $S^{3}$, being $\{(a,b):|a|^{2}+|b|^{2}=1\}$, and it covers $\mathrm{SO}(3)$ twice. The covering is the adjoint action, and its explicit form is the quaternion formula of the next subsection. Three statements summarise the cover.

**The kernel is $\{\pm\mathrm I_2\}$.** Both signs give the same rotation, because the action is by conjugation and the two signs cancel.

**The cover is onto.** The image of $\mathrm{SU}(2)$ is a compact connected subgroup of $\mathrm{SO}(3)$ of dimension three, hence all of it; equivalently, the derivative is an isomorphism of Lie algebras and the exponential of $\mathrm{SU}(2)$ reaches every rotation.

**The consequence is the topology.** $\mathrm{SO}(3)\cong S^{3}/\{\pm1\}=\mathbb{RP}^{3}$, so $\pi_1(\mathrm{SO}(3))=\mathbb{Z}/2$ and the nontrivial loop is the belt: the path $t\mapsto R(u,2\pi t)$ for $t\in[0,1]$ is a closed loop of rotations that is not contractible, while its lift $t\mapsto\exp(\pi t\,\mathrm{ad}_{u})$ in $\mathrm{SU}(2)$ ends at $-\mathrm I_2$ and is not closed.

### The Quaternion Formula

Let $q=q_0+q_1i+q_2j+q_3k$ be a unit quaternion, identified with the matrix

$$
Q(q)=\begin{pmatrix}q_0+iq_1&q_2+iq_3\\-q_2+iq_3&q_0-iq_1\end{pmatrix}\in\mathrm{SU}(2),
$$

so that $q=\cos(\theta/2)+\sin(\theta/2)u$ with $u$ a unit imaginary quaternion. The rotation attached to $q$ is

$$
R(q)x=qxq^{-1}=qx\bar q,\qquad x\in\mathbb{R}^{3}\subset\mathbb{H},
$$

and in the basis $(i,j,k)$ its matrix is

$$
R(q)=\begin{pmatrix}
q_0^{2}+q_1^{2}-q_2^{2}-q_3^{2}& 2(q_1q_2-q_0q_3)& 2(q_1q_3+q_0q_2)\\
2(q_1q_2+q_0q_3)& q_0^{2}-q_1^{2}+q_2^{2}-q_3^{2}& 2(q_2q_3-q_0q_1)\\
2(q_1q_3-q_0q_2)& 2(q_2q_3+q_0q_1)& q_0^{2}-q_1^{2}-q_2^{2}+q_3^{2}
\end{pmatrix},
$$

which is the Rodrigues formula with $u=(q_1,q_2,q_3)/\sin(\theta/2)$ and $\cos(\theta/2)=q_0$. The verification confirms that $q$ and $-q$ give the same matrix to machine accuracy, and that the map is multiplicative on the quaternion product.

The formula is the dictionary entry between four descriptions of the same rotation: the matrix $A$, the axis-angle pair $(u,\theta)$, the quaternion $q$, and the element $Q(q)$ of $\mathrm{SU}(2)$. The article *Biquaternion Rotations and Lorentz Transformations* extends the dictionary to the Lorentz group, where the same quaternion acting on both sides gives a boost.

### Euler Angles

The three elementary rotations multiply to the general element, and the factorisation is exact up to the usual two-fold ambiguity at the singular points:

$$
R=R(e_3,\alpha)\,R(e_1,\beta)\,R(e_3,\gamma)
=\begin{pmatrix}
\cos\alpha&-\sin\alpha&0\\ \sin\alpha&\cos\alpha&0\\ 0&0&1
\end{pmatrix}
\begin{pmatrix}
1&0&0\\0&\cos\beta&-\sin\beta\\0&\sin\beta&\cos\beta
\end{pmatrix}
\begin{pmatrix}
\cos\gamma&-\sin\gamma&0\\ \sin\gamma&\cos\gamma&0\\ 0&0&1
\end{pmatrix}.
$$

The product is the statement that the three one-parameter subgroups generate, which is the statement that the three adjoints span the algebra, which is the statement $\dim\mathfrak{so}(3)=3$. The singular points are the gimbal lock of the mechanics literature, and they are exactly the points where two of the three axes of the factorisation coincide.

### The Rung as a Projective Unitary Group

The double cover of the previous subsection has a second reading, in the language of the unitary ladder. The kernel is central, so the rung is a quotient:

$$
\mathrm{SO}(3)=\mathrm{PU}(2)=\mathrm{SU}(2)/\{\pm\mathrm I\},
$$

which is the statement that a rotation of space is a unitary matrix of the plane up to a phase. The algebra isomorphism $\mathfrak{so}(3)\cong\mathfrak{su}(2)$ is the identity $B_1=A_1$ of the two diagrams, and it is the first of the two exact meetings of the two ladders; the second is at $n=6$.

**The inclusion in the other direction.** There is also an inclusion $\mathrm{SO}(3)\subset\mathrm{SU}(3)$, obtained by reading $\mathbb{R}^{3}$ as the real part of $\mathbb{C}^{3}$: a real rotation extended complex-linearly is unitary, and its determinant is unchanged. The quotient is five-dimensional,

$$
\dim\mathrm{SU}(3)/\mathrm{SO}(3)=8-3=5,
$$

and it is the space of orthogonal complex structures on $\mathbb{C}^{3}$ that reverse the real structure. So the rung is both a quotient of $\mathrm{SU}(2)$ and a subgroup of $\mathrm{SU}(3)$, and the two statements are different.


### What Dimension Three Cannot Do

Three things are out of reach, and each is the door into dimension four.

**No two independent rotations.** Every element fixes a line, so there is no element that rotates two planes by different angles. In dimension four such elements exist and are the generic case.

**No split of the algebra.** $\mathfrak{so}(3)$ is simple, so nothing splits. The first split is at $n=4$.

**No nontrivial centre.** The only central element is the identity, because $-I$ has determinant $-1$ in odd dimension and therefore is not in the group at all.

## $\mathrm{SO}(4)$: The Exceptional Dimension

### The Hodge Star and the Split of $\Lambda^{2}$

The exterior square of $\mathbb{R}^{4}$ has dimension six, and it is identified with the algebra itself by the map

$$
\Lambda^{2}\mathbb{R}^{4}\longrightarrow\mathfrak{so}(4),
\qquad
u\wedge v\longmapsto \bigl(w\mapsto\langle u,w\rangle v-\langle v,w\rangle u\bigr).
$$

Under this identification the Hodge star $\star$ of *The Hodge Star and the Real Structure of the Exterior Algebra* becomes an involution of $\Lambda^{2}$ with a two-sided eigenvalue structure, and it is computed in the basis $e_1\wedge e_2$, $e_1\wedge e_3$, $e_1\wedge e_4$, $e_2\wedge e_3$, $e_2\wedge e_4$, $e_3\wedge e_4$ by

$$
\star(e_{12})=e_{34},\quad
\star(e_{13})=-e_{24},\quad
\star(e_{14})=e_{23},\quad
\star(e_{23})=e_{14},\quad
\star(e_{24})=-e_{13},\quad
\star(e_{34})=e_{12}.
$$

So $\star^{2}=1$, and the eigenvalues are $+1$ and $-1$, each with multiplicity three. The verification below computes the square, the eigenvalues and the multiplicities and finds $0$ for the defect of the square and the multiset $\{-1,-1,-1,+1,+1,+1\}$.

**The two eigenspaces are ideals.** Write $\Lambda^{2}_{+}$ for the self-dual and $\Lambda^{2}_{-}$ for the anti-self-dual part. Because $\star$ commutes with the action of $\mathrm{SO}(4)$ on two-forms, the action of the group on $\Lambda^{2}$ preserves the split. On the level of the algebra this says something stronger: the two three-dimensional subspaces are closed under the bracket, hence are ideals, and the verification confirms that the commutator of two self-dual elements stays self-dual, the same for the anti-self-dual ones, and that the mixed commutator vanishes.

**Theorem.** $\mathfrak{so}(4)=\mathfrak{so}(3)\oplus\mathfrak{so}(3)$, and each summand has dimension three.

**Proof.** The six-dimensional space is the direct sum of the two three-dimensional eigenspaces of $\star$, and both are closed under the bracket, so both are ideals. Each is three-dimensional with a negative definite Killing form and no invariant line, hence isomorphic to $\mathfrak{so}(3)$.

The self-dual summand is spanned by

$$
X_{+}^{1}=\tfrac12\bigl(X_{12}+X_{34}\bigr),\qquad
X_{+}^{2}=\tfrac12\bigl(X_{13}-X_{24}\bigr),\qquad
X_{+}^{3}=\tfrac12\bigl(X_{14}+X_{23}\bigr),
$$

and the anti-self-dual summand by

$$
X_{-}^{1}=\tfrac12\bigl(X_{12}-X_{34}\bigr),\qquad
X_{-}^{2}=\tfrac12\bigl(X_{13}+X_{24}\bigr),\qquad
X_{-}^{3}=\tfrac12\bigl(X_{14}-X_{23}\bigr),
$$

and each triple satisfies the cross-product brackets, for instance $[X_{+}^{1},X_{+}^{2}]=X_{+}^{3}$.

### The Two Ideals and the Two Isoclinic Families

The split of the algebra corresponds to a split of the group into two three-parameter families, the **left** and the **right** isoclinic rotations. The simplest way to see them is to write

$$
L(q)=\begin{pmatrix}q_0&-q_1&-q_2&-q_3\\ q_1&q_0&-q_3&q_2\\ q_2&q_3&q_0&-q_1\\ q_3&-q_2&q_1&q_0\end{pmatrix},
\qquad
R(p)=\begin{pmatrix}p_0&-p_1&-p_2&-p_3\\ p_1&p_0&p_3&-p_2\\ p_2&-p_3&p_0&p_1\\ p_3&p_2&-p_1&p_0\end{pmatrix},
$$

which are the matrices of multiplication on the left by $q$ and on the right by $p$ on the quaternions $\mathbb{R}^{4}=\mathbb{H}$, written in the basis $(1,i,j,k)$. The left matrices form a group isomorphic to $\mathrm{SU}(2)$, the right matrices another, they commute with each other, and

$$
L(q)^{-1}=L(\bar q),\qquad
R(p)^{-1}=R(\bar p).
$$

Each is a rotation and each is isoclinic: it rotates every plane through the origin by the same angle. The verification confirms that $L(q)$ and $R(p)$ commute for all pairs and that both lie in $\mathrm{SO}(4)$.

**Theorem.** Every $A\in\mathrm{SO}(4)$ is $L(q)R(p)$ for some unit quaternions $q,p$, and the pair is unique up to the simultaneous sign change $(q,p)\mapsto(-q,-p)$.

**Proof.** The map $(q,p)\mapsto L(q)R(p)$ is a homomorphism from $S^{3}\times S^{3}$ into $\mathrm{SO}(4)$, because multiplication in $\mathbb{H}$ is associative. Its derivative at the identity is the map $(u,v)\mapsto \mathrm{ad}_{u_{+}}+\mathrm{ad}_{v_{-}}$ from $\mathfrak{so}(3)\oplus\mathfrak{so}(3)$ into $\mathfrak{so}(4)$, which is an isomorphism because the two summands are complementary. So the image is a six-dimensional subgroup which is both open and closed in the connected group $\mathrm{SO}(4)$, hence all of it. The kernel consists of the pairs with $L(q)R(p)=\mathrm I$, and applying both sides to $1\in\mathbb{H}$ gives $qp=1$, so $p=q^{-1}$; then $L(q)R(q^{-1})$ is conjugation by $q$, which is the identity exactly when $q$ is central in $\mathbb{H}$, that is $q=\pm1$.

The verification confirms each step numerically: the tangent rank of the image is $6$, the product formula reproduces the group law on the quaternion side, the minimum of $\lVert L(q)R(p)-\mathrm I\rVert$ over random pairs is far from zero, and $L(1)R(1)$ and $L(-1)R(-1)$ are both the identity.

So the group is the quotient

$$
\mathrm{SO}(4)\cong \bigl(S^{3}\times S^{3}\bigr)\big/\{\pm(\mathrm I,\mathrm I)\},
$$

the only rung of the ladder that is a quotient of a product of two positive-dimensional groups. This is why the group is not simple and why the split of the algebra is not an accident of the notation.

### The Group Is Not a Product

The group is a quotient of a product, not a product, and the difference is the centre. A product would have a centre of dimension two, generated by two commuting circle factors; the centre of $\mathrm{SO}(4)$ is

$$
Z(\mathrm{SO}(4))=\{\mathrm I,-\mathrm I\},
$$

a group of order two, because a central element must be a scalar matrix and the scalar must satisfy $\lambda^{4}=1$ together with $|\lambda|=1$. So the six dimensions do not decompose as a group: every element is a product of two isoclinic rotations, but the two angles of that product are the half-sum and the half-difference of the two plane angles. Explicitly, with the self-dual and anti-self-dual generators $X_{+}^{1}$ and $X_{-}^{1}$ of the previous subsection,

$$
R(\theta)\oplus R(\theta_{\mathrm{axr}})
=\exp\Bigl(\tfrac{\theta+\theta_{\mathrm{axr}}}{2}X^{1}_{+}+\tfrac{\theta-\theta_{\mathrm{axr}}}{2}X^{1}_{-}\Bigr),
$$

which shows that the two isoclinic "angles" are $(\theta+\theta_{\mathrm{axr}})/2$ and $(\theta-\theta_{\mathrm{axr}})/2$ and that the planes of the two factors are tied to the decomposition of the two-form.

### The Four-Dimensional Matrices of $\mathrm{Spin}(4)$

The universal cover is

$$
\mathrm{Spin}(4)=S^{3}\times S^{3}=\mathrm{SU}(2)\times\mathrm{SU}(2),
$$

with the covering map $(q,p)\mapsto L(q)R(p)$. Three consequences are immediate and all three are special to $n=4$.

**The fundamental group is still $\mathbb{Z}/2$.** The kernel has order two, so the cover is double; the cover is simply connected because a product of spheres of dimension three is simply connected.

**The third homotopy group doubles.** $\pi_{3}(\mathrm{Spin}(4))=\mathbb{Z}\oplus\mathbb{Z}$, one copy for each factor of $\mathrm{SU}(2)$, so $\pi_{3}(\mathrm{SO}(4))=\mathbb{Z}\oplus\mathbb{Z}$ modulo torsion. At $n=3$ and at $n\ge5$ the group is $\mathbb{Z}$.

**The two half-spin representations appear.** The map $\Lambda^{2}$ sends $\mathrm{SO}(4)$ onto $\mathrm{SO}(3)\times\mathrm{SO}(3)$, and the verification confirms that the image of $\Lambda^{2}$ always commutes with $\star$, that for a left multiplication one of the two components is the identity, and for a right multiplication the other is. The four-dimensional spin representations of $\mathrm{Spin}(4)$ are precisely the two factors of this cover.

### The Normal Form and the Two Angles

Every element of $\mathrm{SO}(4)$ is orthogonally conjugate to a block-diagonal matrix with two rotation blocks, and the two angles can be chosen with $\pi\ge\theta_1\ge\theta_2\ge0$ up to the symmetry that exchanges them:

$$
A\ \sim\ \begin{pmatrix}R(\theta_1)&0\\0&R(\theta_2)\end{pmatrix},
\qquad
R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}.
$$

Writing the blocks explicitly at the example values $\theta_1=0.4$ and $\theta_2=0.9$:

$$
A=\begin{pmatrix}
\cos0.4&-\sin0.4&0&0\\
\sin0.4&\cos0.4&0&0\\
0&0&\cos0.9&-\sin0.9\\
0&0&\sin0.9&\cos0.9
\end{pmatrix}.
$$

The two angles are the complete invariant of the class, up to the exchange. Three degenerations matter.

**Equal angles.** $\theta_1=\theta_2$ gives the isoclinic rotations, the three-parameter families $L(q)$ and $R(p)$. The two families meet only at $\pm\mathrm I$.

**One angle zero.** $\theta_2=0$ gives a rotation of a single plane fixing a plane pointwise: the elements with a two-dimensional fixed space. These are the elements with eigenvalue $1$ of multiplicity two.

**Both angles $\pi$.** $\theta_1=\theta_2=\pi$ gives $-\mathrm I$, the only element of the centre besides the identity. Its preimage is not a single logarithm but a rank-two lattice: the antisymmetric matrices $\exp$ sends to $-\mathrm I$ are exactly the diagonal ones in some orthonormal basis with angles $(2k+1)\pi$ and $(2m+1)\pi$, one independent integer for each plane, together with the two ways of assigning the two angles to the two planes.

The trace is $2\cos\theta_1+2\cos\theta_2$ and does not separate the class: the two angles are two numbers and the trace is one. This is the quantitative form of the statement that dimension four has more classes than the trace can see.

### The Centre, the Torus and the Weyl Group

The maximal torus is the group of block-diagonal matrices with two independent rotation blocks,

$$
T^{2}=\Bigl\{\begin{pmatrix}R(\theta_1)&0\\0&R(\theta_2)\end{pmatrix}\Bigr\}\cong S^{1}\times S^{1},
$$

of dimension two, which is the rank $\lfloor 4/2\rfloor=2$. The normaliser of the torus is generated by the torus and by the signed permutations of the four coordinates with an even number of sign changes, and the Weyl group is

$$
W(D_2)=\{\text{signed permutations of }2\text{ pairs with an even sign change}\},
\qquad |W(D_2)|=2^{2-1}\cdot2!=4 .
$$

The four elements are the identity, the exchange of the two blocks, and the two simultaneous sign changes of the pair of angles; they act on the torus by permuting and negating the two angles, which is the symmetry group of the square $(\theta_1,\theta_2)\mapsto(\pm\theta_1,\pm\theta_2)$ with an even number of signs. The quotient $\mathrm{SO}(4)/T^{2}$ is the oriented Grassmannian of two-planes in four-space, which is $S^{2}\times S^{2}$, and the order of the Weyl group is its Euler characteristic:

$$
\chi\bigl(S^{2}\times S^{2}\bigr)=2\cdot2=4=|W(D_2)| .
$$

### The Complex Structures on $\mathbb{R}^{4}$ Are a Sphere

The rung contains $\mathrm U(2)$ with quotient a sphere, and the sphere has a name worth writing. In the basis $(1,i,j,k)$ of $\mathbb{H}$, the left multiplications by the three imaginary units are

$$
L(i)=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},
\qquad
L(j)=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix},
\qquad
L(k)=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix},
$$

each of which is an isoclinic rotation and a complex structure, $L(i)^{2}=L(j)^{2}=L(k)^{2}=-\mathrm I_{4}$. Every unit combination is again a complex structure:

$$
J(a,b,c)=a\,L(i)+b\,L(j)+c\,L(k),
\qquad
a^{2}+b^{2}+c^{2}=1,
\qquad
J(a,b,c)^{2}=-\mathrm I_{4}.
$$

The verification confirms $J^{2}=-\mathrm I$ and $JJ^{\mathsf T}=\mathrm I$ on one hundred random unit triples, with residuals at machine accuracy. So the set of orthogonal complex structures on $\mathbb{R}^{4}$ is the unit sphere of the imaginary quaternions, and it is a quotient of the group:

$$
\mathrm{SO}(4)/\mathrm{U}(2)=S^{2},
\qquad
\dim=6-4=2 .
$$

**Three readings of one sphere.** It is the sphere of complex structures; it is the sphere of purely imaginary unit quaternions, sitting inside the left isoclinic family $L(S^{3})$; and it is $\mathrm{SU}(2)/\mathrm U(1)$. The coincidence is the four-dimensional face of the nesting $\mathrm U(n)\subset\mathrm{SO}(2n)$ recorded in §*The Dictionary with the Special Unitary Groups*, and it is the reason the two isoclinic families of this rung can be labelled by the two ways a complex structure acts, from the left or from the right.


### What Dimension Four Cannot Do

**No simplicity.** The algebra splits, so there are two independent continuous parameters of inner automorphisms and two independent isoclinic families.

**No single angle.** The trace is one number and the class needs two.

**No "every class meets the diagonal form uniquely".** The exchange of the two angles gives the same class twice, which is the Weyl group acting.

**No rigidity of the class space.** The class space is the closed triangle $\{(\theta_1,\theta_2):\pi\ge\theta_1\ge\theta_2\ge0\}$ modulo the exchange on the diagonal, a two-dimensional orbifold, in contrast with the interval at $n=3$.


## $\mathrm{SO}(5)$: The Return of the Axis

### The Normal Form and the Fixed Axis

At $n=5$ the dimension is $10$ and the rank is $2$, so the general element carries two angles and one fixed axis:

$$
A\ \sim\ \operatorname{diag}\bigl(R(\theta_1),R(\theta_2),1\bigr),
\qquad
\pi\ge\theta_1\ge\theta_2\ge0 .
$$

**The axis is forced again, and the reason is the parity.** The characteristic polynomial has odd degree five, so it has a real root; orthogonality puts the root on the unit circle; and the determinant condition forces the real root to be $+1$, by the argument of dimension three. The exception of dimension four does not repeat, and the reason is that a real matrix of odd size always has an axis to spare.

**The class is the pair of angles.** The list $(\theta_1,\theta_2)$ is the complete invariant, by the conjugacy theorem of the general rung, and the class space is the closed triangle $\{\pi\ge\theta_1\ge\theta_2\ge0\}$ with the exchange of the two angles identified. The triangle is the one of dimension four. What changes is the amount of identification, because the Weyl group doubles from $W(D_2)$ of order $4$ to $W(B_2)$ of order $8$ and the single sign change $\theta_2\mapsto-\theta_2$ now belongs to it.

### The Two Isoclinic Families Do Not Survive

At $n=4$ the split of the algebra came from the Hodge star acting on $\Lambda^{2}\mathbb{R}^{4}$, where the star is an endomorphism and an involution. At $n=5$ the star sends $\Lambda^{2}$, of dimension $10$, to $\Lambda^{3}$, also of dimension $10$, and the composite is the identity:

$$
\star_3\,\star_2=\mathrm I_{\Lambda^{2}\mathbb{R}^{5}},
$$

with defect $0$ in the verification. So the star identifies two different spaces and decomposes neither of them. There is no self-dual part of a two-form in five dimensions, and the two isoclinic families of dimension four have no carrier here.

**What this does to the classes.** The isoclinic element with $\theta_1=\theta_2=\theta$ has the angle list $(\theta,\theta)$ and forms a single class for each $\theta$. At $n=4$ the same angle list gives two classes, $L(q)$ and $R(p)$, because a conjugating rotation acts on the two three-spaces of the star separately. The verification makes the distinction visible: the induced action of $L(q)$ is the identity on $\Lambda^{2}_{-}$ and a rotation on $\Lambda^{2}_{+}$, and the induced action of $R(p)$ is the identity on $\Lambda^{2}_{+}$ and a rotation on $\Lambda^{2}_{-}$.

| element | block on $\Lambda^{2}_{+}$ | block on $\Lambda^{2}_{-}$ |
|---|---|---|
| $L(q)$, $q=\cos0.35+\sin0.35\,i$ | $\operatorname{diag}(1,R(0.7))$ | $\mathrm I_3$ |
| $R(p)$, $p=\cos0.6+\sin0.6\,j$ | $\mathrm I_3$ | $\operatorname{diag}(R(1.2),1)$ |

Both are isoclinic rotations of $\mathbb{R}^{4}$, with equal plane angles, and the identity block sits on opposite sides; so no element of $\mathrm{SO}(4)$ conjugates one to the other. At $n=5$ the corresponding statement is empty, because there is no pair of invariant three-spaces to carry the two labels.

### The Algebra Is Simple Again, and It Is $\mathfrak{sp}(2)$

The algebra does not split, and it does not stay merely simple: it acquires a second name. Besides $\mathfrak{so}(5)$, it is $\mathfrak{sp}(2)$, the compact symplectic algebra of rank two, by $B_2\cong C_2$. Both have eight roots and the Gram matrices of the two root systems agree, which the verification already confirms for the pair.

$$
\mathfrak{so}(5)\cong\mathfrak{sp}(2),
\qquad
\mathrm{Spin}(5)=\mathrm{Sp}(2)=\mathrm{USp}(4),
\qquad
\mathrm{SO}(5)=\mathrm{Sp}(2)/\{\pm\mathrm I\}.
$$

**The identification is a cover, not an inclusion.** $\mathrm{Sp}(2)$ acts on $\mathbb{H}^{2}$, of real dimension eight, so it does not sit inside $\mathrm{SO}(5)$. The five-dimensional vector representation of $\mathrm{Spin}(5)$ is the space of traceless Hermitian quaternionic $2\times2$ matrices, of real dimension five, with the action $X\mapsto UXU^{*}$. The two groups differ by the centre, and the centre is $\{\pm\mathrm I\}$ on both sides, so the cover is exactly double.

### The Centre, the Weyl Group and the Involutions

**Centre.** Trivial. An element commuting with every rotation is a scalar $\lambda\mathrm I$ with $\lambda^{5}=1$ and $\lvert\lambda\rvert=1$, so $\lambda=1$; the other scalar, $-\mathrm I$, has determinant $-1$ and is not in the group.

**Weyl group.** $W(B_2)$ of order $8$, the full group of signed permutations of the two angles:

$$
W(B_2)=(\mathbb{Z}/2)^{2}\rtimes S_2,
\qquad
\lvert W(B_2)\rvert=2^{2}\cdot2!=8 .
$$

The verification enumerates the signed permutations and confirms the count against the formula.

**Involutions.** Three classes, with fixed space of dimension $5$, $3$ and $1$:

$$
\mathrm I,
\qquad
\operatorname{diag}(1,1,1,-1,-1),
\qquad
\operatorname{diag}(1,-1,-1,-1,-1).
$$

The count is $\lfloor5/2\rfloor+1=3$, and the two nontrivial ones are a half-turn in one plane and a double half-turn, the second being the flip of a four-space.

### The Topology and the Two Quotients

The fundamental group is $\mathbb{Z}/2$ from $n=3$ on, so it is $\mathbb{Z}/2$ here; the third homotopy group is $\mathbb{Z}$, the stable value for $n\ge5$; and the cover is $\mathrm{Sp}(2)$, which is simply connected.

**Two quotients of the rung are named.**

$$
\mathrm{SO}(5)/\mathrm{SO}(4)=S^{4},
\qquad
\dim=10-6=4,
$$

$$
\mathrm{SO}(5)/\mathrm{U}(2)=\mathbb{CP}^{3},
\qquad
\dim=10-4=6 .
$$

The first is the transitivity on the sphere, the same statement as at every rung. The second is the space of orthogonal complex structures on $\mathbb{R}^{5}$ that leave a chosen line out, and it is the twistor space of $S^{4}$: the fibration $\mathbb{CP}^{3}\to S^{4}$ has fibre $\mathbb{CP}^{1}=S^{2}$, and $2+4=6$. The identification $\mathrm{U}(2)\subset\mathrm{SO}(5)$ is the one through $\mathbb{C}^{2}\oplus\mathbb{R}$, and the verification confirms its dimension as the nullspace of the equations $XJ=JX$ on the antisymmetric matrices.

### What Dimension Five Cannot Do

**No trace classification.** Two angles and one trace, so the trace cannot separate the classes; $\operatorname{tr}A=1+2\cos\theta_1+2\cos\theta_2$, and the pair $(\theta_1,\theta_2)$ is not recoverable from it.

**No Pfaffian.** The algebra is odd-dimensional, and the polynomial of even size has no home here.

**No split of the algebra.** Simplicity has returned at $n=5$ and does not leave again; the split at four is the only one on the ladder.

**No distinction between the isoclinic families.** The two families of dimension four are one family here, and that is a loss of structure rather than a gain.

## $\mathrm{SO}(6)$: The Last Accidental Isomorphism

### The Normal Form and the Three Angles

At $n=6$ the dimension is $15$ and the rank is $3$, and the element is three independent rotations:

$$
A\ \sim\ \operatorname{diag}\bigl(R(\theta_1),R(\theta_2),R(\theta_3)\bigr),
\qquad
\pi\ge\theta_1\ge\theta_2\ge\theta_3\ge0 .
$$

There is no fixed axis, because the dimension is even. The Weyl group is $W(D_3)$, of order $2^{3-1}\cdot3!=24$, acting by permutations of the three angles together with an even number of sign changes. It is isomorphic to $S_4$, and the class space is the tetrahedral chamber modulo that group.

### The Isomorphism $\mathfrak{so}(6)\cong\mathfrak{su}(4)$

The root systems $D_3$ and $A_3$ both have twelve roots, and the verification matches them, Gram matrix against Gram matrix. The consequence at the level of groups is sharper than the algebra statement, and it is the one fact that ties this rung to the unitary ladder:

$$
\mathrm{Spin}(6)=\mathrm{SU}(4),
\qquad
\mathrm{SO}(6)=\mathrm{SU}(4)/\{\pm\mathrm I\}.
$$

**The centre carries the difference.** $\mathrm{SU}(4)$ has centre $\mathbb{Z}/4$, and the kernel of the covering is $\{\pm\mathrm I\}$, of order two, so the image of the centre in $\mathrm{SO}(6)$ is $\mathbb{Z}/2$, which is the centre $\{\pm\mathrm I\}$ of the rung. Two of the four central elements of $\mathrm{SU}(4)$ give the identity rotation.

**Why this is the last one.** $\dim\mathfrak{so}(6)=15=\dim\mathfrak{su}(4)$ is a coincidence of the two formulas $n(n-1)/2$ and $m^{2}-1$ at the pair $(6,4)$, and the pattern stops: $21+1=22$ and $28+1=29$ are not squares, so no unitary algebra has the dimension of $\mathfrak{so}(7)$ or of $\mathfrak{so}(8)$. The only other meeting of the two ladders is at $n=3$, where $\mathfrak{so}(3)\cong\mathfrak{su}(2)$; that is $B_1=A_1$, and it is a cover at the level of groups as well. So the two ladders have exactly two exact meetings, at $n=3$ and at $n=6$, and the dictionary between them is exact at those two rungs and at no other.

### The Complex Structure on Three-Forms

At $n=6$ the middle degree is three, so the star is an endomorphism of $\Lambda^{3}\mathbb{R}^{6}$, of dimension $20$, and its square is $-1$:

$$
\star^{2}=(-1)^{3\cdot3}\,\mathrm I=-\mathrm I_{20},
$$

with defect $0$ in the verification. The star is therefore an orthogonal complex structure on the twenty three-forms, and the complexified space splits into the $\pm i$ eigenspaces of complex dimension $10$ each. Nothing real splits.

**The three middle degrees, side by side.** The behaviour of the star at the middle degree is the invariant that decides whether a rung has a real decomposition of its forms, and the ladder records three cases:

| $n$ | the form | dimension | $\star^{2}$ | what the star does |
|---|---|---|---|---|
| $4$ | $\Lambda^{2}$ | $6$ | $+1$ | splits $3+3$, the two isoclinic families |
| $6$ | $\Lambda^{3}$ | $20$ | $-1$ | a complex structure, no real split |
| $8$ | $\Lambda^{4}$ | $70$ | $+1$ | splits $35+35$ |

### $\mathrm{U}(3)$ inside $\mathrm{SO}(6)$ and the Quotient $\mathbb{CP}^{3}$

The rung contains a unitary group in the standard way. Let $J=\operatorname{diag}(J_2,J_2,J_2)$ be the complex structure of $\mathbb{C}^{3}$ read on $\mathbb{R}^{6}$; then

$$
\mathfrak{u}(3)=\{X\in\mathfrak{so}(6):XJ=JX\},
\qquad
\dim\mathfrak{u}(3)=9,
$$

which the verification confirms as the nullspace dimension of the equations $XJ=JX$ on the fifteen antisymmetric matrices. The quotient is the space of orthogonal complex structures on $\mathbb{R}^{6}$:

$$
\mathrm{SO}(6)/\mathrm{U}(3)=\mathrm{SU}(4)/S\bigl(\mathrm{U}(3)\times\mathrm{U}(1)\bigr)=\mathbb{CP}^{3},
\qquad
\dim=15-9=6 .
$$

The second equality uses the isomorphism of this rung: a complex line in $\mathbb{C}^{4}$ has stabiliser $S(\mathrm{U}(3)\times\mathrm{U}(1))$ in $\mathrm{SU}(4)$, and the orbit is the projective space. So dimension five and dimension six share their quotient $\mathbb{CP}^{3}$, and the sharing is the visible trace of $\mathrm{Spin}(5)\subset\mathrm{Spin}(6)$.

### What Dimension Six Cannot Do

**No triality.** The symmetry of order three among the three eight-dimensional representations belongs to $n=8$ and to no other rung.

**No trace classification.** Three angles and one trace.

**No content in the Pfaffian.** The polynomial exists, because the dimension is even, but it is one invariant on a fifteen-dimensional algebra and it separates nothing of the class data.

**No purely orthogonal answer.** The isomorphism with $\mathfrak{su}(4)$ means that a question asked in orthogonal language can have an answer that only the unitary language makes visible, and the reader has to know which language the answer is in.

## $\mathrm{SO}(7)$: The First Non-Simply-Laced Rung

### The Normal Form

At $n=7$ the dimension is $21$ and the rank is $3$. The element is three rotations plus a fixed axis:

$$
A\ \sim\ \operatorname{diag}\bigl(R(\theta_1),R(\theta_2),R(\theta_3),1\bigr),
\qquad
\pi\ge\theta_1\ge\theta_2\ge\theta_3\ge0 .
$$

The axis is forced by the odd dimension, as at $n=3$ and $n=5$. The Weyl group is $W(B_3)$ of order $2^{3}\cdot3!=48$, and the roots number $18$.

### The Diagram Has Two Root Lengths

$B_3$ is the first diagram on the ladder that is not simply laced and has no partner of its own shape. $B_2$ was self-dual, $C_2$ under another name; $D_3$ was $A_3$; $B_3$ is dual to $C_3$, which is not on this ladder at all. So from $n=7$ on the algebra of the rung is not isomorphic to any neighbouring algebra of the classical list, and the accidents stop.

| $n$ | diagram | roots | lengths | $\lvert W\rvert$ |
|---|---|---|---|---|
| $5$ | $B_2=C_2$ | $8$ | two, self-dual | $8$ |
| $6$ | $D_3=A_3$ | $12$ | one | $24$ |
| $7$ | $B_3$ | $18$ | two | $48$ |
| $8$ | $D_4$ | $24$ | one | $192$ |

### $G_2$ inside $\mathrm{SO}(7)$

There is an exceptional group inside the rung, and it is the stabiliser of a three-form. On $\mathbb{R}^{7}$ with the basis $e_1,\dots,e_7$ put

$$
\digamma_{\mathrm{g2f}}=e_{123}+e_{145}+e_{167}+e_{246}-e_{257}-e_{347}-e_{356},
$$

where $e_{ijk}=e_i\wedge e_j\wedge e_k$. Then

$$
G_2=\operatorname{Stab}_{\mathrm{GL}(7)}(\digamma_{\mathrm{g2f}}),
\qquad
\dim G_2=14,
\qquad
G_2\subset\mathrm{SO}(7).
$$

**The verification.** The Leibniz condition on a matrix $X$, that the derivation $X\cdot\digamma_{\mathrm{g2f}}$ vanish on every triple, is a linear system of $105$ equations in the $49$ entries of $X$. Its rank is $35$, so the stabiliser has dimension $49-35=14$, and the seven basis solutions are antisymmetric, with residual $5\times10^{-16}$. The inclusion $G_2\subset\mathrm{SO}(7)$ is therefore not an extra hypothesis: it follows from the form, because the stabiliser of a generic three-form is automatically orthogonal for the metric the form determines.

**The quotient.** The action of $G_2$ on the unit sphere is transitive with stabiliser $\mathrm{SU}(3)$, so

$$
S^{6}=G_{2}/\mathrm{SU}(3),
\qquad
\dim=14-8=6,
$$

and the same count appears as $21-14=7$ for $\mathrm{SO}(7)/G_{2}=S^{6}$. The rung carries the smallest of the exceptional groups, and it carries it as a stabiliser, which is the sense in which $G_2$ belongs to the orthogonal ladder rather than beside it.

### The Trap: $\mathfrak{so}(7)$ Is Not $\mathfrak{sp}(3)$

Two algebras of dimension $21$, rank $3$ and eighteen roots exist, and they are not isomorphic. The counting invariants agree, so a proof of non-isomorphism has to use something else, and two such invariants are at hand.

**The root lattice.** The lattice spanned by the roots of $B_3$ is the cubic lattice $\mathbb{Z}^{3}$, of index $1$ in $\mathbb{Z}^{3}$. The lattice spanned by the roots of $C_3$ is the sublattice of integer vectors of even coordinate sum, of index $2$. The verification computes both indices as the gcd of the $3\times3$ minors of the generating sets and finds $1$ against $2$.

**The centre.** $\mathrm{SO}(7)$ has trivial centre, since $-\mathrm I$ has determinant $-1$; $\mathrm{Sp}(3)$ has centre $\{\pm\mathrm I\}$. A group isomorphism would carry one centre onto the other.

So dimension, rank and the number of roots do not determine a simple algebra, and the rung is the first place on the ladder where that has to be said.

### The Centre, the Involutions and the Topology

The centre is trivial. The involutions form four classes, with fixed space of dimension $7$, $5$, $3$ and $1$. The fundamental group is $\mathbb{Z}/2$, the cover is $\mathrm{Spin}(7)$, which is simply connected with centre $\mathbb{Z}/2$, and $\pi_3=\mathbb{Z}$.

### What Dimension Seven Cannot Do

**No unitary partner at all.** There is no $m$ with $m^{2}-1=21$, because $22$ is not a square. The rung is orthogonal only.

**No Pfaffian.** Odd dimension, as at $n=1,3,5$.

**No complex structure from the star.** The star sends $\Lambda^{3}$ to $\Lambda^{4}$, both of dimension $35$, and the composite is the identity, which the verification confirms with defect $0$. A complex structure needs an endomorphism, and the star is not one at an odd rung.

## $\mathrm{SO}(8)$: Triality

### The Normal Form

At $n=8$ the dimension is $28$ and the rank is $4$, with four independent angles:

$$
A\ \sim\ \operatorname{diag}\bigl(R(\theta_1),R(\theta_2),R(\theta_3),R(\theta_4)\bigr),
\qquad
\pi\ge\theta_1\ge\theta_2\ge\theta_3\ge\theta_4\ge0 .
$$

The Weyl group is $W(D_4)$ of order $2^{4-1}\cdot4!=192$, the roots number $24$, and the class space is the four-dimensional chamber modulo the permutations with an even number of sign changes.

### The Four-Form and the Split of $\Lambda^{4}$

The middle degree is four, so the star is an involution of $\Lambda^{4}\mathbb{R}^{8}$, of dimension $70$:

$$
\star^{2}=+1,
\qquad
\dim\Lambda^{4}_{+}=\dim\Lambda^{4}_{-}=35,
$$

with eigenvalues $+1$ and $-1$, thirty-five each, in the verification.

**This split is not a split of the algebra.** At $n=4$ the split of the six two-forms was also the split of the algebra, because the two spaces met in dimension three and the algebra was six-dimensional. At $n=8$ the two halves are thirty-five-dimensional and the algebra is twenty-eight-dimensional, so the split of the forms and the structure of the group have nothing to do with each other. The adjoint is $\Lambda^{2}\mathbb{R}^{8}$, of dimension $28$, and the star sends it to $\Lambda^{6}$ instead of splitting it, so the algebra stays simple. The exception of dimension four remains the only one.

### Triality, and Which Automorphisms Descend

The rung has three inequivalent real representations of dimension eight: the vector $8_v$, and the two half-spinors $8_s$ and $8_c$. The complex spinor of the rung has dimension $2^{4}=16$, chirality halves it, and the two halves are the half-spinors. Then

$$
\operatorname{Out}(\mathfrak{so}(8))=S_3,
\qquad
\operatorname{Out}(\mathrm{Spin}(8))=S_3,
$$

and the three eight-dimensional representations are permuted by that $S_3$. This is triality, and it occurs at no other rung.

**Where the $S_3$ comes from.** The centre of $\mathrm{Spin}(8)$ is $\mathbb{Z}/2\times\mathbb{Z}/2$, so it has three nonzero elements, and the group $\mathrm{GL}(2,\mathbb{F}_2)$ of automorphisms of the centre is isomorphic to $S_3$. Triality is that action. It permutes the three nontrivial central elements exactly as it permutes $8_v$, $8_s$, $8_c$.

**Why it does not descend to $\mathrm{SO}(8)$.** The kernel of the covering is $\{\pm\mathrm I\}$, one of the three nonzero central elements. An automorphism of $\mathrm{Spin}(8)$ passes to the quotient exactly when it preserves that kernel, and the stabiliser of a point in the $S_3$ action on three objects has order two. Hence

$$
\operatorname{Out}(\mathrm{SO}(8))=\mathbb{Z}/2,
\qquad
\operatorname{Out}(\mathrm{Spin}(8))=S_3,
$$

and no automorphism of $\mathrm{SO}(8)$ carries the vector representation to a half-spinor. The two halves $8_s$ and $8_c$ are exchanged, the vector is fixed, and the third of the three permutations is lost in the quotient.

**What the reader should take from it.** A statement about $\mathrm{SO}(8)$ is not a statement about its spin cover, because the cover has six times as many outer automorphisms. The rung is the only one on the ladder where the two automorphism groups differ in this way.

### No Unitary Partner, and the Quotient by $\mathrm{U}(4)$

There is no $m$ with $m^{2}-1=28$, because $29$ is not a square. The rung is orthogonal only, as at $n=7$. It does contain a unitary group, in the standard way:

$$
\mathrm{U}(4)\subset\mathrm{SO}(8),
\qquad
\dim\mathfrak{u}(4)=16,
\qquad
\dim\mathrm{SO}(8)/\mathrm{U}(4)=28-16=12 ,
$$

which the verification confirms as the nullspace dimension of $XJ=JX$ on the antisymmetric matrices, sixteen for $n=8$ against four and nine at $n=4$ and $n=6$.

### The Centre, the Involutions and the Topology

The centre is $\{\pm\mathrm I\}$, of order two. The involutions form five classes, with fixed space of dimension $8$, $6$, $4$, $2$ and $0$, the last being $-\mathrm I$. The fundamental group is $\mathbb{Z}/2$, the cover is $\mathrm{Spin}(8)$, which is simply connected with centre $\mathbb{Z}/2\times\mathbb{Z}/2$, and $\pi_3=\mathbb{Z}$.

### What Dimension Eight Cannot Do

**No single spinor.** Three inequivalent eights, so "the" spinor of the rung is a choice among three, and triality is the statement that no choice is canonical.

**No unitary partner.** $29$ is not a square.

**No order-three symmetry anywhere else.** $D_4$ is the only diagram on the ladder whose symmetry group has order three, and the symmetry exists as an automorphism of the group rather than as conjugation.

## $\mathrm{SO}(n)$: The General Rung

### Rank, Torus and Normal Form

The **rank** is the dimension of a maximal torus, and it is the number of independent blocks in the block-diagonal normal form:

$$
\operatorname{rank}\mathrm{SO}(n)=\Bigl\lfloor\frac{n}{2}\Bigr\rfloor .
$$

**Theorem.** Every $A\in\mathrm{SO}(n)$ is orthogonally conjugate to the block-diagonal matrix

$$
A\ \sim\
\operatorname{diag}\bigl(R(\theta_1),\dots,R(\theta_r)\bigr)
\qquad\bigl(n=2r\bigr),
$$

$$
A\ \sim\
\operatorname{diag}\bigl(R(\theta_1),\dots,R(\theta_r),1\bigr)
\qquad\bigl(n=2r+1\bigr),
$$

with $R(\theta)$ the rotation block of dimension two and $\pi\ge\theta_1\ge\dots\ge\theta_r\ge0$. The list of angles is the complete invariant of the orthogonal conjugacy class, up to the exchange of equal angles.

**Proof.** The matrix is normal, so it is unitarily diagonalisable, and orthogonality puts every eigenvalue on the unit circle. The real eigenvalues are $\pm1$. Each conjugate pair $e^{\pm i\theta}$ with $0<\theta<\pi$ spans a real two-plane on which $A$ acts as $R(\theta)$; the eigenvalue $+1$ contributes a line fixed by $A$; the eigenvalue $-1$ occurs with even multiplicity, since $\det A=1$ and every conjugate pair contributes a positive factor, so the $-1$ eigenvalues pair up into rotation blocks with angle $\pi$, which are the $R(\pi)$ blocks of the list. Grouping the angles and ordering them gives the displayed form. The angles are conjugation-invariant, and two matrices with the same list are conjugate because each is conjugate to the same block-diagonal matrix.

The maximal torus is obtained by letting all the angles vary, and it has dimension $r$:

$$
T^{r}=\bigl\{R(\theta_1)\oplus\dots\oplus R(\theta_r)\bigr\}\cong (S^{1})^{r}
\quad\bigl(n=2r\bigr),
$$

with a last coordinate fixed to $1$ in odd dimension. In dimension one the torus is trivial, in dimension two it is the whole group, in dimension three one circle of rotations about a fixed axis, and in dimension four a two-torus. The only rung where the torus is the whole group is $n=2$.

**Explicit matrices at $n=3$ and $n=4$, in the normal form.** At $n=3$ with $\theta_1=0.4$:

$$
A_3=\begin{pmatrix}\cos0.4&-\sin0.4&0\\ \sin0.4&\cos0.4&0\\ 0&0&1\end{pmatrix}.
$$

At $n=4$ with $\theta_1=0.4$, $\theta_2=1.2$:

$$
A_4=\begin{pmatrix}
\cos0.4&-\sin0.4&0&0\\
\sin0.4&\cos0.4&0&0\\
0&0&\cos1.2&-\sin1.2\\
0&0&\sin1.2&\cos1.2
\end{pmatrix}.
$$

At $n=5$ with the same two angles and a trailing one:

$$
A_5=\begin{pmatrix}
\cos0.4&-\sin0.4&0&0&0\\
\sin0.4&\cos0.4&0&0&0\\
0&0&\cos1.2&-\sin1.2&0\\
0&0&\sin1.2&\cos1.2&0\\
0&0&0&0&1
\end{pmatrix}.
$$

The three matrices are the same object with a $1$ appended when $n$ is odd, and that appended $1$ is the fixed line which the axis theorem of dimension three produces for free at $n=3$.

### The Weyl Group

The normaliser of the torus modulo the torus is the Weyl group, and it acts on the angles by permuting them and changing their signs. The two parities give the two classical families.

At $n=2r+1$ the Weyl group is the full group of signed permutations of $r$ coordinates:

$$
W(B_r)=(\mathbb{Z}/2)^{r}\rtimes S_r,
\qquad |W(B_r)|=2^{r}\,r! .
$$

At $n=2r$ the sign change must be even in number, because an odd number of sign changes would have determinant $-1$ and so would not be an element of the special group:

$$
W(D_r)=\{\text{signed permutations with an even number of signs}\},
\qquad |W(D_r)|=2^{r-1}\,r! .
$$

The verification below enumerates the signed permutations and confirms the counts $2,8,48,384,3840$ for $B_r$ and $1,4,24,192,1920$ for $D_r$ at $r=1,\dots,5$, against the formulas.

The action on the angles is the action on the torus, and the quotient $\mathrm{SO}(n)/T^{r}$ is the flag variety of the group, whose Euler characteristic equals the order of the Weyl group. At $n=3$ the quotient is $S^{2}$ with characteristic two and $|W(B_1)|=2$; at $n=4$ it is $S^{2}\times S^{2}$ with characteristic four and $|W(D_2)|=4$; at $n=5$ it is the flag variety of full flags in five-space, with characteristic $8=|W(B_2)|$.

### The Centre and the Simplicity

**Proposition.** $Z(\mathrm{SO}(n))=\{\mathrm I\}$ for odd $n$ and $Z(\mathrm{SO}(n))=\{\pm\mathrm I\}$ for even $n$.

**Proof.** A central element commutes with every rotation, in particular with the rotations in every coordinate plane; commuting with $R(\theta)$ in the plane $(i,j)$ for $\theta\notin\{0,\pi\}$ forces the two coordinates to be treated identically, and comparing all planes forces the matrix to be a scalar $\lambda\mathrm I$. Orthogonality gives $|\lambda|=1$ and the determinant gives $\lambda^{n}=1$. So $\lambda=\pm1$ and $-\mathrm I$ is in the group exactly when $n$ is even.

The verification confirms the linear form of the statement: the space of matrices commuting with twenty random elements has real dimension one, the scalars, in dimensions three, four and five; and it confirms that $\det(-\mathrm I)=(-1)^{n}$.

**Simplicity.** $\mathrm{SO}(n)$ is simple for $n\ge3$ with $n\ne4$. The algebra $\mathfrak{so}(n)$ is simple in the same range, its Killing form is negative definite, and the group is connected with a centre of order at most two, so the adjoint group is simple and the group is a quotient of its simply connected cover by a central subgroup. At $n=4$ the algebra splits and the group fails; at $n=2$ the algebra is a line.

**The one exceptional isomorphism of the ladder.** Besides the accidental isomorphisms of small rank, recorded in the article *The Low-Dimensional Spin Groups and the Exceptional Isomorphisms with Inner Conjugation*, two concern this ladder directly:

$$
\mathfrak{so}(5)\cong\mathfrak{sp}(2),
\qquad
\mathfrak{so}(6)\cong\mathfrak{su}(4),
$$

which are the root system identities $B_2\cong C_2$ and $D_3\cong A_3$. The verification confirms both by matching the root systems: the eight roots of $B_2$ against the eight of $C_2$, and the twelve roots of $D_3$ against the twelve of $A_3$, with the Gram matrices matching; it also confirms that the pattern stops, since $D_4$ has twenty-four roots and $A_4$ has twenty.

### The Conjugacy Theorem

Two elements of $\mathrm{SO}(n)$ can be conjugate inside $\mathrm{O}(n)$ without being conjugate inside $\mathrm{SO}(n)$, because the conjugating isometry might be orientation-reversing. The criterion is exact and it is the central structural theorem of the ladder.

**Theorem.** Let $A,B\in\mathrm{SO}(n)$ be conjugate in $\mathrm{O}(n)$. Then they are conjugate in $\mathrm{SO}(n)$ if and only if $A$ has an eigenvalue $+1$ or an eigenvalue $-1$.

**Proof of the easy direction.** Suppose $gAg^{-1}=B$ with $\det g=-1$ and suppose $A$ has an eigenvalue $\varepsilon=\pm1$ with eigenvector $u$. The reflection $h$ in the line $\mathbb{R}u$, written $h=\mathrm I-2uu^{\mathsf T}$, commutes with $A$, because $A$ preserves the line and acts on it as $\pm1$. Then $gh$ also conjugates $A$ to $B$, and $\det(gh)=(-1)(-1)=1$.

**Proof of the hard direction.** Suppose two conjugators exist, $g$ with determinant $+1$ and $h$ with determinant $-1$. Then $c=g^{-1}h$ commutes with $A$ and has determinant $-1$. Suppose, for contradiction, that $A$ has no eigenvalue $\pm1$. Then $n$ is even and the spectrum consists of pairs $e^{\pm i\theta_{j}}$ with $0<\theta_{j}<\pi$. Put $J=p(A)$ where $p$ is the polynomial with $p(e^{\pm i\theta_{j}})=\pm i$; the matrix $J$ is real, satisfies $J^{2}=-\mathrm I$, and commutes with $A$. Since $c$ commutes with $A$, it commutes with $J$, so it is complex-linear for the complex structure $J$, and on each $J$-stable two-plane its real determinant is the squared modulus of a nonzero complex number, hence positive. The product over the planes is then $+1$, contradicting $\det c=-1$. So $A$ has an eigenvalue $\pm1$.

**Corollary (the counting consequence).** The $\mathrm{O}(n)$-class of $A$ splits into two $\mathrm{SO}(n)$-classes exactly when the spectrum of $A$ avoids $\pm1$. In dimension two the class of $R(\theta)$ splits for every $\theta\notin\{0,\pi\}$, so $R(\theta)$ and $R(-\theta)$ are not conjugate in $\mathrm{SO}(2)$ even though they are conjugate by a reflection; this is the statement that the circle has two orientations. In dimension three no class splits, because every element is an axis rotation and therefore has eigenvalue $1$. In dimension four the classes with one angle zero do not split, while the classes with both angles in $(0,\pi)$ do: the verification finds that a generic element conjugated by a determinant-minus-one isometry is never $\mathrm{SO}(4)$-conjugate to the original ($0$ of $100$), while the corresponding count with an eigenvalue $1$ is $100$ of $100$.

**A table at $n=4$.** Three pairs, with the answer of the criterion:

| $A$ | $B$ | spectrum has $\pm1$? | conjugate in $\mathrm{SO}(4)$? |
|---|---|---|---|
| $\operatorname{diag}(R(.4),R(.9))$ | $\operatorname{diag}(R(.4),R(-.9))$ | no | no |
| $\operatorname{diag}(R(.4),R(.9))$ | $\operatorname{diag}(R(-.4),R(-.9))$ | no | yes |
| $\operatorname{diag}(R(.4),\mathrm I_2)$ | $\operatorname{diag}(R(-.4),\mathrm I_2)$ | yes | yes |

The middle row is the pair that the criterion allows and the naive "flip every angle" reasoning also allows; the first row is the pair it forbids, because flipping one angle and not the other is an odd number of sign changes and therefore needs a reflection.

### The Involutions

An involution is an element with $A^{2}=\mathrm I$. Its eigenvalues are $\pm1$, its fixed space is $\ker(A-\mathrm I)$, and the orthogonal complement is $\ker(A+\mathrm I)$, on which $A$ acts as $-\mathrm I$, so the dimension of the second space is even (it is a sum of rotation blocks with angle $\pi$).

**Proposition.** The number of conjugacy classes of involutions in $\mathrm{SO}(n)$ is $\lfloor n/2\rfloor+1$, indexed by the dimension $d$ of the fixed space, with $d\equiv n\pmod 2$.

**Proof.** An involution is determined up to orthogonal conjugacy by $d=\dim\ker(A-\mathrm I)$, with $n-d$ even. By the conjugacy theorem no class splits, because every involution has eigenvalue $1$ (when $d>0$) or eigenvalue $-1$ (when $d<n$), and the two extreme cases $d=n$ and $d=0$ are the identity and $-\mathrm I$, the second existing only for even $n$. The allowed values are $d=n,n-2,\dots$, which is $\lfloor n/2\rfloor+1$ values.

**The explicit matrices.** The representatives are the diagonal matrices with $d$ entries $+1$ and $n-d$ entries $-1$, all of determinant $(-1)^{n-d}=1$:

$$
A_{n,d}=\operatorname{diag}(\underbrace{1,\dots,1}_{d},\underbrace{-1,\dots,-1}_{n-d}).
$$

At $n=3$ there are two classes, $A_{3,3}=\mathrm I$ and $A_{3,1}=\operatorname{diag}(1,-1,-1)$, the second being the half-turns. At $n=4$ there are three, $\mathrm I$, $\operatorname{diag}(1,1,-1,-1)$ and $-\mathrm I$. At $n=2$ there are two, $\mathrm I$ and $-\mathrm I$. The verification tabulates the allowed fixed dimensions and the determinant at $n=1,\dots,7$ and confirms both the count and the determinant.

### The Exponential Is Onto

The proposition of the second section is worth restating as a rung-level fact, because it is false for the complex group in a different way and false for $\mathrm{SL}_n(\mathbb{R})$ in the same way.

**Theorem.** $\exp:\mathfrak{so}(n)\to\mathrm{SO}(n)$ is surjective.

**Proof.** See the second section: build the log block by block. The verification runs the construction on one hundred random elements with $n$ from two to six and closes the residual at $5\times10^{-15}$.

**Two consequences.** First, every element of $\mathrm{SO}(n)$ has a square root in the group, since $\exp(X/2)^{2}=\exp(X)$; the verification confirms it on eighty random elements by squaring the half-angle matrix. Second, the group is generated by one-parameter subgroups, so every element is a product of exponentials, and in fact a single exponential suffices.

**What surjectivity does not give.** The exponential is not injective, and the failure is exactly the lattice of periods: at $n=2$ the kernel is $2\pi\mathbb{Z}J$; at $n=4$ the element $-\mathrm I$ has a three-dimensional lattice of preimages; and in general the preimage of a generic element is a lattice of rank equal to the number of rotation blocks whose angle is $0$ or $\pi$. So the group is covered by the algebra, but not diffeomorphic to it.

**Contrast with $\mathrm{SL}_n(\mathbb{R})$.** In the special linear group the eigenvalues are not confined to the unit circle, so a matrix with a negative real eigenvalue has no real logarithm, and the exponential is not onto. The compactness of $\mathrm{SO}(n)$ is exactly what makes the exponential onto here, and the same phenomenon is the reason the complex group of the companion article behaves differently again.

### Reflections and the Cartan–Dieudonné Count

**Theorem (Cartan–Dieudonné, special case).** Every $A\in\mathrm{SO}(n)$ is a product of at most $n$ reflections, and the number of reflections in any such product is even.

**Proof.** The construction is the Householder elimination: find a reflection sending the first column of $A$ to the first basis vector, apply it, and continue on the block of size $n-1$; after at most $n-1$ steps the matrix is diagonal with entries $\pm1$, and the diagonal part is a product of as many reflections as it has $-1$ entries. The total parity is even because the determinant of a reflection is $-1$ and the determinant of $A$ is $1$.

**The small cases.** At $n=1$ the empty product is the identity, zero reflections. At $n=2$ every rotation is the product of exactly two reflections, $R(2\digamma_{\mathrm{g2f}})=\sigma_{\digamma_{\mathrm{g2f}}}\sigma_{0}$, where $\sigma_{\digamma_{\mathrm{g2f}}}$ is the reflection in the line at angle $\digamma_{\mathrm{g2f}}$. At $n=3$ every rotation is the product of two half-turns about perpendicular axes, which is the composition theorem of the mechanics texts. The verification builds the factorisation for twenty random elements at $n=2,\dots,5$ and finds exactly two factors at $n=2$ and $n=3$, four at $n=4$ and $n=5$, always even, and reconstructs the matrix to machine accuracy.

**The minimal count is not the theorem.** For a given element the minimal number of reflections can be smaller; the general lower bound is the codimension of the fixed space, and the even-parity constraint in $\mathrm{SO}(n)$ is the only obstruction beyond it.

### The Pfaffian in Even Dimension

On the antisymmetric matrices of even size there is a polynomial whose square is the determinant, and it is the invariant that replaces the determinant on the algebra.

**Proposition.** For anti-Hermitian $K$ of size $2r$ there is a polynomial $\operatorname{Pf}$ with

$$
\operatorname{Pf}(K)^{2}=\det K,
\qquad
\operatorname{Pf}(AKA^{\mathsf T})=\det(A)\operatorname{Pf}(K).
$$

At $r=2$ the polynomial is written out:

$$
\operatorname{Pf}\begin{pmatrix}0&k_{12}&k_{13}&k_{14}\\ -k_{12}&0&k_{23}&k_{24}\\ -k_{13}&-k_{23}&0&k_{34}\\ -k_{14}&-k_{24}&-k_{34}&0\end{pmatrix}
=k_{12}k_{34}-k_{13}k_{24}+k_{14}k_{23}.
$$

The verification computes the Pfaffian by the recursive expansion and checks the identity $\det K=\operatorname{Pf}(K)^{2}$ at sizes two, four and six, with residuals at $10^{-15}$.

**Why it belongs to this ladder.** The Pfaffian is the invariant that detects the connected components of the space of antisymmetric matrices with a given rank, and it is the reason the real logarithms of a rotation can be normalised: on each rotation block the angle is only defined up to sign, and the Pfaffian of the corresponding $2\times2$ block is the sine of that angle, which flips sign with the angle. The complex article uses the same polynomial for the same reason.

### Topology

The topology of the ladder is unusually well understood, and four statements cover it.

**Connectedness and components.** $\mathrm{SO}(n)$ is connected and $\mathrm{O}(n)$ has two components, for every $n\ge1$.

**Transitivity on the sphere.** $\mathrm{SO}(n)$ acts transitively on the unit sphere of $\mathbb{R}^{n}$, with isotropy $\mathrm{SO}(n-1)$ at a point; hence

$$
\mathrm{SO}(n)/\mathrm{SO}(n-1)=S^{n-1},
$$

which gives the dimension recursion $\dim\mathrm{SO}(n)=\dim\mathrm{SO}(n-1)+(n-1)$ and the homotopy exact sequence that computes the low homotopy groups.

**The fundamental group.** $\pi_{1}(\mathrm{SO}(1))=1$, $\pi_{1}(\mathrm{SO}(2))=\mathbb{Z}$, and $\pi_{1}(\mathrm{SO}(n))=\mathbb{Z}/2$ for $n\ge3$. The double cover is $\mathrm{Spin}(n)$, which is simply connected for $n\ge3$ and is $S^{3}\times S^{3}$ at $n=4$, $S^{3}$ at $n=3$, and $\mathrm{SU}(4)$ at $n=6$.

**Higher homotopy and Bott periodicity.** $\pi_{3}(\mathrm{SO}(3))=\mathbb{Z}$, $\pi_{3}(\mathrm{SO}(4))=\mathbb{Z}\oplus\mathbb{Z}$, and $\pi_{3}(\mathrm{SO}(n))=\mathbb{Z}$ for $n\ge5$; the groups $\pi_{k}(\mathrm{SO}(n))$ stabilise in $n$ for each fixed $k$, and the stable groups are periodic with period eight:

$$
\pi_{k}(\mathrm{SO})=\mathbb{Z}/2,\ \mathbb{Z}/2,\ 0,\ \mathbb{Z},\ 0,\ 0,\ 0,\ \mathbb{Z}\quad(k=0,\dots,7).
$$

**Euler characteristic.** $\mathrm{SO}(n)$ has a nowhere-zero vector field for $n\ge2$, since a rotation can be pushed in the direction of any one of its generators, so $\chi(\mathrm{SO}(n))=0$ for $n\ge2$; the only nonzero case is $\chi(\mathrm{SO}(1))=1$. The quotients by the maximal torus have the Euler characteristics recorded above, namely the orders of the Weyl groups, because the torus action is free on the open cell and the Weyl group counts the cells of the flag variety.

**The compact form inside the linear group.** $\mathrm{SO}(n)$ is a maximal compact subgroup of $\mathrm{SL}_n(\mathbb{R})$ for $n\ge2$, and the quotient $\mathrm{SL}_n(\mathbb{R})/\mathrm{SO}(n)$ is the symmetric space of positive definite symmetric matrices of determinant one, of dimension $(n-1)(n+2)/2$. This is the real analogue of the statement that $\mathrm{SU}(n)$ is the maximal compact of $\mathrm{SL}_n(\mathbb{C})$, recorded in the companion article on $\mathrm{SU}$.

## The Ladder Side by Side

| | $\mathrm{SO}(1)$ | $\mathrm{SO}(2)$ | $\mathrm{SO}(3)$ | $\mathrm{SO}(4)$ | $\mathrm{SO}(n)$ |
|---|---|---|---|---|---|
| dimension | $0$ | $1$ | $3$ | $6$ | $n(n-1)/2$ |
| rank | $0$ | $1$ | $1$ | $2$ | $\lfloor n/2\rfloor$ |
| centre | $\{\mathrm I\}$ | whole group | $\{\mathrm I\}$ | $\{\pm\mathrm I\}$ | $\{\mathrm I\}$, or $\{\pm\mathrm I\}$ if $n$ even |
| algebra | $0$ | line | $\mathfrak{so}(3)$ simple | $\mathfrak{so}(3)\oplus\mathfrak{so}(3)$ | simple, $n\ge3$, $n\ne4$ |
| class data | one class | the angle, all classes | one angle in $[0,\pi]$ | two angles | $r$ angles |
| $\pi_{1}$ | $1$ | $\mathbb{Z}$ | $\mathbb{Z}/2$ | $\mathbb{Z}/2$ | $\mathbb{Z}/2$ |
| cover | itself | $\mathbb{R}$ | $S^{3}=\mathrm{SU}(2)$ | $S^{3}\times S^{3}$ | $\mathrm{Spin}(n)$ |
| Weyl group | trivial | trivial | $\mathbb{Z}/2$ | $W(D_2)$, order $4$ | $W(B_r)$ or $W(D_r)$ |
| involutions | $1$ | $2$ | $2$ | $3$ | $\lfloor n/2\rfloor+1$ |

The upper rungs, asked the same questions:

| | $\mathrm{SO}(5)$ | $\mathrm{SO}(6)$ | $\mathrm{SO}(7)$ | $\mathrm{SO}(8)$ |
|---|---|---|---|---|
| dimension | $10$ | $15$ | $21$ | $28$ |
| rank | $2$ | $3$ | $3$ | $4$ |
| centre | $\{\mathrm I\}$ | $\{\pm\mathrm I\}$ | $\{\mathrm I\}$ | $\{\pm\mathrm I\}$ |
| diagram | $B_2=C_2$ | $D_3=A_3$ | $B_3$ | $D_4$ |
| roots | $8$ | $12$ | $18$ | $24$ |
| algebra | $\mathfrak{sp}(2)$ | $\mathfrak{su}(4)$ | simple, two root lengths | simple, triality |
| class data | two angles and an axis | three angles | three angles and an axis | four angles |
| $\pi_{1}$ | $\mathbb{Z}/2$ | $\mathbb{Z}/2$ | $\mathbb{Z}/2$ | $\mathbb{Z}/2$ |
| cover | $\mathrm{Sp}(2)$ | $\mathrm{SU}(4)$ | $\mathrm{Spin}(7)$ | $\mathrm{Spin}(8)$ |
| Weyl group | $W(B_2)$, order $8$ | $W(D_3)$, order $24$ | $W(B_3)$, order $48$ | $W(D_4)$, order $192$ |
| involutions | $3$ | $4$ | $4$ | $5$ |

## The Correspondences

### The Chains $1\to2\to3\to4\to n$

Five chains run through the ladder, and each chain is a single phenomenon seen at five sizes.

**The chain of the axis.** At $n=1$ there is nothing to rotate. At $n=2$ the rotation has no invariant line, and the angle alone is the element. At $n=3$ the odd degree of the characteristic polynomial forces an axis, and the element becomes a pair (axis, angle). At $n=4$ the axis can disappear: the element $\operatorname{diag}(R(\theta),R(\pi))$ fixes only the origin. At general $n$ the fixed space has dimension $0$, $1$ or more, with the parity of $n$, and the axis theorem is the special case $n$ odd together with the absence of eigenvalue $-1$.

**The chain of the centre.** At $n=1$ the group is trivial. At $n=2$ everything is central. At $n=3$ the centre collapses to the identity because $-\mathrm I$ has the wrong determinant. At $n=4$ the centre regains $-\mathrm I$ and nothing else. For general $n$ the centre is determined by the parity of $n$ through $\det(-\mathrm I)=(-1)^{n}$.

**The chain of simplicity.** At $n=2$ the algebra is a line. At $n=3$ the algebra is simple and the group has finite centre. At $n=4$ the algebra splits into two simple summands. From $n=5$ on the algebra is simple again, and the split at four never returns.

**The chain of the cover.** At $n=1$ the group is its own cover. At $n=2$ the cover is the line. At $n=3$ the cover is the sphere $S^{3}$. At $n=4$ the cover is a product of two spheres. For general $n$ the cover is the spin group, which is a sphere only at $n=3$.

**The chain of the rank.** At $n=1$ the rank is zero. At $n=2$ it is one and the torus is the whole group. At $n=3$ it is one and the torus is a proper subgroup. At $n=4$ it is two. In general it is $\lfloor n/2\rfloor$ and grows by one every two dimensions.

### The Dictionary with the Special Unitary Groups

**The two ladders meet twice exactly, and twice more through a cover.** The meeting is not a metaphor: at $n=3$ and at $n=6$ the spin cover of the orthogonal rung *is* a special unitary group, and the identification is an isomorphism of groups.

| $n$ | $\mathrm{SO}(n)$ | the unitary partner | the warrant |
|---|---|---|---|
| $1$ | trivial | $\mathrm{SU}(1)$, trivial | both are the one-element group |
| $2$ | $S^{1}$ | $\mathrm U(1)$, the maximal torus of $\mathrm{SU}(2)$ | $R(\theta)\mapsto e^{i\theta}$ |
| $3$ | $\mathbb{RP}^{3}$ | $\mathrm{Spin}(3)=\mathrm{SU}(2)$ | $\mathfrak{so}(3)\cong\mathfrak{su}(2)$, double cover |
| $4$ | $(S^{3}\times S^{3})/\{\pm1\}$ | $(\mathrm{SU}(2)\times\mathrm{SU}(2))/\{\pm1\}$ | the two isoclinic families |
| $5$ | $\mathrm{Sp}(2)/\{\pm\mathrm I\}$ | $\mathrm{Sp}(2)=\mathrm{USp}(4)\subset\mathrm{SU}(4)$ | $\mathfrak{so}(5)\cong\mathfrak{sp}(2)$ |
| $6$ | $\mathrm{SU}(4)/\{\pm\mathrm I\}$ | $\mathrm{Spin}(6)=\mathrm{SU}(4)$ | $\mathfrak{so}(6)\cong\mathfrak{su}(4)$ |
| $7$ | — | none | $22$ is not a square |
| $8$ | — | none | $29$ is not a square |

**The general nesting, which holds at every rung.** Reading $\mathbb{R}^{2n}$ as $\mathbb{C}^{n}$ gives an inclusion of the unitary group in the orthogonal group of twice the size, and the complex-linear part of the antisymmetric matrices is the unitary algebra:

$$
\mathfrak{u}(n)=\{X\in\mathfrak{so}(2n):XJ=JX\},
\qquad
\dim\mathrm{SO}(2n)/\mathrm{U}(n)=n(2n-1)-n^{2}=n(n-1).
$$

The verification confirms the nullspace dimension as $n^{2}$, namely $4$, $9$ and $16$ at $n=2,3,4$, and the quotient dimensions $2$, $6$ and $12$. So each unitary rung sits inside an orthogonal rung two steps up, and the quotient is the space of orthogonal complex structures on $\mathbb{R}^{2n}$.

**The four small rungs, spelled out.** These are the correspondences the ladder tends to leave implicit, and each is one line of the identification above read at its own size.

**$n=1$.** Both groups are trivial, and the correspondence is empty. It is recorded because the ladder needs a base case that is not vacuous: the empty product of reflections, the zero algebra and the constant exponential are the same statement in both ladders.

**$n=2$.** The circle is $\mathrm U(1)$, and it is also the maximal torus of $\mathrm{SU}(2)$: the smallest nontrivial rung of this ladder is the Cartan subgroup of the smallest nontrivial rung of the unitary ladder. Two inclusions follow. First, $\mathrm U(2)=(\mathrm{SU}(2)\times\mathrm U(1))/\mathbb{Z}_{2}$, so the circle is half of the maximal compact group of $\mathrm{GL}_{2}(\mathbb{C})$. Second, the chain $\mathrm{SO}(2)\subset\mathrm U(2)\subset\mathrm{SO}(4)$ has dimensions $1<4<6$, the smallest case of the nesting $\mathrm U(n)\subset\mathrm{SO}(2n)$.

**$n=3$.** $\mathrm{SO}(3)=\mathrm{PU}(2)=\mathrm{SU}(2)/\{\pm\mathrm I\}$, so the rung is the projective unitary group of the plane, and the double cover of the ladder is the quotient map of the unitary ladder. There is a second inclusion, in the other direction: $\mathrm{SO}(3)\subset\mathrm{SU}(3)$, by reading $\mathbb{R}^{3}$ as the real part of $\mathbb{C}^{3}$. The quotient has dimension $8-3=5$, and it is the space of complex structures on $\mathbb{C}^{3}$ that reverse the real structure.

**$n=4$.** The rung contains $\mathrm U(2)$ with quotient a sphere, and this is the four-dimensional face of the general nesting:

$$
\mathrm{SO}(4)/\mathrm{U}(2)=S^{2},
\qquad
\dim=6-4=2 .
$$

The sphere is the set of orthogonal complex structures on $\mathbb{R}^{4}$. The three coming from $i$, $j$ and $k$ are the left multiplications $L(i)$, $L(j)$, $L(k)$ of §*The Two Ideals and the Two Isoclinic Families*, and every unit combination is again a complex structure:

$$
J(a,b,c)=a\,L(i)+b\,L(j)+c\,L(k),
\qquad
a^{2}+b^{2}+c^{2}=1,
\qquad
J(a,b,c)^{2}=-\mathrm I_{4}.
$$

The verification confirms $J^{2}=-\mathrm I$ and $JJ^{\mathsf T}=\mathrm I$ on one hundred random unit triples. So the sphere of complex structures is the sphere of unit imaginary quaternions, and the identification is the statement $\mathrm{SO}(4)/\mathrm{U}(2)=S^{2}=\mathrm{SU}(2)/\mathrm U(1)$. Also $\mathrm U(2)=(\mathrm{SU}(2)\times\mathrm U(1))/\mathbb{Z}_{2}$, so the rung, its cover and the maximal compact of $\mathrm{GL}_{2}(\mathbb{C})$ share the same $\mathrm U(2)$.

**$n=5$ and $n=6$.** The partner changes character at five. At $n=5$ the algebra isomorphism $\mathfrak{so}(5)\cong\mathfrak{sp}(2)$ gives a symplectic partner, not a unitary one: $\mathrm{Spin}(5)=\mathrm{Sp}(2)=\mathrm{USp}(4)$, and $\mathrm{USp}(4)\subset\mathrm{SU}(4)$ is a strict inclusion of dimensions $10<15$. At $n=6$ the partner becomes unitary again and exact: $\mathrm{Spin}(6)=\mathrm{SU}(4)$. So the ladder has one symplectic rung, and it sits between the two unitary ones.

**$n=7$ and $n=8$.** No partner. The equation $m^{2}-1=21$ has no integer solution, and neither has $m^{2}-1=28$. The two rungs are orthogonal only, and the unitary ladder continues beside them without meeting them.

### The Clifford and Spin Ladder

The double cover is the visible part of a ladder that continues inside the Clifford algebras of *The Rotor as a Square Root of a Rotation: $\mathrm{Spin}(n)\to\mathrm{SO}(n)$*.

**The pattern.** $\mathrm{Spin}(n)$ sits inside the even part of the Clifford algebra $\mathrm{Cl}(n)$, and the real Clifford algebras are periodic with period eight by the classification table of that article. The visible consequences at this rung are the identities

$$
\mathrm{Spin}(3)=S^{3},\qquad
\mathrm{Spin}(4)=S^{3}\times S^{3},\qquad
\mathrm{Spin}(5)=\mathrm{Sp}(2),\qquad
\mathrm{Spin}(6)=\mathrm{SU}(4),
$$

and the last two are the accidental isomorphisms whose root systems the verification matches. The complex article records the same ladder over $\mathbb{C}$, where the periodicity collapses to period two.

**What the ladder does to the four questions.** The dimension doubles or stays, the centre and the conjugacy classes are unaffected by passing to the cover, and the topology becomes simpler: the cover is simply connected and its higher homotopy is that of a product of spheres in the small cases.

### The Corpus Dictionary

Every object of this article has an entry in the corpus, and the dictionary is short.

| object here | corpus entry |
|---|---|
| the defining equation | *The Rotation Group and Orientation*, §*The Orthogonal Group* |
| the algebra of antisymmetric matrices | *The Lie Algebra $\operatorname{Skew}_n\cong\mathfrak{so}(n)$* |
| the exponential and the Cayley chart | *The Exponential of the Antisymmetric Part: One-Parameter Rotations* |
| the circle and its two algebras | *Rational-Chart Polar Decomposition of Complex Numbers* |
| $\mathrm{SO}(3)$ and the quaternions | *Biquaternion Rotations and Lorentz Transformations* |
| the Hodge star and the split of $\Lambda^{2}$ | *The Hodge Star and the Real Structure of the Exterior Algebra* |
| the spin double cover | *The Rotor as a Square Root of a Rotation: $\mathrm{Spin}(n)\to\mathrm{SO}(n)$* |
| the accidental isomorphisms | *The Low-Dimensional Spin Groups and the Exceptional Isomorphisms with Inner Conjugation* |
| the compact form of the linear group | *The Polar Decomposition from the Two Halves and the Sign of the Determinant* |

## Summary

**The equation is one and the ladder is nine.** $A^{\mathsf T}A=\mathrm I$ with $\det A=1$ cuts a group of dimension $n(n-1)/2$ at every rung, with the same algebra of antisymmetric matrices and the same exponential, and the differences between the rungs are entirely in the four invariants: dimension, centre, classes, topology.

**Dimension one is trivial and dimension two is abelian.** Both are degenerate, and both are needed as base cases. The circle is the whole group at $n=2$, its classes are its points, and its algebra is a line.

**Dimension three is the first simple case and the first place with an axis.** Every rotation is a rotation about a line, the angle is read from the trace, the classes form the interval $[0,\pi]$, and the group is $\mathbb{RP}^{3}$ covered twice by $S^{3}$.

**Dimension four is the only exceptional rung.** The algebra splits, the group is a quotient of a product of two three-spheres, the classes need two angles, and the third homotopy group doubles. The split is the Hodge star acting on two-forms.

**The general rung is simple with the parity of the centre and the parity of the axis.** The normal form has $\lfloor n/2\rfloor$ angles, the Weyl group is a signed permutation group, the conjugacy classes split exactly when the spectrum avoids $\pm1$, the involutions number $\lfloor n/2\rfloor+1$, and the exponential is onto because the group is compact.

**The upper rungs are where the accidents stop.** Dimension five returns the fixed axis and fuses the two isoclinic families, because the star pairs $\Lambda^{2}$ with $\Lambda^{3}$ instead of splitting it. Dimension six gives the last accidental isomorphism $\mathfrak{so}(6)\cong\mathfrak{su}(4)$ and a complex structure on the three-forms. Dimension seven puts $G_{2}$ inside the rung as the stabiliser of a three-form, and its algebra is not $\mathfrak{sp}(3)$ although dimension, rank and root count agree. Dimension eight has triality, an outer automorphism of order three that permutes $8_v$, $8_s$ and $8_c$ and does not descend to $\mathrm{SO}(8)$.

**The unitary ladder is met at two rungs exactly.** $\mathrm{SO}(3)=\mathrm{SU}(2)/\{\pm1\}$ and $\mathrm{SO}(6)=\mathrm{SU}(4)/\{\pm1\}$; at $n=5$ the partner is symplectic, $\mathrm{Spin}(5)=\mathrm{Sp}(2)$; at $n=7$ and $n=8$ there is no partner, because $22$ and $29$ are not squares. The general inclusion $\mathrm{U}(n)\subset\mathrm{SO}(2n)$ places every unitary rung inside an orthogonal rung two steps up, with quotient of dimension $n(n-1)$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A^{\mathsf T}$ | transpose |
| $\mathrm O(n)$, $\mathrm{SO}(n)$ | orthogonal and special orthogonal groups |
| $\mathfrak{so}(n)$ | the antisymmetric matrices with the commutator |
| $X_{ij}$ | $E_{ij}-E_{ji}$, the basis of the algebra |
| $\mathrm{ad}_{u}$ | the antisymmetric matrix of the cross product by $u$ |
| $R(\theta)$, $R(u,\theta)$ | the rotation block, the Rodrigues rotation |
| $\star$ | the Hodge star, from $\Lambda^{k}$ to $\Lambda^{n-k}$ |
| $L(q)$, $R(p)$ | left and right multiplication by a unit quaternion |
| $T^{r}$ | the maximal torus |
| $W(B_r)$, $W(D_r)$ | the Weyl groups |
| $\operatorname{Pf}$ | the Pfaffian |
| $J(a,b,c)$ | the complex structure $a\,L(i)+b\,L(j)+c\,L(k)$ on $\mathbb{R}^{4}$ |
| $\mathrm{U}(n)$ | the unitary group inside $\mathrm{SO}(2n)$ |
| $G_2$ | the automorphism group of the octonions, the stabiliser of $\digamma_{\mathrm{g2f}}$ |
| $\digamma_{\mathrm{g2f}}$ | the $G_2$-invariant three-form $e_{123}+e_{145}+e_{167}+e_{246}-e_{257}-e_{347}-e_{356}$ |
| $8_v$, $8_s$, $8_c$ | the vector and the two half-spinors of $\mathrm{SO}(8)$ |

## Further Reading

- *The Rotation Group and Orientation*, for the orthogonal group and the two components.
- *The Lie Algebra $\operatorname{Skew}_n\cong\mathfrak{so}(n)$*, for the algebra and its Killing form.
- *The Exponential of the Antisymmetric Part: One-Parameter Rotations*, for the exponential and its kernel.
- *The Hodge Star and the Real Structure of the Exterior Algebra*, for the star and the split of two-forms.
- *Simple and Non-Simple Rotations: One Angle at $n\le3$, $\lfloor n/2\rfloor$ Planes at $n\ge4$*, for the normal form with several angles.
- *The Rotor as a Square Root of a Rotation: $\mathrm{Spin}(n)\to\mathrm{SO}(n)$*, for the covers.
- *The Homotopy of $\mathrm{GL}_n(\mathbb{R})$ and of $\mathrm{SO}(n)$*, for the fundamental group and Bott periodicity.
- *The Low-Dimensional Spin Groups and the Exceptional Isomorphisms with Inner Conjugation*, for $B_2\cong C_2$ and $D_3\cong A_3$.
- *Quaternion Rotations and Reflections*, for the quaternion dictionary and $S^{3}\to\mathrm{SO}(3)$.
- *The Polar Decomposition from the Two Halves and the Sign of the Determinant*, for the stretch half.

## Verification

Seven scratch scripts under `/tmp/vso/` (not part of the corpus) recompute the claims of this article on examples. Every number below is a printed residual or a count, not a restatement of a theorem.

| claim | computation | result |
|---|---|---|
| $\star^{2}=1$ on $\Lambda^{2}\mathbb{R}^{4}$ | the star matrix squared minus the identity | defect $0$ |
| the star has eigenvalues $\pm1$, multiplicity three | symmetric eigen-decomposition | $\{-1,-1,-1,1,1,1\}$ |
| $\Lambda^{2}_{\pm}$ are three-dimensional ideals | $100$ random brackets per case | defects at $10^{-16}$; mixed bracket $0$ |
| $L(q)R(p)\in\mathrm{SO}(4)$ | $100$ random unit pairs | residual $9\times10^{-16}$ |
| the map $(q,p)\mapsto L(q)R(p)$ is multiplicative | $100$ random quadruples | $4\times10^{-16}$ |
| its tangent rank at a generic point | six generators of $\mathfrak{so}(4)$ | rank $6$ |
| $(q,p)$ and $(-q,-p)$ give the same matrix | $100$ pairs | $0$ |
| the kernel is $\{\pm(\mathrm I,\mathrm I)\}$ | minimum distance to the identity over $100$ pairs | $0.82$ |
| $\Lambda^{2}$ commutes with the star | $100$ left and $100$ right multiplications | $4\times10^{-16}$ |
| the $\mathrm{SO}(n)$-conjugacy criterion | the three pairs of the table above | false, true, true |
| the same criterion at random | $100$ samples per case | $0/100$ generic, $100/100$ with eigenvalue $1$, $100/100$ at $n=3$ |
| the exponential is onto | anti-Hermitian log of $100$ random elements, $n=2,\dots,6$ | $5\times10^{-15}$ |
| the centraliser is the scalars | $20$ random elements, nullspace dimension | $1$ at $n=3,4,5$ |
| $\det(-\mathrm I)=(-1)^{n}$ | direct determinant, $n=1,\dots,6$ | $-1,1,-1,1,-1,1$ |
| the classes of involutions | allowed fixed dimensions, $n=1,\dots,7$ | $\lfloor n/2\rfloor+1$ |
| the Weyl group orders | enumeration of signed permutations | $2^{r}r!$ and $2^{r-1}r!$ |
| $\det K=\operatorname{Pf}(K)^{2}$ | recursive Pfaffian, sizes $2,4,6$ | $4\times10^{-15}$ |
| Cartan–Dieudonné | Householder factors, $n=2,\dots,5$ | $2,2,4,4$ factors, all even |
| every element is a square | $\exp(X/2)^{2}$ against $A$ | $2\times10^{-15}$ |
| $\star_3\star_2=\mathrm I$ on $\Lambda^{2}\mathbb{R}^{5}$ | the composite of the two star maps | defect $0$ |
| $\star^{2}$ on $\Lambda^{3}\mathbb{R}^{6}$ | against $-\mathrm I_{20}$ | defect $0$ |
| $\star$ on $\Lambda^{4}\mathbb{R}^{8}$ | eigen-decomposition | $35$ of $+1$ and $35$ of $-1$ |
| the isoclinic blocks at $n=4$ | $L(q)$ and $R(p)$ on $\Lambda^{2}_{\pm}$ | the identity on opposite three-spaces, cross terms $10^{-17}$ |
| $\operatorname{Stab}_{\mathrm{GL}(7)}(\digamma_{\mathrm{g2f}})$ | the $105\times49$ Leibniz system | rank $35$, dimension $14$, solutions anti-Hermitian to $5\times10^{-16}$ |
| the root lattices of $B_{3}$ and $C_{3}$ | gcd of the $3\times3$ minors | $1$ against $2$ |
| $\mathfrak{u}(n)\subset\mathfrak{so}(2n)$ | nullspace dimension of $XJ=JX$, $n=2,3,4$ | $4,9,16$ |
| complex structures on $\mathbb{R}^{4}$ | $100$ random unit triples $(a,b,c)$ | $\lvert J^{2}+\mathrm I\rvert=0$ |
| the real forms of $\mathfrak{so}(n,\mathbb{C})$ | count, $n=1,\dots,8$ | $1,2,2,3,3,4,4,5$ |
| the Weyl orders at the upper rungs | enumeration of signed permutations | $8,24,48,192$ |
| no unitary partner at $n=7,8$ | $n^{2}-1=21,28$ | $22$ and $29$ are not squares |
| $\pi_{3}$ and $\pi_{1}$ | quoted; no numerical content | — |

