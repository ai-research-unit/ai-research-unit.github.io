# __Reduced Biquaternion Rotations and Lorentz Transformations__

## Introduction

This article studies the orthogonal and the Lorentz-type transformations carried by the reduced biquaternion algebra. The algebra is four-dimensional over the reals, it carries the definite Euclidean form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ of inertia $(4,0)$ and the indefinite form $\langle\cdot,\cdot\rangle_{*}$ of inertia $(2,2)$, and the elements of the algebra act on it by multiplication, which the commutativity makes the same on the left and on the right. The article records the forms and their inertias, the isometry groups, the versors and their action, the elliptic rotations in the two definite planes, the hyperbolic rotations of the split plane, the group of invertibles preserving the indefinite form, the reading of the polar form as a rotation together with a hyperbolic transformation, and the fact that the conjugation action is trivial. The treatment is purely mathematical; the word rotation is used for the elliptic action on a definite plane and the hyperbolic rotation for the dilation of the two factors reciprocally, with no physical interpretation.

Throughout the element is $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ with $Q_{\mathrm{sc}}=q_{\mathrm{sc}}+iq'_{\mathrm{sc}}$, $Q_{\mathrm{vect}}=q_{\mathrm{vect}}+iq'_{\mathrm{vect}}$, the idempotent coordinates are $Q_{\mathrm{id},+}=Q_{\mathrm{sc}}+Q_{\mathrm{vect}}$, $Q_{\mathrm{id},-}=Q_{\mathrm{sc}}-Q_{\mathrm{vect}}$, and $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$ with $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$. The basis is $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ with $i^{2}=-1$, $(i\vec u_{\mathrm r})^{2}=+1$ and $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$. The squared Euclidean norm is $\langle \breve Q\rangle_{\mathrm{ts}*}=\lvert Q_{\mathrm{sc}}\rvert^{2}+\lvert Q_{\mathrm{vect}}\rvert^{2}$, the indefinite form is $\langle \breve Q\rangle_{*}=\lvert Q_{\mathrm{sc}}\rvert^{2}-\lvert Q_{\mathrm{vect}}\rvert^{2}$, and the algebra norm is $\langle \breve Q\rangle_{\mathrm{ts}}=\breve Q \breve Q_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=Q_{\mathrm{id},+}Q_{\mathrm{id},-}$.

## The Quadratic Forms and Their Inertias

**Theorem (the forms).** The two real quadratic forms
$$
\langle \breve Q\rangle_{\mathrm{ts}*}=q_{\mathrm{sc}}^{2}+q'{}^{2}_{\mathrm{sc}}+q_{\mathrm{vect}}^{2}+q'{}^{2}_{\mathrm{vect}},\qquad \langle \breve Q\rangle_{*}=q_{\mathrm{sc}}^{2}+q'{}^{2}_{\mathrm{sc}}-q_{\mathrm{vect}}^{2}-q'{}^{2}_{\mathrm{vect}}
$$
have inertias $(4,0)$ and $(2,2)$ respectively. They are the scalar parts of the two products with the coefficient conjugation and with the star,
$$
\langle \breve Q\rangle_{\mathrm{ts}*}=\operatorname{Sc}\bigl(\breve Q\bar{\breve Q}\bigr),\qquad \langle \breve Q\rangle_{*}=\operatorname{Sc}\bigl(\breve Q \breve Q^{*}\bigr),
$$
where $\operatorname{Sc}(X+Yi\vec u_{\mathrm r})=X$ is the scalar part, and the algebra norm is complex-valued,
$$
\langle \breve Q\rangle_{\mathrm{ts}}=\breve Q \breve Q_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=\bigl(q_{\mathrm{sc}}^{2}-q'{}^{2}_{\mathrm{sc}}-q_{\mathrm{vect}}^{2}+q'{}^{2}_{\mathrm{vect}}\bigr)+2i\bigl(q_{\mathrm{sc}}q'_{\mathrm{sc}}-q_{\mathrm{vect}}q'_{\mathrm{vect}}\bigr)=Q_{\mathrm{id},+}Q_{\mathrm{id},-},
$$
whose real part and imaginary part are each a form of inertia $(2,2)$. The forms $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ and $\langle\cdot,\cdot\rangle_{*}$ are related to the two complex coefficients by $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}=\lvert Q_{\mathrm{sc}}\rvert^{2}+\lvert Q_{\mathrm{vect}}\rvert^{2}$ and $\langle\cdot,\cdot\rangle_{*}=\lvert Q_{\mathrm{sc}}\rvert^{2}-\lvert Q_{\mathrm{vect}}\rvert^{2}$, and in the idempotent coordinates
$$
K=\tfrac12\bigl(\lvert Q_{\mathrm{id},+}\rvert^{2}+\lvert Q_{\mathrm{id},-}\rvert^{2}\bigr),\qquad H=\operatorname{Re}(Q_{\mathrm{id},+}\bar Q_{\mathrm{id},-}).
$$

