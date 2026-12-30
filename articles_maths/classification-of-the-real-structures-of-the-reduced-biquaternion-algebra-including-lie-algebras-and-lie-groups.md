# __Classification of the Real Structures of the Reduced Biquaternion Algebra, including Lie Algebras and Lie Groups__

## Introduction

The reduced biquaternion algebra is the complex algebra $A_{\mathbb C}=\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$. A **real structure** on it is a real algebra $A_{\mathbb R}$ whose complexification is $A_{\mathbb C}$:
$$
A_{\mathbb R}\otimes_{\mathbb R}\mathbb C\cong \mathbb C\oplus\mathbb C .
$$
This article classifies such real forms, their subalgebras, their involutions, their Lie algebras and their Lie groups. There are exactly two: the **split** form $\mathbb R\oplus\mathbb R$ and the **compact** form $\mathbb C$.

**The results.**
1. **The classification.** Up to isomorphism there are exactly two real forms: $\mathbb R\oplus\mathbb R$ (split) and $\mathbb C$ (compact); the isomorphism is established by the idempotent coordinates, which are defined over $\mathbb R$ for the split form and over $\mathbb C$ for the compact one.
2. **The criterion.** $\mathbb R\oplus\mathbb R$ is the form in which the idempotents exist over $\mathbb R$ (there are two nontrivial real idempotents); $\mathbb C$ is the form in which the only real idempotents are $0$ and $1$.
3. **The subalgebras of the split form.** $0$, the three real lines $\mathbb R(1,0)$, $\mathbb R(0,1)$, $\mathbb R(1,1)$ and the whole algebra; the ideals are $0$, the two coordinate lines and the whole.
4. **The subalgebras of the compact form.** $0$, $\mathbb R\cdot1$, $\mathbb C$: three, a chain.
5. **The involutions.** On the split form one nontrivial involution, the exchange of the two factors; on the compact form one, the conjugation. Their fixed spaces are the diagonal $\mathbb R(1,1)$ and the real line $\mathbb R\cdot1$ respectively.
6. **The Lie algebras.** Both forms are abelian Lie algebras of dimension $2$ over $\mathbb R$: the bracket is zero, the derived algebra is $0$, the centre is the whole algebra, the Killing form is zero.
7. **The Lie groups.** The unit group of $\mathbb R\oplus\mathbb R$ is $\mathbb R^{*}\times\mathbb R^{*}$, four open quadrants, isomorphic to $\{\pm1\}^{2}\times\mathbb R^{2}$; the unit group of $\mathbb C$ is $\mathbb C^{*}\cong S^{1}\times\mathbb R$, connected. The norm-one subgroups are $\{(a,a^{-1})\}\cong\mathbb R^{*}$ and $S^{1}$.
8. **The topological types.** The split form's unit group is non-compact and has four components; the compact form's unit group is connected and not compact (it contains $\mathbb R_{>0}$); the compact circles sit inside each.
9. **The real structures of the operators.** The two real forms $M_2(\mathbb R)$ and $\mathbb H$ of the matrix algebra that carries the complex structure of the reduced algebra are recorded in the comparison section; they are the two real forms of the complex $2\times2$ matrix algebra, and they are *not* real forms of the reduced algebra itself.

**The warning.** The two real forms differ in the behaviour of the idempotents, not in the dimension or in the Lie bracket: both are abelian of dimension $2$ over $\mathbb R$, and the dictionary of the real forms is the dictionary of the idempotents. The "compact" form $\mathbb C$ is not compact as an algebra; its **unit group is compact in its norm-one part**.

**The boundaries.** The complex algebra and its idempotents: *Reduced Biquaternion Space*, *Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions*; the real vector space structure: *Reduced Biquaternions as a Vector Space over R and C*; the complex structures of the algebra: *Classification of the Complex Structures of the Reduced Biquaternion Algebra, including Lie Algebras and Lie Groups*; the units: *The Group of Invertibles of the Algebra of the Reduced Biquaternions*; the Lie group and exponential structure: *Reduced Biquaternion Lie Group and Exponential Structure*; the automorphisms: *Reduced Biquaternion Automorphisms and Derivations*.

**Notation.** $A_{\mathbb C}=\mathbb C\oplus\mathbb C$; $e_\pm=\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$; $A_{\mathrm{split}}=\mathbb R\oplus\mathbb R$; $A_{\mathrm{comp}}=\mathbb C$; for $x\in A_{\mathbb R}$ we write $x=(x_+,x_-)$ in the idempotent coordinates.

## The Two Real Forms

