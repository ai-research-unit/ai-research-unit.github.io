# __Reduced Biquaternion Versors and the Orthogonal Group__

## Introduction

The reduced biquaternion algebra is the commutative algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\oplus\mathbb{C}$ of basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$, with idempotent coordinates $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})=(Q_{\mathrm{sc}}+Q_{\mathrm{vect}},Q_{\mathrm{sc}}-Q_{\mathrm{vect}})$ and element $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$. Its general tessarine bilinear product carries the form

$$
\langle \breve Q_{1},\breve Q_{2}\rangle_{\mathrm{ts}}=\mathrm{Sc}(\breve Q_{\mathrm{ts},1}\breve Q_{2})=Q_{1\mathrm{sc}}Q_{2\mathrm{sc}}-Q_{1\mathrm{vect}}Q_{2\mathrm{vect}},
$$

whose quadratic form is the reduced norm $\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=Q_{\mathrm{id},+}Q_{\mathrm{id},-}$, the multiplicative norm and the invertibility criterion. This form is non-degenerate, and it is the one form of the algebra whose isometry group is the subject of the article. The elements that act on the space by multiplication preserving the form are the versors, and they form a group; the article identifies that group, its action on the orthogonal group, and the part of the orthogonal group that the multiplication cannot reach.

The reduced algebra degenerates in a way that makes the answer exact. The form is the hyperbolic plane: in the idempotent basis its Gram matrix is the off-diagonal pair, so the algebra is the even Clifford algebra of a hyperbolic plane, and its versors form the spin group of that plane. The multiplication by a versor realises the identity component of the orthogonal group and nothing else, because the algebra is commutative and its multiplicative action is connected; the reflections are odd elements of the full Clifford algebra, and the algebra reaches them only through its involutions, not through its units.

The article owns the bilinear form $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$, its isometry group, the versor group and its structure, its faithful action on the orthogonal group, and the failure of the multiplication to reach the reflections and the Pin group. The four general products and the four norms are *The Four Products, Their Forms and Their Algebraic Norms*; the multiplication operators $L_{P}$ and their norms are *The Multiplication Operators of the Algebra of the Reduced Biquaternions*; the action of the invertibles on the space, the two-dimensional rotations, the Lorentz transformations and the isometry groups of the four forms are *Reduced Biquaternion Rotations and Lorentz Transformations*, which owns the multiplicative action and is cited here rather than restated; the invertibility criterion is *Norm and Invertibility in the Algebra of the Reduced Biquaternions*; the null cone of the form is *Zero Divisors of the Algebra of the Reduced Biquaternions* and its projective geometry is *The Null Quadric and Its Projective Geometry for the Reduced Biquaternions*. The companion is *Biquaternion Versors and the Orthogonal Group*, where the algebra is the even part of a Clifford algebra of Lorentzian space and realises the proper orthochronous Lorentz transformations.

## The Bilinear Form and Its Isometries

**Proposition (the form is the hyperbolic plane).** The form $\langle \breve Q_{1},\breve Q_{2}\rangle_{\mathrm{ts}}=\mathrm{Sc}(\breve Q_{\mathrm{ts},1}\breve Q_{2})=Q_{1\mathrm{sc}}Q_{2\mathrm{sc}}-Q_{1\mathrm{vect}}Q_{2\mathrm{vect}}$ is a symmetric, non-degenerate $\mathbb{C}$-bilinear form on the two-complex-dimensional algebra; on the complex basis $1,\vec u_{\mathrm r}$ its Gram matrix is $\operatorname{diag}(1,-1)$, and on the idempotent basis $\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-}$ it is

$$
\begin{pmatrix}0&\tfrac12\\[2pt]\tfrac12&0\end{pmatrix},
$$

so the form is the split form of rank two, the hyperbolic plane.

