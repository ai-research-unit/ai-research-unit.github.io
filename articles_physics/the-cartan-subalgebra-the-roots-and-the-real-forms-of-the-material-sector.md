# __The Cartan Subalgebra, the Roots and the Real Forms of the Material Sector__

----> <a href="../articles_physics_simplified/the-cartan-subalgebra-the-roots-and-the-real-forms-of-the-material-sector_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The material sector of the biquaternion algebra is the compact real Lie algebra $\mathbb{B}_{\Phi}\cong\mathfrak{u}(2)$, of real dimension four. Its Cartan subalgebra has rank two, its complexification is $\mathfrak{gl}_2(\mathbb C)$, and its root system is $A_1$ together with a two-dimensional zero weight space. The real forms reached as material sectors of associative algebras with involution include the compact $\mathfrak{u}(2)$ and the noncompact $\mathfrak{u}(1,1)$ and $\mathfrak{gl}_2(\mathbb R)$, and the two real forms of $\mathfrak{sl}_2(\mathbb C)$ are the compact $\mathfrak{su}(2)$ and the split $\mathfrak{sl}_2(\mathbb R)$.

This article is the physics companion of [The Cartan Subalgebras, the Roots and the Real Forms of a Material Lie Algebra](../articles_maths/the-cartan-subalgebras-the-roots-and-the-real-forms-of-a-material-lie-algebra.html). It does not repeat the Lorentz computation of [The Cartan Subalgebra, the Roots and the Three Real Forms](the-cartan-subalgebra-the-roots-and-the-three-real-forms.html), which concerns $\mathfrak{so}(1,3)$ and whose complexification is $\mathfrak{sl}_2(\mathbb C)\oplus\mathfrak{sl}_2(\mathbb C)$ and not $\mathfrak{gl}_2(\mathbb C)$. The two problems share the root $A_1$ of the rotation subalgebra and are otherwise different root data.

**Conventions.** The algebra is $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$, the element is $\tilde Q$, the involution is Hermitian conjugation ${}^{*}$, the material sector is $\mathbb{B}_{\Phi}=\{x:x^{*}=-x\}$, with basis $ie_t,\vec e_x,\vec e_y,\vec e_z$. The commutator is $[\vec e_a,\vec e_b]=2\varepsilon_{abc}\vec e_c$ and $ie_t$ is central. The matrix model has $\mathsf M_2(\vec e_a)=-i\sigma_a$ and $\mathsf M_2(ie_t)=iI$. A root $\alpha$ is an element of the dual of the complexified Cartan, acting on a root vector $x$ by $\operatorname{ad}_{H}x=\alpha(H)x$.

## The Algebra and Its Complexification

The material sector is the anti-Hermitian part of $\mathbb B$, the fixed space of $\flat=-(\cdot)^{*}$. Its basis and bracket are

$$
\mathbb{B}_{\Phi}=\operatorname{span}_{\mathbb R}\{ie_t,\vec e_x,\vec e_y,\vec e_z\},
\qquad
[\vec e_a,\vec e_b]=2\varepsilon_{abc}\vec e_c,
\qquad
[ie_t,\cdot]=0 .
$$

As a real Lie algebra it is the direct sum $\mathfrak u(2)=\mathfrak u(1)\oplus\mathfrak{su}(2)$: the line $i\mathbb R e_t$ is the centre, and the vector part $V=\operatorname{span}_{\mathbb R}\{\vec e_x,\vec e_y,\vec e_z\}$ is the derived algebra, $\mathfrak{su}(2)$. The centre is one-dimensional and the derived algebra is simple of dimension three, so the algebra is reductive and not semisimple.

**Proposition (the complexification).** The complexification of $\mathbb{B}_{\Phi}$ is $\mathfrak{gl}_2(\mathbb C)$, of complex dimension four.

