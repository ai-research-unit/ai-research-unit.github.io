
# __Split-Biquaternion Exponential and Lie Group Structure__

## Introduction

The split biquaternion algebra is a real associative algebra of dimension eight, and as such it carries a Lie algebra structure under the commutator, an exponential map into its group of invertibles, and the Lie-group structures attached to the two. This article records the Lie algebra and its decomposition into the two halves, the exponential with its closed form and its kernel, the group of invertibles and the norm-one group, the elliptic and hyperbolic one-parameter subgroups, the polar and exponential parametrisation of an element, and the comparison with the biquaternion case. The algebra and its decomposition are used from *Split-Biquaternion Algebra* and *Split-Biquaternion Ideals and Peirce Decomposition*; the quaternion exponential is that of the companion article on the quaternions.

The treatment is purely mathematical. No physics is invoked; the "Lorentz group" is not used here, and the compact and non-compact subgroups discussed below are named for their mathematical position in the classification of one-parameter subgroups.

## The Algebra as a Lie Algebra and Its Two Halves

**Definition.** The **commutator bracket** on $\mathbb{B}_{\mathrm{spl}}$ is $[\tilde Q_1,\tilde Q_2] = \tilde Q_1\tilde Q_2 - \tilde Q_2\tilde Q_1$. With this bracket $\mathbb{B}_{\mathrm{spl}}$ is a real Lie algebra of dimension $8$, and it is the Lie algebra of its own group of invertibles.

**Theorem.** In the components of the isomorphism $\mathbb{B}_{\mathrm{spl}} \cong \mathbb{H} \oplus \mathbb{H}$ the bracket is componentwise,

$$
\left[(\tilde Q_{1+},\tilde Q_{1-}), (\tilde Q_{2+},\tilde Q_{2-})\right] = \left([\tilde Q_{1+},\tilde Q_{2+}], [\tilde Q_{1-},\tilde Q_{2-}]\right) ,
$$

so that the two halves $\mathbb{H} \tilde\Pi_{\mathrm{id},++}$ and $\mathbb{H} \tilde\Pi_{\mathrm{id},--}$ are commuting ideals and $\mathbb{B}_{\mathrm{spl}} \cong \mathbb{H} \oplus \mathbb{H}$ as Lie algebras.

**Proof.** The decomposition is a ring direct sum, so the commutator of pairs is the pair of commutators.

**Corollary.** The centre of the Lie algebra is $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}} \cong \mathbb{C}_{\mathrm{spl}}$, of dimension $2$; the derived algebra is $[\mathbb{B}_{\mathrm{spl}}, \mathbb{B}_{\mathrm{spl}}] = \mathrm{Im}\,\mathbb{H} \oplus \mathrm{Im}\,\mathbb{H} \cong \mathrm{SO}(3) \oplus \mathrm{SO}(3) \cong \mathrm{SO}(4)$, of dimension $6$; and

$$
\boxed{\;
\mathbb{B}_{\mathrm{spl}} \cong \mathbb{R}^2 \oplus \mathrm{SO}(3) \oplus \mathrm{SO}(3)
\;},
$$

a reductive Lie algebra whose semisimple part is $\mathrm{SO}(4)$.

**Proof.** In the quaternion Lie algebra $\mathbb{H}$ the commutator of two elements is the vector product of their vector parts, so the centre is $\mathbb{R}e_t$ and the derived algebra is $\mathrm{Im}\,\mathbb{H} \cong \mathrm{SU}(2) \cong \mathrm{SO}(3)$; taking two copies, the centre is $\mathbb{R} \tilde\Pi_{\mathrm{id},++} \oplus \mathbb{R} \tilde\Pi_{\mathrm{id},--} = \mathbb{C}_{\mathrm{spl}} e_t$ and the derived algebra is the sum of the two copies of $\mathrm{SO}(3)$. The isomorphism $\mathrm{SO}(3)\oplus\mathrm{SO}(3)\cong\mathrm{SO}(4)$ is standard.

## The Exponential

### The Series and the Closed Form