*Proof.* The coordinate expressions are the definitions; the inertia of $\langle\cdot\rangle_{\mathrm{ts}*}$ is $(4,0)$ because it is a sum of four squares; the form $\langle\cdot,\cdot\rangle_{*}$ is a sum of two squares minus two squares, hence of inertia $(2,2)$; multiplying out $\breve Q\bar{\breve Q}$ and $\breve Q \breve Q^{*}$ in the basis $1,\vec u_{\mathrm r}$ and taking the scalar part gives the two displays; the real and the imaginary parts of $\langle\cdot\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}$ are computed directly and are indefinite of type $(2,2)$; and $\lvert Q_{\mathrm{sc}}\rvert^{2}\pm\lvert Q_{\mathrm{vect}}\rvert^{2}=\tfrac12(\lvert Q_{\mathrm{id},+}\rvert^{2}+\lvert Q_{\mathrm{id},-}\rvert^{2})\pm\operatorname{Re}(Q_{\mathrm{id},+}\bar Q_{\mathrm{id},-})$ from $Q_{\mathrm{sc}}=\tfrac12(Q_{\mathrm{id},+}+Q_{\mathrm{id},-})$, $Q_{\mathrm{vect}}=\tfrac12(Q_{\mathrm{id},+}-Q_{\mathrm{id},-})$.

**Corollary (the two forms are the natural ones).** The form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ is the Euclidean norm used throughout the corpus, and the form $\langle\cdot,\cdot\rangle_{*}$ is the indefinite form whose definite and split parts correspond to the definite generator $i$ and the split generator $i\vec u_{\mathrm r}$; the algebra is thus simultaneously a Euclidean and a Lorentz-type object, and both structures are read in the four real coordinates.

*Proof.* The identifications are the coordinate expressions of the theorem, and the definiteness of the $i$-directions against the indefiniteness of the $i\vec u_{\mathrm r}$-directions is visible in the signs of $\langle\cdot\rangle_{*}$.

## The Isometry Groups

**Definition.** The **isometry group** of a quadratic form $F$ on the algebra is $O(F)=\{g\in\mathrm{GL}_{4}(\mathbb{R}):F\circ g=F\}$, and the algebra **realises** a subgroup $G\subset O(F)$ when there is a homomorphism $G\to O(F)$ given by the multiplication action of invertibles.

**Theorem (the orthogonal groups and the realised subgroups).** The isometry group of $\langle\cdot\rangle_{\mathrm{ts}*}$ is $O(4)$, of dimension six, with maximal compact subgroup $O(4)$ itself; the isometry group of $\langle\cdot\rangle_{*}$ is $O(2,2)$, of dimension six, with maximal compact subgroup $O(2)\times O(2)$ and identity component $\mathrm{SO}(2,2)_{0}\cong(SL_{2}(\mathbb{R})\times SL_{2}(\mathbb{R}))/\{\pm1\}$. By multiplication the algebra realises inside $O(K)$ the **torus**
$$
T^{2}=\{\breve Q\in{\mathbb{B}_{\mathrm{red}}}^{\times}:\lvert Q_{\mathrm{id},+}\rvert=\lvert Q_{\mathrm{id},-}\rvert=1\},
$$
which is a maximal torus of $O(4)$, and inside $O(H)$ the two-real-dimensional group
$$
\{p\,\Pi_{\mathrm{id},+}+\bar p^{-1}\,\Pi_{\mathrm{id},-}:p\in\mathbb{C}^{\times}\}\cong\mathbb{C}^{\times},
$$
whose compact part is the diagonal circle $\{e^{i\theta}\}$.

*Proof.* The orthogonal groups of the two forms are the classical ones, of dimension $n(n-1)/2=6$ for a four-dimensional form, and the maximal compact subgroup of $O(2,2)$ is the product of the two $O(2)$ factors of the diagonalisation. An element $P=p\Pi_{\mathrm{id},+}+q\Pi_{\mathrm{id},-}$ acts on $\langle\cdot\rangle_{\mathrm{ts}*}$ by $\langle P \breve Q\rangle_{\mathrm{ts}*}=\tfrac12(\lvert p\rvert^{2}\lvert Q_{\mathrm{id},+}\rvert^{2}+\lvert q\rvert^{2}\lvert Q_{\mathrm{id},-}\rvert^{2})$, which equals $\langle \breve Q\rangle_{\mathrm{ts}*}$ for all $\breve Q$ exactly when $\lvert p\rvert=\lvert q\rvert=1$; it acts on the indefinite form by $\langle P \breve Q\rangle_{*}=\operatorname{Re}\bigl(p\bar q\,Q_{\mathrm{id},+}\bar Q_{\mathrm{id},-}\bigr)$, which equals $\langle \breve Q\rangle_{*}=\operatorname{Re}(Q_{\mathrm{id},+}\bar Q_{\mathrm{id},-})$ for all $\breve Q$ exactly when $p\bar q=1$, that is $q=\bar p^{-1}$; the two conditions give the two displayed groups, and the compact part of the second is the set of its elements with both moduli equal to one, that is the elements $p=q$ on the unit circle.

