# __The Krein Norm and Its Partition of the Reduced Biquaternion Algebra__

## Introduction

On the real four-space of the reduced biquaternion algebra the plain sesquilinear form
$$
\langle\breve Q_1,\breve Q_2\rangle_* = Q_{1t}\bar Q_{2t}-Q_{1r}\bar Q_{2r},\qquad \langle\breve Q\rangle_*=|Q_t|^{2}-|Q_r|^{2}
$$
is an indefinite Hermitian form of signature $(2,2)$: its negative space is one-dimensional as a complex space, its positive space one-dimensional, and the form is a **Krein inner product**, that is an indefinite inner product for which the space splits into two orthogonal definite parts. This article introduces the **Krein norm** $\langle\breve Q\rangle_*$, its **partition** of the algebra into the Kr-regular set $\{\langle\breve Q\rangle_*\neq0\}$ and the Kr-degenerate set $\{\langle\breve Q\rangle_*=0\}$, the two sign regions, the null cone, the Lagrangian planes and the Witt index, and it compares the Kr-partition with the algebraic (reduced-norm) partition of the four strata.

**The results.**
1. **The fundamental symmetry.** The tessarine sign $\breve Q\mapsto\breve Q_{\mathrm{ts}}=Q_t-Q_r\vec u_{\mathrm r}$ is an $\langle\cdot,\cdot\rangle_*$-self-adjoint involution, and $\langle\breve Q_1,\breve Q_2\rangle_*=\langle\breve Q_1,\breve Q_{2,\mathrm{ts}}\rangle_{\mathrm{ts}*}$. In the orthogonal decomposition $\mathbb B_{\mathrm{red}}=\mathbb C\cdot1\oplus\mathbb C\cdot\vec u_{\mathrm r}$ the form $\langle\cdot,\cdot\rangle_*$ is $+|Q_t|^{2}$ on the scalar line and $-|Q_r|^{2}$ on the axis line: the Krein signature is $(1,1)$ over $\mathbb C$, that is $(2,2)$ over $\mathbb R$.
2. **The partition.** $\mathbb B_{\mathrm{red}}=\{\langle\breve Q\rangle_*\neq0\}\sqcup\{\langle\breve Q\rangle_*=0\}$: the **Kr-regular set** $\{|Q_t|\neq|Q_r|\}$ and the **Kr-degenerate cone** $\{|Q_t|=|Q_r|\}$, a real cone of dimension $3$.
3. **The sign regions.** The Kr-regular set splits into $\mathcal K_+=\{|Q_t|>|Q_r|\}$ and $\mathcal K_-=\{|Q_t|<|Q_r|\}$, both open, both invariant under multiplication by $\mathbb C^{*}$, and exchanged by multiplication by $\vec u_{\mathrm r}$ and by the star; $\mathcal K_+$ contains the scalar line minus the origin and $\mathcal K_-$ the axis line minus the origin.
4. **The cone.** The Kr-degenerate cone is the cone over the Clifford torus $T^{2}$: its projectivisation is the torus $T^{2}$; the two idempotent lines and $\mathbb C(1\pm\vec u_{\mathrm r})$, $\mathbb C(i\pm\vec u_{\mathrm r})$ are complex lines of the cone.
5. **The Witt index.** The Witt index of $\langle\cdot,\cdot\rangle_*$ is $2$: the maximal isotropic real planes are the Lagrangian planes, they form two circles (two rulings), and they are exactly the $2$-planes on which the form vanishes identically.
6. **The doubly-null set.** $\{\langle\breve Q\rangle_*=0\}\cap\{\langle\breve Q\rangle_{\mathrm{ts}}=0\}=\mathbb C\Pi_{\mathrm{id},++}\cup\mathbb C\Pi_{\mathrm{id},--}$: the doubly-null set is the union of the two idempotent lines, that is $\Sigma_{01}\cup\Sigma_{00}$; it is **not** $\{0\}$.
7. **The comparison with the algebraic strata.** The Kr-degenerate cone is not nested in the N-null set and conversely: $\Sigma_{10}\subset\mathcal K_+$, $\Sigma_{01}\cup\Sigma_{00}$ is contained in the cone, and the regular stratum $\Sigma_{11}$ meets all three sets $\mathcal K_+$, $\mathcal K_-$ and the cone.
8. **The definite twin.** $\langle\breve Q\rangle_{\mathrm{ts}*}=|Q_t|^{2}+|Q_r|^{2}$ has no degenerate locus except $0$: its Kr-degenerate set is the singleton $\{0\}$, and $\mathbb B_{\mathrm{red}}\setminus\{0\}$ is a single region of definite sign. This is the reduced-specific phenomenon: the two twins $\langle\cdot\rangle_*$ and $\langle\cdot\rangle_{\mathrm{ts}*}$ are the difference and the sum of the same two squares.

