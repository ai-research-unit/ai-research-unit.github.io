
# __Split-Biquaternion Idempotents and Projections__

## Introduction

The algebra article defined the split biquaternion algebra $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}} \otimes_{\mathbb{R}} \mathbb{H}$, its four conjugations and its four distinguished real subspaces. This article treats the **idempotents** of $\mathbb{B}_{\mathrm{spl}}$ — the elements satisfying $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$ — together with the direct sum decompositions they carry.

The treatment is purely mathematical. Every claim is either proved or stated as a definition. No physics is invoked. Throughout, **idempotent** is read in the potency sense of *Special Element and Peirce Conventions*, §*Element Potencies*: the solutions $0$ and $1$ of $p^2=p$ are respectively nilpotent and unipotent and are excluded, leaving the two nontrivial idempotents. The split biquaternion algebra $\mathbb{B}_{\mathrm{spl}}$ is assumed from the basic algebra article, together with its four conjugations, its four fixed-point subspaces $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}$, $\mathbb{H}_{\mathbb{B}_{\mathrm{spl}}}$, $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ and its idempotent decomposition. The split complex algebra $\mathbb{C}_{\mathrm{spl}}$ is assumed from the article on split complex algebra, together with its idempotents $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j)$ and $\tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j)$ and the isomorphism $\mathbb{C}_{\mathrm{spl}} \cong \mathbb{R} \oplus \mathbb{R}$. The quaternion algebra $\mathbb{H}$ is assumed to be a division algebra.

Throughout, a split biquaternion is written $\tilde{Q} = \sum_{\mu\in\{t,x,y,z\}} Q_\mu e_\mu$ with $Q_\mu = q_\mu + j q'_\mu$ and $q_\mu, q'_\mu \in \mathbb{R}$. The quaternion conjugate is $\tilde{Q}^{\natural} = Q_t e_t - \vec Q$, the split complex conjugate is $\bar{\tilde{Q}} = \bar{Q_t} e_t + \bar{\vec Q}$ with $Q_{\bar{\mu}} = q_\mu - j q'_\mu$, the Hermitian conjugate is $\tilde{Q}^{*} = \overline{\tilde{Q}^{\natural}}$, and the anti-Hermitian conjugate is $\tilde{Q}^\flat = -\tilde{Q}^{*}$. The split-biquaternion norm $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q} \tilde{Q}^{\natural}$ is the form of *Split-Biquaternion Norm and Invertibility*, which this article names and does not use.

The result that shapes the whole article is that the equation $p^2=p$ has **exactly four solutions** in $\mathbb{B}_{\mathrm{spl}}$, all central, of which two are potency idempotents and two are the excluded scalars $0$ and $1$. This is a strict contrast with the biquaternion algebra $\mathbb{B} = \mathbb{C} \otimes_{\mathbb{R}} \mathbb{H}$, whose potency idempotents form a four-dimensional family in bijection with the roots of $-1$. The reason is structural: $\mathbb{B}_{\mathrm{spl}} \cong \mathbb{H} \oplus \mathbb{H}$ is a product of two division algebras, and a product of division algebras admits only the solutions of $p^2=p$ that are constant on each factor. This article records that rigidity and its consequences; the parallel study of the *ideals* of the algebra, and of the resulting Peirce decomposition and $\mathbb{H} \oplus \mathbb{H}$ splitting, is the subject of *Split-Biquaternion Ideals and Peirce Decomposition*.

## Idempotents in an Algebra

Let $A$ be an associative unital algebra. An element $e \in A$ is an **idempotent** if $e^2 = e$. Idempotents encode direct summands: for an idempotent $e$,

$$
A = Ae \oplus A(1 - e) \quad (\text{left}), \qquad A = eA \oplus (1 - e)A \quad (\text{right}),
$$

and conversely every decomposition of $A$ into complementary left ideals (or complementary right ideals) arises from an idempotent in this way. Two idempotents $e, f$ are **orthogonal** if $ef = fe = 0$; then $e + f$ is again idempotent. A family $\{e_1, \dots, e_n\}$ is **pairwise orthogonal** if $e_i e_j = 0$ for $i \neq j$, and **complete** if in addition $\sum_i e_i = 1$. A nonzero idempotent $e$ is **primitive** if it is not a sum of two nonzero orthogonal idempotents. The criterion used throughout, valid for a semisimple algebra $A$, is