**Corollary (only the diagonal subgroups are realised).** Because the algebra is commutative, the multiplication acts diagonally on the two idempotent factors and never permutes them, so a realised subgroup never exchanges the two factors and is a proper subgroup of the full orthogonal group. The realised subgroups are the torus $T^{2}$ inside $O(K)$ and the group $\mathbb{C}^{\times}$ inside $O(H)$, and their intersection is the diagonal circle. The torus preserves also the companion form $S=\tfrac12(\lvert Q_{\mathrm{id},+}\rvert^{2}-\lvert Q_{\mathrm{id},-}\rvert^{2})$ of inertia $(2,2)$, since a versor preserves each modulus separately.

*Proof.* Left multiplication acts on the idempotent coordinates by the diagonal matrix with entries $p,q$, so the image of the group of invertibles in $\mathrm{GL}_{4}(\mathbb{R})$ is diagonal; the conditions of the theorem select the two displayed subgroups, which are diagonal and therefore contain no permutation of the factors; the diagonal circle is the set of the elements with $\lvert p\rvert=\lvert q\rvert=1$ and $q=\bar p^{-1}$, that is $p=q$ on the unit circle; and $S$ is preserved because $\lvert pQ_{\mathrm{id},+}\rvert^{2}=\lvert Q_{\mathrm{id},+}\rvert^{2}$ and $\lvert qQ_{\mathrm{id},-}\rvert^{2}=\lvert Q_{\mathrm{id},-}\rvert^{2}$ for a versor.

## The Versors and Their Action

**Definition.** A **versor** is invertible $P=p\Pi_{\mathrm{id},+}+q\Pi_{\mathrm{id},-}$ with $\lvert p\rvert=\lvert q\rvert=1$; the versors form the group $T^{2}$.

**Theorem (the action of a versor).** Every versor has the form
$$
\boxed{\;
P=e^{i\theta}\Pi_{\mathrm{id},+}+e^{i\theta_{\mathrm{pha}}}\Pi_{\mathrm{id},-},\qquad \theta,\theta_{\mathrm{bst}}\in\mathbb{R}
\;},
$$
it preserves the Euclidean form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$, it acts by left multiplication as the diagonal map
$$
\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}\;\longmapsto\;e^{i\theta}Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+e^{i\theta_{\mathrm{pha}}}Q_{\mathrm{id},-}\Pi_{\mathrm{id},-},
$$
and it scales the algebra norm by $\langle P\rangle_{\mathrm{ts}}=e^{i(\theta+\theta_{\mathrm{pha}})}$. Among the versors, exactly those with $\theta=\theta_{\mathrm{pha}}$, that is the diagonal circle, preserve the indefinite form $\langle\cdot,\cdot\rangle_{*}$ as well.

*Proof.* an invertible element with both coordinate moduli equal to one has each coordinate on the unit circle, giving the displayed form; the action is the diagonal multiplication by the two coordinates, which preserves the two moduli, hence $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}=\tfrac12(\lvert Q_{\mathrm{id},+}\rvert^{2}+\lvert Q_{\mathrm{id},-}\rvert^{2})$ and the companion form $S$, and multiplies the product $Q_{\mathrm{id},+}Q_{\mathrm{id},-}$, hence $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$ by $pq=e^{i(\theta+\theta_{\mathrm{pha}})}$; the indefinite form transforms by $\langle P \breve Q\rangle_{*}=\operatorname{Re}(e^{i(\theta-\theta_{\mathrm{pha}})}Q_{\mathrm{id},+}\bar Q_{\mathrm{id},-})$, which equals $\langle \breve Q\rangle_{*}$ for all $\breve Q$ exactly when $\theta=\theta_{\mathrm{pha}}$.

**Corollary (the kernel and the stabiliser of the forms).** The action of $T^{2}$ is faithful, and the pair $(\theta,\theta_{\mathrm{pha}})$ is determined modulo $2\pi$ in each entry; the versors act on the algebra as the diagonal $*$-unitary transformations of the two complex factors, and the subgroup fixing $\langle\cdot\rangle_{*}$ is the diagonal circle, which is also the compact part of the realised group $\mathbb{C}^{\times}$ of $O(H)$.

*Proof.* If the action is the identity then $e^{i\theta}=e^{i\theta_{\mathrm{pha}}}=1$, so the representation has trivial kernel, and the phases are determined modulo the full turn; the subgroup fixing $\langle\cdot\rangle_{*}$ is the set $\theta=\theta_{\mathrm{pha}}$ by the theorem, which is the diagonal circle and agrees with the compact part found in the isometry theorem.