**Proof.** $\langle\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-}\rangle_{\mathrm{ts}}=\mathrm{Sc}((\Pi_{\mathrm{id},+})_{\mathrm{ts}}\Pi_{\mathrm{id},-})=\mathrm{Sc}\bigl(\tfrac12(1-i\vec u_{\mathrm r})\cdot\tfrac12(1-i\vec u_{\mathrm r})\bigr)=\mathrm{Sc}\bigl(\tfrac12(1-i\vec u_{\mathrm r})\bigr)=\tfrac12$, while $\langle\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},+}\rangle_{\mathrm{ts}}=\mathrm{Sc}\bigl(\tfrac14(1-i\vec u_{\mathrm r})(1+i\vec u_{\mathrm r})\bigr)=0$ and likewise for $\Pi_{\mathrm{id},-}$; the matrix is therefore the off-diagonal pair. The Gram matrix in the basis $1,\vec u_{\mathrm r}$ is $\operatorname{diag}(1,-1)$ by the same computation with $\langle1,1\rangle_{\mathrm{ts}}=1$ and $\langle i\vec u_{\mathrm r},i\vec u_{\mathrm r}\rangle_{\mathrm{ts}}=-1$.

**Corollary (the quadratic form is the reduced norm).** $\langle \breve Q,\breve Q\rangle_{\mathrm{ts}}=\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=Q_{\mathrm{id},+}Q_{\mathrm{id},-}$.

**Proof.** $\langle \breve Q,\breve Q\rangle_{\mathrm{ts}}=\mathrm{Sc}(\breve Q_{\mathrm{ts}}\breve Q)=\mathrm{Sc}(Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2})=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}$.

**Definition (isometry, versor).** An **isometry** of the form is a $\mathbb{C}$-linear map $g$ of the algebra with $\langle g\breve Q_{1},g\breve Q_{2}\rangle_{\mathrm{ts}}=\langle \breve Q_{1},\breve Q_{2}\rangle_{\mathrm{ts}}$ for all $\breve Q_{1},\breve Q_{2}$; the group of them is the **orthogonal group** $O(\mathbb{B}_{\mathrm{red}},\langle\cdot,\cdot\rangle_{\mathrm{ts}})$, denoted $O(2,\mathbb{C})$ for the hyperbolic plane. A **versor** is invertible $P$ with $\langle P\rangle_{\mathrm{ts}}=1$.

**Proposition (scaling of the form by a multiplication).** For every element $P$ and all $\breve Q_{1},\breve Q_{2}$,

$$
\boxed{\;
\langle P \breve Q_{1},P \breve Q_{2}\rangle_{\mathrm{ts}}=\langle P\rangle_{\mathrm{ts}}\,\langle \breve Q_{1},\breve Q_{2}\rangle_{\mathrm{ts}}
\;}.
$$

**Proof.** $\mathrm{Sc}((P \breve Q_{1})_{\mathrm{ts}}P \breve Q_{2})=\mathrm{Sc}(P_{\mathrm{ts}}\breve Q_{\mathrm{ts},1}P \breve Q_{2})=\mathrm{Sc}(P_{\mathrm{ts}}P\,\breve Q_{\mathrm{ts},1}\breve Q_{2})=\langle P\rangle_{\mathrm{ts}}\,\mathrm{Sc}(\breve Q_{\mathrm{ts},1}\breve Q_{2})$, using that the algebra is commutative and that $P_{\mathrm{ts}}P=\langle P\rangle_{\mathrm{ts}}$.

**Corollary (the isometries among the multiplications).** The left multiplication $L_{P}$ by an invertible element is an isometry of the form exactly when $P$ is a versor; a general unit scales the form by $\langle P\rangle_{\mathrm{ts}}$, hence acts as a similitude of ratio $\langle P\rangle_{\mathrm{ts}}$.

## The Versors and Their Structure

**Theorem (the versor group).** The versors of the algebra form the abelian group

$$
\boxed{\;
\mathrm{Vers}(\mathbb{B}_{\mathrm{red}})=\{P:\langle P\rangle_{\mathrm{ts}}=1\}=\{Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},+}^{-1}\Pi_{\mathrm{id},-}:Q_{\mathrm{id},+}\in\mathbb{C}^{\times}\}\cong\mathbb{C}^{\times}
\;},
$$

which is the split torus of real dimension two; it is non-compact and has fundamental group $\mathbb{Z}$.

