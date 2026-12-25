# __The Noncompact Material Sectors: Split Directions, Indefinite Forms and the Real Forms of $\mathfrak{gl}_2(\mathbb{C})$__

----> <a href="../articles_physics_simplified/the-noncompact-material-sectors-and-their-physical-reading_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion material sector $\mathbb{B}_{\Phi}\cong\mathfrak u(2)$ is the compact real form of $\mathfrak{gl}_2(\mathbb C)$. The family of material sectors of associative algebras with involution also contains noncompact forms: $\mathfrak u(1,1)\cong\mathfrak u(1)\oplus\mathfrak{sl}_2(\mathbb R)$ and $\mathfrak{gl}_2(\mathbb R)$ from $M_2(\mathbb C)$ with an indefinite conjugate transpose and from the exchange involution on $M_2(\mathbb R)\oplus M_2(\mathbb R)$, the split $\mathfrak{sl}_2(\mathbb R)$ from the split quaternion algebra, the compact $\mathfrak{so}(2)$ from $M_2(\mathbb R)$ with transpose, and the Lorentz algebra $\mathfrak{so}(1,3)$ itself from $M_4(\mathbb R)$ with a transpose of signature $(1,3)$.

This article states what changes when the form is not compact. The algebra and the bracket do not change; the real form does. The Killing form becomes indefinite, the invariant trace form has a mixed signature, the real rank is positive, the split directions exponentiate to boosts and dilations, and the finite-dimensional representations are not unitary in the compact sense. The Cartan and root data are in [The Cartan Subalgebra, the Roots and the Real Forms of the Material Sector](the-cartan-subalgebra-the-roots-and-the-real-forms-of-the-material-sector.html); the classical families are in [The Material Lie Algebras of the Classical Associative Algebras](../articles_maths/the-material-lie-algebras-of-the-classical-associative-algebras.html).

**Conventions.** For an associative algebra $A$ with involution $\sigma$, the material sector is $A^{-}=\{x\in A:\sigma(x)=-x\}$ with the commutator $[x,y]=xy-yx$. The biquaternion notation is the one of [Algebra and Element Conventions](algebra-and-element-conventions.html). The real rank of a real Lie algebra is the dimension of a maximal abelian subalgebra of noncompact (split) elements of a Cartan subalgebra. A real Lie algebra is compact when its Killing form is negative semidefinite and its centre is central; equivalently when its adjoint group is compact.

## The Real Forms and Their Real Ranks

**Theorem (the material sectors of the involutions).** The noncompact forms are reached as material sectors of the following associative algebras with involution.

| real form | real dimension | centre | derived algebra | real rank | compact |
|---|---|---|---|---|---|
| $\mathfrak u(2)$ | $4$ | $\mathbb R$ | $\mathfrak{su}(2)$ | $0$ | yes |
| $\mathfrak u(1,1)$ | $4$ | $\mathbb R$ | $\mathfrak{su}(1,1)\cong\mathfrak{sl}_2(\mathbb R)$ | $1$ | no |
| $\mathfrak{gl}_2(\mathbb R)$ | $4$ | $\mathbb R$ | $\mathfrak{sl}_2(\mathbb R)$ | $1$ | no |
| $\mathfrak{sl}_2(\mathbb R)$ | $3$ | $0$ | $\mathfrak{sl}_2(\mathbb R)$ | $1$ | no |
| $\mathfrak{su}(2)$ | $3$ | $0$ | $\mathfrak{su}(2)$ | $0$ | yes |
| $\mathfrak{so}(2)$ | $1$ | $\mathbb R$ | $0$ | $0$ | yes |

*Proof.* The dimensions, centres and derived algebras are the rows of the real-form table of [The Cartan Subalgebra, the Roots and the Real Forms of the Material Sector](the-cartan-subalgebra-the-roots-and-the-real-forms-of-the-material-sector.html). For the real rank: $\mathfrak u(2)$ and $\mathfrak{su}(2)$ are compact, so the rank is zero; $\mathfrak{so}(2)$ is one-dimensional abelian and compact, rank zero. For $\mathfrak{sl}_2(\mathbb R)$ the Cartan subalgebra is the diagonal line $\mathbb R\operatorname{diag}(1,-1)$, one-dimensional and split, since its exponential $\exp(t\operatorname{diag}(1,-1))=\operatorname{diag}(e^t,e^{-t})$ is unbounded; the real rank is one. For $\mathfrak{gl}_2(\mathbb R)$ and $\mathfrak{u}(1,1)$ the centre is compact, the derived algebra is $\mathfrak{sl}_2(\mathbb R)$, and the rank is the rank of the derived algebra, one.