## The Elliptic Rotations in the Two Factors

**Theorem (the two definite planes).** The algebra carries the two independent definite directions $i$ and $-\vec u_{\mathrm r}$, both with square $-1$, and the exponentials
$$
e^{i\theta}=\cos\theta+i\sin\theta,\qquad e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}=\cos\theta_{\mathrm{pha}}-\vec u_{\mathrm r}\sin\theta_{\mathrm{pha}}
$$
generate the two elliptic subgroups in the planes $\mathbb{R}\{1,i\}$ and $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$. Their product is the whole torus $T^{2}$:
$$
e^{i\theta}e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}=e^{i(\theta+\theta_{\mathrm{pha}})}\Pi_{\mathrm{id},+}+e^{i(\theta-\theta_{\mathrm{pha}})}\Pi_{\mathrm{id},-},
$$
so the two elliptic rotations produce the diagonal phases $(\theta+\theta_{\mathrm{pha}},\theta-\theta_{\mathrm{pha}})$ of the two idempotent factors.

*Proof.* The closed forms are the Euler formulas in the two definite planes; the coordinates of $-\vec u_{\mathrm r}$ are $(i,-i)$, so $e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}$ has coordinates $(e^{i\theta_{\mathrm{pha}}},e^{-i\theta_{\mathrm{pha}}})$, and multiplying by the coordinates $(e^{i\theta},e^{i\theta})$ of $e^{i\theta}$ gives the displayed pair; as $\theta,\theta_{\mathrm{bst}}$ vary the pair sweeps the whole torus.

**Corollary (the two rotations of the two factors).** Each idempotent factor, $\mathbb{C}\Pi_{\mathrm{id},+}$ or $\mathbb{C}\Pi_{\mathrm{id},-}$, carries its own complex plane, and the torus acts on it by the rotation of that plane; the two rotations are independent, and their product is the general versor action. This is the precise sense in which the reduced biquaternion algebra carries **two** rotations, one per factor. The two circles act differently on the forms: the diagonal circle $e^{i\theta}$ preserves both $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ and $\langle\cdot,\cdot\rangle_{*}$, while the second circle $e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}$ preserves $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ but not $\langle\cdot,\cdot\rangle_{*}$.

*Proof.* The first coordinate of the algebra is a complex number on which the action is the rotation by the phase $\theta+\theta_{\mathrm{pha}}$, and the second coordinate is a complex number on which the action is the rotation by $\theta-\theta_{\mathrm{pha}}$; the map from the pair of phases to the pair of rotations is invertible; and the two form statements are those of the versor theorem.

## The Hyperbolic Rotations and the Split Plane

**Theorem (the hyperbolic rotation).** The element $i\vec u_{\mathrm r}$ has $(i\vec u_{\mathrm r})^{2}=+1$, so
$$
\boxed{\;
e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}=\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}}
\;}
$$
generates a non-compact one-parameter subgroup of hyperbolic rotations, and its action on the split complex plane $S_{i\vec u_{\mathrm r}}=\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ is
$$
a+bi\vec u_{\mathrm r}\;\longmapsto\;(a\cosh\theta_{\mathrm{bst}}+b\sinh\theta_{\mathrm{bst}})+(a\sinh\theta_{\mathrm{bst}}+b\cosh\theta_{\mathrm{bst}})\,i\vec u_{\mathrm r} ,
$$
which preserves the form $\langle a+bi\vec u_{\mathrm r}\rangle_{*}=a^{2}-b^{2}$ and the form $\langle a+bi\vec u_{\mathrm r}\rangle_{\mathrm{ts}}=a^{2}-b^{2}$. In the idempotent coordinates the same action dilates the two factors reciprocally,
$$
(Q_{\mathrm{id},+},Q_{\mathrm{id},-})\;\longmapsto\;(e^{\theta_{\mathrm{bst}}}Q_{\mathrm{id},+},\;e^{-\theta_{\mathrm{bst}}}Q_{\mathrm{id},-}).
$$

*Proof.* The closed form of the exponential is the hyperbolic one; multiplying out $(\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}})(a+bi\vec u_{\mathrm r})$ and using $(i\vec u_{\mathrm r})^{2}=1$ gives the displayed transformation; the two invariants are computed from the result; and the coordinates of $e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}$ are $(e^{\theta_{\mathrm{bst}}},e^{-\theta_{\mathrm{bst}}})$, which give the reciprocal dilation.

