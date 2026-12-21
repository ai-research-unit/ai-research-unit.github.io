
# __Split-Quaternion Algebra__

## Introduction

This article introduces the split-quaternion algebra as an algebraic structure. It defines the algebra, describes the conjugations and their fixed-point subspaces, the idempotents and the distinguished subspaces, and the Lie algebra structure. It closes with a comparison with the quaternions $\mathbb{H}$ and with the split-biquaternions $\mathbb{B}_{\mathrm{spl}}$.

The treatment is mathematically honest: every claim is either proved or stated as a definition. No physics is invoked. The inner product of the algebra is formed and evaluated here as an algebraic pairing — its scalar, its vanishing and its non-degeneracy; nothing is measured with it, and the theory of norms, forms and inertias belongs to the Topology group (*Split-Quaternion Norm and Invertibility*). The quaternion algebra is assumed from *Quaternion Algebra*; the split-complex algebra and its idempotents from *Split-Complex Algebra*; the Clifford algebra $\mathrm{Cl}_{n,m}$ and its low-dimensional classification from *Clifford Algebras in Finite Dimensions* and *The Number Systems as Clifford Algebras*. The rotations, the Lorentz group and the hyperbolic geometry that the algebra carries are not treated here; they belong to *Split-Quaternion Rotations and the Lorentz Group*, *Split-Quaternion Geometry* and *Split-Quaternions and Hyperbolic Geometry*.

## The Split-Quaternion Algebra

### Definition

The **split-quaternion algebra** $\mathbb{H}_{\mathrm{spl}}$ is the four-dimensional real algebra with basis

$$
1, \qquad \vec e_x, \qquad \vec e_y, \qquad \vec e_z,
$$

and multiplication rules

$$
\vec e_x^2 = -e_t, \qquad \vec e_y^2 = +e_t, \qquad \vec e_z = \vec e_x \vec e_y, \qquad \vec e_x \vec e_y = -\vec e_y \vec e_x.
$$

A general split-quaternion is written in developed form as

$$
\tilde q = q_t e_t + q_x \vec e_x + q_y \vec e_y + q_z \vec e_z, \qquad q_\mu \in \mathbb{R},
$$

or, more compactly, as

$$
\tilde q = \sum_{\mu\in\{t,x,y,z\}} q_\mu e_\mu, \qquad e_t = 1.
$$

The real number $q_t$ is the **scalar part**, and the triple $(q_x, q_y, q_z)$ is the **vector part**. We also write

$$
\tilde q = q_t + \vec v, \qquad \vec v = q_x \vec e_x + q_y \vec e_y + q_z \vec e_z,
$$

and we write $\operatorname{Sc}(\tilde q) = q_t$ and $\operatorname{Vec}(\tilde q) = \vec v$ for the two components.

The four elements $1, \vec e_x, \vec e_y, \vec e_z$ are linearly independent over $\mathbb{R}$ by definition, so $\dim_{\mathbb{R}} \mathbb{H}_{\mathrm{spl}} = 4$. The unit is $1$, and every element is a real linear combination of the basis elements.

### The Multiplication Table

The rules of the definition determine the whole multiplication table. From $\vec e_z = \vec e_x \vec e_y$ and $\vec e_x \vec e_y = -\vec e_y \vec e_x$ one computes

$$
\vec e_z^2 = \vec e_x \vec e_y \vec e_x \vec e_y = -\vec e_x^2 \vec e_y^2 = -(-e_t)(+e_t) = +e_t,
$$

$$
\vec e_y \vec e_z = \vec e_y \vec e_x \vec e_y = -\vec e_x \vec e_y^2 = -\vec e_x, \qquad \vec e_z \vec e_y = \vec e_x \vec e_y \vec e_y = +\vec e_x,
$$

$$
\vec e_z \vec e_x = \vec e_x \vec e_y \vec e_x = -\vec e_x^2 \vec e_y = +\vec e_y, \qquad \vec e_x \vec e_z = \vec e_x \vec e_x \vec e_y = -\vec e_y.
$$

The products are collected in the following table, whose entry in row $\mu$ and column $\nu$ is $e_\mu e_\nu$.

| | $1$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $1$ | $1$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
| $\vec e_x$ | $\vec e_x$ | $-e_t$ | $\vec e_z$ | $-\vec e_y$ |
| $\vec e_y$ | $\vec e_y$ | $-\vec e_z$ | $+e_t$ | $-\vec e_x$ |
| $\vec e_z$ | $\vec e_z$ | $\vec e_y$ | $\vec e_x$ | $+e_t$ |

