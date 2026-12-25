# __The Noncompact Material Sectors: Split Directions, Indefinite Forms and the Real Forms of $\mathfrak{gl}_2(\mathbb{C})$ (simplified)__

----> <a href="../articles_physics/the-noncompact-material-sectors-and-their-physical-reading.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The compact biquaternion material sector $\mathfrak u(2)$ is one real form of $\mathfrak{gl}_2(\mathbb C)$; the noncompact forms $\mathfrak u(1,1)\cong\mathfrak u(1)\oplus\mathfrak{sl}_2(\mathbb R)$, $\mathfrak{gl}_2(\mathbb R)$ and $\mathfrak{sl}_2(\mathbb R)$ are material sectors of other associative algebras with other involutions. For the noncompact forms the real rank is positive, the Killing and trace forms are indefinite, the split directions exponentiate to boosts and dilations, and there is no nontrivial finite-dimensional unitary representation.

**Symbols:** for an associative algebra $A$ with involution $\sigma$, the material sector is $A^{-}=\{x\in A:\sigma(x)=-x\}$ with $[x,y]=xy-yx$; the real rank is the dimension of a maximal abelian subalgebra of noncompact (split) elements of a Cartan subalgebra; a real Lie algebra is compact when its Killing form is negative semidefinite and its centre is central.

## The Load-Bearing Ideas

### 1. The real forms and their real ranks

| real form | dimension | centre | derived algebra | real rank | compact |
|---|---|---|---|---|---|
| $\mathfrak u(2)$ | 4 | $\mathbb R$ | $\mathfrak{su}(2)$ | 0 | yes |
| $\mathfrak u(1,1)$ | 4 | $\mathbb R$ | $\mathfrak{su}(1,1)\cong\mathfrak{sl}_2(\mathbb R)$ | 1 | no |
| $\mathfrak{gl}_2(\mathbb R)$ | 4 | $\mathbb R$ | $\mathfrak{sl}_2(\mathbb R)$ | 1 | no |
| $\mathfrak{sl}_2(\mathbb R)$ | 3 | 0 | $\mathfrak{sl}_2(\mathbb R)$ | 1 | no |
| $\mathfrak{su}(2)$ | 3 | 0 | $\mathfrak{su}(2)$ | 0 | yes |
| $\mathfrak{so}(2)$ | 1 | $\mathbb R$ | 0 | 0 | yes |

The compact forms $\mathfrak u(2)$, $\mathfrak{su}(2)$ and $\mathfrak{so}(2)$ have rank zero. In $\mathfrak{sl}_2(\mathbb R)$ the Cartan is the diagonal line $\mathbb R\operatorname{diag}(1,-1)$, whose exponential $\operatorname{diag}(e^t,e^{-t})$ is unbounded, so the real rank is one; in $\mathfrak{gl}_2(\mathbb R)$ and $\mathfrak u(1,1)$ the centre is compact and the rank comes from the derived $\mathfrak{sl}_2(\mathbb R)$, so it is again one.

All these real forms complexify to $\mathfrak{gl}_2(\mathbb C)$ (or $\mathfrak{sl}_2(\mathbb C)$ for the derived algebras). The complexification does not see the signature of the involution: the compact $\mathfrak u(2)$ and the split $\mathfrak{gl}_2(\mathbb R)$ are two real slices of one complex algebra, and the real form is the datum of which directions are compact.

### 2. The Killing form and the trace form

The Killing form is negative semidefinite on the compact $\mathfrak u(2)$ with radical $i\mathbb R e_t$, has signature $(2,1)$ on $\mathfrak{sl}_2(\mathbb R)$ and on the derived algebra of $\mathfrak{gl}_2(\mathbb R)$ and $\mathfrak u(1,1)$, and vanishes on the centres.

The nondegenerate invariant trace form $\operatorname{tr}(XY)$ has signature $(0,4)$ on $\mathfrak u(2)$ (negative definite; $-\operatorname{tr}$ is positive definite), $(3,1)$ on $\mathfrak{gl}_2(\mathbb R)$, $(2,1)$ on $\mathfrak{sl}_2(\mathbb R)$, $(1,3)$ on $\mathfrak u(1,1)$ ($-\operatorname{tr}$ has signature $(3,1)$), and $(0,1)$ on $\mathfrak{so}(2)$. On $\mathbb{B}_{\Phi}$ the positive form $-\operatorname{tr}$ is positive on all four dimensions including the centre, while the Killing form is the combination that vanishes on $ie_t$. On a noncompact form no positive-definite invariant form exists: compactness of a material sector is exactly the existence of one, equivalently of a compact Cartan involution.