**Proof.** $\langle P\rangle_{\mathrm{ts}}=Q_{\mathrm{id},+}Q_{\mathrm{id},-}=1$ forces $Q_{\mathrm{id},+}\neq0$ and $Q_{\mathrm{id},-}=Q_{\mathrm{id},+}^{-1}$, so the versors are the pairs $(Q_{\mathrm{id},+},Q_{\mathrm{id},+}^{-1})$ with $Q_{\mathrm{id},+}$ nonzero; the multiplication is componentwise, $(Q_{\mathrm{id},+},Q_{\mathrm{id},+}^{-1})(w,w^{-1})=(Q_{\mathrm{id},+}w,Q_{\mathrm{id},+}^{-1}w^{-1})=(Q_{\mathrm{id},+}w,(Q_{\mathrm{id},+}w)^{-1})$, which identifies the group with $\mathbb{C}^{\times}$ by the first coordinate. The group $\mathbb{C}^{\times}$ is a real two-dimensional torus in the split sense, non-compact, homotopy equivalent to the circle.

**Theorem (the action gives the identity component).** The map $P\mapsto L_{P}$ from the versor group to the orthogonal group is an injective homomorphism onto the identity component $SO(2,\mathbb{C})$, with trivial kernel, so it is an isomorphism

$$
\boxed{\;
\mathrm{Vers}(\mathbb{B}_{\mathrm{red}})\cong SO(2,\mathbb{C})\cong\mathbb{C}^{\times}
\;},
$$

sending the versor $Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},+}^{-1}\Pi_{\mathrm{id},-}$ to the hyperbolic rotation of parameter $Q_{\mathrm{id},+}$ in the coordinates above.

**Proof.** $L_{P}L_{W}=L_{PW}$, so the map is a homomorphism; it is an isometry by the corollary above and it is $\mathbb{C}$-linear, so its image lies in the orthogonal group, and its determinant is $\det L_{P}=\langle P\rangle_{\mathrm{ts}}=1$, since $L_{P}$ has the matrix $\left(\begin{smallmatrix}Q_{\mathrm{sc}}&Q_{\mathrm{vect}}\\ Q_{\mathrm{vect}}&Q_{\mathrm{sc}}\end{smallmatrix}\right)$ on the basis $1,\vec u_{\mathrm r}$, so the image lies in the identity component. Its kernel is the set of $P$ with $L_{P}$ the identity; an invertible element acting trivially must satisfy $P=L_{P}(1)=1$, so the kernel is $\{1\}$ and the map is injective. It is also surjective: for the form $\operatorname{diag}(1,-1)$ an element of the identity component has the matrix $\left(\begin{smallmatrix}Q_{\mathrm{sc}}&Q_{\mathrm{vect}}\\ Q_{\mathrm{vect}}&Q_{\mathrm{sc}}\end{smallmatrix}\right)$ with $Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=1$, which is $L_{P}$ for the versor $P=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$. Both groups are isomorphic to $\mathbb{C}^{\times}$ and the map is that isomorphism. Because the algebra is commutative the conjugation $P \breve Q P^{-1}$ is the identity, so the standard spin action is trivial and the two-to-one covering is not the mechanism here: the versors are abstractly the spin group $\mathrm{Spin}(2,\mathbb{C})\cong\mathbb{C}^{\times}$ of the plane, but they act faithfully on the space, by left multiplication, and the realised map is an isomorphism rather than a double covering.

**Corollary (the algebra is the even Clifford algebra of the form).** The algebra is isomorphic to the even Clifford algebra of the hyperbolic plane, $\mathbb{B}_{\mathrm{red}}\cong \mathrm{Cl}^{+}(\mathbb{C}^{2},\langle\cdot,\cdot\rangle_{\mathrm{ts}})\cong\mathbb{C}\oplus\mathbb{C}$, and the versors are its spin group.

**Proof.** The even Clifford algebra of a two-dimensional non-degenerate quadratic space is the sum of two copies of the base field, the two projections being the two idempotent coordinates; the identification is the isomorphism $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\oplus\mathbb{C}$ of *Reduced Biquaternion Space*, and the versor group of the even Clifford algebra is its spin group.

## What the Multiplication Does Not Reach

**Proposition (the reflections are not multiplications).** The reflection of the hyperbolic plane that negates the $i\vec u_{\mathrm r}$-direction, $Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}\mapsto Q_{\mathrm{sc}}-i\vec u_{\mathrm r}Q_{\mathrm{vect}}$, is the tessarine sign ${}_{\mathrm{ts}}$; it is a $\mathbb{C}$-linear isometry of the form with determinant $-1$, but it is not the left multiplication by any element.