The table is read off from the definition; the entry $\vec e_x \vec e_z = -\vec e_y$, for instance, is the identity $\vec e_x \vec e_z = \vec e_x \vec e_x \vec e_y = -\vec e_y$.

### Basic Properties

**Associative.** Split-quaternion multiplication is associative. It suffices to check the associativity of the generating products, since the product is defined by bilinear extension of the table; the four elements $1, \vec e_x, \vec e_y, \vec e_z$ satisfy the relations of the Clifford algebra $\mathrm{Cl}_{1,1}$, and every Clifford algebra is associative.

**Non-commutative.** Split-quaternion multiplication is not commutative: $\vec e_x \vec e_y = \vec e_z$ while $\vec e_y \vec e_x = -\vec e_z$. The centre is computed in *The Centre and Simplicity* below, and it is one-dimensional.

**Not a division algebra.** The element $1 + \vec e_y$ is nonzero and

$$
\boxed{\;(1 + \vec e_y)(1 - \vec e_y) = 1 - \vec e_y^2 = 0\;},
$$

so $1 + \vec e_y$ and $1 - \vec e_y$ are nonzero zero divisors. The algebra therefore has zero divisors and is not a division algebra. Frobenius' theorem, recalled in *Normed Division Algebras and the Hurwitz Theorem*, states that the only finite-dimensional associative real division algebras are $\mathbb{R}$, $\mathbb{C}$ and $\mathbb{H}$; the split-quaternion algebra is a fourth four-dimensional associative real algebra, and the failure of the division property is exactly the appearance of the zero divisors above. The zero divisor set is the subject of *Split-Quaternion Zero Divisors*.

**The matrix model.** The algebra is isomorphic to the algebra of $2\times2$ real matrices: the low-dimensional Clifford classification gives

$$
\boxed{\;\mathbb{H}_{\mathrm{spl}} \cong \mathrm{Cl}_{1,1} \cong M_2(\mathbb{R})\;}
$$

(*The Number Systems as Clifford Algebras*), and this abstract identification is used throughout the category, in the ideal theory of *Split-Quaternion Ideals and Peirce Decomposition*, in the idempotent theory of *Split-Quaternion Idempotents and Projections*, and in the spectral and exponential theory of the later articles.

## Conjugations and Fixed-Point Subspaces

### The Conjugation

**Definition.** The **split-quaternion conjugation** is the map

$$
\tilde{q}^{\natural} = q_t - q_x \vec e_x - q_y \vec e_y - q_z \vec e_z .
$$

It negates the three vector basis elements and fixes the scalars.

**Proposition.** The conjugation is an involutive algebra anti-automorphism: it is $\mathbb{R}$-linear, it satisfies $(\tilde q_1 \tilde q_2)^{\natural} = \tilde q_2^{\natural}\, \tilde q_1^{\natural}$ and $(\tilde{q}^{\natural})^{\natural} = \tilde q$, and its fixed-point set is the scalar line $\mathbb{R}$.

**Proof.** Linearity and the second identity are immediate from the definition. For the anti-automorphism property it suffices to check the generators: $(\vec e_x \vec e_y)^{\natural} = \vec e_z^{\natural} = -\vec e_z$, while $\vec e_y^{\natural} \vec e_x^{\natural} = (-\vec e_y)(-\vec e_x) = \vec e_y \vec e_x = -\vec e_z$, and the other products are similar. The fixed points satisfy $q_x \vec e_x + q_y \vec e_y + q_z \vec e_z = -(q_x \vec e_x + q_y \vec e_y + q_z \vec e_z)$, hence $q_x = q_y = q_z = 0$.

### The Two Eigenspaces

Since ${}^{\natural}$ is an involutive linear map, the algebra decomposes into its $+1$ and $-1$ eigenspaces:

$$
\mathbb{H}_{\mathrm{spl}} = S \oplus V, \qquad
S = \{\tilde q : \tilde{q}^{\natural} = \tilde q\} = \mathbb{R} \cdot 1, \qquad
V = \{\tilde q : \tilde{q}^{\natural} = -\tilde q\} = \operatorname{span}\{\vec e_x, \vec e_y, \vec e_z\}.
$$

The **scalar subspace** $S$ is one-dimensional and is a subalgebra isomorphic to $\mathbb{R}$; it is the centre, as *The Centre and Simplicity* below shows. The **vector subspace** $V$ is three-dimensional, it is not a subalgebra, and it is the natural home of the geometry of the system. Every element decomposes uniquely as

