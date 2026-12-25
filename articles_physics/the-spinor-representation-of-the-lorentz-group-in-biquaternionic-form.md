# __The Spinor Representation of the Lorentz Group in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-spinor-representation-of-the-lorentz-group-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The companion articles have established the biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ as the home of the Lorentz rotors, and the spinor module $S=\mathbb{C}^2$, realized inside the algebra as the carrier $\mathbb{B}\cdot\tfrac12(e_t+i\vec u)$, as the module on which those rotors act one-sidedly. The present article treats the **spinor representation** as a representation in its own right: what it is, which representations sit beside it, and — the question this article is written to answer — how far the finite-dimensional representation theory of $SL(2,\mathbb{C})$ can be carried by the algebra $\mathbb{B}$ before a larger carrier is required.

Three claims organize the discussion. First, the spinor representation is the defining two-dimensional representation $(\tfrac12,0)$, and its complex conjugate $(0,\tfrac12)$ is the second, inequivalent fundamental representation; these two are the two **chiralities**, and they are the only two-dimensional irreducible representations. Second, the four-vector representation $(\tfrac12,\tfrac12)$ is the tensor product of the two values, and the algebra $\mathbb{B}$ itself carries it, under conjugation rather than under multiplication. Third, the algebra stops there: the higher $(s,s_2)$ representations are not carried by $\mathbb{B}$ and each requires a larger module built from tensor powers of the spinor module.

The third claim is the one with content, and it is checked rather than assumed. The two parents already classify the finite-dimensional representations by the pair $(s,s_2)$ and develop the module and its bilinear pairings; neither asks which of those representations the algebra can actually carry. That is the subject of the last two sections.


## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the spinor representation, its conjugate and the tensor product rule | [Biquaternion Rotations and Lorentz Transformations](../articles_maths/biquaternion-rotations-and-lorentz-transformations.html) |
| the spin-half biquaternion space | [Introduction to the Spin-Half Biquaternion Space](../articles_maths/the-spin-half-biquaternion-space.html) |
| the Clebsch–Gordan decomposition of the biquaternion algebra | [The Clebsch–Gordan Decomposition of the Biquaternion Algebra](../articles_maths/the-clebsch-gordan-decomposition-of-the-biquaternion-algebra.html) |
| the tensor products of biquaternion algebras | [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html) |
| the category of modules and the simple module | [The Category of Modules in the Biquaternion Algebra](../articles_maths/the-category-of-modules-in-the-biquaternion-algebra.html) |
| the minimal left ideals | [The Minimal Left Ideals of the Biquaternion Algebra](../articles_maths/the-minimal-left-ideals-of-the-biquaternion-algebra.html) |

## The Spinor Representation and Its Carrier

A **spinor** is an element of the two-dimensional complex vector space $S=\mathbb{C}^2$, written as a column. The algebra acts on $S$ by matrix multiplication through $\mathsf{M}_2$, and the unit-norm biquaternions $\tilde U_{\mathrm{lor}}$, which implement the Lorentz transformations, form the group

$$
SL(2,\mathbb{C})=\{\tilde U_{\mathrm{lor}}\in\mathbb{B}:\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t\}\cong\{g\in M_2(\mathbb{C}):\det g=1\},
$$

which acts on it by **left multiplication**,

$$
\boxed{\;\tilde{Ξ} \;\longmapsto\; \mathsf{M}_2(\tilde U_{\mathrm{lor}})\,\tilde{Ξ},
\qquad \tilde U_{\mathrm{lor}}\in SL(2,\mathbb{C}),\quad \tilde{Ξ}\in S\;}.
$$

This is the **spinor representation** of the Lorentz group. Its carrier $S$ is the unique simple module of the algebra $\mathbb{B}\cong M_2(\mathbb{C})$, realized inside $\mathbb{B}$ as the carrier $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$, which is closed under left multiplication because $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec u_{\mathrm r})$ is primitive; the detailed construction, together with the bilinear pairings on $S$, belongs to the companion article on the spinor module and is used here without repetition. Here $i\vec u_{\mathrm r}$ is a root of $+1$, $(i\vec u_{\mathrm r})^2=e_t$, and $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are its two associated idempotents; the axis is the particular spatial direction, the state's own Bloch vector, supplied by the state and not by the algebra, and $\vec u_{\mathrm r}=\vec e_z$ is the worked example.

Three properties of the representation are worth stating at once, because they distinguish it from the representations a physics reader meets first.

**It is irreducible.** Since $\mathbb{B}$ is simple, it has exactly one simple module up to isomorphism, and Schur's lemma gives $\mathrm{End}_{\mathbb{B}}(S)=\mathbb{C}$. The module $S$ carries no proper submodule, so the spinor representation is irreducible.

