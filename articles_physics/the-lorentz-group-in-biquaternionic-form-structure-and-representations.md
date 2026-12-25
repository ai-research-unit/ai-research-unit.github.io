# __The Lorentz Group in Biquaternionic Form: Structure and Representations__

----> <a href="../articles_physics_simplified/the-lorentz-group-in-biquaternionic-form-structure-and-representations_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The companion articles have developed the biquaternion description of a single Lorentz transformation and of the spinor module on which the Lorentz group acts. The present article treats the Lorentz group as an algebraic object in its own right. Its subject is the **group structure**, the **Lie algebra**, and the **representation theory** of the group of unit-norm biquaternions and of the group of invertibles that contains it, finite-dimensional and $*$-unitary. The parametrisation of one transformation, and the construction of the spinor module with its one-sided action, are used here but not re-derived; they belong to the companions cited in this category.

Three questions organize the discussion.

**Composition.** A pure rotation and a pure boost are both unit-norm biquaternions, but only the rotations close under multiplication. The product of two boosts is, in general, a boost together with a rotation. The angle of that rotation is the **Thomas–Wigner rotation**, and it is the group-theoretic root of the non-commutativity of the boosts. This is the content of the composition law.

**Infinitesimal structure.** The Lie algebra of the group of unit-norm biquaternions is the real Lie algebra $\mathfrak{sl}(2,\mathbb{C})$ of scalar-free $2\times2$ complex matrices. Its complexification splits into two commuting copies of $\mathrm{SU}(2)$. The rotation generators and the boost generators sit in the real algebra in a definite way, and the failure of the boosts to close is visible in the bracket of two boost generators.

**Representations.** The group of invertibles is $GL_2(\mathbb{C})$, the group of invertible biquaternions, with the unit-norm group $SL(2,\mathbb{C})$ as its kernel of the norm. The finite-dimensional irreducible representations are labelled by a pair $(m,n)$ of half-integers, of dimension $(2m+1)(2n+1)$. The biquaternion algebra itself carries the four-dimensional vector representation $(\tfrac12,\tfrac12)$; the two Weyl spinors are $(\tfrac12,0)$ and $(0,\tfrac12)$. The two-to-one cover of the Lorentz group by $SL(2,\mathbb{C})$ determines which of these representations descend to the Lorentz group and which are genuine spin representations. Unitarity is preserved by complexification only for the compact subgroup, so the $*$-unitary representations of the non-compact group are the infinite-dimensional principal and complementary series.

The conventions are those of the companion articles. The biquaternion algebra is $\mathbb{B} = \mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, the quaternion basis is $e_t=1,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_{\imath}^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$, and the scalar imaginary is $i$, which commutes with the quaternion units. The anti-Hermitian and Hermitian subspaces are
$$
\mathbb{B}_{\Phi}=\{\tilde{Q}:\tilde{Q}^{*}=-\tilde{Q}\},\qquad
\mathbb{B}_{\Psi}=\{\tilde{Q}:\tilde{Q}^{*}=\tilde{Q}\},
$$
and $\mathbb{B}_{H}$ is the real-quaternion subspace, the fixed-point set of complex conjugation. Throughout, $c$ denotes the speed of light in the medium, $c=1/\sqrt{\epsilon\mu}$, and $c_0$ the vacuum speed of light. The symbol $\vec v_b$ (or $\vec u_{\mathrm b}$) denotes a boost direction and $\theta_{\mathrm{rap}}$ a rapidity.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the group, its subgroups and the real forms | [Biquaternion Lie Group and Exponential Structure](../articles_maths/biquaternion-lie-group-and-exponential-structure.html) |
| automorphisms and derivations | [Biquaternion Automorphisms and Derivations](../articles_maths/biquaternion-automorphisms-and-derivations.html) |
| representations of the group of invertibles and the Lorentz group | [Biquaternion Rotations and Lorentz Transformations](../articles_maths/biquaternion-rotations-and-lorentz-transformations.html) |
| the Clebsch–Gordan decomposition of the algebra | [The Clebsch–Gordan Decomposition of the Biquaternion Algebra](../articles_maths/the-clebsch-gordan-decomposition-of-the-biquaternion-algebra.html) |
| the *-unitary group and its retractions | [The Unitary Group of the Biquaternion Algebra](../articles_maths/the-unitary-group-of-the-biquaternion-algebra.html) |

## Rotors, Boosts, and Rotations

A **Lorentz rotor** $\tilde U_{\mathrm{lor}}$ is a biquaternion of unit norm,
$$
\tilde U_{\mathrm{lor}}\in\mathbb{B},\qquad \tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t,
$$
where $\tilde U_{\mathrm{lor}}{}^{\natural}$ is the quaternion conjugate. It acts on the material sector $\mathbb{B}_{\Phi}$ by **rotor conjugation**
$$
\tilde{Q}\ \longmapsto\ \tilde U_{\mathrm{lor}}\,\tilde{Q}\,\tilde U_{\mathrm{lor}}{}^{*},\qquad \tilde{Q}\in\mathbb{B}_{\Phi}.
$$
The set of unit-norm biquaternions is a group under biquaternion multiplication; under the algebra isomorphism $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$ (with $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$ and $\mathsf{M}_2(i)=iI_2$) it is exactly
$$
SL(2,\mathbb{C})=\{\tilde U_{\mathrm{lor}}\in\mathbb{B}:\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t\}
\;\cong\;\{g\in M_2(\mathbb{C}):\det g=1\},
$$
because the biquaternion norm is the determinant, $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}=\det\mathsf{M}_2(\tilde{Q})$ (see the companion article on the biquaternion algebra and its matrix representation).

Two families of rotors have a direct geometric meaning.

A **pure boost** along the unit direction $\vec u_{\mathrm b}\in\mathbb{B}_{H}$ (a pure real unit quaternion, $\vec u_{\mathrm b}^2=-e_t$) with **rapidity** $\theta_{\mathrm{rap}}$ is
$$
\tilde U_{\Psi,\mathrm b}=\exp\!\left(\frac{\theta_{\mathrm{rap}}}{2}\,i\vec u_{\mathrm b}\right)
=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b},
\qquad \tanh\theta_{\mathrm{rap}}=v_b,
$$
where $v_b=|\vec v_b|$ is the speed of the boosted frame. It is Hermitian, $\tilde U_{\Psi,\mathrm b}^{*}=\tilde U_{\Psi,\mathrm b}$, hence lies in $\mathbb{B}_{\Psi}$, and it has unit norm; with the positivity required by the complete polar decomposition it is the boost factor of a general rotor. A **pure spatial rotation** about $\vec u_{\mathrm r}\in\mathbb{B}_{H}$ by angle $\theta_{\mathrm{rot}}$ is
$$
\tilde u_{\mathrm r}=\exp\!\left(\frac{\theta_{\mathrm{rot}}}{2}\,\vec u_{\mathrm r}\right)
=\cos\frac{\theta_{\mathrm{rot}}}{2}+\sin\frac{\theta_{\mathrm{rot}}}{2}\,\vec u_{\mathrm r},
$$
a real quaternion of unit norm, lying in $\mathbb{B}_{H}$. The distinction between the two is exactly the factor of $i$ in the vector part: $(\vec u_{\mathrm r})^2=-e_t$ for a rotation, $(i\vec u_{\mathrm b})^2=+e_t$ for a boost.

The group $\mathsf{M}_2^{-1}(SU(2))=SL(2,\mathbb{C})\cap\mathbb{B}_{H}$ of unit real quaternions is the group of rotations; it is the double cover of $SO(3)$. The sets
$$
\mathcal{B}=\{\text{Hermitian unit-norm biquaternions}\}\subset\mathbb{B}_{\Psi},
\qquad
\mathcal{R}=SU(2)\subset\mathbb{B}_{H}
$$
are the boosts and the rotations. The parametrisation of a single transformation by a rotor, its verification against the standard component formulas, and the relation $\tilde U_{\Psi,\mathrm b}=\sqrt{-(i/c)\tilde{V}_{\Phi}^{\natural}}$ between a boost rotor and a four-velocity $\tilde{V}_{\Phi}$ are established in the companion article *The Lorentz Transformation as a Biquaternionic Rotation*; they are not repeated here.

