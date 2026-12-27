
# __Split-Quaternion Idempotents and Projections__

## Introduction

The algebra article defined the split-quaternion algebra $\mathbb{H}_{\mathrm{spl}}$, its basis $1, \vec e_x, \vec e_y, \vec e_z$, its conjugation, its central product $\tilde q\tilde{q}^{\natural}$ and its distinguished subspaces. This article treats the **idempotents** of $\mathbb{H}_{\mathrm{spl}}$ — the elements $\tilde q_{\mathrm{id}}$ with $\tilde q_{\mathrm{id}}^2 = \tilde q_{\mathrm{id}}$ — and the direct sum decompositions they carry.

An idempotent corresponds to a projector under its multiplication, and in $\mathbb{H}_{\mathrm{spl}}$ the idempotents do four jobs at once:

1. they give direct sum decompositions of the algebra into left ideals, and in particular the two minimal left ideals;
2. they are the non-scalar solutions of the quadratic equation $\tilde q_{\mathrm{id}}^2 = \tilde q_{\mathrm{id}}$, and they are in bijection with the roots of $+1$ in the vector part;
3. they account for the non-nilpotent part of the zero divisor set;
4. they drive the Peirce decomposition and the matrix-unit model of the algebra.

The last two items are developed in the companion articles *Split-Quaternion Zero Divisors* and *Split-Quaternion Ideals and Peirce Decomposition*; here they enter only as forward pointers.

$$
\langle\tilde q\rangle_{\natural} = \tilde q\tilde{q}^{\natural} = q_t^2 + q_x^2 - q_y^2 - q_z^2 ;
$$

it is formed and evaluated here as an algebraic product, and its metrical reading — the inertia of the pairings, their null vectors and the group of invertibles — is in *Split-Quaternion Norm and Invertibility*. The scalar subspace is $S = \mathbb{R}\cdot 1$ and the vector subspace is $V = \operatorname{span}\{\vec e_x, \vec e_y, \vec e_z\}$; on $V$ the square of an element is minus that product, $\vec v^2 = -\langle \vec v\rangle_{\natural}$.

## Idempotents in an Algebra

Let $A$ be an associative unital algebra. An element $e \in A$ is an **idempotent** if $e^2 = e$. Idempotents encode direct summands: for an idempotent $e$,

$$
A = Ae \oplus A(1-e) \quad (\text{left}), \qquad A = eA \oplus (1-e)A \quad (\text{right}),
$$

and every decomposition of the regular module into a direct sum of two submodules arises from an idempotent. Two idempotents $e, f$ are **orthogonal** if $ef = fe = 0$; then $e + f$ is again idempotent. A family $\{e_1, \dots, e_n\}$ is pairwise orthogonal if $e_i e_j = 0$ for $i \neq j$, and **complete** if in addition $\sum_i e_i = 1$. A nonzero idempotent $e$ is **primitive** if it is not a sum of two nonzero orthogonal idempotents. The criterion used throughout, valid for a semisimple algebra $A$, is

$$
e \text{ primitive} \iff Ae \text{ is a minimal left ideal} \iff eAe \text{ is a division ring}.
$$

The algebra $\mathbb{H}_{\mathrm{spl}} \cong M_2(\mathbb{R})$ is simple, hence semisimple, so the criterion applies to it, and it is the reason the idempotent and the ideal theories of this category are two views of one subject.

## The Standard Idempotents of $\mathbb{H}_{\mathrm{spl}}$

Put

$$
\tilde\pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + \vec e_y), \qquad \tilde\pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - \vec e_y).
$$

Since $\vec e_y^2 = +1$, one has $\tilde\pi_{\mathrm{id},++}^2 = \tilde\pi_{\mathrm{id},++}$, $\tilde\pi_{\mathrm{id},--}^2 = \tilde\pi_{\mathrm{id},--}$ and

$$
\tilde\pi_{\mathrm{id},++} \tilde\pi_{\mathrm{id},--} = \tilde\pi_{\mathrm{id},--} \tilde\pi_{\mathrm{id},++} = \tfrac{1}{4}(1 - \vec e_y^2) = 0, \qquad \tilde\pi_{\mathrm{id},++} + \tilde\pi_{\mathrm{id},--} = 1.
$$