*Proof.* Extending scalars multiplies the real dimension by two, and in the matrix model the complex span of $iI$ and $-i\sigma_a$ ($a=1,2,3$) is the span of $I$ and the matrices $iI,\sigma_a$, which is $M_2(\mathbb C)$: the identity and the three Pauli matrices form a complex basis of $M_2(\mathbb C)$. Hence $\mathbb{B}_{\Phi}\otimes_{\mathbb R}\mathbb C\cong\mathfrak{gl}_2(\mathbb C)$ with the bracket of the matrix algebra.

**Remark (what complexification keeps).** The complexification is a property of the algebra and is the same for every real form. The root system, the Cartan complexified and the Weyl group are computed on $\mathfrak{gl}_2(\mathbb C)$; the real form is a separate datum and decides which root vectors are real and which directions are compact. This is why the compact $\mathfrak u(2)$ and the split forms of the next section share one root system.

## The Cartan Subalgebra

**Theorem (the Cartan of the material sector).** The subalgebra
$$
\mathfrak h=\operatorname{span}_{\mathbb R}\{ie_t,\vec e_z\}
$$
is a Cartan subalgebra of $\mathbb{B}_{\Phi}\cong\mathfrak u(2)$, of rank $2$. Its complexification is the diagonal subalgebra
$$
\mathfrak h_{\mathbb C}=\operatorname{span}_{\mathbb C}\{ie_t,\vec e_z\}
=\left\{\begin{pmatrix}a&0\\0&d\end{pmatrix}:a,d\in\mathbb C\right\}.
$$

*Proof.* In the matrix model $iI$ and $i\sigma_3=\operatorname{diag}(i,-i)$ are diagonal and anti-Hermitian; they commute and span a two-dimensional real subspace of the diagonal anti-Hermitian matrices. The diagonal anti-Hermitian matrices are all of the form $i\operatorname{diag}(t_1,t_2)$, which is a linear combination of $iI$ and $\operatorname{diag}(i,-i)$; since $\vec e_z=-i\sigma_3=-\operatorname{diag}(i,-i)$ up to sign, the span is exactly $\mathfrak h$. An element of $\mathfrak{su}(2)$ commuting with the diagonal matrices is diagonal and anti-Hermitian, hence in $\mathfrak h$; the centre is in every abelian subalgebra. So the subalgebra is maximal abelian and self-normalising, of dimension two.

**Corollary (the rank formula).** For a reductive algebra the rank is the rank of the derived algebra plus the dimension of the centre. Here $\operatorname{rank}\mathfrak{su}(2)=1$ and $\dim\mathfrak z=1$, so the rank is $2$. The rank of $\mathfrak{su}(2)$ is carried by the material direction $\vec e_z$; the central direction $ie_t$ is in every Cartan subalgebra of $\mathfrak u(2)$.

**The two neutral directions.** In the electroweak reading the Cartan is the neutral plane of two commuting generators. Before mixing the plane is spanned by the abelian $B$ direction, the centre $ie_t$, and the $W_3$ direction, the material Cartan generator $\tfrac12\vec e_z$; the photon and the $Z$ are two orthogonal combinations of the same plane, the rotation angle being the Weinberg angle ([The $W$, $Z$ and $W_R$ Bosons in Biquaternionic Form](the-w-and-z-bosons-in-biquaternionic-form.html), §*The Cartan Decomposition of $\mathrm{U}(2)$*). The algebra supplies a two-dimensional Cartan and no preferred basis of it: the choice of the material Cartan direction is a choice of maximal torus of the internal $\mathfrak{su}(2)$, and the mixing rotates that choice.