$$
e \text{ primitive} \iff Ae \text{ is a minimal left ideal} \iff eAe \text{ is a division ring}.
$$

The algebra $\mathbb{B}_{\mathrm{spl}} \cong \mathbb{H} \oplus \mathbb{H}$ is a product of two division algebras and is therefore semisimple, so the criterion applies to it. The solutions of $p^2=p$ in a product of division algebras are easy to describe: if $e = (\vec e_x, \vec e_y) \in D_1 \oplus D_2$ with $D_1, D_2$ division rings, then $e^2 = e$ forces $\vec e_x^2 = \vec e_x$ and $\vec e_y^2 = \vec e_y$, and a division ring has only the scalar solutions $0$ and $1$. Hence a product of two division algebras has exactly four solutions of $p^2=p$, all central, of which two are potency idempotents. This is the phenomenon that the rest of the article realises in $\mathbb{B}_{\mathrm{spl}}$.

## The Idempotents of the Split Complex Centre

The idempotents of the split complex algebra $\mathbb{C}_{\mathrm{spl}}$ are

$$
\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j), \qquad \tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j).
$$

They satisfy

$$
\tilde\Pi_{\mathrm{id},++}^2 = \tilde\Pi_{\mathrm{id},++}, \qquad \tilde\Pi_{\mathrm{id},--}^2 = \tilde\Pi_{\mathrm{id},--}, \qquad \tilde\Pi_{\mathrm{id},++} \tilde\Pi_{\mathrm{id},--} = \tilde\Pi_{\mathrm{id},--} \tilde\Pi_{\mathrm{id},++} = 0, \qquad \tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = 1.
$$

So $\{\tilde\Pi_{\mathrm{id},++}, \tilde\Pi_{\mathrm{id},--}\}$ is a complete family of pairwise orthogonal idempotents of $\mathbb{C}_{\mathrm{spl}}$. Since $j$ is central in $\mathbb{B}_{\mathrm{spl}}$, so are $1$ and $j$, and therefore so are $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$: they lie in the centre of $\mathbb{B}_{\mathrm{spl}}$, which is the split complex subspace $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}$. The pair $\{\tilde\Pi_{\mathrm{id},++}, \tilde\Pi_{\mathrm{id},--}\}$ is a basis of the centre over $\mathbb{R}$, and the map

$$
\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}} \to \mathbb{R} \oplus \mathbb{R}, \qquad a \tilde\Pi_{\mathrm{id},++} + b \tilde\Pi_{\mathrm{id},--} \mapsto (a, b)
$$

is an isomorphism of real algebras. The two idempotents are the invertibles of the two copies of $\mathbb{R}$ in this decomposition, and they are the only nontrivial idempotents of the centre.

The idempotents $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ are exchanged by the split complex conjugation and fixed by the quaternion conjugation. Indeed $\bar{\tilde\Pi_{\mathrm{id},++}} = \tilde\Pi_{\mathrm{id},++},\quad \bar{\tilde\Pi_{\mathrm{id},--}} = \tilde\Pi_{\mathrm{id},--}$ because the coefficients of $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ are real, while $j^* = -j$ gives

$$
\tilde\Pi_{\mathrm{id},++}^* = \tilde\Pi_{\mathrm{id},--}, \qquad \tilde\Pi_{\mathrm{id},--}^* = \tilde\Pi_{\mathrm{id},++}.
$$

Consequently

$$
\tilde\Pi_{\mathrm{id},++}^{*} = \tilde\Pi_{\mathrm{id},--}, \qquad \tilde\Pi_{\mathrm{id},--}^{*} = \tilde\Pi_{\mathrm{id},++}, \qquad \tilde\Pi_{\mathrm{id},++}^\flat = -\tilde\Pi_{\mathrm{id},--}, \qquad \tilde\Pi_{\mathrm{id},--}^\flat = -\tilde\Pi_{\mathrm{id},++},
$$

so the Hermitian and anti-Hermitian conjugations swap the two idempotents (up to sign). The idempotents $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ are therefore **not** Hermitian: $\tilde\Pi_{\mathrm{id},++}^{*} = \tilde\Pi_{\mathrm{id},--} \neq \tilde\Pi_{\mathrm{id},++}$, and likewise with the two exchanged.

## The Classification of the Idempotents

**Theorem.** The solutions of $p^2=p$ in $\mathbb{B}_{\mathrm{spl}}$ are exactly $0$, $\tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},--}$ and $1$; the potency idempotents are the two middle ones. There are no others.