So $\tilde\pi_{\mathrm{id},++}$ and $\tilde\pi_{\mathrm{id},--}$ are orthogonal idempotents summing to the unit. They are **not central**: the element $\vec e_x$ anticommutes with $\vec e_y$, hence

$$
\vec e_x \tilde\pi_{\mathrm{id},++} = \tfrac{1}{2}(\vec e_x + \vec e_z), \qquad \tilde\pi_{\mathrm{id},++} \vec e_x = \tfrac{1}{2}(\vec e_x - \vec e_z),
$$

and the two differ, which is the non-centrality of $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$ in the algebra; the two idempotents are the idempotents of the split-complex subalgebra $\operatorname{span}\{1, \vec e_y\}$.

Neither is central: an element commuting with $\tilde\pi_{\mathrm{id},++}$ commutes with $\vec e_y = 2\tilde\pi_{\mathrm{id},++} - 1$, and the centraliser of $\vec e_y$ in $\mathbb{H}_{\mathrm{spl}}$ is the split-complex plane $\operatorname{span}\{1, \vec e_y\}$, since $\vec e_x$ and $\vec e_z$ anticommute with $\vec e_y$. Both idempotents are primitive: if $\tilde\pi_{\mathrm{id},++} = p + q$ with $p, q$ orthogonal idempotents, then $p$ and $q$ commute with $\tilde\pi_{\mathrm{id},++}$ and so lie in $\operatorname{span}\{1, \vec e_y\}$, whose only solutions of $p^2=p$ are $0, 1, \tilde\pi_{\mathrm{id},++}, \tilde\pi_{\mathrm{id},--}$ (with $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$ the potency idempotents), and no nontrivial orthogonal pair among these sums to $\tilde\pi_{\mathrm{id},++}$. Unlike the biquaternion case, where the two idempotents are the diagonal idempotents on which the central unit acts, here the two idempotents carry opposite eigenvalues of $\vec e_y$, namely $\tilde\pi_{\mathrm{id},++} \vec e_y = \tilde\pi_{\mathrm{id},++}$ and $\tilde\pi_{\mathrm{id},--} \vec e_y = -\tilde\pi_{\mathrm{id},--}$.

Left multiplication by $\vec e_x, \vec e_y, \vec e_z$ acts on $\tilde\pi_{\mathrm{id},++}$ as

$$
\vec e_y \tilde\pi_{\mathrm{id},++} = \tilde\pi_{\mathrm{id},++}, \qquad \vec e_x \tilde\pi_{\mathrm{id},++} = \tfrac{1}{2}(\vec e_x + \vec e_z), \qquad \vec e_z \tilde\pi_{\mathrm{id},++} = \tfrac{1}{2}(\vec e_z + \vec e_x) = \vec e_x \tilde\pi_{\mathrm{id},++},
$$

so the four general products $e_\mu \tilde\pi_{\mathrm{id},++}$ reduce to $\tilde\pi_{\mathrm{id},++}$ and $\vec e_x \tilde\pi_{\mathrm{id},++}$, and $\{\tilde\pi_{\mathrm{id},++}, \vec e_x \tilde\pi_{\mathrm{id},++}\}$ spans $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++}$ over $\mathbb{R}$. The analogous identities for $\tilde\pi_{\mathrm{id},--}$ read $\vec e_y \tilde\pi_{\mathrm{id},--} = -\tilde\pi_{\mathrm{id},--}$ and $\vec e_z \tilde\pi_{\mathrm{id},--} = -\tfrac{1}{2}(\vec e_x - \vec e_z) = -\vec e_x \tilde\pi_{\mathrm{id},--}$, so $\{\tilde\pi_{\mathrm{id},--}, \vec e_x \tilde\pi_{\mathrm{id},--}\}$ spans $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},--}$.

## The Classification of the Idempotents

**Theorem.** Every idempotent of $\mathbb{H}_{\mathrm{spl}}$ is either trivial ($0$ or $1$) or of the form

$$
\boxed{\;\tilde q_{\mathrm{id}} = \tfrac{1}{2}(1 + \eta)\;},
$$

where $\eta \in V$ is a root of $+1$, i.e. $\eta^2 = 1$, equivalently $\langle \eta\rangle_{\natural} = -1$. There are no other idempotents in $\mathbb{H}_{\mathrm{spl}}$.