**Theorem (the classification).** Let $A_{\mathbb R}$ be a real algebra of dimension $2$ with $A_{\mathbb R}\otimes_{\mathbb R}\mathbb C\cong\mathbb C\oplus\mathbb C$. Then $A_{\mathbb R}\cong\mathbb R\oplus\mathbb R$ or $A_{\mathbb R}\cong\mathbb C$, and these two are not isomorphic.

*Proof.* Complexify: $A_{\mathbb R}$ embeds in $A_{\mathbb C}$ as the fixed set of a $\mathbb C$-antilinear algebra automorphism $\sigma$ of $A_{\mathbb C}$ (the conjugation of the real form). The antilinear automorphisms of $\mathbb C\oplus\mathbb C$ are of the form $\sigma(x_+,x_-)=(\bar x_{\tau(+)}+\dots)$: precisely, an antilinear algebra automorphism permutes the two factors and conjugates: $\sigma(x_+,x_-)=(\bar x_{\pi(+)}?)$ — let us write $\sigma(x_+,x_-)=(\bar x_{\pi(1)},\bar x_{\pi(2)})$ with $\pi\in S_2$. Two cases.

*Case $\pi=\mathrm{id}$.* $\sigma(x_+,x_-)=(\bar x_+,\bar x_-)$. The fixed set is $\mathbb R\oplus\mathbb R$.

*Case $\pi=$ the transposition.* $\sigma(x_+,x_-)=(\bar x_-,\bar x_+)$. The fixed set is $\{(z,\bar z):z\in\mathbb C\}$, which is $\mathbb C$ through $z\mapsto(z,\bar z)$ (a real algebra isomorphism: $(z,\bar z)(w,\bar w)=(zw,\overline{zw})$).

The two are not isomorphic: the first has four idempotents ($0$, $(1,1)$ and $(1,0)$, $(0,1)$), the second exactly two ($0$ and $1$).

**Corollary (the idempotent criterion).** A real form is the split form iff it has a nontrivial idempotent; it is the compact form iff its only idempotents are $0$ and $1$.

*Proof.* In $\mathbb R\oplus\mathbb R$ the element $(1,0)$ is idempotent and different from $0,1$; in $\mathbb C$ an idempotent $z$ satisfies $z^{2}=z$, so $z\in\{0,1\}$.

**Proposition (the real dimensions and the complexification).** Both real forms have real dimension $2$; their complexifications are both $\mathbb C\oplus\mathbb C$; the split form has two real one-dimensional ideals, the compact form none.

*Proof.* $\dim_{\mathbb R}(\mathbb R\oplus\mathbb R)=2$, $\dim_{\mathbb R}\mathbb C=2$; $\mathbb C\otimes_{\mathbb R}\mathbb R\oplus\mathbb R=\mathbb C\oplus\mathbb C$; $\mathbb C\otimes_{\mathbb R}\mathbb C=\mathbb C\oplus\mathbb C$ (through $z\otimes w\mapsto(zw,z\bar w)$). The ideals: in the split form $\mathbb R(1,0)$ and $\mathbb R(0,1)$; in $\mathbb C$ none besides $0$ and the whole, because $\mathbb C$ is a field.

## The Subalgebras of the Split Form

**Theorem (the subalgebras of $\mathbb R\oplus\mathbb R$).** The subalgebras of $\mathbb R\oplus\mathbb R$ (not necessarily unital) are
$$
0,\qquad \mathbb R(1,0),\qquad \mathbb R(0,1),\qquad \mathbb R(1,1),\qquad \mathbb R\oplus\mathbb R .
$$
The ideals are $0$, $\mathbb R(1,0)$, $\mathbb R(0,1)$, $\mathbb R\oplus\mathbb R$; the diagonal $\mathbb R(1,1)$ is a subalgebra and not an ideal.

*Proof.* A one-dimensional subspace $\mathbb R(a,b)$ is a subalgebra iff $(a,b)^{2}=(a^{2},b^{2})\in\mathbb R(a,b)$, that is iff there is $\lambda$ with $a^{2}=\lambda a$, $b^{2}=\lambda b$: for $(a,b)\neq(0,0)$, either $\lambda=a=b$ (the diagonal) or $a=0$ (the line $\mathbb R(0,1)$) or $b=0$ (the line $\mathbb R(1,0)$). A two-dimensional subalgebra is the whole algebra. For the ideals: $I$ is an ideal iff $e_+I\subset I$ and $e_-I\subset I$ (multiplying by the idempotents of $\mathbb R\oplus\mathbb R$), so an ideal is a sum of the two coordinate lines $\mathbb R(1,0)$, $\mathbb R(0,1)$: four possibilities; the diagonal is not of that form.