**It is faithful.** The kernel of the action is trivial: $\mathsf{M}_2(-e_t)=-I_2$, so $\pm\tilde U_{\mathrm{lor}}$ act differently on every spinor. This is in contrast with the four-vector action $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ on $\mathbb{B}_{\Phi}$, whose kernel is $\{\pm e_t\}$. The spinor representation is a representation of the double cover $SL(2,\mathbb{C})$ that does **not** descend to $SO_{+}(1,3)$.

**It is not $*$-unitary.** A finite-dimensional $*$-unitary representation of a real Lie algebra $\mathfrak{g}$ maps every generator to an anti-self-adjoint operator, because each one-parameter subgroup is $*$-unitary. Every finite-dimensional representation of $SL(2,\mathbb{C})$ is complex-linear, so the boost generator $B_{\mathrm{boost},k}=i\vec e_{\imath}$ is represented by $\rho(B_{\mathrm{boost},k})=i\rho(\vec e_{\imath})$. If $\rho(\vec e_{\imath})$ is anti-self-adjoint then

$$
\rho(B_{\mathrm{boost},k})^{\dagger}=(-i)\rho(\vec e_{\imath})^{\dagger}=(-i)\bigl(-\rho(\vec e_{\imath})\bigr)=i\rho(\vec e_{\imath})=\rho(B_{\mathrm{boost},k}),
$$

so $\rho(B_{\mathrm{boost},k})$ is Hermitian; anti-self-adjointness then forces $\rho(B_{\mathrm{boost},k})=0$. The boost generators and their brackets generate the whole Lie algebra, so $\rho=0$. Hence the only finite-dimensional $*$-unitary representation of $SL(2,\mathbb{C})$ is the trivial one, and the spinor representation is non-$*$-unitary.

The obstruction is visible concretely on $S$. The standard Hermitian form $h(\tilde{Ξ},\xi_{\mathrm{alt}})=\tilde{Ξ}^{\dagger}\xi_{\mathrm{alt}}$ is invariant under the rotation subgroup $SU(2)$ but not under a boost, with $\theta_{\mathrm{rap}}$ the rapidity $\tanh\theta_{\mathrm{rap}}=v$, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u$, because

$$
h(\tilde U_{\Psi,\mathrm b}\tilde{Ξ},\tilde U_{\Psi,\mathrm b}\xi_{\mathrm{alt}})=\tilde{Ξ}^{\dagger}\tilde U_{\Psi,\mathrm b}^{*}\tilde U_{\Psi,\mathrm b}\,\xi_{\mathrm{alt}},
\qquad \tilde U_{\Psi,\mathrm b}^{*}\tilde U_{\Psi,\mathrm b}=\tilde U_{\Psi,\mathrm b}^{2}=\cosh\theta_{\mathrm{rap}}+i\sinh\theta_{\mathrm{rap}}\,\vec u\neq e_t .
$$

For example, on a boost along $\vec e_z$ the operator $\tilde U_{\Psi,\mathrm b}^{*}\tilde U_{\Psi,\mathrm b}$ is $\mathrm{diag}(\exp(\theta_{\mathrm{rap}}),\exp(-\theta_{\mathrm{rap}}))$, which differs from the identity for every $\theta_{\mathrm{rap}}\neq0$. The invariant bilinear form on $S$ is instead the antisymmetric $\varepsilon(\tilde{Ξ},\xi_{\mathrm{alt}})=\tilde{Ξ}^T\epsilon\xi_{\mathrm{alt}}$, which is symplectic rather than Hermitian.

## The Two Fundamental Representations Are the two values

The **conjugate** of a representation $\rho$ on a complex vector space is the representation $\bar\rho$ on the same space with the conjugate complex structure, $\bar\rho(\tilde U_{\mathrm{lor}})=\overline{\rho(\tilde U_{\mathrm{lor}})}$. Applied to the spinor representation, conjugation gives a second two-dimensional irreducible representation, the **right-handed** spinor $\bar{S}$, with action

$$
\xi \;\longmapsto\; \overline{\mathsf{M}_2(\tilde U_{\mathrm{lor}})}\,\xi,
$$

which is equivalent to $\xi\mapsto\mathsf{M}_2(\tilde U_{\mathrm{lor}}{}^{*})\xi$, where $\tilde U_{\mathrm{lor}}{}^{*}$ is the complex conjugate of the biquaternion. The two modules $S$ and $\bar{S}$ are the two **values**; they are exchanged by parity, and they are the two fundamental (defining) representations of $SL(2,\mathbb{C})$.

