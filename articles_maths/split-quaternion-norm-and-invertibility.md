
# __Split-Quaternion Norm and Invertibility__

## Introduction

This article studies the split-quaternion norm, its isotropy, and the invertibility theory it determines. It proves the criterion that an element is invertible exactly when its split-quaternion norm does not vanish, shows that no positive-definite form on the algebra is multiplicative, describes the group of invertibles, classifies the elements, and describes how the invertible elements are distributed among the distinguished subspaces.

The split-quaternion algebra, its basis, its conjugation ${}^{\natural}$, its split-quaternion norm $\langle\cdot\rangle_{\natural}$, its idempotents $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$ and its subspaces $S$, $V$, $\mathbb{C}_{\mathrm{spl},2}$, $\mathbb{C}_{\mathrm{spl},3}$ are assumed from *Split-Quaternion Algebra* and are not redefined. The zero divisor set is treated separately in *Split-Quaternion Zero Divisors*, and the roots of $-1$ in *Split-Quaternion Roots of Minus One*. Nothing physical is invoked.

## The Split-Quaternion Norm

### The Split-Quaternion Norm

**Definition.** The **split-quaternion norm** of $\tilde q = q_t e_t + q_x \vec e_x + q_y \vec e_y + q_z \vec e_z$ is

$$
\langle\tilde q\rangle_{\natural} = \tilde q\tilde{q}^{\natural} = \tilde{q}^{\natural}\tilde q = q_t^2 + q_x^2 - q_y^2 - q_z^2,
$$

where $\tilde{q}^{\natural} = q_t e_t - q_x \vec e_x - q_y \vec e_y - q_z \vec e_z$ is the conjugation of (*Split-Quaternion Algebra*, §*The Conjugation*).

The form is a real quadratic form of **inertia $(2,2)$**, read directly from the diagonal expression as two positive and two negative squares. It is **multiplicative**:

$$
\boxed{\;
\langle\tilde q_1 \tilde q_2\rangle_{\natural} = \langle\tilde q_1\rangle_{\natural}\langle\tilde q_2\rangle_{\natural} \qquad (\tilde q_1, \tilde q_2 \in \mathbb{H}_{\mathrm{spl}})
\;}.
$$

**Proof.** The product $\tilde q_1\tilde{q}_1^{\natural}$ is fixed by the conjugation, hence central; therefore, for all $\tilde q_1, \tilde q_2$,

$$
\langle\tilde q_1 \tilde q_2\rangle_{\natural} = (\tilde q_1 \tilde q_2)((\tilde q_1 \tilde q_2))^{\natural} = \tilde q_1\, \tilde q_2 \tilde q_2^{\natural}\, \tilde{q}_1^{\natural} = \tilde q_1 \tilde{q}_1^{\natural}\, \tilde q_2 \tilde q_2^{\natural} = \langle\tilde q_1\rangle_{\natural}\langle\tilde q_2\rangle_{\natural},
$$

using $(\tilde q_1 \tilde q_2)^{\natural} = \tilde q_2^{\natural} \tilde{q}_1^{\natural}$ and the centrality of $\tilde q_2 \tilde q_2^{\natural}$.

Its polarisation is the bilinear form

$$
\langle\tilde q_1,\tilde q_2\rangle = \tfrac{1}{2}\big(\langle\tilde q_1+\tilde q_2\rangle_{\natural} - \langle\tilde q_1\rangle_{\natural} - \langle\tilde q_2\rangle_{\natural}\big) = q_{1t} q_{2t} + q_{1x} q_{2x} - q_{1y} q_{2y} - q_{1z} q_{2z}
$$

for $\tilde q_1 = q_{1t} e_t + q_{1x} \vec e_x + q_{1y} \vec e_y + q_{1z} \vec e_z$ and $\tilde q_2 = q_{2t} e_t + q_{2x} \vec e_x + q_{2y} \vec e_y + q_{2z} \vec e_z$. The matrix of $B$ in the basis $1, \vec e_x, \vec e_y, \vec e_z$ is $\operatorname{diag}(+1, +1, -1, -1)$.

### Multiplicativity and the Sign

The multiplicativity of $\langle\cdot\rangle_{\natural}$ has an immediate consequence for the sign.