**Corollary (the lattice).** The lattice of subalgebras has five elements: $0$, three lines (the two coordinate lines and the diagonal), the whole; the two coordinate lines are the minimal ideals and the diagonal is the diagonal copy of $\mathbb R$.

*Proof.* The list of the theorem; the coordinate lines are ideals, the diagonal is not and is isomorphic to $\mathbb R$.

## The Subalgebras of the Compact Form

**Theorem (the subalgebras of $\mathbb C$).** The real subalgebras of the real algebra $\mathbb C$ are
$$
0,\qquad \mathbb R\cdot1,\qquad \mathbb C ;
$$
they form a chain. The ideals are $0$ and $\mathbb C$: no proper nonzero ideal.

*Proof.* A real subalgebra containing a non-real element $z=a+ib$ ($b\neq0$) contains $1$ and $z$, hence $i$, hence all of $\mathbb C$. A subalgebra of $\mathbb R$ is $0$ or $\mathbb R$. Ideals: an ideal containing $z\neq0$ contains $z^{-1}z=1$ and hence $z'\cdot1=z'$ for all $z'$: the whole.

**Corollary (the comparison).** The subalgebra lattices are a five-element lattice (the split form) and a three-element chain (the compact form). The split form is the form with **more** subalgebras and more ideals; the compact form is the form with none.

*Proof.* The two lists.

## The Involutions

**Definition (the involution).** An **involution** of a real form is a real-linear algebra automorphism of square one.

**Theorem (the involutions).** The split form $\mathbb R\oplus\mathbb R$ has exactly one nontrivial involution, the exchange $\tau(x,y)=(y,x)$; its fixed algebra is the diagonal $\Delta=\{(a,a)\}\cong\mathbb R$, its $(-1)$-eigenspace is the anti-diagonal $\{(a,-a)\}$. The compact form $\mathbb C$ has exactly one nontrivial involution, the conjugation $\gamma(z)=\bar z$; its fixed algebra is $\mathbb R$, its anti-line is $i\mathbb R$.

*Proof.* An automorphism of $\mathbb R\oplus\mathbb R$: it permutes the two idempotents $(1,0),(0,1)$ (the only nontrivial idempotents), and then it is determined by the images of the idempotents; the identity and the exchange. An automorphism of $\mathbb C$ as a real algebra is the identity and the conjugation: it maps $i\mapsto i$ or $i\mapsto-i$. The fixed sets are immediate.

**Corollary (the two real structures as the fixed sets of the antilinear involutions).** Let $A_{\mathbb C}=\mathbb C\oplus\mathbb C$. The antilinear algebra automorphisms of $A_{\mathbb C}$ are the coefficient conjugation $c(x_+,x_-)=(\bar x_+,\bar x_-)$ and the transposed conjugation $\sigma(x_+,x_-)=(\bar x_-,\bar x_+)$; both are involutions. The fixed set of $c$ is $\mathbb R\oplus\mathbb R$, the fixed set of $\sigma$ is $\mathbb C$. These are the two real forms.

*Proof.* A $\mathbb C$-linear algebra automorphism of $\mathbb C\oplus\mathbb C$ fixes $1$ and permutes the two nontrivial idempotents $e_+,e_-$: the identity or the transposition $s(x_+,x_-)=(x_-,x_+)$. The antilinear automorphisms are $c$ and $s\circ c=\sigma$ (the coefficient conjugation $c$ is an antilinear algebra automorphism, and every antilinear automorphism is $c$ composed with a $\mathbb C$-linear one). $c^{2}=\sigma^{2}=1$. The fixed sets: $c(x)=x$ gives $x_\pm\in\mathbb R$, that is $\mathbb R\oplus\mathbb R$; $\sigma(x)=x$ gives $x_+=\bar x_-$, that is $\{(z,\bar z)\}\cong\mathbb C$ through $z\mapsto(z,\bar z)$ (a real algebra isomorphism: $(z,\bar z)(w,\bar w)=(zw,\overline{zw})$).

**Remark (the automorphism group and the scaling group).** The $\mathbb C$-linear algebra automorphism group of $A_{\mathbb C}$ is the order-two group $\{\mathrm{id},s\}$ generated by the tessarine sign; the group of **scalings** $(x_+,x_-)\mapsto(\lambda x_+,\mu x_-)$, $\lambda,\mu\in\mathbb C^{*}$, is the group of the multiplicative bijections that do not send $1$ to $1$ (the non-unital algebra automorphisms), a torus $(\mathbb C^{*})^{2}$. The two groups must not be confused: the automorphisms of the algebra fix $1$, the scalings do not.