**Proof.** Write an idempotent in the idempotent basis as $\tilde Q_{\mathrm{id}} = \tilde\pi_{\mathrm{id},++} \tilde\Pi_{\mathrm{id},++} + \tilde\pi_{\mathrm{id},--} \tilde\Pi_{\mathrm{id},--}$ with $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--} = \tilde Q_{\mathrm{id}} \tilde\Pi_{\mathrm{id},++} \in \mathbb{H},\quad \tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--} = \tilde Q_{\mathrm{id}} \tilde\Pi_{\mathrm{id},--} \in \mathbb{H}$. Since $\tilde\Pi_{\mathrm{id},++}^2 = \tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},--}^2 = \tilde\Pi_{\mathrm{id},--}$ and $\tilde\Pi_{\mathrm{id},++} \tilde\Pi_{\mathrm{id},--} = 0$, the square is

$$
\tilde Q_{\mathrm{id}}^2 = \tilde\pi_{\mathrm{id},++}^2 \tilde\Pi_{\mathrm{id},++} + \tilde\pi_{\mathrm{id},--}^2 \tilde\Pi_{\mathrm{id},--}.
$$

Hence $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$ is equivalent to the pair of equations $\tilde\pi_{\mathrm{id},++}^2 = \tilde\pi_{\mathrm{id},++}$ and $\tilde\pi_{\mathrm{id},--}^2 = \tilde\pi_{\mathrm{id},--}$ in the quaternion algebra $\mathbb{H}$. Each $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$ is therefore a solution of the idempotent equation in $\mathbb{H}$.

The quaternion algebra is a division algebra, so the only solutions of $x^2=x$ are the scalars $0$ and $1$: if $\tilde q_{\mathrm{id}} = a + \vec v$ with $a \in \mathbb{R}$ and $\vec v$ pure, then $\tilde q_{\mathrm{id}}^2 = \tilde q_{\mathrm{id}}$ gives $2a\vec v = \vec v$ and $a^2 - |\vec v|^2 = a$; if $\vec v = 0$ then $a^2 = a$, so $a \in \{0, 1\}$; if $\vec v \neq 0$ then $a = 1/2$ and then $|\vec v|^2 = -1/4$, which is impossible. Hence $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--} \in \{0, 1\}$, and the four combinations give

$$
\boxed{\;
\tilde Q_{\mathrm{id}} = 0, \qquad \tilde Q_{\mathrm{id}} = \tilde\Pi_{\mathrm{id},++}, \qquad \tilde Q_{\mathrm{id}} = \tilde\Pi_{\mathrm{id},--}, \qquad \tilde Q_{\mathrm{id}} = \tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = 1
\;}.
$$

These four satisfy the equation, and there are no others; the potency idempotents are the two middle ones.

**Corollary.** Every solution of $p^2=p$ in $\mathbb{B}_{\mathrm{spl}}$ is central and lies in the split complex subspace $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}$. The solution set is $\{0, \tilde\Pi_{\mathrm{id},++}, \tilde\Pi_{\mathrm{id},--}, 1\}$, a discrete set of four points, of which the two middle ones are the potency idempotents.

**Proof.** The four solutions of $p^2=p$ are real combinations of $1$ and $j$, hence lie in the centre $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}$.

A nonzero potency idempotent is primitive exactly when it cannot be written as a sum of two nonzero orthogonal potency idempotents. The two potency idempotents $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are orthogonal, and neither decomposes into two nonzero orthogonal potency idempotents; hence both are **primitive**. The scalars $0$ and $1$ are excluded from the potency class. Thus $\{\tilde\Pi_{\mathrm{id},++}, \tilde\Pi_{\mathrm{id},--}\}$ is a complete family of primitive orthogonal idempotents, and it is the only one.

## The Absence of a Bijection With the Roots of Minus One

In the biquaternion algebra $\mathbb{B}$, the idempotents are in bijection with the roots of $-1$: every idempotent has the form $\tfrac{1}{2}(e_t + \tilde{Ζ} i)$ for a unique root $\tilde{Ζ}$ of $-1$, and the root set is large. That correspondence **fails completely** in $\mathbb{B}_{\mathrm{spl}}$, and the failure is quantitative.

**Theorem.** The roots of $-1$ in $\mathbb{B}_{\mathrm{spl}}$ form the set