**Proposition.** The set $\{\langle\tilde q\rangle_{\natural} > 0\}$ and the set $\{\langle\tilde q\rangle_{\natural} < 0\}$ are each closed under multiplication, and the product of an element of $\{\langle\tilde q\rangle_{\natural}>0\}$ with an element of $\{\langle\tilde q\rangle_{\natural}<0\}$ has $\langle\tilde q\rangle_{\natural} < 0$. The scalar line and the $\vec e_x$-direction have positive norm, while the $\vec e_y$- and $\vec e_z$-directions have negative norm.

**Proof.** If $\langle\tilde q_1\rangle_{\natural}$ and $\langle\tilde q_2\rangle_{\natural}$ are both positive, then $\langle\tilde q_1 \tilde q_2\rangle_{\natural} = \langle\tilde q_1\rangle_{\natural}\langle\tilde q_2\rangle_{\natural} > 0$, and similarly in the other cases. The signs of the basis elements are $\langle 1\rangle_{\natural} = \langle \vec e_x\rangle_{\natural} = +1$ and $\langle \vec e_y\rangle_{\natural} = \langle \vec e_z\rangle_{\natural} = -1$.

### No Positive-Definite Multiplicative Form

**Theorem.** No positive-definite quadratic form on $\mathbb{H}_{\mathrm{spl}}$ is multiplicative.

**Proof.** The elements $1+\vec e_y$ and $1-\vec e_y$ are nonzero, and $(1+\vec e_y)(1-\vec e_y)=1-\vec e_y^2=0$. A multiplicative form $\langle\cdot\rangle_{\natural}$ would give $\langle 1+\vec e_y\rangle_{\natural}\langle 1-\vec e_y\rangle_{\natural}=\langle 0\rangle_{\natural}=0$, so one of the two factors would vanish; positive definiteness forbids that on a nonzero element.

**Remark.** The obstruction is the null cone and nothing else. A finite-dimensional real algebra carrying a positive-definite multiplicative quadratic form is a composition algebra, and a composition algebra has no zero divisors; the split-quaternions have a null cone, so no such form exists. The quaternion algebra is the contrast: its norm is positive definite and multiplicative at once, and it has no zero divisor.

**What survives, and where.** The absence is not a topological loss. The Euclidean norm $|\tilde q|$ of *Split-Quaternion Analysis*, §*The Metric Structure*, is positive definite, induces the product topology of $\mathbb{R}^4$, and is submultiplicative up to the constant $\sqrt2$:

$$
|\tilde q_1\tilde q_2| \leq \sqrt2\,|\tilde q_1|\,|\tilde q_2|,
$$

with equality at $\tilde q_1=\tilde q_2=1+\vec e_y$. The algebra is therefore a normed algebra up to a constant, multiplication is continuous, inversion is continuous on the invertibles, and the group of invertibles is open. Since all norms on a finite-dimensional space give the same topology, the topology of $\mathbb{H}_{\mathrm{spl}}$ is unaffected by the failure. What fails is the metric compatibility: no Riemannian structure on the algebra is multiplicative.

Two consequences follow. First, the multiplicative scale exists only on the invertibles, where $\sqrt{|\langle\tilde q\rangle_{\natural}|}$ is a homomorphism to $\mathbb{R}_{>0}$ and vanishes on the null cone; it is not a norm and is not defined on the whole algebra. Second, the norm-one set is $\mathrm{U}\cong\mathrm{SL}_2(\mathbb{R})$, non-compact with $\pi_1=\mathbb{Z}$, where the quaternion norm-one set is the compact and simply connected $Sp(1)\cong S^3$; the radial decomposition has the non-compact slice $S^1\times\mathbb{R}^2$ and its boundary is the null cone (*Split-Quaternion Topology*).

**The division of labour.** The two norms share the topology and carry different structures:

| Structure | Split-quaternion norm $\langle\tilde q\rangle_{\natural}$ | Euclidean norm $\lvert\tilde q\rvert$ |
|---|---|---|
| Definiteness | indefinite, inertia $(2,2)$ | positive definite |
| Compatibility with the product | multiplicative | submultiplicative up to $\sqrt2$ |
| Vanishing set | the null cone | $\{0\}$ |
| Unit-level set | $\mathrm{SL}_2(\mathbb{R})$, non-compact, $\pi_1=\mathbb{Z}$ | $S^3$, compact and simply connected |
| Carries | the invertibility criterion, the sign classes, the modulus | the topology, the metric, completeness |