**Remark (the same complexification).** All real forms in the table complexify to $\mathfrak{gl}_2(\mathbb C)$ (or to $\mathfrak{sl}_2(\mathbb C)$ for the derived algebras). The complexification does not see the signature of the involution: the compact $\mathfrak u(2)$ and the split $\mathfrak{gl}_2(\mathbb R)$ are two real slices of one complex algebra. The real form is the datum of which directions are compact, and it is exactly what the involution fixes.

**Remark (the sign of the invariant form).** The Killing form on the compact $\mathfrak u(2)$ is negative semidefinite with radical $i\mathbb R e_t$; on $\mathfrak{sl}_2(\mathbb R)$ it has signature $(2,1)$; on $\mathfrak{gl}_2(\mathbb R)$ and $\mathfrak{u}(1,1)$ it has signature $(2,1)$ on the derived algebra and vanishes on the centre. The Killing form is negative semidefinite exactly for the compact forms and the compact-derived cases; it is indefinite for the split forms.

## The Trace Form and Its Signature

**Proposition (the trace form).** The nondegenerate invariant symmetric form $\operatorname{tr}(XY)$ has signature:
- $(0,4)$ on $\mathfrak u(2)$ (negative definite; $-\operatorname{tr}(XY)$ is positive definite);
- $(3,1)$ on $\mathfrak{gl}_2(\mathbb R)$;
- $(2,1)$ on $\mathfrak{sl}_2(\mathbb R)$;
- $(1,3)$ on $\mathfrak u(1,1)$ ($-\operatorname{tr}(XY)$ has signature $(3,1)$);
- $(0,1)$ on $\mathfrak{so}(2)$.

*Proof.* In the matrix model of $\mathfrak u(2)$ the anti-Hermitian diagonal basis $iI$, $i\sigma_3$ and the off-diagonal anti-Hermitian matrices give $\operatorname{tr}(X^2)=-\sum\chi_i^2<0$ for real coordinates, so the signature is $(0,4)$. On $\mathfrak{gl}_2(\mathbb R)$ the basis $I,E_{11}-E_{22},E_{12}+E_{21},E_{12}-E_{21}$ is orthogonal for the trace form with values $2,2,2,-2$, giving three positive and one negative; on $\mathfrak{sl}_2(\mathbb R)$ the same three traceless elements give $(2,1)$. On $\mathfrak{u}(1,1)$ the indefinite form has an indefinite trace pairing, with one positive and three negative directions; the sign is reversed by $-\operatorname{tr}$. On $\mathfrak{so}(2)$ the generator rotates with $\operatorname{tr}(X^2)=-2$.

**Remark (the invariant form on the biquaternion sector).** On $\mathbb{B}_{\Phi}$ the form $-\operatorname{tr}(XY)$ is positive definite on all four dimensions, including the centre; the Killing form is the combination that vanishes on the central $ie_t$. The trace form is a choice of a nondegenerate invariant form and not a consequence of the bracket; the Killing form is canonical but degenerate. In the noncompact forms the trace form is indefinite and no positive-definite invariant form exists on the algebra: the compactness criterion is exactly the existence of a positive-definite invariant form (equivalently, of a compact Cartan involution). This is the obstruction that prevents a noncompact material sector from having a positive-definite scalar product on its adjoint module.

## Split Directions, Boosts and Dilations

**Proposition (the Cartan-type split).** For a real form $A^{-}$ the involution $\theta=-\sigma$ on the ambient associative algebra has fixed space $A^{-}$; a Cartan decomposition of the ambient Lie algebra $(A,[\ ,\ ])$ into compact and noncompact parts has $A^{-}$ as one of the two pieces only when $A^{-}$ is compact. For a split form the decomposition is different: in $\mathfrak{sl}_2(\mathbb R)$ the compact part is $\mathfrak{so}(2)=\mathbb R(E_{12}-E_{21})$, the noncompact part is the two-dimensional span of the diagonal $H=\operatorname{diag}(1,-1)$ and the symmetric off-diagonal $E_{12}+E_{21}$, and the bracket rules are
$$
[\mathfrak k,\mathfrak k]\subset\mathfrak k,\qquad [\mathfrak k,\mathfrak p]\subset\mathfrak p,\qquad [\mathfrak p,\mathfrak p]\subset\mathfrak k .
$$