## The Group of Unit-Norm Biquaternions

This section collects the group-theoretic facts that do not depend on the detailed parametrisation.

**Group law.** The product of two unit-norm biquaternions is again of unit norm, because the biquaternion norm is multiplicative:
$$
\langle\tilde U_{\mathrm{lor},1}\tilde U_{\mathrm{lor},2}\rangle_{\natural}=\langle\tilde U_{\mathrm{lor},1}\rangle_{\natural}\langle\tilde U_{\mathrm{lor},2}\rangle_{\natural}=e_t .
$$
The identity is $e_t$, and the inverse is the quaternion conjugate,
$$
\tilde U_{\mathrm{lor}}{}^{-1}=\tilde U_{\mathrm{lor}}{}^{\natural},
$$
since $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=\tilde U_{\mathrm{lor}}{}^{\natural}\tilde U_{\mathrm{lor}}=\langle\tilde U_{\mathrm{lor}}\rangle_{\natural}=e_t$; the biquaternion norm of a biquaternion is central, so the two-sided inverse is the quaternion conjugate. For a boost this gives $\tilde U_{\Psi,\mathrm b}(\vec u_{\mathrm b},\theta_{\mathrm{rap}})^{-1}=\tilde U_{\Psi,\mathrm b}(\vec u_{\mathrm b},-\theta_{\mathrm{rap}})=\tilde U_{\Psi,\mathrm b}^{\natural}$, and for a rotation $\tilde u_{\mathrm r}(\vec u_{\mathrm r},\theta_{\mathrm{rot}})^{-1}=\tilde u_{\mathrm r}(\vec u_{\mathrm r},-\theta_{\mathrm{rot}})$.

**Dimension and topology.** As a real Lie group, $SL(2,\mathbb{C})$ has real dimension $6$ (complex dimension $3$); its maximal compact subgroup is $SU(2)$, the rotation group. It is connected and simply connected. These facts belong to the companion articles on the exponential and on biquaternion topology; the relevant consequence is used below.

**The action and its kernel.** Rotor conjugation defines a map
$$
\mathrm{Ad}:\ SL(2,\mathbb{C})\longrightarrow SO_{+}(1,3),\qquad
\mathrm{Ad}(\tilde U_{\mathrm{lor}}):\ \tilde{Q}\longmapsto \tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*} ,
$$
into the restricted (proper orthochronous) Lorentz group. It is well defined because the conjugate of an anti-Hermitian element is anti-Hermitian, it preserves the biquaternion norm, and it is a group homomorphism:
$$
\mathrm{Ad}(\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1})=\mathrm{Ad}(\tilde U_{\mathrm{lor},2})\circ\mathrm{Ad}(\tilde U_{\mathrm{lor},1}),
$$
as follows from $(\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1})\tilde{Q}(\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1})^{*}=\tilde U_{\mathrm{lor},2}(\tilde U_{\mathrm{lor},1}\tilde{Q}\tilde U_{\mathrm{lor},1}{}^{*})\tilde U_{\mathrm{lor},2}{}^{*}$. Its kernel is
$$
\ker\mathrm{Ad}=\{\pm e_t\}\cong\mathbb{Z}/2\mathbb{Z},
$$
because $-e_t$ is central and the two signs cancel in a conjugation. Hence
$$
SO_{+}(1,3)\cong SL(2,\mathbb{C})/\{\pm e_t\},
$$
and $\mathrm{Ad}$ is a two-to-one covering homomorphism. The detailed proof, together with the contrast between the two-sided four-vector action and the one-sided spinor action, is the subject of the companion article *The Spinor Module in Biquaternionic Form and Its Lorentz Action*.

**The rotation subgroup and the boosts.** The rotations $\mathcal{R}=SU(2)$ are a subgroup. The boosts $\mathcal{B}$ are not: they are closed under inverse but not under multiplication, as the next two sections show. The set $\mathcal{B}$ is instead a symmetric submanifold of $SL(2,\mathbb{C})$ of dimension $3$. The group is generated by its boosts and rotations: every unit-norm biquaternion admits a decomposition
$$
\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
\qquad \tilde U_{\Psi,\mathrm b}\in\mathcal{B},\quad \tilde u_{\mathrm r}\in SU(2),
$$
unique if $\tilde U_{\Psi,\mathrm b}$ is required to have positive-definite matrix image; equivalently, $\mathcal{B}\cong SL(2,\mathbb{C})/SU(2)$. This is the **Cartan (polar) decomposition**, and it parametrises a general transformation by three boost parameters (the rapidity vector) and three rotation parameters (the axis and angle), matching the six real dimensions of the group.

## The Group of Invertibles and Its Representations

The unit-norm group is the kernel of the norm inside the full group of invertibles. The **group of invertibles** is
$$
\mathbb{B}^{\times}=\{\tilde{Q}:\langle\tilde{Q}\rangle_{\natural}\neq0\}\cong GL_2(\mathbb{C}),
$$
the group of invertible matrices under $\mathsf{M}_2$, of real dimension $8$, with centre $\mathbb{C}^{\times}$; the unit-norm subgroup $SL(2,\mathbb{C})=\mathbb{B}^{\times}_1$ is the kernel of the norm, and the $*$-unitary biquaternions $\tilde{Q}^{*}\tilde{Q}=e_t$ form the maximal compact subgroup $\mathrm{U}(2)$.

Physically the group of invertibles is the whole linear group of the framework: $GL_2(\mathbb{C})$ is the group of invertible biquaternions, its centre $\mathbb{C}^{\times}$ is the complex phase that every conjugation ignores and the norm only sees through its modulus, and the unit-norm subgroup is the Lorentz group of the preceding sections.

**Representations of the group of invertibles.** As a reductive group, $GL_2(\mathbb{C})$ has finite-dimensional algebraic (rational) representations parameterised by highest weights $(\eta_1,\eta_2)\in\mathbb{Z}^2$ with $\eta_1\geq\eta_2$; the irreducible one is $\operatorname{sym}^{\eta_1-\eta_2}(\mathbb{C}^2)\otimes(\det)^{\eta_2}$, of dimension $\eta_1-\eta_2+1$, with central character $z\mapsto z^{\eta_1+\eta_2}$. Restriction to $SL(2,\mathbb{C})$ forgets the determinant twist, leaving the highest weight $2s=\eta_1-\eta_2\geq0$, that is, the irreducible $V_s$ below with spin $s\in\tfrac12\mathbb{Z}_{\geq0}$.

## Boosts Do Not Close: The Composition Law

The elementary reason that the boosts do not form a subgroup is visible in the product of two boost rotors. Let
$$
\tilde U_{\mathrm{lor},1}=\cosh\frac{\theta_{\mathrm{rap},1}}{2}+i\sinh\frac{\theta_{\mathrm{rap},1}}{2}\vec u_x,
\qquad
\tilde U_{\mathrm{lor},2}=\cosh\frac{\theta_{\mathrm{rap},2}}{2}+i\sinh\frac{\theta_{\mathrm{rap},2}}{2}\vec u_y,
$$
and write $c_i=\cosh(\theta_{\mathrm{rap},i}/2)$, $s_i=\sinh(\theta_{\mathrm{rap},i}/2)$. Using $\vec u_x\vec u_y=-\,\vec u_x\cdot\vec u_y+\vec u_x\times\vec u_y$ for pure real unit quaternions, the product is
$$
\tilde U_{\mathrm{lor},1}\tilde U_{\mathrm{lor},2}
= \underbrace{\bigl(c_1c_2+s_1s_2\,\vec u_x\cdot\vec u_y\bigr)
+ i\bigl(c_1s_2\,\vec u_y+s_1c_2\,\vec u_x\bigr)}_{\text{Hermitian part}}
\;-\;\underbrace{s_1s_2\,\vec u_x\times\vec u_y}_{\text{anti-Hermitian part}} .
$$
The first line is Hermitian: it is a real scalar plus a purely imaginary vector. The second line is a real vector, hence anti-Hermitian. Therefore the product is Hermitian — that is, a boost — **if and only if** the anti-Hermitian part vanishes,
$$
\vec u_x\times\vec u_y=0,
$$
i.e. if and only if the two boosts are collinear (or one of the rapidities vanishes). Since $\tilde U_{\mathrm{lor},1},\tilde U_{\mathrm{lor},2}$ are Hermitian, the product is Hermitian exactly when the two rotors commute, and two boost rotors commute exactly when their directions are parallel. So:

> Two boosts combine to a boost exactly when they are collinear. Otherwise their product is a boost together with a rotation.

This is the **non-closure of the boosts** at the level of the group. Its infinitesimal shadow, $[B_{\mathrm{boost},j},B_{\mathrm{boost},k}]\neq0$, appears in the Lie algebra section below.

**The Thomas–Wigner rotation.** Since every unit-norm biquaternion has a unique polar decomposition, the product can be written
$$
\tilde U_{\mathrm{lor},1}\tilde U_{\mathrm{lor},2}=\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
\qquad \tilde U_{\Psi,\mathrm b}\in\mathcal{B},\quad \tilde u_{\mathrm r}\in SU(2).
$$
The factor $\tilde U_{\Psi,\mathrm b}$ is a boost; the factor $\tilde u_{\mathrm r}$ is the **Thomas–Wigner rotation**. If $\theta_{\mathrm{rot}}\in[0,\pi]$ is the angle between the two boost directions, the rotation angle $\theta_{\mathrm{wgn}}$ is determined by
$$
\boxed{\ \tan\frac{\theta_{\mathrm{wgn}}}{2}
=\frac{\sinh\frac{\theta_{\mathrm{rap},1}}{2}\,\sinh\frac{\theta_{\mathrm{rap},2}}{2}\,\sin\theta}
{\cosh\frac{\theta_{\mathrm{rap},1}}{2}\,\cosh\frac{\theta_{\mathrm{rap},2}}{2}
+\sinh\frac{\theta_{\mathrm{rap},1}}{2}\,\sinh\frac{\theta_{\mathrm{rap},2}}{2}\,\cos\theta}\ }
$$
and the rotation axis is the line through $\vec u_x\times\vec u_y$. With the rotation rotor written as $\tilde u_{\mathrm r}=\cos(\theta_{\mathrm{wgn}}/2)+\sin(\theta_{\mathrm{wgn}}/2)\vec u_{\mathrm r}$, the axis for the product $\tilde U_{\mathrm{lor},1}\tilde U_{\mathrm{lor},2}$ in the order written is
$$
\vec u_{\mathrm r}=-\frac{\vec u_x\times\vec u_y}{|\vec u_x\times\vec u_y|};
$$
reversing the order of the two boosts reverses the sense of the rotation, while leaving the angle $\theta_{\mathrm{wgn}}$ unchanged.

The boost factor $\tilde U_{\Psi,\mathrm b}$ has rapidity $\theta_{\mathrm{rap},\mathrm c}$ fixed by the usual composite-rapidity relation
$$
\cosh\theta_{\mathrm{rap},\mathrm c}
=\cosh\theta_{\mathrm{rap},1}\cosh\theta_{\mathrm{rap},2}+\sinh\theta_{\mathrm{rap},1}\sinh\theta_{\mathrm{rap},2}\cos\theta ,
$$
that is, the rapidity of the relativistic composition of the two boost velocities. The rotation factor is the obstruction to the composed transformation being a pure boost.

Several special cases are worth recording.

- **Collinear boosts** ($\theta=0$ or $\theta=\pi$): $\sin\theta=0$, so $\theta_{\mathrm{wgn}}=0$ and the product is a pure boost. For $\theta=0$ the rapidities add, $\theta_{\mathrm{rap},\mathrm c}=\theta_{\mathrm{rap},1}+\theta_{\mathrm{rap},2}$; for $\theta=\pi$ they subtract, $\theta_{\mathrm{rap},\mathrm c}=|\theta_{\mathrm{rap},1}-\theta_{\mathrm{rap},2}|$. In both cases rapidities combine exactly as for collinear velocities.
- **One trivial boost** ($\theta_{\mathrm{rap},1}=0$ or $\theta_{\mathrm{rap},2}=0$): $\theta_{\mathrm{wgn}}=0$, as it must be.
- **Small velocities.** For $v_1,v_2\ll c$, expanding the formula gives
$$
\theta_{\mathrm{wgn}}\approx\frac{1}{2}\frac{|\vec v_1\times\vec v_2|}{c^2},
$$
the familiar leading Thomas-precession angle. For two boosts of $0.01\,c$ at right angles this gives $\theta_{\mathrm{wgn}}\approx5.0\times10^{-5}$.
- **Large rapidities.** If $\theta_{\mathrm{rap},1},\theta_{\mathrm{rap},2}\to\infty$ at fixed $\theta\in(0,\pi)$, the formula gives $\tan(\theta_{\mathrm{wgn}}/2)\to\tan(\theta/2)$, hence $\theta_{\mathrm{wgn}}\to\theta$. The limiting Wigner angle is the angle between the two boost directions.

The composition law of a boost $\tilde U_{\Psi,\mathrm b}$ and a rotation $\tilde u_{\mathrm r}$ is immediate: $\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ and $\tilde u_{\mathrm r}\tilde U_{\Psi,\mathrm b}$ are both unit-norm biquaternions and both correspond to general Lorentz transformations, but they are generally different elements of the group, differing by the rotation $\tilde u_{\mathrm r}^{-1}\tilde U_{\Psi,\mathrm b}^{-1}\tilde u_{\mathrm r}\tilde U_{\Psi,\mathrm b}$; the non-commutativity of boosts and rotations is the group-level statement of the same non-closure.

## The Lie Algebra

The Lie algebra of $SL(2,\mathbb{C})$, viewed as a **real** Lie algebra, is the space of traceless $2\times2$ complex matrices,
$$
\mathfrak{g}=\mathfrak{sl}(2,\mathbb{C})_{\mathbb{R}}
=\{M\in M_2(\mathbb{C}):\operatorname{tr}M=0\},
$$
of real dimension $6$. In the biquaternion basis it is
$$
\mathfrak{g}=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}\ \oplus\ \operatorname{span}_{\mathbb{R}}\{i\vec e_x,i\vec e_y,i\vec e_z\},
$$
the first summand being the **rotation generators** (anti-Hermitian, in $\mathbb{B}_{H}$) and the second the **boost generators** (Hermitian, in $\mathbb{B}_{\Psi}$). The rotation generators are the vector units, and the boost generators are their $i$-multiples,
$$
\vec e_{\imath},\qquad B_{\mathrm{boost},k}=i \vec e_{\imath} \qquad (k=1,2,3),
$$
so that $\vec e_{\imath}$ generate rotations and $B_{\mathrm{boost},k}$ generate boosts. With $\varepsilon_{j\imath l}$ the Levi-Civita symbol ($\vec e_x\vec e_y=\vec e_z$), the commutation relations, computed by direct expansion in the quaternion basis, are
$$
\boxed{\;[\vec e_j,\vec e_{\imath}]=2\varepsilon_{j\imath l}\vec e_l,\qquad
[\vec e_j,B_{\mathrm{boost},k}]=2\varepsilon_{j\imath l}B_{\mathrm{boost},l},\qquad
[B_{\mathrm{boost},j},B_{\mathrm{boost},k}]=-2\varepsilon_{j\imath l}\vec e_l\;}.
$$
The first two say that the rotations form a subalgebra $\mathfrak{su}(2)\cong\mathfrak{so}(3)$ (the compact part) and that the boosts transform as a vector under it. The third is the infinitesimal statement that **the boosts do not close**: the bracket of two boost generators is a rotation generator. This is the Lie-algebraic origin of the Thomas–Wigner rotation and of the non-closure of the preceding section.