The split-quaternion norm decides invertibility and the Euclidean norm decides topology. No single form does both on this algebra.

## Isotropy

**Definition.** The form $\langle\cdot\rangle_{\natural}$ is **isotropic**: there exist nonzero $\tilde q$ with $\langle\tilde q\rangle_{\natural} = 0$. A nonzero element with $\langle\tilde q\rangle_{\natural} = 0$ is an **isotropic vector**, and a one-dimensional subspace $\mathbb{R}\tilde q$ spanned by an isotropic vector is an **isotropic line**.

**Theorem (The Isotropic Vectors).** The isotropic vectors of $\mathbb{H}_{\mathrm{spl}}$ are the nonzero quadrivectors \((q_t, q_x, q_y, q_z)\) with

$$
\boxed{\;
q_t^2 + q_x^2 = q_y^2 + q_z^2
\;}.
$$

Writing $A = q_t + iq_x$ and $B = q_y + iq_z$ with $i^2 = -1$, the condition is $|A| = |B|$. The isotropic vectors are therefore parametrised by a pair $(A, B)$ of complex numbers of equal modulus.

**Proof.** The equation $\langle\tilde q\rangle_{\natural} = 0$ is $q_t^2 + q_x^2 = q_y^2 + q_z^2$, which in the notation of the statement is $|A|^2 = |B|^2$.

**Proposition (Explicit Isotropic Lines).** Write $\tilde q = q_t e_t + q_x \vec e_x + q_y \vec e_y + q_z \vec e_z$. If $\tilde q$ is isotropic then $(q_t,q_x) \neq (0,0)$ and $(q_y,q_z) \neq (0,0)$, and $\tilde q$ is a positive multiple of

$$
(\cos\alpha, \sin\alpha, \cos\beta, \sin\beta)
$$

for a unique pair of angles $\alpha, \beta$ modulo the simultaneous replacement $(\alpha,\beta) \mapsto (\alpha+\pi, \beta+\pi)$. The isotropic lines are therefore parametrised by $S^1 \times S^1$ modulo the identification $(\alpha,\beta)\sim(\alpha+\pi,\beta+\pi)$ of pairs of angles, and the isotropic lines lying in the vector subspace $V$ are exactly

$$
\mathbb{R}\big(\vec e_x + \cos\theta\, \vec e_y + \sin\theta\, \vec e_z\big), \qquad \theta \in [0, 2\pi),
$$

a circle's worth of lines; in particular $\mathbb{R}(\vec e_x + \vec e_y)$, $\mathbb{R}(\vec e_x - \vec e_y)$, $\mathbb{R}(\vec e_x + \vec e_z)$ and $\mathbb{R}(\vec e_x - \vec e_z)$ are isotropic.

**Proof.** The equation $\langle\tilde q\rangle_{\natural} = 0$ is $q_t^2 + q_x^2 = q_y^2 + q_z^2$. If $(q_t,q_x) = (0,0)$ then $q_y = q_z = 0$ and $\tilde q = 0$, contrary to the definition of an isotropic vector; the same argument applies to $(q_y,q_z)$. Hence both pairs are nonzero, and there are $r > 0$ and angles $\alpha, \beta$ with $(q_t,q_x) = r(\cos\alpha, \sin\alpha)$ and $(q_y,q_z) = r(\cos\beta, \sin\beta)$; the common radius is forced by the equation. Multiplying $\tilde q$ by a positive scalar does not change either angle, and multiplying by $-1$ adds $\pi$ to both, so the line determines $(\alpha,\beta)$ modulo the simultaneous replacement. For the vector subspace, $q_t = 0$ and the equation is $q_x^2 = q_y^2 + q_z^2$ with $q_x \neq 0$; normalising $q_x = 1$ and writing $(q_y,q_z) = (\cos\theta,\sin\theta)$ gives the displayed family.

**Theorem (The Isotropic Lines Are Doubly Ruled).** The isotropic lines of $\mathbb{H}_{\mathrm{spl}}$ are the points of the projective null quadric $\{\langle\tilde q\rangle_{\natural} = 0\} \subset \mathbb{P}(\mathbb{H}_{\mathrm{spl}})$, and that quadric is doubly ruled: its lines fall into two families, such that two lines of one family are anti-Hermitian while a line of one family meets a line of the other in exactly one point unless the two are parallel. The two families are defined and computed in *Split-Quaternion Zero Divisors*, §*The Two Families*.