### 3. Split directions, boosts and dilations

For a split form the Cartan decomposition is not the ambient material-sector split. In $\mathfrak{sl}_2(\mathbb R)$ the compact part is $\mathfrak{so}(2)=\mathbb R(E_{12}-E_{21})$ and the noncompact part is the two-dimensional span of $H=\operatorname{diag}(1,-1)$ and $E_{12}+E_{21}$; the bracket rules are $[\mathfrak k,\mathfrak k]\subset\mathfrak k$, $[\mathfrak k,\mathfrak p]\subset\mathfrak p$, $[\mathfrak p,\mathfrak p]\subset\mathfrak k$. Direct computation gives $[E_{12}-E_{21},E_{12}+E_{21}]=2H$, $[E_{12}-E_{21},H]=2(E_{12}+E_{21})$, and $[H,E_{12}+E_{21}]=2(E_{12}-E_{21})$: the compact generator rotates, the noncompact ones boost and dilate. In $\mathfrak{so}(1,3)$ the compact part is $\mathfrak{so}(3)$, the noncompact part is the three boosts, and the real rank is one. The sign of the exponent is the algebraic distinction between a rotation and a boost: $\exp(tH)$ is unbounded for the split generator and periodic for a compact one, and the distinction is carried by the real form and not by the bracket.

### 4. Representations and unitarity

A finite-dimensional complex representation of the compact $\mathfrak u(2)$ can be made unitary, by averaging over $\mathrm U(2)$. A finite-dimensional representation of the noncompact $\mathfrak{sl}_2(\mathbb R)$ or $\mathfrak{gl}_2(\mathbb R)$ of dimension greater than one is not unitary: the compact generator $\mathfrak{so}(2)$ has purely imaginary weights while the split Cartan $H$ has real eigenvalues, so if the representation were unitary the Hermitian generator $iH$ would have purely imaginary spectrum, forcing all eigenvalues to vanish and the representation to be trivial. A noncompact material sector is the algebra of boosts and dilations, not of charges: its Killing Casimir is indefinite and no positive-definite invariant form exists on its adjoint module. This is the general absence of nontrivial finite-dimensional unitary representations of a noncompact semisimple real Lie algebra, not a pathology of the framework.

## Five-Sentence Summary

1. The compact $\mathfrak u(2)$ is one real form of $\mathfrak{gl}_2(\mathbb C)$; the noncompact forms $\mathfrak u(1,1)$, $\mathfrak{gl}_2(\mathbb R)$ and $\mathfrak{sl}_2(\mathbb R)$ are material sectors of other associative algebras with other involutions.
2. The real rank is zero exactly for the compact forms $\mathfrak u(2)$, $\mathfrak{su}(2)$ and $\mathfrak{so}(2)$, and one for the split and indefinite forms.
3. The Killing form is negative semidefinite on the compact forms and indefinite on the split forms; the trace form has signature $(3,1)$ on $\mathfrak{gl}_2(\mathbb R)$, $(2,1)$ on $\mathfrak{sl}_2(\mathbb R)$ and $(1,3)$ on $\mathfrak u(1,1)$ up to sign.
4. The split directions are boosts and dilations satisfying the Cartan bracket rules $[\mathfrak k,\mathfrak k]\subset\mathfrak k$, $[\mathfrak k,\mathfrak p]\subset\mathfrak p$, $[\mathfrak p,\mathfrak p]\subset\mathfrak k$, and $\exp(tH)$ is unbounded while a compact one-parameter subgroup is periodic.
5. A noncompact semisimple form has no nontrivial finite-dimensional unitary representation and no positive-definite invariant form, and the biquaternion algebra with its positive star can produce only the compact form.

## One-Sentence Version

The noncompact material sectors are other real slices of the same complex algebra, distinguished by positive real rank, indefinite Killing and trace forms and split directions that exponentiate to boosts and dilations, with no positive-definite invariant form and no nontrivial finite-dimensional unitary representation.

## What This Simplification Omits

- The full introductions and companion lists, the proofs of the real-rank and signature statements, the detail of the trace-form basis calculation, the physical paragraphs on the GNS carrier and the Lorentz block, the failure-loci section, the summary, the notation table and the further reading.

Kept: the six-row real-form table; the real-rank values and the diagonal Cartan witness; the common complexification; the Killing and trace signatures for every form; the Cartan decomposition of $\mathfrak{sl}_2(\mathbb R)$ with its bracket rules and explicit commutators; the sign-of-exponent criterion; the unitarity argument and the absence of a positive-definite invariant form; and the impossibility of reaching a noncompact form from $\mathbb B$ with its star.