**Remark (the member written here is one of a family).** The Cartan $\mathfrak h=\operatorname{span}_{\mathbb R}\{ie_t,\vec e_z\}$ is the member at the axis $\vec u_{\mathrm r}=\vec e_z$ of a family indexed by $\mathbb{RP}^{2}$: a declared axis fixes the member $\mathcal M_{\vec u_{\mathrm r}}=\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$, any two distinct members meet exactly in the centre $i\mathbb R e_t$, and the family is a single orbit of the unitary group with stabiliser $\mathbb T^{2}\rtimes\mathbb Z_{2}$; the congruence does not preserve it. The family, its Weyl group and the cone it meets is [The Cartan Subalgebras of the Material Sector over the Declared Axes](the-cartan-subalgebras-of-the-material-sector-over-the-declared-axes.html). The roots, the root spaces and the real forms below are read at the member written here; the axis $\vec e_z$ is a frame choice and not a datum the algebra supplies.

## The Roots and the Root Spaces

**Proposition (the roots).** On the complexified Cartan $\mathfrak h_{\mathbb C}$ the nonzero roots are
$$
\alpha_{12}(H)=a-d,\qquad \alpha_{21}(H)=d-a
$$
for $H=\operatorname{diag}(a,d)$, with $\alpha_{21}=-\alpha_{12}$. In the basis $\{ie_t,\vec e_z\}$ the root values are $\alpha_{\pm}(ie_t)=0$ and $\alpha_{\pm}(\vec e_z)=\mp 2i$. The root spaces are one-dimensional, spanned by the off-diagonal matrices, and the zero weight space is the Cartan itself, of dimension two.

*Proof.* For $H=\operatorname{diag}(a,d)$ the adjoint action on the matrix unit $E_{12}$ is $(a-d)E_{12}$ and on $E_{21}$ is $(d-a)E_{21}$; the diagonal matrices commute with $H$. In the basis of $\mathbb B$ the same two root vectors are proportional to $\vec e_x\pm i\vec e_y$: with $\mathsf M_2(\vec e_x)=-i\sigma_1$ and $\mathsf M_2(\vec e_y)=-i\sigma_2$, the combination $\vec e_x+i\vec e_y$ is a multiple of $E_{12}$ (up to the factor $i$), and $\vec e_x-i\vec e_y$ is a multiple of $E_{21}$. On $ie_t$ the diagonal entries are equal, so the difference vanishes; on $\vec e_z$ the difference is $\mp 2i$.

**Corollary (the root system and the Weyl group).** The root system is $A_1$, of rank one, with two roots $\pm\alpha$; the Weyl group is generated by the reflection in the unique direction, of order two. The zero weight of multiplicity two is the Cartan and is carried by the centre and the diagonal material generator. The Weyl group acts on the material direction and fixes the centre.

*Proof.* The two roots are opposite and one-dimensional, which is the definition of $A_1$ as a root system of a rank-one semisimple algebra; the reflection sends $\alpha$ to $-\alpha$ and hence acts on $\vec e_z$ by sign, while it fixes the central $ie_t$ because every root vanishes there.

**The Killing form on the Cartan.** Evaluated in the defining two-dimensional representation, the Killing form of $\mathbb B$ read as a real Lie algebra is
$$
K(\vec e_a,\vec e_b)=-16\,\delta_{ab},
\qquad
K(i\vec e_a,i\vec e_b)=+16\,\delta_{ab},
\qquad
K(ie_t,\cdot)=K(e_t,\cdot)=0 .
$$
Hence on the material sector $K$ is negative semidefinite with radical $i\mathbb R e_t$; it is negative definite on the derived algebra $\mathfrak{su}(2)$ and blind to the centre. The root $A_1$ is the root system of the semisimple part; a root is defined on the Cartan of the semisimple part and extended by zero to the centre, so the centre carries no root and no nondegenerate Killing pairing. A nondegenerate invariant form is a choice ([Invariant Forms and the Casimir of a Material Lie Algebra](../articles_maths/invariant-forms-and-the-casimir-of-a-material-lie-algebra.html)); $-\operatorname{tr}(XY)$ is positive definite on all of $\mathfrak u(2)$ and restricts to a positive multiple of the Killing form on $\mathfrak{su}(2)$.