$$
\boxed{\;
\{\tilde{Ζ} = \mu_+ \tilde\Pi_{\mathrm{id},++} + \mu_- \tilde\Pi_{\mathrm{id},--} : \mu_\pm \text{ unit pure real quaternions}\}
\;},
$$

a set of real dimension $4$, parametrised by a pair of unit pure real quaternions. That the set is the topological product $S^2 \times S^2$, and its manifold structure, are established in *Split-Biquaternion Analysis*. The idempotents of $\mathbb{B}_{\mathrm{spl}}$ number $4$. Hence there is no bijection between the two sets.

**Proof.** The classification of the roots of $-1$ is the content of *Split-Biquaternion Roots of Minus One*: the equation $\tilde{Ζ}^2 = -1$, written in the idempotent basis as $\zeta_+^2 \tilde\Pi_{\mathrm{id},++} + \zeta_-^2 \tilde\Pi_{\mathrm{id},--} = -\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}$, is equivalent to $\zeta_\pm^2 = -1$ in $\mathbb{H}$, whose solutions are the unit pure real quaternions, a two-sphere. The product is two-dimensional over each of the two components, so the root set has real dimension $2 + 2 = 4$. Since the idempotent set is the four-point set of the previous section, no bijection exists.

The reason for the failure is the same rigidity that produced the classification theorem. In $\mathbb{B}$ the construction $\tilde Q_{\mathrm{id}} = \tfrac{1}{2} e_t \pm \tfrac{1}{2} \tilde{Ζ} i$ turns a root $\tilde{Ζ}$ of $-1$ into an idempotent because the central unit $i$ is available to convert the vector part into a scalar direction. In $\mathbb{B}_{\mathrm{spl}}$ there is no central scalar imaginary — the only central units are $1$ and $j$, with $j^2 = +1$ — and the obstruction $|\vec v|^2 = -1/4$ in the proof above is unavailable. The idempotents of $\mathbb{B}_{\mathrm{spl}}$ are therefore confined to the centre, and they cannot be parametrised by the roots of $-1$.

## Idempotents and Direct Sum Decompositions

An idempotent $\tilde Q_{\mathrm{id}}$ satisfies $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$, and its **complement** $1 - \tilde Q_{\mathrm{id}}$ is again an idempotent with

$$
\tilde Q_{\mathrm{id}}(1 - \tilde Q_{\mathrm{id}}) = \tilde Q_{\mathrm{id}} - \tilde Q_{\mathrm{id}}^2 = 0.
$$

Because every idempotent of $\mathbb{B}_{\mathrm{spl}}$ is central, the pair $\{\tilde Q_{\mathrm{id}}, 1 - \tilde Q_{\mathrm{id}}\}$ gives a direct sum decomposition of the algebra as a **two-sided** decomposition:

$$
\mathbb{B}_{\mathrm{spl}} = \mathbb{B}_{\mathrm{spl}} \tilde Q_{\mathrm{id}} \oplus \mathbb{B}_{\mathrm{spl}}(1 - \tilde Q_{\mathrm{id}}) = \tilde Q_{\mathrm{id}} \mathbb{B}_{\mathrm{spl}} \oplus (1 - \tilde Q_{\mathrm{id}}) \mathbb{B}_{\mathrm{spl}},
$$

and the two summands are ideals. This is the algebraic content of the idempotent decomposition: the idempotent selects one summand, its complement the other, and the algebra splits into the image of one and the image of the other. The decomposition attached to $\tilde Q_{\mathrm{id}} = \tilde\Pi_{\mathrm{id},++}$ is the idempotent decomposition

$$
\boxed{\;
\mathbb{B}_{\mathrm{spl}} = \mathbb{H} \tilde\Pi_{\mathrm{id},++} \oplus \mathbb{H} \tilde\Pi_{\mathrm{id},--}
\;},
$$

with $\mathbb{H} \tilde\Pi_{\mathrm{id},++} = \mathbb{B}_{\mathrm{spl}} \tilde\Pi_{\mathrm{id},++}$ and $\mathbb{H} \tilde\Pi_{\mathrm{id},--} = \mathbb{B}_{\mathrm{spl}} \tilde\Pi_{\mathrm{id},--}$.