$$
\tilde q = \tfrac{1}{2}(\tilde q + \tilde{q}^{\natural}) + \tfrac{1}{2}(\tilde q - \tilde{q}^{\natural}),
$$

the first summand lying in $S$ and the second in $V$.

### The Other Two Involutions

Two further involutions act on the algebra, and they are recorded here because the subspaces of *Split-Quaternion Subspaces and the Involutions* are cut out by them. The **principal involution** $\alpha$ is the algebra automorphism defined on the generators by

$$
\alpha(\vec e_x) = -\vec e_x, \qquad \alpha(\vec e_y) = -\vec e_y, \qquad \alpha(\vec e_z) = \vec e_z,
$$

and the **reversal** $\rho$ is the algebra anti-automorphism defined by

$$
\rho(\vec e_x) = \vec e_x, \qquad \rho(\vec e_y) = \vec e_y, \qquad \rho(\vec e_z) = -\vec e_z .
$$

Both are involutions, they commute, and their composite is the conjugation: $\tilde{q}^{\natural} = \alpha(\rho(\tilde q)) = \rho(\alpha(\tilde q))$. Because they commute, each preserves the eigenspaces of the other, and the algebra decomposes into their common eigenspaces. The two involutions do not separate $\vec e_x$ from $\vec e_y$, however: $\alpha$ acts as $-1$ on the whole plane $\operatorname{span}\{\vec e_x,\vec e_y\}$, and $\rho$ acts as $+1$ on that plane, so the common eigenspaces are

$$
\mathbb{H}_{\mathrm{spl}} = \mathbb{R} \cdot 1 \oplus \operatorname{span}\{\vec e_x,\vec e_y\} \oplus \mathbb{R} \vec e_z,
$$

of dimensions $1, 2, 1$, the sign pair $(\alpha,\rho)$ being $(+,+)$ on $\mathbb{R}\cdot 1$, $(-,+)$ on $\operatorname{span}\{\vec e_x,\vec e_y\}$ and $(+,-)$ on $\mathbb{R}\vec e_z$. This is the finest decomposition produced by the three involutions: on $\operatorname{span}\{\vec e_x,\vec e_y\}$ all three act as $-1$, so no eigenspace of any of them splits that plane. The eigenspaces of the involutions taken one at a time are the ones used in *Split-Quaternion Analysis*: the principal involution has $+1$ on $\operatorname{span}\{1,\vec e_z\}$ and $-1$ on $\operatorname{span}\{\vec e_x,\vec e_y\}$; the reversal has $+1$ on $\operatorname{span}\{1,\vec e_x,\vec e_y\}$ and $-1$ on $\mathbb{R}\vec e_z$; and the conjugation has $+1$ on $\mathbb{R}\cdot 1$ and $-1$ on $V$.

## The Inner Product

The **inner product** of two split-quaternions is the real scalar

$$
\langle\tilde q_1,\tilde q_2\rangle = \operatorname{Sc}(\tilde q_1\, \tilde q_2^{\natural}) = q_{1t} q_{2t} + q_{1x} q_{2x} - q_{1y} q_{2y} - q_{1z} q_{2z},
$$

for $\tilde q_1 = q_{1t} e_t + q_{1x} \vec e_x + q_{1y} \vec e_y + q_{1z} \vec e_z$ and $\tilde q_2 = q_{2t} e_t + q_{2x} \vec e_x + q_{2y} \vec e_y + q_{2z} \vec e_z$. It is symmetric and bilinear, and it is **non-degenerate**: if $\langle\tilde q_1,\tilde q_2\rangle = 0$ for every $\tilde q_2$, then $\tilde q_1 = 0$, since testing against the units gives $q_\mu = 0$.

Forming the inner product, evaluating it to a scalar and asking when it vanishes is all that is done with it here. Its diagonal value is the product

$$
\langle\tilde q,\tilde q\rangle = \tilde q \tilde{q}^{\natural} = q_t^2 + q_x^2 - q_y^2 - q_z^2,
$$

