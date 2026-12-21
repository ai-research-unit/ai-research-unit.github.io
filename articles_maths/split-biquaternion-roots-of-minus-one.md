
# __Split-Biquaternion Roots of Minus One__

## Introduction

This article determines the roots of $-1$ in the split biquaternion algebra $\mathbb{B}_{\mathrm{spl}}$, that is, the elements $\tilde{Ζ} \in \mathbb{B}_{\mathrm{spl}}$ satisfying

$$
\tilde{Ζ}^2 = -1.
$$

It follows the article on split biquaternion zero divisors, where the structure of the algebra and its zero divisors are established, and it uses the idempotent decomposition of the algebra into two copies of the quaternion algebra.

The treatment is mathematically honest: every claim is either proved or stated as a definition. No physics is invoked. No examples are given. The quaternion algebra $\mathbb{H}$ is assumed from the article on quaternion algebra. The split complex algebra $\mathbb{C}_{\mathrm{spl}}$ is assumed from the article on split complex algebra, together with its idempotents $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j)$ and $\tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j)$. The split biquaternion algebra $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}} \otimes_{\mathbb{R}} \mathbb{H}$ is assumed from the preceding articles, together with its four conjugations, its four fixed-point subspaces, and its idempotent decomposition.

Throughout, a split biquaternion is written

$$
\tilde{Q} = Q_t e_t + Q_x \vec e_x + Q_y \vec e_y + Q_z \vec e_z, \qquad Q_\mu = q_\mu + j q'_\mu, \quad q_\mu, q'_\mu \in \mathbb{R}.
$$

The quaternion conjugate is $\tilde{Q}^{\natural} = Q_t e_t - \vec Q$, where $\vec Q = Q_x \vec e_x + Q_y \vec e_y + Q_z \vec e_z$. The split complex conjugate is $\bar{\tilde{Q}} = \bar{Q_t} e_t + \bar{\vec Q}$, where $Q_{\bar{\mu}} = q_\mu - j q'_\mu$. The Hermitian conjugate is $\tilde{Q}^{*} = \overline{\tilde{Q}^{\natural}}$, and the anti-Hermitian conjugate is $\tilde{Q}^\flat = -\tilde{Q}^{*}$.

The idempotents of the split complex algebra are $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j)$ and $\tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j)$. The idempotent decomposition of a split biquaternion is

$$
\tilde{Q} = \tilde{Q}_+ \tilde\Pi_{\mathrm{id},++} + \tilde{Q}_- \tilde\Pi_{\mathrm{id},--},
$$

with $\tilde{Q}_+ = \tilde{Q} \tilde\Pi_{\mathrm{id},++} \in \mathbb{H},\quad \tilde{Q}_- = \tilde{Q} \tilde\Pi_{\mathrm{id},--} \in \mathbb{H}$ ordinary quaternions.

## The Problem

### Statement

A **root of $-1$** in $\mathbb{B}_{\mathrm{spl}}$ is an element $\tilde{Ζ} \in \mathbb{B}_{\mathrm{spl}}$ satisfying

$$
\tilde{Ζ}^2 = -1.
$$

The problem is to find all such elements.

### Reduction to the Idempotent Components

In the idempotent basis, the square of $\tilde{Ζ} = \zeta_+ \tilde\Pi_{\mathrm{id},++} + \zeta_- \tilde\Pi_{\mathrm{id},--}$ is

$$
\tilde{Ζ}^2 = \zeta_+^2 \tilde\Pi_{\mathrm{id},++} + \zeta_-^2 \tilde\Pi_{\mathrm{id},--},
$$

because the idempotents satisfy $\tilde\Pi_{\mathrm{id},++}^2 = \tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},--}^2 = \tilde\Pi_{\mathrm{id},--}$, and $\tilde\Pi_{\mathrm{id},++} \tilde\Pi_{\mathrm{id},--} = \tilde\Pi_{\mathrm{id},--} \tilde\Pi_{\mathrm{id},++} = 0$.

The equation $\tilde{Ζ}^2 = -1$ is therefore equivalent to the pair of equations

$$
\zeta_+^2 = -1, \qquad \zeta_-^2 = -1,
$$

where $\zeta_\pm \in \mathbb{H}$ are ordinary quaternions, and $-1$ is understood as $-e_t = -1_{\mathbb{H}}$ in each copy of $\mathbb{H}$.