They are **inequivalent**. To see this without appealing to the label, complexify the Lie algebra and use the two commuting $\mathfrak{su}(2)$ halves generated by $N_{\imath,\pm}=\tfrac12(\vec e_{\imath}\pm\mathsf{i}\,i\vec e_{\imath})$, where $\mathsf{i}$ is the complexification unit and is distinct from the scalar imaginary $i$ as an algebra element. On a complex module the complexification acts complex-linearly, so $\mathsf{i}$ acts by the module's own complex structure. With the generators of $SL(2,\mathbb{C})$ represented on $S$ by $\vec e_{\imath}\mapsto-i\sigma_{\imath}$ and $i\vec e_{\imath}\mapsto\sigma_{\imath}$, a direct computation gives

$$
N_{\imath,+}\mapsto 0, \qquad N_{\imath,-}\mapsto -i\sigma_{\imath},
\qquad \text{so} \qquad \Omega_+ = \sum_{\imath\in\{x,y,z\}}(N_{\imath,+})^2 \mapsto 0, \quad \Omega_-=\sum_{\imath\in\{x,y,z\}}(N_{\imath,-})^2 \mapsto -3I_2 .
$$

On the conjugate module the two Casimirs are interchanged, $\Omega_+\mapsto-3I_2$, $\Omega_-\mapsto0$. Since $\Omega_+$ and $\Omega_-$ are invariants, the ordered pair of eigenvalues is an invariant; $(0,-3)$ and $(-3,0)$ differ, so $S$ and $\bar{S}$ are not isomorphic:

$$
\boxed{\;S=\left(\tfrac12,0\right)\ncong\left(0,\tfrac12\right)=\bar{S}\;}.
$$

One of the two $\mathfrak{su}(2)$ halves acts as spin $\tfrac12$ on $S$ and trivially on the conjugate half; on $\bar{S}$ the roles are interchanged. That a Weyl spinor has spin $\tfrac12$ under the rotation group and is annihilated by one of the two chiral Casimirs is exactly this statement.

A dimension count confirms that the two values exhaust the elementary cases. An irreducible representation labelled $(s,s_2)$ has complex dimension $(2s+1)(2s_2+1)$. Setting this equal to $2$ forces either $s=0,s_2=\tfrac12$ or $s=\tfrac12,s_2=0$. So $(0,\tfrac12)$ and $(\tfrac12,0)$ are the only two-dimensional irreducible representations, and every fundamental representation of the Lorentz group is one of the two values.

Two cautions belong here, and both are developed in the companion on the spinor module. First, the two values are **not** the two minimal left ideals $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ and $\mathbb{B}\tilde\Pi_{\mathrm{id},--}$: because $\mathbb{B}$ is simple, both ideals are isomorphic to $S$, and left multiplication acts by the *same* representation on each. Second, the right-handed chirality is **not** obtained by right multiplication either: as a right module $\mathbb{B}\cong S^{*}\oplus S^{*}$, and the dual of the defining representation is equivalent to it, $S^{*}\cong S$, via the invariant tensor $\epsilon$ ($g^{T}\epsilon g=\epsilon$ for $\det g=1$). The chirality distinction is therefore invisible to the complex algebra and requires the real structure — complex conjugation — to be seen. The **Dirac spinor** is the direct sum of the two halves, $\mathcal{S}_{\mathrm{rep}}=S\oplus\bar{S}=(\tfrac12,0)\oplus(0,\tfrac12)$, of complex dimension $4$.

## The Vector Representation Is the Tensor Product of the two values

The two fundamental representations combine into the four-vector representation. With $S$ carrying $(\tfrac12,0)$ and $\bar{S}$ carrying $(0,\tfrac12)$, the outer tensor product is

$$
\boxed{\;(\tfrac12,0)\otimes(0,\tfrac12)=(\tfrac12,\tfrac12),
\qquad \dim_{\mathbb{C}}(\tfrac12,\tfrac12)=2\times2=4\;},
$$

the four-vector representation. The biquaternion algebra carries this representation, not by multiplication but by **conjugation**,

$$
\tilde{Q} \;\longmapsto\; \tilde U_{\mathrm{lor}}\,\tilde{Q}\,\tilde U_{\mathrm{lor}}{}^{*},
\qquad \tilde{Q}\in\mathbb{B},
$$

and the correspondence with the tensor product is the outer product of a spinor and a conjugate spinor, $\tilde{Ξ}\otimes\bar{\xi}\mapsto \tilde{Q}=\tilde{Ξ}\,\xi^{\dagger}$, written in matrix coordinates; the Hermitian part $\tfrac12(\tilde{Ξ}\xi^{\dagger}+\xi\tilde{Ξ}^{\dagger})$ is the element of $\mathbb{B}_{\Psi}$ whose four-vector image is $iH$. That this map intertwines the tensor action with the conjugation action is recorded in the companion on the spinor module. What is not recorded there, and is checked here, is the tensor decomposition itself. On $S\otimes\bar{S}$ the corresponding rotation generator has eigenvalues
$$
-i s_a + i s_b, \qquad s_a,s_b\in\{+1,-1\},
\qquad\text{i.e.}\qquad \{0,\,0,\,+2i,\,-2i\}.
$$