**The warning.** The Kr-partition (by the sign of $\langle\cdot\rangle_*$) is not the algebraic partition (by the reduced norm $Q_+Q_-$). The non-invertible set is the union of the two idempotent lines, a subset of the cone; but the generic point of the cone is a unit, and the generic point of the positive region is not a unit either.

**The boundaries.** The four forms are *The Forms of the Algebra of the Reduced Biquaternions*; the geometry of the cones and level sets is *The Algebraic Norms of the Reduced Biquaternion Algebra: Cones and Level Sets*; the four strata are *The Four Strata of the Reduced Biquaternion Algebra*; the invertibility criterion is *Norm and Invertibility in the Algebra of the Reduced Biquaternions*; the rank-one operators of the form are *The Sesquilinear Forms on the Reduced Biquaternion Space*.

**Notation.** $\breve Q=Q_t+Q_r\vec u_{\mathrm r}$, $Q_t,Q_r\in\mathbb C$; $Q_\pm=Q_t\mp iQ_r$; $Q_{\mathrm{ts}}=Q_t-Q_r\vec u_{\mathrm r}$; $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$; $\Sigma_{ij}$ the four algebraic strata.

## The Krein Inner Product and Its Fundamental Symmetry

**Theorem (the Krein structure).** The form $\langle\cdot,\cdot\rangle_*$ is a Krein inner product on the real four-space: $\mathbb B_{\mathrm{red}}=\mathbb C\cdot1\oplus\mathbb C\cdot\vec u_{\mathrm r}$, the two lines are $\langle\cdot,\cdot\rangle_*$-orthogonal, and
$$
\langle\breve Q_1,\breve Q_2\rangle_*=\langle\breve Q_1,\breve Q_{2,\mathrm{ts}}\rangle_{\mathrm{ts}*}
$$
with $\breve Q_{2,\mathrm{ts}}=Q_{2t}-Q_{2r}\vec u_{\mathrm r}$. The tessarine sign is $\langle\cdot,\cdot\rangle_*$-self-adjoint, $\langle\breve Q_{1,\mathrm{ts}},\breve Q_2\rangle_*=\langle\breve Q_1,Q_{2,\mathrm{ts}}\rangle_*$, and its $\pm1$-eigenspaces are the scalar line and the axis line.

*Proof.* On the scalar line $\langle a\rangle_*=|a|^{2}$ and on the axis line $\langle a\vec u_{\mathrm r}\rangle_*=-|a|^{2}$: the two lines are non-degenerate and orthogonal (their inner product is $Q_{1t}\bar Q_{2t}-Q_{1r}\bar Q_{2r}$ with one of the two coordinates zero). For the identity, $\langle\breve Q_1,\breve Q_{2,\mathrm{ts}}\rangle_{\mathrm{ts}*}=Q_{1t}\bar Q_{2t}+Q_{1r}\overline{(-Q_{2r})}=Q_{1t}\bar Q_{2t}-Q_{1r}\bar Q_{2r}$. Self-adjointness is the computation $\langle\breve Q_{1,\mathrm{ts}},\breve Q_2\rangle_*=\bar Q_{1t}Q_{2t}+\bar Q_{1r}Q_{2r}$ — reordered, $Q_{1t}\bar Q_{2t}+Q_{1r}\bar Q_{2r}=\langle\breve Q_1,\breve Q_{2,\mathrm{ts}}\rangle_*$. The eigenspaces of the tessarine sign are the scalar line ($+1$) and the axis line ($-1$).

