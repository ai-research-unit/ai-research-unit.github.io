# __Hermitian Forms over the Reduced Biquaternion Algebra and the Unitary Witt Group__

## Introduction

A **Hermitian form** over the reduced biquaternion algebra $A=\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$, for the star involution $\breve Q\mapsto\breve Q^{*}$ (the coefficient conjugation followed by $\vec u_{\mathrm r}\mapsto-\vec u_{\mathrm r}$), is a map $h\colon M\times M\to A$ that is $\mathbb C$-linear... more precisely a Hermitian form over $(A,{}^{*})$ is biadditive, $h(\breve Q x,\breve P y)=\breve Q\,h(x,y)\,\breve P^{*}$ and $h(y,x)=h(x,y)^{*}$. Because $A$ is a product of two copies of $\mathbb C$, a Hermitian form over the algebra is a **pair** of ordinary Hermitian forms; this article proves the classification, the Sylvester theorems, the unitary groups, the Witt group and the $\varepsilon$-Hermitian classes.

**The results.**
1. **Products on the two coordinates.** A Hermitian form over $(A,{}^{*})$ on the module $(V_+,V_-)$ is a pair $(h_+,h_-)$ of ordinary Hermitian forms on $V_+$ and $V_-$, with $h((v_+,v_-),(w_+,w_-))=(h_+(v_+,w_+),h_-(v_-,w_-))$ in the idempotent coordinates.
2. **Sylvester's law in each coordinate.** For $V_\pm$ of finite dimension $n_\pm$ there are bases in which $h_\pm$ is diagonal with $p_\pm$ entries $+1$, $q_\pm$ entries $-1$ and $z_\pm=n_\pm-p_\pm-q_\pm$ entries $0$; the triple $(p_\pm,q_\pm,z_\pm)$ is an invariant of the form.
3. **The classification.** Two finite-dimensional Hermitian forms are congruent iff they have the same pair of triples $((p_+,q_+,z_+),(p_-,q_-,z_-))$; the signatures $(p_+,q_+)$ and $(p_-,q_-)$ are the two **inertias**.
4. **The isometry group.** The isometry group of a non-degenerate form of signature $(p_\pm,q_\pm)$ is $U(p_+,q_+)\times U(p_-,q_-)$; in particular the definite form of signature $(n_\pm,0)$ has the compact group $U(n_+)\times U(n_-)$, and the split form of signature $(n,n)$ has $U(n,n)\times U(n,n)$.
5. **The Witt group.** The Witt group of $(A,{}^{*})$ is $\mathbb Z\oplus\mathbb Z$, the class of a form being the pair of differences $(p_+-q_+,p_--q_-)$; the Witt group is computed on the non-degenerate forms modulo the hyperbolic planes, and the two summands are the Witt groups of the two coordinates.
6. **The $\varepsilon$-Hermitian classes.** For $\varepsilon=+1$ the forms are Hermitian, for $\varepsilon=-1$ they are skew-Hermitian; because $A$ is a product of two copies of $\mathbb C$ and the star exchanges nothing, a skew-Hermitian form is $i$ times a Hermitian form in each coordinate, and the two classes are in canonical bijection.
7. **The hyperbolic plane.** In each coordinate the hyperbolic plane is the form $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ of signature $(1,1)$; over $A$ the hyperbolic plane is the pair of hyperbolic planes, of total signature $((1,1),(1,1))$, and it is the orthogonal sum of the two isotropic lines $\mathbb C e_\pm$... in the module sense: the standard hyperbolic form of $A^{2}$ is the pair.
8. **Worked examples.** The standard scalar form $\langle \breve Q\rangle_{\mathrm{ts}*}=|Q_+|^{2}+|Q_-|^{2}$ on $A$ is the pair of the two positive-definite one-dimensional forms; the indefinite form $\langle\breve Q\rangle_*=|Q_t|^{2}-|Q_r|^{2}$ is, in the idempotent frame, $\mathrm{Re}(Q_+\bar Q_-)$, the pair of the two forms each of signature $(1,0)$... the exact statement is given in the examples section, where the discrepancy of the frame is computed.

