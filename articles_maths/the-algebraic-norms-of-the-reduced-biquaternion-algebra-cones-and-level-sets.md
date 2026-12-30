# __The Algebraic Norms of the Reduced Biquaternion Algebra: Cones and Level Sets__

## Introduction

The reduced biquaternion algebra carries four **algebraic norms**, the diagonal parts of the four forms:
$$
\langle\breve Q\rangle=Q_t^{2}-Q_r^{2},\qquad \langle\breve Q\rangle_{\mathrm{ts}}=Q_t^{2}+Q_r^{2},\qquad
\langle\breve Q\rangle_{*}=|Q_t|^{2}-|Q_r|^{2},\qquad \langle\breve Q\rangle_{\mathrm{ts}*}=|Q_t|^{2}+|Q_r|^{2}.
$$
They are quadratic (or Hermitian quadratic) maps $\mathbb{B}_{\mathrm{red}}\to\mathbb C$ or $\to\mathbb R$; this article reads their geometry: the level sets, the null cones, the sign regions, the multiplicativity of the tessarine norm and the closure of its cone, the restrictions to the remarkable planes, and the readings in the matrix model.

**The results.**
1. In the idempotent coordinates $Q_\pm=Q_t\mp iQ_r$ the four norms are
$$
\langle\breve Q\rangle=\tfrac12\bigl(Q_+^{2}+Q_-^{2}\bigr),\quad \langle\breve Q\rangle_{\mathrm{ts}}=Q_+Q_-,\quad
\langle\breve Q\rangle_{*}=\mathrm{Re}\bigl(Q_+\bar Q_-\bigr),\quad \langle\breve Q\rangle_{\mathrm{ts}*}=\tfrac12\bigl(|Q_+|^{2}+|Q_-|^{2}\bigr).
$$
2. **The definite norm.** $\langle\cdot\rangle_{\mathrm{ts}*}$ is positive definite: $|Q_t|^2+|Q_r|^2$; the level sets are the spheres $\sqrt c\,S^{3}$ for $c>0$, the point $\{0\}$ at $c=0$, and empty for $c<0$. Its null set is $\{0\}$.
3. **The plain sesquilinear norm.** $\langle\cdot\rangle_{*}$ has signature $(2,2)$: $q_1^{2}+q_2^{2}-q_3^{2}-q_4^{2}$ in the real coordinates $Q_t=q_1+iq_2$, $Q_r=q_3+iq_4$. Its level sets are the hyperboloids $|Q_t|^{2}=c+|Q_r|^{2}$ (for $c\neq0$ homeomorphic to $S^{1}\times\mathbb R^{2}$) and the cone $|Q_t|=|Q_r|$ at $c=0$: the cone over the Clifford torus $T^{2}\subset S^{3}$, which contains the two idempotent lines.
4. **The tessarine bilinear norm.** $\langle\cdot\rangle_{\mathrm{ts}}$ is the determinant of the matrix model, $\det\mathsf M(\breve Q)$, and it is **multiplicative**: $\langle\breve Q_{1}\breve Q_{2}\rangle_{\mathrm{ts}}=\langle\breve Q_{1}\rangle_{\mathrm{ts}}\langle\breve Q_{2}\rangle_{\mathrm{ts}}$. Its null cone is the union of the two idempotent lines, $\mathbb C\Pi_{\mathrm{id},++}\cup\mathbb C\Pi_{\mathrm{id},--}$ — the non-invertible set — and it is closed under multiplication. Its level sets at $c\neq0$ are affine conics isomorphic to $\mathbb C^{*}$.
5. **The plain bilinear norm.** $\langle\cdot\rangle=Q_t^{2}-Q_r^{2}$ is not multiplicative; its null cone is the union of the two complex lines $\mathbb C(1+\vec u_{\mathrm r})\cup\mathbb C(1-\vec u_{\mathrm r})$, different from the zero-divisor lines, and it is not closed under multiplication: $(1+\vec u_{\mathrm r})(1-\vec u_{\mathrm r})=2$ while both factors are isotropic. Its level sets at $c\neq0$ are affine conics isomorphic to $\mathbb C^{*}$.
6. The sign regions of $\langle\cdot\rangle_*$ are the two open sets $\{|Q_t|>|Q_r|\}$ and $\{|Q_t|<|Q_r|\}$ separated by the cone; they are the Krein partition of the algebra. The definite twin $\langle\cdot\rangle_{\mathrm{ts}*}$ has a single sign region.
7. The restrictions to the eight remarkable planes are tabled below: on the two idempotent lines the reduced norm $\langle\cdot\rangle_{\mathrm{ts}}$ vanishes identically while $\langle\cdot\rangle$ restricts to $\tfrac12 b^{2}$; on the split plane $\operatorname{span}_{\mathbb R}\{1,i\vec u_{\mathrm r}\}$ the norm $\langle\cdot\rangle_{\mathrm{ts}}$ restricts to the real split form $a^{2}-d^{2}$ while $\langle\cdot\rangle$ restricts to $a^{2}+d^{2}$.
8. In the matrix model, $\langle\breve Q\rangle_{\mathrm{ts}}=\det\mathsf M(\breve Q)$ and $\langle\breve Q\rangle_{\mathrm{ts}*}$ is the determinant of the Hermitian matrix model.