So the roots of $-1$ in $\mathbb{B}_{\mathrm{spl}}$ are exactly the pairs $(\zeta_+, \zeta_-)$ where $\zeta_+$ and $\zeta_-$ are roots of $-1$ in the quaternion algebra $\mathbb{H}$.

### Reduction to the Quaternion Case

The problem therefore reduces to the problem of finding the roots of $-1$ in $\mathbb{H}$, which is a solved problem: the roots of $-1$ in $\mathbb{H}$ are exactly the unit pure quaternions, i.e., the elements $\mu \in \mathbb{H}$ with $\mu^2 = -1$ and $\mu \in \mathbb{R}^3_{\mathbb{H}}$.

So the roots of $-1$ in $\mathbb{B}_{\mathrm{spl}}$ are the elements

$$
\tilde{Ζ} = \mu_+ \tilde\Pi_{\mathrm{id},++} + \mu_- \tilde\Pi_{\mathrm{id},--},
$$

where $\mu_+, \mu_- \in \mathbb{H}$ are unit pure real quaternions.

## The Classification

### Statement

**Theorem.** The roots of $-1$ in $\mathbb{B}_{\mathrm{spl}}$ are exactly the elements of the form

$$
\boxed{\;
\tilde{Ζ} = \mu_+ \tilde\Pi_{\mathrm{id},++} + \mu_- \tilde\Pi_{\mathrm{id},--}
\;},
$$

where $\mu_+$ and $\mu_-$ are unit pure real quaternions. Equivalently, in the standard basis,

$$
\boxed{\;
\tilde{Ζ} = \frac{1}{2}(\mu_+ + \mu_-) + \frac{j}{2}(\mu_+ - \mu_-)
\;},
$$

with $\mu_\pm$ unit pure real quaternions.

There are no other roots of $-1$ in $\mathbb{B}_{\mathrm{spl}}$.

### Proof

**Step 1: Reduction.** As shown above, the equation $\tilde{Ζ}^2 = -1$ is equivalent to the pair of equations $\zeta_+^2 = -1$ and $\zeta_-^2 = -1$, where $\zeta_\pm \in \mathbb{H}$ are the idempotent components of $\tilde{Ζ}$.

**Step 2: Quaternion roots.** The roots of $-1$ in $\mathbb{H}$ are exactly the unit pure real quaternions. This is the standard result: $\mu^2 = -1$ with $\mu \in \mathbb{H}$ implies $\mu$ is pure and $\langle \mu\rangle_{\natural} = 1$: writing $\mu = a + v$ with $a$ real and $v$ a vector, the vector part of $\mu^2$ is $2av$, which must vanish, so $a = 0$ or $v = 0$; the case $v = 0$ gives $\mu^2 = a^2 \geq 0 \neq -1$, leaving $a = 0$, and then $\mu^2 = -\langle v\rangle_{\natural} = -1$ gives $\langle v\rangle_{\natural} = 1$.

**Step 3: Combination.** Any pair $(\mu_+, \mu_-)$ of unit pure real quaternions gives a root $\tilde{Ζ} = \mu_+ \tilde\Pi_{\mathrm{id},++} + \mu_- \tilde\Pi_{\mathrm{id},--}$. Conversely, every root arises this way.

### The Scalar Part

A root $\tilde{Ζ}$ of $-1$ in $\mathbb{B}_{\mathrm{spl}}$ has the form

$$
\tilde{Ζ} = \frac{1}{2}(\mu_+ + \mu_-) + \frac{j}{2}(\mu_+ - \mu_-).
$$

The scalar part of $\tilde{Ζ}$ (with respect to the quaternion basis) is the split complex number

$$
\zeta_t = \frac{1}{2}(\mu_+ + \mu_-),
$$

which is a real quaternion in general. The vector part is

$$
\boldsymbol{\tilde{Ζ}} = \frac{j}{2}(\mu_+ - \mu_-),
$$

which is a purely split-imaginary quaternion.

So a root of $-1$ in $\mathbb{B}_{\mathrm{spl}}$ is an element with:
- A scalar part that is a real quaternion (not necessarily a real number).
- A vector part that is purely split-imaginary.

This is different from the biquaternion case, where the roots of $-1$ are pure (zero scalar part) or scalar (the scalar imaginary $i$).