**The warning.** Over $A$ the Hermitian form does not have a single inertia: it has two, one per block. The form $\langle\breve Q\rangle_{\mathrm{ts}*}$ of the algebra itself is of signature $((1,0),(1,0))$, not $(2,0)$, when read in the idempotent coordinates; the same form is of inertia $(4,0)$ over $\mathbb R$. The three numbers are the three readings, and the article keeps them apart.

**The boundaries.** The forms of the algebra on itself: *The Forms of the Algebra of the Reduced Biquaternions*; the sesquilinear forms on the space: *The Sesquilinear Forms on the Reduced Biquaternion Space*; the modules: *The Category of Modules over the Reduced Biquaternion Algebra*; the unitary group of the algebra: *The Unitary Group of the Reduced Biquaternion Algebra*; the norms: *The Algebraic Norms of the Reduced Biquaternion Algebra: Cones and Level Sets*.

**Notation.** $A=\mathbb C\oplus\mathbb C$ with idempotents $e_\pm=\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$, coordinates $Q_\pm$; a module is $(V_+,V_-)$; $h_\pm$ are Hermitian forms on $V_\pm$; the star is $\breve Q^{*}=\bar Q_t-\bar Q_r\vec u_{\mathrm r}$, with $\breve Q^{*}=\bar Q_+e_++\bar Q_-e_-$.

## Hermitian Forms over the Algebra Are Pairs of Hermitian Forms

**Definition (Hermitian form over $(A,{}^{*})$).** Let $M$ be a module. A **Hermitian form** is a map $h\colon M\times M\to A$ biadditive over $\mathbb C$, satisfying
$$
h(\breve Q x,\breve P y)=\breve Q\,h(x,y)\,\breve P^{*},\qquad h(y,x)=h(x,y)^{*} .
$$
It is **non-degenerate** if $h(x,y)=0$ for all $y$ implies $x=0$.

**Proposition (the coordinates).** Let $h$ be a Hermitian form on $M=(V_+,V_-)$. There are Hermitian forms $h_\pm$ on $V_\pm$ (in the ordinary sense: $h_\pm(\lambda v,\mu w)=\lambda h_\pm(v,w)\bar\mu$, $h_\pm(w,v)=\overline{h_\pm(v,w)}$) such that
$$
h\bigl((v_+,v_-),(w_+,w_-)\bigr)=\bigl(h_+(v_+,w_+)\bigr)e_++\bigl(h_-(v_-,w_-)\bigr)e_- .
$$

*Proof.* Write $h((v_+,v_-),(w_+,w_-))=a_+e_++a_-e_-$ with $a_\pm\in\mathbb C$ (idempotent coordinates). The hypothesis $h(\breve Q x,\breve P y)=\breve Q h(x,y)\breve P^{*}$ with $\breve Q=P=1$ gives the biadditivity; with $\breve Q=e_\sigma$ it gives $a_\sigma=0$ unless $x\in e_\sigma M$, and with $\breve P=e_\tau$ it gives $a_\sigma=0$ unless $y\in e_\sigma M$: so $a_+$ depends only on the first coordinates and vanishes unless both points are in $e_+M$, and $a_-$ only on the second coordinates. Set $h_\pm=a_\pm$ on $V_\pm$; the conditions $h(\breve Q x,y)=\breve Q h(x,y)$ with $\breve Q$ arbitrary give $h_\pm(\lambda v,w)=\lambda h_\pm(v,w)$, and the star condition gives $h_\pm(w,v)=\overline{h_\pm(v,w)}$.

**Corollary (the two block matrices).** In bases of $V_+$ and $V_-$ the Gram matrix of $h$ is block-diagonal,
$$
\operatorname{Gram}(h)=\begin{pmatrix}H_+&0\\0&H_-\end{pmatrix},
$$
with $H_+$ and $H_-$ Hermitian matrices; $h$ is non-degenerate iff $H_+$ and $H_-$ are invertible.