**Proof.** A nonzero element $\tilde q$ is isotropic exactly when $\langle\tilde q\rangle_{\natural} = 0$, so the isotropic lines are the points of the projective null quadric of the non-degenerate form $\langle\cdot\rangle_{\natural}$ of inertia $(2,2)$. A non-degenerate quadric of inertia $(2,2)$ in $\mathbb{P}^3$ is doubly ruled. The explicit ruling is proved in *Split-Quaternion Zero Divisors*, §*The Two Families*.

The isotropic lines are also visible in the vector subspace: the isotropic lines lying in $V$ are the lines of the three-dimensional null cone $q_x^2 = q_y^2 + q_z^2$. Isotropic lines not lying in $V$ have a nonzero scalar part; an example is $\mathbb{R}(1 + \vec e_y)$, since $\langle 1+\vec e_y\rangle_{\natural} = 1 - 1 = 0$, and another is $\mathbb{R}(1 + \vec e_z)$.

## The Invertibility Criterion

**Theorem (The Invertibility Criterion).** Let $\tilde q_1 \in \mathbb{H}_{\mathrm{spl}}$ be nonzero. The following are equivalent.

1. $\tilde q_1$ is **invertible**: there exists $\tilde q_2$ with $\tilde q_1 \tilde q_2 = \tilde q_2\tilde q_1 = 1$.
2. $\langle\tilde q_1\rangle_{\natural} \neq 0$.

When these hold, the inverse is

$$
\boxed{\;
\tilde q_1^{-1} = \frac{\tilde{q}_1^{\natural}}{\langle\tilde q_1\rangle_{\natural}}
\;}.
$$

**Proof.** Suppose first that $\langle\tilde q_1\rangle_{\natural} \neq 0$. Then $\tilde{q}_1^{\natural}/\langle\tilde q_1\rangle_{\natural}$ is a real multiple of $\tilde{q}_1^{\natural}$, and

$$
\tilde q_1 \cdot \frac{\tilde{q}_1^{\natural}}{\langle\tilde q_1\rangle_{\natural}} = \frac{\tilde q_1\tilde{q}_1^{\natural}}{\langle\tilde q_1\rangle_{\natural}} = \frac{\langle\tilde q_1\rangle_{\natural}}{\langle\tilde q_1\rangle_{\natural}} = 1, \qquad
\frac{\tilde{q}_1^{\natural}}{\langle\tilde q_1\rangle_{\natural}} \cdot \tilde q_1 = \frac{\tilde{q}_1^{\natural}\tilde q_1}{\langle\tilde q_1\rangle_{\natural}} = 1,
$$

so $\tilde q_1$ is invertible with the displayed inverse. Conversely, suppose $\tilde q_1$ is invertible, say $\tilde q_1 \tilde q_2 = 1$. Applying $\langle\cdot\rangle_{\natural}$ and using multiplicativity, $\langle\tilde q_1\rangle_{\natural}\langle\tilde q_2\rangle_{\natural} = \langle 1\rangle_{\natural} = 1$, so $\langle\tilde q_1\rangle_{\natural} \neq 0$. This proves the equivalence of (1) and (2).

**Corollary (Zero Divisors).** A nonzero element is a zero divisor if and only if $\langle\tilde q\rangle_{\natural} = 0$. If $\langle\tilde q\rangle_{\natural} = 0$ and $\tilde q \neq 0$, then $\tilde q\tilde{q}^{\natural} = 0$ with $\tilde{q}^{\natural} \neq 0$, so $\tilde q$ is a zero divisor; conversely a zero divisor is not invertible, so $\langle\tilde q\rangle_{\natural} = 0$ by the criterion.

The criterion has the form the menu names: **invertibility is $\langle\tilde q\rangle_{\natural} \neq 0$**, and the boundary is the null cone of the split-quaternion norm. Since the split-quaternion norm is multiplicative, the multiplicative structure of the algebra and the invertibility theory are governed by one quadratic form.

## The Group of Invertibles

**Definition.** The **group of invertibles** of the split-quaternion algebra is

$$
{\mathbb{H}_{\mathrm{spl}}}^{\times} = \{\tilde q \in \mathbb{H}_{\mathrm{spl}} : \langle\tilde q\rangle_{\natural} \neq 0\},
$$