On $\mathbb{B}$ the conjugation action of the same generator is $\tilde{Q}\mapsto \vec e_z\tilde{Q}-\tilde{Q}\vec e_z$ (the two signs are opposite because $\vec e_z^{\dagger}=-\vec e_z$). Its eigenvalues on the basis $I,\sigma_1,\sigma_2,\sigma_3$ are $0$ on $I$ and $\sigma_3$, and $\pm2i$ on the combinations of $\sigma_1,\sigma_2$ — the same multiset $\{0,0,\pm2i\}$. The boost generator agrees as well: on $\mathbb{B}$ the action is $\tilde{Q}\mapsto K_3\tilde{Q}+\tilde{Q}K_3$ (the two signs are equal because $K_3^{\dagger}=K_3$), with eigenvalues $\{+2,-2,0,0\}$, matching $K_3\otimes I+I\otimes K_3$ on $S\otimes\bar{S}$. Both representations are four-dimensional and irreducible, so agreement of the Cartan eigenvalues identifies them: the algebra under conjugation **is** the tensor product of the two values.

This identification is also what makes the tensor product concrete physically. Restricting the four-vector representation to the rotation subgroup $SU(2)\subset SL(2,\mathbb{C})$, the tensor product of two spin-$\tfrac12$ representations decomposes by the Clebsch–Gordan rule,

$$
(\tfrac12,\tfrac12)\big|_{SU(2)}\cong V_{\tfrac12}\otimes V_{\tfrac12}\cong V_1\oplus V_0
\qquad (\text{dimension } 3\oplus1),
$$

the three-dimensional adjoint (the spatial vector) plus the scalar (the time component). The weight multiset $\{0,0,\pm2i\}$ above splits as $\{0,\pm2i\}$ for the spin-1 piece and $\{0\}$ for the scalar, exactly the $3\oplus1$ of the four-vector.

## The $(s,s_2)$ Tower and Its Reality Structure

Every finite-dimensional irreducible representation of $SL(2,\mathbb{C})$ is an outer tensor product

$$
(s,s_2) = V_s\boxtimes V_{s_2},
\qquad s,s_2\in\tfrac12\mathbb{Z}_{\geq0},
\qquad
\dim_{\mathbb{C}}(s,s_2)=(2s+1)(2s_2+1),
$$

where $V_s$ is the irreducible $\mathrm{SU}(2)$-module of dimension $2s+1$. In terms of the spinor module, $V_s$ is the symmetric power, so the carrier of $(s,s_2)$ is built from the spinor module and its conjugate by

$$
V_s \cong \operatorname{sym}^{2s}(S),
\qquad
V_{s_2} \cong \operatorname{sym}^{2s_2}(\bar{S}),
\qquad
(s,s_2)\cong \operatorname{sym}^{2s}(S)\otimes\operatorname{sym}^{2s_2}(\bar{S}),
$$

with the **diagonal** action of the group on the tensor product, $\tilde{Ξ}\mapsto\mathsf{M}_2(\tilde U_{\mathrm{lor}})\tilde{Ξ}$ on each factor of $S$ and $\xi\mapsto\overline{\mathsf{M}_2(\tilde U_{\mathrm{lor}})}\xi$ on each factor of $\bar{S}$. This is the precise sense in which the whole tower is generated by the spinor module: each $(s,s_2)$ occurs in a tensor power of $S$ and $\bar{S}$, symmetrized. The dimensions are collected below.

| Representation | $\dim_{\mathbb{C}}$ | Object | Carrier |
|---|---|---|---|
| $(0,0)$ | $1$ | scalar | $\mathbb{C}$ |
| $(\tfrac12,0)$ | $2$ | left-handed Weyl spinor | $S=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ |
| $(0,\tfrac12)$ | $2$ | right-handed Weyl spinor | $\bar{S}$ |
| $(\tfrac12,\tfrac12)$ | $4$ | four-vector | $\mathbb{B}$ (conjugation) |
| $(1,0)$ | $3$ | self-dual 2-form | $\operatorname{sym}^2(S)$ |
| $(0,1)$ | $3$ | anti-self-dual 2-form | $\operatorname{sym}^2(\bar{S})$ |
| $(1,1)$ | $9$ | symmetric traceless rank-2 tensor | $\operatorname{sym}^2(S)\otimes\operatorname{sym}^2(\bar S)$ |
| $(\tfrac32,0)$ | $4$ | chiral spin-$\tfrac32$ field | $\operatorname{sym}^3(S)$ |

