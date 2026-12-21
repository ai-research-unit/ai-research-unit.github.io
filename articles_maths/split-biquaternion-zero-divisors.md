
# __Split-Biquaternion Zero Divisors__

## Introduction

This article studies the zero divisors of the split biquaternion algebra $\mathbb{B}_{\mathrm{spl}}$. It follows the article on split biquaternion norm and invertibility, which established the criterion for invertibility and the three-way classification of the elements of $\mathbb{B}_{\mathrm{spl}}$. The goal here is to characterize the zero divisors, to describe their structure, and to compare them with the zero divisors of the split complex algebra and of the biquaternion algebra.

The treatment is mathematically honest: every claim is either proved or stated as a definition. No physics is invoked. No examples are given. The quaternion algebra $\mathbb{H}$ is assumed from the article on quaternion algebra. The split complex algebra $\mathbb{C}_{\mathrm{spl}}$ is assumed from the article on split complex algebra, together with its idempotents $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j)$ and $\tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j)$ and the isomorphism $\mathbb{C}_{\mathrm{spl}} \cong \mathbb{R} \oplus \mathbb{R}$. The split biquaternion algebra $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}} \otimes_{\mathbb{R}} \mathbb{H}$ is assumed from the preceding articles, together with its four conjugations, its four fixed-point subspaces, and its three decompositions. The split-biquaternion norm, its idempotent-basis form, and the reduced norm are used from *Split-Biquaternion Norm and Invertibility*.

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

## Definition and Criterion

### Definition

A split biquaternion $\tilde{Q}_1$ is a **zero divisor** if it is **nonzero** and there exists a **nonzero** split biquaternion $\tilde{Q}_2$ such that

$$
\tilde{Q}_1 \bullet \tilde{Q}_2 = 0 \quad \text{or} \quad \tilde{Q}_2 \bullet \tilde{Q}_1 = 0.
$$

The requirement that both $\tilde{Q}_1$ and $\tilde{Q}_2$ be nonzero is essential. In particular, the element $\tilde{Q}_1 = 0$ is **not** a zero divisor, even though $0 \bullet \tilde{Q}_2 = 0$ for any $\tilde{Q}_2$.

### Criterion

**Theorem.** A nonzero split biquaternion $\tilde{Q}$ is a zero divisor if and only if at least one of its two idempotent components vanishes:

$$
\boxed{\;
\tilde{Q} \neq 0 \quad \text{and} \quad (\tilde{Q}_+ = 0 \ \text{or}\ \tilde{Q}_- = 0)
\;}.
$$

**Proof.** In the idempotent basis the product is $\tilde{Q}_1 \tilde{Q}_2 = \tilde{Q}_{1+} \tilde{Q}_{2+} \tilde\Pi_{\mathrm{id},++} + \tilde{Q}_{1-} \tilde{Q}_{2-} \tilde\Pi_{\mathrm{id},--}$, so $\tilde{Q}_1 \tilde{Q}_2 = 0$ if and only if $\tilde{Q}_{1+} \tilde{Q}_{2+} = 0$ and $\tilde{Q}_{1-} \tilde{Q}_{2-} = 0$. If $\tilde{Q}_{1+} = 0$ and $\tilde{Q}_1 \neq 0$, then $\tilde{Q}_{1-} \neq 0$, and $\tilde{Q}_2 = \tilde\Pi_{\mathrm{id},++} \neq 0$ satisfies $\tilde{Q}_1 \tilde{Q}_2 = 0$, so $\tilde{Q}_1$ is a zero divisor. Conversely, if $\tilde{Q}_1 \tilde{Q}_2 = 0$ with $\tilde{Q}_2 \neq 0$, then $\tilde{Q}_{2+} \neq 0$ or $\tilde{Q}_{2-} \neq 0$; in the first case $\tilde{Q}_{1+} \tilde{Q}_{2+} = 0$ with $\tilde{Q}_{2+} \neq 0$ forces $\tilde{Q}_{1+} = 0$, since $\mathbb{H}$ is a division algebra, and in the second case $\tilde{Q}_{1-} = 0$.