with multiplication inherited from the algebra.

**Theorem.** The split-quaternion norm restricts to a surjective group homomorphism

$$
\langle\cdot\rangle_{\natural} : {\mathbb{H}_{\mathrm{spl}}}^{\times} \longrightarrow \mathbb{R}^{\times}.
$$

**Proof.** Multiplicativity of $\langle\cdot\rangle_{\natural}$ makes it a group homomorphism from the invertibles to $\mathbb{R}^{\times}$, and it is surjective because $\langle \lambda\rangle_{\natural} = \lambda^2$ and $\langle \lambda \vec e_y\rangle_{\natural} = -\lambda^2$ for real $\lambda \neq 0$.

**Corollary (The Norm-One Groups).** The kernel of $\langle\cdot\rangle_{\natural}$ is the group of **unit split-quaternions**

$$
\mathrm{U} = \{\tilde q \in \mathbb{H}_{\mathrm{spl}} : \langle\tilde q\rangle_{\natural} = 1\} \cong \mathrm{SL}_2(\mathbb{R}),
$$

and the union of the two split-quaternion norm levels $\pm 1$ is the disjoint union $\{\tilde q : \langle\tilde q\rangle_{\natural} = \pm 1\} = \mathrm{U} \sqcup (-\mathrm{U})$ of two connected components, namely $\mathrm{U}$ and its negative. The group of invertibles has two connected components as well, the open sets $\{\langle\tilde q\rangle_{\natural} > 0\}$ and $\{\langle\tilde q\rangle_{\natural} < 0\}$; the norm-one subgroup $\mathrm{U}$ is connected.

**Proof.** The kernel of $\langle\cdot\rangle_{\natural}$ is $\{\langle\tilde q\rangle_{\natural} = 1\}$, which is the group of unit split-quaternions and is connected, as recalled in *Matrix Groups and Classical Groups*; the second norm level is its negative coset $-\mathrm{U}$. The group of invertibles is the disjoint union of the two open sign sets $\{\langle\tilde q\rangle_{\natural} > 0\}$ and $\{\langle\tilde q\rangle_{\natural} < 0\}$.

This is the exact point at which the indefinite norm changes the group theory. The quaternion unit sphere is the compact group $Sp(1) \cong SU(2)$, the kernel of a positive-definite norm on a division algebra. The split-quaternion norm-one set is the non-compact $\mathrm{SL}_2(\mathbb{R})$, and the passage from $Sp(1)$ to $\mathrm{SL}_2(\mathbb{R})$ is the passage from the double cover of the rotation group of three-space to the double cover of the Lorentz group of inertia $(2,1)$. The rotations themselves are treated in *Split-Quaternion Rotations and the Lorentz Group*.

## The Three-Way Classification

The menu's three-way classification of the elements is the following.

**Theorem (Classification).** Every element of $\mathbb{H}_{\mathrm{spl}}$ falls into exactly one of the three classes:

| Class | Criterion | Size |
|---|---|---|
| the zero element | $\tilde q = 0$ | one element |
| the invertible elements | $\tilde q \neq 0$ and $\langle\tilde q\rangle_{\natural} \neq 0$ | the complement of the null cone |
| the zero divisors | $\tilde q \neq 0$ and $\langle\tilde q\rangle_{\natural} = 0$ | the null cone minus the origin |

There is no fourth class, and in particular the third class is **not** empty: the isotropic vectors of *Isotropy* are zero divisors by the corollary of *The Invertibility Criterion*. The two classes partition $\mathbb{H}_{\mathrm{spl}} \setminus \{0\}$; the invertible class is open, and the zero divisor class is closed there.

**Proof.** Let $\tilde q$ be nonzero. The real number $\langle\tilde q\rangle_{\natural}$ is either zero or a unit of $\mathbb{R}$; there is no third possibility, because $\mathbb{R}$ is a field. If $\langle\tilde q\rangle_{\natural} = 0$ then $\tilde q$ is a zero divisor by the corollary of the criterion; if $\langle\tilde q\rangle_{\natural} \neq 0$ then $\tilde q$ is invertible. The two cases are exclusive and exhaust the nonzero elements.

