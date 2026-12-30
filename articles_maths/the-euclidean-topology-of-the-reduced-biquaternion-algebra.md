# __The Euclidean Topology of the Reduced Biquaternion Algebra__

## Introduction

The Euclidean topology of the reduced biquaternion algebra is the topology of the norm $\lVert \breve Q\rVert=\sqrt{\langle \breve Q\rangle_{\mathrm{ts}*}}$, and this article develops it: the isometry onto $\mathbb{R}^{4}$, the algebra read as a normed algebra, the contractibility and the Euclidean unit sphere; the group of invertibles and the zero-divisor set are named here and treated in their own articles. The algebra is **commutative**, and the two facts that shape the topology are that the multiplication **has zero divisors** — so the norm is not submultiplicative with constant one, and the group of invertibles is the complement of the zero-divisor set — and that the algebra is **not a division algebra**. The Euclidean topology is the subject; the algebraic norm $\langle\cdot\rangle_{\mathrm{ts}*}$ is only the tool, and the four algebraic norms are distinguished from it throughout.

## The Euclidean Norm and the Isometry onto $\mathbb{R}^{4}$

**The norm is the Euclidean norm of the coordinate quadruple, and the coordinate map is an isometry onto $\mathbb{R}^{4}$.**

**Theorem (the isometry).** The map
$$
\breve Q = Q_t + Q_r\vec u_{\mathrm r} \mapsto (q_t, q'_t, q_r, q'_r)
$$
is an isometry of $\mathbb{B}_{\mathrm{red}}$ with the norm $\lVert\cdot\rVert$ onto $\mathbb{R}^{4}$ with its standard Euclidean norm, and it is an isomorphism of real vector spaces.