which lies in the centre $S$ and is multiplicative, $(\tilde q_1 \tilde q_2)((\tilde q_1 \tilde q_2))^{\natural} = (\tilde q_1\tilde q_1^{\natural})(\tilde q_2 \tilde q_2^{\natural})$, because $\tilde q_1\tilde q_1^{\natural}$ is central. The equation $\tilde q\tilde{q}^{\natural} = 0$, equivalently $\langle\tilde q,\tilde q\rangle = 0$, is the algebraic condition that decides the zero divisors, and the elements on which it holds are studied in *Split-Quaternion Zero Divisors*. No length, no sign and no orthogonal or orthonormal decomposition is read from the inner product in this article; the metrical reading — the inertia of the pairings, their isotropy, the resulting classification of the elements and the group of invertibles — is in *Split-Quaternion Norm and Invertibility*.

## The Idempotents and the Split-Complex Subspaces

### The Idempotents

**Definition.** The two elements

$$
\tilde\pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + \vec e_y), \qquad \tilde\pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - \vec e_y)
$$

are the **split-quaternion idempotents**.

**Theorem.** The elements $\tilde\pi_{\mathrm{id},++}$ and $\tilde\pi_{\mathrm{id},--}$ satisfy

$$
\boxed{\;\tilde\pi_{\mathrm{id},++}^2 = \tilde\pi_{\mathrm{id},++}, \qquad \tilde\pi_{\mathrm{id},--}^2 = \tilde\pi_{\mathrm{id},--}, \qquad \tilde\pi_{\mathrm{id},++} \tilde\pi_{\mathrm{id},--} = \tilde\pi_{\mathrm{id},--} \tilde\pi_{\mathrm{id},++} = 0, \qquad \tilde\pi_{\mathrm{id},++} + \tilde\pi_{\mathrm{id},--} = 1\;},
$$

and they are not central. Moreover

$$
\mathbb{H}_{\mathrm{spl}} = \mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++} \oplus \mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},--}
$$

is a direct sum of two minimal left ideals of real dimension $2$, and the corresponding statement holds on the right, $\mathbb{H}_{\mathrm{spl}} = \tilde\pi_{\mathrm{id},++} \mathbb{H}_{\mathrm{spl}} \oplus \tilde\pi_{\mathrm{id},--} \mathbb{H}_{\mathrm{spl}}$. The decomposition is a decomposition of left modules and not of algebras: the subalgebra generated by $\tilde\pi_{\mathrm{id},++}$ and $\tilde\pi_{\mathrm{id},--}$ is two-dimensional and is not the whole algebra.

**Proof.** The four identities are the computation

$$
\tilde\pi_{\mathrm{id},++}^2 = \tfrac{1}{4}(1 + 2\vec e_y + \vec e_y^2) = \tfrac{1}{4}(2 + 2\vec e_y) = \tilde\pi_{\mathrm{id},++},
$$

and its analogue for $\tilde\pi_{\mathrm{id},--}$, together with $\tilde\pi_{\mathrm{id},++}\tilde\pi_{\mathrm{id},--} = \tfrac14(1 - \vec e_y^2) = 0$ and $\tilde\pi_{\mathrm{id},++} + \tilde\pi_{\mathrm{id},--} = 1$. For non-centrality, $\vec e_x \tilde\pi_{\mathrm{id},++} = \tfrac12(\vec e_x + \vec e_z)$ while $\tilde\pi_{\mathrm{id},++} \vec e_x = \tfrac12(\vec e_x - \vec e_z)$, so $\vec e_x \tilde\pi_{\mathrm{id},++} \neq \tilde\pi_{\mathrm{id},++} \vec e_x$. An element $\tilde q \tilde\pi_{\mathrm{id},++}$ of the first summand is fixed by right multiplication by $\tilde\pi_{\mathrm{id},++}$, since $\tilde q \tilde\pi_{\mathrm{id},++} \tilde\pi_{\mathrm{id},++} = \tilde q \tilde\pi_{\mathrm{id},++}$, and the map $\tilde q \mapsto \tilde q \tilde\pi_{\mathrm{id},++}$ has image of dimension $2$ because its kernel is $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},--}$. The sum $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++} + \mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},--}$ is all of $\mathbb{H}_{\mathrm{spl}}$, since $\tilde q = \tilde q(\tilde\pi_{\mathrm{id},++} + \tilde\pi_{\mathrm{id},--})$, and the intersection is zero: if $\tilde q_1 \tilde\pi_{\mathrm{id},++} = \tilde q_2 \tilde\pi_{\mathrm{id},--}$ then multiplying on the right by $\tilde\pi_{\mathrm{id},++}$ gives $\tilde q_1 \tilde\pi_{\mathrm{id},++} = 0$. Hence the sum is direct, and each summand is a minimal left ideal, as the idempotent theory of *Split-Quaternion Idempotents and Projections* shows. The final claim holds because $\tilde\pi_{\mathrm{id},++} \tilde\pi_{\mathrm{id},--} = 0$ and the span of $\tilde\pi_{\mathrm{id},++}, \tilde\pi_{\mathrm{id},--}$ has dimension $2$.