**Proof.** $\langle \breve Q_{\mathrm{ts},1},\breve Q_{\mathrm{ts},2}\rangle_{\mathrm{ts}}=\mathrm{Sc}((\breve Q_{\mathrm{ts},1})_{\mathrm{ts}}\breve Q_{\mathrm{ts},2})=\mathrm{Sc}(\breve Q_{1}\breve Q_{\mathrm{ts},2})=\mathrm{Sc}(\breve Q_{\mathrm{ts},1}\breve Q_{2})$ because the scalar part of the $\mathrm{ts}$-product is symmetric, so ${}_{\mathrm{ts}}$ preserves the form; in the basis $1,\vec u_{\mathrm r}$ it is $\operatorname{diag}(1,-1)$, of determinant $-1$. If it were $L_{P}$ for some $P=P_{0}+P_{1}i\vec u_{\mathrm r}$, then $L_{P}$ would send $1$ to $P_{0}+P_{1}i\vec u_{\mathrm r}$ and $i\vec u_{\mathrm r}$ to $P_{1}+P_{0}i\vec u_{\mathrm r}$, that is it would be the matrix $\left(\begin{smallmatrix}P_{0}&P_{1}\\ P_{1}&P_{0}\end{smallmatrix}\right)$ on the basis $(1,\vec u_{\mathrm r})$, whereas ${}_{\mathrm{ts}}$ is $\operatorname{diag}(1,-1)$; the two agree only for $P_{1}=0$ with $P_{0}=1$ in the first column, which then gives the second column $(0,1)$ and not $(0,-1)$.

**Corollary (the algebra reaches the reflections only through the involutions).** The orthogonal group of the form is realised on the algebra, its identity component by the left multiplications and its other component by the reflections: the reflection of the $i\vec u_{\mathrm r}$-direction is the involution ${}_{\mathrm{ts}}$, and the other involutions $\bar{\cdot}$ and ${}^{*}$ preserve the form only up to the coefficient conjugation. None of these reflections is a left multiplication. The Pin group, whose elements are the products of odd numbers of reflections, is not contained in the algebra either; it lies in the full Clifford algebra, whose odd part is a second copy of the algebra as a vector space.

**Proof.** The orthogonal group of a two-dimensional non-degenerate form has two components, distinguished by the determinant; the identity component is reached by the versors, and any element of the other component is a reflection composed with an element of the identity component, hence needs a reflection. The reflection of the plane is the involution negating one isotropic direction, and the involutive isometries available from the algebra's own structure are those of *The Two Involutions and the Group of Involutions*; the Clifford conjugations that give the odd elements lie in the odd part of the Clifford algebra, and the algebra is the even part by the corollary above, so an odd element is not in it.

**Remark (the contrast with the biquaternion algebra).** There the algebra is the even part of the Clifford algebra of Lorentzian space, so it composes an even number of reflections and realises the proper orthochronous Lorentz group; the reflections are again outside the algebra, in the odd slot. The reduced case is the same picture in the smallest dimension: the even part is the algebra, the versors give the identity component, and the reflections need the odd part. What is special here is that the algebra is commutative, so the even Clifford algebra is the sum of two fields and the spin group is a torus.

## Versors of the Definite Form, for Comparison

**Proposition (the versors of the definite form).** The form $\langle \breve Q\rangle_{\mathrm{ts}*}=|Q_{\mathrm{sc}}|^{2}+|Q_{\mathrm{vect}}|^{2}$ is positive definite, and the group of its multiplicative isometries is the torus $\mathbb{T}^{2}=\{P:|Q_{\mathrm{id},+}|=|Q_{\mathrm{id},-}|=1\}$, which is the maximal compact subgroup of the group of invertibles and is studied in *The Unitary Group of the Reduced Biquaternion Algebra*. The compact versor $\{P:\langle P\rangle_{\mathrm{ts}*}=1\}=S^{3}$ is not a group.

