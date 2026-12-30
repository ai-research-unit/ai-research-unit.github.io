# __The Complex Structures of the Reduced Biquaternion Space: the Four Roots of Minus One and the Two Planes__

## Introduction

The reduced biquaternion space is the real four-dimensional space $\mathbb{B}_{\mathrm{red}}=\{a + bi + c\vec u_{\mathrm r} + d\,i\vec u_{\mathrm r}: a,b,c,d\in\mathbb{R}\}$, written as the complex two-dimensional space of elements $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$ with $Q_t,Q_r\in\mathbb{C}$ and $i^{2}=-1$, $\vec u_{\mathrm r}^{2}=-1$, $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$. A complex structure of this space is a real linear map $J$ of square $-1$; the algebra supplies them through multiplication, $J_R=L_R$ for a root $R$ of $R^{2}=-1$, and the root equation has four solutions and no more. This article finds the four roots, reads the three operators $L_i$, $L_{\vec u_{\mathrm r}}$ and $L_{i\vec u_{\mathrm r}}$, lists the planes each of them preserves, and classifies the complex structures so obtained.

**The results.**
1. The equation $\breve Q^{2}=-1$ has exactly the four solutions $\pm i,\ \pm\vec u_{\mathrm r}$; there is no continuous family, and in particular no sphere of roots.
2. For each root $R$ the multiplication operator $L_R$ is a complex structure of the real $4$-space: $L_R^{2}=-1$. The four operators are pairwise distinct and none is a complex multiple of another.
3. $L_i$ and $L_{\vec u_{\mathrm r}}$ commute, their product is $L_{i\vec u_{\mathrm r}}$, and $L_{i\vec u_{\mathrm r}}$ has square $+1$: it is the involution whose eigenspaces are the two idempotent lines $\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$.
4. The two complex structures have invariant complex planes: $L_i$ preserves $\operatorname{span}\{1,i\}$ and $\operatorname{span}\{\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$; $L_{\vec u_{\mathrm r}}$ preserves $\operatorname{span}\{1,\vec u_{\mathrm r}\}$ and $\operatorname{span}\{i,i\vec u_{\mathrm r}\}$. The two pairs of planes are different.
5. The plane $\operatorname{span}\{1,i\vec u_{\mathrm r}\}$ is the **split** plane: $L_{i\vec u_{\mathrm r}}$ acts on it with the eigenvalues $+1$ and $-1$, so the plane carries no complex structure of the algebra and is the diagonal plane of the two idempotent lines.
6. The four roots fall into two classes, distinguished by the eigenvalues of $L_R$ on the idempotent plane: equal ($\pm i$, the scalar type) and opposite ($\pm\vec u_{\mathrm r}$, the sector type). The tessarine sign fixes the scalar roots and exchanges the sector ones; the bar exchanges the scalar roots and fixes the sector ones.
7. The set of all complex structures of $\mathbb{R}^{4}$ is the homogeneous space $\mathrm{GL}_{4}(\mathbb{R})/\mathrm{GL}_{2}(\mathbb{C})$; the four algebraically defined ones form a discrete four-point subset of it.

**The warning of this article.** A root of minus one in the reduced algebra is an element of a finite set of four, and the planes attached to it are real planes. Neither the roots nor the planes form a continuum: the absence of a sphere of roots is the first reduced specificity, and it is the reason the terminology of a chosen axis is not needed here.

**The boundaries.** The algebra and its product are *Reduced Biquaternion Space*; the involutions are *The Two Involutions and the Group of Involutions of the Reduced Biquaternions*; the idempotents and the two idempotent lines are *Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions*; the multiplication operators are *The Multiplication Operators of the Algebra of the Reduced Biquaternions*, where the operator $L_R$ is read with its spectrum and its kernel.

**Notation.** $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$ with $Q_t,Q_r\in\mathbb{C}$; the real coordinates are $a,b,c,d$ with $Q_t=a+bi$, $Q_r=c+di$; the real basis is $(1,\ i,\ \vec u_{\mathrm r},\ i\vec u_{\mathrm r})$; $\Pi_{\mathrm{id},++}=\tfrac12(1+i\vec u_{\mathrm r})$, $\Pi_{\mathrm{id},--}=\tfrac12(1-i\vec u_{\mathrm r})$, $Q_\pm=Q_t\mp iQ_r$ and $\breve Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$; $L_R$ is the multiplication operator $\breve X\mapsto R\breve X$.

## The Four Roots of Minus One

**Theorem (the roots).** In the reduced biquaternion algebra the equation $\breve Q^{2}=-1$ has exactly four solutions:
$$
\breve Q\in\{i,\ -i,\ \vec u_{\mathrm r},\ -\vec u_{\mathrm r}\}.
$$

*Proof.* Write $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$. Since $\breve Q$ is central and $\vec u_{\mathrm r}^{2}=-1$, $\breve Q^{2}=(Q_t^{2}-Q_r^{2})+2Q_tQ_r\,\vec u_{\mathrm r}$. The equation $\breve Q^{2}=-1$ is therefore the pair
$$
Q_t^{2}-Q_r^{2}=-1,\qquad 2Q_tQ_r=0 .
$$
The second is a product in the field $\mathbb{C}$, so either $Q_t=0$ or $Q_r=0$. If $Q_t=0$ the first reads $-Q_r^{2}=-1$, that is $Q_r=\pm1$, and $\breve Q=\pm\vec u_{\mathrm r}$. If $Q_r=0$ the first reads $Q_t^{2}=-1$, that is $Q_t=\pm i$, and $\breve Q=\pm i$. The two branches exhaust the possibilities and each gives two elements.

**Corollary (no continuum).** The set $\{\breve Q:\breve Q^{2}=-1\}$ is a four-point set; it is closed in $\mathbb{B}_{\mathrm{red}}$ and has no accumulation point.

*Proof.* The set is the zero set of the polynomial map $\breve Q\mapsto\breve Q^{2}+1$, hence closed in the four-dimensional space; a closed subset with four points is discrete.

**Proposition (the roots in the idempotent frame).** In the frame $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ the four roots are
$$
i= i\Pi_{\mathrm{id},++}+i\Pi_{\mathrm{id},--},\qquad
\vec u_{\mathrm r}= -i\Pi_{\mathrm{id},++}+i\Pi_{\mathrm{id},--},
$$
with their negatives. A root is a scalar multiple of $1$ exactly when its two idempotent coordinates are equal.

*Proof.* The coordinates of $\breve Q$ are $Q_+=Q_t-iQ_r$ and $Q_-=Q_t+iQ_r$. For $\breve Q=i$ one has $Q_t=i$, $Q_r=0$, hence $Q_+=Q_-=i$. For $\breve Q=\vec u_{\mathrm r}$ one has $Q_t=0$, $Q_r=1$, hence $Q_+=-i$ and $Q_-=i$. Equal coordinates force $Q_r=0$, and then $\breve Q=Q_t\in\mathbb{C}$.

## The Two Complex Structures and Their Product

**Theorem ($L_R$ is a complex structure).** For each root $R$ the multiplication operator $L_R:\breve X\mapsto R\breve X$ is a real linear map of $\mathbb{B}_{\mathrm{red}}$ of square $-1$, so $(\mathbb{B}_{\mathrm{red}},L_R)$ is a complex vector space of complex dimension $2$.

*Proof.* Multiplication is real bilinear, so $L_R$ is real linear. $L_R^{2}\breve X=R(R\breve X)=R^{2}\breve X=-\breve X$. A real linear operator $J$ with $J^{2}=-\mathrm I$ makes the space a complex vector space by $(a+bi)\cdot\breve X = a\breve X+bJ\breve X$, and its complex dimension is $\tfrac12\dim_{\mathbb R}=2$.

**Proposition (the two structures and the two matrices).** In the real basis $(1,\ i,\ \vec u_{\mathrm r},\ i\vec u_{\mathrm r})$ the two structures $J_1=L_i$ and $J_2=L_{\vec u_{\mathrm r}}$ have the matrices
$$
J_1=\begin{pmatrix}0&-1&0&0\\ 1&0&0&0\\ 0&0&0&-1\\ 0&0&1&0\end{pmatrix},\qquad
J_2=\begin{pmatrix}0&0&-1&0\\ 0&0&0&-1\\ 1&0&0&0\\ 0&1&0&0\end{pmatrix},
$$
and $J_1J_2=J_2J_1$.

*Proof.* $L_i(1)=i$, $L_i(i)=-1$, $L_i(\vec u_{\mathrm r})=i\vec u_{\mathrm r}$ and $L_i(i\vec u_{\mathrm r})=-\vec u_{\mathrm r}$; reading the images in the basis gives the columns of $J_1$. $L_{\vec u_{\mathrm r}}(1)=\vec u_{\mathrm r}$, $L_{\vec u_{\mathrm r}}(i)=i\vec u_{\mathrm r}$, $L_{\vec u_{\mathrm r}}(\vec u_{\mathrm r})=-1$ and $L_{\vec u_{\mathrm r}}(i\vec u_{\mathrm r})=-i$; the columns give $J_2$. The algebra is commutative, so the two multiplication operators commute.

**Theorem (the product is an involution).** The operator $S=J_1J_2=L_{i\vec u_{\mathrm r}}$ satisfies $S^{2}=+\mathrm I$, and its eigenspaces are the two idempotent lines:
$$
S^{2}=1,\qquad \ker(S-\mathrm I)=\mathbb{C}\Pi_{\mathrm{id},--},\qquad \ker(S+\mathrm I)=\mathbb{C}\Pi_{\mathrm{id},++}.
$$

*Proof.* $(i\vec u_{\mathrm r})^{2}=i^{2}\vec u_{\mathrm r}^{2}=(-1)(-1)=+1$, so $S^{2}=L_{(i\vec u_{\mathrm r})^{2}}=+\mathrm I$. Next $i\vec u_{\mathrm r}\Pi_{\mathrm{id},++}=\tfrac12(i\vec u_{\mathrm r}+i^{2}\vec u_{\mathrm r}^{2})=\tfrac12(i\vec u_{\mathrm r}-1)=-\Pi_{\mathrm{id},++}$ and $i\vec u_{\mathrm r}\Pi_{\mathrm{id},--}=\tfrac12(i\vec u_{\mathrm r}-i^{2}\vec u_{\mathrm r}^{2})=\tfrac12(i\vec u_{\mathrm r}+1)=\Pi_{\mathrm{id},--}$. Each idempotent line is a complex line, of real dimension two, and the two lines sum to the algebra, so they are the two eigenspaces.

**Corollary (the operator algebra generated).** The real algebra of operators generated by $J_1$ and $J_2$ is $\mathbb{R}[\mathrm I, J_1, J_2, S]$ with the relations $J_1^{2}=J_2^{2}=-\mathrm I$, $J_1J_2=J_2J_1=S$, $S^{2}=\mathrm I$. It is four-dimensional, and an element $a\mathrm I+bJ_1+cJ_2+dS$ has square $(a^{2}-b^{2}-c^{2}+d^{2})\mathrm I+2(ab-cd)J_1+2(ac+bd)J_2+2(ad+bc)S$.

*Proof.* The products close by the relations, and the four elements are linearly independent because they act on $1$ as $1$, $i$, $\vec u_{\mathrm r}$ and $i\vec u_{\mathrm r}$, the four basis vectors. The square is expanded using $J_1J_2=S$ and the commutativity of the three.

## The Planes

**Definition (the plane attached to a root).** For a root $R$ a real $2$-plane $P\subset\mathbb{B}_{\mathrm{red}}$ is **$R$-invariant** when $L_R P\subset P$. Since $L_R^{2}=-\mathrm I$ there, an $R$-invariant plane is a complex line of the complex structure $L_R$.

**Proposition (the planes of $J_1$).** The $J_1$-invariant planes are $\operatorname{span}_{\mathbb R}\{1,i\}$ and $\operatorname{span}_{\mathbb R}\{\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$.

*Proof.* $L_i 1=i$ and $L_i i=-1$, so the first plane is invariant; $L_i\vec u_{\mathrm r}=i\vec u_{\mathrm r}$ and $L_i(i\vec u_{\mathrm r})=-\vec u_{\mathrm r}$, so the second is invariant too. Both are complex lines of the structure $L_i$. They are the two coordinate lines of the decomposition $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\cdot1\oplus\mathbb{C}\cdot\vec u_{\mathrm r}$ read with the scalar $i$.

**Proposition (the planes of $J_2$).** The $J_2$-invariant planes are $\operatorname{span}_{\mathbb R}\{1,\vec u_{\mathrm r}\}$ and $\operatorname{span}_{\mathbb R}\{i,i\vec u_{\mathrm r}\}$.

*Proof.* $L_{\vec u_{\mathrm r}}1=\vec u_{\mathrm r}$ and $L_{\vec u_{\mathrm r}}\vec u_{\mathrm r}=-1$; $L_{\vec u_{\mathrm r}}i=i\vec u_{\mathrm r}$ and $L_{\vec u_{\mathrm r}}(i\vec u_{\mathrm r})=-i$. These are again the two coordinate lines of the same decomposition, read with the generator $\vec u_{\mathrm r}$.

**Theorem (the split plane).** The plane $P_{\mathrm{s}}=\operatorname{span}_{\mathbb R}\{1,i\vec u_{\mathrm r}\}$ is $S$-invariant and $S$ acts on it with the eigenvalues $+1$ and $-1$, the eigenvectors being $\Pi_{\mathrm{id},--}$ and $\Pi_{\mathrm{id},++}$. Neither $J_1$ nor $J_2$ preserves the plane: $J_1(1)=i\notin P_{\mathrm{s}}$ and $J_2(1)=\vec u_{\mathrm r}\notin P_{\mathrm{s}}$.

*Proof.* $S(1)=i\vec u_{\mathrm r}$ and $S(i\vec u_{\mathrm r})=1$, so $S$ preserves $P_{\mathrm{s}}$; $S(1+i\vec u_{\mathrm r})=1+i\vec u_{\mathrm r}$ and $S(1-i\vec u_{\mathrm r})=-(1-i\vec u_{\mathrm r})$, and $1\pm i\vec u_{\mathrm r}=2\Pi_{\mathrm{id},\mp}$ in the two signs, which gives the eigenvectors. $i$ is not a real combination of $1$ and $i\vec u_{\mathrm r}$, and $\vec u_{\mathrm r}$ is not one either.

The three planes are therefore different objects: two invariant planes for each complex structure, and one split plane, which carries the involution $S$ and no complex structure of the algebra. On $P_{\mathrm{s}}$ an element is $\breve Q=a+d\,i\vec u_{\mathrm r}$ with $Q_t=a$, $Q_r=di$, so $\langle\breve Q\rangle_{\mathrm{ts}}=Q_t^{2}+Q_r^{2}=a^{2}-d^{2}$: the reduced norm restricts to the real split quadratic form of the plane.

## The Classification of the Complex Structures

**Theorem (the two classes).** Let $R$ be a root of $-1$ and let $L_R$ act on the idempotent plane $\mathbb{C}\Pi_{\mathrm{id},++}\oplus\mathbb{C}\Pi_{\mathrm{id},--}$. Then
$$
L_{\pm i}=\operatorname{diag}(\pm i,\pm i),\qquad L_{\pm\vec u_{\mathrm r}}=\operatorname{diag}(\mp i,\pm i),
$$
so a scalar root acts with two equal eigenvalues and a sector root with two opposite eigenvalues. The classes have two elements each and are disjoint.

*Proof.* $\vec u_{\mathrm r}\Pi_{\mathrm{id},++}=-i\Pi_{\mathrm{id},++}$ and $\vec u_{\mathrm r}\Pi_{\mathrm{id},--}=i\Pi_{\mathrm{id},--}$, from the proof of the involution theorem, multiplied by $i$; and $i$ acts on both lines as the scalar $i$. The eigenvalues of $L_R$ on the plane are its eigenvalues on the two lines, and the pairs $(i,i)$ and $(-i,i)$ are the two rows of the display.

**Proposition (how the automorphisms act on the roots).** The tessarine sign $\breve Q\mapsto\breve Q_{\mathrm{ts}}=Q_t-Q_r\vec u_{\mathrm r}$ is an algebra automorphism that fixes $\pm i$ and exchanges $\vec u_{\mathrm r}$ and $-\vec u_{\mathrm r}$; the bar $\breve Q\mapsto\bar{\breve Q}=\bar Q_t+\bar Q_r\vec u_{\mathrm r}$ is an algebra automorphism that exchanges $i$ and $-i$ and fixes $\pm\vec u_{\mathrm r}$. In idempotent coordinates the tessarine sign sends $(Q_+,Q_-)$ to $(Q_-,Q_+)$ and the bar sends it to $(\bar Q_-,\bar Q_+)$.

*Proof.* Both maps are computed on the two complex coordinates; the tessarine sign leaves $Q_t$ and negates $Q_r$, the bar conjugates both coefficients. $i$ has $Q_t=i,Q_r=0$ and $\vec u_{\mathrm r}$ has $Q_t=0,Q_r=1$, which gives the action on the four roots. Since $Q_\pm=Q_t\mp iQ_r$, negating $Q_r$ swaps the two coordinates, and conjugating both sends $(Q_+,Q_-)$ to $(\overline{Q_t+iQ_r},\overline{Q_t-iQ_r})=(\bar Q_-,\bar Q_+)$.

**Theorem (the classification).** The complex structures of $\mathbb{B}_{\mathrm{red}}$ that are multiplications by an element of the algebra are the four $L_R$ with $R^{2}=-1$. Under the group generated by the tessarine sign and the bar they form a single orbit of four, and the intrinsic distinction of the two classes is the pair of eigenvalues on the idempotent plane (equal: scalar type; opposite: sector type). No other complex structure of the algebra exists, and there is no one-parameter family of them.

*Proof.* A complex structure $J$ of the algebra that is a multiplication is $L_R$ with $R=J(1)$, and $J^{2}=-\mathrm I$ gives $R^{2}=-1$; the list is the four roots. The automorphisms act as the proposition states, transitively on the four; the pair of eigenvalues on the idempotent plane is preserved by an algebra automorphism, because an automorphism permutes the two idempotent lines and fixes the scalars. The set is finite, so no continuum occurs.

**Remark (the complex structures of the underlying $\mathbb{R}^{4}$).** The set of all real linear maps $J$ on $\mathbb{R}^{4}$ with $J^{2}=-\mathrm I$ is the homogeneous space $\mathrm{GL}_{4}(\mathbb{R})/\mathrm{GL}_{2}(\mathbb{C})$, of real dimension $16-8=8$, with two connected components distinguished by the orientation. The four structures of this article are four points of that space.

## Summary

| object | value |
|---|---|
| roots of $R^{2}=-1$ | $\pm i,\ \pm\vec u_{\mathrm r}$; four points, no continuum |
| scalar type | $\pm i$: $L_{\pm i}=\operatorname{diag}(\pm i,\pm i)$ on the idempotent plane |
| sector type | $\pm\vec u_{\mathrm r}$: $L_{\pm\vec u_{\mathrm r}}=\operatorname{diag}(\mp i,\pm i)$ |
| commuting pair | $J_1=L_i$, $J_2=L_{\vec u_{\mathrm r}}$, $J_1J_2=J_2J_1=L_{i\vec u_{\mathrm r}}$ |
| the product | $S=L_{i\vec u_{\mathrm r}}$, $S^{2}=+\mathrm I$, eigenspaces $\mathbb{C}\Pi_{\mathrm{id},\mp}$ with eigenvalues $\pm1$ |
| planes of $J_1$ | $\operatorname{span}\{1,i\}$, $\operatorname{span}\{\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$ |
| planes of $J_2$ | $\operatorname{span}\{1,\vec u_{\mathrm r}\}$, $\operatorname{span}\{i,i\vec u_{\mathrm r}\}$ |
| split plane | $\operatorname{span}\{1,i\vec u_{\mathrm r}\}$; $S$ acts with $+1,-1$; $\langle\cdot\rangle_{\mathrm{ts}}$ restricts to $a^{2}-d^{2}$ |
| automorphisms | tessarine sign fixes $\pm i$ and swaps $\pm\vec u_{\mathrm r}$; bar fixes $\pm\vec u_{\mathrm r}$ and swaps $\pm i$ |
| ambient set | $\mathrm{GL}_{4}(\mathbb R)/\mathrm{GL}_{2}(\mathbb C)$, real dimension $8$, two components |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\mathbb{B}_{\mathrm{red}}$ | the reduced biquaternion algebra, $\mathbb C\oplus\mathbb C$ | *Reduced Biquaternion Space* |
| $L_R$ | the multiplication operator $\breve X\mapsto R\breve X$ | *The Multiplication Operators of the Algebra of the Reduced Biquaternions* |
| $J_1,J_2,S$ | $L_i$, $L_{\vec u_{\mathrm r}}$, $L_{i\vec u_{\mathrm r}}$ | this article |
| $\Pi_{\mathrm{id},\pm}$ | $\tfrac12(1\pm i\vec u_{\mathrm r})$ | *Square Roots of One and the Idempotents* |
| $Q_\pm$ | $Q_t\mp iQ_r$, the idempotent coordinates | *Reduced Biquaternion Space* |
| $P_{\mathrm{s}}$ | the split plane $\operatorname{span}\{1,i\vec u_{\mathrm r}\}$ | this article |

## Further Reading

- Paul R. Halmos, *Finite-Dimensional Vector Spaces* (Springer, 1974), for complex structures of a real vector space and the complexification of a real operator.
- William Fulton and Joe Harris, *Representation Theory* (Springer, 1991), for the homogeneous space $\mathrm{GL}_{4}(\mathbb R)/\mathrm{GL}_{2}(\mathbb C)$ and the orientation components of the set of complex structures.
- [Reduced Biquaternion Space](reduced-biquaternion-space.html), for the algebra, the product and the idempotent frame.
- [The Two Involutions and the Group of Involutions of the Reduced Biquaternions](the-two-involutions-and-the-group-of-involutions.html), for the tessarine sign, the bar and the star.
- [Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions](square-roots-of-one-and-the-idempotents-of-the-algebra-of-the-reduced-biquaternions.html), for the four idempotents and the two idempotent lines.
- [The Four Products, Their Forms and Their Algebraic Norms](the-four-products-their-forms-and-their-algebraic-norms.html), for $\langle\cdot\rangle_{\mathrm{ts}}$ on the split plane.
- [The Multiplication Operators of the Algebra of the Reduced Biquaternions](the-multiplication-operators-of-the-algebra-of-the-reduced-biquaternions.html), for $L_{\breve Q}$, its spectrum and its kernel.