**Remark.** In the split-biquaternion case the corresponding classification genuinely has three nonzero classes, because there the norm takes values in a ring with zero divisors rather than in a field, so that $\langle\tilde q\rangle_{\natural}$ can be a nonzero non-invertible. The three-way classification of the present article is therefore a **dichotomy plus the zero element**, and its third row is the single element $0$. The contrast is developed in *Comparison with the Quaternion and Split-Biquaternion Cases*.

**Corollary (The Refinement by Sign).** The invertible class splits into the two open sets

$$
P = \{\tilde q : \langle\tilde q\rangle_{\natural} > 0\}, \qquad Q = \{\tilde q : \langle\tilde q\rangle_{\natural} < 0\},
$$

each of which is closed under multiplication, while $P \cdot Q \subseteq Q$ and $Q \cdot Q \subseteq P$. The identity lies in $P$, and $P$ is the identity component of the group of invertibles.

## Distribution of the Invertible Elements

The invertible elements are distributed over the distinguished subspaces as follows. The subspaces are those of (*Split-Quaternion Algebra*, §*Conjugations and Fixed-Point Subspaces* and §*The Idempotents and the Split-Complex Subspaces*).

### The Scalar Subspace

On $S = \mathbb{R} \cdot 1$, an element is $\tilde q = q_t$ with $\langle\tilde q\rangle_{\natural} = q_t^2$. Every nonzero scalar is invertible, and every such unit lies in $P$. The only non-invertible of $S$ is $0$.

### The Vector Subspace

On $V$, an element is $\vec q = q_x \vec e_x + q_y \vec e_y + q_z \vec e_z$ with

$$
\langle \vec q\rangle_{\natural} = q_x^2 - q_y^2 - q_z^2 .
$$

The invertible elements of $V$ are the vectors with $q_x^2 \neq q_y^2 + q_z^2$: the **spacelike** vectors with $q_x^2 < q_y^2 + q_z^2$, on which $\langle\tilde q\rangle_{\natural} < 0$, and the **timelike** vectors with $q_x^2 > q_y^2 + q_z^2$, on which $\langle\tilde q\rangle_{\natural} > 0$. The non-invertible nonzero elements of $V$ are the **lightlike** vectors, the cone $q_x^2 = q_y^2 + q_z^2$. This is the trichotomy of the Lorentzian geometry of the vector subspace, and it is the reason the geometry of the system is the hyperbolic plane; see *Split-Quaternion Rotations and the Lorentz Group*.

### The Split-Complex Subspaces

On $\mathbb{C}_{\mathrm{spl},2} = \operatorname{span}\{1, \vec e_y\}$, an element is $\tilde q = q_t + q_y \vec e_y$ with

$$
\langle\tilde q\rangle_{\natural} = q_t^2 - q_y^2 .
$$

The invertible elements are those with $q_t^2 \neq q_y^2$; the non-invertible nonzero elements are the real multiples of $1 + \vec e_y$ and of $1 - \vec e_y$, which are the zero divisors of the split-complex algebra $\mathbb{C}_{\mathrm{spl}}$ studied in *Split-Complex Algebra*. On $\mathbb{C}_{\mathrm{spl},3} = \operatorname{span}\{1, \vec e_z\}$ the identical statement holds with $\vec e_z$ in place of $\vec e_y$.

### The Minimal Left and Right Ideals

On the two minimal left ideals $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$, every element is a zero divisor or zero.

**Proposition.** For every $\tilde q \in \mathbb{H}_{\mathrm{spl}}$, $\langle\tilde q\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}\rangle_{\natural} = \langle\tilde q\rangle_{\natural}\langle\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}\rangle_{\natural} = 0$. Hence $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++}$ and $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},--}$ are **totally isotropic**: they contain no invertible element other than the origin. The same statement holds for the two minimal right ideals $\tilde\pi_{\mathrm{id},++} \mathbb{H}_{\mathrm{spl}}$ and $\tilde\pi_{\mathrm{id},--} \mathbb{H}_{\mathrm{spl}}$.

**Proof.** $\langle\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}\rangle_{\natural} = \tfrac14 \langle 1 \pm \vec e_y\rangle_{\natural} = \tfrac14(1 - 1) = 0$, and multiplicativity gives $\langle\tilde q\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}\rangle_{\natural} = \langle\tilde q\rangle_{\natural} \cdot 0 = 0$.

So each of the four two-dimensional subspaces $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$, $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--} \mathbb{H}_{\mathrm{spl}}$ consists entirely of zero divisors together with the origin.