*Proof.* Direct computation: $[E_{12}-E_{21},E_{12}+E_{21}]=2(E_{11}-E_{22})=2H$ and $[E_{12}-E_{21},H]=2(E_{12}+E_{21})$, while $[E_{12}+E_{21},H]=2(E_{12}-E_{21})$ and $[H,E_{12}+E_{21}]=2(E_{12}-E_{21})$; the compact generator is the rotation and the noncompact generators are the boost and the dilation.

**Physical interpretation.** The noncompact directions are the boosts and the dilations. In $\mathfrak{so}(1,3)$ the compact part is the rotation algebra $\mathfrak{so}(3)$ and the noncompact part is the three boosts; the Cartan decomposition of the six-dimensional real algebra has dimension $3+3$, and the real rank is one because the boost Cartan is one-dimensional. The Lorentz algebra is a material sector of $M_4(\mathbb R)$ with the transpose involution of signature $(1,3)$; the compact biquaternion material sector $\mathfrak u(2)$ is not the Lorentz algebra ([The Isomorphisms and Their Dimensions](the-isomorphisms-and-their-dimensions.html)). The split $\mathfrak{sl}_2(\mathbb R)$ is the material sector of the split quaternion algebra with the symplectic involution, and its split Cartan is the dilation generator of the conformal/Möbius action in the corpus's hyperbolic-rotation articles.

**Corollary (the sign of the exponent).** In the compact form every one-parameter subgroup is a rotation, $\exp(tx)$ periodic with compact closure; in the split form the generator $H$ has $\exp(tH)$ unbounded, and the invariant form is indefinite. This is the algebraic distinction between a rotation and a boost and it is carried by the real form and not by the bracket.

## Representations and Unitarity

**Proposition (finite-dimensional unitary representations).** A finite-dimensional complex representation of the compact $\mathfrak u(2)$ can be made unitary; a finite-dimensional complex representation of the noncompact $\mathfrak{sl}_2(\mathbb R)$ or $\mathfrak{gl}_2(\mathbb R)$ of dimension greater than one is not unitary with respect to a positive-definite inner product.

*Proof.* For the compact form, averaging over the compact group $\mathrm U(2)$ produces an invariant positive-definite inner product. For $\mathfrak{sl}_2(\mathbb R)$ the compact generator $\mathfrak k=\mathfrak{so}(2)$ has purely imaginary weights on the finite-dimensional representation, while the split Cartan $H$ has real eigenvalues; if the representation were unitary, the Hermitian generator $iH$ would have purely imaginary spectrum, a contradiction unless all eigenvalues vanish and the representation is trivial. The unitarity defect of the finite-dimensional representations is the content of [The Finite-Dimensional Representations and Their Unitarity Defect](the-finite-dimensional-representations-and-their-unitarity-defect.html) in the Lorentz block, and the same mechanism applies to every split real form.

**The physical reading.** A noncompact material sector has no positive-definite invariant form on its adjoint module and no nontrivial finite-dimensional unitary carrier. It is the algebra of boosts and dilations, not of charges; its Casimir constructed from the Killing form is indefinite, and the physical "norm squared" is indefinite as well. The compact biquaternion sector is the form in which the states of the two-sector formalism live; the noncompact forms are the algebraic home of the Lorentz-like actions and of the non-unitary finite-dimensional representations of the Lorentz group. The phenomenon is not a pathology of the framework: it is the general statement that a noncompact semisimple real Lie algebra has no nontrivial finite-dimensional unitary representation.

## Failure Loci

The biquaternion algebra provides only the compact $\mathfrak u(2)$: its star is a positive involution (the conjugate transpose of $M_2(\mathbb C)$), so its anti-fixed space is compact. The noncompact forms cannot be obtained from $\mathbb B$ with the same star; they require another associative algebra (the split quaternions, $M_2(\mathbb R)$ with a symmetric or symplectic form, $M_4(\mathbb R)$ with an indefinite transpose) or an indefinite involution on the same matrix algebra. The complexification is the same for all forms, so no complex calculation (root system, complex representation theory) distinguishes them. The Killing form is indefinite for every noncompact form, so a positive-definite quadratic Casimir does not exist; a positive-definite invariant form on noncompact material sectors is not available at all. The real rank, compactness and unitarity questions are not decided by the root data and are the specific content of the involution.