### The Split-Complex Subspaces

The line $\mathbb{R} \cdot 1$ together with either of the two square-$+1$ generators spans a copy of the split-complex algebra inside $\mathbb{H}_{\mathrm{spl}}$:

$$
\mathbb{C}_{\mathrm{spl},2} = \operatorname{span}\{1, \vec e_y\} \cong \mathbb{C}_{\mathrm{spl}}, \qquad
\mathbb{C}_{\mathrm{spl},3} = \operatorname{span}\{1, \vec e_z\} \cong \mathbb{C}_{\mathrm{spl}},
$$

where $\mathbb{C}_{\mathrm{spl}} = \mathbb{R}[j]/(j^2-1)$ is the split-complex algebra of *Split-Complex Algebra*. Both are commutative subalgebras, both have the two idempotents $\tfrac12(1 \pm \vec e_y)$ and $\tfrac12(1 \pm \vec e_z)$ respectively, and both carry the zero divisors $1 \pm \vec e_y$ and $1 \pm \vec e_z$. The whole algebra is generated by $\mathbb{C}_{\mathrm{spl},2}$ together with the single element $\vec e_x$:

$$
\mathbb{H}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl},2} \oplus \mathbb{C}_{\mathrm{spl},2} \vec e_x , \qquad \vec e_x d = \bar{d} \vec e_x \ \ (d \in \mathbb{C}_{\mathrm{spl},2}),
$$

which exhibits $\mathbb{H}_{\mathrm{spl}}$ as a two-dimensional module over the split-complex algebra with a conjugation-twisted multiplication. The idempotents $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$ of the algebra are the idempotents of the subalgebra $\mathbb{C}_{\mathrm{spl},2}$; they are non-central in $\mathbb{H}_{\mathrm{spl}}$ precisely because $\vec e_x$ does not commute with $\vec e_y$.

## The Centre and Simplicity

**Theorem (The Centre).** The centre of $\mathbb{H}_{\mathrm{spl}}$ is the scalar line:

$$
\boxed{\;Z(\mathbb{H}_{\mathrm{spl}}) = \{\tilde q_1 : \tilde q_1 \tilde q_2 = \tilde q_2\tilde q_1 \ \text{for all} \ \tilde q_2\} = \mathbb{R} \cdot 1\;}.
$$

**Proof.** The scalars are central. Conversely, suppose $\tilde q = q_t + \vec v$ is central. Commuting $\tilde q$ with $\vec e_x$ gives

$$
0 = \tilde q \vec e_x - \vec e_x \tilde q .
$$

The scalar part of $\tilde q$ commutes with everything, so the condition is $\vec v \vec e_x - \vec e_x \vec v = 0$. Writing $\vec v = q_x \vec e_x + q_y \vec e_y + q_z \vec e_z$ and using the table,

$$
\vec v \vec e_x = -q_x - q_y \vec e_z + q_z \vec e_y, \qquad \vec e_x \vec v = -q_x + q_y \vec e_z - q_z \vec e_y,
$$

so $\vec v \vec e_x - \vec e_x \vec v = -2q_y \vec e_z + 2q_z \vec e_y = 0$, giving $q_y = q_z = 0$. Commuting with $\vec e_y$ similarly gives $q_x = 0$. Hence $\vec v = 0$ and $\tilde q = q_t$ is scalar.

**Theorem (Simplicity).** The split-quaternion algebra is **simple**: it has no two-sided ideal other than $0$ and the algebra itself.

**Proof.** Let $I \neq 0$ be a two-sided ideal and let $0 \neq \tilde q \in I$. If $\tilde q \tilde{q}^{\natural} \neq 0$ then $\tilde q$ is invertible, by the invertibility criterion of *Split-Quaternion Norm and Invertibility*, so $I = \mathbb{H}_{\mathrm{spl}}$. If $\tilde q \tilde{q}^{\natural} = 0$, then for every real $\lambda$ the element $\tilde q + \lambda$ lies in $I$ and