## The Real Forms and the Material Sectors That Realize Them

**Theorem (the real forms of $\mathfrak{gl}_2(\mathbb C)$).** Up to isomorphism of real Lie algebras, the real forms of $\mathfrak{gl}_2(\mathbb C)$ are the compact $\mathfrak u(2)$ and the split $\mathfrak{gl}_2(\mathbb R)$; the form $\mathfrak u(1,1)$ is isomorphic to $\mathfrak{gl}_2(\mathbb R)$.

*Proof.* Write $\mathfrak{gl}_2(\mathbb C)=\mathfrak{sl}_2(\mathbb C)\oplus\mathbb C I$. The real forms of $\mathfrak{sl}_2(\mathbb C)$ are $\mathfrak{su}(2)$ and $\mathfrak{sl}_2(\mathbb R)$; the centre has the real forms $\mathbb R I$ and $i\mathbb R I$, both abelian of dimension one. The combinations $\mathfrak{su}(2)\oplus i\mathbb R I=\mathfrak u(2)$ and $\mathfrak{sl}_2(\mathbb R)\oplus i\mathbb R I=\mathfrak u(1,1)$ are the unitary forms, and $\mathfrak{su}(2)\oplus\mathbb R I\cong\mathfrak u(2)$, $\mathfrak{sl}_2(\mathbb R)\oplus\mathbb R I=\mathfrak{gl}_2(\mathbb R)$ via $I\mapsto iI$; hence two isomorphism classes.

**Theorem (the real forms of $\mathfrak{sl}_2(\mathbb C)$).** Up to real isomorphism the real forms of $\mathfrak{sl}_2(\mathbb C)$ are the compact $\mathfrak{su}(2)$ and the split $\mathfrak{sl}_2(\mathbb R)\cong\mathfrak{su}(1,1)$.

*Proof.* The classification is by the sign of the Killing form: negative definite gives the compact form, indefinite gives a split form, and in dimension three over $\mathbb R$ the split form is unique and is $\mathfrak{sl}_2(\mathbb R)$; the identification $\mathfrak{su}(1,1)\cong\mathfrak{sl}_2(\mathbb R)$ is the classical three-dimensional isomorphism of signature $(2,1)$.

**Theorem (the material sectors of the standard involutions).** The real forms above are reached as anti-fixed spaces $A^{-}=\{x\in A:\sigma(x)=-x\}$ of the following associative algebras with involution.

| associative $A$ | involution $\sigma$ | $A^{-}$ | real rank | compact |
|---|---|---|---|---|
| $M_2(\mathbb C)$ | conjugate transpose | $\mathfrak u(2)$ | $0$ | yes |
| $M_2(\mathbb C)$ | indefinite conjugate transpose, signature $(1,1)$ | $\mathfrak u(1,1)\cong\mathfrak u(1)\oplus\mathfrak{sl}_2(\mathbb R)$ | $1$ | no |
| $M_2(\mathbb R)\oplus M_2(\mathbb R)$ | exchange $(X,Y)\mapsto(Y^{\mathsf T},X^{\mathsf T})$ | $\mathfrak{gl}_2(\mathbb R)$ | $1$ | no |
| $\mathbb H$ | quaternion conjugation | $\mathfrak{su}(2)$ | $0$ | yes |
| $\mathbb H_{\mathrm{spl}}\cong M_2(\mathbb R)$ | symplectic involution | $\mathfrak{sl}_2(\mathbb R)$ | $1$ | no |
| $M_2(\mathbb R)$ | transpose | $\mathfrak{so}(2)$ | $0$ | yes |