**Relation to $\mathrm{SO}(1,3)$ and to $\mathrm{SL}(2,\mathbb{C})$.** The real Lie algebra $\mathfrak{g}$ is isomorphic to the Lie algebra $\mathfrak{so}(1,3)$ of the Lorentz group, the isomorphism being the infinitesimal form of $\mathrm{Ad}$. It is also, by definition, the real Lie algebra underlying the complex Lie algebra $\mathfrak{sl}(2,\mathbb{C})$. The exponential map $\exp:\mathfrak{g}\to SL(2,\mathbb{C})$ is neither injective nor surjective. It is not injective: an element $M$ maps to $e_t$ exactly when it is diagonalisable with eigenvalues in $2\pi i\mathbb{Z}$, so the preimage of $e_t$ is nonzero — indeed a union of conjugacy classes, not a discrete set. It is not surjective either: for example, a matrix with a nontrivial Jordan block and eigenvalue $-1$ is not the exponential of any traceless matrix. What is true is that every unit-norm biquaternion is a **product** of exponentials, because the group is connected and $\exp$ is a local diffeomorphism at the identity. The Cartan decomposition makes this explicit: a boost is the exponential of a boost generator and a rotation is the exponential of a rotation generator, so every rotor is
$$
\tilde U_{\mathrm{lor}}=\exp(M)\exp(N),\qquad
M\in\operatorname{span}_{\mathbb{R}}\{K_1,K_2,K_3\},\quad
N\in\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}.
$$
The exponential map and its failure of surjectivity are treated in the companion article on the biquaternion exponential.

**The Killing form.** The Lie algebra is semisimple, and its Killing form is nondegenerate. In the basis $(\vec e_x,\vec e_y,\vec e_z,K_1,K_2,K_3)$ it is diagonal,
$$
B(\vec e_j,\vec e_{\imath})=-16\,\delta_{j\imath},\qquad
B(B_{\mathrm{boost},j},B_{\mathrm{boost},k})=+16\,\delta_{j\imath},\qquad
B(\vec e_j,B_{\mathrm{boost},k})=0,
$$
(computed from $B(M,N)=\operatorname{tr}(\operatorname{ad}M\,\operatorname{ad}N)$ in this algebra). Its inertia is therefore $(3,3)$: negative definite on the compact rotation subalgebra and positive definite on the complementary boost directions. The indefiniteness is the Lie-algebraic expression of the non-compactness of $SL(2,\mathbb{C})$ and of the Lorentz group.

## The Two $\mathfrak{su}(2)$ Halves

The complexification of the real Lie algebra $\mathfrak{g}$ splits. Let $\mathsf{i}$ denote the **complexification unit**, which is a formal scalar and is not the scalar imaginary $i\in\mathbb{B}$. Define
$$
N_{\imath,\pm}=\frac{1}{2}\bigl(\vec e_{\imath}\pm \mathsf{i}\,B_{\mathrm{boost},k}\bigr)
=\frac{1}{2}\bigl(\vec e_{\imath}\pm \mathsf{i}\,(i \vec e_{\imath})\bigr),\qquad k=1,2,3 .
$$
A direct computation using the commutation relations above gives
$$
[N_{j,+},N_{\imath,+}]=2\varepsilon_{j\imath l}N_{+,l},\qquad
[N_{j,-},N_{-,\imath}]=2\varepsilon_{j\imath l}N_{-,l},\qquad
[N_{j,+},N_{-,\imath}]=0 .
$$
Thus the complexified algebra is a direct sum of two commuting three-dimensional complex Lie algebras, each isomorphic to the complexification of $\mathfrak{su}(2)$:
$$
\boxed{\;\mathfrak{g}\otimes_{\mathbb{R}}\mathbb{C}
\;\cong\;\mathfrak{sl}(2,\mathbb{C})\oplus\mathfrak{sl}(2,\mathbb{C})
\;\cong\;\mathfrak{su}(2)_{\mathbb{C}}\oplus\mathfrak{su}(2)_{\mathbb{C}}\;}.
$$
The two summands are the **self-dual** and **anti-self-dual** halves of the complexified Lorentz algebra. The rotation generators are the diagonal combination,
$$
\vec e_{\imath}=N_{\imath,+}+N_{-,\imath},
$$
and the boost generators are the off-diagonal combination,
$$
B_{\mathrm{boost},k}=\frac{1}{\mathsf{i}}\bigl(N_{\imath,+}-N_{-,\imath}\bigr).
$$
So a rotation is a simultaneous equal rotation in the two $\mathfrak{su}(2)$ factors, while a boost is a rotation in one factor and an opposite rotation in the other. This is the algebraic reason why the spatial rotation group is compact and the boosts are not: rotations act in the same sense in both factors, boosts in opposite senses.

Two remarks belong here.

**Complexification, not the algebra itself.** Unlike a real form such as $\mathfrak{su}(2)\oplus\mathfrak{su}(2)$, the real algebra $\mathfrak{g}$ is simple: it is not itself a sum of two ideals. The splitting occurs only after complexification. Concretely, an element of $\mathfrak{g}\otimes_{\mathbb{R}}\mathbb{C}$ is a formal combination of $\vec e_{\imath}$ and $i \vec e_{\imath}$ with complex coefficients, and the combinations $N_{\imath,\pm}$ require the formal unit $\mathsf{i}$, which must be distinguished from the scalar imaginary $i$ already present in $\mathbb{B}$ and in the boost generators $B_{\mathrm{boost},k}=i\vec e_{\imath}$.

**Parity.** The two factors are exchanged by parity, $N_{\imath,+}\leftrightarrow N_{-,\imath}$, which is an outer automorphism of the Lorentz group and not an element of $SO_{+}(1,3)$. Correspondingly, a representation labelled $(m,n)$ is sent to $(p,q)$ by parity. This is the algebraic origin of the value of the Weyl spinors.

## Finite-Dimensional Representations

A finite-dimensional representation of the Lorentz group is a continuous homomorphism $SO_{+}(1,3)\to GL(V)$, or equivalently — because every such representation lifts — a representation of the double cover $SL(2,\mathbb{C})$ that is trivial on $\{\pm e_t\}$ (see the next section). Complex representations of the compact subgroup $SU(2)$ are completely reducible, and the same holds for $SL(2,\mathbb{C})$; so it suffices to describe the irreducible ones.

**The label $(m,n)$.** Let $V_s$ denote the irreducible $\mathrm{SU}(2)$-module of dimension $2s+1$, $s\in\tfrac12\mathbb{Z}_{\geq0}$, i.e. the symmetric power $\operatorname{sym}^{2s}(\mathbb{C}^2)$ in the matrix realisation. The finite-dimensional irreducible representations of $SL(2,\mathbb{C})$ are the outer tensor products
$$
(m,n)=V_m\boxtimes V_n,\qquad m,n\in\tfrac12\mathbb{Z}_{\geq0},
\qquad
\dim_{\mathbb{C}}(m,n)=(2m+1)(2n+1).
$$
Equivalently, writing $m=s_1$, $n=s_2$, the labels $(s_1,s_2)$ are the highest weights of the two $\mathfrak{su}(2)$ halves of the preceding section. The first index refers to the holomorphic (self-dual) half and the second to the antiholomorphic (anti-self-dual) half.

**Dictionary.** The low-lying representations have direct interpretations in the biquaternion framework.

| Representation | Dimension | Object |
|---|---|---|
| $(0,0)$ | $1$ | Lorentz scalar |
| $(\tfrac12,0)$ | $2$ | left-handed Weyl spinor |
| $(0,\tfrac12)$ | $2$ | right-handed Weyl spinor |
| $(\tfrac12,\tfrac12)$ | $4$ | four-vector (the biquaternion algebra as a module) |
| $(1,0)$ | $3$ | self-dual antisymmetric 2-form |
| $(0,1)$ | $3$ | anti-self-dual antisymmetric 2-form |
| $(1,0)\oplus(0,1)$ | $6$ | adjoint representation |
| $(1,1)$ | $9$ | symmetric traceless rank-2 tensor |