**Remark.** The split-biquaternion norm is not the criterion: it is anisotropic, so $\langle\tilde{Q}\rangle_{\natural} = 0$ forces $\tilde{Q} = 0$ (this is proved in *Split-Biquaternion Norm and Invertibility*). The zero divisor condition is **linear** in the idempotent basis.

### The Criterion in the Idempotent Basis

In the idempotent basis the criterion is simply the vanishing of one component. Writing $\tilde{Q} = \tilde{Q}_+ \tilde\Pi_{\mathrm{id},++} + \tilde{Q}_- \tilde\Pi_{\mathrm{id},--}$ with $\tilde{Q}_\pm \in \mathbb{H}$,

$$
\tilde{Q} \text{ is a zero divisor} \iff \tilde{Q} \neq 0 \text{ and } (\tilde{Q}_+ = 0 \text{ or } \tilde{Q}_- = 0).
$$

This is a **linear** condition in the idempotent basis, in contrast to the quadratic condition $\langle\tilde{Q}\rangle_{\natural} = 0$ that characterises the zero divisors of the biquaternion algebra. The two families of the criterion are the two four-dimensional subspaces studied next.

## The Two Families of Zero Divisors

The criterion in the idempotent basis shows that the zero divisor set splits into two families.

### The Two Subspaces

Define

$$
Z_+ = \{\tilde{Q} \in \mathbb{B}_{\mathrm{spl}} : \tilde{Q}_+ = 0\},
$$

$$
Z_- = \{\tilde{Q} \in \mathbb{B}_{\mathrm{spl}} : \tilde{Q}_- = 0\}.
$$

Each of these is a **four-dimensional real linear subspace** of $\mathbb{B}_{\mathrm{spl}}$.

**$Z_+$.** An element of $Z_+$ satisfies $\tilde{Q} \tilde\Pi_{\mathrm{id},++} = 0$, i.e., $\tilde{Q}(1 + j) = 0$. Writing $\tilde{Q} = Q_t e_t + Q_x \vec e_x + Q_y \vec e_y + Q_z \vec e_z$ with $Q_\mu \in \mathbb{C}_{\mathrm{spl}}$, the condition is that each coefficient $Q_\mu$ is a split complex multiple of $1 - j$. Since the ideal generated by $1 - j$ in $\mathbb{C}_{\mathrm{spl}}$ is the one-dimensional real subspace $\mathbb{R}(1 - j)$, the condition is

$$
Q_\mu = t_\mu (1 - j), \qquad t_\mu \in \mathbb{R}.
$$

There are four real parameters $t_0, t_1, t_2, t_3$, so $Z_+$ is four-dimensional. It is isomorphic to $\mathbb{H}$ via the map $\tilde{Q} \mapsto (t_0, t_1, t_2, t_3)$.

**$Z_-$.** An element of $Z_-$ satisfies $\tilde{Q} \tilde\Pi_{\mathrm{id},--} = 0$, i.e., $\tilde{Q}(1 - j) = 0$. The condition is that each coefficient $Q_\mu$ is a split complex multiple of $1 + j$:

$$
Q_\mu = s_\mu (1 + j), \qquad s_\mu \in \mathbb{R}.
$$

There are four real parameters $s_0, s_1, s_2, s_3$, so $Z_-$ is four-dimensional. It is isomorphic to $\mathbb{H}$.

### The Zero Divisor Set

The zero divisor set is

$$
\boxed{\;
\mathcal{Z} = (Z_+ \cup Z_-) \setminus \{0\}
\;}.
$$

The two subspaces intersect at the origin:

$$
\boxed{\;
Z_+ \cap Z_- = \{0\}
\;}.
$$

Indeed, an element in both would have all coefficients both multiples of $1 - j$ and multiples of $1 + j$. Since $(1 - j)$ and $(1 + j)$ are linearly independent in $\mathbb{C}_{\mathrm{spl}}$, this forces all coefficients to vanish, i.e., $\tilde{Q} = 0$.