$$
(\tilde q + \lambda)\overline{(\tilde q + \lambda)} = \tilde q \tilde{q}^{\natural} + 2\lambda \operatorname{Sc}(\tilde q) + \lambda^2 = \lambda\big(2\operatorname{Sc}(\tilde q) + \lambda\big),
$$

which is nonzero for every $\lambda$ outside the two-element set $\{0, -2\operatorname{Sc}(\tilde q)\}$. Choosing such a $\lambda$ exhibits a unit in $I$, so again $I = \mathbb{H}_{\mathrm{spl}}$. Hence the only two-sided ideals are $0$ and the algebra.

The algebra is thus **associative, non-commutative, simple**, with centre $\mathbb{R}$, and it is **not** a division algebra. The combination — associative, non-commutative, simple, centre $\mathbb{R}$, and not a division algebra — is the one the comparisons below set against the quaternions and the split-biquaternions.

## The Lie Algebra Structure

The algebra carries the commutator bracket $[\tilde q_1, \tilde q_2] = \tilde q_1 \tilde q_2 - \tilde q_2\tilde q_1$, which makes it a real Lie algebra. The bracket of two elements of $V$ lies in $V$, since

$$
\boxed{\;[\vec e_x, \vec e_y] = 2 \vec e_z, \qquad [\vec e_y, \vec e_z] = -2 \vec e_x, \qquad [\vec e_z, \vec e_x] = 2 \vec e_y\;}.
$$

So $V$ is a three-dimensional Lie subalgebra of $\mathbb{H}_{\mathrm{spl}}$, and the displayed relations are those of the three-dimensional simple real Lie algebra $\mathrm{SL}_2(\mathbb{R})$; the bracket algebra on $V$ is therefore $\mathrm{SL}_2(\mathbb{R})$. This is the algebraic origin of the relation between the split-quaternions and the Lorentz group: the vector subspace is a Lie algebra of infinitesimal Lorentz transformations, and the exponential of the bracket gives the rotations of *Split-Quaternion Rotations and the Lorentz Group*.

The scalar line $S$ is the centre of $\mathbb{H}_{\mathrm{spl}}$ and therefore contributes nothing to the bracket. The full Lie algebra $\mathbb{H}_{\mathrm{spl}}$ is the direct sum of the bracket algebra on $V$ and a central scalar line.

## Comparison with $\mathbb{H}$ and with $\mathbb{B}_{\mathrm{spl}}$

### Comparison with the Quaternions

The split-quaternions and the quaternions are the two real forms of the same complexified algebra, and they differ in the sign of one generator. The following table collects the contrast; the quaternion column is supported by *Quaternion Algebra*.

| | $\mathbb{H}$ | $\mathbb{H}_{\mathrm{spl}}$ |
|---|---|---|
| basis and squares | $\vec e_x^2=\vec e_y^2=\vec e_z^2=-e_t$ | $\vec e_x^2=-e_t$, $\vec e_y^2=\vec e_z^2=+e_t$ |
| diagonal product $\tilde q\tilde{q}^{\natural}$ | $q_t^2+q_x^2+q_y^2+q_z^2$ | $q_t^2+q_x^2-q_y^2-q_z^2$ |
| zero divisors | none | yes |
| nonzero nilpotents | none | yes |
| division algebra | yes | no |
| centre | $\mathbb{R}$ | $\mathbb{R}$ |
| vector subspace | $\mathbb{R}^3$, $\mathrm{SO}(3)$ | $V$, $\mathrm{SL}_2(\mathbb{R})$ |
| scalar group attached | $Sp(1) \cong SU(2)$ | $\mathrm{SL}_2(\mathbb{R})$ |

The decisive difference is the sign in the diagonal product. For a nonzero quaternion the diagonal product is positive, so the elements of diagonal product $1$ form the compact three-sphere $Sp(1) \cong SU(2)$, double-covering $\mathrm{SO}(3)$. For a nonzero split-quaternion the diagonal product takes both signs, so the elements of diagonal product $1$ form the non-compact group $\mathrm{SL}_2(\mathbb{R})$. The change of a single sign turns a compact three-sphere into a non-compact three-dimensional group. The metrical statements that follow from this — the inertias, the definiteness in the quaternion case and the indefiniteness in the split case, and the groups they define — are treated in *Split-Quaternion Norm and Invertibility* and *Split-Quaternion Rotations and the Lorentz Group*.

### Comparison with the Split-Biquaternions