The Dirac spinor is the direct sum $(\tfrac12,0)\oplus(0,\tfrac12)$, of dimension $4$. The electromagnetic field strength, a rank-2 antisymmetric tensor, decomposes into its self-dual and anti-self-dual parts, transforming as $(1,0)$ and $(0,1)$; this is the representation-theoretic content of the complex combination $\vec E+i\vec B$. The adjoint representation of the Lorentz algebra is $(1,0)\oplus(0,1)$, of dimension $6$, matching the six generators of the Lie algebra.

**Restriction to rotations.** Under the maximal compact subgroup $SU(2)\subset SL(2,\mathbb{C})$ the representation $(m,n)$ restricts as
$$
(m,n)\big|_{SU(2)}\;\cong\;V_m\otimes V_n ,
$$
which decomposes by the Clebsch–Gordan rule into $\mathrm{SU}(2)$-irreps. For example,
$$
(\tfrac12,\tfrac12)\big|_{SU(2)}\cong V_{\tfrac12}\otimes V_{\tfrac12}\cong V_1\oplus V_0,
$$
i.e. $3\oplus1$: under spatial rotations the four-vector splits into a spatial vector (three components) and a scalar (the time component). This is the representation-theoretic statement that rotations do not mix time with space. The Clebsch–Gordan rule and the tensor products of the $(m,n)$ are developed in the companion article on biquaternion representation theory.

**Complete reducibility and tensor products.** Every finite-dimensional representation is a direct sum of irreducibles, and the tensor product of two irreducibles decomposes by the product of the two $\mathrm{SU}(2)$ Clebsch–Gordan rules:
$$
(m,n)\otimes(m_2,n_2)\;\cong\;\bigoplus_{k=0}^{2\min(m,m_2)}\ \bigoplus_{k_2=0}^{2\min(n,n_2)}\bigl(m+m_2-k,\,n+n_2-k_2\bigr),
$$
the sums running over integer steps. For instance,
$$
(\tfrac12,\tfrac12)\otimes(\tfrac12,\tfrac12)\cong(0,0)\oplus(1,0)\oplus(0,1)\oplus(1,1),
$$
of dimension $1+3+3+9=16=4\times4$.

**Polynomial representations and the $*$-unitary trick.** The finite-dimensional irreducibles of the complex group are exactly the **polynomial** (equivalently holomorphic, equivalently algebraic) ones: the matrix entries are polynomial in the entries of the group element, and such representations are the symmetric powers $V_s=\operatorname{sym}^{2s}(\mathbb{C}^2)$ of the defining module, of highest weight $2s$ and spin $s$. Restriction to the maximal compact subgroup $SU(2)$ is an equivalence of categories, the **$*$-unitary trick**,
$$
\left\{\text{f.d. polynomial representations of }SL(2,\mathbb{C})\right\}\simeq\left\{\text{f.d. }{}^{*}\text{-unitary representations of }SU(2)\right\},
$$
complexifying the Lie algebra and exponentiating; the two sides are parameterised by the same highest weights. What the $*$-unitary trick does not carry across is unitarity for the non-compact group itself, a point taken up in §*$*$-Unitary Representations*.

**Tensor powers of the spinor.** Iterating the Clebsch–Gordan rule decomposes the $N$-fold tensor power of the defining module,
$$
V_{1/2}^{\otimes N}\cong\bigoplus_{k=0}^{\lfloor N/2\rfloor}\left[\binom Nk-\binom N{k-1}\right]V_{N/2-k},
$$
the multiplicity of $V_{N/2-k}$ being the ballot (Catalan-triangle) number $\binom Nk-\binom N{k-1}$.

**Physical interpretation: addition of angular momenta.** The Clebsch–Gordan rule is the quantum rule for combining two angular momenta: $V_s\otimes V_{\imath}$ is the state space of a composite system whose parts carry spins $s$ and $k$, and the decomposition lists its total-spin sectors. The case $V_{1/2}\otimes V_{1/2}\cong V_1\oplus V_0$ is the addition of two spin-$\tfrac12$ particles into a triplet and a singlet, and $V_{1/2}^{\otimes3}\cong V_{3/2}\oplus2V_{1/2}$ is the quartet and the two doublets of three; the ballot numbers are the multiplicities with which each total spin occurs. The invariant $\varepsilon$ that produces the scalar $V_0$ is the antisymmetric two-particle state, the singlet of the framework.

**The defining representation and its two dualities.** The defining module $V_{1/2}=\mathbb{C}^2$ is **self-dual** for $SL(2,\mathbb{C})$: since the determinant is one, the alternating form $\varepsilon(u,v)=u_xv_2-u_yv_1$ is invariant and identifies $V_{1/2}^{*}$ with $V_{1/2}$. Its **conjugate** $\overline{V_{1/2}}=(0,\tfrac12)$ is a different, inequivalent representation — the other value — and parity exchanges the two; the direct sum is the Dirac spinor $\mathcal{S}_{\mathrm{rep}}=(\tfrac12,0)\oplus(0,\tfrac12)$ of the dictionary, and the tensor product is the four-vector representation $V_{1/2}\otimes\overline{V_{1/2}}\cong(\tfrac12,\tfrac12)$.

**Physical interpretation: the one-particle module and the chiral fields.** The defining module is the **one-particle module**: a state of a biquaternion field is a section of it or of its conjugate, which is why the framework carries a Dirac pair rather than a single Weyl spinor, and why the mass term, which couples the two values, is a parity-respecting bilinear. The two inequivalent representations are the two values of a massless spin-$\tfrac12$ field, and the non-descent of the half-integral representations to $SO_{+}(1,3)$ is the spinor double cover.

## Where the Biquaternion Algebra Sits

The biquaternion algebra is not merely the home of the rotors; it is itself a representation of the group it defines. Three distinct structures should be distinguished.

**As the vector representation.** Under the conjugation action
$$
\tilde{Q}\ \longmapsto\ \tilde U_{\mathrm{lor}}\,\tilde{Q}\,\tilde U_{\mathrm{lor}}{}^{*},
\qquad \tilde{Q}\in\mathbb{B},\quad \tilde U_{\mathrm{lor}}\in SL(2,\mathbb{C}),
$$
the four-complex-dimensional algebra $\mathbb{B}\cong M_2(\mathbb{C})$ carries the irreducible representation
$$
\mathbb{B}\;\cong\;M_2(\mathbb{C})\;\cong\;S\otimes\bar S\;\cong\;(\tfrac12,\tfrac12),
$$
where $S=\mathbb{C}^2$ is the defining (left-handed) module and $\bar S$ its conjugate. The material subspace $\mathbb{B}_{\Phi}$ is a real form of this complex representation: complexifying it gives $\mathbb{B}_{\Phi}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{B}$, and the anti-Hermitian elements are exactly the four-vectors of the companion articles. In this sense the biquaternion algebra **is** the complexified four-vector representation, and $\mathbb{B}_{\Phi}$ is its real slice.

**As the defining module, twice.** Regarded instead as a left module over itself and acted on by left multiplication, the algebra decomposes as
$$
\mathbb{B}\;\cong\;S\oplus S\;\cong\;(\tfrac12,0)\oplus(\tfrac12,0),
$$
two copies of the defining representation. This is the module structure behind the identification $\mathbb{B}\cong M_2(\mathbb{C})\cong\operatorname{End}_{\mathbb{C}}(S)$, and it is developed in the companion article on the spinor module. The point to keep in view is that the same algebra carries different representations depending on which action is used: left multiplication gives two copies of $(\tfrac12,0)$, while conjugation gives the single irreducible $(\tfrac12,\tfrac12)$.