**Reality.** Complex conjugation exchanges the two factors of the complexified Lie algebra and hence the two indices:

$$
\overline{(s,s_2)}=(s_2,s).
$$

So $(s,s_2)$ is self-conjugate if and only if $s=s_2$. For $s\neq s_2$ the representation is of **complex type**: it is not isomorphic to its conjugate, it cannot be made real, and $(s,s_2)$ and $(s_2,s)$ form a conjugate pair, as the two values $(\tfrac12,0)$ and $(0,\tfrac12)$ do. For $s=s_2$ the representation is of **real type**: it occurs as the totally symmetric traceless tensors of rank $2s$ over the real four-vector space, and the symmetric traceless tensors of a real vector space are real. The first cases check out: $(\tfrac12,\tfrac12)$ has the real form $\mathbb{B}_{\Phi}$, of real dimension $4$, equal to its complex dimension; $(1,1)$ has the real form of symmetric traceless real rank-2 tensors, of real dimension $9$, again equal to its complex dimension. No $(s,s_2)$ is of quaternionic type: the self-conjugate ones are all of real type, and the others are complex.

**Descent to the Lorentz group.** Since $-e_t$ acts on $(s,s_2)$ by $(-1)^{2s+2s_2}$, the representation descends to $SO_{+}(1,3)$ when $s+s_2\in\mathbb{Z}$ and is a genuine spin representation of the double cover otherwise. The vector representation and the two-form representations descend; the two values and the $(\tfrac32,0)$ do not.

**Unitarity.** All of these finite-dimensional representations are non-$*$-unitary except the trivial one, by the argument of the second section: a finite-dimensional $*$-unitary representation would kill the boost generators and hence vanish. The finite-dimensional representation theory of the Lorentz group is thus a theory of *non-$*$-unitary* representations, and that is not a defect of the biquaternion realization but a property of the group.

## The Carrier Is a Choice of Where the Imaginary Sits

**Three real, array-free formulations of the Dirac equation are recorded in this series, and all three are the same carrier.** Hestenes' spacetime algebra on $\mathrm{Cl}_{1,3}$; Baylis' algebra of physical space on $\mathrm{Cl}_{3,0}$; Daviau's space formulation with a conjugation inside the mass term. Each is real, each is free of matrices, and each is carried by **eight real parameters** — the dimension of an even element of $\mathrm{Cl}_{1,3}$, which is $\mathbb{C}\otimes_{\mathbb R}\mathbb{H}$ and is also $\mathrm{Cl}_{3,0}$. The full spacetime algebra has sixteen.

**What separates them is one decision: where the imaginary sits.** In an odd-dimensional algebra the volume element is the product of three vectors and is **central** — it commutes with vectors as well as bivectors, so it can serve as the scalar imaginary and the algebra is complex as it stands. In $\mathrm{Cl}_{1,3}$ no central vector exists, so the imaginary must be adjoined: either the algebra is complexified, or the field is allowed a right multiplication by a fixed bivector. **The cost is charged on the other side, and it is a real cost:** the algebra of physical space needs an extra conjugation to write the Minkowski form of a paravector, $p_0+\vec p\mapsto p_0-\vec p$, where the spacetime algebra reads the same form off its signature. Neither algebra is cheaper; each pays in a different currency.

**The same decision fixes the shape of the equation.** The Dirac–Hestenes equation is **two-sided** — the gradient acts on the left, the fixed units $\omega$ and $\nu_m v_0$ multiply on the right — and its mass multiplies by an **odd** vector $v_0$. The one-sided pair of this series acts wholly on the left and its mass is the linear coupling of the two members. **The odd vector is the reason a single real equation needs a right action: a product of two even factors cannot supply an odd element, so the mass direction has to be brought in from outside the field.** Kravchenko's equation makes the opposite choice, carrying the mass on the spin plane.

**What this says about the carrier.** A spinor here is not a column that the algebra is asked to act on; it is an element of the algebra, and the algebra acts on itself. The three formulations differ in which element plays the imaginary and in which side the mass multiplies — **and in nothing else that the physics can see.** None of them is new physics, none resolves the left-versus-right question, and none supplies an empirical difference. **Their value is diagnostic: three notations that agree on the eight parameters and disagree only on the placement of the imaginary are three ways of saying that the algebra, not the display, does the work.**

## Where the Algebra Stops

The algebra $\mathbb{B}$ is a complex vector space of dimension $4$. Its natural self-actions are left multiplication, right multiplication, and conjugation; each carries a representation, and the list is short.

