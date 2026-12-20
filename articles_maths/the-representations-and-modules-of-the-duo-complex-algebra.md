# __The Representations and Modules of the Duo-Complex Algebra__

## Introduction

A representation of the duo-complex algebra $\mathcal{D}$ on a complex vector space $V$ is a $\mathbb{C}$-linear map
$$
\rho:\mathcal{D}\longrightarrow\operatorname{End}_{\mathbb{C}}(V)
$$
that preserves the product, $\rho(Q_1Q_2)=\rho(Q_1)\rho(Q_2)$. There is no requirement that $\rho$ send any element to the identity, because $\mathcal{D}$ has no unit. This article classifies the finite-dimensional representations and the finite-dimensional modules.

## The Data of a Representation

**A representation is an idempotent $P$ and a nilpotent $N$ satisfying the four relations.**

Put $P=\rho(\Pi_{\mathrm{id}})$ and $N=\rho(\Pi_{\mathrm{nil}})$. The defining relations of $\mathcal{D}$ become
$$
P^{2}=P,\qquad PN=0,\qquad NP=N,\qquad N^{2}=0.
$$

**Theorem (the decomposition of the space).** Let $P\in\operatorname{End}(V)$ satisfy $P^{2}=P$. Then
$$
V=U\oplus W,\qquad U=\operatorname{im}P,\qquad W=\ker P,
$$
and $P$ is the projection onto $U$ along $W$. The conditions $PN=0$ and $NP=N$ are equivalent to
$$
N(U)\subseteq W,\qquad N|_{W}=0.
$$
Thus a representation of $\mathcal{D}$ on $V$ is exactly a decomposition $V=U\oplus W$ together with a linear map $N:U\to W$, extended by zero on $W$.

*Proof.* For an idempotent $P$, every $v\in V$ is $Pv+(v-Pv)$ with $Pv\in U$ and $P(v-Pv)=Pv-P^{2}v=0$, so $V=U+W$. If $v\in U\cap W$, then $v=Pv=0$, so the sum is direct. The condition $PN=0$ says $P(Nv)=0$ for every $v$, that is $\operatorname{im}N\subseteq\ker P=W$. The condition $NP=N$ says $N(Pv)=Nv$ for every $v$; since $N|_{W}=0$ follows by taking $v\in W$, it says that $N$ is determined by its restriction to $U$ and vanishes on $W$. Conversely, a map $N$ with $N(U)\subseteq W$ and $N|_W=0$ satisfies $PN=0$ and $NP=N$, and $N^{2}=0$ follows from $N(U)\subseteq W$ and $N|_W=0$. ∎

**The action in coordinates.** For $Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$,
$$
\rho(Q)=Q_{\mathrm{id}}P+Q_{\mathrm{nil}}N,
\qquad
\rho(Q)(u+w)=Q_{\mathrm{id}}u+Q_{\mathrm{nil}}N(u).
$$

## The Simple Modules

**There are two one-dimensional simple modules.**

**Proposition (the trivial module).** Let $S_0=\mathbb{C}$ with the zero action,
$$
\Pi_{\mathrm{id}}\cdot s=0,\qquad \Pi_{\mathrm{nil}}\cdot s=0.
$$
Then $S_0$ is a simple module.

*Proof.* The relations hold with $P=N=0$. A one-dimensional space has no nonzero proper submodule. ∎

**Proposition (the character module).** Let $S_+=\mathbb{C}$ with
$$
\Pi_{\mathrm{id}}\cdot s=s,\qquad \Pi_{\mathrm{nil}}\cdot s=0.
$$
Then $S_+$ is a simple module.

*Proof.* The relations hold with $P=1$, $N=0$, and the space is one-dimensional. ∎

**These are the only simple modules.** If $V$ is simple, then either $U=0$ or $W=0$, because $U$ and $W$ are submodules: $U$ is stable under $P$ and under $N$ (since $N(U)\subseteq W\subseteq U$), and $W$ is stable because $P|_W=0$ and $N|_W=0$. If $U=0$ then $V=W$ and the action is zero, so $V\cong S_0$ with dimension one. If $W=0$, then $N:U\to0$ is zero, so $V=U$ and $P$ acts as the identity, giving $S_+$ with dimension one.

## The Indecomposables

**The regular module supplies the third indecomposable; the three indecomposables are $S_0$, $S_+$ and $\mathcal{D}$.**

Let $V=\mathcal{D}$ with the left action $\rho(Q)(R)=QR$. In the basis $(\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}})$,
$$
P=L_{\Pi_{\mathrm{id}}}=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
N=L_{\Pi_{\mathrm{nil}}}=\begin{pmatrix}0&0\\1&0\end{pmatrix},
$$
and $U=\mathbb{C}\Pi_{\mathrm{id}}$, $W=\mathbb{C}\Pi_{\mathrm{nil}}$, with $N:U\to W$ an isomorphism. The module is the **regular module** or **defining module**.

**Theorem (classification of the finite-dimensional representations).** Every finite-dimensional representation of $\mathcal{D}$ is isomorphic to a direct sum
$$
r\,\mathcal{D}\ \oplus\ p\,S_+\ \oplus\ q\,S_0,
\qquad r,p,q\ge0,
$$
where $r=\operatorname{rank}N$, $p=\dim(U)-\operatorname{rank}N$, and $q=\dim(W)-\operatorname{rank}N$.