### The Pure Roots

A root $\tilde{Ζ}$ of $-1$ is **pure** if its scalar part vanishes:

$$
\mu_+ + \mu_- = 0, \quad \text{i.e.,} \quad \mu_- = -\mu_+.
$$

In this case, the root is

$$
\tilde{Ζ} = \mu_+ \tilde\Pi_{\mathrm{id},++} - \mu_+ \tilde\Pi_{\mathrm{id},--} = \mu_+ (\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}) = \mu_+ j.
$$

So the pure roots of $-1$ are exactly the elements of the form $\mu j$ with $\mu \in \mathbb{H}$ a unit pure real quaternion. This is a two-dimensional family, parametrized by the level set $N = 1$ in $\mathbb{R}^3$.

### The Scalar Roots

A root $\tilde{Ζ}$ of $-1$ is **scalar** if its vector part vanishes:

$$
\mu_+ - \mu_- = 0, \quad \text{i.e.,} \quad \mu_- = \mu_+.
$$

In this case, the root is

$$
\tilde{Ζ} = \mu_+ \tilde\Pi_{\mathrm{id},++} + \mu_+ \tilde\Pi_{\mathrm{id},--} = \mu_+ (\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}) = \mu_+.
$$

So the scalar roots of $-1$ are exactly the unit pure real quaternions $\mu \in \mathbb{H}$. This is a two-dimensional family.

But wait: the scalar roots of $-1$ in $\mathbb{B}_{\mathrm{spl}}$ are the elements $\tilde{Ζ} = \mu$ with $\mu^2 = -1$ in $\mathbb{H}$. These are the quaternion roots of $-1$ embedded in $\mathbb{B}_{\mathrm{spl}}$. They are not the "scalar imaginary" $i$ of the biquaternion case; there is no single scalar root, because the split complex algebra $\mathbb{C}_{\mathrm{spl}}$ has no square root of $-1$.

So the scalar roots of $-1$ in $\mathbb{B}_{\mathrm{spl}}$ form a two-dimensional family, and the pure roots form another two-dimensional family. The general root is a combination of the two, parametrized by a pair of unit pure real quaternions, which is a four-dimensional family.

### Dimension of the Root Set

The root set is parametrized by a pair of unit pure real quaternions $\mu_+, \mu_-$, each of which has $N = 1$. So the root set has real dimension $2 + 2 = 4$.

This is a four-dimensional real algebraic subset of the eight-dimensional algebra $\mathbb{B}_{\mathrm{spl}}$; its manifold structure is established in *Split-Biquaternion Analysis*.

### Comparison with the Biquaternion Case

In the biquaternion algebra $\mathbb{B}$, the roots of $-1$ are:
- The trivial root $\pm i$ (two points).
- The real roots $\pm \mu$ with $\mu$ a unit pure real quaternion (a two-dimensional family, the level set $N = 1$, which is invariant under $\mu \mapsto -\mu$).
- The non-trivial roots $b\mu + d\nu i$ with $\mu \perp \nu$ and $b^2 - d^2 = 1$ (a four-dimensional family).

The biquaternion root set has a much richer structure, with degenerate roots, real roots, and non-trivial roots. The split biquaternion root set is simpler: it is the product of two copies of the quaternion root set, i.e., a pair of unit pure real quaternions.

The reason for the difference is that the split complex algebra $\mathbb{C}_{\mathrm{spl}}$ has no square root of $-1$, so there is no "scalar imaginary" root. In the biquaternion case, the scalar imaginary $i$ is a root of $-1$, and it generates the non-trivial roots by combination with the quaternion roots. In the split biquaternion case, there is no such scalar root, and the root set is simply the product of two quaternion root sets.

## The Relation to the Idempotents

### The Idempotents of $\mathbb{B}_{\mathrm{spl}}$

The idempotents of $\mathbb{B}_{\mathrm{spl}}$ are the elements $\tilde Q$ with $\tilde Q^2 = \tilde Q$. In the idempotent basis, an element $\tilde Q = \tilde Q_+ \tilde\Pi_{\mathrm{id},++} + \tilde Q_- \tilde\Pi_{\mathrm{id},--}$ is idempotent if and only if

$$
\tilde Q_+^2 = \tilde Q_+, \qquad \tilde Q_-^2 = \tilde Q_-.
$$