So the zero divisor set is the union of two four-dimensional linear subspaces that intersect only at the origin.

### Dimension

The zero divisor set has real dimension $4$ in the sense that each of the two components is four-dimensional. That the union $Z_+ \cup Z_-$ is not a manifold at the origin, that away from the origin it is a disjoint union of two four-dimensional submanifolds, and its differential structure, are analytic and topological statements and are in *Split-Biquaternion Topology* and *Split-Biquaternion Analysis*; only the dimension count, which is algebraic, is used here.

## Comparison with the Split Complex Case

The zero divisor structure of $\mathbb{B}_{\mathrm{spl}}$ is the higher-dimensional analogue of the zero divisor structure of $\mathbb{C}_{\mathrm{spl}}$.

### The Split Complex Case

In $\mathbb{C}_{\mathrm{spl}}$, the zero divisors are the elements of the form $t(1 + j)$ or $t(1 - j)$ with $t \in \mathbb{R}$, $t \neq 0$. They form the union of two real lines through the origin:

$$
\{t(1 + j) : t \in \mathbb{R}\} \cup \{t(1 - j) : t \in \mathbb{R}\}.
$$

Each line is the ideal generated by the corresponding idempotent, and the two lines intersect only at the origin.

### The Split Biquaternion Case

In $\mathbb{B}_{\mathrm{spl}}$, the zero divisors are the union of two four-dimensional real subspaces $Z_+$ and $Z_-$. Each is the ideal generated by the corresponding idempotent, and the two subspaces intersect only at the origin.

### The Analogy

The analogy is exact:

| | $\mathbb{C}_{\mathrm{spl}}$ | $\mathbb{B}_{\mathrm{spl}}$ |
|---|---|---|
| Dimension | 2 | 8 |
| Norm | $r^2 - s^2$ | $\sum_\mu (q_\mu^2 + q'{}^2_\mu) + 2j \sum_\mu q_\mu q'_\mu$ |
| Zero divisor set | Union of two lines | Union of two four-dimensional subspaces |
| Each component | Real line | Real four-dimensional space |
| Intersection | $\{0\}$ | $\{0\}$ |
| Shape | X (two lines) | Two transverse four-spaces |

In the split complex case the zero divisor set is exactly the **null cone** of the norm $r^2 - s^2$, a union of two lines. In the split biquaternion case this is no longer so: the split-biquaternion norm $\langle\tilde{Q}\rangle_{\natural}$ is anisotropic, so its null set is the origin, and the zero divisor set is instead the zero set of the **reduced norm** $\langle\tilde{Q}_+\rangle_{\natural} \langle\tilde{Q}_-\rangle_{\natural}$, a quartic that vanishes exactly on $Z_+ \cup Z_-$. The name "cone" is appropriate in the sense that the set is invariant under scaling, but the set is not the zero set of a quadratic form: it is a union of two four-dimensional subspaces, which is a special feature of the split inertia.

## Comparison with the Biquaternion Case

The zero divisor structure of $\mathbb{B}_{\mathrm{spl}}$ is fundamentally different from that of the biquaternion algebra $\mathbb{B}$.

### The Biquaternion Case

In $\mathbb{B}$, the zero divisors are the elements with $Q_t^2 + Q_x^2 + Q_y^2 + Q_z^2 = 0$ in $\mathbb{C}$. This is a complex equation, equivalent to two real equations:

$$
q_t^2 + q_x^2 + q_y^2 + q_z^2 = q'{}^2_0 + q'{}^2_1 + q'{}^2_2 + q'{}^2_3,
$$

$$
q_t q'_t + q_x q'_x + q_y q'_y + q_z q'_z = 0.
$$

The zero divisor set is a **six-dimensional cone** in $\mathbb{B} \cong \mathbb{R}^8$: it is a complex hypersurface of complex dimension $3$. It is not a union of linear subspaces; it is a single quadratic cone.

### The Split Biquaternion Case

In $\mathbb{B}_{\mathrm{spl}}$, the zero divisors are the elements with $\tilde{Q}_+ = 0$ or $\tilde{Q}_- = 0$. This is a **linear** condition, and the zero divisor set is the union of two four-dimensional linear subspaces.

### The Comparison Table

| Property | $\mathbb{B}$ (biquaternion) | $\mathbb{B}_{\mathrm{spl}}$ (split biquaternion) |
|---|---|---|
| Extra unit | $i$, $i^2 = -1$ | $j$, $j^2 = +1$ |
| Norm | Complex | Split complex |
| Zero divisor condition | $Q_t^2 + Q_x^2 + Q_y^2 + Q_z^2 = 0$ in $\mathbb{C}$ | $\tilde{Q}_+ = 0$ or $\tilde{Q}_- = 0$ |
| Real equations | 2 quadratic | 4 linear on each component |
| Dimension of $\mathcal{Z}$ | 6 | 4 (each component) |
| $\mathcal{Z}$ is a cone | Yes | Yes |
| $\mathcal{Z}$ is linear | No | Yes |
| Nilpotents | Yes (pure case) | No (nonzero) |

### The Key Difference

The key difference is the sign of the extra unit: $i^2 = -1$ in $\mathbb{B}$ and $j^2 = +1$ in $\mathbb{B}_{\mathrm{spl}}$. This sign change has the following consequences:

- In $\mathbb{B}$, the norm is complex-valued, and its vanishing is a quadratic condition; since $\mathbb{C}$ is a field, that condition is the zero divisor criterion, and the zero divisor set is a cone.
- In $\mathbb{B}_{\mathrm{spl}}$, the split-biquaternion norm is split-complex-valued and anisotropic, so its vanishing is **not** the zero divisor criterion: it forces $\tilde{Q} = 0$. The criterion is instead the linear vanishing of one idempotent component, and the zero divisor set is a union of two linear subspaces.

The biquaternion zero divisor set is larger in dimension (6 out of 8) and conical. The split biquaternion zero divisor set is smaller in dimension (4 out of 8 per component) and linear.

### The Absence of Nilpotents

In $\mathbb{B}$, the zero divisors split into nilpotents (pure case) and complex multiples of idempotents (non-pure case). In $\mathbb{B}_{\mathrm{spl}}$, there are **no nonzero nilpotents**. The reason is that $\mathbb{B}_{\mathrm{spl}} \cong \mathbb{H} \oplus \mathbb{H}$ is a product of two division algebras, so $\tilde{Q}^2 = 0$ forces $\tilde{Q}_+^2 = 0$ and $\tilde{Q}_-^2 = 0$, hence $\tilde{Q}_+ = \tilde{Q}_- = 0$ and $\tilde{Q} = 0$. (Semisimplicity alone would not suffice: the full matrix algebra $M_2(\mathbb{R})$ is simple and has nonzero nilpotents.) More precisely, a nonzero zero divisor $\tilde{Q}$ satisfies $\tilde{Q} \in Z_+$ or $\tilde{Q} \in Z_-$, and in either case $\tilde{Q}^2$ is a nonzero element of the same subspace, so $\tilde{Q}$ is not nilpotent.

Indeed, if $\tilde{Q} \in Z_+$ with $\tilde{Q} \neq 0$, then $\tilde{Q}_+ = 0$ and $\tilde{Q}_- \neq 0$, so

$$
\tilde{Q}^2 = \tilde{Q}_-^2 \tilde\Pi_{\mathrm{id},--},
$$

which is nonzero because $\tilde{Q}_- \neq 0$ and $\mathbb{H}$ is a division algebra. So $\tilde{Q}^2 \neq 0$, and $\tilde{Q}$ is not nilpotent.

## Distribution of the Zero Divisors

We now examine how the zero divisors are distributed among the four fixed-point subspaces of $\mathbb{B}_{\mathrm{spl}}$.

### The Split Complex Subspace $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}$

An element of $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}$ has the form $\tilde{Q} = Q_t e_t$ with $Q_t \in \mathbb{C}_{\mathrm{spl}}$. Writing $Q_t = q_t + jq'_t$ with real $q_t, q'_t$, its idempotent components correspond to the real numbers $q_t \pm q'_t$, so exactly one component vanishes when $Q_t$ is a nonzero multiple of $1 \mp j$. The element $Q_t e_t$ is therefore a zero divisor exactly when $Q_t$ is a zero divisor of $\mathbb{C}_{\mathrm{spl}}$, that is, $Q_t = t(1 \pm j)$ with $t \neq 0$. So the split complex subspace contains zero divisors, which are the images of the zero divisors of $\mathbb{C}_{\mathrm{spl}}$.