**As the even Clifford algebra.** Finally, $\mathbb{B}\cong\mathrm{Cl}_{+,1,3}$ is the even subalgebra of the Clifford algebra of Minkowski space, and the spin group sits inside it,
$$
\operatorname{Spin}(1,3)\cong SL(2,\mathbb{C})\subset\mathbb{B}\subset \mathrm{Cl}_{1,3}.
$$
The spinor representation is the restriction of the Clifford module to the even subalgebra, which is why its action is one-sided; the four-vector representation is the signed inner conjugation action on the odd part, which is why it is two-sided. This correspondence is the algebraic origin of the whole structure and is treated in the companion article on the spinor module.

**The same group under other names.** The abstract group generated by the unit-norm biquaternions is the Lorentz group, and geometry knows it under three further names. In the relevant dimensions, up to the usual finite covers, it is the group of motions of hyperbolic space — the hyperboloid model of hyperbolic three-space is the orbit of a timelike vector under exactly the conjugation action above; it is the Möbius group $\mathrm{PSL}(2,\mathbb{C})$, the conformal group of the celestial sphere on which the rotors act by fractional linear transformations; and it is the Laguerre group of the plane, the stabiliser of the family of planes in the Lie sphere group of *Möbius and Lie Sphere Geometry*. The identifications are old, and the Laguerre one was pointed out by Cartan (1912) and Poincaré (1912). Naming them keeps the rotor picture of this article from being read as the only interpretation of the same group: rotor conjugation, the Möbius action on the celestial sphere, and the Laguerre action on oriented circles and planes are three presentations of one group, and the history of the geometry is older than the history of the physics.

## The Two-to-One Cover

The map $\mathrm{Ad}:SL(2,\mathbb{C})\to SO_{+}(1,3)$ has kernel $\{\pm e_t\}$. This single fact controls the representation theory.

Because $\mathrm{Ad}$ is two-to-one and surjective, the groups have the same Lie algebra but different global structure:
$$
\boxed{\;SO_{+}(1,3)\cong SL(2,\mathbb{C})/\{\pm e_t\},
\qquad
\pi_1\bigl(SO_{+}(1,3)\bigr)\cong\mathbb{Z}/2\mathbb{Z}\;},
$$
while $SL(2,\mathbb{C})$ is simply connected. The Lorentz group is doubly connected, and $SL(2,\mathbb{C})$ is its universal cover.

On a representation $(m,n)$, the central element $-e_t$ acts by the scalar
$$
(-1)^{2m+2n}=(-1)^{2(m+n)} .
$$
Consequently:

- If $m+n\in\mathbb{Z}$, the element $-e_t$ acts trivially, and the representation descends to a genuine representation of the Lorentz group $SO_{+}(1,3)$. This is the **integer-spin** (tensor) case: $(0,0)$, $(\tfrac12,\tfrac12)$, $(1,0)$, $(1,1)$, and so on.
- If $m+n\in\tfrac12+\mathbb{Z}$, the element $-e_t$ acts as $-\mathrm{id}$, and the representation does **not** descend: it is a genuine **spin representation** of the double cover $SL(2,\mathbb{C})$. This is the **half-integer-spin** case: $(\tfrac12,0)$, $(0,\tfrac12)$, $(\tfrac32,0)$, and so on.

The defining spinor $(\tfrac12,0)$ is the simplest example: $\mathsf{M}_2(-e_t)=-I_2$, so $\pm\tilde U_{\mathrm{lor}}$ act differently on every spinor, whereas they act identically on every four-vector. In particular a rotation by $2\pi$, which is $e_t$ in the four-vector representation, is $-e_t$ on the spinor module; a rotation by $4\pi$ is the identity on both. The spinor therefore carries a genuine two-valued representation, and the sign of a spinor is a degree of freedom invisible to any four-vector. The companion article on the spinor module develops the spinor action and the bilinear pairings in detail; the point recorded here is its representation-theoretic classification.

## $*$-Unitary Representations

A representation is **$*$-unitary** if it carries an invariant positive-definite Hermitian form. On the defining module $V_{1/2}=\mathbb{C}^2$ the standard Hermitian form is invariant under $SU(2)$, so $V_{1/2}$ is $*$-unitary for the compact form; it is **not** $*$-unitary for $SL(2,\mathbb{C})$, because the non-compact hyperbolic one-parameter subgroups — the boosts of the preceding sections — do not preserve any positive-definite form. More generally a non-compact simple group has no nontrivial finite-dimensional $*$-unitary representation, since the image would lie in a compact group. Hence the only finite-dimensional $*$-unitary representation of the Lorentz group is the trivial one, and no finite-dimensional representation carries a boost on a positive-definite state space.

**Physical interpretation: why the Lorentz action is not $*$-unitary.** Unitarity is what selects the representations that carry a positive-definite probability, so the statement that the finite-dimensional representations of $SL(2,\mathbb{C})$ are not $*$-unitary is the statement that a boost cannot be implemented by a finite-dimensional $*$-unitary operator: a boost is unbounded, and a finite-dimensional $*$-unitary representation of a non-compact group would have compact image. The parameter that makes a boost unbounded is the rapidity, and it is exactly the parameter that a finite multiplet cannot carry.

**The principal series.** Physics recovers unitarity by passing to infinite-dimensional representations. Let $P=MAN$ be the Borel subgroup of upper triangular matrices, with
$$
M=\{\operatorname{diag}(u,u^{-1}):|u|=1\}\cong \mathrm{U}(1),\qquad
A=\{\operatorname{diag}(\exp(t/2),\exp(-t/2)):t\in\mathbb{R}\},
$$
and $N$ unipotent. For $n_{\mathrm{par}}\in\mathbb{Z}$ and $\digamma_{\mathrm{par}}\in\mathbb{R}$ the $*$-unitary character $\xi_{n_{\mathrm{par}},\digamma_{\mathrm{par}}}(man)=u^{n_{\mathrm{par}}}\exp(i\theta_{\mathrm{pwt}})$ induces a $*$-unitary representation of the group, with $\theta_{\mathrm{pwt}}=\digamma_{\mathrm{par}} t$ real because the character frequency and the group parameter are real.
$$
\pi_{m,\digamma_{\mathrm{par}}}=\operatorname{Ind}_{P,G}(\xi_{m,\digamma_{\mathrm{par}}}),
$$
the **principal series**: $*$-unitary by construction, irreducible for generic parameters and tempered for $\digamma_{\mathrm{par}}\in\mathbb{R}$, with $m$ a discrete parameter and $\digamma_{\mathrm{par}}$ a continuous one. Together with the **complementary series**, whose continuous parameter is purely imaginary and bounded, and the trivial representation, this is the $*$-unitary dual of $SL(2,\mathbb{C})$; the finite-dimensional polynomial representations are not in it, except for the trivial one. The compact subgroup $SU(2)$ supplies the finite-dimensional multiplets, and the passage from its discrete highest weights to the continuous parameter of the principal series is the complexification of the $*$-unitary dual.

Physically the principal series is the mode content of a field on the mass shell: the discrete parameter $m$ is the spin about the boost axis and the continuous parameter $\digamma_{\mathrm{par}}$ the rapidity of the boost, and the non-compact symmetry is realised on an infinite-dimensional space rather than on the finite multiplet of a compact group.

### The Stabilisers of a Direction and Their Series

The representations above are those of the full group $SL(2,\mathbb{C})$. A spinfoam boundary triangle uses a smaller group, and the smaller group's dual is of a different shape, so it is worth recording which subgroup and which series.

**A space-like direction.** The subgroup of $SL(2,\mathbb{C})$ fixing a **space-like** vector of the three-dimensional Lorentzian subspace $\mathbb{R}^{1,2}$ is
$$
SU(1,1)\cong SL(2,\mathbb{R})\cong Sp(2,\mathbb{R}),
$$
the double cover of $SO(1,2)$, generated in the algebra by the boost $B_{\mathrm{boost},k}$ whose plane is space-like together with the rotation $\vec e_{\imath}$ about the same axis. It is the non-compact rank-one real form of $SL(2,\mathbb{C})$, and it is the same group the companion article *The Harmonic Oscillator in Biquaternionic Form* meets as the dynamical group $Sp(2,\mathbb{R})$ of the oscillator's squeezings. Its $*$-unitary dual is **not** the principal series of $SL(2,\mathbb{C})$: being of rank one it consists of the trivial representation, the **discrete series** with parameters in $-\tfrac12\mathbb{N}$, the **continuous series** with a real parameter, and the complementary series. Its homogeneous spaces are the two hyperboloids of $\mathbb{R}^{1,2}$: the time-like one, whose vector stabiliser is the compact $\mathrm{U}(1)$, and the space-like one, whose vector stabiliser is the non-compact one-parameter subgroup of boosts.