**Definition.** For $\tilde Q \in \mathbb{B}_{\mathrm{spl}}$ the **exponential** is $\exp(\tilde Q) = \sum_{n\geq0} \tilde Q^n/n!$, and it converges for every $\tilde Q$ because the algebra is finite-dimensional.

**Theorem.** $\exp$ commutes with the splitting: $\exp(\tilde Q_+,\tilde Q_-) = (\exp\tilde Q_+, \exp\tilde Q_-)$. For a quaternion $\tilde q = a + \vec q$ with $a \in \mathbb{R}$ and $\vec q \in \mathrm{Im}\,\mathbb{H}$,

$$
\exp(\tilde q) = \exp(a)\left(\cos|\vec q| + \frac{\vec q}{|\vec q|}\sin|\vec q|\right) , \qquad \vec q \neq 0 ,
$$

and $\exp(a) = \exp(a)e_t$ for the real case $\vec q = 0$.

**Proof.** The exponential of a direct sum is the pair of exponentials. For the quaternion formula, write $\tilde q = a + \vec q$ with $a$ central and $\vec q^2 = -|\vec q|^2$, separate the series into even and odd parts, and use $\cos$ and $\sin$.

So the exponential in the split biquaternion algebra is the pair of quaternion exponentials, one per half, and the closed form follows from the formula above componentwise.

### The Group Law

**Theorem.** For $\tilde Q_1, \tilde Q_2 \in \mathbb{B}_{\mathrm{spl}}$, if $[\tilde Q_1,\tilde Q_2] = 0$ then $\exp(\tilde Q_1)\exp(\tilde Q_2) = \exp(\tilde Q_1+\tilde Q_2)$; conversely, if $\exp(t\tilde Q_1)\exp(t\tilde Q_2) = \exp(t(\tilde Q_1+\tilde Q_2))$ for all real $t$, then $[\tilde Q_1,\tilde Q_2] = 0$. In general $\exp(\tilde Q_1)\exp(\tilde Q_2) = \exp\left(\tilde Q_1 + \tilde Q_2 + \tfrac{1}{2}[\tilde Q_1,\tilde Q_2] + \cdots\right)$ by the Baker–Campbell–Hausdorff formula, so the commutator is the first obstruction.

**Proof.** The equality holds for commuting elements termwise in the series. For the converse, comparing the second derivative at $t = 0$ of the two sides of $\exp(t\tilde Q_1)\exp(t\tilde Q_2) = \exp(t(\tilde Q_1+\tilde Q_2))$ gives $\tilde Q_1^2 + 2\tilde Q_1\tilde Q_2 + \tilde Q_2^2 = \tilde Q_1^2 + \tilde Q_1\tilde Q_2 + \tilde Q_2\tilde Q_1 + \tilde Q_2^2$, hence $\tilde Q_1\tilde Q_2 = \tilde Q_2\tilde Q_1$.

### Surjectivity and the Kernel

**Theorem.** $\exp : \mathbb{B}_{\mathrm{spl}} \to {\mathbb{B}_{\mathrm{spl}}}^{\times}$ is surjective, and its kernel is

$$
\ker\exp = \left\{ (\tilde Q_+, \tilde Q_-) : \exp\tilde Q_+ = \exp\tilde Q_- = 1 \right\} ,
$$

where for a quaternion $\tilde q$, $\exp\tilde q = 1$ if and only if $\tilde q = 0$ or $\tilde q = 2\pi k\,\vec u$ with $k \in \mathbb{Z}_{>0}$ and $\vec u$ a unit imaginary quaternion.

**Proof.** Surjectivity is componentwise: every nonzero quaternion has a polar form $\tilde q = r\tilde u$ with $r > 0$ and $\tilde u$ a unit quaternion, and $\tilde u = \cos\theta + \sin\theta\,\vec u$ is $\exp(\theta\vec u)$, so $\exp(\log r + \theta\vec u) = \tilde q$; applying this in each half gives surjectivity onto the invertibles. For the kernel, $\exp(a + \vec q) = 1$ gives $\exp(a)\cos|\vec q| = 1$ and $\exp(a)\sin|\vec q|\,\vec u = 0$; if $\vec q = 0$ then $\exp(a) = 1$ and $a = 0$, while if $\vec q \neq 0$ then $\sin|\vec q| = 0$ forces $a = 0$ and $|\vec q| \in 2\pi\mathbb{Z}_{>0}$.