**Proof.** $\langle P \breve Q\rangle_{\mathrm{ts}*}$ equals $\tfrac12\bigl(|p|^{2}|Q_{\mathrm{id},+}|^{2}+|q|^{2}|Q_{\mathrm{id},-}|^{2}\bigr)$ in the idempotent coordinates, so $\langle\cdot\rangle_{\mathrm{ts}*}$ is preserved for all $\breve Q$ exactly when $|p|=|q|=1$. The set $\{\langle P\rangle_{\mathrm{ts}*}=1\}$ is the unit sphere of the four-real-dimensional space, and it is not closed under multiplication: for a definite form the product $\langle P \breve Q_{2}\rangle_{\mathrm{ts}*}$ is not $\langle P\rangle_{\mathrm{ts}*}\langle \breve Q_{2}\rangle_{\mathrm{ts}*}$ in general, and $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ is not multiplicative for the multiplication, unlike the reduced norm $\langle\cdot\rangle_{\mathrm{ts}}$, which is.

**Remark (the two versor groups).** The bilinear form gives the non-compact versor group $\{\langle \breve Q\rangle_{\mathrm{ts}}=1\}\cong\mathbb{C}^{\times}$, homotopy equivalent to a circle, and the definite form gives the compact group $\mathbb{T}^{2}$, homotopy equivalent to a two-torus. Both sit inside the group of invertibles $\mathbb{C}^{\times}\times\mathbb{C}^{\times}$: the first is the graph $\{q=p^{-1}\}$ of the inversion, a split torus, and the second is the product of the two unit circles, the compact maximal torus. They meet in the diagonal circle $\{(Q_{\mathrm{id},+},\bar Q_{\mathrm{id},+}):|Q_{\mathrm{id},+}|=1\}\cong \mathrm{U}(1)$, which is the $*$-unitary group of the split-complex plane $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$.

## Worked Examples

**The hyperbolic basis.** In the idempotent basis the versor $P=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},+}^{-1}\Pi_{\mathrm{id},-}$ acts on the coordinates by multiplication by $Q_{\mathrm{id},+}$ in the first and by $Q_{\mathrm{id},+}^{-1}$ in the second, so it is the hyperbolic rotation of the plane $\{i\vec u_{\mathrm r}\}$ with parameter $Q_{\mathrm{id},+}$; the reflection ${}_{\mathrm{ts}}$ exchanges the two coordinates on the $1,\vec u_{\mathrm r}$-basis and negates the $i\vec u_{\mathrm r}$-direction.

**A reflection is not a versor action.** The tessarine sign sends $1$ to $1$ and $i\vec u_{\mathrm r}$ to $-i\vec u_{\mathrm r}$; no left multiplication sends $1$ to $1$ and $i\vec u_{\mathrm r}$ to $-i\vec u_{\mathrm r}$, since left multiplication by $P$ sends $1$ to $P$ and $i\vec u_{\mathrm r}$ to $P_{\mathrm{ts}}$; the two would force $P=1$ and then $P_{\mathrm{ts}}=1\neq-i\vec u_{\mathrm r}$.

**Verification.** The Gram matrices, the scaling identity $\langle P \breve Q_{1},P \breve Q_{2}\rangle_{\mathrm{ts}}=\langle P\rangle_{\mathrm{ts}}\langle \breve Q_{1},\breve Q_{2}\rangle_{\mathrm{ts}}$, the preservation of the form by the versors, the preservation of $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ by the torus and the preservation of $\langle\cdot,\cdot\rangle_{*}$ by the group $\{pq^{*}=1\}$ were checked by recomputation on random elements of the algebra; the deviations found were at the level of the floating-point noise.

## Summary