*Proof of the rows.* The first and third are the unitary and orthogonal rows computed in [The Material Lie Algebras of the Classical Associative Algebras](../articles_maths/the-material-lie-algebras-of-the-classical-associative-algebras.html). For the indefinite form $(X,Y)=X^{\dagger}JY$ with $J=\operatorname{diag}(1,-1)$, the anti-fixed equation $X^{\dagger}J=-JX$ is the defining equation of $\mathfrak u(1,1)$, of real dimension four and derived algebra $\mathfrak{su}(1,1)\cong\mathfrak{sl}_2(\mathbb R)$. For the split quaternion algebra the symplectic involution has anti-fixed space of dimension three, isomorphic to $\mathfrak{sl}_2(\mathbb R)$. The last row is a direct computation on $2\times2$ real matrices: $X+X^{\mathsf T}=0$ is the one-dimensional algebra of rotations, $\mathfrak{so}(2)$.

**Real rank and compactness.** The real rank of a real form is the dimension of a maximal abelian subalgebra of noncompact (split) elements of a Cartan subalgebra of $A^-$. It is zero exactly for a compact form. The biquaternion star, being a positive involution on $M_2(\mathbb C)$ (the conjugate transpose), gives the compact form $\mathfrak u(2)$; every other real form in the table requires a different associative algebra or a different involution. The three-dimensional $\mathfrak{so}(1,3)$ of the Lorentz articles is also a material sector, of $M_4(\mathbb R)$ with the transpose involution of signature $(1,3)$, of real rank $1$; it is not the material sector of $\mathbb B$.

## The Comparison with the Lorentz Algebra

**Proposition (two different complexifications).** The complexification of $\mathbb{B}_{\Phi}$ is $\mathfrak{gl}_2(\mathbb C)$, of complex dimension four, with root system $A_1$ and a zero weight of multiplicity two. The complexification of $\mathfrak{so}(1,3)$ is $\mathfrak{sl}_2(\mathbb C)\oplus\mathfrak{sl}_2(\mathbb C)$, of complex dimension six, with root system $A_1\times A_1$ and no centre. The algebras are not isomorphic.

*Proof.* The first complexification is the matrix model of the preceding section. For the Lorentz algebra $\mathfrak{so}(1,3)\otimes_{\mathbb R}\mathbb C\cong\mathfrak{so}(4,\mathbb C)\cong\mathfrak{sl}_2(\mathbb C)\oplus\mathfrak{sl}_2(\mathbb C)$ by the standard $D_2$ isomorphism; the dimension is six and the centre vanishes, whereas $\mathfrak{gl}_2(\mathbb C)$ has dimension four and a one-dimensional centre. The root data agree only in the shared $A_1$ factor, which is the complexified rotation subalgebra.

**Corollary (the shared factor).** The rotation subalgebra $\mathfrak{su}(2)\subset\mathbb{B}_{\Phi}$ and the rotation subalgebra $\mathfrak{so}(3)\subset\mathfrak{so}(1,3)$ complexify to the same $\mathfrak{sl}_2(\mathbb C)=A_1$; this is the one common piece of the two root data. The extra $A_1$, the central $\mathfrak{gl}_1$, and the different real forms are what separate them.

## The Physical Interpretation

**The Cartan and the neutral states.** The two elements of the Cartan correspond to the two neutral fields. The central $ie_t$ is the abelian direction; a root vanishes on it, so the abelian factor carries no weight and does not transport a charged root vector. The material direction $\vec e_z$ is the Cartan of the non-abelian factor; the root values on it are the $\pm1$ charges of the charged combinations $\vec e_x\pm i\vec e_y$, which are the $W_{\pm}$ of the electroweak article. The triplet of weights $-1,0,+1$ of the adjoint action $\mathrm{ad}_{i\vec e_z}$ is the $W_+,Z,W_-$ content of the vector multiplet ([Integer-Spin Quantization and the Adjoint Action on the Material Sector in Biquaternionic Form](integer-spin-quantization-and-the-adjoint-action-on-the-material-sector-in-biquaternionic-form.html)).