**Proof.** Write $\tilde q_{\mathrm{id}} = q_t + \vec q$ with $q_t \in \mathbb{R}$ and $\vec q \in V$. Since $\vec q^2 = -\langle \vec q\rangle_{\natural}$ for a vector,

$$
\tilde q_{\mathrm{id}}^2 = q_t^2 + 2q_t\vec q + \vec q^2 = \big(q_t^2 - \langle \vec q\rangle_{\natural}\big) + 2q_t\vec q.
$$

Equating to $\tilde q_{\mathrm{id}} = q_t + \vec q$ and separating the scalar and vector parts gives the two equations

$$
q_t^2 - \langle \vec q\rangle_{\natural} = q_t, \qquad 2q_t\vec q = \vec q.
$$

If $\vec q = 0$, then $q_t^2 = q_t$, so $q_t = 0$ or $q_t = 1$, giving the two scalar solutions, which are excluded from the potency idempotent class. If $\vec q \neq 0$, the second equation gives $q_t = \tfrac{1}{2}$. Substituting into the first gives $\tfrac{1}{4} - \langle \vec q\rangle_{\natural} = \tfrac{1}{2}$, so $\langle \vec q\rangle_{\natural} = -\tfrac{1}{4}$.

Define $\eta = 2\vec q$. Then $\eta \in V$, and

$$
\langle \eta\rangle_{\natural} = 4\langle \vec q\rangle_{\natural} = -1, \qquad \eta^2 = 4\vec q^2 = -4\langle \vec q\rangle_{\natural} = 1,
$$

where the second identity uses $\vec q^2 = -\langle \vec q\rangle_{\natural}$ for a vector. Thus $\eta$ is a root of $+1$ in the vector subspace, and $\tilde q_{\mathrm{id}} = \tfrac{1}{2} + \vec q = \tfrac{1}{2}(1 + \eta)$.

The roots of $+1$ in $V$ are the vectors of the **spacelike unit hyperboloid** $N = -1$, a one-sheeted hyperboloid of two real dimensions, as recorded in *Split-Quaternion Roots of Minus One*, §*The Roots of $+1$*. The standard idempotents correspond to $\eta = \vec e_y$ and $\eta = -\vec e_y$, both of which satisfy $N = -1$.

## The Bijection With the Roots of $+1$

**Theorem.** The map

$$
\boxed{\;\eta \longmapsto \tilde q_{\mathrm{id}}(\eta), \qquad \tilde q_{\mathrm{id}}(\eta) = \tfrac{1}{2}(1 + \eta)\;},
$$

is a **bijection** from the set $\{\eta \in V : \eta^2 = 1\}$ of roots of $+1$ in the vector subspace onto the set of non-scalar idempotents of $\mathbb{H}_{\mathrm{spl}}$.

**Proof.** *Well defined:* if $\eta^2 = 1$, then

$$
\tilde q_{\mathrm{id}}(\eta)^2 = \tfrac{1}{4}(1 + 2\eta + \eta^2) = \tfrac{1}{4}(1 + 2\eta + 1) = \tfrac{1}{2}(1 + \eta) = \tilde q_{\mathrm{id}}(\eta),
$$

and $\tilde q_{\mathrm{id}}(\eta)$ is non-scalar because $\eta \neq 0$. *Injective:* $\tilde q_{\mathrm{id}}(\eta_1) = \tilde q_{\mathrm{id}}(\eta_2)$ gives $\eta_1 = \eta_2$. *Surjective:* the classification theorem says every non-scalar idempotent is $\tfrac{1}{2}(1+\eta)$ for a root $\eta$ of $+1$ in $V$.

The **complementary pairs** $\{\tilde q_{\mathrm{id}}, 1 - \tilde q_{\mathrm{id}}\}$ of non-scalar idempotents are in bijection with the roots of $+1$ modulo the sign identification $\eta \sim -\eta$, since

$$
\tilde q_{\mathrm{id}}(-\eta) = \tfrac{1}{2}(1 - \eta) = 1 - \tilde q_{\mathrm{id}}(\eta).
$$

Thus $\tilde q_{\mathrm{id}}(\eta)$ and $\tilde q_{\mathrm{id}}(-\eta)$ are the two members of a complementary pair, and the pair corresponds to the class $\{\eta, -\eta\}$. The two standard idempotents $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$ are the pair of the class $\{\pm \vec e_y\}$.