**Corollary (the signature).** Over $\mathbb R$ the form $\langle\cdot,\cdot\rangle_*$ has signature $(2,2)$: $q_1^{2}+q_2^{2}-q_3^{2}-q_4^{2}$ in the basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ with $Q_t=q_1+iq_2$, $Q_r=q_3+iq_4$; over $\mathbb C$ the Hermitian form $\langle\cdot,\cdot\rangle_*$ has inertia $(1,1)$, with positive space $\mathbb C\cdot1$ and negative space $\mathbb C\cdot\vec u_{\mathrm r}$.

*Proof.* In the real basis the form is diagonal $(1,1,-1,-1)$ — the two squares of the components of $Q_t$ and the two negative squares of the components of $Q_r$. The complex inertia is read from the decomposition of the previous theorem.

## The Kr-Regular and Kr-Degenerate Partition

**Definition (the Kr-partition).** The **Krein norm** is $\langle\breve Q\rangle_*=|Q_t|^{2}-|Q_r|^{2}$. The **Kr-regular set** is $\{\langle\breve Q\rangle_*\neq0\}$, the **Kr-degenerate set** is $\{\langle\breve Q\rangle_*=0\}$; an element is Kr-regular or Kr-degenerate accordingly.

**Theorem (the partition).**
$$
\mathbb B_{\mathrm{red}}=\{|Q_t|\neq|Q_r|\}\sqcup\{|Q_t|=|Q_r|\},
$$
and the Kr-degenerate set is the cone $\{|Q_t|=|Q_r|\}$ generated by the torus $\{Q_t=e^{i\alpha}t,\ Q_r=e^{i\beta}t;\ t\ge0\}$.

*Proof.* For any real number $\langle\breve Q\rangle_*$ one has $\langle\breve Q\rangle_*\neq0$ or $\langle\breve Q\rangle_*=0$, and $|Q_t|^{2}-|Q_r|^{2}=0$ iff $|Q_t|=|Q_r|$; the parametrisation with $t\ge0$ runs over all such pairs since $Q_t$ and $Q_r$ are complex.

**Theorem (the Kr-degenerate set is a cone).** The Kr-degenerate set is invariant under multiplication by $\mathbb C^{*}$: $\langle\lambda\breve Q\rangle_*=|\lambda|^{2}\langle\breve Q\rangle_*$ for $\lambda\in\mathbb C$; it is closed, arcwise connected and has real dimension $3$, with the origin as its only singular set.

*Proof.* The scaling identity is the expansion $|\lambda Q_t|^{2}-|\lambda Q_r|^{2}=|\lambda|^{2}(|Q_t|^{2}-|Q_r|^{2})$, which also proves the invariance of regularity. $\{0\}$ is the vertex; the set $\{|Q_t|=|Q_r|=t>0\}$ is the product of the two circles of radius $t$: a torus, connected, of real dimension $3$ with the vertex adjoined. Away from the origin the defining function $\langle\breve Q\rangle_*$ has gradient $2(q_1,q_2,-q_3,-q_4)\neq0$: the cone is smooth outside $0$.

## The Two Sign Regions

**Theorem (the sign regions).** The Kr-regular set is the disjoint union $\mathcal K_+\sqcup\mathcal K_-$ of
$$
\mathcal K_+=\{|Q_t|>|Q_r|\},\qquad \mathcal K_-=\{|Q_t|<|Q_r|\},
$$
both open, arcwise connected, invariant under multiplication by $\mathbb C^{*}$ and under the involution of the bar; the multiplication by $\vec u_{\mathrm r}$ and the star exchange them.

*Proof.* $\langle\breve Q\rangle_*$ is continuous and real-valued and vanishes exactly on the cone, so each of $\mathcal K_{\pm}$ is open and is a union of connected components of the complement. Scaling by $\lambda\in\mathbb C^{*}$ multiplies $\langle\breve Q\rangle_*$ by $|\lambda|^{2}$ and preserves each region; multiplication by $\vec u_{\mathrm r}$ sends $(Q_t,Q_r)$ to $(Q_r,Q_t)$ and negates the norm, so it exchanges the regions; the star has $Q^{*}_t=\bar Q_t$, $Q^{*}_r=-\bar Q_r$ and preserves $|Q_t|^{2}-|Q_r|^{2}$; the bar conjugates the coefficients and preserves the norm. Connectivity: for $\breve Q\in\mathcal K_+$ the path $s\mapsto(Q_t,sQ_r)$, $s\in[0,1]$, stays in $\mathcal K_+$ because $|sQ_r|\le|Q_r|<|Q_t|$, and joins $\breve Q$ to the punctured scalar line, which is connected; for $\breve Q\in\mathcal K_-$ the path $s\mapsto(sQ_t,Q_r)$ joins $\breve Q$ to the punctured axis line, which is connected.