### Summary of the Distribution

| Subspace | Dimension | Split-Quaternion norm | Zero divisors |
|---|---|---|---|
| $S = \mathbb{R}\cdot 1$ | $1$ | $q_t^2 \geq 0$ | none except $0$ |
| $V$ | $3$ | $q_x^2 - q_y^2 - q_z^2$, inertia $(2,1)$ | the null cone $q_x^2 = q_y^2 + q_z^2$ |
| $\mathbb{C}_{\mathrm{spl},2}$ | $2$ | $q_t^2 - q_y^2$, inertia $(1,1)$ | $\mathbb{R}(1 \pm \vec e_y) \setminus \{0\}$ |
| $\mathbb{C}_{\mathrm{spl},3}$ | $2$ | $q_t^2 - q_z^2$, inertia $(1,1)$ | $\mathbb{R}(1 \pm \vec e_z) \setminus \{0\}$ |
| $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$, $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--} \mathbb{H}_{\mathrm{spl}}$ | $2$ | identically $0$ | the whole subspace minus the origin |

The invertible elements are the complement of the null cone $\{\langle\tilde q\rangle_{\natural} = 0\}$, an open dense set of full measure. They form two connected components, $\{\langle\tilde q\rangle_{\natural} > 0\}$ and $\{\langle\tilde q\rangle_{\natural} < 0\}$.

## Comparison with the Quaternion and Split-Biquaternion Cases

### The Quaternion Case

For $\mathbb{H}$ the quaternion norm is $\langle\tilde q\rangle_{\natural} = q_t^2 + q_x^2 + q_y^2 + q_z^2$, positive definite by (*Quaternion Algebra*, §*Basic Properties*). It vanishes only at the origin, so every nonzero quaternion is invertible, the algebra is a division algebra, the invertible class is the whole of $\mathbb{H} \setminus \{0\}$, and the classification has the single nonzero class. The norm-one group is the compact $Sp(1) \cong SU(2)$, and the group of invertibles is $\mathbb{R}_{>0} \times Sp(1)$, which is connected. The change from $\mathbb{H}$ to $\mathbb{H}_{\mathrm{spl}}$ is the change of the norm from inertia $(4,0)$ to inertia $(2,2)$; it empties no class away, but it inserts the null cone and the two-component structure.

### The Split-Biquaternion Case

The eight-dimensional algebra $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}} \otimes_{\mathbb{R}} \mathbb{H}$ of the notation table is a real algebra of dimension eight, and it is treated later in Part V, under Split-Biquaternions; nothing of it is used here. The structural difference that decides the comparison is visible from the conventions alone: its coefficients lie in the split-complex ring $\mathbb{C}_{\mathrm{spl}}$, so its norm takes values in $\mathbb{C}_{\mathrm{spl}}$, and $\mathbb{C}_{\mathrm{spl}}$ has zero divisors of its own. An invertibility criterion in that system is a criterion in a ring with zero divisors, and its classification therefore has a third nonzero class — the elements whose norm is a nonzero zero divisor — which does not exist in the present article. The present classification, by contrast, is the dichotomy of *The Three-Way Classification*, and the reason is exactly that the coefficient field here is $\mathbb{R}$.

## Summary

The split-quaternion norm is $\langle\tilde q\rangle_{\natural} = q_t^2 + q_x^2 - q_y^2 - q_z^2$, of inertia $(2,2)$ and multiplicative. The form is isotropic; its isotropic vectors satisfy $q_t^2 + q_x^2 = q_y^2 + q_z^2$, its isotropic lines are the points of a doubly ruled projective null quadric, and on the vector subspace the isotropic lines are the lines of the null cone $q_x^2 = q_y^2 + q_z^2$.

A nonzero element is invertible exactly when $\langle\tilde q\rangle_{\natural} \neq 0$, and then $\tilde q^{-1} = \tilde{q}^{\natural}/\langle\tilde q\rangle_{\natural}$; it is a zero divisor exactly when $\langle\tilde q\rangle_{\natural} = 0$. The group of invertibles is $\{\langle\tilde q\rangle_{\natural} \neq 0\}$, the norm-one subgroup is $\mathrm{U} = \{\langle\tilde q\rangle_{\natural} = 1\} \cong \mathrm{SL}_2(\mathbb{R})$, and $\{\langle\tilde q\rangle_{\natural} = \pm 1\} = \mathrm{U} \sqcup (-\mathrm{U})$ has two components. The invertibles form the two connected components $\{\langle\tilde q\rangle_{\natural} > 0\}$ and $\{\langle\tilde q\rangle_{\natural} < 0\}$.