**The three spaces, and the three spinor models.** Two groups and three transitive spaces are what a spinfoam boundary uses:
$$
S^2=SU(2)/\mathrm{U}(1),\qquad H_{\pm}=SU(1,1)/\mathrm{U}(1),\qquad H_{\mathrm{sl}}\ (\text{stabiliser }SO(1,1)),
$$
the sphere in $\mathbb{R}^3$ with $\delta^{(3)}=\mathrm{diag}(-1,-1,-1)$, and the two hyperboloids of $\mathbb{R}^{1,2}$ with $\delta^{(1,2)}=\mathrm{diag}(1,-1,-1)$ — the **two-sheeted** time-like one, $t^2-x^2-y^2=1$, whose compact stabiliser $\mathrm{U}(1)$ is what the discrete series attaches to, and the **one-sheeted** space-like one, $t^2-x^2-y^2=-1$, whose non-compact stabiliser is what the continuous series attaches to. Each is modelled on spinors of the defining module, and the models are the ones the external paper cited below constructs. With the indefinite pairing $[u\vert v]=u^{\dagger}\sigma_3v$, invariant under $SU(1,1)$ and not under all of $SL(2,\mathbb{C})$, and the triple
$$
\varsigma_1=i\vec e_z,\qquad \varsigma_2=-\vec e_y,\qquad \varsigma_3=\vec e_x,\qquad \varsigma=i\vec e_z\bigl(1,\,i\vec e_x,\,i\vec e_y\bigr),
$$
which satisfies
$$
\varsigma_i\varsigma_j=\delta^{(1,2)}_{ij}-i\sum_{\imath,l}\varepsilon_{\imath\jmath\ell}\,\delta^{(1,2)}_{\imath l}\,\varsigma_l
$$
(verified here, as is the Hermiticity of $i\vec e_z\,\varsigma_i$). The signs of the contraction are carried by $\delta^{(1,2)}_{\imath l}$, so the sum is written out; the vector maps are
$$
v_i=z^{\dagger}\sigma_i z\ \text{for }S^2,\qquad
v_i=\tfrac12\,z^{\dagger}\sigma_3\varsigma_i z\ \text{for }H_{\pm},\qquad
v_i=z_2^{\dagger}\sigma_3\varsigma_i z_1\ \text{for }H_{\mathrm{sl}},
$$
the first from one Weyl spinor with the definite pairing, the second from one Weyl spinor with the indefinite pairing, and the third from a **pair** of Majorana spinors with a real structure commuting with $SU(1,1)$ in place of the complex conjugation of the other two. The bilinears close, under a symplectic form on the spinor space, into the Poisson algebra of $\mathfrak{so}(1,2)\cong\mathfrak{su}(1,1)$, with the paper's form $\{v_i,v_j\}=-\sum_{\imath,l}\varepsilon_{\imath\jmath\ell}\delta_{\imath l}v_l$; the closure was recomputed here on generic elements.

**Physical interpretation: the group a boundary triangle sees.** The distinction matters because the causal character of a triangle and of its tetrahedron selects the subgroup of the local Lorentz group in which the triangle's holonomy lies. A space-like triangle of a space-like tetrahedron gives the compact $SU(2)$ and a discrete spin label; the two time-like cases give $SU(1,1)$ and a label drawn from the discrete or the continuous series. A compact group has finite-dimensional $*$-unitary multiplets and a non-compact one does not, so it is exactly the non-compact case that carries an infinite-dimensional boundary label — which is why the time-like triangle is the difficult one in the spinfoam programme.

## Summary

The group of unit-norm biquaternions is $SL(2,\mathbb{C})$, the double cover of the restricted Lorentz group $SO_{+}(1,3)$; rotor conjugation $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ is the covering homomorphism, with kernel $\{\pm e_t\}$. The same abstract group is known in geometry as the group of motions of hyperbolic three-space, as the Möbius group $\mathrm{PSL}(2,\mathbb{C})$, and as the Laguerre group of the plane.

Within the group, the rotations form the subgroup $SU(2)\subset\mathbb{B}_{H}$, while the boosts are the Hermitian unit-norm biquaternions $\mathcal{B}\subset\mathbb{B}_{\Psi}$. The boosts are closed under inverse but not under multiplication: the product of two boost rotors is Hermitian exactly when the boosts are collinear, and otherwise is a boost times a rotation. The rotation angle is the Thomas–Wigner angle,
$$
\tan\frac{\theta_{\mathrm{wgn}}}{2}
=\frac{\sinh\frac{\theta_{\mathrm{rap},1}}{2}\sinh\frac{\theta_{\mathrm{rap},2}}{2}\sin\theta}
{\cosh\frac{\theta_{\mathrm{rap},1}}{2}\cosh\frac{\theta_{\mathrm{rap},2}}{2}+\sinh\frac{\theta_{\mathrm{rap},1}}{2}\sinh\frac{\theta_{\mathrm{rap},2}}{2}\cos\theta},
$$
about the axis $-\vec u_x\times\vec u_y$; the boost factor has the composite rapidity $\cosh\theta_{\mathrm{rap},\mathrm c}=\cosh\theta_{\mathrm{rap},1}\cosh\theta_{\mathrm{rap},2}+\sinh\theta_{\mathrm{rap},1}\sinh\theta_{\mathrm{rap},2}\cos\theta$. Every unit-norm biquaternion has a unique polar decomposition $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ into a boost and a rotation.

The real Lie algebra is $\mathrm{SL}(2,\mathbb{C})_{\mathbb{R}}$, spanned by rotations $\vec e_{\imath}$ and boosts $B_{\mathrm{boost},k}=i\vec e_{\imath}$, with $[B_{\mathrm{boost},j},B_{\mathrm{boost},k}]=-2\varepsilon_{j\imath l}\vec e_l$; its complexification splits into two commuting $\mathrm{SU}(2)$'s, the self-dual and anti-self-dual halves. The finite-dimensional irreducibles are the $(m,n)$, $m,n\in\tfrac12\mathbb{Z}_{\geq0}$, of dimension $(2m+1)(2n+1)$; the biquaternion algebra carries $(\tfrac12,\tfrac12)$ under conjugation. Representations with $m+n\in\mathbb{Z}$ descend to $SO_{+}(1,3)$; those with $m+n\in\tfrac12+\mathbb{Z}$ are genuine spin representations of the double cover.