**Corollary (the two lines).** The scalar line $\mathbb C$ minus $0$ lies in $\mathcal K_+$; the axis line $\mathbb C\vec u_{\mathrm r}$ minus $0$ lies in $\mathcal K_-$; the two idempotent lines lie in the cone.

*Proof.* On $\mathbb C\cdot1$: $\langle\breve Q\rangle_*=|a|^{2}>0$; on $\mathbb C\cdot\vec u_{\mathrm r}$: $-|a|^{2}<0$; on $\mathbb C\Pi_{\mathrm{id},\pm}$ one of $Q_\pm$ vanishes and $\langle\breve Q\rangle_*=\mathrm{Re}(Q_+\bar Q_-)=0$.

## The Witt Index and the Lagrangian Planes

**Theorem (the Witt index).** Let $b(\breve Q_1,\breve Q_2)=\mathrm{Re}\langle\breve Q_1,\breve Q_2\rangle_*$; in the real coordinates this is $q_1q_1'+q_2q_2'-q_3q_3'-q_4q_4'$, a symmetric bilinear form of signature $(2,2)$. Its Witt index is $2$: the maximal totally isotropic subspaces are the real $2$-planes on which $b$ vanishes identically, and they exist.

*Proof.* If $W$ is totally isotropic then $W\subset W^{\perp}$ and $\dim W\le\tfrac12\dim\mathbb R^{4}=2$. The plane $\mathbb C(1+\vec u_{\mathrm r})$ is totally isotropic: for $\breve Q=\lambda(1+\vec u_{\mathrm r})$ and $\breve Q'=\mu(1+\vec u_{\mathrm r})$ one has $Q_t=Q_r=\lambda$ and $Q'_t=Q'_r=\mu$, so $b(\breve Q,\breve Q')=\mathrm{Re}(\lambda\bar\mu-\lambda\bar\mu)=0$. Hence the Witt index is $2$.

**Theorem (the Lagrangian planes).** The Lagrangian planes of $b$ form two circles
$$
\mathcal L^{(1)}=\bigl\{\mathbb C(e^{i\theta}+\vec u_{\mathrm r}):\theta\in S^{1}\bigr\},\qquad
\mathcal L^{(2)}=\bigl\{\operatorname{span}_{\mathbb R}\bigl\{e^{i\theta}(1+\vec u_{\mathrm r}),\ e^{i\theta}(i-i\vec u_{\mathrm r})\bigr\}:\theta\in S^{1}\bigr\}.
$$
Each plane of $\mathcal L^{(1)}$ is a complex line; the planes of $\mathcal L^{(2)}$ are not complex lines; through the point $[1+\vec u_{\mathrm r}]$ there pass exactly the two planes $\mathbb C(1+\vec u_{\mathrm r})$ and $\operatorname{span}_{\mathbb R}\{1+\vec u_{\mathrm r},i-i\vec u_{\mathrm r}\}$, one from each family.

*Proof.* Let $v=1+\vec u_{\mathrm r}=e_1+e_3$; then $b(v,w)=w_1-w_3$, so $v^{\perp}=\{w:w_1=w_3\}$, of dimension $3$. A vector of $v^{\perp}$ is isotropic iff $w_1^2+w_2^2=w_3^2+w_4^2$, which with $w_1=w_3$ gives $w_2^2=w_4^2$, that is $w_2=\pm w_4$. The sign $+$ gives the plane $w_1=w_3$, $w_2=w_4$, that is $w=(w_1+iw_2)(1+\vec u_{\mathrm r})$: the complex line $\mathbb C(1+\vec u_{\mathrm r})$; the sign $-$ gives $w_1=w_3$, $w_2=-w_4$, that is $\operatorname{span}_{\mathbb R}\{1+\vec u_{\mathrm r},i-i\vec u_{\mathrm r}\}$. These are the only two, and multiplying by $e^{i\theta}$ produces two circles of them since multiplication by $e^{i\theta}$ scales $b$ by $1$. The plane of the second family is not a complex line because $i(1+\vec u_{\mathrm r})$ is not in it: $i+i\vec u_{\mathrm r}$ has coordinates $(w_1,w_2,w_3,w_4)=(0,1,0,1)$; the equation of the plane is $w_1=w_3$ and $w_2=-w_4$, and it fails ($1\neq-1$).