The name *split quaternions* is used in the classical literature for the four-dimensional algebra $\mathrm{Cl}_{1,1}$ of this article, and it is not the algebra that the corpus writes $\mathbb{B}_{\mathrm{spl}}$. The corpus reserves $\mathbb{B}_{\mathrm{spl}}$ for the eight-dimensional tensor product $\mathbb{C}_{\mathrm{spl}} \otimes_{\mathbb{R}} \mathbb{H}$, the **split-biquaternions**; the distinction is stated once, in *The Number Systems as Clifford Algebras*, and is recorded again in *Examples of Algebras* and in *List of Algebras by Dimension*. The two algebras must not be identified, and the following table records why.

| | $\mathbb{H}_{\mathrm{spl}}$ | $\mathbb{B}_{\mathrm{spl}}$ |
|---|---|---|
| dimension over $\mathbb{R}$ | $4$ | $8$ |
| isomorphic to | $\mathrm{Cl}_{1,1}$ | $\mathrm{Cl}_{0,3}$ |
| simple | yes | no |
| centre | $\mathbb{R}$ | $\mathbb{C}_{\mathrm{spl}}$ |
| idempotents | non-central only | central, $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ |
| nonzero nilpotents | yes | no |

The two rows that separate the algebras most sharply are the last two. A nilpotent is an element $\tilde q \neq 0$ with $\tilde q^2 = 0$, and the split-quaternion algebra has them: $(\vec e_x + \vec e_z)^2 = \vec e_x^2 + \vec e_x \vec e_z + \vec e_z \vec e_x + \vec e_z^2 = -e_t + 0 + e_t = 0$, since $\vec e_x \vec e_z = -\vec e_z \vec e_x$. An algebra that is a product of two division algebras, as $\mathbb{B}_{\mathrm{spl}}$ is by the dictionary of *The Number Systems as Clifford Algebras*, has no nilpotents at all, because a nilpotent would have a nilpotent component in one of the factors and a division algebra has none. Simultaneously, the split-quaternion algebra is **simple**, while a product of two algebras is not. A **simple** algebra with nilpotents and non-central idempotents is therefore entirely different from a **semisimple, non-simple** product of two division algebras with central idempotents and no nilpotents.

The eight-dimensional relative of the corpus is treated later in Part V, under Split-Biquaternions; nothing in it is used here. What is stated here is stated from the algebra of this article and from the conventions: a four-dimensional simple real algebra with zero divisors and non-central idempotents, on the one hand, and the eight-dimensional $\mathbb{C}_{\mathrm{spl}} \otimes_{\mathbb{R}} \mathbb{H}$ of the notation table, on the other.

## Summary

The split-quaternion algebra $\mathbb{H}_{\mathrm{spl}}$ is the four-dimensional real algebra with basis $1, \vec e_x, \vec e_y, \vec e_z$, the products $\vec e_x^2 = -e_t$, $\vec e_y^2 = \vec e_z^2 = +e_t$, the anticommutation $\vec e_x \vec e_y = -\vec e_y \vec e_x$ and $\vec e_z = \vec e_x \vec e_y$. It is associative, non-commutative and simple, with centre $\mathbb{R}$, and it is not a division algebra: $1 + \vec e_y$ and $1 - \vec e_y$ are nonzero and multiply to zero.

The algebra is the Clifford algebra $\mathrm{Cl}_{1,1}$, and its conjugation $\tilde{q}^{\natural}$ is the Clifford conjugation. The diagonal product $\tilde q\tilde{q}^{\natural} = q_t^2 + q_x^2 - q_y^2 - q_z^2$ takes both signs and vanishes exactly on the zero divisors; its metrical reading, the associated group of invertibles and the action of the group on $V$ are treated in *Split-Quaternion Norm and Invertibility* and *Split-Quaternion Rotations and the Lorentz Group*.

The conjugation $\tilde{q}^{\natural} = q_t e_t - q_x \vec e_x - q_y \vec e_y - q_z \vec e_z$ is an involutive anti-automorphism whose fixed-point subspaces are the scalar line $S$ and the vector space $V$. The principal involution and the reversal commute and cut the algebra into the scalar line, the plane $\operatorname{span}\{\vec e_x,\vec e_y\}$ and the line $\mathbb{R}\vec e_z$. The idempotents $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--} = \tfrac12(1 \pm \vec e_y)$ are non-central, sum to $1$, multiply to zero, and split the algebra as a direct sum of two minimal left ideals, and not as an algebra. The split-complex subalgebras $\operatorname{span}\{1,\vec e_y\}$ and $\operatorname{span}\{1,\vec e_z\}$ are copies of $\mathbb{C}_{\mathrm{spl}}$ and carry the zero divisors of the algebra.