**The warning of this article.** Four norms, four behaviours. Only $\langle\cdot\rangle_{\mathrm{ts}}$ is multiplicative, and only $\langle\cdot\rangle_{\mathrm{ts}*}$ is definite; the two cones that look alike at a glance — the null cone of $\langle\cdot\rangle_{\mathrm{ts}}$ and that of $\langle\cdot\rangle$ — are different: the first is the pair of idempotent lines, the second the pair of lines $\mathbb C(1\pm\vec u_{\mathrm r})$.

**The boundaries.** The four forms and their inertias are *The Forms of the Algebra of the Reduced Biquaternions*; the four products are *The Four Products, Their Forms and Their Algebraic Norms*; the norm and the invertibility are *Norm and Invertibility in the Algebra of the Reduced Biquaternions*; the strata are *The Four Strata of the Reduced Biquaternion Algebra*; the indefinite partition is *The Krein Norm and Its Partition of the Reduced Biquaternion Algebra*; the matrix model is *Reduced Biquaternion Objects and Their Matrix Correspondences*.

**Notation.** $\breve Q=Q_t+Q_r\vec u_{\mathrm r}$ with $Q_t,Q_r\in\mathbb C$; real coordinates $Q_t=q_1+iq_2$, $Q_r=q_3+iq_4$; idempotent coordinates $Q_\pm=Q_t\mp iQ_r$, $\breve Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$, $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$; $\mathsf M(\breve Q)=\begin{pmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{pmatrix}$.

## The Four Norms as Quadratic Maps

**Proposition (the norms in the idempotent coordinates).** With $Q_\pm=Q_t\mp iQ_r$,
$$
\langle\breve Q\rangle=\tfrac12\bigl(Q_+^{2}+Q_-^{2}\bigr),\quad \langle\breve Q\rangle_{\mathrm{ts}}=Q_+Q_-,\quad
\langle\breve Q\rangle_{*}=\mathrm{Re}\bigl(Q_+\bar Q_-\bigr),\quad \langle\breve Q\rangle_{\mathrm{ts}*}=\tfrac12\bigl(|Q_+|^{2}+|Q_-|^{2}\bigr).
$$

*Proof.* $Q_t=\tfrac12(Q_++Q_-)$ and $Q_r=\tfrac{1}{2i}(Q_--Q_+)$. Then $Q_t^{2}+Q_r^{2}=\tfrac14(Q_++Q_-)^{2}-\tfrac14(Q_--Q_+)^{2}=Q_+Q_-$, and $Q_t^{2}-Q_r^{2}=\tfrac14(Q_++Q_-)^{2}+\tfrac14(Q_--Q_+)^{2}=\tfrac12(Q_+^{2}+Q_-^{2})$. For the sesquilinear pair, $|Q_t|^{2}\mp|Q_r|^{2}=\tfrac14|Q_++Q_-|^{2}\mp\tfrac14|Q_--Q_+|^{2}$, which gives $\tfrac14(|Q_+|^2+|Q_-|^2+2\mathrm{Re}(Q_+\bar Q_-))\mp\tfrac14(|Q_+|^2+|Q_-|^2-2\mathrm{Re}(Q_+\bar Q_-))$: the sum gives $\tfrac12(|Q_+|^2+|Q_-|^2)$ and the difference gives $\mathrm{Re}(Q_+\bar Q_-)$.

**Corollary (the real coordinates).** With $Q_t=q_1+iq_2$ and $Q_r=q_3+iq_4$:
$$
\langle\breve Q\rangle_{*}=q_1^{2}+q_2^{2}-q_3^{2}-q_4^{2},\qquad \langle\breve Q\rangle_{\mathrm{ts}*}=q_1^{2}+q_2^{2}+q_3^{2}+q_4^{2},
$$
$$
\langle\breve Q\rangle=(q_1^{2}-q_2^{2}-q_3^{2}+q_4^{2})+2i(q_1q_2-q_3q_4),\qquad \langle\breve Q\rangle_{\mathrm{ts}}=(q_1^{2}-q_2^{2}+q_3^{2}-q_4^{2})+2i(q_1q_2+q_3q_4).
$$

*Proof.* Expand $(q_1+iq_2)^{2}\mp(q_3+iq_4)^{2}$ and take the real and imaginary parts; the sesquilinear norms are the expansion of $|Q_t|^{2}\mp|Q_r|^{2}$.

**Proposition (the null cones at a glance).** The zero sets are
$$
\langle\breve Q\rangle_{\mathrm{ts}*}=0\iff\breve Q=0;\qquad \langle\breve Q\rangle_{*}=0\iff|Q_t|=|Q_r|;
$$
$$
\langle\breve Q\rangle_{\mathrm{ts}}=0\iff Q_+=0\ \text{or}\ Q_-=0;\qquad \langle\breve Q\rangle=0\iff Q_+=\pm iQ_- .
$$

*Proof.* The first is a sum of two non-negative terms; the second is the identity $|Q_t|^2=|Q_r|^2$; the third is the product $Q_+Q_-=0$; the fourth is $Q_+^{2}=-Q_-^{2}$, that is $Q_+=\pm iQ_-$, in agreement with $\langle\breve Q\rangle=Q_t^{2}-Q_r^{2}=(Q_t-Q_r)(Q_t+Q_r)$ whose zero set is $Q_t=\pm Q_r$.

## The Level Sets of the Definite Norm

**Theorem (the spheres).** For $c>0$ the level set $\{\breve Q:\langle\breve Q\rangle_{\mathrm{ts}*}=c\}$ is the sphere $\sqrt c\,S^{3}$ of the real four-space; for $c=0$ it is $\{0\}$; for $c<0$ it is empty. Every $\breve Q\neq0$ factors as $\breve Q=r\breve U$ with $r=\sqrt{\langle\breve Q\rangle_{\mathrm{ts}*}}>0$ and $\langle\breve U\rangle_{\mathrm{ts}*}=1$.

*Proof.* $\langle\breve Q\rangle_{\mathrm{ts}*}=q_1^{2}+q_2^{2}+q_3^{2}+q_4^{2}$ is the square of the Euclidean norm of $\mathbb R^{4}$, so the level set at $c>0$ is the sphere of radius $\sqrt c$, at $c=0$ the origin and at $c<0$ nothing. The factorisation is the rescaling by $r>0$, which leaves $\breve U$ on the unit sphere.

**Corollary (the unit sphere and the versor group).** The set $\{\breve U:\langle\breve U\rangle_{\mathrm{ts}*}=1\}$ is the unit sphere $S^{3}$ and is not a subgroup for the multiplication; the versor group $\{\breve V:\langle\breve V\rangle_{\mathrm{ts}}=1\}$ is $\mathbb C^{*}$ through $Q_+\mapsto(Q_+,Q_+^{-1})$, and its intersection with the unit sphere is the circle $\{(e^{i\alpha},e^{-i\alpha})\}$.

*Proof.* The condition $\langle\breve V\rangle_{\mathrm{ts}}=1$ is $Q_+Q_-=1$, that is $Q_-=Q_+^{-1}$, so the versors are parametrised by $Q_+\in\mathbb C^{*}$: a group isomorphic to $\mathbb C^{*}$. The condition $\langle\breve U\rangle_{\mathrm{ts}*}=1$ reads $\tfrac12(|Q_+|^2+|Q_-|^2)=1$; with $Q_-=Q_+^{-1}$ it becomes $\tfrac12(|z|^2+|z|^{-2})=1$, which forces $|z|=1$ since $|z|^2+|z|^{-2}\ge2$ with equality only at $|z|=1$; the solutions are $z=e^{i\alpha}$. The sphere $S^3$ is not a subgroup: $(1+i\vec u_{\mathrm r})/\sqrt2$ has tessarine sesquilinear norm $1$ while its square is $i\vec u_{\mathrm r}$ of norm $1$ but its product with the conjugate is $1$ — the direct check is that $\langle\breve U\breve V\rangle_{\mathrm{ts}*}$ is not multiplicative, as the next section shows for the other norms; here it is enough that the norm-one set has real dimension $3$ and no group of that dimension sits inside $\mathbb C^{*}$.

## The Level Sets of the Plain Sesquilinear Norm

**Theorem (the hyperboloids and the cone).** For $c\neq0$ the level set $\{\breve Q:\langle\breve Q\rangle_{*}=c\}$ is the hypersurface $|Q_t|^{2}=c+|Q_r|^{2}$; it is homeomorphic to $S^{1}\times\mathbb R^{2}$ and connected. The level $c=0$ is the cone $|Q_t|=|Q_r|$: the origin together with the rays $\{t(U_+,U_-):t>0,\ |U_+|=|U_-|=1\}$, whose projectivisation is the Clifford torus $T^{2}=S^{1}\times S^{1}$.

*Proof.* Write $Q_r\in\mathbb R^{2}$ and $|Q_t|=\sqrt{c+|Q_r|^{2}}$ for $c>0$: the variable $Q_r$ runs over $\mathbb R^{2}$ and $Q_t$ over the circle of radius $\sqrt{c+|Q_r|^2}$, so the set is the total space of a fibre bundle of circles over $\mathbb R^{2}$, which is trivial because $\mathbb R^2$ is contractible: $S^{1}\times\mathbb R^{2}$, connected. For $c<0$ the roles of $Q_t$ and $Q_r$ are exchanged, which is the same computation. At $c=0$ the condition is $|Q_t|=|Q_r|=t\ge0$: $t=0$ is the origin, $t>0$ gives the product of the two circles of phases, a torus scaled by $t$, so the null cone is the cone over $T^{2}$.

**Corollary (the idempotent lines lie in the cone).** The two idempotent lines $\mathbb C\Pi_{\mathrm{id},++}$, $\mathbb C\Pi_{\mathrm{id},--}$ are contained in the cone $|Q_t|=|Q_r|$: on them one of the two coordinates $Q_\pm$ vanishes, so $\langle\breve Q\rangle_*=\mathrm{Re}(Q_+\bar Q_-)=0$.

*Proof.* On $\mathbb C\Pi_{\mathrm{id},++}$ one has $Q_-=0$, so $\mathrm{Re}(Q_+\bar Q_-)=0$; on $\mathbb C\Pi_{\mathrm{id},--}$ one has $Q_+=0$.

**Proposition (the sign regions).** The complement of the cone has two connected components,
$$
\mathcal K_{+}=\{|Q_t|>|Q_r|\},\qquad \mathcal K_{-}=\{|Q_t|<|Q_r|\},
$$
the first star-shaped about $\mathbb R_{\ge0}\cdot1$ and containing the scalar line $\mathbb C$ minus the origin, the second containing the axis line $\mathbb C\vec u_{\mathrm r}$ minus the origin; they are exchanged by multiplication by $\vec u_{\mathrm r}$ and by the star.

*Proof.* The function $\langle\breve Q\rangle_{*}$ is continuous and vanishes exactly on the cone; its sign is constant on each component of the complement. The point $1$ has value $1>0$ and $\vec u_{\mathrm r}$ has value $-1<0$; the segment $t\breve Q$ for $t>0$ keeps the sign, so $\mathcal K_{\pm}$ are star-shaped with respect to their points, hence connected. Multiplication by $\vec u_{\mathrm r}$ negates $\langle\cdot\rangle_*$ because $|(\vec u_{\mathrm r}Q)_t|^{2}-|(\vec u_{\mathrm r}Q)_r|^{2}=|Q_r|^{2}-|Q_t|^{2}$.


## The Two Complex Cones

**Theorem (the cone of the reduced norm).** $\{\breve Q:\langle\breve Q\rangle_{\mathrm{ts}}=0\}=\mathbb C\Pi_{\mathrm{id},++}\cup\mathbb C\Pi_{\mathrm{id},--}$: the null cone of the reduced norm is the union of the two idempotent lines, that is the non-invertible set. In terms of the real basis, $\mathbb C\Pi_{\mathrm{id},++}=\mathbb C(i-\vec u_{\mathrm r})$ and $\mathbb C\Pi_{\mathrm{id},--}=\mathbb C(i+\vec u_{\mathrm r})$.

*Proof.* $\langle\breve Q\rangle_{\mathrm{ts}}=Q_+Q_-$, which vanishes iff $Q_+=0$ (the line $\mathbb C\Pi_{\mathrm{id},--}$) or $Q_-=0$ (the line $\mathbb C\Pi_{\mathrm{id},++}$). An element is non-invertible iff one of its two coordinates vanishes, by the criterion of *Norm and Invertibility in the Algebra of the Reduced Biquaternions*. For the coordinates: $i+\vec u_{\mathrm r}$ has $(Q_+,Q_-)=(0,2i)$ and $i-\vec u_{\mathrm r}$ has $(2i,0)$.

**Theorem (the cone of the plain norm).** $\{\breve Q:\langle\breve Q\rangle=0\}=\mathbb C(1+\vec u_{\mathrm r})\cup\mathbb C(1-\vec u_{\mathrm r})$: the two lines through $1+\vec u_{\mathrm r}$ and $1-\vec u_{\mathrm r}$. Both generators are invertible, $\langle1\pm\vec u_{\mathrm r}\rangle_{\mathrm{ts}}=2$; the cone is not closed under multiplication, $(1+\vec u_{\mathrm r})(1-\vec u_{\mathrm r})=2$.

*Proof.* $\langle\breve Q\rangle=(Q_t-Q_r)(Q_t+Q_r)$ vanishes iff $Q_t=Q_r$ (the line $1+\vec u_{\mathrm r}$, since $Q_t=Q_r$ means $\breve Q=Q_t(1+\vec u_{\mathrm r})$) or $Q_t=-Q_r$ (the line $1-\vec u_{\mathrm r}$). $\langle 1\pm\vec u_{\mathrm r}\rangle_{\mathrm{ts}}=1+1=2\neq0$, so both are units. $(1+\vec u_{\mathrm r})(1-\vec u_{\mathrm r})=1-\vec u_{\mathrm r}^{2}=2$, whose plain norm is $4$.

**Proposition (the four lines are distinct).** The four complex lines
$$
\mathbb C(1+\vec u_{\mathrm r}),\quad \mathbb C(1-\vec u_{\mathrm r}),\quad \mathbb C(i+\vec u_{\mathrm r}),\quad \mathbb C(i-\vec u_{\mathrm r})
$$
are pairwise distinct; the first two are the isotropic lines of $\langle\cdot\rangle$, the last two the isotropic lines of $\langle\cdot\rangle_{\mathrm{ts}}$. The two cones meet only at $0$.

*Proof.* In the coordinates $(Q_t,Q_r)$ the four lines are $\{Q_t=Q_r\}$, $\{Q_t=-Q_r\}$, $\{Q_t=iQ_r\}$, $\{Q_t=-iQ_r\}$: four different lines through the origin in $\mathbb C^2$, pairwise distinct because the four slopes $1,-1,i,-i$ are pairwise different. Two distinct lines meet only at $0$.

## The Multiplicative Norm, Its Cone and Its Group

**Theorem (the multiplicativity).** For all $\breve Q_{1},\breve Q_{2}$,
$$
\langle\breve Q_{1}\breve Q_{2}\rangle_{\mathrm{ts}}=\langle\breve Q_{1}\rangle_{\mathrm{ts}}\langle\breve Q_{2}\rangle_{\mathrm{ts}} .
$$

*Proof.* In the idempotent coordinates $(Q_1Q_2)_\pm=Q_{1\pm}Q_{2\pm}$, so the product of the two reduced norms is $(Q_{1+}Q_{2+})(Q_{1-}Q_{2-})=(Q_{1+}Q_{1-})(Q_{2+}Q_{2-})$.

**Corollary (the strata and the homomorphism).** The null cone of $\langle\cdot\rangle_{\mathrm{ts}}$ is closed under multiplication; the map $\breve Q\mapsto\langle\breve Q\rangle_{\mathrm{ts}}$ is a homomorphism of the multiplicative monoid $\mathbb B_{\mathrm{red}}$ onto $\mathbb C$, and of the unit group $\mathbb B_{\mathrm{red}}^{*}$ onto $\mathbb C^{*}$, with kernel the versor group; hence $\mathbb B_{\mathrm{red}}^{*}\cong\mathbb C^{*}\times\mathbb C^{*}$ and $\mathbb B_{\mathrm{red}}^{*}/\{\text{versors}\}\cong\mathbb C^{*}$.

*Proof.* A product of two elements with a vanishing coordinate has a vanishing coordinate, which is the closure of the cone; the product formula makes the norm multiplicative. Every $c\in\mathbb C^{*}$ is attained, for instance at $\breve Q$ with $(Q_+,Q_-)=(c,1)$; the kernel is the set $Q_+Q_-=1$, which is the versor group; the coordinate map $\breve Q\mapsto(Q_+,Q_-)$ is an isomorphism of the unit group onto $\mathbb C^{*}\times\mathbb C^{*}$.

**Proposition (the other two norms are not multiplicative).** $\langle\cdot\rangle$ and $\langle\cdot\rangle_{*}$ are not multiplicative: $(1+\vec u_{\mathrm r})(1-\vec u_{\mathrm r})=2$ with $\langle 1\pm\vec u_{\mathrm r}\rangle=0$ and $\langle 2\rangle=4$; and with the elements $\breve Q$ and $\breve Q'$ of idempotent coordinates $(1,i)$ one has $\langle\breve Q\rangle_{*}=\langle\breve Q'\rangle_{*}=\mathrm{Re}(-i)=0$ while $\langle\breve Q\breve Q'\rangle_{*}=\mathrm{Re}(1\cdot\overline{-1})=-1$.

*Proof.* The two computations are direct substitutions in the definitions: $\langle\breve Q\rangle=Q_t^{2}-Q_r^{2}$ and $\langle\breve Q\rangle_*=\mathrm{Re}(Q_+\bar Q_-)$, with $(Q_+,Q_-)(Q'_+,Q'_-)=(Q_+Q'_+,Q_-Q'_-)$.

**Corollary (the strata in the language of the four strata).** The N-null stratum, the non-invertible set, is the cone $\mathbb C\Pi_{\mathrm{id},++}\cup\mathbb C\Pi_{\mathrm{id},--}$ of the reduced norm; the Kr-null stratum $\{|Q_t|=|Q_r|\}$ is the cone of $\langle\cdot\rangle_*$, of real dimension $3$, and it meets the N-regular stratum in a set of full dimension in the cone (the generic point of the cone is a unit).

*Proof.* The first identification is $\{\langle\cdot\rangle_{\mathrm{ts}}=0\}$ computed above; the second is $\{\langle\cdot\rangle_*=0\}=|Q_t|=|Q_r|$, a cone of real dimension $3$. Its points with $Q_t=Q_r=t>0$ have $Q_+=t(1-i)\neq0$ and $Q_-=t(1+i)\neq0$, hence are units; the cone therefore meets the N-regular stratum, and the generic point of the cone is a unit, so the Kr-null cone is not contained in the N-null set.

## The Restrictions to the Eight Planes

**Theorem (the restrictions).** On the four complex lines and the four real planes the four norms restrict as follows (the parameters of the second column run over $\mathbb R$ for the real planes and over $\mathbb C$ for the complex lines):

| plane | parameter | $\langle\cdot\rangle$ | $\langle\cdot\rangle_{\mathrm{ts}}$ | $\langle\cdot\rangle_{*}$ | $\langle\cdot\rangle_{\mathrm{ts}*}$ |
|---|---|---|---|---|---|
| $\mathbb C\cdot1$ | $Q=a$ | $a^{2}$ | $a^{2}$ | $|a|^{2}$ | $|a|^{2}$ |
| $\mathbb C\cdot\vec u_{\mathrm r}$ | $Q=a\vec u_{\mathrm r}$ | $-a^{2}$ | $a^{2}$ | $-|a|^{2}$ | $|a|^{2}$ |
| $\mathbb C\Pi_{\mathrm{id},++}$ | $Q=b\Pi_{\mathrm{id},++}$ | $\tfrac12b^{2}$ | $0$ | $0$ | $\tfrac12|b|^{2}$ |
| $\mathbb C\Pi_{\mathrm{id},--}$ | $Q=b\Pi_{\mathrm{id},--}$ | $\tfrac12b^{2}$ | $0$ | $0$ | $\tfrac12|b|^{2}$ |
| $\operatorname{span}_{\mathbb R}\{1,\vec u_{\mathrm r}\}$ | $Q=a+b\vec u_{\mathrm r}$ | $a^{2}-b^{2}$ | $a^{2}+b^{2}$ | $a^{2}-b^{2}$ | $a^{2}+b^{2}$ |
| $\operatorname{span}_{\mathbb R}\{i,i\vec u_{\mathrm r}\}$ | $Q=ai+bi\vec u_{\mathrm r}$ | $-a^{2}+b^{2}$ | $-a^{2}-b^{2}$ | $a^{2}-b^{2}$ | $a^{2}+b^{2}$ |
| $\operatorname{span}_{\mathbb R}\{1,i\vec u_{\mathrm r}\}$ | $Q=a+d\,i\vec u_{\mathrm r}$ | $a^{2}+d^{2}$ | $a^{2}-d^{2}$ | $a^{2}-d^{2}$ | $a^{2}+d^{2}$ |
| $\operatorname{span}_{\mathbb R}\{i,\vec u_{\mathrm r}\}$ | $Q=ai+b\vec u_{\mathrm r}$ | $-a^{2}-b^{2}$ | $-a^{2}+b^{2}$ | $-a^{2}-b^{2}$ | $a^{2}+b^{2}$ |

*Proof.* Read $Q_t,Q_r$ on each plane and substitute in the four formulas. On $\mathbb C\Pi_{\mathrm{id},++}$ one has $(Q_+,Q_-)=(b,0)$: $\langle\breve Q\rangle=\tfrac12(b^{2}+0)$, $\langle\breve Q\rangle_{\mathrm{ts}}=0$, $\langle\breve Q\rangle_*=\mathrm{Re}(b\cdot0)=0$, $\langle\breve Q\rangle_{\mathrm{ts}*}=\tfrac12|b|^{2}$; the line $\mathbb C\Pi_{\mathrm{id},--}$ is the same computation with $(0,b)$. On $\operatorname{span}_{\mathbb R}\{1,i\vec u_{\mathrm r}\}$ the coordinates are $Q_t=a$, $Q_r=di$, whence $Q_t^{2}+Q_r^{2}=a^{2}-d^{2}$ and $Q_t^{2}-Q_r^{2}=a^{2}+d^{2}$; the remaining rows are the same substitutions, with $Q_t=ai$, $Q_r=b$ for the last one and $Q_t=ai$, $Q_r=bi$ for the second.

**Corollary (the two signs of the reduced norm).** The reduced norm $\langle\cdot\rangle_{\mathrm{ts}}$ is identically zero on the two idempotent lines, positive on the real plane $\operatorname{span}_{\mathbb R}\{1,\vec u_{\mathrm r}\}$, negative on $\operatorname{span}_{\mathbb R}\{i,i\vec u_{\mathrm r}\}$, and split on $\operatorname{span}_{\mathbb R}\{1,i\vec u_{\mathrm r}\}$ and $\operatorname{span}_{\mathbb R}\{i,\vec u_{\mathrm r}\}$; the plain norm $\langle\cdot\rangle$ is positive on the two split planes and negative on the other two real planes.

*Proof.* Read the two columns of the table: the reduced column has the signs $+$ on the first plane, $-$ on the second, $0$ on the idempotent lines, and the split form $a^{2}-d^{2}$ on $\operatorname{span}\{1,i\vec u_{\mathrm r}\}$ and $\operatorname{span}\{i,\vec u_{\mathrm r}\}$ (where it is $-a^{2}+b^{2}$); the plain column is $a^{2}+d^{2}$ and $-a^{2}-b^{2}$ on those two planes.

## The Matrix Readings

**Theorem (the four determinants).** With $\mathsf M(\breve Q)=\begin{pmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{pmatrix}$ and its three companion matrices,
$$
\langle\breve Q\rangle_{\mathrm{ts}}=\det\mathsf M(\breve Q),\qquad \langle\breve Q\rangle=\det\begin{pmatrix}Q_t&Q_r\\ Q_r&Q_t\end{pmatrix},
$$
$$
\langle\breve Q\rangle_{\mathrm{ts}*}=\det\begin{pmatrix}Q_t&-\bar Q_r\\ Q_r&\bar Q_t\end{pmatrix},\qquad \langle\breve Q\rangle_{*}=\det\begin{pmatrix}Q_t&\bar Q_r\\ Q_r&\bar Q_t\end{pmatrix}.
$$
The first matrix has trace $2Q_t$ and eigenvalues $Q_+,Q_-$; the third is Hermitian and positive definite when $Q\neq0$.

*Proof.* Compute the four determinants: $Q_t^{2}+Q_r^{2}$, $Q_t^{2}-Q_r^{2}$, $|Q_t|^{2}+|Q_r|^{2}$, $|Q_t|^{2}-|Q_r|^{2}$. The trace of $\mathsf M(\breve Q)$ is $2Q_t$, and its characteristic polynomial is $\lambda^{2}-2Q_t\lambda+(Q_t^{2}+Q_r^{2})$, whose roots are $Q_t\pm iQ_r=Q_\pm$.

**Corollary (the level sets as determinant sets).** The level set of the reduced norm at $c$ is the set of matrices of $\mathsf M$-form with determinant $c$; the versor group is the determinant-one group $\mathrm{SL}_{2}(\mathbb C)\cap\{\mathsf M\}$; the cone of the reduced norm is the singular locus of the matrix model.

*Proof.* The determinant of $\mathsf M(\breve Q)$ is $\langle\breve Q\rangle_{\mathrm{ts}}$; the matrices of $\mathsf M$-form with determinant one are the versors; the determinant vanishes exactly on the singular matrices, which is the non-invertible set.

## Summary

| norm | value | level set at $c\neq0$ | zero set | multiplicative |
|---|---|---|---|---|
| $\langle\cdot\rangle_{\mathrm{ts}*}$ | $|Q_t|^{2}+|Q_r|^{2}$ | sphere $\sqrt c\,S^{3}$ ($c>0$) | $\{0\}$ | no |
| $\langle\cdot\rangle_{*}$ | $\mathrm{Re}(Q_+\bar Q_-)$ | hyperboloid $S^{1}\times\mathbb R^{2}$ | cone $|Q_t|=|Q_r|$ over $T^{2}$ | no |
| $\langle\cdot\rangle_{\mathrm{ts}}$ | $Q_t^{2}+Q_r^{2}=Q_+Q_-$ | conic $\cong\mathbb C^{*}$ | $\mathbb C\Pi_{\mathrm{id},++}\cup\mathbb C\Pi_{\mathrm{id},--}$, the non-units | yes |
| $\langle\cdot\rangle$ | $Q_t^{2}-Q_r^{2}=\tfrac12(Q_+^{2}+Q_-^{2})$ | conic $\cong\mathbb C^{*}$ | $\mathbb C(1\pm\vec u_{\mathrm r})$ | no |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\langle\breve Q\rangle$, $\langle\breve Q\rangle_{\mathrm{ts}}$, $\langle\breve Q\rangle_{*}$, $\langle\breve Q\rangle_{\mathrm{ts}*}$ | the four algebraic norms | *The Forms of the Algebra of the Reduced Biquaternions* |
| $Q_\pm$ | the idempotent coordinates $Q_t\mp iQ_r$ | *Reduced Biquaternion Space* |
| $\Pi_{\mathrm{id},\pm}$ | $\tfrac12(1\pm i\vec u_{\mathrm r})$ | *Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions* |
| $\mathsf M(\breve Q)$ | the matrix model | *Reduced Biquaternion Objects and Their Matrix Correspondences* |
| $\mathcal K_{\pm}$ | the two open sign regions of $\langle\cdot\rangle_{*}$ | this article |

## Further Reading

- Igor R. Shafarevich and Alexei O. Remizov, *Linear Algebra and Geometry* (Springer, 2013), for quadratic forms, their cones, level sets and the classification of quadrics.
- Roger A. Horn and Charles R. Johnson, *Matrix Analysis* (Cambridge University Press, 2013), for the determinant, the trace and the Hermitian forms of $2\times2$ matrices.
- [The Forms of the Algebra of the Reduced Biquaternions](the-forms-of-the-algebra-of-the-reduced-biquaternions.html), for the four forms with their matrices and inertias.
- [The Four Products, Their Forms and Their Algebraic Norms](the-four-products-their-forms-and-their-algebraic-norms.html), for the four products and the norms as their scalar parts.
- [Norm and Invertibility in the Algebra of the Reduced Biquaternions](norm-and-invertibility-in-the-algebra-of-the-reduced-biquaternions.html), for the multiplicative norm and the invertibility criterion.
- [The Four Strata of the Reduced Biquaternion Algebra](the-four-strata-of-the-reduced-biquaternion-algebra.html), for the N- and Kr- strata used in the last corollary.
- [Reduced Biquaternion Objects and Their Matrix Correspondences](reduced-biquaternion-objects-and-their-matrix-correspondences.html), for the matrix model and its determinant.
- [The Krein Norm and Its Partition of the Reduced Biquaternion Algebra](the-krein-norm-and-its-partition-of-the-reduced-biquaternion-algebra.html), for the companion article of this section.