These zero divisors are in $Z_+$ (if $Q_t$ is a multiple of $1 - j$) or in $Z_-$ (if $Q_t$ is a multiple of $1 + j$). They form a one-dimensional subset of the four-dimensional subspaces $Z_\pm$.

### The Quaternion Subspace $\mathbb{H}_{\mathbb{B}_{\mathrm{spl}}}$

An element of $\mathbb{H}_{\mathbb{B}_{\mathrm{spl}}}$ has real coefficients, so it has the form $\tilde{Q} = \tilde{q}$ with $\tilde{q} \in \mathbb{H}$, and its idempotent components correspond to $\tilde{q}$ in both summands. Both components vanish only when $\tilde{Q} = 0$, so the quaternion subspace contains no zero divisors.

### The Hermitian Subspace $\mathbb{B}_{\Psi}$

An element of $\mathbb{B}_{\Psi}$ has the form

$$
\tilde{Q} = q_t e_t + j q'_x \vec e_x + j q'_y \vec e_y + j q'_z \vec e_z = \tilde q + j\tilde q', \qquad \tilde q = q_t, \quad \tilde q' = q'_x \vec e_x + q'_y \vec e_y + q'_z \vec e_z.
$$

Its idempotent components correspond to the quaternions $\tilde q \pm \tilde q' = q_t \pm (q'_x \vec e_x + q'_y \vec e_y + q'_z \vec e_z)$, each of which vanishes only when its four real coefficients do. The component $\tilde q + \tilde q'$ vanishes exactly when $q_t = q'_x = q'_y = q'_z = 0$, and $\tilde q - \tilde q'$ likewise, so both components vanish only at the origin. Hence $\mathbb{B}_{\Psi}$ contains no zero divisors.

### The Anti-Hermitian Subspace $\mathbb{B}_{\Phi}$

An element of $\mathbb{B}_{\Phi}$ has the form

$$
\tilde{Q} = j r_0 e_t + q_x \vec e_x + q_y \vec e_y + q_z \vec e_z = \tilde q + j\tilde q', \qquad \tilde q = q_x \vec e_x + q_y \vec e_y + q_z \vec e_z, \quad \tilde q' = r_0.
$$

Its idempotent components correspond to $\tilde q \pm \tilde q' = (q_x \vec e_x + q_y \vec e_y + q_z \vec e_z) \pm r_0$, each vanishing only when $q_x = q_y = q_z = r_0 = 0$. Hence $\mathbb{B}_{\Phi}$ contains no zero divisors.

### Summary of the Distribution

Of the four fixed-point subspaces:

- $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}$ contains zero divisors, which are the images of the zero divisors of $\mathbb{C}_{\mathrm{spl}}$.
- $\mathbb{H}_{\mathbb{B}_{\mathrm{spl}}}$ contains no zero divisors.
- $\mathbb{B}_{\Psi}$ contains no zero divisors.
- $\mathbb{B}_{\Phi}$ contains no zero divisors.

In all cases, the zero divisors lie in the two subspaces $Z_+$ and $Z_-$, and the intersection of any fixed-point subspace with the zero divisor set is a subset of $Z_+ \cup Z_-$.

## The Structure of the Zero Divisors

### Algebraic Structure of the Two Families

Each of $Z_+$ and $Z_-$ is a **left ideal** and a **right ideal** of $\mathbb{B}_{\mathrm{spl}}$. Indeed:

- If $\tilde{Q}_1 \in Z_+$ and $\tilde{Q}_2 \in \mathbb{B}_{\mathrm{spl}}$, then $(\tilde{Q}_1 \tilde{Q}_2) \tilde\Pi_{\mathrm{id},++} = \tilde{Q}_1 (\tilde{Q}_2 \tilde\Pi_{\mathrm{id},++}) = \tilde{Q}_1 \tilde\Pi_{\mathrm{id},++} \tilde{Q}_{2+} = 0 \cdot \tilde{Q}_{2+} = 0$, so $\tilde{Q}_1 \tilde{Q}_2 \in Z_+$. So $Z_+$ is a right ideal.
- Similarly, $(\tilde{Q}_2 \tilde{Q}_1) \tilde\Pi_{\mathrm{id},++} = \tilde{Q}_2 (\tilde{Q}_1 \tilde\Pi_{\mathrm{id},++}) = 0$, so $\tilde{Q}_2 \tilde{Q}_1 \in Z_+$. So $Z_+$ is a left ideal.

So $Z_+$ and $Z_-$ are two-sided ideals of $\mathbb{B}_{\mathrm{spl}}$. This is the algebraic content of the idempotent decomposition: the two ideals $\mathbb{H} \tilde\Pi_{\mathrm{id},++}$ and $\mathbb{H} \tilde\Pi_{\mathrm{id},--}$ are the two summands of the semisimple algebra.

### The Idempotents

The idempotents of $\mathbb{B}_{\mathrm{spl}}$ are the elements $\tilde Q_{\mathrm{id}}$ with $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$. In the idempotent basis, an element $\tilde Q = \tilde Q_+ \tilde\Pi_{\mathrm{id},++} + \tilde Q_- \tilde\Pi_{\mathrm{id},--}$ is idempotent if and only if

$$
\tilde Q_+^2 = \tilde Q_+, \qquad \tilde Q_-^2 = \tilde Q_-.
$$

In the quaternion algebra $\mathbb{H}$, the idempotents are only $0$ and $1$. So the idempotents of $\mathbb{B}_{\mathrm{spl}}$ are the four elements

$$
0, \qquad \tilde\Pi_{\mathrm{id},++}, \qquad \tilde\Pi_{\mathrm{id},--}, \qquad \tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = 1.
$$

These are the only potency idempotents. The two nontrivial idempotents $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are the ones associated with the two ideals $Z_-$ and $Z_+$ respectively (note the reversal: $\tilde\Pi_{\mathrm{id},++}$ is annihilated by $Z_+$, i.e., $\tilde\Pi_{\mathrm{id},++} \in Z_-$).

Each of the idempotents $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ is a zero divisor, because $\tilde\Pi_{\mathrm{id},++} \tilde\Pi_{\mathrm{id},--} = 0$ with both $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ nonzero.

### The Annihilators

For an element $\tilde{Q}_1 \in Z_+$ (i.e., $\tilde{Q}_{1+} = 0$), the left annihilator is

$$
\{\tilde{Q}_2 : \tilde{Q}_2 \tilde{Q}_1 = 0\} = \{\tilde{Q}_2 : \tilde{Q}_2 \tilde{Q}_{1-} \tilde\Pi_{\mathrm{id},--} = 0\} = \{\tilde{Q}_2 : \tilde{Q}_{2-} \tilde{Q}_{1-} = 0\}.
$$

Since $\mathbb{H}$ is a division algebra and $\tilde{Q}_{1-} \neq 0$ (unless $\tilde{Q}_1 = 0$), the condition is $\tilde{Q}_{2-} = 0$, i.e., $\tilde{Q}_2 \in Z_-$. So the left annihilator of a nonzero element of $Z_+$ is $Z_-$ itself.

Similarly, the right annihilator of a nonzero element of $Z_+$ is $Z_-$. If $\tilde{Q}_1 \in Z_+$ with $\tilde{Q}_1 \neq 0$, then $\tilde{Q}_{1+} = 0$ and $\tilde{Q}_{1-} \neq 0$, and the product $\tilde{Q}_1 \tilde{Q}_2$ in the idempotent basis is