In the quaternion algebra $\mathbb{H}$, the idempotents are only $0$ and $1$. So the idempotents of $\mathbb{B}_{\mathrm{spl}}$ are the four elements

$$
\boxed{\;
0, \qquad \tilde\Pi_{\mathrm{id},++}, \qquad \tilde\Pi_{\mathrm{id},--}, \qquad \tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = 1
\;}.
$$

These are the only potency idempotents. The two nontrivial idempotents $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are the ones associated with the two components.

### The Relation Between Roots and Idempotents

In the biquaternion case, the roots of $-1$ are related to the idempotents by the formula

$$
\tilde Q_{\mathrm{id}} = \tfrac{1}{2} e_t \pm \tfrac{1}{2} \tilde{Ζ} i,
$$

where $\tilde{Ζ}$ is a root of $-1$ and $i$ is the scalar imaginary. This formula gives all the idempotents of the biquaternion algebra.

In the split biquaternion case, the idempotents are the fixed elements $0, \tilde\Pi_{\mathrm{id},++}, \tilde\Pi_{\mathrm{id},--}, 1$, and they are not obtained from the roots of $-1$ by a similar formula. The reason is that the split complex algebra has no scalar imaginary, so there is no element to multiply the root by to obtain an idempotent.

The relation between the roots of $-1$ and the idempotents is therefore different in the two cases:
- In $\mathbb{B}$, the roots of $-1$ generate the idempotents.
- In $\mathbb{B}_{\mathrm{spl}}$, the roots of $-1$ and the idempotents are independent structures.

This is a reflection of the fact that the biquaternion algebra is simple (and its idempotents come from the roots of $-1$), while the split biquaternion algebra is semisimple (and its idempotents come from the split complex algebra).

## The Relation to the Zero Divisors

### The Roots Are Not Zero Divisors

A root $\tilde{Ζ}$ of $-1$ satisfies $\tilde{Ζ}^2 = -1$. In the idempotent basis, $\tilde{Ζ} = \mu_+ \tilde\Pi_{\mathrm{id},++} + \mu_- \tilde\Pi_{\mathrm{id},--}$ with $\mu_\pm$ unit pure real quaternions. The idempotent components $\zeta_\pm = \mu_\pm$ are nonzero (they are unit quaternions). So $\tilde{Ζ}$ is invertible, not a zero divisor.

The inverse of $\tilde{Ζ}$ is $\tilde{Ζ}^{-1} = -\tilde{Ζ} = -\mu_+ \tilde\Pi_{\mathrm{id},++} - \mu_- \tilde\Pi_{\mathrm{id},--}$.

So the roots of $-1$ are invertible elements, and they lie in the group of invertibles ${\mathbb{B}_{\mathrm{spl}}}^\times$.

### The Idempotents Are Zero Divisors

The nontrivial idempotents $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are zero divisors: $\tilde\Pi_{\mathrm{id},++} \tilde\Pi_{\mathrm{id},--} = 0$ with both $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ nonzero. So the idempotents lie in the zero divisor set.

### The Cones

The roots of $-1$ form a four-dimensional real algebraic subset of $\mathbb{B}_{\mathrm{spl}}$. The idempotents form a finite set of four points. The relation between the two is not a map from roots to idempotents, as in the biquaternion case, but rather the two structures are independent.

## Comparison with the Biquaternion Case

| | $\mathbb{B}$ | $\mathbb{B}_{\mathrm{spl}}$ |
|---|---|---|
| Extra unit | $i$, $i^2 = -1$ | $j$, $j^2 = +1$ |
| Scalar roots of $-1$ | $\pm i$ | None |
| Quaternion roots of $-1$ | $\pm \mu$, $\mu$ unit pure real | $\mu$, $\mu$ unit pure real |
| Non-trivial roots | $b\mu + d\nu i$, $\mu \perp \nu$, $b^2 - d^2 = 1$ | None |
| Dimension of root set | 4 (non-trivial family) | 4 (product of two quaternion root sets) |
| Relation to idempotents | Roots generate idempotents | Independent |
| Idempotents | $\tfrac{1}{2} e_t \pm \tfrac{1}{2} \tilde{Ζ} i$ | $0, \tilde\Pi_{\mathrm{id},++}, \tilde\Pi_{\mathrm{id},--}, 1$ |