The system is not the eight-dimensional $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}} \otimes_{\mathbb{R}} \mathbb{H}$ of the notation table, which is neither simple nor free of nilpotents; the two are distinguished once, in *The Number Systems as Clifford Algebras*.

## Summary of Notation

| Symbol | Meaning | Article |
|---|---|---|
| $\mathbb{H}_{\mathrm{spl}}$ | the split-quaternion algebra, $\mathrm{Cl}_{1,1}$ | this article |
| $1, \vec e_x, \vec e_y, \vec e_z$ | the basis, with $\vec e_x^2=-e_t$, $\vec e_y^2=\vec e_z^2=+e_t$, $\vec e_z=\vec e_x \vec e_y$ | this article |
| $\tilde q = q_t e_t + q_x \vec e_x + q_y \vec e_y + q_z \vec e_z$ | a general split-quaternion | this article |
| $q_t = \operatorname{Sc}(\tilde q)$ | the scalar part | this article |
| $\vec v = \operatorname{Vec}(\tilde q)$ | the vector part | this article |
| $S = \mathbb{R}\cdot1$ | the scalar subspace | this article |
| $V = \operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\}$ | the vector subspace | this article |
| $\tilde{q}^{\natural} = q_t e_t - q_x \vec e_x - q_y \vec e_y - q_z \vec e_z$ | the split-quaternion conjugation | this article |
| $\alpha$ | the principal involution, $\vec e_x,\vec e_y \mapsto -\vec e_x,-\vec e_y$, $\vec e_z \mapsto \vec e_z$ | this article |
| $\rho$ | the reversal, $\vec e_x,\vec e_y \mapsto \vec e_x,\vec e_y$, $\vec e_z \mapsto -\vec e_z$ | this article |
| $\langle\tilde q_1,\tilde q_2\rangle = \operatorname{Sc}(\tilde q_1 \tilde q_2^{\natural}) = q_{1t}q_{2t}+q_{1x}q_{2x}-q_{1y}q_{2y}-q_{1z}q_{2z}$ | the inner product, formed and evaluated algebraically | this article |
| $\langle\tilde q\rangle_{\natural} = \tilde q\tilde{q}^{\natural} = q_t^2+q_x^2-q_y^2-q_z^2$ | the split-quaternion norm, named here only by forward reference | *Split-Quaternion Norm and Invertibility* |
| $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--} = \tfrac12(1 \pm \vec e_y)$ | the non-central idempotents | this article |
| $\mathbb{C}_{\mathrm{spl},2} = \operatorname{span}\{1,\vec e_y\}$, $\mathbb{C}_{\mathrm{spl},3} = \operatorname{span}\{1,\vec e_z\}$ | the split-complex subalgebras | this article |
| $[\tilde q_1,\tilde q_2] = \tilde q_1 \tilde q_2 - \tilde q_2\tilde q_1$ | the commutator bracket | this article |
| $\mathrm{SL}_2(\mathbb{R})$ | the three-dimensional simple Lie algebra of $V$ | this article |
| $\mathbb{C}_{\mathrm{spl}}$ | the split-complex numbers, $j^2=+1$ | *Split-Complex Algebra* |
| $\mathbb{H}$ | the real quaternions | *Quaternion Algebra* |
| $\mathbb{B}_{\mathrm{spl}}$ | the split-biquaternions, $\mathbb{C}_{\mathrm{spl}}\otimes_{\mathbb{R}}\mathbb{H}$, a later Part V system | *The Number Systems as Clifford Algebras* |

## Further Reading

- William Kingdon Clifford, "Preliminary Sketch of Biquaternions" (1873), for the first appearance of the algebra as the even part of a Clifford algebra.
- Pertti Lounesto, *Clifford Algebras and Spinors*, 2nd ed. (Cambridge University Press, 2001), for the low-dimensional classification $\mathrm{Cl}_{1,1} \cong M_2(\mathbb{R})$ and the coquaternion terminology.
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995), for the identification of the classical groups of the algebra with the matrix groups.
- John H. Conway and Derek A. Smith, *On Quaternions and Octonions* (A K Peters, 2003), for the split forms of the composition algebras and the place of the algebra among them.
- T. Y. Lam, *Introduction to Quadratic Forms over Fields* (American Mathematical Society, 2005), for the isotropic forms and their maximal totally isotropic subspaces.