**The zero weight is not a symmetry.** The two-dimensional zero weight space is the Cartan, and the two neutral directions are not degenerate in the algebra: they are independent generators and the algebra selects no mixing. The mixing of the photon and the $Z$ is a rotation of the Cartan plane and is a choice, made by the weak interaction and recorded in the physics article; the root data know nothing of the angle. Likewise the masses of the neutral states are not supplied by the root data.

**Real rank and the sign of the form.** The compact form has real rank zero and a negative definite Killing form; its generators are the compact directions whose exponentials are rotations. The noncompact forms have real rank at least one and an indefinite Killing form; their split directions exponentiate to boosts and dilations. The biquaternion sector is the compact form because the star is a positive involution; the Lorentz algebra of the same family is the signature-$(1,3)$ real form and its split directions are the boosts. A noncompact form has no positive-definite invariant form from the Killing form and no finite-dimensional unitary representation with nontrivial action.

**The parity lock is not root data.** The condition $q\equiv2j\pmod2$ on the charges of a representation is a statement about the quotient group $\mathrm U(2)=(SU(2)\times \mathrm U(1))/\mathbb Z_2$ and not about the Lie algebra $\mathfrak u(2)$; it is the central character on the kernel element $(-1,-I)$. The root data of $\mathfrak{gl}_2(\mathbb C)$ are the same for the cover $\mathbb R\times SU(2)$ and for the quotient, and the Lie algebra alone has independent spin and charge ([The Finite-Dimensional Representations of a Material Lie Algebra](../articles_maths/the-finite-dimensional-representations-of-a-material-lie-algebra.html), §*The Lie Algebra without the Quotient*). The lock is discussed with the central extensions in [Central Extensions of the Material Lie Algebra: $H^2(\mathfrak{u}(2);\mathbb R)=0$ and the Parity Lock Outside It](central-extensions-of-the-material-lie-algebra-and-the-parity-lock.md).

## Failure Loci

The article states the root data of the material sector and not those of the Lorentz algebra, which are the subject of [The Cartan Subalgebra, the Roots and the Three Real Forms](the-cartan-subalgebra-the-roots-and-the-three-real-forms.html); the two complexifications are not isomorphic and the common $A_1$ is only the rotation factor. The root system is a property of the complexification, so it does not distinguish the real forms: the compact $\mathfrak u(2)$, the split $\mathfrak u(1,1)\cong\mathfrak{gl}_2(\mathbb R)$ and the three-dimensional forms all share the same complex root data. The real rank and the compactness are read from the involution and not from the roots. The mass mixing and the parity lock are outside the root data, and the article does not derive either.

## Summary