**Corollary (the hyperbolic rotation is not compact, and its two forms).** The hyperbolic rotation preserves the indefinite form $\langle\cdot,\cdot\rangle_{*}$ and the algebra norm $\langle\cdot\rangle_{\mathrm{ts}}$ but not the Euclidean form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$, which it scales; it is the Lorentz-type transformation carried by the split generator $i\vec u_{\mathrm r}$. The elliptic rotation $e^{i\theta}$ preserves both $\langle\cdot\rangle_{\mathrm{ts}*}$ and $\langle\cdot\rangle_{*}$ and scales $\langle\cdot\rangle_{\mathrm{ts}}$ by $e^{2i\theta}$, while the elliptic rotation $e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}$ preserves $\langle\cdot\rangle_{\mathrm{ts}*}$ and $\langle\cdot\rangle_{\mathrm{ts}}$ but not $\langle\cdot\rangle_{*}$.

*Proof.* For $\breve Q=a+bi\vec u_{\mathrm r}$ one has $\langle e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}\breve Q\rangle_{\mathrm{ts}*}=a^{2}\cosh2\theta_{\mathrm{bst}}+2ab\sinh2\theta_{\mathrm{bst}}+b^{2}\cosh2\theta_{\mathrm{bst}}$, which differs from $\langle \breve Q\rangle_{\mathrm{ts}*}$ for $b\neq0$, while $\langle\cdot\rangle_{*}$ and $\langle\cdot\rangle_{\mathrm{ts}}$ are preserved because the coordinates of $e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}$ are $(e^{\theta_{\mathrm{bst}}},e^{-\theta_{\mathrm{bst}}})$ and their product is $1$; the diagonal circle has coordinates $(e^{i\theta},e^{i\theta})$, whose product is $e^{2i\theta}$ and which preserves $\langle\cdot\rangle_{*}$; and $e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}$ has coordinates $(e^{i\theta_{\mathrm{pha}}},e^{-i\theta_{\mathrm{pha}}})$, whose product is $1$, and it changes $\langle\cdot\rangle_{*}$ by the phase $e^{2i\theta_{\mathrm{bst}}}$.

**The split plane in hyperbolic coordinates.** The plane $S_{i\vec u_{\mathrm r}}$ is the split complex plane, whose group of invertibles of norm one is the hyperbola $\langle \breve Q\rangle_{*}=1$; the hyperbolic rotation acts on this hyperbola by translation of the hyperbolic parameter, so it is the one-parameter group of the hyperbola, and the Lorentz-type structure of the plane is carried by $i\vec u_{\mathrm r}$.

## The Group of Invertibles Preserving the Indefinite Form

**Theorem (the group preserving the indefinite form).** In the idempotent coordinates the indefinite form is $\langle\cdot,\cdot\rangle_{*}=\operatorname{Re}(Q_{\mathrm{id},+}\bar Q_{\mathrm{id},-})$, and an invertible element $P=p\Pi_{\mathrm{id},+}+q\Pi_{\mathrm{id},-}$ acts on it by $\langle P \breve Q\rangle_{*}=\operatorname{Re}\bigl(p\bar q\,Q_{\mathrm{id},+}\bar Q_{\mathrm{id},-}\bigr)$. Consequently $P$ preserves $\langle\cdot\rangle_{*}$ exactly when $p\bar q=1$, that is $q=\bar p^{-1}$, and the invertibles preserving $\langle\cdot,\cdot\rangle_{*}$ form the group
$$
\{p\,\Pi_{\mathrm{id},+}+\bar p^{-1}\,\Pi_{\mathrm{id},-}:p\in\mathbb{C}^{\times}\}\cong\mathbb{C}^{\times},
$$
of real dimension two, acting on the pair of coordinates by $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})\mapsto(pQ_{\mathrm{id},+},\bar p^{-1}Q_{\mathrm{id},-})$. This group contains the hyperbolic one-parameter subgroup $\{e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}\}$, corresponding to the real positive values $p=e^{\theta_{\mathrm{bst}}}$, and the diagonal circle $\{e^{i\theta}\}$, corresponding to $\lvert p\rvert=1$.

*Proof.* The transformation of $\langle\cdot\rangle_{*}$ is the multiplication of $Q_{\mathrm{id},+}\bar Q_{\mathrm{id},-}$ by $p\bar q$; for the value of $\langle\cdot\rangle_{*}$ to be unchanged for every $\breve Q$ the factor must be $1$, which is the condition $q=\bar p^{-1}$; the parametrisation by $p$ is one-to-one, and the coordinates of $e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}$ are $(e^{\theta_{\mathrm{bst}}},e^{-\theta_{\mathrm{bst}}})$ with $e^{-\theta_{\mathrm{bst}}}=\overline{e^{\theta_{\mathrm{bst}}}}^{-1}$, and those of $e^{i\theta}$ are $(e^{i\theta},e^{i\theta})$ with $e^{i\theta}=\overline{e^{i\theta}}^{-1}$.