**Left multiplication.** As a left module over itself, $\mathbb{B}\cong S\oplus S$, of complex dimension $4$. Left multiplication therefore carries two copies of the defining representation,
$$
\mathbb{B}\cong 2\times(\tfrac12,0).
$$
The only irreducible representation realized by left multiplication on the algebra is the left-handed value.

**Right multiplication.** As a right module, $\mathbb{B}\cong S^{*}\oplus S^{*}$, and $S^{*}\cong S$. So right multiplication carries two copies of the *same* chirality, $2\times(\tfrac12,0)$; it does **not** produce the right-handed chirality. This is a precise statement of the caution of the companion on the spinor module: both one-sided multiplications see a single value.

**Conjugation.** Under $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ the algebra is irreducible,
$$
\mathbb{B}\cong(\tfrac12,\tfrac12),
$$
the four-vector representation, as verified in the preceding section.

Combining these, the irreducible representations carried by the four-dimensional algebra under its natural self-actions are
$$
\boxed{\;(\tfrac12,0)\quad\text{(left or right multiplication)},
\qquad
(\tfrac12,\tfrac12)\quad\text{(conjugation)}\;},
$$
with the left-handed value appearing with multiplicity two. The right-handed value $\bar{S}$ requires the conjugate complex structure; it is not a submodule of the left or right regular module.

**What the algebra does not carry.** The algebra cannot carry an irreducible representation of complex dimension greater than $4$ at all, since its carrier would not fit. This already excludes $(1,1)$ (dimension $9$) and $(\tfrac32,\tfrac12)$ (dimension $8$). But dimension is not the only obstruction, and it is not the operative one in the first interesting cases. The representations $(1,0)$, $(0,1)$ (dimension $3$) and $(\tfrac32,0)$, $(0,\tfrac32)$ (dimension $4$) all fit inside a four-dimensional space, and yet none of them is carried by $\mathbb{B}$ under the actions the algebra provides:

- under left or right multiplication the only irreducible submodules are copies of $S$, of dimension $2$;
- under conjugation the algebra is irreducible, of dimension $4$, and has no proper invariant subspace.

So $(1,0)$, the self-dual two-form, has no home inside $\mathbb{B}$, even though it is smaller than $\mathbb{B}$. Its carrier is the symmetric square $\operatorname{sym}^2(S)$, of complex dimension $3$. That carrier is a representation of the group under the diagonal action, but it is **not** a module over the algebra $\mathbb{B}$: the finite-dimensional modules of $\mathbb{B}\cong M_2(\mathbb{C})$ are the direct sums of copies of $S$ alone, and their dimensions are even, whereas $\operatorname{sym}^2(S)$ has dimension $3$. Likewise the chiral spin-$\tfrac32$ field $(\tfrac32,0)$ lives on $\operatorname{sym}^3(S)$, of dimension $4$ — the same dimension as the algebra, but a different object, and not a $\mathbb{B}$-module.

This is the boundary of the biquaternion form of the spinor representation, and it is sharper than a size bound. The algebra $\mathbb{B}$ carries the spinor representation, and it carries the four-vector representation as the tensor product of the two values; but it does **not** carry the higher $(s,s_2)$, and not merely because it is small. The module category of the algebra contains only the value $L$ and its multiples; the rest of the tower lives in the tensor category generated by $S$ and $\bar{S}$, whose objects are representations of the group but not modules over the algebra. The generating module and the algebra that acts on it are different objects, and the algebra is the carrier of the elementary representations only. Any statement that "the biquaternion algebra contains the Lorentz representations" must be read with this restriction: the algebra provides the fundamental representation and the vector representation, and the remainder of the finite-dimensional tower is built from it rather than contained in it.

## An External Alternative: The Spinor with a World Index

Everything in this article is about the representations the algebra $\mathbb{B}$ carries, and its spinor module $S = \mathbb{C}^2$ carries the defining representation with a **Lorentz spinor index**. An external source shows that the kind of index a spinor field carries is a choice rather than a necessity: a spinor field can carry a **world (coordinate) index** instead, and then no Lorentz indices appear at all, neither vector nor spinor.