## The Lie Algebras

**Theorem (the bracket).** On either real form the commutator $[x,y]=xy-yx$ vanishes identically: the two forms are abelian Lie algebras of dimension $2$ over $\mathbb R$. The derived algebra is $0$, the centre is the whole algebra, the Killing form is zero.

*Proof.* Both algebras are commutative, so the bracket is zero; the derived algebra is spanned by brackets, hence zero; the centre is $\{x:[x,y]=0\ \forall y\}=$ the algebra; the Killing form is $\operatorname{tr}(\operatorname{ad}x\circ\operatorname{ad}y)=\operatorname{tr}0=0$.

**Corollary (the subalgebras and the ideals in the Lie sense).** Every real subspace of either form is a Lie subalgebra and a Lie ideal. The Lie algebra is not semisimple, the radical is the algebra, the nilradical is the algebra.

*Proof.* The bracket is zero; the radical (the maximal solvable ideal) is $\mathfrak g$; the nilradical is $\mathfrak g$ since the bracket vanishes.

**Proposition (the absence of a non-abelian structure).** No associative product on the two-dimensional real form is non-commutative: every two-dimensional associative real algebra with complexification $\mathbb C\oplus\mathbb C$ is commutative. Hence the Lie theory of the two real forms is the theory of the abelian algebra and carries no more information than the dimension.

*Proof.* An associative algebra with $\mathbb C$-extension $\mathbb C\oplus\mathbb C$ is commutative after complexification (the algebra $\mathbb C\oplus\mathbb C$ is commutative), and commutativity descends: $[x,y]=0$ in $A_{\mathbb R}$ iff it vanishes after complexification. All two-dimensional real forms with this complexification are the two listed.

## The Lie Groups

**Theorem (the unit groups).** The unit group of $\mathbb R\oplus\mathbb R$ is
$$
(\mathbb R\oplus\mathbb R)^{\times}=\mathbb R^{*}\times\mathbb R^{*}\cong\{\pm1\}^{2}\times\mathbb R^{2},
$$
four open quadrants, isomorphic as a Lie group to the product of two copies of $\mathbb R^{*}$; its Lie algebra is $\mathbb R^{2}$ with the zero bracket. The unit group of $\mathbb C$ is
$$
\mathbb C^{*}\cong S^{1}\times\mathbb R,\qquad z\mapsto(z/|z|,\ \log|z|),
$$
connected, with Lie algebra $\mathbb R^{2}$.

*Proof.* The units of $\mathbb R\oplus\mathbb R$ are the pairs of nonzero numbers; the map $a\mapsto(\operatorname{sgn}a,\log|a|)$ is an isomorphism $\mathbb R^{*}\cong\{\pm1\}\times\mathbb R$ of Lie groups (with the discrete factor $\{\pm1\}$). For $\mathbb C$ the polar decomposition $z=re^{i\theta}$ gives the product and the isomorphism.

**Theorem (the norm-one subgroups).** The versor group of the split form is
$$
\{(a,a^{-1}):a\in\mathbb R^{*}\}\cong\mathbb R^{*},
$$
two components; the versor group of the compact form is $S^{1}=\{z:|z|^{2}=1\}$, compact and connected.

*Proof.* The reduced norm of the split form is the product $ab$; the condition $ab=1$ is $b=a^{-1}$; for the compact form the norm is $|z|^{2}$.

**Corollary (the compactness record).** Of the four Lie groups — $\mathbb R^{*}\times\mathbb R^{*}$, $\mathbb C^{*}$, $\mathbb R^{*}$, $S^{1}$ — only $S^{1}$ is compact. The word "compact real form" refers to the existence of the compact circle $S^{1}$ inside the unit group, not to compactness of the group itself.

*Proof.* The first three are unbounded in $\mathbb R^{2}$; $S^{1}$ is closed and bounded in $\mathbb R^{2}$.

## The Realification of the Complex Algebra and the Real Forms of the Matrix Algebra

**Theorem (the realification).** The complex algebra $A_{\mathbb C}$ viewed as a real algebra of dimension $4$ is not a real form of itself (its complexification is $\mathbb C^{4}$): it is the complexification of either real form. The real dimensions: $A_{\mathbb R}$ (the form) has dimension $2$; $A_{\mathbb C}$ as a real algebra has dimension $4$; the algebra $A_{\mathbb C}$ as a complex algebra has dimension $2$.