A **Hermitian idempotent** is one satisfying $\tilde Q_{\mathrm{id}}^{*} = \tilde Q_{\mathrm{id}}$; in $\mathbb{B}$ these are the idempotents orthogonal with respect to the Hermitian form and the ones that occur in the spectral decomposition of a Hermitian element. In $\mathbb{B}_{\mathrm{spl}}$ there is no nontrivial Hermitian idempotent: the calculation $\tilde\Pi_{\mathrm{id},++}^{*} = \tilde\Pi_{\mathrm{id},--}$ of the second section shows that the two nontrivial idempotents are interchanged by ${}^{*}$, and neither is fixed. The idempotent decomposition of $\mathbb{B}_{\mathrm{spl}}$ is therefore a decomposition into two ideals that are exchanged by the Hermitian conjugation, not a decomposition into Hermitian idempotents.

## Idempotents and the Zero Divisors

A nontrivial idempotent is a zero divisor, because

$$
\tilde\Pi_{\mathrm{id},++} (1 - \tilde\Pi_{\mathrm{id},++}) = \tilde\Pi_{\mathrm{id},++} \tilde\Pi_{\mathrm{id},--} = 0,
$$

and both factors are nonzero. Explicitly, the annihilator of $\tilde\Pi_{\mathrm{id},++}$ contains $\tilde\Pi_{\mathrm{id},--}$, and the annihilator of $\tilde\Pi_{\mathrm{id},--}$ contains $\tilde\Pi_{\mathrm{id},++}$; since $\mathbb{B}_{\mathrm{spl}} = \mathbb{H} \tilde\Pi_{\mathrm{id},++} \oplus \mathbb{H} \tilde\Pi_{\mathrm{id},--}$, the two annihilators are exactly

$$
\mathrm{Ann}(\tilde\Pi_{\mathrm{id},++}) = \mathbb{H} \tilde\Pi_{\mathrm{id},--}, \qquad \mathrm{Ann}(\tilde\Pi_{\mathrm{id},--}) = \mathbb{H} \tilde\Pi_{\mathrm{id},++},
$$

each of real dimension $4$. The idempotents are therefore the two most symmetric members of the zero divisor set: the zero divisors of $\mathbb{B}_{\mathrm{spl}}$ are precisely the elements with a vanishing idempotent component, $\tilde{Q}_+ = 0$ or $\tilde{Q}_- = 0$, that is, the union $\mathbb{H} \tilde\Pi_{\mathrm{id},--} \cup \mathbb{H} \tilde\Pi_{\mathrm{id},++}$ with the origin deleted.

This is a different situation from the biquaternion case. In $\mathbb{B}$ every non-pure zero divisor is a complex multiple of an idempotent, so the idempotents in a sense parametrise the zero divisors. In $\mathbb{B}_{\mathrm{spl}}$ the zero divisor set is the union of two four-dimensional real subspaces, while the idempotents are only four points: almost no zero divisor is a scalar multiple of an idempotent. The classification and the structure of the zero divisor set are the subject of *Split-Biquaternion Zero Divisors*.

## Idempotents and the Minimal Left Ideals

Because $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are central, the left ideal generated by $\tilde\Pi_{\mathrm{id},++}$ coincides with the two-sided ideal it generates:

$$
\mathbb{B}_{\mathrm{spl}} \tilde\Pi_{\mathrm{id},++} = \tilde\Pi_{\mathrm{id},++} \mathbb{B}_{\mathrm{spl}} = \tilde\Pi_{\mathrm{id},++} \mathbb{B}_{\mathrm{spl}} \tilde\Pi_{\mathrm{id},++} = \mathbb{H} \tilde\Pi_{\mathrm{id},++}.
$$

**Proposition.** The ideals $\mathbb{H} \tilde\Pi_{\mathrm{id},++}$ and $\mathbb{H} \tilde\Pi_{\mathrm{id},--}$ satisfy $\mathbb{B}_{\mathrm{spl}} = \mathbb{H} \tilde\Pi_{\mathrm{id},++} \oplus \mathbb{H} \tilde\Pi_{\mathrm{id},--}$, each has real dimension $4$, and each is a minimal left ideal; moreover $\tilde\Pi_{\mathrm{id},++} \mathbb{B}_{\mathrm{spl}} \tilde\Pi_{\mathrm{id},++} = \mathbb{H} \tilde\Pi_{\mathrm{id},++} \cong \mathbb{H},\quad \tilde\Pi_{\mathrm{id},--} \mathbb{B}_{\mathrm{spl}} \tilde\Pi_{\mathrm{id},--} = \mathbb{H} \tilde\Pi_{\mathrm{id},--} \cong \mathbb{H}$ as a ring.