*Proof.* $\lVert \breve Q\rVert^{2} = q_t^{2} + {q'_t}^{2} + q'_r{}^{2} + {-q_r}^{2}$ is the sum of the squares of the four coordinates, which is the square of the standard Euclidean norm of the quadruple; the map is a bijective real-linear map by *The Four-Vector Element Representation of the Reduced Biquaternions*, and it preserves the norm by the display.

**Corollary (the geometry is the standard one).** Every topological property of the space is the corresponding property of $\mathbb{R}^{4}$: the space is complete, separable, locally compact, second-countable, finite-dimensional and non-compact, and its one-point compactification is $S^{4}$.

*Proof.* The isometry is a homeomorphism and all the listed properties are invariant under homeomorphism and hold for $\mathbb{R}^{4}$.

## The Algebra as a Normed Algebra

**The norm is not submultiplicative with constant one, and the sharp constant is $\sqrt2$.**

**Theorem (the multiplication inequality).** For all $\breve Q_{1},\breve Q_{2}$,
$$
\boxed{\;
\lVert \breve Q_{1}\breve Q_{2}\rVert\le\sqrt2\,\lVert \breve Q_{1}\rVert\lVert \breve Q_{2}\rVert
\;},
$$
and the constant $\sqrt2$ is sharp; more precisely
$$
\frac{\lVert \breve Q_{1}\breve Q_{2}\rVert^{2}}{\lVert \breve Q_{1}\rVert^{2}\lVert \breve Q_{2}\rVert^{2}}
=1+\frac{\bigl(\lvert Q_{1+}\rvert^{2}-\lvert Q_{1-}\rvert^{2}\bigr)\bigl(\lvert Q_{2+}\rvert^{2}-\lvert Q_{2-}\rvert^{2}\bigr)}{\bigl(\lvert Q_{1+}\rvert^{2}+\lvert Q_{1-}\rvert^{2}\bigr)\bigl(\lvert Q_{2+}\rvert^{2}+\lvert Q_{2-}\rvert^{2}\bigr)},
$$
a ratio in $[0,2]$.

*Proof.* In the idempotent coordinates $\lVert \breve Q_{1}\rVert^{2}=\tfrac12(\lvert Q_{1+}\rvert^{2}+\lvert Q_{1-}\rvert^{2})$ and $\lVert \breve Q_{1}\breve Q_{2}\rVert^{2}=\tfrac12(\lvert Q_{1+}Q_{2+}\rvert^{2}+\lvert Q_{1-}Q_{2-}\rvert^{2})$. Writing $a=\lvert Q_{1+}\rvert^{2}$, $b=\lvert Q_{1-}\rvert^{2}$, $c=\lvert Q_{2+}\rvert^{2}$, $d=\lvert Q_{2-}\rvert^{2}$, the ratio is
$$
\frac{2(ac+bd)}{(a+b)(c+d)}=\frac{ac+bd+ac+bd}{(a+b)(c+d)}=1+\frac{ac+bd-ad-bc}{(a+b)(c+d)}=1+\frac{(a-b)(c-d)}{(a+b)(c+d)},
$$
which lies in $[0,2]$ because $\lvert(a-b)/(a+b)\rvert\le1$ and $\lvert(c-d)/(c+d)\rvert\le1$ for non-negative $a,b,c,d$. The two extremes are attained, $2$ when $a\gg b$ and $c\gg d$, $0$ when the product $\breve Q_{1}\breve Q_{2}$ vanishes, that is at the zero divisors.

**Corollary (the failure of submultiplicativity and the absence of a lower bound).** The algebra is a normed algebra only up to the constant $\sqrt2$; it is not a Banach algebra in the strict sense. There is no positive constant $c$ with $\lVert \breve Q_{1}\breve Q_{2}\rVert\ge c\lVert \breve Q_{1}\rVert\lVert \breve Q_{2}\rVert$: taking $\breve Q_{1}$ on the first idempotent line and $\breve Q_{2}$ on the second gives $\breve Q_{1}\breve Q_{2}=0$ with $\lVert \breve Q_{1}\rVert\lVert \breve Q_{2}\rVert>0$. The failure is exactly the presence of the zero divisors.

*Proof.* The ratio reaches $2$, so the constant $\sqrt2$ cannot be lowered; the ratio reaches $0$ on the pairs $Q_{1+}Q_{2-}=0$ and $Q_{2+}Q_{1-}=0$, which are the products of the two idempotent lines, the zero divisors of *Zero Divisors of the Algebra of the Reduced Biquaternions*.

**Corollary (the submultiplicativity up to powers).** For every positive integer $n$,
$$
\lVert \breve Q^{n}\rVert\le(\sqrt2)^{\,n-1}\lVert \breve Q\rVert^{n}.
$$

*Proof.* Iterate the inequality $\lVert \breve Q^{k+1}\rVert\le\sqrt2\lVert \breve Q^{k}\rVert\lVert \breve Q\rVert$ and use $\lVert \breve Q\rVert^{n}$.

## The Contractibility of the Algebra

**The algebra is contractible, being a real vector space.**

**Theorem.** The homotopy $\langle \breve Q,s\rangle_{*}=(1-s)\breve Q$ for $s\in[0,1]$ contracts $\mathbb{B}_{\mathrm{red}}$ to the origin, and it is continuous in $(\breve Q,s)$; hence the space is contractible, and its homotopy groups vanish.

*Proof.* The map is the multiplication by a real scalar and is jointly continuous in the element and the parameter; at $s=0$ it is the identity and at $s=1$ it is the constant map to $0$.

**Corollary (the unit sphere is the only spherical object, and it is not a group).** The only interesting topological object in the space is the Euclidean sphere of §*The Euclidean Unit Sphere*; the algebra itself has no non-trivial homotopy, and no sphere of the algebra is a group under the multiplication unless the multiplication is restricted to the invertibles. The one-point compactification of the algebra is $S^{4}$, but the algebra is not the sphere; the sphere is a level set, not the whole space.

*Proof.* The contraction collapses every loop and every sphere in the algebra; the sphere $S^{3}$ is a compact level set, and its group structure is examined in the next section and fails.

## The Group of Invertibles

The group of invertibles ${\mathbb{B}_{\mathrm{red}}}^{\times}=\{\breve Q:Q_+\neq0,\ Q_-\neq0\}$ is the complement of the zero-divisor set, an open dense subset of the algebra, and a topological group under the multiplication and the inversion. It is homeomorphic to $\mathbb{C}^{\times}\times\mathbb{C}^{\times}$ through the two idempotent coordinates, hence connected and non-compact; its topology, its fundamental group $\mathbb{Z}^{2}$ and its exponential are *The Reduced Biquaternion Group of Invertibles as a Topological Group*, and the two zero-divisor circles of the sphere below are the frontier of the group inside the sphere.

**Proposition (the coordinate homeomorphism).** The map $\breve Q\mapsto(Q_+,Q_-)$ is a homeomorphism of $\mathbb{B}_{\mathrm{red}}$ onto $\mathbb{C}^{2}$ and carries ${\mathbb{B}_{\mathrm{red}}}^{\times}$ onto $\mathbb{C}^{\times}\times\mathbb{C}^{\times}$; its restriction to the group is an isomorphism of topological groups.

*Proof.* The map is real-linear and bijective and its inverse $(z_+,z_-)\mapsto z_+\Pi_{\mathrm{id},++}+z_-\Pi_{\mathrm{id},--}$ is real-linear, so it is a homeomorphism; the invertibility criterion identifies the pairs with both coordinates nonzero, and the coordinates multiply componentwise.

## The Euclidean Unit Sphere

**The Euclidean sphere is not a group and is not closed under the multiplication; it contains the two circles of zero divisors.**

**Definition.** The **Euclidean unit sphere** is the level set
$$
S^{3}=\{\breve Q:\lVert \breve Q\rVert=1\}=\{\breve Q:\langle \breve Q\rangle_{\mathrm{ts}*}=1\},
$$
a compact three-dimensional manifold without boundary.

**Theorem (the sphere is not closed under the multiplication).** The product of two elements of $S^{3}$ need not be in $S^{3}$; equivalently the norm is not multiplicative, and $S^{3}$ is not a subgroup of the group of invertibles.

*Proof.* $\langle \breve Q_{1}\breve Q_{2}\rangle_{\mathrm{ts}*}=\langle \breve Q_{1}\rangle_{\mathrm{ts}*}\langle \breve Q_{2}\rangle_{\mathrm{ts}*}$ fails: for $\breve Q_{1}=\breve Q_{2}=\tfrac{1}{\sqrt2}(1+i\vec u_{\mathrm r})$ one has $\langle \breve Q\rangle_{\mathrm{ts}*}=\tfrac12(2)=1$ and $\breve Q^{2}=\tfrac12(1+i\vec u_{\mathrm r})^{2}=\tfrac12(2+2i\vec u_{\mathrm r})=1+i\vec u_{\mathrm r}$ with $\langle \breve Q^{2}\rangle_{\mathrm{ts}*}=1+1=2\neq1$. So the product of two norm-one elements has norm $\sqrt2$ and is not unit.

**Theorem (the zero divisors on the sphere).** The sphere meets the zero-divisor set in the two circles
$$
\{Q_+=0,\ \lvert Q_-\rvert=\sqrt2\}\qquad\text{and}\qquad\{Q_-=0,\ \lvert Q_+\rvert=\sqrt2\},
$$
which are disjoint; the complement of the two circles in $S^{3}$ is the set of **norm-one units**, homeomorphic to $S^{1}\times S^{1}\times(-1,1)$.

*Proof.* On $\langle\cdot\rangle_{\mathrm{ts}*}=1$, the condition $Q_+=0$ gives $\tfrac12\lvert Q_-\rvert^{2}=1$, that is $\lvert Q_-\rvert=\sqrt2$, a circle because $Q_-\in\mathbb{C}$; symmetrically for $Q_-=0$; the two circles are disjoint because $Q_+=Q_-=0$ gives $\breve Q=0\notin S^{3}$. Removing the two circles and reading $(\rho_{1},\rho_{2})$ with $\rho_{1}^{2}+\rho_{2}^{2}=2$ gives the display.

**Corollary (the contrast with the quaternions).** For the quaternions the unit sphere is the group $Sp(1)$; here the unit sphere is not a group, its norm-one units are the sphere minus two circles, and the group structure lives on the group of invertibles of the previous section. The difference is the zero divisors, absent in the quaternions and present here.

*Proof.* The quaternion norm is multiplicative, so its sphere is closed under the multiplication and is a group; here the norm is not multiplicative, by the first theorem of this section, and the zero divisors, absent in the quaternions, cut two circles out of the sphere.

## The Zero-Divisor Set

The zero-divisor set $\mathcal Z=\{Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}:Q_+Q_-=0\}=\{Q_+=0\}\cup\{Q_-=0\}$ is the union of two real planes meeting at the origin, a real cone of real dimension two, closed, connected and of empty interior; it is the boundary of the group of invertibles, and it is not a manifold at the origin. Its shape, its link (the two circles of the sphere above, linked with linking number one), the distance from an element to it and the reading of the two planes as the maximal ideals are *The Topology of the Zero-Divisor Cone of the Reduced Biquaternions*.