## Idempotents and Direct Sum Decompositions

An idempotent $\tilde q_{\mathrm{id}}$ satisfies $\tilde q_{\mathrm{id}}^2 = \tilde q_{\mathrm{id}}$. Its **complement** $1 - \tilde q_{\mathrm{id}}$ is also an idempotent, and

$$
\tilde q_{\mathrm{id}}(1 - \tilde q_{\mathrm{id}}) = \tilde q_{\mathrm{id}} - \tilde q_{\mathrm{id}}^2 = 0,
$$

so the pair $\{\tilde q_{\mathrm{id}}, 1 - \tilde q_{\mathrm{id}}\}$ gives a **direct sum decomposition** of the underlying real vector space:

$$
\mathbb{H}_{\mathrm{spl}} = \tilde q_{\mathrm{id}}\,\mathbb{H}_{\mathrm{spl}} \oplus (1 - \tilde q_{\mathrm{id}})\,\mathbb{H}_{\mathrm{spl}},
$$

and equally $\mathbb{H}_{\mathrm{spl}} = \mathbb{H}_{\mathrm{spl}} \tilde q_{\mathrm{id}} \oplus \mathbb{H}_{\mathrm{spl}}(1 - \tilde q_{\mathrm{id}})$ on the other side. This is the algebraic content of the statement that idempotents correspond to projectors under multiplication: the multiplication by the idempotent is the projector, its complement gives the complementary projector, and the algebra splits as a module into the image of one and the image of the other.

For the standard pair this reads

$$
\boxed{\;\mathbb{H}_{\mathrm{spl}} = \mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++} \oplus \mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},--}, \qquad
\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++} = \operatorname{span}\{\tilde\pi_{\mathrm{id},++}, \vec e_x \tilde\pi_{\mathrm{id},++}\}, \qquad
\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},--} = \operatorname{span}\{\tilde\pi_{\mathrm{id},--}, \vec e_x \tilde\pi_{\mathrm{id},--}\}\;},
$$

each summand of real dimension $2$. The decomposition is a decomposition of the underlying module. It is **not** an algebra decomposition: since $\tilde\pi_{\mathrm{id},++}$ is not central, the off-diagonal product $\tilde\pi_{\mathrm{id},++} \mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},--}$ does not vanish. Indeed

$$
\tilde\pi_{\mathrm{id},++} \vec e_z \tilde\pi_{\mathrm{id},--} = \tfrac{1}{2}(\vec e_z - \vec e_x) \neq 0,
$$

so an element of the first summand times an element of the second need not lie in either, and the sum is not closed as a product of subalgebras. This is the precise sense in which a non-central idempotent gives a module splitting without giving an algebra splitting; the algebra-level decomposition of a central idempotent, in which the off-diagonal corners vanish and the sum is a product of algebras, does not occur in the simple algebra $\mathbb{H}_{\mathrm{spl}}$.

## Idempotents and the Zero Divisors

A nontrivial idempotent is a zero divisor, since

$$
\tilde q_{\mathrm{id}}(1 - \tilde q_{\mathrm{id}}) = \tilde q_{\mathrm{id}} - \tilde q_{\mathrm{id}}^2 = 0,
$$

and both factors are nonzero unless $\tilde q_{\mathrm{id}}$ is $0$ or $1$. The direct verification is the product

$$
\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--} \bar{\tilde q_{\mathrm{id}}}_{1,2} = \tfrac{1}{4}(1 \pm \vec e_y)(1 \mp \vec e_y) = \tfrac{1}{4}(1 - \vec e_y^2) = 0,
$$

and for a general non-scalar idempotent $\tilde q_{\mathrm{id}} = \tfrac{1}{2}(1+\eta)$ with $\eta \in V$ and $\eta^2 = 1$,

$$
\boxed{\;\tilde q_{\mathrm{id}} \bar{\tilde q_{\mathrm{id}}} = \tfrac{1}{4}(1 + \eta)(1 - \eta) = \tfrac{1}{4}(1 - \eta^2) = 0\;},
$$