**Corollary (the Lorentz group of the indefinite form and its realised subgroup).** The full isometry group of $\langle\cdot,\cdot\rangle_{*}$ is the six-dimensional $O(2,2)$, and the algebra realises inside it the two-dimensional group $\mathbb{C}^{\times}$, whose compact part is the circle and whose non-compact part is the hyperbolic line; it is neither the whole of $O(2,2)$ nor a maximal compact subgroup of it. The non-realised part contains, for instance, the exchange $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})\mapsto(Q_{\mathrm{id},-},Q_{\mathrm{id},+})$ and the simultaneous conjugation $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})\mapsto(\bar Q_{\mathrm{id},+},\bar Q_{\mathrm{id},-})$, both of which preserve $\langle\cdot\rangle_{*}$ and neither of which is a multiplication by an algebra element.

*Proof.* The realised group is the one computed in the theorem, of dimension two; the exchange and the conjugation preserve $\operatorname{Re}(Q_{\mathrm{id},+}\bar Q_{\mathrm{id},-})$ and are not of the form $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})\mapsto(pQ_{\mathrm{id},+},\bar p^{-1}Q_{\mathrm{id},-})$, which keeps the two coordinates separate and multiplies them by factors of mutually reciprocal modulus.

## The Triviality of Conjugation

**Theorem (conjugation is the identity).** For any invertible $P$ and any $\breve Q$,
$$
P \breve Q P^{-1}=\breve Q ,
$$
since the algebra is commutative. Consequently the conjugation action, the orbit of an element under the group of invertibles, is a single point, and the two-sided actions $\breve Q\mapsto P \breve Q P_{\mathrm{ts}}$ and $\breve Q\mapsto P \breve Q P^{*}$ reduce to multiplications: $P \breve Q P_{\mathrm{ts}}=\langle P\rangle_{\mathrm{ts}}\,\breve Q$ and $P \breve Q P^{*}=\bigl(p\bar q\,\Pi_{\mathrm{id},+}+q\bar p\,\Pi_{\mathrm{id},-}\bigr)\breve Q$ for $P=p\Pi_{\mathrm{id},+}+q\Pi_{\mathrm{id},-}$.

*Proof.* Commutativity gives $P \breve Q P^{-1}=PP^{-1}\breve Q=\breve Q$; multiplying out the two such operators expressions in the idempotent coordinates gives $\langle P\rangle_{\mathrm{ts}}\breve Q=(pq)\breve Q$ and $(p\bar q,q\bar p)\breve Q$ respectively.

**Corollary (the contrast with the biquaternion case).** In the quaternion and biquaternion cases the conjugation $P \breve Q P^{-1}$ is the rotation action and the two-sided operator is the proper rotation of the Euclidean three-space; here conjugation is trivial and the only non-trivial action is multiplication. This is the geometric face of the commutativity of the algebra: the rotation group must be realised by the multiplicative action and not by conjugation, and therefore only the diagonal subgroups appear.

*Proof.* The quaternion conjugation action is the double cover of the rotation group, and its non-triviality rests on the anticommutation of the imaginary units; the reduced biquaternion algebra has no anticommutation, so the conjugation collapses and the multiplicative action is the only one.

## The Polar Form as a Rotation and a Hyperbolic Transformation

**Theorem (the factorisation of the polar form).** The polar form of an element, established in *Modulus–Unit Polar Decomposition of Reduced Biquaternions*, is
$$
\boxed{\;
\breve Q=\varrho_{1}e^{i\theta_{1}}\Pi_{\mathrm{id},+}+\varrho_{2}e^{i\theta_{2}}\Pi_{\mathrm{id},-},\qquad \varrho_{1},\varrho_{2}\ge0,\quad \theta_{1},\theta_{2}\in(-\pi,\pi]
\;}.
$$
Setting
$$
\varrho=\sqrt{\varrho_{1}\varrho_{2}},\qquad \theta_{\mathrm{bst}}=\tfrac12\log\frac{\varrho_{1}}{\varrho_{2}},\qquad
\theta=\tfrac12(\theta_{1}+\theta_{2}),\qquad \theta_{\mathrm{pha}}=\tfrac12(\theta_{1}-\theta_{2}),
$$
it becomes
$$
\breve Q=\varrho\;e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}\;e^{i\theta}\;e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}},
$$
the four factors commuting. For an element of modulus one ($\varrho_{1}\varrho_{2}=1$) one has $\varrho=1$, and it is the product of a hyperbolic rotation and two elliptic rotations,
$$
\breve Q=e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}\,e^{i\theta}\,e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}};
$$
a general unit is $\breve Q=\varrho\,e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}e^{i\theta}e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}$ with the scale $\varrho=\sqrt{\varrho_{1}\varrho_{2}}>0$.