**Proof.** Every $\tilde{Q}$ satisfies $\tilde{Q} = \tilde{Q}(\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}) = \tilde{Q} \tilde\Pi_{\mathrm{id},++} + \tilde{Q} \tilde\Pi_{\mathrm{id},--}$, and the intersection is zero: if $\tilde{Q} \tilde\Pi_{\mathrm{id},++} = \tilde Q_1 \tilde\Pi_{\mathrm{id},--}$, then multiplying on the right by $\tilde\Pi_{\mathrm{id},++}$ gives $\tilde{Q} \tilde\Pi_{\mathrm{id},++} = 0$. In the idempotent basis $\tilde{Q} \tilde\Pi_{\mathrm{id},++} = \tilde{Q}_+ \tilde\Pi_{\mathrm{id},++}$ with $\tilde{Q}_+ \in \mathbb{H}$, so $\mathbb{H} \tilde\Pi_{\mathrm{id},++}$ is the image of the projection $\tilde{Q} \mapsto \tilde{Q}_+ \tilde\Pi_{\mathrm{id},++}$, a real vector space of dimension $4$; the same holds for $\tilde\Pi_{\mathrm{id},--}$, and $4 + 4 = 8$ accounts for the whole algebra. For minimality, the map $\mathbb{B}_{\mathrm{spl}} \to \mathbb{H} \tilde\Pi_{\mathrm{id},++}$, $\tilde{Q} \mapsto \tilde{Q} \tilde\Pi_{\mathrm{id},++}$, is onto with kernel $\mathbb{H} \tilde\Pi_{\mathrm{id},--}$; any nonzero left ideal contained in $\mathbb{H} \tilde\Pi_{\mathrm{id},++}$ therefore has a preimage that is a left ideal strictly containing $\mathbb{H} \tilde\Pi_{\mathrm{id},--}$, and since the quotient $\mathbb{B}_{\mathrm{spl}} / \mathbb{H} \tilde\Pi_{\mathrm{id},--} \cong \mathbb{H}$ is a division algebra, that ideal must be all of $\mathbb{H} \tilde\Pi_{\mathrm{id},++}$. Equivalently, $\tilde\Pi_{\mathrm{id},++} \mathbb{B}_{\mathrm{spl}} \tilde\Pi_{\mathrm{id},++} = \mathbb{H} \tilde\Pi_{\mathrm{id},++} \cong \mathbb{H}$ is a division ring, so $\tilde\Pi_{\mathrm{id},++}$ is primitive.

The counterpart statement in the biquaternion algebra is different in kind. There the standard idempotents $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(e_t + i\vec e_z)$ and $\tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(e_t - i\vec e_z)$ are **not** central, the ideals $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ and $\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ are minimal **left** ideals only, and each is isomorphic to $\mathbb{C}^2$; the element $i\vec e_z$ is a root of $+1$, $(i\vec e_z)^2 = e_t$, and the two idempotents $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are its associated idempotents. Here centrality upgrades the left ideals to two-sided ideals and replaces $\mathbb{C}^2$ by the division algebra $\mathbb{H}$. The ideals themselves, their lattice, the distinction between the two summands, and the Peirce decomposition associated with them are developed in *Split-Biquaternion Ideals and Peirce Decomposition*.

## The Dimension of the Set of Idempotents

The solution set of $p^2=p$ in $\mathbb{B}_{\mathrm{spl}}$ is the four-point set $\{0, \tilde\Pi_{\mathrm{id},++}, \tilde\Pi_{\mathrm{id},--}, 1\}$, of real dimension $0$, of which two points are potency idempotents. It is a discrete subset of the centre $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}$, whose real dimension is $2$; the four points are its extremal points, and they are exactly the solutions of $p^2=p$ in the two-dimensional algebra $\mathbb{C}_{\mathrm{spl}} \cong \mathbb{R} \oplus \mathbb{R}$.

This is the sharpest form of the rigidity noted in the introduction. In $\mathbb{B}$ the non-trivial idempotents form a real four-dimensional manifold whose two-dimensional real locus is the sphere of Hermitian idempotents, inherited from the real roots of $-1$; in $\mathbb{B}_{\mathrm{spl}}$ the corresponding set has collapsed to two isolated points. The collapse is a consequence of the classification theorem: because the algebra is a product of two division algebras, its solution set of $p^2=p$ is finite, and its potency idempotents are the two middle points.

## Summary