so the whole idempotent family lies on the zero divisor set $\{\tilde q : \tilde q\tilde{q}^{\natural} = 0\}$. The idempotents are the non-nilpotent points of that set: $\tilde q_{\mathrm{id}}^2 = \tilde q_{\mathrm{id}} \neq 0$, whereas the nilpotents of the algebra are exactly the nonzero vectors of $V$ whose square vanishes, treated in *Split-Quaternion Zero Divisors*, §*Nonzero Nilpotents*.

## Idempotents and the Minimal Left Ideals

**Proposition.** The left ideals

$$
\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++} = \{\tilde q \tilde\pi_{\mathrm{id},++} : \tilde q \in \mathbb{H}_{\mathrm{spl}}\}, \qquad \mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},--} = \{\tilde q \tilde\pi_{\mathrm{id},--} : \tilde q \in \mathbb{H}_{\mathrm{spl}}\}
$$

satisfy $\mathbb{H}_{\mathrm{spl}} = \mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++} \oplus \mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},--}$ as left $\mathbb{H}_{\mathrm{spl}}$-modules, and each has real dimension $2$ and is a minimal left ideal.

**Proof.** Every $\tilde q$ satisfies $\tilde q = \tilde q(\tilde\pi_{\mathrm{id},++} + \tilde\pi_{\mathrm{id},--}) = \tilde q \tilde\pi_{\mathrm{id},++} + \tilde q \tilde\pi_{\mathrm{id},--}$, and the intersection of the two ideals is zero because $\tilde\pi_{\mathrm{id},++} \tilde\pi_{\mathrm{id},--} = 0$: if $\tilde q_1 \tilde\pi_{\mathrm{id},++} = \tilde q_2 \tilde\pi_{\mathrm{id},--}$ then multiplying on the right by $\tilde\pi_{\mathrm{id},++}$ gives $\tilde q_1 \tilde\pi_{\mathrm{id},++} = 0$. For the dimension, the reduction $\vec e_z \tilde\pi_{\mathrm{id},++} = \vec e_x \tilde\pi_{\mathrm{id},++}$ above shows that the four general products $e_\mu \tilde\pi_{\mathrm{id},++}$ lie in $\operatorname{span}\{\tilde\pi_{\mathrm{id},++}, \vec e_x \tilde\pi_{\mathrm{id},++}\}$, and the two are independent, so $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++}$ has dimension $2$; the two summands then span $2 + 2 = 4 = \dim_{\mathbb{R}} \mathbb{H}_{\mathrm{spl}}$. Minimality is the standard fact that the left ideal generated by a primitive idempotent of a ring is a minimal left ideal (*Rings*), applied to the primitive idempotent $\tilde\pi_{\mathrm{id},++}$.

**Proposition.** Each minimal left ideal is a two-dimensional real vector space, and the two ideals are isomorphic to one another as left $\mathbb{H}_{\mathrm{spl}}$-modules.

**Proof.** Every element of $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++}$ is uniquely $\alpha \tilde\pi_{\mathrm{id},++} + \beta \vec e_x \tilde\pi_{\mathrm{id},++}$ with $\alpha, \beta \in \mathbb{R}$, so the assignment $\alpha \tilde\pi_{\mathrm{id},++} + \beta \vec e_x \tilde\pi_{\mathrm{id},++} \mapsto (\alpha, \beta)$ is a bijection onto $\mathbb{R}^2$, exhibiting the ideal as a two-dimensional real vector space. Left multiplication by $\tilde q_2$ sends $\tilde q_1 \tilde\pi_{\mathrm{id},++}$ to $(\tilde q_2 \tilde q_1) \tilde\pi_{\mathrm{id},++}$, again an element of $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++}$, with coordinates linear in $(\alpha, \beta)$; hence it is an isomorphism of left $\mathbb{H}_{\mathrm{spl}}$-modules. The same argument applies to $\tilde\pi_{\mathrm{id},--}$; since the algebra is simple, all its simple left modules are isomorphic, so the two ideals are isomorphic.

The two ideals here are the two minimal left ideals of the projective line of left ideals of *Split-Quaternion Ideals and Peirce Decomposition*, where the Peirce corners and the matrix units are computed. The corresponding right ideals are $\tilde\pi_{\mathrm{id},++} \mathbb{H}_{\mathrm{spl}}$ and $\tilde\pi_{\mathrm{id},--} \mathbb{H}_{\mathrm{spl}}$.