*Proof.* Choose a basis of $U$ and a basis of $W$ in which the linear map $N:U\to W$ has rank normal form: $N(u_i)=w_i$ for $1\le i\le r$, $N(u_i)=0$ for $i>r$, and $N|_W=0$. The subspace $\operatorname{span}\{u_i,w_i\}$ for each $i\le r$ is a copy of $\mathcal{D}$, the remaining basis vectors of $U$ span copies of $S_+$, and the remaining basis vectors of $W$ span copies of $S_0$. ∎

**Corollary (indecomposables).** The indecomposable finite-dimensional modules are $S_0$, $S_+$ and $\mathcal{D}$, of dimensions $1$, $1$ and $2$.

## The Right Modules

**The right modules have the same classification, with the arrow reversed.**

For a right module, the maps $T_{\Pi_{\mathrm{id}}}:v\mapsto v\Pi_{\mathrm{id}}$ and $T_{\Pi_{\mathrm{nil}}}:v\mapsto v\Pi_{\mathrm{nil}}$ are denoted by $P$ and $N$. The relations read
$$
P^{2}=P,\qquad NP=0,\qquad PN=N,\qquad N^{2}=0.
$$
Writing $V=U\oplus W$ with $U=\operatorname{im}P$ and $W=\ker P$, the condition $NP=0$ says that $N$ vanishes on $U$, and $PN=N$ says that $N(V)\subseteq U$. Thus a right module is a decomposition $V=U\oplus W$ together with a linear map $N:W\to U$, extended by zero on $U$. The simple right modules are the same two one-dimensional modules $S_+$ and $S_0$, and every finite-dimensional right module decomposes as
$$
r\,\mathcal{D}\oplus p\,S_+\oplus q\,S_0
$$
with $r=\operatorname{rank}N$, $p=\dim(U)-\operatorname{rank}N$ and $q=\dim(W)-\operatorname{rank}N$.

## The Category of Modules

**The category of finite-dimensional left modules is the category of pairs $(U,W,N)$ with $N:U\to W$.**

The objects are triples $(V,U,W,N)$ with $V=U\oplus W$ and $N:U\to W$ linear. A morphism $f:V_1\to V_2$ is a linear map commuting with $P$ and $N$; it therefore maps $U_1$ into $U_2$ and $W_1$ into $W_2$, and the restriction $f_U:U_1\to U_2$ satisfies $f_W N_1=N_2 f_U$. Thus the category is equivalent to the category of representations of the quiver with two vertices and one arrow, with the arrow drawn from $U$ to $W$. The simple objects are the two vertices, and the third indecomposable is the arrow itself.

## The Two-Component Element Representation

**The element $Q$ is represented by its two Peirce coordinates, and the product is read in the two components.**

The map
$$
Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}
\longmapsto (Q_{\mathrm{id}},Q_{\mathrm{nil}})\in\mathbb{C}^{2}
$$
is the two-component representation of the carrier. In the regular module it is the coordinate column of $Q$, and in a general representation the pair $(Q_{\mathrm{id}},Q_{\mathrm{nil}})$ acts by $Q_{\mathrm{id}}P+Q_{\mathrm{nil}}N$. The first component is the character $\chi(Q)=Q_{\mathrm{id}}$; the second is the nilpotent coefficient.

## Summary

A finite-dimensional representation of $\mathcal{D}$ on $V$ is an idempotent $P$, a nilpotent $N$ with $PN=0$ and $NP=N$, equivalently a decomposition $V=U\oplus W$ and a linear map $N:U\to W$ extended by zero to $W$. The simple modules are the two one-dimensional modules $S_+$ (with $\Pi_{\mathrm{id}}$ acting as $1$ and $\Pi_{\mathrm{nil}}$ as $0$) and $S_0$ (with both acting as $0$). Every finite-dimensional module decomposes as
$$
r\,\mathcal{D}\oplus p\,S_+\oplus q\,S_0,
$$
where $r=\operatorname{rank}N$, $p=\dim U-\operatorname{rank}N$ and $q=\dim W-\operatorname{rank}N$; the indecomposables are $S_+$, $S_0$ and $\mathcal{D}$. The category of modules is the category of pairs $(U,W,N)$ with $N:U\to W$, the representation of the quiver with two vertices and one arrow.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $P=\rho(\Pi_{\mathrm{id}})$, $N=\rho(\Pi_{\mathrm{nil}})$ | the data of a representation |
| $P^{2}=P,\ PN=0,\ NP=N,\ N^{2}=0$ | the four relations on $P,N$ |
| $V=U\oplus W$, $N:U\to W$ | the decomposition determined by $P$ and $N$ |
| $S_+$ | the simple module with $\Pi_{\mathrm{id}}=1$, $\Pi_{\mathrm{nil}}=0$ |
| $S_0$ | the simple module with zero action |
| $\mathcal{D}$ | the regular left module, the two-dimensional indecomposable |
| $r\,\mathcal{D}\oplus p\,S_+\oplus q\,S_0$ | the classification of finite-dimensional modules |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Operators of the Duo-Complex Algebra](the-operators-of-the-duo-complex-algebra.html), for the left and right multiplications.
- [The Ideals and the Nilradical of the Duo-Complex Algebra](the-ideals-and-the-nilradical-of-the-duo-complex-algebra.html), for the two-sided ideals.
- [The Peirce Carrier as an Algebra](the-peirce-carrier-as-an-algebra.html), for the carrier and its right identity.