$$
\tilde{Q}_1 \tilde{Q}_2 = \tilde{Q}_{1+} \tilde{Q}_{2+} \tilde\Pi_{\mathrm{id},++} + \tilde{Q}_{1-} \tilde{Q}_{2-} \tilde\Pi_{\mathrm{id},--} = \tilde{Q}_{1-} \tilde{Q}_{2-} \tilde\Pi_{\mathrm{id},--}.
$$

So $\tilde{Q}_1 \tilde{Q}_2 = 0$ if and only if $\tilde{Q}_{1-} \tilde{Q}_{2-} = 0$, which (since $\mathbb{H}$ is a division algebra and $\tilde{Q}_{1-} \neq 0$) is equivalent to $\tilde{Q}_{2-} = 0$, i.e., $\tilde{Q}_2 \in Z_-$.

So the annihilator of a nonzero element of $Z_+$ is $Z_-$ on both sides: the two annihilators agree, and they are the other component of the zero divisor set, not the component containing the element. Indeed $\tilde\Pi_{\mathrm{id},++} \in Z_-$ annihilates every element of $Z_+$, while the elements of $Z_+$ do not annihilate one another.

By symmetry, the annihilator of a nonzero element of $Z_-$ is $Z_+$ on both sides.

## The Zero Divisor Set as a Variety

The union $Z_+ \cup Z_-$ is a real algebraic variety: it is the union of the two four-dimensional linear subspaces $Z_+$ and $Z_-$, a reducible variety with two irreducible components that meet only at the origin. The zero divisor set $\mathcal{Z} = (Z_+ \cup Z_-) \setminus \{0\}$ is this variety with the origin removed.

### The Set Is Not Defined by the Split-Biquaternion Norm

The zero divisor set is not detected by the split-biquaternion norm: the split-biquaternion norm $\langle\cdot\rangle_{\natural}$ is anisotropic, so $\langle\tilde{Q}\rangle_{\natural} = 0$ forces $\tilde{Q} = 0$ and the zero divisor set is not the null set of $\langle\cdot\rangle_{\natural}$. The reason is that $\langle\cdot\rangle_{\natural}$ takes values in $\mathbb{C}_{\mathrm{spl}}$, which is not a field: the element $\tilde{Q} = \tilde\Pi_{\mathrm{id},++}$ has $\langle\tilde{Q}\rangle_{\natural} = \tilde\Pi_{\mathrm{id},++}$, a nonzero zero divisor of $\mathbb{C}_{\mathrm{spl}}$, yet $\tilde{Q}\tilde\Pi_{\mathrm{id},--} = 0$ makes $\tilde{Q}$ a zero divisor of $\mathbb{B}_{\mathrm{spl}}$. The defining form of the set, the reduced norm, and the proof of the anisotropy are in *Split-Biquaternion Norm and Invertibility*.

### The Set Is Not a Quadric

The set $Z_+ \cup Z_-$ is a reducible variety with two irreducible components of dimension four, invariant under scaling. It is not the zero set of a single quadratic form: a nonzero quadratic form on $\mathbb{R}^8$ has a zero set of dimension at least seven, whereas $Z_+ \cup Z_-$ has dimension four. In the split complex algebra, by contrast, the zero divisor set is cut out by one quadratic form.

## Summary

The zero divisors of the split biquaternion algebra are the nonzero elements with at least one vanishing idempotent component:
$$
\tilde{Q} \text{ is a zero divisor} \iff \tilde{Q} \neq 0 \text{ and } (\tilde{Q}_+ = 0 \text{ or } \tilde{Q}_- = 0).
$$
The condition is **linear** in the idempotent basis, and the zero divisor set is the union of the two four-dimensional real subspaces $Z_+$ and $Z_-$, which meet only at the origin. Each is a two-sided ideal of $\mathbb{B}_{\mathrm{spl}}$, and the annihilator of a nonzero element of one component is the other component on both sides. The solutions of $p^2=p$ are $0$, $\tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},--}$, and $e_t$; the two nontrivial ones are the potency idempotents and are zero divisors, and there are no nonzero nilpotents.

