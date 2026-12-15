# __The Cartan Subalgebra, the Roots and the Three Real Forms (simplified)__

----> <a href="../articles_physics/the-cartan-subalgebra-the-roots-and-the-three-real-forms.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The complexified Lorentz algebra has a two-dimensional Cartan subalgebra, four roots arranged as two orthogonal equal lines (the root system $A_1\times A_1$), and a Weyl group of order four — and the root system is a property of the complex algebra, the same for all three real forms, while the real form is a property of a real slice and decides which of the six directions are compact, which is to say whether the physical group has a light cone at all.

## The Load-Bearing Ideas

### 1. The Cartan subalgebra, and why its dimension is two

A Cartan subalgebra $\mathfrak h$ of a semisimple complex Lie algebra is a maximal abelian subalgebra of semisimple elements; here it is two-dimensional, one convenient choice being $\mathfrak h=\operatorname{span}_{\mathbb{C}}\{J_z,K_z\}$, abelian because $[J_z,K_z]=0$ and maximal by the dimension count. The rank of $\mathfrak{sl}(2,\mathbb{C})$ is one and the rank of a direct sum is the sum of the ranks, so the rank of the complexified Lorentz algebra is two — the two directions being one from each summand, $\mathfrak h=\mathfrak h_+\oplus\mathfrak h_-$ with $\mathfrak h_\pm=\operatorname{span}_{\mathbb{C}}\{J_z\pm iK_z\}$. They are complex lines, so the real dimension of $\mathfrak h$ is four and its complex dimension two. Any rotation of the $z$ axis, or any boost direction, gives another Cartan, and all Cartans are conjugate under the group, so the choice is a choice of frame and not of algebra.

### 2. The four roots

A root is a nonzero linear functional $\alpha:\mathfrak h\to\mathbb{C}$ with $[H,E_\alpha]=\alpha(H)E_\alpha$ for all $H\in\mathfrak h$, the $E_\alpha$ being the root spaces. With $H_1=J_z$, $H_2=K_z$ the root vectors are

$$
E_1=J_++iK_{+},\quad E_2=J_+-iK_{+},\quad E_3=J_-+iK_{-},\quad E_4=J_--iK_{-},
$$

carrying the four roots $\alpha_1=(H_1\mapsto-i,\,H_2\mapsto-1)$, $\alpha_2=(H_1\mapsto-i,\,H_2\mapsto+1)$, $\beta_1=(H_1\mapsto+i,\,H_2\mapsto-1)$, $\beta_2=(H_1\mapsto+i,\,H_2\mapsto+1)$. The $H_1$ entry is imaginary because $J_z$ is anti-Hermitian and the $H_2$ entry real because $K_z$ is Hermitian; in the physicist's convention every generator is multiplied by $i$ and the two entries exchange their natures, the $H_1$ values becoming the real $\mp1$ — nothing in the article depends on which is used. Each root space is one-dimensional, and the four root vectors with the two Cartan elements span the six-dimensional algebra, a direct sum of vector spaces and not of algebras, since the root vectors do not commute with each other and their brackets return Cartan elements.

### 3. The root system is two orthogonal equal lines

The four roots are $\pm\alpha$ and $\pm\beta$, two lines through the origin; the lines are distinct and neither is zero, so they span the two-dimensional space of functionals on $\mathfrak h$ — the rank statement read dually. With the dual metric $\operatorname{diag}(-\tfrac14,+\tfrac14)$, since $B(H_1,H_1)=-4$ and $B(H_2,H_2)=+4$,

$$
(\alpha,\beta)=(-i)(-i)\bigl(-\tfrac14\bigr)+(+1)(-1)\bigl(+\tfrac14\bigr)=\tfrac14-\tfrac14=0,
$$

and the vanishing is the orthogonality of the two summands: $\alpha$ is the root of one and $\beta$ of the other. The two lines have equal length, $(\alpha,\alpha)=(\beta,\beta)\neq0$, because the summands are isomorphic. So the root system is $A_1\times A_1$: two orthogonal lines, not at $60^{\circ}$ or $45^{\circ}$ or any other angle — and that orthogonality is what makes the algebra a direct sum rather than a simple algebra such as $A_2$ or $B_2$. The shape decides the representation theory — two independent lines give two independent highest weights, hence the pair $(m,n)$ — but it does not decide the real form, because the real form is a real slice and the roots are complex linear functionals.