The kernel is therefore a union of a point and countably many two-spheres in each half, and the exponential fails to be injective in the same manner as the quaternion exponential.

## The Group of Invertibles

**Theorem.** Under the splitting, the group of invertibles is

$$
\boxed{\;
{\mathbb{B}_{\mathrm{spl}}}^{\times} \cong \mathbb{H}^{\times} \times \mathbb{H}^{\times} \cong \mathbb{R}_{>0}^{2} \times S^{3} \times S^{3}
\;},
$$

a connected real Lie group of dimension $8$.

**Proof.** An element of a product ring is invertible exactly when both components are invertible, and $\mathbb{H}^{\times}$ is the set of nonzero quaternions, which by the polar form is $\mathbb{R}_{>0} \times S^3$.

The group of invertibles is connected and, since $\mathbb{R}_{>0}$ is contractible and $S^3$ is simply connected, it is simply connected; its Lie algebra is $\mathbb{B}_{\mathrm{spl}}$ with the commutator bracket, of dimension $8$.

## The Norm-One Group

**Definition.** The **norm-one group** of the algebra is $G_1 = \{ \tilde{Q} \in \mathbb{B}_{\mathrm{spl}} : \langle\tilde{Q}\rangle_{\natural} = e_t \}$.

**Theorem.** $G_1 = S^3 \times S^3 \cong \mathrm{Spin}(4)$, a compact connected six-dimensional Lie group.

**Proof.** Since $\langle\tilde{Q}\rangle_{\natural} = N_+(\tilde{Q})\tilde\Pi_{\mathrm{id},++} + N_-(\tilde{Q})\tilde\Pi_{\mathrm{id},--}$ and $N_\pm(\tilde{Q}) = |\tilde{Q}_\pm|^2$, the condition $\langle\tilde{Q}\rangle_{\natural} = e_t$ is the pair $|\tilde{Q}_+| = |\tilde{Q}_-| = 1$, so $G_1$ is the product of two unit spheres, and $S^3\times S^3 \cong \mathrm{Spin}(4)$ is the standard double cover of $SO(4)$.

The norm-one group is the compact part of the group of invertibles: every invertible element is a positive real scale in each component times an element of $G_1$.

## The Hyperbolic and Elliptic Subgroups

### The Elliptic Subgroups

**Theorem.** Let $\vec u$ be a unit element of $\mathrm{Im}\,\mathbb{H}$, so $\vec u^2 = -e_t$. Then $\exp(t\vec u) = \cos t\,e_t + \sin t\,\vec u$ lies in the norm-one group, and the elements $\exp(t\vec u)$ and $\exp(t j\vec u)$ generate compact one-parameter subgroups, since $(j\vec u)^2 = -e_t$ as well.

**Proof.** $\vec u^2 = -e_t$ gives the trigonometric form directly; and $(j\vec u)^2 = j^2\vec u^2 = (+1)(-e_t) = -e_t$, so the same form applies to $j\vec u$. Both elements have unit norm.

The elliptic subgroups are the compact rotations: the group generated is a copy of $SO(2)$ in each case, and the two-sphere of roots of $-e_t$ in $\mathbb{B}_{\Phi}$, namely the unit imaginary quaternions, parametrises them, as treated in *Split-Biquaternion Roots of Minus One*.

### The Hyperbolic Subgroups

**Theorem.** The central element $j$ satisfies $j^2 = +e_t$, and $\exp(tj) = \cosh t\,e_t + \sinh t\,j$ is a one-parameter subgroup of the units generated by $j$; any element $\tilde Q$ with $\tilde Q^2 = +e_t$ is one of $\pm e_t, \pm j$.