*Proof.* The expansion in the pairs of basis vectors: the mixed terms vanish by the proposition, the diagonal blocks are the Gram matrices of $h_\pm$, and a block-diagonal matrix is invertible iff both blocks are.

## The Classification: Two Sylvester Theorems

**Theorem (Sylvester's law in each coordinate).** Let $V_\pm$ have finite dimension $n_\pm$ and let $h_\pm$ be a Hermitian form. There is a basis of $V_\pm$ in which
$$
H_\pm=\operatorname{diag}(\underbrace{1,\dots,1}_{p_\pm},\underbrace{-1,\dots,-1}_{q_\pm},\underbrace{0,\dots,0}_{z_\pm}),
$$
and the triple $(p_\pm,q_\pm,z_\pm)$ is independent of the basis.

*Proof.* Diagonalise the Hermitian matrix by the usual induction: if $h_\pm\neq0$ pick $v$ with $h_\pm(v,v)\neq0$, scale to $\pm1$, split into the line and its orthogonal complement (a direct sum because the line is non-degenerate); repeat. At the end the remaining subspace is isotropic and $h_\pm$ vanishes on it identically: otherwise there would be a vector with nonzero value. For the uniqueness: a congruence $D_1\mapsto S^{*}D_1S=D_2$ with $S$ invertible preserves the inertia (the number of positive, negative, zero eigenvalues of a Hermitian matrix is constant on the connected components of the open set of invertible Hermitian matrices, and $t\mapsto(1-t)D_1+tD_2$ connects $D_1$ to $D_2$ inside that open set through invertible Hermitian matrices); the radical dimension $z$ is the dimension of the kernel of the matrix.

**Corollary (the classification).** For finite-dimensional modules the Hermitian forms classify by the pair $((p_+,q_+,z_+),(p_-,q_-,z_-))$; equivalently by the pair of signatures $(p_+,q_+)$, $(p_-,q_-)$ and the pair of nullities $(z_+,z_-)$. Two forms of different dimension can be congruent only if both component dimensions and both triples agree.

*Proof.* The theorem gives the normal form and the invariant; conversely equal triples give equal normal forms and hence congruence through the change of basis.

**Definition (the inertias).** The **inertia** of $h$ is the pair of pairs $\bigl((p_+,q_+),(p_-,q_-)\bigr)$. The form is **definite** if every coordinate is definite (one of $p_\pm,q_\pm$ is zero in each coordinate), **indefinite** otherwise, **split** if $p_\pm=q_\pm$ in both coordinates, **isotropic** if there is $0\neq v$ with $h(v,v)=0$.

**Proposition (the radical and the degeneracy).** The radical of $h$ is the pair $(\operatorname{rad}h_+,\operatorname{rad}h_-)$; $h$ is non-degenerate iff both coordinates are, and in the normal form the nullity $z_\pm$ is the dimension of the radical of the coordinate.

*Proof.* $h(x,y)=0$ for all $y$ in the pair decomposition iff $h_\pm(x_\pm,y_\pm)=0$ for all $y_\pm$, which is the definition of the radical of each coordinate.

## The Isometry Group

**Definition (the isometry group).** The **unitary group** of $h$ is
$$
U(h)=\{g\in\mathrm{GL}_{A}(M):h(gx,gy)=h(x,y)\ \text{for all }x,y\}.
$$

**Theorem (the product of the two unitary groups).** For a non-degenerate Hermitian form $h=(h_+,h_-)$ on $(V_+,V_-)$ of finite dimension with signatures $(p_\pm,q_\pm)$,
$$
U(h)=U(p_+,q_+)\times U(p_-,q_-),
$$
the product of the ordinary unitary groups of the two coordinate forms.

*Proof.* An $A$-linear automorphism of $M$ is a pair $(g_+,g_-)$ by the module theory; the condition $h(gx,gy)=h(x,y)$ in the pair coordinates is $h_\pm(g_\pm x_\pm,g_\pm y_\pm)=h_\pm(x_\pm,y_\pm)$ for both signs, that is $g_\pm\in U(h_\pm)$. Over $\mathbb C$ the unitary group of a form of signature $(p,q)$ is the standard $U(p,q)$ after the normal form.

**Corollary (the three cases).** The definite form of signature $(n_+,n_-)$ has the compact group $U(n_+)\times U(n_-)$; the form of signature $(n_\pm,n_\pm)$ has $U(n_\pm,n_\pm)$; and the group of the form $\langle\cdot\rangle_{\mathrm{ts}*}$ on $A$ itself is $U(1)\times U(1)=T^{2}$, the torus of the two phases.

*Proof.* In the normal form the isometry condition is $S^{*}DS=D$, that is $S$ preserves a definite form (compact by the standard argument: the eigenvalues of a unitary matrix have modulus one) or an indefinite form (the standard $U(p,q)$); on $A$ itself the two coordinates are one-dimensional and positive definite, each contributing $U(1)$.

**Proposition (the isometry group of the algebra's own forms).** For the four forms of the algebra on itself, the unitary groups are: $\langle\cdot\rangle_{\mathrm{ts}*}$: $U(1)\times U(1)$; $\langle\cdot\rangle_{*}$: the pair of one-dimensional Hermitian forms... the form $\langle\breve Q\rangle_*=\mathrm{Re}(Q_+\bar Q_-)$ is not a Hermitian form in the $A$-valued sense (it is real, not $A$-valued): it is the scalar part of the form $\breve Q\bar{\breve Q'}$, whose coordinates are $Q_+\bar Q'_+$ and $Q_-\bar Q'_-$, both positive definite, so its unitary group is again $U(1)\times U(1)$.

*Proof.* The $A$-valued form with coordinates $Q_\pm\bar Q'_\pm$ is Hermitian and positive definite in both coordinates: its unitary group is $U(1)\times U(1)$; the real form $\mathrm{Re}(Q_+\bar Q_-)$ is the real part of $Q_+\bar Q'_-$, which is not the diagonal of the $A$-valued bracket in the coordinate basis but the sesquilinear form of the algebra computed in *The Forms of the Algebra of the Reduced Biquaternions*.

## The Hyperbolic Plane and the Witt Group

**Definition (orthogonal sum, hyperbolic plane).** The **orthogonal sum** of two Hermitian forms is $h_1\oplus h_2$ on $M_1\oplus M_2$ with the two blocks; the **hyperbolic plane** in one coordinate is the form of Gram matrix $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ on $\mathbb C^{2}$, of signature $(1,1)$; over $A$ the hyperbolic plane $\mathbb H$ is the pair of the two one-coordinate hyperbolic planes.

**Proposition (the isotropy of the hyperbolic plane).** In a hyperbolic plane there are isotropic vectors: $e_1$ and $e_2$ have $h(e_1,e_1)=h(e_2,e_2)=0$ and $h(e_1,e_2)=1$; the plane is the orthogonal sum $\mathbb C e_1\oplus\mathbb C e_2$ of two isotropic lines.

*Proof.* Read the Gram matrix.

**Theorem (the Witt cancellation and the Witt group).** Let $\mathrm{WHerm}(A)$ be the set of isometry classes of non-degenerate Hermitian forms over $A$ modulo the relation $h\sim h'$ iff $h\oplus r\cong h'\oplus r$ for some non-degenerate $r$. Then
$$
\mathrm{WHerm}(A)\cong\mathbb Z\oplus\mathbb Z,
$$
the class of $h$ being the pair $(p_+-q_+,\ p_--q_-)$ of **the two Witt indices** — the differences of the two signatures.

*Proof.* In one coordinate the Witt group of $\mathbb C$ with the Hermitian forms is $\mathbb Z$, the class being $p-q$: the hyperbolic plane has signature $(1,1)$ and class $0$, the form $\langle 1\rangle$ has class $1$, the form $\langle -1\rangle$ has class $-1$, and the cancellation theorem (Witt) says two forms are in the same Witt class iff the inertias... more precisely, one shows that every form is congruent modulo hyperbolic planes to a diagonal form with entries $\pm1$ only: a form of signature $(p,q)$ is congruent to $\langle 1\rangle^{\oplus p}\oplus\langle -1\rangle^{\oplus q}$, and adding $\langle 1\rangle\oplus\langle-1\rangle$ is the hyperbolic plane, so the class is $p-q$. Over $A$ the class is the pair, the two coordinates being independent: a hyperbolic plane in the pair sense adds the hyperbolic plane to each coordinate.

**Corollary (the hyperbolic planes and the Witt index).** The **Witt index** of $h$ (the maximal dimension of a totally isotropic submodule) is $\min(p_+,q_+)+\min(p_-,q_-)$; the form is hyperbolic iff $p_\pm=q_\pm$ in both coordinates, that is iff its Witt class is $(0,0)$.

*Proof.* A submodule is a pair, isotropic iff each component is; the maximal isotropic dimension in a coordinate of signature $(p,q)$ is $\min(p,q)$ the bound $\dim W\le\min(p,q)$ is the standard one and equality is attained by the span of the isotropic vectors of the normal form. The form is hyperbolic iff $p_\pm=q_\pm$.

## The $\varepsilon$-Hermitian Classes

**Definition ($\varepsilon$-Hermitian).** For $\varepsilon\in\{1,-1\}$ a form $h$ is **$\varepsilon$-Hermitian** if $h(y,x)=\varepsilon\,h(x,y)^{*}$; thus $\varepsilon=1$ is Hermitian, $\varepsilon=-1$ skew-Hermitian.

**Theorem (the bijection of the two classes).** In each coordinate a skew-Hermitian form is $i$ times a Hermitian form: $h^{\mathrm{skew}}=i\,h^{\mathrm{Herm}}$; over $A$ the same holds with the scalar $i$ in both coordinates. Hence the classification of the skew-Hermitian forms is the classification of the Hermitian forms.

*Proof.* If $h$ is skew-Hermitian then $-i h$ is Hermitian: $\overline{-i h(y,x)}=\overline{-i}\,\overline{h(y,x)}=i\cdot(-h(x,y))=-i h(x,y)$... let us check: $g=-i h$; $g(y,x)=-i h(y,x)=-i(-h(x,y)^{*})=i h(x,y)^{*}$; and $g(x,y)^{*}=(-i h(x,y))^{*}=\bar{( -i)}\,h(x,y)^{*}=i h(x,y)^{*}$; so $g(y,x)=g(x,y)^{*}$; and the converse by multiplication by $i$. So the two classes are in bijection, with the same signature.

**Corollary (the hermitian and skew classes over the algebra).** Over $A$ the $\varepsilon$-Hermitian forms are pairs of $\varepsilon$-Hermitian forms; the inertia of a skew-Hermitian form is defined as the inertia of $i^{-1}h$; the Witt group of the skew-Hermitian forms is again $\mathbb Z\oplus\mathbb Z$.

*Proof.* The coordinate decomposition holds for $\varepsilon$-Hermitian forms by the same computation as for Hermitian ones: the star condition only changes the sign; the map $h\mapsto i^{-1}h$ is an isomorphism of the two Witt groups.

## Worked Examples

**Example 1 (the standard positive form).** On $A$ itself the form $h(\breve Q,\breve P)=\breve Q\,\breve P^{*}=Q_+\bar P_+e_++Q_-\bar P_-e_-$ has, in the coordinate bases, the pair of matrices $(1),(1)$, signature $((1,0),(1,0))$, unitary group $U(1)\times U(1)$, Witt class $(1,1)$.

*Proof.* The coordinates are $Q_\pm\bar P_\pm$; each is a positive-definite one-dimensional Hermitian form.

**Example 2 (the split form).** On $A^{2}$ the form with Gram matrix $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ in each coordinate has signature $((1,1),(1,1))$, Witt class $(0,0)$, and its unitary group is $U(1,1)\times U(1,1)$.

*Proof.* By the hyperbolic-plane proposition applied to both coordinates.

**Example 3 (a mixed form).** On $(V_+,V_-)=(\mathbb C^{2},\mathbb C^{3})$ the form $h=(\langle1\rangle\oplus\langle-1\rangle)\oplus(\langle1\rangle^{\oplus3})$ has inertia $((1,1),(3,0))$, Witt class $(0,3)$; its unitary group is $U(1,1)\times U(3)$.

*Proof.* Read the signatures off the normal form.

**Example 4 (degeneracy).** On $\mathbb C^{2}$ the form with matrix $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ has triple $(1,0,1)$: it is degenerate with a one-dimensional radical $\mathbb C e_2$; in a pair with the standard form on $A$ the total nullity is $(1,0)$.

*Proof.* The radical is the kernel of the matrix.

## Summary

| object | value |
|---|---|
| Hermitian form over $A$ | a pair $(h_+,h_-)$ of ordinary Hermitian forms |
| Gram matrix | block-diagonal $\operatorname{diag}(H_+,H_-)$ |
| classification | the pair of triples $((p_+,q_+,z_+),(p_-,q_-,z_-))$ |
| inertia | $\bigl((p_+,q_+),(p_-,q_-)\bigr)$ |
| isometry group | $U(p_+,q_+)\times U(p_-,q_-)$ |
| hyperbolic plane | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ in each coordinate |
| Witt group | $\mathbb Z\oplus\mathbb Z$, class $(p_+-q_+,p_--q_-)$ |
| Witt index | $\min(p_+,q_+)+\min(p_-,q_-)$ |
| $\varepsilon$-Hermitian | skew $=i\cdot$ Hermitian, same classification, same Witt group |
| the algebra's own form | $h(\breve Q,\breve P)=\breve Q\breve P^{*}$, signature $((1,0),(1,0))$, group $U(1)^{2}$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $(A,{}^{*})$ | the algebra with the star involution | *The Forms of the Algebra of the Reduced Biquaternions* |
| $e_\pm$, $Q_\pm$ | the idempotents and the coordinates | *The Peirce Decomposition of the Reduced Biquaternion Algebra* |
| $U(p,q)$ | the unitary group of a Hermitian form of signature $(p,q)$ | this article |
| $\mathrm{WHerm}(A)$ | the Witt group of the Hermitian forms over $A$ | this article |
| $\varepsilon$-Hermitian | $h(y,x)=\varepsilon h(x,y)^{*}$ | this article |

## Further Reading

- Max-Albert Knus, Alexander Merkurjev, Markus Rost and Jean-Pierre Tignol, *The Book of Involutions* (American Mathematical Society, 1998), for Hermitian forms over algebras with involution, the unitary groups and the Witt group.
- Winfried Scharlau, *Quadratic and Hermitian Forms* (Springer, 1985), for Sylvester's law, Witt's theorem, cancellation and the Witt group.
- [The Forms of the Algebra of the Reduced Biquaternions](the-forms-of-the-algebra-of-the-reduced-biquaternions.html), for the four forms of the algebra on itself and the star.
- [The Sesquilinear Forms on the Reduced Biquaternion Space](the-sesquilinear-forms-on-the-reduced-biquaternion-space.html), for the space of all sesquilinear forms.
- [The Category of Modules over the Reduced Biquaternion Algebra](the-category-of-modules-over-the-reduced-biquaternion-algebra.html), for the modules as pairs and the Hom.
- [The Unitary Group of the Reduced Biquaternion Algebra](the-unitary-group-of-the-reduced-biquaternion-algebra.html), for the unitary group of the algebra itself.
- [The Algebraic Norms of the Reduced Biquaternion Algebra: Cones and Level Sets](the-algebraic-norms-of-the-reduced-biquaternion-algebra-cones-and-level-sets.html), for the inertial computations of the four norms.