### 4. The Weyl group is of order four, and is neither the Lorentz nor the rotation group

For each root the reflection $s_\alpha(\varpi)=\varpi-2(\varpi,\alpha)/(\alpha,\alpha)\,\alpha$ is an automorphism; on two orthogonal equal lines $s_\alpha(\alpha)=-\alpha$, $s_\alpha(\beta)=\beta$, and $s_\beta(\beta)=-\beta$, $s_\beta(\alpha)=\alpha$. The reflections commute and each has order two, so $W\cong\mathbb{Z}_2\times\mathbb{Z}_2$, of order four, acting by independent sign changes. On a weight, $s_\alpha:(m,n)\mapsto(-m-1,n)$ and $s_\beta:(m,n)\mapsto(m,-n-1)$, the affine action with the shift by $\rho$; on the Casimir labels $m(m+1)$ and $n(n+1)$ both reflections act trivially, which is why the two Casimirs are Weyl invariant — and on the chiral label $m(m+1)-n(n+1)$ they also act trivially, so the chirality operator is not a Weyl-group effect. The Weyl group is not the Lorentz group and not the rotation group: it is the symmetry of the root system, of order four, and its elements are not exponentials of anything in the algebra. In particular $(m,n)\mapsto(n,m)$ is not a Weyl reflection but the outer automorphism exchanging the two summands, and it is not inner — which is the algebraic reason the two chiral spinors are not related by a Lorentz transformation.

### 5. Three real forms share the complexification

A real form of a complex Lie algebra $\mathfrak g$ is a real Lie algebra $\mathfrak g_0$ with $\mathfrak g_0\otimes_{\mathbb{R}}\mathbb{C}\cong\mathfrak g$ — equivalently the fixed-point set of a conjugate-linear involution, the conjugation. Two real forms can be non-isomorphic and still have the same complexification, which is the situation here.

| form | real algebra | compact part | Killing inertia $(p,q)$ | Cartan | finite reps unitary? |
|---|---|---|---|---|---|
| $\mathfrak{so}(4)$ | $\mathfrak{su}(2)\oplus\mathfrak{su}(2)$ | all six | $(0,6)$ | compact | yes |
| $\mathfrak{so}(1,3)$ | $\mathfrak{sl}(2,\mathbb{C})_{\mathbb{R}}$ | three, the $J$ | $(3,3)$ | one compact, one not | no |
| $\mathfrak{so}(2,2)$ | $\mathfrak{sl}(2,\mathbb{R})\oplus\mathfrak{sl}(2,\mathbb{R})$ | two, the two rotations | $(4,2)$ | split | no |

The compact form is the real span of the six with $[K_i,K_j]=+J_{\imath}$: compact, Killing form negative definite, compact Cartan, imaginary roots, and every finite-dimensional representation equivalent to a unitary one. The Lorentz form has the minus sign: Killing form of inertia $(3,3)$, a Cartan with one compact and one non-compact direction, and it is simple as a real algebra — not a direct sum of two real three-dimensional algebras. The split form has both summands split: entirely non-compact Cartan, real roots, Killing inertia $(4,2)$ — computed in the defining four-vector representation, where the six generators give eigenvalues $-2,-2,+2,+2,+2,+2$ and the two negatives are the two compact rotations — and it is the isometry algebra of a metric with two time and two space directions. This table is the answer to a question the root system cannot answer: the root system of all three is $A_1\times A_1$, and the rows differ in the real slice, visible in the inertia of the Killing form and in which Cartan directions are compact. A fourth real form, $\mathfrak{su}(2)\oplus\mathfrak{sl}(2,\mathbb{R})$, has Killing inertia $(2,4)$; it is not of the form $\mathfrak{so}(p,q)$ with $p+q=4$, so it is the isometry algebra of no metric on a four-dimensional real vector space, and the block does not use it.

### 6. The mixed picture is the physical one

$\mathfrak{so}(1,3)$ is the mixed case: one compact triple and one non-compact, and the physics lives here because there is exactly one time direction. Three consequences: there is a light cone, a non-degenerate null cone in the four-vector module; there is a compact maximal subgroup, the rotations, so angular momentum has discrete spectrum; there is a non-compact direction, the boosts, so a boost has no periodic return and rapidity is unbounded. None of the three holds in $\mathfrak{so}(4)$, and the third does not hold in the same way in $\mathfrak{so}(2,2)$.