*Proof.* The coordinates of the four factors are $(\varrho,\varrho)$ for the scale, $(e^{\theta_{\mathrm{bst}}},e^{-\theta_{\mathrm{bst}}})$ for $e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}$, $(e^{i\theta},e^{i\theta})$ for $e^{i\theta}$ and $(e^{i\theta_{\mathrm{pha}}},e^{-i\theta_{\mathrm{pha}}})$ for $e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}$, since $i\vec u_{\mathrm r}$ has coordinates $(1,-1)$ and $-\vec u_{\mathrm r}$ has coordinates $(i,-i)$; multiplying the four coordinate pairs gives $\bigl(\varrho e^{\theta_{\mathrm{bst}}}e^{i(\theta+\theta_{\mathrm{pha}})},\varrho e^{-\theta_{\mathrm{bst}}}e^{i(\theta-\theta_{\mathrm{pha}})}\bigr)$, which is the polar form with $\varrho_{1}=\varrho e^{\theta_{\mathrm{bst}}}$ and $\theta_{1}=\theta+\theta_{\mathrm{pha}}$, $\varrho_{2}=\varrho e^{-\theta_{\mathrm{bst}}}$ and $\theta_{2}=\theta-\theta_{\mathrm{pha}}$, and the two pairs are equivalent by the displayed definitions.

**Corollary (the rotation-versus-hyperbolic reading).** The polar form is therefore the product of three commuting factors of distinct types: the **scale** $\varrho$, which dilates both coordinates; the **hyperbolic rotation** $e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}$, which is the Lorentz-type transformation dilating the two coordinates reciprocally and preserving the indefinite form $\langle\cdot,\cdot\rangle_{*}$; and the **elliptic rotation** $e^{i\theta}e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}$, which is the versor, preserving the Euclidean form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$. The hyperbolic parameter is $\theta_{\mathrm{bst}}=\tfrac12\log(\varrho_{1}/\varrho_{2})$, read as the logarithm of the ratio of the two scales, and the rotation parameters are the sum and the difference of the two phases.

*Proof.* The types are those of the three factors: the scale multiplies both coordinates by $\varrho$; the factor $e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}$ preserves $\langle\cdot\rangle_{*}$ by the reciprocal dilation; and the factor $e^{i\theta}e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}$ lies in the torus $T^{2}$ and preserves $\langle\cdot\rangle_{\mathrm{ts}*}$; the parameters are the ones defined in the theorem.

## The Relation to the Biquaternion and Split-Biquaternion Cases

The biquaternion algebra carries the two-sided action $Q\mapsto PQP^{-1}$ with $P$ a versor, which is the double cover of the rotation group of the Euclidean three-space and, in its Lorentz form, of the Lorentz group of the four-dimensional quadratic space; the conjugation is non-trivial and the two-sided operator is the geometric action. The split biquaternion algebra carries the product of two such rotations, one per quaternion half, with the Lorentz-type transformations distributed over the two halves, and the geometry is the product of the two rotation structures. The reduced biquaternion algebra is the commutative case in which the conjugation collapses to the identity, the multiplicative action is diagonal on the two complex factors, the realised groups are the torus in the orthogonal group of $\langle\cdot\rangle_{\mathrm{ts}*}$ and the group $\mathbb{C}^{\times}$ in the orthogonal group of $\langle\cdot\rangle_{*}$, and the two elliptic rotations of the factors replace the single three-dimensional rotation of the non-commutative cases. What is lost is the three-dimensional rotation group and its Lorentz counterpart; what remains is the diagonal structure of the two factors, which is exact and explicit.

## Summary