The group that carries the transformations is represented as follows. The group of invertibles is $\mathbb{B}^{\times}\cong GL_2(\mathbb{C})$, of real dimension $8$, with the unit-norm subgroup $SL(2,\mathbb{C})$, the maximal compact subgroups $\mathrm{U}(2)$ and $SU(2)$, and the finite-dimensional algebraic representations of $GL_2(\mathbb{C})$ parameterised by the highest weight $(\eta_1,\eta_2)$. The defining module $V_{1/2}=\mathbb{C}^2$ is self-dual, and its conjugate is the other value: the two are the Weyl spinors, their sum is the Dirac spinor and their tensor product the four-vector representation $(\tfrac12,\tfrac12)$; the adjoint representation is $(1,0)\oplus(0,1)$. Tensor products obey the Clebsch–Gordan rule, with the ballot numbers counting the total-spin sectors of the tensor powers of the spinor. Unitarity is preserved by complexification only for the compact subgroup $SU(2)$; the only finite-dimensional $*$-unitary representation of $SL(2,\mathbb{C})$ is the trivial one, and the $*$-unitary representations are the infinite-dimensional principal and complementary series, the mode content of a field on the mass shell. The subgroup fixing a space-like direction is $SU(1,1)\cong SL(2,\mathbb{R})\cong Sp(2,\mathbb{R})$, the double cover of $SO(1,2)$, whose $*$-unitary dual is the discrete and continuous series rather than the principal series of the full group; it acts on the sphere $S^2=SU(2)/\mathrm{U}(1)$ and on the two hyperboloids $H_{\pm}=SU(1,1)/\mathrm{U}(1)$ and $H_{\mathrm{sl}}$, each modelled on one or two spinors of the defining module with the definite or the indefinite pairing.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_x\vec e_y=\vec e_z$ |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian subspace (material sector), home of four-vectors |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (informational sector), home of boost rotors |
| $\mathbb{B}_{H}$ | Real-quaternion subspace, home of rotation rotors |
| $\langle\tilde Q\rangle_{\natural} = \langle\tilde Q,\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$ | Biquaternion norm |
| $\tilde U_{\mathrm{lor}}\in SL(2,\mathbb{C})$ | Unit-norm biquaternion (Lorentz rotor) |
| $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ | Rotor conjugation (four-vector action) |
| $\mathrm{Ad}:SL(2,\mathbb{C})\to SO_{+}(1,3)$ | Two-to-one covering homomorphism, kernel $\{\pm e_t\}$ |
| $\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ | Boost rotor (Hermitian positive, in $\mathbb{B}_{\Psi}$) |
| $\tilde u_{\mathrm r}=\cos\tfrac{\theta_{\mathrm{rot}}}{2}+\sin\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ | Rotation rotor (unit real quaternion, in $SU(2)$) |
| $\theta_{\mathrm{rap}}$ | Rapidity, $\tanh\theta_{\mathrm{rap}}=v_b$ |
| $\theta_{\mathrm{wgn}}$ | Thomas–Wigner rotation angle |
| $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | Cartan (polar) decomposition: boost times rotation |
| $\vec e_{\imath}$, $B_{\mathrm{boost},k}=i\vec e_{\imath}$ | Rotation and boost generators |
| $[\vec e_j,\vec e_{\imath}]=2\varepsilon_{j\imath l}\vec e_l$, $[\vec e_j,B_{\mathrm{boost},k}]=2\varepsilon_{j\imath l}B_{\mathrm{boost},l}$, $[B_{\mathrm{boost},j},B_{\mathrm{boost},k}]=-2\varepsilon_{j\imath l}\vec e_l$ | Lie brackets |
| $N_{\imath,\pm}=\frac12(\vec e_{\imath}\pm\mathsf{i}(i\vec e_{\imath}))$ | Generators of the two $\mathrm{SU}(2)$ halves |
| $(m,n)=V_m\boxtimes V_n$ | Irreducible representation, $\dim=(2m+1)(2n+1)$ |
| $(\tfrac12,0)$, $(0,\tfrac12)$ | Left- and right-handed Weyl spinors |
| $(\tfrac12,\tfrac12)$ | Four-vector (biquaternion algebra as module) |
| $m+n\in\mathbb{Z}$ vs $\tfrac12+\mathbb{Z}$ | Descends to $SO_{+}(1,3)$ vs genuine spin representation |
| $\mathbb{B}^{\times}\cong GL_2(\mathbb{C})$ | Group of invertibles; real dimension $8$ |
| $\mathrm{U}(2)$ | $*$-Unitary biquaternions; maximal compact subgroup of $\mathbb{B}^{\times}$ |
| $(\eta_1,\eta_2)$ | Highest weight of an algebraic representation of $GL_2(\mathbb{C})$ |
| $V_s$ | Irreducible representation of spin $s$, highest weight $2s$, dimension $2s+1$ |
| $V_{1/2}^{\otimes N}$ | Ballot-number decomposition of the tensor powers of the spinor |
| $\operatorname{Ind}_{P,G}(\xi_{m,\digamma_{\mathrm{par}}})$ | Principal series of $SL(2,\mathbb{C})$; $P=MAN$ the Borel subgroup |
| $SU(1,1)\cong SL(2,\mathbb{R})\cong Sp(2,\mathbb{R})$ | Subgroup fixing a space-like direction; double cover of $SO(1,2)$ |
| $S^2$, $H_{\pm}$, $H_{\mathrm{sl}}$ | Sphere, two-sheeted time-like hyperboloid, one-sheeted hyperboloid |
| $[u\vert v]=u^{\dagger}\sigma_3v$ | Indefinite $SU(1,1)$-invariant pairing |
| $\varsigma_1=\sigma_3$, $\varsigma_2=i\sigma_2$, $\varsigma_3=-i\sigma_1$ | Triple of $SU(1,1)$ generators; $\varsigma_i\varsigma_j=\delta^{(1,2)}_{ij}-i\sum_{\imath,l}\varepsilon_{\imath\jmath\ell}\delta^{(1,2)}_{\imath l}\varsigma_l$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |

## Further Reading

- Steven Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the Lorentz group, its Lie algebra, and the construction of the representations from two Weyl spinors.
- Wu-Ki Tung, *Group Theory in Physics* (World Scientific, 1985), for the finite-dimensional representation theory of the Lorentz group and the $(m,n)$ labelling.
- Élie Cartan and G. Fano, "La théorie des groupes continus et la géométrie," *Encyclopédie des Sciences Mathématiques Pures et Appliquées* **3**(1) (1915; completed posthumously 1955) 39–43, for the identification of the Lorentz group with the Laguerre group; and Henri Poincaré's report on Cartan's work, *Acta Mathematica* **38** (1921) [1912], for the same identification.
- I. M. Gel'fand, R. A. Minlos, and Z. Ya. Shapiro, *Representations of the Rotation and Lorentz Groups and Their Applications* (Pergamon, 1963), for the classical treatment of the Lorentz group representations and the two $\mathrm{SU}(2)$ decomposition.
- William Fulton and Joe Harris, *Representation Theory: A First Course* (Springer, 1991), for $\mathrm{SL}(2,\mathbb{C})$ representations, the Clebsch–Gordan rule, and the highest-weight classification.
- Anthony W. Knapp, *Representation Theory of Semisimple Groups: An Overview Based on Examples* (Princeton University Press, 1986), for the principal and complementary series and the $*$-unitary dual of $SL(2,\mathbb{C})$.
- V. Bargmann, "Irreducible unitary representations of the Lorentz group," *Annals of Mathematics* **48** (1947) 568–640, for the classification of the $*$-unitary irreducible representations of $SL(2,\mathbb{C})$ and of its rank-one subgroups, including the discrete and continuous series.
- J. D. Simão, "Biquaternions, Majorana spinors and time-like spin-foams," arXiv:2401.10324 [gr-qc] (2024), for the causal-character grading of a spinfoam boundary into $SU(2)$ and $SU(1,1)$ with the discrete and continuous series, the Weyl- and Majorana-spinor models of $S^2$, $H_{\pm}$ and $H_{\mathrm{sl}}$, the $\varsigma$ triple, and the $\mathfrak{su}(1,1)$ closure of the bilinears. External; cited for the boundary only.
- Companion article [The Harmonic Oscillator in Biquaternionic Form](the-harmonic-oscillator-in-biquaternionic-form.html), for the dynamical group $Sp(2,\mathbb{R})\cong SU(1,1)$ of the oscillator's squeezings and the $\mathfrak{su}(1,1)$ Lie algebra in a non-relativistic setting.
- Brian C. Hall, *Lie Groups, Lie Algebras, and Representations* (Springer, 2015), for the Lie-algebra structure, the Killing form, and the complexification.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the Clifford-algebra origin of the spin group and the double cover of the Lorentz group.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the two-component spinor calculus and the self-dual/anti-self-dual decomposition.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the rotor formulation of boosts and rotations and the Thomas–Wigner rotation.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the original formulation of the Lorentz group in the even subalgebra.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1999), for the Thomas precession in its physical setting.
