# __The Isotropic Cone of the Bilinear Form on $\mathbb{C}^2$__

## Introduction

The complex bilinear form
$$
B(Q,Q')=Q_1Q'_1+Q_2Q'_2
$$
is symmetric and nondegenerate, and it is indefinite: there are nonzero vectors $Q$ with $B(Q,Q)=0$. The set of those vectors is the **isotropic cone**
$$
\mathcal{N}=\{Q\in\mathbb{C}^2:B(Q,Q)=0\}=\{Q:Q_1^2+Q_2^2=0\}.
$$
The equation factors over $\mathbb{C}$,
$$
Q_1^2+Q_2^2=(Q_1+iQ_2)(Q_1-iQ_2),
$$
so the cone is the union of two complex lines. **This is the first place where the complex bilinear form differs sharply from the Hermitian form**: the Hermitian form is definite and has no isotropic vectors, the symplectic form is nondegenerate and has many isotropic subspaces (every complex line is isotropic for it), while $B$ has exactly two isotropic lines.

This article treats the cone, its two lines, its real picture, its image in $\mathbb{CP}^1$, its Hopf link on $S^3$, and its comparison with the null quadric of the split-complex numbers. The forms are from *The Three Canonical Forms on $\mathbb{C}^2$*; the subspaces and the Lagrangian lines are from *The Subspaces of $\mathbb{C}^2$*; the sphere and the Hopf fibration are from *The Unit Sphere and the Hopf Fibration*; the split-complex numbers are from *Split-Complex Numbers*.

**The cone is a reducible quadric: two complex lines meeting at the origin.** Its real locus is only the origin, but its real picture is the union of two real two-planes in $\mathbb{R}^4$. Its projective image is two points of $\mathbb{CP}^1$, and its intersection with $S^3$ is a pair of great circles forming the Hopf link.

## The Bilinear Form and the Cone

**The form $B$ has inertia $(2,2)$ over the reals, and its complex isotropic cone is the zero set of a reducible quadratic form.**

**Definition.** The **complex bilinear form** is
$$
B(Q,Q')=Q_1Q'_1+Q_2Q'_2,
$$
and the **isotropic cone** is $\mathcal{N}=\{Q:B(Q,Q)=0\}$.

**Proposition (the inertia).** As a real bilinear form on $\mathbb{C}^2\cong\mathbb{R}^4$, the real part
$$
\operatorname{Re}B(Q,Q')=q_1u_1-q'_1v_1+q_2u_2-q'_2v_2
$$
has inertia $(2,2)$, and the imaginary part
$$
\operatorname{Im}B(Q,Q')=q_1v_1+q'_1u_1+q_2v_2+q'_2u_2
$$
also has inertia $(2,2)$. The complex form $B$ is nondegenerate, symmetric and $\mathbb{C}$-bilinear.

*Proof.* In the real coordinates $(q_1,q'_1,q_2,q'_2)$ the matrix of $\operatorname{Re}B$ is $\operatorname{diag}(1,-1,1,-1)$, of inertia $(2,2)$; the matrix of $\operatorname{Im}B$ is the symmetric matrix with blocks $\begin{pmatrix}0&1\\1&0\end{pmatrix}$, whose eigenvalues are $\pm1$. The complex form is nondegenerate because its matrix is the identity.

**Proposition (the factorization).** The cone is the union of the two complex lines
$$
L_+=\{Q:Q_1=iQ_2\},\qquad L_-=\{Q:Q_1=-iQ_2\}.
$$
The two lines are distinct, they meet only at the origin, and $\mathcal{N}=L_+\cup L_-$.

*Proof.* $Q_1^2+Q_2^2=(Q_1+iQ_2)(Q_1-iQ_2)$, and $\mathbb{C}[Q_1,Q_2]$ is an integral domain, so the product vanishes exactly when one factor does. The lines $Q_1=iQ_2$ and $Q_1=-iQ_2$ are distinct and intersect at the origin.

**Remark (the cone is singular).** The cone is a complex algebraic hypersurface of degree $2$, and it is singular at the origin: the two lines meet there, and the Zariski tangent space at the origin is the whole of $\mathbb{C}^2$. **The cone is not a complex manifold at the origin**, and the two lines are its two irreducible components.

## The Two Isotropic Lines

**The two isotropic lines are complex lines, hence real two-planes; each is totally isotropic for $B$ and Lagrangian for the holomorphic symplectic form $\omega$.**

**Proposition (the lines are isotropic).** For $Q\in L_\pm$ and $Q'\in L_\pm$, $B(Q,Q')=0$. Hence each line is totally isotropic for $B$.

*Proof.* On $L_+$, $Q_1=iQ_2$ and $Q'_1=iQ'_2$, so $B(Q,Q')=Q_1Q'_1+Q_2Q'_2=(i^2+1)Q_2Q'_2=0$. The same computation with $Q_1=-iQ_2$ gives $L_-$.

**Proposition (the lines are Lagrangian for $\omega$).** Each complex line is Lagrangian for the holomorphic symplectic form $\omega$ of *The Three Canonical Forms on $\mathbb{C}^2$*: $\omega$ vanishes on it, and its real dimension is half the real dimension of $\mathbb{C}^2$.

*Proof.* The form $\omega$ is a $(2,0)$-form, and a $(2,0)$-form vanishes on every complex line because the line has only one holomorphic direction. The real dimension of a complex line is $2$, half of the real dimension $4$ of $\mathbb{C}^2$.

**Remark (the contrast with the Hermitian form and with $\omega$).** The Hermitian form $H$ is positive definite, so it has no isotropic vectors; the holomorphic symplectic form $\omega$ has every complex line as an isotropic subspace, and its isotropic vectors are exactly the points of those lines; the bilinear form $B$ has exactly two isotropic lines. **The three forms therefore have three different isotropic geometries**, and the cone of $B$ is the only one that is a proper algebraic subvariety. The Kähler form $\Omega$ of *The Flat Kähler Structure of $\mathbb{C}^2$* is a fourth object: it has no isotropic vectors, and its Lagrangian planes are the totally real planes, not the complex lines.

**Remark (the stabilizer of the cone).** The complex orthogonal group $O(2,\mathbb{C})$ of *The Classical Groups of $\mathbb{C}^2$* preserves $B$, hence preserves the cone and permutes its two lines. **The subgroup preserving each line is the identity component $\mathbb{C}^{\times}$ of $O(2,\mathbb{C})$, and the full group exchanges the two lines through the swap of the two isotropic coordinates, an element of determinant $-1$.**

## The Real Picture

**The real locus of the cone is only the origin, but the underlying real algebraic set is the union of two real two-planes in $\mathbb{R}^4$, and the cone is the intersection of the null cones of $\operatorname{Re}B$ and $\operatorname{Im}B$.**

**Proposition (the real locus).** The real points of $\mathcal{N}$ are
$$
\mathcal{N}\cap\mathbb{R}^2=\{0\}.
$$

*Proof.* For real $Q_1,Q_2$, the equation $Q_1^2+Q_2^2=0$ forces $Q_1=Q_2=0$.

**Proposition (the real picture).** The complex lines $L_\pm$ are real two-planes in $\mathbb{R}^4$, and
$$
\mathcal{N}=L_+\cup L_-
$$
as a real algebraic set. The two planes meet only at the origin, and together they form a cone of real dimension $2$ inside $\mathbb{R}^4$.

*Proof.* A complex line is a real two-plane, because it is closed under multiplication by $i$. The union is the cone, and the intersection is the origin because the lines are distinct.

**Proposition (the intersection of two null cones).** The cone $\mathcal{N}$ is the intersection of the real null cone of $\operatorname{Re}B$ and the real null cone of $\operatorname{Im}B$:
$$
\mathcal{N}=\{Q:\operatorname{Re}B(Q,Q)=0\}\cap\{Q:\operatorname{Im}B(Q,Q)=0\}.
$$

*Proof.* $B(Q,Q)=0$ exactly when its real and imaginary parts vanish.

**Remark (the real picture of the split-complex cone).** The split-complex numbers have the norm $x^2-y^2$, whose null quadric is the union of the two real lines $x=\pm y$. **The complex cone of $B$ is the complexification of that real quadric**: after the complex change of variable $Q_2\mapsto iQ_2$, the equation $Q_1^2+Q_2^2=0$ becomes $Q_1^2-Q_2^2=0$, the complexification of $x^2-y^2=0$. The real picture gains one dimension: the two real lines become two real planes.

**Remark (the cone and the complex structure).** The cone is invariant under $J$, because $B(JQ,JQ')=-B(Q,Q')$ and the zero set is unchanged; each of the two lines is $J$-invariant, since it is a complex line. **The cone is therefore a complex subvariety, not merely a real one**, and its real picture is the union of the two $J$-invariant planes.

## The Projective Image

**The image of the cone in $\mathbb{CP}^1$ is the two-point set of the isotropic directions; the projective quadric is reducible and degenerate.**

**Proposition (the image).** The projection $\mathbb{C}^2\setminus\{0\}\to\mathbb{CP}^1$ sends the cone to the two points
$$
[i:1],\qquad [-i:1].
$$
The projective quadric $\{Q_1^2+Q_2^2=0\}\subset\mathbb{CP}^1$ is exactly this two-point set.

*Proof.* A point of $L_+$ is $(iQ_2,Q_2)$ with $Q_2\neq0$, whose class is $[i:1]$; a point of $L_-$ gives $[-i:1]$. The homogeneous equation $Q_1^2+Q_2^2=0$ has the two solutions $[Q_1:Q_2]=[\pm i:1]$.

**Remark (the degeneracy).** A nondegenerate conic in $\mathbb{CP}^2$ is a smooth curve of genus zero; **the quadric of $B$ in $\mathbb{CP}^1$ is reducible**, two points, because a binary quadratic form over $\mathbb{C}$ factors into two linear forms. The two points are the two isotropic directions, and in $\mathbb{CP}^1$ they are the whole projective image of the cone.

**Remark (the two points and the two lines).** The correspondence is the projectivization of the two isotropic lines: **the cone is the union of the two lines through the origin over the two points, and its projectivization is the two-point set.** The cone is the simplest example of a reducible projective quadric.

## The Hopf Link

**The intersection of the cone with the unit sphere is a pair of great circles, and the two circles are linked with linking number one: they form the Hopf link.**

**Proposition (the intersection with $S^3$).** The intersection $\mathcal{N}\cap S^3$ is the union of the two circles
$$
C_+=\{(iQ_2,Q_2):\lvert Q_2\rvert=1/\sqrt2\},\qquad
C_-=\{(-iQ_2,Q_2):\lvert Q_2\rvert=1/\sqrt2\}.
$$
Each circle is a fibre of the Hopf fibration $S^3\to\mathbb{CP}^1=S^2$, over the points $[i:1]$ and $[-i:1]$.

*Proof.* On $L_+$, a point is $(iQ_2,Q_2)$; its norm is $\sqrt{2}\lvert Q_2\rvert$, so it lies on $S^3$ exactly when $\lvert Q_2\rvert=1/\sqrt2$. The fibres of the Hopf fibration are the intersections of the complex lines through the origin with $S^3$, and the two lines are the fibres over the two projective points.

**Theorem (the linking number).** The two circles $C_+$ and $C_-$ have linking number $1$.

*Proof.* The linking number of two fibres of the Hopf fibration over distinct points of $S^2$ is $1$; this is proved in *The Unit Sphere and the Hopf Fibration* by projecting one fibre to the other and computing the intersection number, or by the Gauss integral.

**Remark (the cone as a real surface).** The intersection $\mathcal{N}\cap S^3$ is a pair of circles, and the cone itself is the union of the two planes. **The Hopf link is the boundary of the cone at infinity**, and it is the simplest nontrivial link: two circles that cannot be separated without crossing.

**Remark (the isotropic lines and the Hopf fibration).** Every complex line through the origin meets $S^3$ in a Hopf fibre, and the Hopf fibration is the projectivization of $\mathbb{C}^2\setminus\{0\}$. **The isotropic lines are two special fibres**, the fibres over the two points where the projective quadric meets the projective line; the other fibres are not isotropic for $B$.

## The Split-Complex Comparison

**The complex isotropic cone of $B$ is the complexification of the split-complex null quadric, which is one of the two real forms of the same quadratic equation; the other is the definite form, and its cone is the origin.**

**Definition.** The **split-complex numbers** are $\mathbb{R}[j]$ with $j^2=1$; the **null quadric** is the set of $x+yj$ with $x^2-y^2=0$.

**Proposition (the three readings).** The equation $u^2+v^2=0$ has three readings:
$$
\begin{aligned}
\text{real: } & u^2+v^2=0 \quad\text{(only the origin)},\\
\text{split-complex: } & u^2-y^2=0 \quad\text{(two real lines)},\\
\text{complex: } & Q_1^2+Q_2^2=0 \quad\text{(two complex lines)}.
\end{aligned}
$$
The split form is a real form of the complex form under the real structure $Q_2=iy$; the definite form is the real form under $Q_2=v$ real.

*Proof.* The split-complex numbers have $j^2=1$ and the equation factors as $(u-y)(u+y)=0$; the complex numbers have $i^2=-1$ and the equation factors as $(Q_1+iQ_2)(Q_1-iQ_2)=0$. The change $Q_2\mapsto iy$ carries the complex equation to $u^2-y^2=0$.

**Remark (the real forms).** The complex quadratic form $Q_1^2+Q_2^2$ has two real forms: the **definite** form $x_1^2+x_2^2$, which has no nonzero isotropic vectors, and the **split** form $x_1^2-y^2$, which has two isotropic lines. **The complex cone is the complexification of the split cone**, and the definite real form sees only the origin.

## Summary

The complex bilinear form $B(Q,Q')=Q_1Q'_1+Q_2Q'_2$ has inertia $(2,2)$ over the reals, and its isotropic cone $\mathcal{N}=\{Q_1^2+Q_2^2=0\}$ is the union of the two complex lines $Q_1=\pm iQ_2$. The lines are totally isotropic for $B$ and Lagrangian for the holomorphic symplectic form $\omega$; the Hermitian form $H$ is definite and has no isotropic vectors, so the three forms have three different isotropic geometries.

The real locus of the cone is only the origin, but the cone as a real algebraic set is the union of two real two-planes in $\mathbb{R}^4$, and it is the intersection of the null cones of the real and imaginary parts of $B$. Its projective image is the two-point set $\{[i:1],[-i:1]\}\subset\mathbb{CP}^1$. Its intersection with $S^3$ is a pair of great circles, the Hopf fibres over the two points, and they form the Hopf link with linking number one. The cone is the complexification of the split-complex null quadric $x^2-y^2=0$, and its two irreducible components are the two isotropic lines.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $B(Q,Q')=Q_1Q'_1+Q_2Q'_2$ | the complex bilinear form |
| $H(Q,Q')=Q_1\overline{Q'_1}+Q_2\overline{Q'_2}$ | the Hermitian form |
| $\omega$ | the holomorphic symplectic form |
| $\mathcal{N}=\{B(Q,Q)=0\}$ | the isotropic cone |
| $L_\pm=\{Q_1=\pm iQ_2\}$ | the two isotropic lines |
| $[i:1],[-i:1]$ | the two isotropic directions in $\mathbb{CP}^1$ |
| $C_\pm=\mathcal{N}\cap S^3\cap L_\pm$ | the two Hopf fibres of the cone |
| $x^2-y^2=0$ | the split-complex null quadric |

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the space and the Hermitian form.
- [The Three Canonical Forms on $\mathbb{C}^2$](the-three-canonical-forms-on-c2.html), for $H$, $B$ and $\omega$ and their inertias.
- [The Subspaces of $\mathbb{C}^2$](the-subspaces-of-c2.html), for the complex lines, the Lagrangian lines and the isotropic subspaces.
- [The Flat Kähler Structure of $\mathbb{C}^2$](the-flat-kahler-structure-of-c2.html), the previous article, for $g$, $\omega$ and the relation among the forms.
- [The Classical Groups of $\mathbb{C}^2$](the-classical-groups-of-c2.html), the next article, for $O(2,\mathbb{C})$ and the stabilizer of the cone.
- [The Unit Sphere and the Hopf Fibration](the-unit-sphere-and-the-hopf-fibration.html), for the Hopf fibration and the linking number.
- [Split-Complex Algebra](split-complex-algebra.html), for the null quadric $x^2-y^2=0$.
- [Conventions in Mathematics](algebra-and-element-conventions.html), for the glyphs and the typographic conventions of the corpus.