*Proof.* $\dim_{\mathbb R}A_{\mathbb C}=4$, $\dim_{\mathbb C}A_{\mathbb C}=2$, $\dim_{\mathbb R}A_{\mathbb R}=2$; $\mathbb C\otimes_{\mathbb R}A_{\mathbb C}=\mathbb C^{4}$ since $A_{\mathbb C}=\mathbb C^{2}$ and $\mathbb C\otimes\mathbb C=\mathbb C^{2}$.

**Remark (the second level).** The complex operator algebra of the reduced algebra is $M_2(\mathbb C)$; its two real forms are $M_2(\mathbb R)$ and the quaternion algebra $\mathbb H$, and these are real forms of the second level, not of the reduced algebra. The real forms of the reduced algebra are the two of this article; the real forms of the operator algebra are the two of *The Endomorphisms of the Reduced Biquaternion Algebra* and of *Classification of the Complex Structures of the Reduced Biquaternion Algebra, including Lie Algebras and Lie Groups*.

*Proof.* $M_2(\mathbb C)$ as a real algebra has the two real forms $M_2(\mathbb R)$ (split) and $\mathbb H$ (compact, since $M_2(\mathbb C)\cong\mathbb H\otimes_{\mathbb R}\mathbb C$); the reduced algebra has the two forms of the theorem of classification.

## Summary

| object | split $\mathbb R\oplus\mathbb R$ | compact $\mathbb C$ |
|---|---|---|
| idempotents | 4: $0$, $(1,0)$, $(0,1)$, $(1,1)$ | 2: $0$, $1$ |
| subalgebras | $0$, $\mathbb R(1,0)$, $\mathbb R(0,1)$, $\mathbb R(1,1)$, $\mathbb R\oplus\mathbb R$ | $0$, $\mathbb R$, $\mathbb C$ |
| ideals | $0$, the two lines, the whole | $0$, $\mathbb C$ |
| Lie algebra | abelian, dim $2$, bracket $0$ | abelian, dim $2$, bracket $0$ |
| Killing form | $0$ | $0$ |
| unit group | $\mathbb R^{*}\times\mathbb R^{*}\cong\{\pm1\}^{2}\times\mathbb R^{2}$, 4 components | $\mathbb C^{*}\cong S^{1}\times\mathbb R$, connected |
| norm-one group | $\mathbb R^{*}$ ($a\mapsto(a,a^{-1})$) | $S^{1}$ |
| involution | exchange $(x,y)\mapsto(y,x)$, fixed $\Delta$ | conjugation, fixed $\mathbb R$ |
| antilinear involution on $A_{\mathbb C}$ | $(x_+,x_-)\mapsto(\bar x_+,\bar x_-)$ | $(x_+,x_-)\mapsto(\bar x_-,\bar x_+)$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $A_{\mathbb C}=\mathbb C\oplus\mathbb C$ | the complex reduced algebra | *Reduced Biquaternion Space* |
| $e_\pm=\Pi_{\mathrm{id},\pm}$ | the two idempotents | *Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions* |
| $A_{\mathrm{split}}$, $A_{\mathrm{comp}}$ | the two real forms | this article |
| $\tau$, $\gamma$ | the involutions of the two real forms | this article |

## Further Reading

- Max-Albert Knus, Alexander Merkurjev, Markus Rost and Jean-Pierre Tignol, *The Book of Involutions* (American Mathematical Society, 1998), for real forms, involutions and the classification of algebras with involution.
- Nathan Jacobson, *Lie Algebras* (Dover, 1979), for the abelian Lie algebra, the derived algebra, the radical and the nilradical.
- [Reduced Biquaternions as a Vector Space over R and C](reduced-biquaternions-as-a-vector-space-over-r-and-c.html), for the real and complex vector space structures.
- [The Group of Invertibles of the Algebra of the Reduced Biquaternions](the-group-of-invertibles-of-the-algebra-of-the-reduced-biquaternions.html), for the unit group of the complex algebra.
- [Reduced Biquaternion Lie Group and Exponential Structure](reduced-biquaternion-lie-group-and-exponential-structure.html), for the Lie group of the complex algebra.
- [Classification of the Complex Structures of the Reduced Biquaternion Algebra, including Lie Algebras and Lie Groups](classification-of-the-complex-structures-of-the-reduced-biquaternion-algebra-including-lie-algebras-and-lie-groups.html), for the complex side of the classification.
- [The Endomorphisms of the Reduced Biquaternion Algebra](the-endomorphisms-of-the-reduced-biquaternion-algebra.html), for the second level $M_2(\mathbb C)$ and its real forms.