The reduced biquaternion algebra carries the definite Euclidean form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ of inertia $(4,0)$, the scalar part of $\breve Q\bar{\breve Q}$, and the indefinite form $\langle\cdot,\cdot\rangle_{*}$ of inertia $(2,2)$, the scalar part of $\breve Q \breve Q^{*}$; the algebra norm $\langle\cdot\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=Q_{\mathrm{id},+}Q_{\mathrm{id},-}$ is complex-valued, with its real and imaginary parts also forms of inertia $(2,2)$. The isometry groups of $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ and $\langle\cdot,\cdot\rangle_{*}$ are the six-dimensional $O(4)$ and $O(2,2)$; by multiplication the algebra realises inside $O(K)$ the two-dimensional torus $T^{2}=\{\lvert Q_{\mathrm{id},+}\rvert=\lvert Q_{\mathrm{id},-}\rvert=1\}$, a maximal torus, and inside $O(H)$ the two-dimensional group $\{p\Pi_{\mathrm{id},+}+\bar p^{-1}\Pi_{\mathrm{id},-}\}\cong\mathbb{C}^{\times}$, whose compact part is the diagonal circle. The versors are the elements of the torus; they preserve $\langle\cdot\rangle_{\mathrm{ts}*}$ and act diagonally on the two idempotent factors, they scale the algebra norm, and among them exactly the diagonal circle preserves $\langle\cdot\rangle_{*}$. The elliptic rotations are the exponentials of the two definite directions $i$ and $-\vec u_{\mathrm r}$, whose product generates the whole torus and acts by the pair of phases $(\theta+\theta_{\mathrm{pha}},\theta-\theta_{\mathrm{pha}})$ on the two factors, so that the algebra carries exactly two independent rotations, one per factor. The hyperbolic rotation is the exponential of the split direction $i\vec u_{\mathrm r}$, $e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}=\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}}$, which preserves $\langle\cdot\rangle_{*}$ and $\langle\cdot\rangle_{\mathrm{ts}}$ but not $\langle\cdot\rangle_{\mathrm{ts}*}$, and which acts on the split complex plane as the ordinary hyperbolic rotation and on the two factors as the reciprocal dilation $(e^{\theta_{\mathrm{bst}}}Q_{\mathrm{id},+},e^{-\theta_{\mathrm{bst}}}Q_{\mathrm{id},-})$. The invertibles preserving $\langle\cdot\rangle_{*}$ are exactly the elements $\{p\Pi_{\mathrm{id},+}+\bar p^{-1}\Pi_{\mathrm{id},-}\}$, a two-dimensional subgroup of the six-dimensional $O(2,2)$ containing the hyperbolic line and the diagonal circle, the remaining isometries, such as the exchange and the conjugation of the two coordinates, being unavailable because the multiplication is diagonal. Conjugation is the identity, since the algebra is commutative, and the two-sided actions reduce to multiplications by the algebra norm and by a diagonal element. The polar form reads as the product of a scale, a hyperbolic rotation and two elliptic rotations, $\breve Q=\varrho\,e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}\,e^{i\theta}\,e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}$, with the hyperbolic parameter the logarithm of the ratio of the two scales and the rotation parameters the sum and the difference of the two phases, which is the precise sense in which the polar form is a rotation together with a hyperbolic Lorentz-type transformation. Against the biquaternion and split biquaternion cases, whose conjugation and two-sided operator give the three-dimensional rotation group and its Lorentz counterpart, the reduced biquaternion algebra realises only the diagonal subgroups, the torus of the Euclidean form and the group $\mathbb{C}^{\times}$ of the indefinite one.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}=q_{\mathrm{sc}}^{2}+q'{}^{2}_{\mathrm{sc}}+q_{\mathrm{vect}}^{2}+q'{}^{2}_{\mathrm{vect}}$ | Euclidean form, inertia $(4,0)$ |
| $\langle\cdot,\cdot\rangle_{*}=q_{\mathrm{sc}}^{2}+q'{}^{2}_{\mathrm{sc}}-q_{\mathrm{vect}}^{2}-q'{}^{2}_{\mathrm{vect}}$ | Indefinite form, inertia $(2,2)$ |
| $\langle\cdot,\cdot\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=Q_{\mathrm{id},+}Q_{\mathrm{id},-}$ | Algebra norm, complex-valued |
| $O(K)=O(4)$, $O(H)=O(2,2)$ | Isometry groups, dimension six |
| $T^{2}=\{\lvert Q_{\mathrm{id},+}\rvert=\lvert Q_{\mathrm{id},-}\rvert=1\}$ | Realised torus of versors, a maximal torus of $O(4)$ |
| $\{p\Pi_{\mathrm{id},+}+\bar p^{-1}\Pi_{\mathrm{id},-}\}\cong\mathbb{C}^{\times}$ | Realised group of the indefinite form |
| $e^{i\theta}$, $e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}$ | Elliptic rotations of the two definite planes |
| $e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}=\cosh\theta_{\mathrm{bst}}+i\vec u_{\mathrm r}\sinh\theta_{\mathrm{bst}}$ | Hyperbolic rotation |
| $\breve Q=\varrho\,e^{i\vec u_{\mathrm r}\theta_{\mathrm{bst}}}\,e^{i\theta}\,e^{-\vec u_{\mathrm r}\theta_{\mathrm{pha}}}$ | Polar form as scale, hyperbolic rotation and elliptic rotations |
| $P \breve Q P^{-1}=\breve Q$ | Triviality of conjugation |

## Further Reading

- Pertti Lounesto, *Clifford Algebras and Spinors*, 2nd edition (Cambridge University Press, 2001), for the orthogonal and Lorentz-type groups of a quadratic space and the versor action.
- Sigurdur Helgason, *Differential Geometry, Lie Groups and Symmetric Spaces* (Academic Press, 1978), for the orthogonal groups, their maximal compact subgroups and the symmetric space structure.
- F. Reese Harvey, *Spinors and Calibrations* (Academic Press, 1990), for the rotation and Lorentz actions of the hypercomplex algebras.
- G. Baley Price, *An Introduction to Multicomplex Spaces and Functions* (Marcel Dekker, 1991), for the quadratic forms and the multiplicative action of the multicomplex algebra.
- M. Elena Luna-Elizarrarás, Michael Shapiro, Daniele C. Struppa and Adrian Vajiac, *Bicomplex Holomorphic Functions* (Birkhäuser, 2015), for the diagonal action on the two idempotent factors.