## The Euclidean Space and the Duality

**The form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ identifies the space with its dual, and the isometry makes the dual a copy of the space.**

**Theorem (the Riesz identification).** The map
$$
\breve Q\mapsto \langle \breve Q,\cdot\rangle_{\mathrm{ts}*},\qquad \breve Q_{2}\mapsto \langle \breve Q,\breve Q_{2}\rangle_{\mathrm{ts}*},
$$
is a conjugate-linear isomorphism of $\mathbb{B}_{\mathrm{red}}$ onto its dual; through it each element is a linear functional and each functional is an element.

*Proof.* $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ is positive definite and sesquilinear, hence non-degenerate; the map sends $\breve Q$ to the functional $\breve Q_{2}\mapsto \langle \breve Q,\breve Q_{2}\rangle_{\mathrm{ts}*}$, and non-degeneracy makes it injective, while equal finite dimensions make it bijective.

**Corollary (the Euclidean structure and the four products).** The four products are read on the dual through the four forms; the form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ gives the Euclidean identification and the form $\langle\cdot,\cdot\rangle_{*}$ the indefinite one, and the positive definite case is the one that gives a Hilbert-space structure on the four-dimensional real space, the complex-valued algebraic norms $\langle\cdot\rangle$ and $\langle\cdot\rangle_{\mathrm{ts}}$ giving no real inner product.