The general tessarine bilinear form of the reduced biquaternion algebra, $\langle \breve Q_{1},\breve Q_{2}\rangle_{\mathrm{ts}}=Q_{1\mathrm{sc}}Q_{2\mathrm{sc}}-Q_{1\mathrm{vect}}Q_{2\mathrm{vect}}$, is non-degenerate and is the hyperbolic plane; in the idempotent basis its Gram matrix is the off-diagonal pair and its quadratic form is the reduced norm $\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=Q_{\mathrm{id},+}Q_{\mathrm{id},-}$. The algebra is therefore the even Clifford algebra $\mathrm{Cl}^{+}(\mathbb{C}^{2})$ of that plane, isomorphic to $\mathbb{C}\oplus\mathbb{C}$. The versors, the elements of norm one, form the split torus $\{Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},+}^{-1}\Pi_{\mathrm{id},-}\}\cong\mathbb{C}^{\times}$, abstractly the spin group $\mathrm{Spin}(2,\mathbb{C})$; the left multiplication by a versor is an isometry of the form, and the map from the versor group to the orthogonal group is an isomorphism onto the identity component $SO(2,\mathbb{C})\cong\mathbb{C}^{\times}$, the versor $Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},+}^{-1}\Pi_{\mathrm{id},-}$ going to the hyperbolic rotation of parameter $Q_{\mathrm{id},+}$ (the standard two-to-one spin covering degenerates here, because the conjugation is trivial in a commutative algebra). The multiplication reaches only the identity component: the reflections of the plane are the involutions of the algebra, the tessarine sign being the example, and they are not left multiplications; the Pin group lies in the odd part of the Clifford algebra and not in the algebra. The same algebra carries the definite form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}=|Q_{\mathrm{sc}}|^{2}+|Q_{\mathrm{vect}}|^{2}$, whose multiplicative isometries form the compact torus $\mathbb{T}^{2}$, the compact companion of the non-compact versor group.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\langle \breve Q_{1},\breve Q_{2}\rangle_{\mathrm{ts}}=\mathrm{Sc}(\breve Q_{\mathrm{ts},1}\breve Q_{2})=Q_{1\mathrm{sc}}Q_{2\mathrm{sc}}-Q_{1\mathrm{vect}}Q_{2\mathrm{vect}}$ | the general tessarine bilinear form |
| $\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=Q_{\mathrm{id},+}Q_{\mathrm{id},-}$ | the reduced norm, the quadratic form of $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$ |
| $\langle\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-}\rangle_{\mathrm{ts}}=\tfrac12$ | the hyperbolic Gram matrix in the idempotent basis |
| $\mathrm{Vers}(\mathbb{B}_{\mathrm{red}})=\{\langle \breve Q\rangle_{\mathrm{ts}}=1\}$ | the versor group, $\cong\mathbb{C}^{\times}$ |
| $L_{P}$ | the left multiplication by $P$, an isometry exactly for a versor |
| $\mathrm{Vers}(\mathbb{B}_{\mathrm{red}})\cong SO(2,\mathbb{C})$ | the versor group as the identity component, via $P\mapsto L_{P}$ |
| ${}_{\mathrm{ts}}$ | the tessarine sign, a reflection of the form, not a left multiplication |
| $\mathbb{T}^{2}=\{\lvert Q_{\mathrm{id},+}\rvert=\lvert Q_{\mathrm{id},-}\rvert=1\}$ | the torus of multiplicative isometries of the definite form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ |
| $\langle \breve Q\rangle_{\mathrm{ts}*}=\lvert Q_{\mathrm{sc}}\rvert^{2}+\lvert Q_{\mathrm{vect}}\rvert^{2}$ | the positive definite norm, the topological norm |

## Further Reading

- [Reduced Biquaternion Space](reduced-biquaternion-space.html), above this article in this category, for the idempotents and the isomorphism $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\oplus\mathbb{C}$.
- [The Four Products, Their Forms and Their Algebraic Norms](the-four-products-their-forms-and-their-algebraic-norms.html), above this article, for the four forms, their Gram matrices and the reduced norm.
- [The Two Involutions and the Group of Involutions](the-two-involutions-and-the-group-of-involutions.html), above this article, for the bar, the tessarine sign, the star and the flat that realise the reflections.
- [$M_2(\mathbb{C})$ Reduced Representation : Operators](m2c-reduced-representation-operators.html), for the operators $L_{P}$ and $R_{P}$ and their norms.
- [Reduced Biquaternion Rotations and Lorentz Transformations](reduced-biquaternion-rotations-and-lorentz-transformations.html), above this article, for the multiplicative action on the space and the isometry groups of the four forms.
- [Biquaternion Versors and the Orthogonal Group](biquaternion-versors-and-the-orthogonal-group.html), for the companion in which the algebra is the even part of the Clifford algebra of Lorentzian space.