A solution of the idempotent equation in $\mathbb{B}_{\mathrm{spl}}$ is an element $\tilde Q_{\mathrm{id}}$ with $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$; the potency idempotents are the two middle solutions. The algebra has the two nontrivial idempotents

$$
\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j), \qquad \tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j), \qquad \tilde\Pi_{\mathrm{id},++} \tilde\Pi_{\mathrm{id},--} = 0, \qquad \tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = 1,
$$

which are central, lie in the split complex centre $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}$, and give the idempotent decomposition $\mathbb{B}_{\mathrm{spl}} = \mathbb{H} \tilde\Pi_{\mathrm{id},++} \oplus \mathbb{H} \tilde\Pi_{\mathrm{id},--}$ into two minimal left ideals, each isomorphic to the quaternion division algebra $\mathbb{H}$.

There are exactly four solutions of $p^2=p$, namely $0, \tilde\Pi_{\mathrm{id},++}, \tilde\Pi_{\mathrm{id},--}, 1$, and all of them are central; equivalently, $\mathbb{B}_{\mathrm{spl}} \cong \mathbb{H} \oplus \mathbb{H}$ is a product of two division algebras, and a product of two division algebras has a four-point solution set, of which two points are potency idempotents. The potency idempotents $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are primitive and orthogonal, and they are the only primitive potency idempotents. Because there is no bijection with the roots of $-1$ — that set is $S^2 \times S^2$, of dimension $4$ — the biquaternion correspondence between idempotents and roots of $-1$ does not transfer, and the potency idempotents are confined to the centre. The Hermitian conjugation interchanges $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$, so no nontrivial idempotent is Hermitian and the idempotent decomposition is not a decomposition into Hermitian idempotents. Each nontrivial idempotent is a zero divisor, with annihilator the complementary ideal: $\mathrm{Ann}(\tilde\Pi_{\mathrm{id},++}) = \mathbb{H} \tilde\Pi_{\mathrm{id},--}$ and $\mathrm{Ann}(\tilde\Pi_{\mathrm{id},--}) = \mathbb{H} \tilde\Pi_{\mathrm{id},++}$, each of real dimension $4$; the zero divisors themselves form the union of the two ideals, and are treated in *Split-Biquaternion Zero Divisors*.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q_{\mathrm{id}}$; $e, f$ | Solutions of $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$; generic idempotents of an arbitrary algebra |
| $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j)$, $\tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j)$ | The two nontrivial idempotents, $\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = 1$ |
| $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}} \otimes_{\mathbb{R}} \mathbb{H}$ | Split biquaternion algebra, $\cong \mathbb{H} \oplus \mathbb{H}$ |
| $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}$ | Centre, the split complex subspace; contains every solution of $p^2=p$ |
| $\mathbb{H} \tilde\Pi_{\mathrm{id},++}, \mathbb{H} \tilde\Pi_{\mathrm{id},--}$ | The two minimal left (and two-sided) ideals, each $\cong \mathbb{H}$ |
| $\tilde\Pi_{\mathrm{id},++}^{*} = \tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},--}^{*} = \tilde\Pi_{\mathrm{id},++}$ | The Hermitian conjugation exchanges the two potency idempotents |
| $\mathrm{Ann}(\tilde\Pi_{\mathrm{id},++}) = \mathbb{H} \tilde\Pi_{\mathrm{id},--}$, $\mathrm{Ann}(\tilde\Pi_{\mathrm{id},--}) = \mathbb{H} \tilde\Pi_{\mathrm{id},++}$ | Annihilator of an idempotent |
| $\tilde{Ζ}$, $\mu_\pm$ | Root of $-1$; unit pure real quaternion components |
| $S^2 \times S^2$ | The topological product form of the root set, established in *Split-Biquaternion Analysis* |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ | Split-Biquaternion norm, named only; the subject of *Split-Biquaternion Norm and Invertibility* |

## Further Reading

- William Kingdon Clifford, "Preliminary Sketch of Biquaternions" (1873), for the first systematic treatment of biquaternions and their relatives.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for idempotents and minimal left ideals in Clifford algebras.
- J. P. Ward, *Quaternions and Cayley Numbers: Algebra and Applications* (Kluwer, 1997), for the algebraic structure of the split biquaternions and their idempotents.
- Richard S. Pierce, *Associative Algebras* (Springer, 1982), for idempotents, primitivity and the Peirce decomposition in semisimple algebras.