The criterion is not the vanishing of the split-biquaternion norm. The split-biquaternion norm $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ is anisotropic, so it vanishes only at the origin and does not detect the zero divisors; the detecting quantity is the **reduced norm**
$$
\Delta(\tilde{Q}) = \langle\tilde{Q}_+\rangle_{\natural} \langle\tilde{Q}_-\rangle_{\natural} = \langle\tilde{Q}\rangle_{\natural} \langle\tilde{Q}\rangle_{\natural}^* \in \mathbb{R},
$$
a real quartic and the product of the two ordinary quaternion norms, whose nonzero zeros are exactly the zero divisors. The split-biquaternion norm, the reduced norm, the invertibility criterion, and the inverse formula are studied in *Split-Biquaternion Norm and Invertibility*.

The union $Z_+ \cup Z_-$ is a reducible real algebraic variety with two irreducible components, the two four-dimensional subspaces, and it is invariant under scaling; the zero divisor set is that union with the origin removed. It is not the null set of the split-biquaternion norm and not a quadric: unlike the split complex case, where the zero divisors are the null cone of the quadratic norm, here they are the nonzero zeros of the quartic $\Delta$. The split complex subspace contains zero divisors, inherited from $\mathbb{C}_{\mathrm{spl}}$; the quaternion, Hermitian, and anti-Hermitian subspaces contain none. In the biquaternion algebra, by contrast, the zero divisor set is a single complex cone of complex dimension $3$ (real dimension $6$), because $\mathbb{C}$ is a field and the norm itself is the criterion.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{spl}}$ | Split biquaternion algebra |
| $\tilde{Q} = \sum_\mu Q_\mu e_\mu$ | General split biquaternion |
| $Q_\mu = q_\mu + j q'_\mu$ | Split complex coefficient |
| $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1 + j)$ | Positive idempotent |
| $\tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1 - j)$ | Negative idempotent |
| $\tilde{Q} = \tilde{Q}_+ \tilde\Pi_{\mathrm{id},++} + \tilde{Q}_- \tilde\Pi_{\mathrm{id},--}$ | Idempotent decomposition |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q} \tilde{Q}^{\natural} = \sum_\mu Q_\mu^2$ | Split-Biquaternion norm |
| $\langle\tilde{Q}_\pm\rangle_{\natural}$ | Ordinary quaternion norm of an idempotent component |
| $\Delta(\tilde{Q}) = \langle\tilde{Q}_+\rangle_{\natural} \langle\tilde{Q}_-\rangle_{\natural} = \langle\tilde{Q}\rangle_{\natural} \langle\tilde{Q}\rangle_{\natural}^*$ | Reduced norm |
| $Z_+ = \{\tilde{Q} : \tilde{Q}_+ = 0\}$ | Zero-divisor subspace with vanishing $+$ component |
| $Z_- = \{\tilde{Q} : \tilde{Q}_- = 0\}$ | Zero-divisor subspace with vanishing $-$ component |
| $\mathcal{Z} = (Z_+ \cup Z_-) \setminus \{0\}$ | Zero divisor set |

## Further Reading

- William Rowan Hamilton, *Lectures on Quaternions* (Hodges and Smith, Dublin, 1853), for the original formulation of quaternions and their complexification.
- J. P. Ward, *Quaternions and Cayley Numbers: Algebra and Applications* (Kluwer, Dordrecht, 1997), for the algebraic structure, the split-biquaternion norm, and the zero divisors of the split biquaternions.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the connection to Clifford algebras.
- John H. Conway and Derek A. Smith, *On Quaternions and Octonions* (A K Peters, 2003), for the classification of real algebras.
- F. Brackx, R. Delanghe, and F. Sommen, *Clifford Analysis* (Pitman, 1982), for the general Clifford analysis.