**Corollary (the idempotent lines are Lagrangian).** The two idempotent lines lie in $\mathcal L^{(1)}$: $\mathbb C\Pi_{\mathrm{id},++}=\mathbb C(e^{-i\pi/2}+\vec u_{\mathrm r})$ and $\mathbb C\Pi_{\mathrm{id},--}=\mathbb C(e^{i\pi/2}+\vec u_{\mathrm r})$, the members of $\mathcal L^{(1)}$ at $\theta=\mp\pi/2$.

*Proof.* $-i(-i+\vec u_{\mathrm r})=-1-i\vec u_{\mathrm r}=-(1+i\vec u_{\mathrm r})=-2\Pi_{\mathrm{id},++}$ and $i(i+\vec u_{\mathrm r})=-1+i\vec u_{\mathrm r}=-(1-i\vec u_{\mathrm r})=-2\Pi_{\mathrm{id},--}$; so the two lines are the members of $\mathcal L^{(1)}$ with $\theta=-\pi/2$ and $\theta=\pi/2$.

## The Doubly-Null Set

**Definition (doubly null).** An element is **doubly null** if it is null for the reduced norm and degenerate for the Krein norm: $\langle\breve Q\rangle_{\mathrm{ts}}=0$ and $\langle\breve Q\rangle_*=0$.

**Theorem (the doubly-null set).**
$$
\{\langle\breve Q\rangle_{\mathrm{ts}}=0\}\cap\{\langle\breve Q\rangle_*=0\}=\mathbb C\Pi_{\mathrm{id},++}\cup\mathbb C\Pi_{\mathrm{id},--}=\Sigma_{01}\cup\Sigma_{00}.
$$
The doubly-null set is the union of the two idempotent lines; it is **not** the singleton $\{0\}$.

*Proof.* $\langle\breve Q\rangle_{\mathrm{ts}}=0$ means $Q_+=0$ or $Q_-=0$ (the two idempotent lines); on those lines $\langle\breve Q\rangle_*=\mathrm{Re}(Q_+\bar Q_-)=0$. Conversely if $Q_+Q_-\neq0$ then $\{Q_+,Q_-\}\subset\mathbb C^{*}$ and $\langle\breve Q\rangle_*=\mathrm{Re}(Q_+\bar Q_-)$ can be $0$ (for instance $(Q_+,Q_-)=(1,i)$), so the intersection is exactly the two lines. In the notation of the four strata, the punctured idempotent lines are $\Sigma_{01}$ and the origin is $\Sigma_{00}$.

**Corollary (the generic cone point is a unit).** The Kr-degenerate cone is not contained in the non-invertible set: the points with $|Q_t|=|Q_r|=t>0$ and $Q_t=Q_r$ have $Q_+=t(1-i)\neq0$ and $Q_-=t(1+i)\neq0$.

*Proof.* Direct evaluation of $Q_\pm=Q_t\mp iQ_r$ at $Q_t=Q_r=t$.

## The Comparison with the Algebraic Strata

**Theorem (the position of the four strata).**
| stratum | the Kr-partition |
|---|---|
| $\Sigma_{10}=\{Q_+=Q_-\neq0\}=\mathbb C^{*}\cdot1$ | contained in $\mathcal K_+$ |
| $\Sigma_{01}=\mathbb C\Pi_{\mathrm{id},++}^{\bullet}\cup\mathbb C\Pi_{\mathrm{id},--}^{\bullet}$ | contained in the cone |
| $\Sigma_{00}=\{0\}$ | the vertex of the cone |
| $\Sigma_{11}$ | meets $\mathcal K_+$ ($(Q_+,Q_-)=(1,2)$), meets $\mathcal K_-$ ($(Q_+,Q_-)=(-i,i)$), meets the cone ($(Q_+,Q_-)=(1,i)$) |