## The Dimension of the Set of Idempotents

The non-scalar idempotents correspond bijectively to the roots of $+1$ in $V$, namely the level set $\{\eta \in V : \eta^2 = 1\}$, equivalently $\{N = -1\}$. That level set has real dimension $2$; the complementation $\eta \mapsto -\eta$ acts on it freely with quotient the set of **pairs** of complementary idempotents. Hence the set of non-scalar idempotents has real dimension $2$, and the set of complementary pairs has dimension $2$ as well.

The scalar solutions $0$ and $1$ are the two isolated points of the solution set of $p^2=p$, and they are excluded from the potency idempotent class and from the non-scalar family. This is the first structural difference from the biquaternion case, where the idempotents correspond to roots of $-1$ and form a set of real dimension $4$. The reason is the opposite sign: in $\mathbb{H}_{\mathrm{spl}}$ the idempotents are parametrised by the level set $\eta^2 = 1$ of the vector subspace, which is not compact, while in $\mathbb{B}$ they are parametrised by a compact set of extra parameters.

## Comparison With the Neighbouring Algebras

The contrast with the biquaternion idempotent theory is the contrast of the two signs. In the biquaternion algebra $\mathbb{B} \cong M_2(\mathbb{C})$, the standard idempotents

$$
\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(e_t + i \vec e_z), \qquad \tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(e_t - i \vec e_z)
$$

are likewise non-central, but for a different reason: $\mathbb{B}$ is simple, so its only central solutions of $p^2=p$ are $0$ and $e_t$, no potency idempotent is central, and the nontrivial potency idempotents are obtained from the roots of $-1$ by $\tilde{Ζ} \mapsto \tfrac{1}{2}(e_t + \tilde{Ζ} i)$ written with the central unit $i$ of $\mathbb{B}$. The biquaternion idempotents are therefore parametrised by the roots of $-1$, a set of real dimension $4$, whereas the split-quaternion idempotents are parametrised by the roots of $+1$ in $V$, a level set of real dimension $2$. $i\vec e_z$ is a root of $+1$, $(i\vec e_z)^2 = e_t$, and $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are its two associated idempotents.

The algebra in which the idempotents are genuinely **central** is not $\mathbb{B}$ but the eight-dimensional split-biquaternion algebra $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}} \otimes_{\mathbb{R}} \mathbb{H}$ of the notation table, whose central split-complex unit $j$ carries the idempotents $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j),\quad \tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j)$. Those are central, they commute with every element, and their complementary pair decomposes $\mathbb{B}_{\mathrm{spl}}$ as a product of two algebras. Nothing of this kind occurs in $\mathbb{H}_{\mathrm{spl}}$: its idempotents are non-central, and the companion article *Split-Quaternion Ideals and Peirce Decomposition* records that the corresponding decomposition is a module decomposition and not an algebra decomposition. The same central-idempotent phenomenon is what the commutative split-complex algebra $\mathbb{C}_{\mathrm{spl}}$ exhibits, and the split-quaternion idempotents $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$ are precisely the images of the idempotents of $\mathbb{C}_{\mathrm{spl}}$ inside the non-commutative algebra $\mathbb{H}_{\mathrm{spl}}$, where they cease to be central.

## Summary

An idempotent of $\mathbb{H}_{\mathrm{spl}}$ is an element $\tilde q_{\mathrm{id}}$ with $\tilde q_{\mathrm{id}}^2 = \tilde q_{\mathrm{id}}$. The algebra has the standard orthogonal idempotents

$$
\tilde\pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + \vec e_y), \qquad \tilde\pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - \vec e_y), \qquad \tilde\pi_{\mathrm{id},++} \tilde\pi_{\mathrm{id},--} = 0, \qquad \tilde\pi_{\mathrm{id},++} + \tilde\pi_{\mathrm{id},--} = 1,
$$

which are non-central and primitive, carrying opposite eigenvalues of $\vec e_y$. They give the module decomposition $\mathbb{H}_{\mathrm{spl}} = \mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++} \oplus \mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},--}$ into two minimal left ideals, each of real dimension $2$.