## Summary

- The compact biquaternion material sector $\mathfrak u(2)$ is one real form of $\mathfrak{gl}_2(\mathbb C)$; the noncompact forms $\mathfrak u(1,1)\cong\mathfrak u(1)\oplus\mathfrak{sl}_2(\mathbb R)$, $\mathfrak{gl}_2(\mathbb R)$ and $\mathfrak{sl}_2(\mathbb R)$ are material sectors of other associative algebras with other involutions.
- The real rank is zero for the compact forms $\mathfrak u(2)$, $\mathfrak{su}(2)$, $\mathfrak{so}(2)$ and one for the split and indefinite forms; the rank is the dimension of the maximal split Cartan.
- The Killing form is negative semidefinite for the compact forms and indefinite for the split forms; the trace form has signature $(3,1)$ on $\mathfrak{gl}_2(\mathbb R)$, $(2,1)$ on $\mathfrak{sl}_2(\mathbb R)$ and $(1,3)$ on $\mathfrak u(1,1)$ up to sign.
- The split directions are boosts and dilations; they satisfy $[\mathfrak k,\mathfrak k]\subset\mathfrak k$, $[\mathfrak k,\mathfrak p]\subset\mathfrak p$, $[\mathfrak p,\mathfrak p]\subset\mathfrak k$, the Cartan decomposition of the real form.
- A noncompact semisimple real form has no nontrivial finite-dimensional unitary representation; a positive-definite invariant form exists on a material sector exactly for the compact forms.
- **Failure case.** The biquaternion algebra with its star cannot produce a noncompact material sector; the real form is the choice of involution, and the complexification does not see it.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathfrak u(2)$ | Compact material sector; real rank $0$; $\operatorname{tr}(XY)$ negative definite |
| $\mathfrak u(1,1)$ | Indefinite unitary form; $\cong\mathfrak u(1)\oplus\mathfrak{sl}_2(\mathbb R)$; real rank $1$ |
| $\mathfrak{gl}_2(\mathbb R)$ | Split real form; centre $\mathbb R$, derived $\mathfrak{sl}_2(\mathbb R)$; real rank $1$ |
| $\mathfrak{sl}_2(\mathbb R)$ | Split three-dimensional form; real rank $1$ |
| $\mathfrak{so}(2)$ | Compact one-dimensional form; real rank $0$ |
| $\mathfrak k,\mathfrak p$ | Compact and noncompact parts of a Cartan decomposition of a real form |
| Real rank | Dimension of a maximal split abelian subalgebra of a Cartan |
| $K$, $\operatorname{tr}(XY)$ | Killing form; invariant trace form; signatures for the real forms |

## Further Reading

- [The Cartan Subalgebra, the Roots and the Real Forms of the Material Sector](the-cartan-subalgebra-the-roots-and-the-real-forms-of-the-material-sector.html), for the rank-two Cartan and the root system $A_1$.
- [The Material Lie Algebras of the Classical Associative Algebras](../articles_maths/the-material-lie-algebras-of-the-classical-associative-algebras.html), for the orthogonal, unitary and symplectic sectors.
- [Invariant Forms and the Casimir of a Material Lie Algebra](../articles_maths/invariant-forms-and-the-casimir-of-a-material-lie-algebra.html), for the invariant forms and the degeneracy on the centre.
- [The Isomorphisms and Their Dimensions](the-isomorphisms-and-their-dimensions.html), for the distinction between $\mathfrak{so}(1,3)$ and the whole biquaternion algebra.
- Anthony W. Knapp, *Lie Groups Beyond an Introduction* (Birkhäuser, 2nd ed. 2002), for real forms, real rank and the compact/noncompact Cartan decomposition.
- Sigurdur Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces* (Academic Press, 1978), for the Killing form and the compactness criterion.
- James E. Humphreys, *Introduction to Lie Algebras and Representation Theory* (Springer, 1972), for the finite-dimensional representation theory used in the unitarity argument.