**Proof.** The series for $\exp(tj)$ splits into even and odd parts using $j^2 = e_t$. For the second statement, $\tilde Q^2 = e_t$ in the components $\tilde Q_\pm$ gives $\tilde Q_\pm^2 = e_t$ in the quaternion division algebra $\mathbb{H}$, whose solutions are $\tilde Q_\pm = \pm e_t$; hence $\tilde Q$ is one of $(\pm 1, \pm 1)$, that is $\pm e_t$ or $\pm j$.

The hyperbolic one-parameter subgroups are thus generated by the central element $j$, the compact ones by the imaginary quaternion directions of the two halves together with the Hermitian imaginary directions $j\vec u$. The absence of nilpotent elements means there are no parabolic one-parameter subgroups inside the algebra, as recorded in *Split-Biquaternion Rotations and the Lorentz Group*.

## Polar and Exponential Parametrisation

**Theorem.** Every nonzero $\tilde{Q} \in \mathbb{B}_{\mathrm{spl}}$ has a componentwise polar form

$$
\boxed{\;
\tilde{Q} = r_+ \tilde u_+ \tilde\Pi_{\mathrm{id},++} + r_- \tilde u_- \tilde\Pi_{\mathrm{id},--} , \qquad r_\pm = |\tilde{Q}_\pm| > 0 , \ \ \tilde u_\pm \in S^3
\;},
$$

and every invertible element has an exponential parametrisation $\tilde{Q} = \exp(\tilde Q_3)$ with $\tilde Q_3 = (\tilde Q_{3+}, \tilde Q_{3-})$ and $\tilde Q_{3\pm}$ in the quaternion logarithm of $\tilde{Q}_\pm$.

**Proof.** Apply the polar form and the logarithm of a nonzero quaternion in each half.

Under this parametrisation the norm-one group is the exponential image of the scalar-free-with-unit-sign part, and the hyperbolic central factor is the exponential of the central line $\mathbb{R} j$. The partial failure of a single global polar form with a split complex scalar — as opposed to the componentwise form above — is exactly the zero divisor phenomenon.

## Comparison with the Biquaternion Case

In the biquaternion case the algebra $\mathbb{B} \cong M_2(\mathbb{C})$ is simple with Lie algebra $\mathrm{GL}(2,\mathbb{C})$, its group of invertibles is $GL(2,\mathbb{C})$ of real dimension $8$, and the norm-one slice corresponds to $SL(2,\mathbb{C})$; the exponential is surjective onto $GL(2,\mathbb{C})$ and the compact retract is $\mathrm{U}(2)$. In the split biquaternion case the algebra is the reductive Lie algebra $\mathbb{R}^2\oplus\mathrm{SO}(3)\oplus\mathrm{SO}(3) \cong \mathbb{R}^2\oplus\mathrm{SO}(4)$, the group of invertibles is $\mathbb{R}_{>0}^2\times S^3\times S^3$, and the norm-one group is the compact $S^3\times S^3$ rather than a non-compact $SL(2,\mathbb{C})$. The exponential is again surjective onto the invertibles, with a kernel described componentwise. The compact/non-compact split is measured by the two factors: the biquaternion group of invertibles is a complex group of dimension $8$ whose maximal compact subgroup is $\mathrm{U}(2)$, while the split biquaternion group of invertibles is the product of two copies of $SU(2)$ times two positive rays, and its maximal compact subgroup is $S^3\times S^3$. The elliptic and hyperbolic one-parameter subgroups both occur, the elliptic from the imaginary directions with square $-e_t$ and the hyperbolic from the central $j$ with square $+e_t$.

## Summary