*Proof.* $\Sigma_{10}$ is $\{Q_r=0,\ Q_t\neq0\}$, on which $\langle\breve Q\rangle_*=|Q_t|^{2}>0$, so $\Sigma_{10}\subset\mathcal K_+$. $\Sigma_{01}$ is the punctured idempotent lines, in the cone, and $\Sigma_{00}$ is the origin. The witnesses: for $(Q_+,Q_-)=(1,2)$ one has $Q_t=\tfrac32$ and $Q_r=\tfrac{2-1}{2i}=-\tfrac{i}{2}$, so $\langle\breve Q\rangle_*=\tfrac94-\tfrac14=2>0$; for $(Q_+,Q_-)=(-i,i)$ one has $Q_t=0$ and $Q_r=1$, so $\langle\breve Q\rangle_*=-1<0$; for $(Q_+,Q_-)=(1,i)$ one has $Q_t=\tfrac{1+i}{2}$ and $Q_r=\tfrac{i-1}{2i}$, of equal modulus $1/\sqrt{2}$, so $\langle\breve Q\rangle_*=0$. In each of the three pairs $Q_+\neq Q_-$ and $Q_+Q_-\neq0$, so the three witnesses lie in $\Sigma_{11}$.

**Corollary (the partitions are transverse).** Neither partition refines the other: $\Sigma_{10}\subset\mathcal K_+$ shows that an algebraic stratum can lie in a single region; $\Sigma_{11}$ meets all three parts of the Kr-partition; and the cone contains the whole of $\Sigma_{01}\cup\Sigma_{00}$ while it contains points of $\Sigma_{11}$ as well.

*Proof.* The four rows of the table.

## The Definite Twin

**Theorem (the definite twin has no degenerate locus).** For $\langle\breve Q\rangle_{\mathrm{ts}*}=|Q_t|^{2}+|Q_r|^{2}$ the zero set is the singleton $\{0\}$; the set $\mathbb B_{\mathrm{red}}\setminus\{0\}$ is a single region of positive sign, and the level sets are the spheres $\sqrt c\,S^{3}$ for $c>0$.

*Proof.* A sum of two moduli squared vanishes iff both vanish. The level set computation is that of the norms article.

**Corollary (the comparison of the twins).** $\langle\cdot\rangle_{\mathrm{ts}*}-\langle\cdot\rangle_{*}=2|Q_r|^{2}\ge0$ and $\langle\cdot\rangle_{\mathrm{ts}*}+\langle\cdot\rangle_{*}=2|Q_t|^{2}\ge0$: the two sesquilinear norms are the sum and the difference of the same two squares. The indefinite twin has the degenerate cone $\{|Q_t|=|Q_r|\}$; the definite twin has no degenerate locus other than the origin, and its level sets are the spheres.

*Proof.* Add and subtract the two definitions.

## The Restrictions to the Remarkable Planes

**Theorem (the restrictions).** On the eight remarkable planes the Krein norm restricts as follows:

| plane | parameter | $\langle\breve Q\rangle_*$ | signature |
|---|---|---|---|
| $\mathbb C\cdot1$ | $Q=a$ | $|a|^{2}$ | positive definite |
| $\mathbb C\cdot\vec u_{\mathrm r}$ | $Q=a\vec u_{\mathrm r}$ | $-|a|^{2}$ | negative definite |
| $\mathbb C\Pi_{\mathrm{id},++}$ | $Q=b\Pi_{\mathrm{id},++}$ | $0$ | identically null |
| $\mathbb C\Pi_{\mathrm{id},--}$ | $Q=b\Pi_{\mathrm{id},--}$ | $0$ | identically null |
| $\operatorname{span}_{\mathbb R}\{1,\vec u_{\mathrm r}\}$ | $Q=a+b\vec u_{\mathrm r}$ | $a^{2}-b^{2}$ | $(1,1)$ |
| $\operatorname{span}_{\mathbb R}\{i,i\vec u_{\mathrm r}\}$ | $Q=ai+bi\vec u_{\mathrm r}$ | $a^{2}-b^{2}$ | $(1,1)$ |
| $\operatorname{span}_{\mathbb R}\{1,i\vec u_{\mathrm r}\}$ | $Q=a+d\,i\vec u_{\mathrm r}$ | $a^{2}-d^{2}$ | $(1,1)$ |
| $\operatorname{span}_{\mathbb R}\{i,\vec u_{\mathrm r}\}$ | $Q=ai+b\vec u_{\mathrm r}$ | $a^{2}-b^{2}$ | $(1,1)$ |