- The material sector $\mathbb{B}_{\Phi}\cong\mathfrak u(2)$ has a Cartan subalgebra $\mathfrak h=\operatorname{span}_{\mathbb R}\{ie_t,\vec e_z\}$ of rank two; its complexification is the diagonal Cartan of $\mathfrak{gl}_2(\mathbb C)$.
- The root system is $A_1$, with roots $\pm\alpha$ vanishing on the centre and taking the values $\mp2i$ on $\vec e_z$; the root vectors are the combinations $\vec e_x\pm i\vec e_y$; the zero weight space is the Cartan, of dimension two, and the Weyl group has order two.
- The Killing form is negative definite on $\mathfrak{su}(2)$, negative semidefinite with radical $i\mathbb R e_t$ on the material sector, and vanishes on the centre; a nondegenerate invariant form is a choice of the trace form.
- The real forms of $\mathfrak{gl}_2(\mathbb C)$ are $\mathfrak u(2)$ and $\mathfrak{gl}_2(\mathbb R)\cong\mathfrak u(1,1)$; the real forms of $\mathfrak{sl}_2(\mathbb C)$ are $\mathfrak{su}(2)$ and $\mathfrak{sl}_2(\mathbb R)\cong\mathfrak{su}(1,1)$. The biquaternion star gives only the compact $\mathfrak u(2)$; the noncompact forms come from other associative algebras or other involutions.
- The Lorentz algebra $\mathfrak{so}(1,3)$ has complexification $\mathfrak{sl}_2(\mathbb C)\oplus\mathfrak{sl}_2(\mathbb C)$ and root system $A_1\times A_1$; it is a material sector of $M_4(\mathbb R)$ with an indefinite transpose involution and not of $\mathbb B$.
- **Failure case.** The root data do not separate the real forms and do not produce the mass mixing or the parity lock; the compact and noncompact forms share one complex root system.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\Phi}$ | Material sector; anti-Hermitian part of $\mathbb B$; $\cong\mathfrak u(2)$ |
| $ie_t,\vec e_z$ | Basis of the Cartan subalgebra $\mathfrak h$ |
| $\mathfrak h_{\mathbb C}$ | Complexified Cartan, the diagonal of $\mathfrak{gl}_2(\mathbb C)$ |
| $\alpha_{\pm}$ | Roots of $\mathfrak{gl}_2(\mathbb C)$ on $\mathfrak h_{\mathbb C}$; $\alpha_{\pm}(ie_t)=0$, $\alpha_{\pm}(\vec e_z)=\mp2i$ |
| $\vec e_x\pm i\vec e_y$ | Root vectors, proportional to $E_{12}$ and $E_{21}$; charged combinations |
| $K$ | Killing form; $K(\vec e_a,\vec e_b)=-16\delta_{ab}$, $K(ie_t,\cdot)=0$ |
| $A^{-}$ | Anti-fixed space of an associative algebra with involution |
| $\mathfrak u(1,1)$ | Indefinite unitary form; $\cong\mathfrak u(1)\oplus\mathfrak{sl}_2(\mathbb R)$ |
| Real rank | Dimension of the maximal split (noncompact) abelian subalgebra of a Cartan |
| $q\equiv2j\pmod2$ | Parity lock; a condition on the group quotient $\mathrm U(2)$, not on $\mathfrak u(2)$ |

## Further Reading

- [The Cartan Subalgebras, the Roots and the Real Forms of a Material Lie Algebra](../articles_maths/the-cartan-subalgebras-the-roots-and-the-real-forms-of-a-material-lie-algebra.html), for the general derivation and the real-form tables.
- [The Material Lie Algebras of the Classical Associative Algebras](../articles_maths/the-material-lie-algebras-of-the-classical-associative-algebras.html), for the orthogonal, unitary and symplectic families as material sectors.
- [Invariant Forms and the Casimir of a Material Lie Algebra](../articles_maths/invariant-forms-and-the-casimir-of-a-material-lie-algebra.html), for the invariant forms and the Casimir on the reductive sector.
- [The Finite-Dimensional Representations of a Material Lie Algebra](../articles_maths/the-finite-dimensional-representations-of-a-material-lie-algebra.html), for the spin and charge labels and the group quotient.
- [The Cartan Subalgebras of the Material Sector over the Declared Axes](the-cartan-subalgebras-of-the-material-sector-over-the-declared-axes.html), the family the member written here belongs to.
- [The Cartan Subalgebra, the Roots and the Three Real Forms](the-cartan-subalgebra-the-roots-and-the-three-real-forms.html), for the Lorentz algebra and its $A_1\times A_1$ root system.
- [The $W$, $Z$ and $W_R$ Bosons in Biquaternionic Form](the-w-and-z-bosons-in-biquaternionic-form.html), for the two neutral directions and the mixing angle.
- Sigurdur Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces* (Academic Press, 1978), for Cartan subalgebras, roots, real forms and real rank.
- James E. Humphreys, *Introduction to Lie Algebras and Representation Theory* (Springer, 1972), for the root-space decomposition and the Weyl group of $\mathfrak{sl}_2$.
- Anthony W. Knapp, *Lie Groups Beyond an Introduction* (Birkhäuser, 2nd ed. 2002), for the classification of real forms of the classical Lie algebras and the material sectors as anti-fixed spaces.