The key differences are:

1. **No scalar root.** The split biquaternion algebra has no scalar root of $-1$, because the split complex algebra has no square root of $-1$.
2. **No non-trivial roots.** The biquaternion algebra has a four-dimensional family of non-trivial roots, which arise from the combination of the scalar imaginary with the quaternion roots. The split biquaternion algebra has no such family, because there is no scalar imaginary.
3. **The root set is a product.** The split biquaternion root set is the product of two copies of the quaternion root set, parametrized by a pair of unit pure real quaternions. The biquaternion root set is more complicated, because the scalar imaginary interacts with the quaternion roots.
4. **The idempotents are different.** The idempotents of the split biquaternion algebra are the four elements $0, \tilde\Pi_{\mathrm{id},++}, \tilde\Pi_{\mathrm{id},--}, 1$, and they are not generated by the roots of $-1$. The idempotents of the biquaternion algebra are generated by the roots of $-1$ via the formula $\tfrac{1}{2} e_t \pm \tfrac{1}{2} \tilde{Ζ} i$.

## Summary

The roots of $-1$ in the split biquaternion algebra $\mathbb{B}_{\mathrm{spl}}$ are exactly the elements of the form

$$
\tilde{Ζ} = \mu_+ \tilde\Pi_{\mathrm{id},++} + \mu_- \tilde\Pi_{\mathrm{id},--},
$$

where $\mu_+$ and $\mu_-$ are unit pure real quaternions. Equivalently, in the standard basis,

$$
\tilde{Ζ} = \frac{1}{2}(\mu_+ + \mu_-) + \frac{j}{2}(\mu_+ - \mu_-).
$$

There are no other roots. The proof is by reduction to the idempotent components: the equation $\tilde{Ζ}^2 = -1$ is equivalent to the pair of equations $\zeta_+^2 = -1$ and $\zeta_-^2 = -1$, and the roots of $-1$ in the quaternion algebra are the unit pure real quaternions.

The root set is parametrized by a pair of unit pure real quaternions, i.e., by a pair of elements with $N = 1$. It therefore has real dimension four; that the root set is the topological product of two level sets $\{N = 1\}$, and its manifold structure, are established in *Split-Biquaternion Analysis*.

The pure roots (with vanishing scalar part) are the elements $\mu j$ with $\mu$ a unit pure real quaternion. The scalar roots (with vanishing vector part) are the unit pure real quaternions themselves. The general root is a combination of the two.

The roots of $-1$ are invertible and lie in the group of invertibles. They are not zero divisors. The relation to the idempotents is different from the biquaternion case: in the split biquaternion algebra, the idempotents are the fixed elements $0, \tilde\Pi_{\mathrm{id},++}, \tilde\Pi_{\mathrm{id},--}, 1$, and they are not generated by the roots of $-1$.

The split biquaternion root set is simpler than the biquaternion root set, because the split complex algebra has no square root of $-1$, so there is no scalar imaginary root and no non-trivial roots. The root set is the product of two copies of the quaternion root set, which is a clean and simple structure.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{spl}}$ | Split biquaternion algebra |
| $\tilde{Ζ}$ | Root of $-1$ |
| $\zeta_+ = \tilde{Ζ} \tilde\Pi_{\mathrm{id},++},\quad \zeta_- = \tilde{Ζ} \tilde\Pi_{\mathrm{id},--}$ | Idempotent components |
| $\mu, \mu_+, \mu_-$ | Unit pure real quaternions |
| $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j)$ | Positive idempotent |
| $\tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j)$ | Negative idempotent |
| $\{N = 1\}$ | The level set in $\mathbb{R}^3$ |

## Further Reading

- William Rowan Hamilton, *Lectures on Quaternions* (Hodges and Smith, Dublin, 1853), for the original formulation of quaternions.
- J. P. Ward, *Quaternions and Cayley Numbers: Algebra and Applications* (Kluwer, Dordrecht, 1997), for the algebraic structure of the split biquaternions.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the connection to Clifford algebras.
- John H. Conway and Derek A. Smith, *On Quaternions and Octonions* (A K Peters, 2003), for the classification of real algebras.
- F. Brackx, R. Delanghe, and F. Sommen, *Clifford Analysis* (Pitman, 1982), for the general Clifford analysis.