*Proof.* Substitute $Q_t,Q_r$ on each plane in $|Q_t|^{2}-|Q_r|^{2}$: on $\mathbb C\Pi_{\mathrm{id},++}$ one has $(Q_+,Q_-)=(b,0)$ and $\langle\breve Q\rangle_*=\mathrm{Re}(b\cdot0)=0$; on the four real planes $Q_t$ and $Q_r$ are, respectively, $a$ and $b$; $ai$ and $bi$; $a$ and $di$; $ai$ and $b$, giving $a^{2}-b^{2}$, $a^{2}-b^{2}$, $a^{2}-d^{2}$, $a^{2}-b^{2}$.

**Corollary (the isotropic planes are the Lagrangian ones).** The two idempotent lines are the only complex lines among the eight planes on which $\langle\breve Q\rangle_*$ vanishes identically; they are Lagrangian.

*Proof.* The table: the only identically-null rows are the idempotent lines. They are complex lines of the isotropic cone, hence Lagrangian by the theorem on the Lagrangian planes.

## Summary

| object | value |
|---|---|
| Krein norm | $\langle\breve Q\rangle_*=|Q_t|^{2}-|Q_r|^{2}=q_1^{2}+q_2^{2}-q_3^{2}-q_4^{2}$ |
| signature | $(2,2)$ over $\mathbb R$; $(1,1)$ over $\mathbb C$ |
| fundamental symmetry | the tessarine sign $\breve Q\mapsto Q_t-Q_r\vec u_{\mathrm r}$ |
| Kr-regular | $\{|Q_t|\neq|Q_r|\}=\mathcal K_+\sqcup\mathcal K_-$ |
| Kr-degenerate | the cone $\{|Q_t|=|Q_r|\}$, over the Clifford torus $T^{2}$, dim $3$ |
| doubly null | $\mathbb C\Pi_{\mathrm{id},++}\cup\mathbb C\Pi_{\mathrm{id},--}=\Sigma_{01}\cup\Sigma_{00}$ |
| Witt index | $2$; Lagrangian planes: two circles $\mathcal L^{(1)},\mathcal L^{(2)}$ |
| definite twin | $\langle\breve Q\rangle_{\mathrm{ts}*}=|Q_t|^{2}+|Q_r|^{2}$, zero set $\{0\}$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\langle\breve Q\rangle_*$ | the Krein norm, $|Q_t|^{2}-|Q_r|^{2}$ | *The Forms of the Algebra of the Reduced Biquaternions* |
| $\mathcal K_{\pm}$ | the two sign regions | this article |
| $b$ | the real form $\mathrm{Re}\langle\cdot,\cdot\rangle_*$ of signature $(2,2)$ | this article |
| $\mathcal L^{(1)},\mathcal L^{(2)}$ | the two circles of Lagrangian planes | this article |
| $\Sigma_{ij}$ | the four algebraic strata | *The Four Strata of the Reduced Biquaternion Algebra* |

## Further Reading

- János Bognár, *Indefinite Inner Product Spaces* (Springer, 1974), for Krein spaces, fundamental symmetries, the Witt index and Lagrangian subspaces.
- Werner Greub, *Linear Algebra* (Springer, 1975), for the Witt index and the isotropic subspaces of a symmetric bilinear form.
- [The Forms of the Algebra of the Reduced Biquaternions](the-forms-of-the-algebra-of-the-reduced-biquaternions.html), for the four forms, their inertias and the bridge identity.
- [The Algebraic Norms of the Reduced Biquaternion Algebra: Cones and Level Sets](the-algebraic-norms-of-the-reduced-biquaternion-algebra-cones-and-level-sets.html), for the level sets and cones of the four norms.
- [The Four Strata of the Reduced Biquaternion Algebra](the-four-strata-of-the-reduced-biquaternion-algebra.html), for the strata $\Sigma_{ij}$.
- [Norm and Invertibility in the Algebra of the Reduced Biquaternions](norm-and-invertibility-in-the-algebra-of-the-reduced-biquaternions.html), for the invertibility criterion.