No positive-definite form on $\mathbb{H}_{\mathrm{spl}}$ is multiplicative, since $(1+\vec e_y)(1-\vec e_y)=0$ with both factors nonzero. The Euclidean norm carries the topology, being submultiplicative up to $\sqrt2$, and the split-quaternion norm carries invertibility; the two jobs cannot be fused. The classification of the elements is a dichotomy plus the zero element: invertible, or zero divisor, or zero; there is no further class, because the split-quaternion norm takes values in the field $\mathbb{R}$. The invertible elements are distributed as follows: all nonzero scalars are invertible; in $V$ the invertibles are the spacelike and timelike vectors and the zero divisors are the null cone; in each split-complex subalgebra the units avoid the two isotropic lines; and the four minimal ideals $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$, $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--} \mathbb{H}_{\mathrm{spl}}$ are totally isotropic. In the eight-dimensional $\mathbb{B}_{\mathrm{spl}}$ the norm takes values in a ring with zero divisors, and the corresponding classification has a genuinely third nonzero class; that system is treated later under Split-Biquaternions.

## Summary of Notation

| Symbol | Meaning | Article |
|---|---|---|
| $\mathbb{H}_{\mathrm{spl}}$ | the split-quaternion algebra | *Split-Quaternion Algebra* |
| $\langle\tilde q\rangle_{\natural} = \tilde q\tilde{q}^{\natural}$ | the split-quaternion norm, inertia $(2,2)$ | this article |
| $\langle\tilde q_1,\tilde q_2\rangle$ | the polarised bilinear form | this article |
| $\lvert\tilde q\rvert$ | the Euclidean norm, submultiplicative up to $\sqrt2$ | *Split-Quaternion Analysis* |
| isotropic vector, isotropic line | nonzero $\tilde q$ with $\langle\tilde q\rangle_{\natural}=0$, and its span | this article |
| ${\mathbb{H}_{\mathrm{spl}}}^{\times}$ | the group of invertibles $\{\langle\tilde q\rangle_{\natural} \neq 0\}$ | this article |
| $\mathrm{U} = \{\langle\tilde q\rangle_{\natural} = 1\}$ | the unit split-quaternions, $\cong \mathrm{SL}_2(\mathbb{R})$ | this article |
| $\{\langle\tilde q\rangle_{\natural} = \pm 1\}$ | the two split-quaternion norm levels, $\mathrm{U}$ and $-\mathrm{U}$ | this article |
| $P = \{\langle\tilde q\rangle_{\natural} > 0\}$, $Q = \{\langle\tilde q\rangle_{\natural} < 0\}$ | the two components of the invertibles | this article |
| $S$, $V$, $\mathbb{C}_{\mathrm{spl},2}$, $\mathbb{C}_{\mathrm{spl},3}$ | the scalar, vector and split-complex subspaces | *Split-Quaternion Algebra* |
| $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--} = \tfrac12(1 \pm \vec e_y)$ | the non-central idempotents | *Split-Quaternion Algebra* |
| spacelike, timelike, lightlike | the sign of $\langle\cdot\rangle_{\natural}$ on $V$ | this article |
| $\mathbb{H}$ | the real quaternions | *Quaternion Algebra* |
| $\mathbb{B}_{\mathrm{spl}}$ | the split-biquaternions, a later Part V system | *The Number Systems as Clifford Algebras* |

## Further Reading

- Pertti Lounesto, *Clifford Algebras and Spinors*, 2nd ed. (Cambridge University Press, 2001), for the split-quaternion norm and determinant forms of the low-dimensional Clifford algebras.
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995), for $SL_2(\mathbb{R})$ and the indefinite orthogonal groups in their matrix models.
- T. Y. Lam, *Introduction to Quadratic Forms over Fields* (American Mathematical Society, 2005), for isotropic forms, their null cones and their maximal totally isotropic subspaces.
- John H. Conway and Derek A. Smith, *On Quaternions and Octonions* (A K Peters, 2003), for the split forms and the comparison with the division algebra case.