The split biquaternion algebra is a real Lie algebra of dimension $8$ under the commutator, the direct sum $\mathbb{H}\oplus\mathbb{H}$ of the two halves, with centre $\mathbb{C}_{\mathrm{spl},\mathbb{B}_{\mathrm{spl}}}\cong\mathbb{C}_{\mathrm{spl}}$ and derived algebra $\mathrm{SO}(3)\oplus\mathrm{SO}(3)\cong\mathrm{SO}(4)$; it is reductive, $\mathbb{R}^2\oplus\mathrm{SO}(4)$. Its exponential commutes with the splitting and has the quaternion closed form componentwise, $\exp(a)(\cos|\vec q| + \vec u\sin|\vec q|)$; the group law holds for commuting arguments and its failure is measured by the commutator; and the exponential is surjective onto the invertibles, with kernel the pairs of quaternions of the form $2\pi k\vec u$. The group of invertibles is ${\mathbb{B}_{\mathrm{spl}}}^\times \cong \mathbb{H}^\times\times\mathbb{H}^\times \cong \mathbb{R}_{>0}^2\times S^3\times S^3$, connected, simply connected, of dimension $8$, and the norm-one group is the compact $S^3\times S^3\cong\mathrm{Spin}(4)$. The elliptic one-parameter subgroups are generated by elements with square $-e_t$, which include the imaginary quaternion directions and the Hermitian imaginary directions $j\vec u$; the hyperbolic ones are generated by the central $j$ with square $+e_t$, the only noncentral solutions of $\tilde Q^2 = e_t$ being absent. Every element has a componentwise polar form and every unit an exponential parametrisation. Compared with the biquaternion case, the simple algebra $\mathrm{GL}(2,\mathbb{C})$ is replaced by the reductive $\mathbb{R}^2\oplus\mathrm{SO}(4)$, the group of invertibles $GL(2,\mathbb{C})$ by $\mathbb{R}_{>0}^2\times S^3\times S^3$, and the non-compact $SL(2,\mathbb{C})$ slice by the compact $\mathrm{Spin}(4)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}}\otimes_{\mathbb{R}}\mathbb{H} \cong \mathbb{H}\oplus\mathbb{H}$ | Split biquaternion algebra |
| $[\tilde Q_1,\tilde Q_2] = \tilde Q_1\tilde Q_2 - \tilde Q_2\tilde Q_1$ | Commutator, the Lie bracket |
| $\mathrm{Im}\,\mathbb{H}$ | Imaginary quaternions, $\cong \mathrm{SO}(3)$ |
| $\mathbb{B}_{\mathrm{spl}} \cong \mathbb{R}^2\oplus\mathrm{SO}(4)$ | Reductive Lie algebra structure |
| $\exp(\tilde Q) = \sum \tilde Q^n/n!$ | Exponential map |
| $\exp(t\vec u) = \cos t + \sin t\,\vec u$ | Elliptic one-parameter subgroup, $\vec u^2 = -e_t$ |
| $\exp(tj) = \cosh t + \sinh t\,j$ | Hyperbolic one-parameter subgroup, $j^2 = +e_t$ |
| ${\mathbb{B}_{\mathrm{spl}}}^{\times} \cong \mathbb{R}_{>0}^2\times S^3\times S^3$ | Group of invertibles, connected, dimension $8$ |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ | Split-Biquaternion norm |
| $G_1 = \{ \tilde{Q} : \langle\tilde{Q}\rangle_{\natural} = e_t \} = S^3\times S^3 \cong \mathrm{Spin}(4)$ | Norm-one group |
| $\ker\exp$ | Pairs of quaternions $2\pi k\vec u$ |
| $\tilde{Q} = r_+\tilde u_+ \tilde\Pi_{\mathrm{id},++} + r_-\tilde u_- \tilde\Pi_{\mathrm{id},--}$ | Componentwise polar form |

## Further Reading

- Brian C. Hall, *Lie Groups, Lie Algebras, and Representations*, 2nd edition, Graduate Texts in Mathematics 222 (Springer, 2015), for the exponential map, the Baker–Campbell–Hausdorff formula and the structure of compact Lie groups.
- John Stillwell, *Naive Lie Theory* (Springer, 2008), for the quaternion exponential, the unit sphere $S^3$ and the double cover $\mathrm{Spin}(4)\to SO(4)$.
- Nathan Jacobson, *Lie Algebras* (Dover, 1979), for reductive Lie algebras, derived algebras and the classification of one-parameter subgroups.
- Max-Albert Knus, *Quadratic and Hermitian Forms over Rings*, Grundlehren der mathematischen Wissenschaften 294 (Springer, 1991), for the exponential of an algebra with a nonsingular trace form.