*Proof.* Each form is the scalar part of its product; only $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ is an inner product, and an inner product on a finite-dimensional real space is a complete inner product, hence a Hilbert structure; $\langle\cdot,\cdot\rangle_{*}$ is indefinite, and the complex-valued $\langle\cdot\rangle$ and $\langle\cdot\rangle_{\mathrm{ts}}$ give no real inner product.

## Summary

The Euclidean topology of the reduced biquaternion algebra is the topology of the norm $\lVert \breve Q\rVert=\sqrt{\langle \breve Q\rangle_{\mathrm{ts}*}}$, and the coordinate map is an isometry onto $\mathbb{R}^{4}$, which makes the space complete, locally compact and non-compact, contractible, with one-point compactification $S^{4}$. The multiplication satisfies $\lVert \breve Q_{1}\breve Q_{2}\rVert\le\sqrt2\lVert \breve Q_{1}\rVert\lVert \breve Q_{2}\rVert$ with the sharp constant $\sqrt2$, and the algebra is a normed algebra only up to that constant; there is no positive lower bound, the failure being exactly the zero divisors. The Euclidean unit sphere $S^{3}$ is not a group: the product of two norm-one elements can leave it, the norm not being multiplicative, and the sphere meets the zero-divisor set in two disjoint circles, whose complement is the set of norm-one units. The zero-divisor set is the union of two real planes meeting at the origin, the link of its punctured part on the sphere being the two circles, and it is the boundary of the group of invertibles; its topology is *The Topology of the Zero-Divisor Cone of the Reduced Biquaternions*, and the topology of the group is *The Reduced Biquaternion Group of Invertibles as a Topological Group*. The form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ identifies the space with its dual, and the algebra is **not a division algebra**.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\lVert \breve Q\rVert=\sqrt{\langle \breve Q\rangle_{\mathrm{ts}*}}$ | the Euclidean norm |
| $\mathcal Z=\mathcal I_-\cup\mathcal I_+$ | the zero-divisor set, the union of the two planes $Q_+=0$ and $Q_-=0$ |
| $S^{3}=\{\langle \breve Q\rangle_{\mathrm{ts}*}=1\}$ | the Euclidean unit sphere |
| $\{Q_+=0,\lvert Q_-\rvert=\sqrt2\}\cup\{Q_-=0,\lvert Q_+\rvert=\sqrt2\}$ | the two circles of zero divisors on the sphere |
| ${\mathbb{B}_{\mathrm{red}}}^{\times}\cong\mathbb{C}^{\times}\times\mathbb{C}^{\times}$ | the group of invertibles, a topological group |

## Further Reading

- [Topology in the Space of Reduced Biquaternions](topology-in-the-space-of-reduced-biquaternions.html), for the norm, the topology and the continuity of the products.
- [Topology and Metric for Each of the Operations](topology-and-metric-for-each-of-the-operations.html), for the metric of each product.
- [Zero Divisors of the Algebra of the Reduced Biquaternions](zero-divisors-of-the-algebra-of-the-reduced-biquaternions.html), for the two lines.
- [The Group of Invertibles of the Algebra of the Reduced Biquaternions](the-group-of-invertibles-of-the-algebra-of-the-reduced-biquaternions.html), for the algebraic side of the group of invertibles.
- [The Reduced Biquaternion Group of Invertibles as a Topological Group](the-reduced-biquaternion-group-of-invertibles-as-a-topological-group.html), for the topology of the group, its fundamental group and the exponential.
- [The Topology of the Zero-Divisor Cone of the Reduced Biquaternions](the-topology-of-the-zero-divisor-cone-of-the-reduced-biquaternions.html), for the link, the singular origin and the distance to the set.
- [The Euclidean Topology of the Biquaternion Algebra](the-euclidean-topology-of-the-biquaternion-algebra.html), for the non-commutative companion and its zero-divisor cone.