### 7. The star is the real form

A real form *is* a conjugation, so the star is not an extra structure on top of the real form: it is the real form, written as an involution. On $\mathfrak{so}(1,3)$ the star's anti-fixed part is the three-dimensional span of the $J$ and its fixed part the span of the $K$ — the star therefore names the Cartan decomposition, and the three non-compact directions are the ones it fixes. On $\mathfrak{so}(4)$ the form is the fixed set of its own conjugation and $\dim\mathfrak k=6$, the span of the $K$ being three more rotation planes conjugate to the span of the $J$; on $\mathfrak{so}(2,2)$ the conjugation is a third involution with $\dim\mathfrak k=2$, two compact directions and four non-compact, matching the two time-like directions of the $(2,2)$ metric. The rule in one line: the star's fixed part in the algebra is the non-compact part and the compact part is the anti-fixed part — true for $\mathfrak{so}(1,3)$, and the sense in which this block's star encodes the Lorentzian sign pattern.

## What the Article Does Not Claim

- The root system does not decide the real form: all three forms share $A_1\times A_1$.
- The roots' imaginary values are a convention of the generator, not a result; the physicist's convention makes the $H_1$ values real.
- The Weyl group is not the Lorentz group, not the rotation group, and $(m,n)\mapsto(n,m)$ is not a Weyl reflection but an outer automorphism — so the two chiral spinors are not related by a Lorentz transformation.
- Any formula mentioning $SU(2)\times SU(2)$ is about the complexification or the compact form, never about the Lorentz group.
- The fourth real form is not used and is the isometry algebra of no four-dimensional metric.

## Five-Sentence Summary

1. The complexified algebra has a two-dimensional Cartan subalgebra, spanned by $J_z$ and $K_z$, of real dimension four, because the rank is the sum of the two rank-one summands.
2. Its four roots lie on two orthogonal equal lines, the system $A_1\times A_1$, the orthogonality being the direct-sum structure and the equality the isomorphism of the summands.
3. The Weyl group is $\mathbb{Z}_2\times\mathbb{Z}_2$, of order four, acts trivially on the Casimir labels, and is not the Lorentz group — the label swap being an outer automorphism, which is why the chirality operator is not a Lorentz effect.
4. Three real forms share that complexification — compact $\mathfrak{so}(4)$ with inertia $(0,6)$, Lorentz $\mathfrak{so}(1,3)$ with $(3,3)$, split $\mathfrak{so}(2,2)$ with $(4,2)$ — and the inertia and the compactness of the Cartan tell them apart where the roots cannot.
5. The physical form is the mixed one, with its light cone, compact rotations and unbounded rapidity, and the star is not an extra structure but that real form written as an involution.

## One-Sentence Version

One complex root system, $A_1\times A_1$, serves three real algebras, and only the real slice — read off the Killing inertia and the star — decides whether there is a light cone, discrete angular momentum and an unbounded rapidity.

## What This Simplification Omits

- The derivations of the root vectors from the bracket table, the reflection computations on weights, the Peter–Weyl and unitarian-trick uses of the compact picture, and the Summary of Notation and Further Reading.

Kept: the Cartan definition, the $J_z,K_z$ choice, the rank count, both dimensions, the conjugacy remark; the root definition; all four root vectors; all four root values; the imaginary/real entry explanation with the convention remark; the one-dimensional root spaces and the vector-space decomposition; the two-line span argument; the pairing computation with the dual metric and both Killing values; the equal-length statement and the $A_2$/$B_2$ contrast; the representation-versus-real-form division; the Weyl reflections, both actions, the group order, the affine action with $\rho$, the Casimir invariance and the chirality remark; the outer-automorphism statement and its spinor consequence; the real-form definition with conjugation; the three-row table; the compact form's four properties; the Lorentz form's inertia and real simplicity; the split form's properties with all six eigenvalues; the fourth form with $(2,4)$; the three physical consequences and the comparisons; the star as the real form with $\dim\mathfrak k=6$ and $2$ and the one-line rule.