J. Fredsted (*Obtaining consistent Lorentz making local for a gravitationally coupled fermion*, arXiv:1906.12200v3 [physics.gen-ph], 2019) constructs such a field $\tilde{Ξ}_{\rho}$ for exactly the purpose this article's conventions do not consider. The Lorentz group still acts on the field, but through the spinor generators, $\delta\tilde{Ξ}_{\imath} = \tfrac12\sum_{\alpha,\beta,\jmath}(d\theta_{\alpha\beta})S_{\alpha\beta\imath\jmath}\tilde{Ξ}_{\jmath}$, and the Dirac matrices are replaced by two families of matrices built from the frame — $M_{\imath\rho\sigma}$ from the timelike frame vector and $N_{i\rho\sigma}$ from the spacelike ones — obeying the Dirac-like algebra $M_{\imath} M_{\jmath}^* + M_{\jmath} M_{\imath}^* = 2\varepsilon_{\imath}\delta_{\imath\jmath}\mathbf{1}$ with $\varepsilon=(1,-1,-1,-1)$, $M_{\imath} N_i^* + N_i M_{\imath} = 0$ and $N_iN_j = \delta_{ij}\mathbf{1} + i\varepsilon_{\imath\jmath\ell}N_{\imath}$, and $S_{\imath\jmath}$ is defined from the $M_{\imath}$ by $4S_{\imath\jmath} = M_{\imath} M_{\jmath}^* - M_{\jmath} M_{\imath}^*$. In this all-low notation the generator $S_{\alpha\beta\imath\jmath}$ carries the Lorentz pair $\alpha\beta$ first and the matrix row and column last; the same row-before-column order is used for $M_{\imath\rho\sigma}$ and $N_{i\rho\sigma}$. The generators $S_{\imath\jmath}$ satisfy the Lorentz algebra, so the **spinor representation of the Lorentz group is still the one being carried**; what has been traded away is the Lorentz index of its carrier, and the price is that the covariant derivative must contain the Levi-Civita connection explicitly, because the field's index is a world index.

Two things should be kept apart here, because the construction can be misread as a statement about this article's subject. The representation theory of this article — which $(s,s_2)$ the algebra $\mathbb{B}$ carries as a module, and which it does not — is untouched by the construction, and no module over $\mathbb{B}$ is involved: the world-indexed field is a field on the manifold taking values in a four-dimensional space on which the Lorentz group acts through $S_{\imath\jmath}$, and the algebra's own module structure plays no role in it. What the construction does show is that the identification of the Dirac field with a **Lorentz-indexed** spinor is a convention of the vierbein formalism rather than a consequence of the Lorentz group's representation theory. The equations and the covariance are recorded in *Curved Spacetime and the Biquaternion Framework*, where the framework's own spinor derivative is one-sided and Lorentz-indexed; this article records only the index alternative, as an external claim that the corpus does not adopt.

## Summary

The spinor representation is the action of the unit-norm biquaternions on the two-dimensional complex module $S=\mathbb{C}^2$, $\tilde{Ξ}\mapsto\mathsf{M}_2(\tilde U_{\mathrm{lor}})\tilde{Ξ}$. It is irreducible (the unique simple module of the simple algebra $\mathbb{B}\cong M_2(\mathbb{C})$), faithful ($-e_t$ acts as $-I_2$, so it does not descend to $SO_{+}(1,3)$), and non-$*$-unitary: the invariant Hermitian form is preserved only by $SU(2)$, and, for a boost $\tilde U_{\Psi,\mathrm b}$, $\tilde U_{\Psi,\mathrm b}^{*}\tilde U_{\Psi,\mathrm b}=\tilde U_{\Psi,\mathrm b}^2\neq e_t$.

Its complex conjugate $\bar{S}$ is the other value. One basis operator carries the split, $\mathsf{V}_{\mathrm{vol}}=-iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}$; it is a pure right multiplier, so its side is the right slot, and on $\mathbb{B}$ its two eigenspaces are two copies of $S$. The inequivalence belongs one level up: on the Dirac module $\mathcal{S}_{\mathrm{rep}}=S\oplus\bar{S}$ the same array separates $(\tfrac12,0)$ from $(0,\tfrac12)$ and the two chiral Casimirs take the values $(0,-3)$ and $(-3,0)$ on them. The two eigenspaces on $\mathbb{B}$ are not the two minimal left ideals, since both carry $S$, and the second module is not reached by right multiplication, because $S^{*}\cong S$; it requires the real structure.

The four-vector representation is their tensor product, $(\tfrac12,\tfrac12)=(\tfrac12,0)\otimes(0,\tfrac12)$, of complex dimension $4$, carried by the algebra under conjugation. The identification is verified by matching the Cartan eigenvalues of the two actions, $\{0,0,\pm2i\}$ for $\vec e_z$ and $\{2,-2,0,0\}$ for $K_3$; on restriction to $SU(2)$ it splits as $3\oplus1$.