Every idempotent is either trivial ($0$ or $1$) or of the form $\tilde q_{\mathrm{id}} = \tfrac{1}{2}(1 + \eta)$ with $\eta \in V$ and $\eta^2 = 1$, equivalently $\langle \eta\rangle_{\natural} = -1$; the map $\eta \mapsto \tfrac{1}{2}(1+\eta)$ is a bijection from the roots of $+1$ in the vector subspace onto the non-scalar idempotents, under which complementary pairs correspond to the classes $\{\eta, -\eta\}$. Every non-scalar idempotent is a zero divisor with $\langle\tilde q_{\mathrm{id}}\rangle_{\natural} = 0$, and none is nilpotent. The idempotents and their complements split the underlying module as $\mathbb{H}_{\mathrm{spl}} = \tilde q_{\mathrm{id}}\mathbb{H}_{\mathrm{spl}} \oplus (1-\tilde q_{\mathrm{id}})\mathbb{H}_{\mathrm{spl}}$, but not as an algebra, because the off-diagonal Peirce corner does not vanish; $\tilde\pi_{\mathrm{id},++} \vec e_z \tilde\pi_{\mathrm{id},--} = \tfrac{1}{2}(\vec e_z - \vec e_x) \neq 0$. The idempotents of the algebra are exactly the idempotents of its split-complex subalgebras; in particular $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$ are the idempotents of the subalgebra $\mathbb{C}_{\mathrm{spl},2} = \operatorname{span}\{1, \vec e_y\} \cong \mathbb{C}_{\mathrm{spl}}$.

## Summary of Notation

| Symbol | Meaning | Article |
|---|---|---|
| $\mathbb{H}_{\mathrm{spl}}$ | the split-quaternion algebra, $\mathrm{Cl}_{1,1} \cong M_2(\mathbb{R})$ | *Split-Quaternion Algebra* |
| $\tilde q_{\mathrm{id}}$ | a general idempotent, $\tilde q_{\mathrm{id}}^2 = \tilde q_{\mathrm{id}}$ | this article |
| $\tilde\pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + \vec e_y)$, $\tilde\pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - \vec e_y)$ | the standard orthogonal idempotents, $\tilde\pi_{\mathrm{id},++} + \tilde\pi_{\mathrm{id},--} = 1$ | this article |
| $\eta$ | a root of $+1$ in $V$, $\eta^2 = 1$, $\langle \eta\rangle_{\natural} = -1$ | this article |
| $\tilde q_{\mathrm{id}}(\eta) = \tfrac{1}{2}(1 + \eta)$ | the idempotent of the root $\eta$; $\eta \mapsto \tilde q_{\mathrm{id}}(\eta)$ is a bijection | this article |
| $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$, $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--} \mathbb{H}_{\mathrm{spl}}$ | the minimal left and right ideals, each $\cong \mathbb{R}^2$ | this article |
| $\tilde\pi_{\mathrm{id},++} \mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},--}$ | the off-diagonal Peirce corner, nonzero | this article |
| $\langle\tilde q\rangle_{\natural} = \tilde q\tilde{q}^{\natural}$ | the central product, formed and evaluated algebraically; the metrical reading is in *Split-Quaternion Norm and Invertibility* | this article |
| $S = \mathbb{R}\cdot 1$, $V = \operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\}$ | the scalar and vector subspaces | *Split-Quaternion Algebra* |
| $\mathbb{C}_{\mathrm{spl},2} = \operatorname{span}\{1, \vec e_y\}$ | the split-complex subalgebra carrying $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$ | *Split-Quaternion Algebra* |
| $\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j),\quad \Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j)$ | the idempotents of the split-complex algebra $\mathbb{C}_{\mathrm{spl}}$ | *Split-Complex Algebra* |

## Further Reading

- Pertti Lounesto, *Clifford Algebras and Spinors*, 2nd ed. (Cambridge University Press, 2001), for idempotents and minimal left ideals in low-dimensional Clifford algebras.
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995), for the Peirce decomposition and the matrix-unit model of $M_2(\mathbb{R})$.
- John H. Conway and Derek A. Smith, *On Quaternions and Octonions* (A K Peters, 2003), for the idempotents and zero divisors of the split composition algebras.
- Richard S. Pierce, *Associative Algebras* (Springer, 1982), for the Peirce decomposition relative to a family of orthogonal idempotents.