The higher representations are $(s,s_2)=V_s\boxtimes V_{s_2}$, $\dim=(2s+1)(2s_2+1)$, generated by symmetric powers of the spinor module, $\operatorname{sym}^{2s}(S)\otimes\operatorname{sym}^{2s_2}(\bar{S})$. They are real when $s=s_2$ and complex otherwise, and they descend to the Lorentz group when $s+s_2\in\mathbb{Z}$, being genuine spin representations otherwise. The algebra carries only $(\tfrac12,0)$ (with multiplicity two, under left or right multiplication) and $(\tfrac12,\tfrac12)$ (under conjugation). It carries no $(1,0)$, no $(1,1)$, no $(\tfrac32,0)$: the first is excluded by structure, not by size, and the carriers of the others are group representations but not modules over the algebra.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_x\vec e_y=\vec e_z$ |
| $i$ | Scalar imaginary, $i^2=-1$, commuting with $\vec e_{\imath}$ |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | Anti-Hermitian (material) and Hermitian (informational) subspaces |
| $\mathbb{B}_{H}$, $\mathbb{B}_{C}$ | Real-quaternion and scalar subspaces |
| $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$ | Matrix isomorphism, $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, $\mathsf{M}_2(i)=iI_2$ |
| $\langle\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}=\det\mathsf{M}_2(\tilde{Q})$ | Biquaternion norm |
| $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec u_{\mathrm r})$ | Primitive idempotent at the declared axis ($\vec u_{\mathrm r}=\vec e_z$ is the worked example); $\mathbb{B}\tilde\Pi_{\mathrm{id},++}\cong S$ |
| $S=\mathbb{C}^2$ | Spinor module, the defining representation $(\tfrac12,0)$ |
| $\bar{S}$ | Conjugate spinor module, the right-handed chirality $(0,\tfrac12)$ |
| $\mathcal{S}_{\mathrm{rep}}=S\oplus\bar{S}$ | Dirac spinor module, $\dim_{\mathbb{C}}=4$ |
| $\tilde{Ξ}\mapsto\mathsf{M}_2(\tilde U_{\mathrm{lor}})\tilde{Ξ}$ | Lorentz action on the spinor module (left multiplication) |
| $g^{T}\epsilon g=\epsilon$ | Invariance of the symplectic form; $S^{*}\cong S$ |
| $N_{\imath,\pm}=\tfrac12(\vec e_{\imath}\pm\mathsf{i}\,i\vec e_{\imath})$ | Generators of the two $\mathfrak{su}(2)$ halves ($\mathsf{i}$ = complexification unit) |
| $\Omega_\pm=\sum_{\imath\in\{x,y,z\}}(N_{\imath,\pm})^2$ | Chiral Casimirs; $(0,-3)$ vs $(-3,0)$ on $S$ vs $\bar{S}$ |
| $(s,s_2)=V_s\boxtimes V_{s_2}$ | Irreducible representation, $\dim=(2s+1)(2s_2+1)$ |
| $\operatorname{sym}^{2s}(S)\otimes\operatorname{sym}^{2s_2}(\bar{S})$ | Carrier of $(s,s_2)$ from symmetric powers of the spinor |
| $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ | Conjugation action carrying $(\tfrac12,\tfrac12)$ on $\mathbb{B}$ |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Scalar-part reading of the plain form on the Hermitian sector |

## Further Reading

- Steven Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the construction of the Lorentz representations from two Weyl spinors and the non-unitarity of the finite-dimensional ones.
- Wu-Ki Tung, *Group Theory in Physics* (World Scientific, 1985), for the $(s,s_2)$ labelling, the two $\mathrm{SU}(2)$ halves, and the reality classification.
- I. M. Gel'fand, R. A. Minlos, and Z. Ya. Shapiro, *Representations of the Rotation and Lorentz Groups and Their Applications* (Pergamon, 1963), for the classical treatment of the finite- and infinite-dimensional representations.
- William Fulton and Joe Harris, *Representation Theory: A First Course* (Springer, 1991), for symmetric powers, highest weights, and the Clebsch–Gordan rule.
- Brian C. Hall, *Lie Groups, Lie Algebras, and Representations* (Springer, 2015), for the real forms, complexification, and the classification of $*$-unitary representations.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the two-component spinor calculus, self-duality, and the chiral projectors.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the idempotent construction of spinors and the Clifford-algebra origin of chirality.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the rotor picture of the Lorentz group and the spinor–four-vector correspondence.
- J. Fredsted, "Obtaining consistent Lorentz gauging for a gravitationally coupled fermion," arXiv:1906.12200v3 [physics.gen-ph] (2019), for the external alternative recorded in *An External Alternative: The Spinor with a World Index*: a spinor field carrying a world/coordinate index rather than a Lorentz spinor index, with the spinor representation still carried by the generators $S_{\imath\jmath}$ and the Dirac matrices replaced by the frame-built families $M_{\imath}$ and $N_i$. Cited as an external claim about the kind of index, not about the representation theory; the corpus does not adopt it.
