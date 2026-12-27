# __The Lorentz Group as Biquaternion Norm Automorphisms__

----> <a href="../articles_physics_simplified/the-lorentz-group-as-biquaternion-norm-automorphisms_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The Lorentz group of the biquaternion framework has so far been introduced in two ways: as the group of unit-norm biquaternions, and as the group of Hermitian pairs they generate. Both descriptions take the group as given and derive its action. This article takes the opposite route. It asks what group the algebra *forces* when the biquaternion norm is regarded as the structure to be preserved, and shows that the answer is the Lorentz group, with the rotor description recovered as the coordinate form of the automorphisms.

**The norm is one form on the whole algebra, and the slices are its readings.** Nothing in this article needs a sector: the norm is multiplicative on $\mathbb{B}$, the automorphism group is the group of elements that preserve it, and the two real slices of the algebra are two restrictions of the one form. The inertial signature of each restriction is the topic of §*The Real Slice and the Minkowski Form*, and the difference between the two signatures is the sign of one form and not a difference of automorphism groups. A reader who wants the particle reading of the slice will find it named once, in §*The Real Slice*, and nowhere else in the argument.

The point of the automorphism interpretation is that the biquaternion norm is not an extra structure laid on the algebra. It is the algebra's own multiplicative quadratic form,

$$
\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath\in\{t,x,y,z\}}Q_{\imath}^2,
$$

and it satisfies

$$
\langle\tilde{Q}\tilde Q_1\rangle_{\natural} = \langle\tilde{Q}\rangle_{\natural}\,\langle\tilde Q_1\rangle_{\natural}
$$

for all biquaternions $\tilde{Q},\tilde Q_1$. A multiplicative quadratic form on a four-dimensional algebra is a rare object, and the group that preserves it is thereby tied to the algebra's multiplication rather than imposed from outside. The automorphism group of the form on the complex algebra is $O(4,\mathbb{C})$; the automorphisms that also preserve the algebra's **real structure** — the anti-Hermitian material slice — form the Lorentz group.

Four statements organize the article. The first three are the levels at which the identification by the **form** can be read; the fourth is the level supplied by the **product**.

- **At the complex level**, $\langle\cdot\rangle_{\natural}$ is a nondegenerate symmetric form on $\mathbb{B}\cong\mathbb{C}^4$, and the automorphism group is the complex orthogonal group $O(4,\mathbb{C})$. Via the determinant realization $N=\det\mathsf M_2$, the connected component is $SO(4,\mathbb{C})\cong(SL(2,\mathbb{C})\times SL(2,\mathbb{C}))/\{\pm(e_t,e_t)\}$, acting by $\tilde{Q}\mapsto A\tilde{Q}B^{*}$.
- **At the real level**, the restricted form on the anti-Hermitian slice is the Minkowski interval $\langle\tilde Q\rangle_\natural$ with $Q_t=i q'_t$, and the automorphisms preserving the slice are the real orthogonal maps of inertia $(3,1)$, with identity component the restricted Lorentz group $SO_{+}(1,3)$.
- **At the rotor level**, the identity component is exactly the group of Hermitian pairs $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ with the Lorentz rotor $\tilde U_{\mathrm{lor}}$, a unit-norm biquaternion, and the correspondence is two-to-one.
- **At the algebra level**, the automorphisms that preserve the **product** and not only the form are the inner ones, and they form the subfamily $AB^{*}=I$, the group $SO(3,\mathbb{C})\cong PGL(2,\mathbb{C})$ inside $SO(4,\mathbb{C})$. As a real group this is again the restricted Lorentz group, and it acts as the Lorentz group on a real coordinate system that is *bilinear* in the coordinates of a complex 3-space, with the causal structure following from an identity rather than from a postulate. That route is the source's, and the section *The Algebra Automorphisms: the Diagonal, and an Induced Causality* treats it as the middle case between the norm and the slice.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the norm as a multiplicative quadratic form | [The Algebraic Norm of the Quaternionic Bilinear Product](../articles_maths/the-algebraic-norm-of-the-quaternionic-bilinear-product.html) |
| automorphisms and derivations | [Biquaternion Automorphisms and Derivations](../articles_maths/biquaternion-automorphisms-and-derivations.html) |
| the real slices and the two signatures | [The Hermitian Subspace and the Anti-Hermitian Subspace](../articles_maths/the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| isometries of the form and the Cartan decomposition | [The Krein Isometry Group and Its Cartan Decomposition](../articles_maths/the-krein-isometry-group-and-its-cartan-decomposition.html) |
| the four products, forms and norms compared | [Comparison of the Four Products, Their Forms and Their Halves](../articles_maths/comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the Lorentz group, the two-sided action and the invariants | [Biquaternion Rotations and Lorentz Transformations](../articles_maths/biquaternion-rotations-and-lorentz-transformations.html) |

## The Biquaternion Norm as a Quadratic Form

The biquaternion norm is the quadratic map

$$
N:\ \mathbb{B}\longrightarrow\mathbb{C},
\qquad
\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = Q_t^2 + Q_x^2 + Q_y^2 + Q_z^2 ,
$$

whose polarization is the symmetric bilinear form

$$
\langle\tilde{Q},\tilde Q_1\rangle = \tfrac12\left[\langle\tilde{Q}+\tilde Q_1\rangle_{\natural} - \langle\tilde{Q}\rangle_{\natural} - \langle\tilde Q_1\rangle_{\natural}\right]
= Q_tR_0 + Q_xR_1 + Q_yR_2 + Q_zR_3 .
$$

In the coordinate basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$ its matrix is the identity,

$$
\langle\tilde{Q},\tilde Q_1\rangle = \sum_{\imath} Q_{\imath} R_{\imath} ,
\qquad
G = \mathrm{diag}(+1,+1,+1,+1) ,
$$

so $\langle\cdot\rangle_{\natural}$ is a **nondegenerate complex quadratic form of maximal Witt index** on $\mathbb{C}^4$. It is not positive definite over $\mathbb{C}$ — no complex form is — and it is null: it has nonzero null vectors, which are the zero divisors of the companion article *The Light Cone as the Biquaternion Zero-Divisor Cone*.

Two properties make $\langle\cdot\rangle_{\natural}$ the algebra's own form rather than a form on a vector space.

**Multiplicativity.** For all $\tilde{Q},\tilde Q_1$,

$$
\langle\tilde{Q}\tilde Q_1\rangle_{\natural}
= \tilde{Q}\tilde Q_1\,(\tilde{Q}\tilde Q_1)^{\natural}
= \tilde{Q}\tilde Q_1\,\tilde Q_1^{\natural}\,\tilde{Q}^{\natural}
= \tilde{Q}\,\langle\tilde Q_1\rangle_{\natural}\,\tilde{Q}^{\natural}
= \langle\tilde Q_1\rangle_{\natural}\,\tilde{Q}\tilde{Q}^{\natural}
= \langle\tilde{Q}\rangle_{\natural}\,\langle\tilde Q_1\rangle_{\natural},
$$

where the fourth equality uses that $\langle\tilde Q_1\rangle_{\natural}$ is a complex scalar and therefore central in $\mathbb{B}$. The biquaternion norm is a **homomorphism of multiplicative monoids** from $(\mathbb{B},\cdot)$ to $(\mathbb{C},\cdot)$.

**Compatibility with the real structure.** The involutions act on the form by

$$
\langle\tilde{Q}^{*}\rangle_{\natural} = \overline{\langle\tilde{Q}\rangle_{\natural}} = \langle\tilde{Q}\rangle_{\natural}^{*},
\qquad
\langle\tilde{Q}^{\natural}\rangle_{\natural} = \langle\tilde{Q}\rangle_{\natural},
$$

so the form is real on the Hermitian and anti-Hermitian slices. This is what will allow the complex form to restrict to a real form with the Minkowski signs.

**Automorphisms of the form.** An automorphism of $(\mathbb{B},N)$ is an invertible $\mathbb{C}$-linear map $T$ with

$$
\langle T\tilde{Q}\rangle_{\natural} = \langle\tilde{Q}\rangle_{\natural}
\qquad\text{for all }\tilde{Q}\in\mathbb{B}.
$$

Since $\langle\cdot\rangle_{\natural}$ is nondegenerate with matrix the identity, the group of such maps is the complex orthogonal group

$$
O(4,\mathbb{C}) = \{\,T\in GL_4(\mathbb{C}) : T^{T}T = I_4\,\},
$$

of complex dimension six, with connected component $SO(4,\mathbb{C}) = O(4,\mathbb{C})\cap SL_4(\mathbb{C})$. This is the largest group the form alone defines. The Lorentz group will be a real form of it, selected by the requirement that the real structure of the algebra be preserved.

## The Determinant Realization and the Complex Group

The matrix realization makes the form and its automorphisms concrete. With $\mathsf{M}_2$ as in the conventions,

$$
\mathsf{M}_2(\tilde{Q}) =
\begin{pmatrix}
Q_t - iQ_z & -iQ_x - Q_y\\
-iQ_x + Q_y & Q_t + iQ_z
\end{pmatrix},
\qquad
\det\mathsf{M}_2(\tilde{Q}) = Q_t^2+Q_x^2+Q_y^2+Q_z^2 = \langle\tilde{Q}\rangle_{\natural}.
$$

The biquaternion norm **is the determinant**, and $\mathsf{M}_2$ is an isomorphism of $\mathbb{C}$-algebras. The verification of the determinant identity is a direct expansion; it was also checked numerically on random biquaternions, with $\det\mathsf{M}_2(\tilde{Q})$ and $\langle\tilde{Q}\rangle_{\natural}$ agreeing to machine precision.

The determinant is a quadratic form on the four-dimensional space $M_2(\mathbb{C})$, and its automorphism group is classical. Consider the map

$$
L_{A}R_{B}:\ \tilde{Q}\ \longmapsto A\,\tilde{Q}\,B^{*},
\qquad
A,B\in GL_2(\mathbb{C}).
$$

It is invertible and $\mathbb{C}$-linear, and its effect on the form is

$$
\langle L_{A}R_{B}\tilde{Q}\rangle_{\natural} = \det\!\left(A\tilde{Q}B^{*}\right)
= \det A\,\overline{\det B}\,\langle\tilde{Q}\rangle_{\natural}
= \det A\,\overline{\det B}\,\langle\tilde{Q}\rangle_{\natural}.
$$

Preservation of $\langle\cdot\rangle_{\natural}$ therefore requires $\det A\,\overline{\det B} = 1$, and one may normalise both factors to unit determinant; the surviving pairs are $(A,B)\in SL(2,\mathbb{C})\times SL(2,\mathbb{C})$. The kernel of the assignment $(A,B)\mapsto L_{A}R_{B}$ is the set of pairs acting trivially, $L_{A}R_{B} = \mathrm{id}$, which is

$$
\ker = \{\,(\alpha I_2,\imath I_2) : \alpha,\imath\in\mathbb{C}^\times,\ \alpha\bar\imath=1\,\},
\qquad
\alpha^2=\mu^2=1 \ \text{ under the determinant normalization},
\qquad
\ker = \{\pm(e_t,e_t)\} .
$$

Hence

$$
\boxed{\; SO(4,\mathbb{C}) \;\cong\; \frac{SL(2,\mathbb{C})\times SL(2,\mathbb{C})}{\{\pm(e_t,e_t)\}} \;}
\qquad
\text{(complex dimension 3 + 3 = 6).}
$$

The two factors are the two values of the complexified rotation group; in the algebra they correspond to left and right multiplication. This is the complex group of the biquaternion norm. It is not the Lorentz group: it acts on the complexified four-vector space, and its two $SL(2,\mathbb{C})$ factors are independent.

## The Real Slice and the Minkowski Form

The Lorentz group is selected by the algebra's real structure. The **anti-Hermitian slice** is

$$
\mathbb{B}_{\Phi} = \{\tilde{Q}\in\mathbb{B} : \tilde{Q}^{*} = -\tilde{Q}\},
$$

a four-**real**-dimensional subspace, with the real basis $\{ie_t, \vec e_x, \vec e_y, \vec e_z\}$. Writing

$$
\tilde R_\Phi = i r'_t\,e_t + r_x\vec e_x + r_y\vec e_y + r_z\vec e_z,
\qquad r'_t, r_{\imath}\in\mathbb{R},
$$

the biquaternion norm is real and indefinite:

$$
\boxed{\ \langle\tilde R_\Phi\rangle_{\natural} = (i r'_t)^2 + r_x^2 + r_y^2 + r_z^2 = -{r'_t}^2 +r_x^2+r_y^2+r_z^2\ }\ .
$$

The restriction of $\langle\cdot\rangle_{\natural}$ to $\mathbb{B}_{\Phi}$, read in the real coordinates $R_t=i r'_t$, $R_{\imath}=r_{\imath}$, is therefore the level-2 Minkowski interval of the series, of inertia $(3,1)$. The same computation on the other distinguished slices gives the full picture of the form's real restrictions:

| Slice | General element | $\langle\cdot\rangle_{\natural}$ | Inertia |
|---|---|---|---|
| $\mathbb{B}_{H}$ | $a_0e_t + \vec a$, $a_{\imath}\in\mathbb{R}$ | $a_0^2+\vec a^2$ | $(4,0)$, positive definite |
| $\mathbb{B}_{iH}$ | $i(a_0e_t+\vec a)$ | $-(a_0^2+\vec a^2)$ | $(0,4)$, negative definite |
| $\mathbb{B}_{\Phi}$ | $i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | $-{r'_t}^2+r_x^2+r_y^2+r_z^2$ | $(3,1)$, timelike $r'_t$ direction |
| $\mathbb{B}_{\Psi}$ | $h_t\,e_t+i\vec h_\Psi$ | $h_t^2-\vec h_\Psi^{2}$ | $(1,3)$, the mirror of $\mathbb{B}_{\Phi}$ |

The complex form $\mathrm{diag}(+1,+1,+1,+1)$ has real forms with either sign pattern; the two Hermitian-type slices carry the Minkowski real form, the real-quaternion slice the Euclidean one, and the two are exchanged by multiplication by $i$. The physical slice is $\mathbb{B}_{\Phi}$.

The real structure is not decoration: it is what tells the complex group which real form of the algebra is physical. A $\mathbb{C}$-linear automorphism of the complexification need not map $\mathbb{B}_{\Phi}$ to itself. The automorphisms that do are the ones the physical theory uses.

## The Lorentz Group as the Automorphisms of the Slice

Consider the automorphisms of $\langle\cdot\rangle_{\natural}$ that preserve the real slice:

$$
\mathcal{G} = \{\,T\in O(4,\mathbb{C}) : T(\mathbb{B}_{\Phi})\subseteq\mathbb{B}_{\Phi}\,\}.
$$

On $\mathbb{B}_{\Phi}$ the map $T$ is a real-linear transformation, and the condition

$$
\langle T\tilde{Q}\rangle_{\natural} = \langle\tilde{Q}\rangle_{\natural}\ \text{ for all }\tilde{Q}\in\mathbb{B}_{\Phi}
$$

says exactly that $T$ preserves the Minkowski interval $\langle\tilde Q\rangle_\natural$ on the slice. Hence

$$
\boxed{\ \mathcal{G} \;\cong\; O(1,3)\ } ,
$$

the full Lorentz group including the discrete reflections and the time-reversal and parity components. The connected component of the identity is the **restricted Lorentz group** $SO_{+}(1,3)$: the transformations that are proper (determinant $+1$) and orthochronous (preserve the time direction). This is the group the algebra supplies at the real level: the automorphisms of the biquaternion norm that respect the material slice.

The discrete components are automorphisms of the form and are not Hermitian pairs; they include spatial reflection and time reversal, which are outer with respect to $SU(2)$. $SU(2)$ covers only the identity component, which is why a spinor or a rotor is not by itself sensitive to orientation-reversing transformations.

## The Rotor Realization of the Automorphisms

The identity component has an explicit algebraic form. A **Lorentz rotor** is a unit-norm biquaternion,

$$
\tilde U_{\mathrm{lor}}\in\mathbb{B},
\qquad
\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural} = e_t ,
$$

and it acts by the **Hermitian pair**,

$$
\pi(\tilde U_{\mathrm{lor}}):\ \tilde{Q}\ \longmapsto\ \tilde U_{\mathrm{lor}}\,\tilde{Q}\,\tilde U_{\mathrm{lor}}{}^{*} .
$$

The two-sided operator is built from the Hermitian adjoint, and the rotor has unit biquaternion norm. It preserves the biquaternion norm and the anti-Hermitian slice; it is an automorphism of the norm, not of the product.

Three properties, each a one-line verification, are the content of the identification.

**It preserves the slice.** If $\tilde{Q}^{*} = -\tilde{Q}$ then

$$
\left(\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}\right)^{*}
= \tilde U_{\mathrm{lor}}\tilde{Q}^{*}\tilde U_{\mathrm{lor}}{}^{*}
= -\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*},
$$

so the image is again anti-Hermitian.

**It preserves the form.** By multiplicativity,

$$
\langle\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}\rangle_{\natural}
= \langle\tilde U_{\mathrm{lor}}\rangle_{\natural}\,\langle\tilde{Q}\rangle_{\natural}\,\langle\tilde U_{\mathrm{lor}}{}^{*}\rangle_{\natural}
= 1\cdot \langle\tilde{Q}\rangle_{\natural}\cdot\overline{\langle\tilde U_{\mathrm{lor}}\rangle_{\natural}}
= \langle\tilde{Q}\rangle_{\natural},
$$

using $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural} = 1$ and $\langle\tilde U_{\mathrm{lor}}{}^{*}\rangle_{\natural} = \overline{\langle\tilde U_{\mathrm{lor}}\rangle_{\natural}} = 1$.

**It defines a homomorphism.** Since $\pi(\tilde U_{\mathrm{lor},1})\pi(\tilde U_{\mathrm{lor},2}) = \pi(\tilde U_{\mathrm{lor},1}\tilde U_{\mathrm{lor},2})$ and $(\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*})^{*}$ reuses the same $\tilde U_{\mathrm{lor}}$ on both sides, the assignment is a continuous group homomorphism

$$
\pi:\ SL(2,\mathbb{C}) = \{\tilde U_{\mathrm{lor}} : \langle\tilde U_{\mathrm{lor}}\rangle_{\natural} = 1\} \longrightarrow SO_{+}(1,3).
$$

Its kernel is the set of rotors acting trivially on every $\tilde{Q}\in\mathbb{B}_{\Phi}$. Since $-e_t$ is central,

$$
(-e_t)\,\tilde{Q}\,(-e_t)^{*} = \tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}\big|_{\tilde U_{\mathrm{lor}} = -e_t}
= (-e_t)\tilde{Q}(-e_t) = \tilde{Q},
$$

so $\pm e_t$ act identically, and no other element does; hence

$$
\ker\pi = \{\pm e_t\}\cong\mathbb{Z}/2\mathbb{Z},
\qquad
SO_{+}(1,3)\cong SL(2,\mathbb{C})/\{\pm e_t\}.
$$

The map $\pi$ is **surjective** onto $SO_{+}(1,3)$; that every proper orthochronous Lorentz transformation of $\mathbb{B}_{\Phi}$ arises as a Hermitian pair is the standard theorem that $SL(2,\mathbb{C})$ is the double cover of the restricted Lorentz group, and it is cited here as standard rather than re-derived. The identification of the previous section is therefore complete at the level of the identity component:

$$
\boxed{\; SO_{+}(1,3)\;\cong\;SL(2,\mathbb{C})/\{\pm e_t\}
\;=\;\{\pi(\tilde U_{\mathrm{lor}}): \langle\tilde U_{\mathrm{lor}}\rangle_{\natural}=1\}/\ker\pi\;}.
$$

A word on the relation between the complex and the real descriptions is in order, because the two groups have the same complexification. The complex group $SO(4,\mathbb{C})$ has complex dimension six; the real Lorentz group $SO(1,3)$ also has real dimension six, and is a real form of it. $SU(2)$ $SL(2,\mathbb{C})$ is a six-real-dimensional group that doubly covers the identity component. The real structure is what reduces the first to the second; the map $\pi$ is what realizes the second by the Hermitian pair with unit-norm elements.

## The Algebra Automorphisms: the Diagonal, and an Induced Causality

The automorphisms used so far preserve the **form**. The algebra has a smaller automorphism group, the maps that also preserve the **product**, and the difference between the two is the subject of open question 1 below. That difference has a sharp algebraic description, and a neighbouring research programme — Kassandrov's biquaternionic *algebrodynamics*, in Further Reading — builds on it a derivation of Minkowski geometry and of its causal structure rather than treating it as a curiosity. The group-theoretic content of this section is standard; the construction and its consequences are the source's, and the checks are this article's.

**The algebra automorphisms are the adjoint-inverse subfamily of the form automorphisms.** By Skolem–Noether (companion article *Biquaternion Automorphisms and Derivations*) every $\mathbb{C}$-algebra automorphism of $\mathbb{B}\cong M_2(\mathbb{C})$ is inner, and in the dagger parametrisation of the norm automorphisms it is $L_{A}R_{B}$ with $AB^{*}=I$; the group is

$$
\boxed{\ \mathrm{Aut}_{\mathbb{C}}(\mathbb{B}) \;\cong\; PGL(2,\mathbb{C}) \;\cong\; PSL(2,\mathbb{C}) \;\cong\; SO(3,\mathbb{C})\ } ,
$$

of complex dimension three. In the parametrization $L_{A}R_{B}\tilde{Q}=A\tilde{Q}B^{*}$ of the norm automorphisms above — where preservation of $\langle\cdot\rangle_{\natural}$ required only $\det A\,\overline{\det B}=1$ — this is the subfamily $AB^{*}=I$, and the determinant condition then holds automatically because $\det(AB^{*})=\det A\,\overline{\det B}=1$. The source calls it the **diagonal**, a name taken from the description in which the two chiral factors are equal; with the dagger the equality becomes the adjoint-inverse condition $AB^{*}=I$. Since the full complex group is $SO(4,\mathbb{C})\cong(SL(2,\mathbb{C})\times SL(2,\mathbb{C}))/\{\pm(e_t,e_t)\}$,

$$
SO(3,\mathbb{C}) \;\cong\; \frac{SL(2,\mathbb{C})}{\{\pm e_t\}} \;\subset\; SO(4,\mathbb{C}),
\qquad
\text{the adjoint-inverse subfamily}.
$$

Two consequences are worth separating. The algebra automorphisms are exactly the norm automorphisms whose **two chiral factors are adjoint-inverse** — the ones that preserve the multiplication and not merely the quadratic form. And it is this subfamily, not an arbitrary pair, that is real-isomorphic to the Lorentz group: $SO(3,\mathbb{C})$ and $SO_{+}(1,3)$ are both $PSL(2,\mathbb{C})$, connected of real dimension six, hence the same real group. The group recovered from the **algebra** is thus the restricted Lorentz group, whereas the group recovered from the **form** alone is the larger $SO(4,\mathbb{C})$; the source reads this as evidence that the algebra, not the form, is the primitive object.

**What it acts on, and what it preserves.** The inner automorphism fixes $2\,\mathrm{Sc}\,\tilde{Q}$ and therefore the scalar coordinate $z_0$, and it acts on the scalar-free part $\tilde Q_{\mathrm{v}}=\tilde{Q}-\mathrm{Sc}(\tilde{Q})e_t$ by the same subfamily, $\tilde Q_{\mathrm{v}}\mapsto A\tilde Q_{\mathrm{v}} B^{*}$ with $AB^{*}=I$, preserving $\langle\tilde Q_{\mathrm{v}}\rangle_{\natural}$. The scalar-free part is three-dimensional over $\mathbb{C}$, and on it the action is the **complex-orthogonal** one: with $x=(z_1,z_2,z_3)$,

$$
x \longmapsto Rx , \qquad R^TR = I_3 , \qquad \det R = 1 ,
$$

preserving the complex quadratic form $\sigma = z_1^2+z_2^2+z_3^2 = -\langle\tilde Q_{\mathrm{v}}\rangle_{\natural}$. This $\sigma$ is the source's "3D complex metric". Stronger invariants come from the trace: $\langle\tilde{Q}\rangle_{\natural}$ is preserved by the inner action, so $z_0$ and $\sigma = z_0^2-\langle\tilde{Q}\rangle_{\natural}$ are invariants of the algebra automorphisms, which is why the whole construction is built from $z_0$ and $\sigma$.

The source's matrix realization differs from the $\mathsf{M}_2$ of the conventions above. It is the assignment

$$
\tilde{Q}\ \longmapsto\\
\begin{pmatrix}
z_0+z_3 & z_1-iz_2\\
z_1+iz_2 & z_0-z_3
\end{pmatrix},
\qquad
\det = z_0^2-z_1^2-z_2^2-z_3^2 ,
$$

whose determinant is the source's form rather than $N=\sum_{\imath} Q_{\imath}^2$. The two forms are $\mathbb{C}$-equivalent — over $\mathbb{C}$ the substitution $z_a\mapsto iz_a$ carries one to the other, and all nondegenerate complex forms of a given dimension are equivalent — so the group, the invariant $\sigma$ and the action are the same objects as those above. Only $(\mathbb{C}^3,\sigma)$ enters what follows.

**Bilinear real coordinates.** Write $z_a=p_a+iq_a$ with $\vec p,\vec q$ real 3-vectors, and set

$$
T = |\vec p|^2+|\vec q|^2 , \qquad \vec X = 2\,\vec p\times\vec q .
$$

Then $\operatorname{Re}\sigma = |\vec p|^2-|\vec q|^2$ and $\operatorname{Im}\sigma = 2\,\vec p\cdot\vec q$, so

$$
S^2 := \sigma\sigma^{*} = \bigl(|\vec p|^2-|\vec q|^2\bigr)^2 + \bigl(2\,\vec p\cdot\vec q\bigr)^2
= \bigl(|\vec p|^2+|\vec q|^2\bigr)^2 - \bigl|2\,\vec p\times\vec q\bigr|^2 = T^2-|\vec X|^2 ,
$$

the middle equality being the **Lagrange identity** $(\vec p\cdot\vec q)^2+|\vec p\times\vec q|^2=|\vec p|^2|\vec q|^2$. This is the source's central formula, and it identifies $S^2=\sigma\sigma^*$ — an invariant of the algebra automorphisms, computed from the complex 3-vector — with a Minkowski interval in the coordinates $(T,\vec X)$, which are **bilinear** in the complex coordinates of the primary space. The reality and the Lorentzian signs of the interval are not assumed anywhere: they are consequences of the bilinearity and of the identity.

**The rotation and boost pieces.** Under a **real** rotation of $x$ — the real subgroup of $SO(3,\mathbb{C})$ — the coordinates transform as

$$
T \longmapsto T , \qquad \vec X \longmapsto R\,\vec X ,
$$

a scalar and a 3-vector, which is the source's remark that $T$ is invariant under real 3-rotations. Under an **imaginary** rotation by $i\theta_{\mathrm{rap}}$ in the plane of a pair of components — the complementary, non-compact part of $SO(3,\mathbb{C})$ — with $z_3=0$ so that $\vec X$ lies along the third axis, one gets

$$
T \longmapsto \cosh 2\theta_{\mathrm{rap}}\,T + \sinh 2\theta_{\mathrm{rap}}\,X_3 , \qquad
X_3 \longmapsto \sinh 2\theta_{\mathrm{rap}}\,T + \cosh 2\theta_{\mathrm{rap}}\,X_3 ,
$$

a **Lorentz boost of rapidity $\theta_{\mathrm{rap}}$**. The doubling is the source's point: the Lorentz boost angle is twice the rotation angle that generates it, so the Lorentz action on the bilinear coordinates is not the same as the complex rotation that produces it. The two families together — real rotations and imaginary rotations — are the six real parameters of $SO(3,\mathbb{C})$, and the isomorphism of the previous paragraph is the statement about the **groups**, not about an action on $(T,\vec X)$: the boost above holds only while $\vec p$ and $\vec q$ stay in the rotation plane, and for generic $\vec p,\vec q$ the induced map is not linear at all, so the action on the bilinear coordinates remains the Hermitian pair of $X=ZZ^{\dagger}$, not the automorphism itself.

**Causality as a theorem.** Two inequalities, both elementary, make the construction more than a rewriting. By AM–GM, $2|\vec p|\,|\vec q|\le|\vec p|^2+|\vec q|^2=T$; and $|\vec X|=2|\vec p\times\vec q|\le2|\vec p|\,|\vec q|$. Hence

$$
|\vec X| \;\le\; T , \qquad\text{that is,}\qquad S^2 = T^2-|\vec X|^2 \;\ge\; 0 .
$$

The induced interval is **timelike or null, never spacelike**. The source draws the consequence: the real $(1+3)$ pseudo-Euclidean geometry *and its causal structure* — which special relativity has to postulate — are here consequences of the primary complex space. In this article's terms, the structural hypothesis that the Lorentzian metric is a consequence of the complex structure is not an interpretation laid on the algebra; on this route it is an identity, the Lagrange identity plus AM–GM. Equality $S=0$ holds exactly when the two inequalities are both saturated, that is when $|\vec p|=|\vec q|$ and $\vec p\cdot\vec q=0$: the complex N-null cone $\sigma=0$ maps to the real light cone, which is the source's infinitesimal statement of the same fact.

**The geometric phase.** The argument of the invariant $\sigma$ is itself invariant, being the argument of something the group fixes:

$$
\alpha = \arg\sigma , \qquad \tan\alpha = \frac{2\,\vec p\cdot\vec q}{|\vec p|^2-|\vec q|^2} ,
$$

the second form being the source's. So beside the Minkowski interval the construction yields a **second Lorentz invariant**, a phase. It is not a holonomy — there is no connection and no loop — but the coordinate that labels the fibre of the bilinear map: given $(T,\vec X)$ the pair $(\vec p,\vec q)$ is determined up to a common rotation in the plane orthogonal to $\vec X$, and $\alpha$ is the remaining datum. The source calls it the *geometric phase* and proposes it as the origin of the quantum properties of particles, which its programme identifies with field singularities. That proposal is speculative and is recorded here as the source's, not as a result; what is a result is that $\alpha$ is Lorentz-invariant and computable from the complex 3-vector.

The source relates $\alpha$ to the motion by

$$
\cos^2\theta = \frac{1-v^2}{1+v^2\cot^2\alpha} ,
$$

where $\theta$ is the angle between $\vec p$ and $\vec q$ and $v=|\delta\vec X|/\delta T$ is the speed; at $v=0$ it forces $\cos^2\theta=1$, the pair parallel or antiparallel, which the source reads as a possible origin of spin.

The relation is an identity, not a numerical coincidence. Put $u=\lvert\vec p\rvert$ and $w=\lvert\vec q\rvert$, with $\theta$ the angle between them. The phase invariant gives $\tan\alpha=2uw\cos\theta/(u^2-w^2)$, and the interval element gives $v^2=4u^2w^2\sin^{2}\theta/(u^2+w^2)^2$ since $\lvert\vec X\rvert=2uw\sin\theta$ and $T=u^2+w^2$. Then

$$
1+v^2\cot^2\alpha = \frac{(u^2-w^2)^2+4u^2w^2\cos^{2}\theta}{(u^2+w^2)^2\cos^{2}\theta},
\qquad
1-v^2 = \frac{(u^2-w^2)^2+4u^2w^2\cos^{2}\theta}{(u^2+w^2)^2},
$$

so the ratio is $\cos^{2}\theta$. The derivation uses only the definitions of $T$, $\vec X$ and $\alpha$, so it covers both readings of the relation: the positions, with $v=\lvert\vec X\rvert/T$, and the increments, with $v=\lvert\delta\vec X\rvert/\delta T$ and the pair $\vec p,\vec q$ replaced by its increments. The invariance of $\alpha$ and the relation were also checked on random data (below).

**Two slips of the source, recorded rather than repaired.** First, the power of $|z_0|$. The local complex N-null cone of the source's dynamics is $\sigma=z_0^2$ — its equation for the relative coordinate, equivalent to the vanishing of the determinant — so taking moduli gives $|\sigma|=|z_0|^2$, hence $S=|\sigma|=|z_0|^2$ and

$$
T^2-|\vec X|^2 = S^2 = |z_0|^4 .
$$

The source prints $T^2-|\vec X|^2=S^2\equiv|z_0|^2$; the two differ by $|z_0|^2$, and the consistent interpretation is the first, since $\sigma=z_0^2$ is the nullness condition and is displayed correctly. Relatedly, $\alpha=\arg\sigma=2\arg z_0$, so the phase of the complex proper time is $\alpha/2$; the source's "the phase invariant corresponds to the phase of the complex proper time" is loose by that factor of two. Second, the letter $T$. The source defines $T=|\vec p|^2+|\vec q|^2$ as a **coordinate** and writes the interval element of a displacement as $\delta T=|\delta\vec p|^2+|\delta\vec q|^2$. The second is not the differential of the first: $dT=2(\vec p\cdot d\vec p+\vec q\cdot d\vec q)$ is linear in the increments and integrates to zero around a closed loop, whereas $|\delta\vec p|^2+|\delta\vec q|^2$ is quadratic in them and positive. The source's claims that the induced time is irreversible and "non-holonomic" are therefore statements about the quadratic form — a metric, that is a Finsler-type arc element, not a differential — and a reader must not read the interval element as $dT$. Both points are checked below.

**What the route does not give, and the boundary.** The construction realizes the **closed forward light cone only**. There is no spacelike region, since $|\vec X|\le T$ identically, and no past cone, since $T\ge0$ identically; a spacelike separation or a past-directed causal relation cannot be represented at all. The map $(\vec p,\vec q)\mapsto(T,\vec X)$ is onto that cone but is not a diffeomorphism — six real dimensions onto four — with fibre the phase and the common rotation, so the primary complex space is not Minkowski space in disguise. And the programme's own vocabulary for what the extra dimensions do — the "observable" space-time, the ensemble of correlated particle-singularities it calls *duplicons*, and the complex N-null cone whose defining equation has several roots — is the source's; the ensemble itself belongs to *The Algebrodynamical Programme*, which owns the programme. The vocabulary is not adopted here.

## The Infinitesimal Automorphisms: the Lie Algebra

Differentiating the unit-norm condition gives the Lie algebra of infinitesimal biquaternion-norm automorphisms. Let

$$
\tilde U_{\mathrm{lor}} = e_t + \varepsilon\,\tilde{Q},
\qquad \varepsilon\in\mathbb{R},\quad \varepsilon\ll1 .
$$

The condition $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural} = 1$ becomes

$$
\langle e_t+\varepsilon\tilde{Q}\rangle_{\natural} = (e_t+\varepsilon\tilde{Q})(e_t+\varepsilon\tilde{Q}^{\natural})
= e_t + \varepsilon\left(\tilde{Q}+\tilde{Q}^{\natural}\right) + O(\varepsilon^2)
= e_t + 2\varepsilon\,\mathrm{Sc}(\tilde{Q}) + O(\varepsilon^2),
$$

so the tangent space at the identity is

$$
\mathfrak{sl}(2,\mathbb{C}) = \{\tilde{Q}\in\mathbb{B} : \mathrm{Sc}(\tilde{Q}) = 0\},
$$

the six-**real**-dimensional space spanned by the three real units and the three imaginary units,

$$
\mathrm{SL}(2,\mathbb{C}) = \mathrm{span}_\mathbb{R}\{\,\vec e_x,\vec e_y,\vec e_z,\ i\vec e_x,i\vec e_y,i\vec e_z\,\}.
$$

This is the Lie algebra of the automorphism group, and it splits into **rotation** generators $\mathcal{J}_{\imath} = \vec e_{\imath}$ (real quaternion directions) and **boost** generators $\mathcal{K}_{\imath} = i\vec e_{\imath}$ (imaginary vector directions). Their brackets are computed directly from the quaternion multiplication rule; the commutator is $[A,B] = AB-BA$, and

$$
[\mathcal{J}_{\imath},\mathcal{J}_{\jmath}] = 2\varepsilon_{\imath\jmath k}\mathcal{J}_{\imath},
\qquad
[\mathcal{J}_{\imath},\mathcal{K}_{\jmath}] = 2\varepsilon_{\imath\jmath k}\mathcal{K}_{\imath},
\qquad
[\mathcal{K}_{\imath},\mathcal{K}_{\jmath}] = -2\varepsilon_{\imath\jmath k}\mathcal{J}_{\imath} .
$$

The first two say that the rotations close and that the boosts transform as a vector under them; the third, with its minus sign, is the algebraic statement that two boosts do not close into a boost but into a rotation. This is the infinitesimal form of the Thomas–Wigner rotation, and the sign is the one that makes the boost directions a vector and the rotation directions an axial vector.

**The complexification and the two factors.** Complexifying the real Lie algebra and forming

$$
\mathcal{N}_{\pm,\imath} = \tfrac14\left(\mathcal{J}_{\imath} \pm \mathrm{i}\,\mathcal{K}_{\imath}\right),
$$

where $\mathrm{i}$ is the complexification unit — distinct from the algebra's own central $i$ — gives two commuting copies of the rotation algebra,

$$
[\mathcal{N}_{+,\imath},\mathcal{N}_{+,\jmath}] = \varepsilon_{\imath\jmath k}\mathcal{N}_{+,\imath},
\qquad
[\mathcal{N}_{-,\imath},\mathcal{N}_{-,\jmath}] = \varepsilon_{\imath\jmath k}\mathcal{N}_{-,\imath},
\qquad
[\mathcal{N}_{+,\imath},\mathcal{N}_{-,\jmath}] = 0 .
$$

The factor $\tfrac14$ is forced by the normalization $[\mathcal{J}_{\imath},\mathcal{J}_{\jmath}] = 2\varepsilon_{\imath\jmath k}\mathcal{J}_{\imath}$. With $\mathcal{K}_{\imath} = i\vec e_{\imath}$ and $\mathrm{i}$ a second central imaginary unit, the combination can be written $\mathcal{N}_{\pm,\imath} = \tfrac14\left(1 \pm \mathrm{i} i\right)\vec e_{\imath}$, and its central factor is idempotent up to a factor two,

$$
\left(1 \pm \mathrm{i} i\right)^2 = 2\left(1 \pm \mathrm{i} i\right),
\qquad\text{because}\qquad
(\mathrm{i} i)^2 = \mathrm{i}^2 i^2 = +e_t .
$$

This is what makes each combination close on itself with the same structure constants, and what makes the two commute: $\left(1 + \mathrm{i} i\right)\left(1 - \mathrm{i} i\right) = 1 - (\mathrm{i} i)^2 = 0$. For $[\mathcal{N}_{+,\imath},\mathcal{N}_{+,\jmath}]$ the central factor contributes $(1+\mathrm{i} i)^2 = 2(1+\mathrm{i} i)$ and the quaternion commutator contributes $[\vec e_{\imath},\vec e_{\jmath}] = 2\varepsilon_{\imath\jmath k}\vec e_{\imath}$, so the product is $4\varepsilon_{\imath\jmath k}\left(1+\mathrm{i} i\right)\vec e_{\imath}/16 = \varepsilon_{\imath\jmath k}\mathcal{N}_{+,\imath}$, as displayed. The combinations are the ones that diagonalize the adjoint action of the complexified boost generator. This is the Lie-algebra shadow of the group isomorphism $SO(4,\mathbb{C})\cong(SL(2,\mathbb{C})\times SL(2,\mathbb{C}))/\mathbb{Z}_2$ of the complex section: the two factors are the two commuting copies of the complexified rotation algebra. The care needed here is that $\mathrm{i}$ is the complexification unit and not the algebra's scalar imaginary; the latter already appears in $\mathcal{K}_{\imath} = i\vec e_{\imath}$, and conflating the two would be a notational error. The distinction is the same one that separates the real form $\mathrm{SO}(1,3)$ from its complexification.

## What the Algebra Supplies and What Is Standard

**Supplied by the algebra.** The fact that the biquaternion norm is multiplicative, and therefore that it is the algebra's own quadratic structure; the determinant realization $N = \det$, which turns the automorphism problem into a problem about $M_2(\mathbb{C})$; the restriction of the complex form to the real slices, with the inertia table; the identification of the automorphisms preserving the material slice with $O(1,3)$, and of the identity component with the Hermitian pairs; and the infinitesimal algebra with its rotation-boost split and its minus sign on the boost-boost bracket.

**Standard mathematics transcribed.** The classification of nondegenerate complex quadratic forms, the isomorphism $SO(4,\mathbb{C})\cong(SL(2,\mathbb{C})\times SL(2,\mathbb{C}))/\mathbb{Z}_2$, the double cover $SL(2,\mathbb{C})\to SO_{+}(1,3)$, and the real forms of $\mathrm{SO}(4,\mathbb{C})$ are standard Lie theory. The surjectivity of the rotor map is the standard covering theorem and is cited, not re-derived; what is derived here is the algebraic form of the action and its kernel.

**Interpretation.** The interpretation of the material slice as physical spacetime, and of its biquaternion-norm automorphisms as the Lorentz group, is the framework's structural hypothesis. The group-theoretic content is exact; the physical assignment is the hypothesis, and it is the same hypothesis that the foundational articles *Four-Vectors and the Interval* and *Introduction to the Biquaternion Universe* state.

**Attributed to a neighbouring programme.** The diagonal interpretation of the algebra automorphisms, the bilinear real coordinates $T=|\vec p|^2+|\vec q|^2$, $\vec X=2\,\vec p\times\vec q$, the induced interval $T^2-|\vec X|^2=S^2=\sigma\sigma^*$ with its guaranteed sign, the boost of rapidity $\theta_{\mathrm{rap}}$, and the invariant phase $\alpha=\arg\sigma$ are the construction of Kassandrov's algebrodynamics and not of this article. What is this article's is the placement of that construction as the middle case between the norm and the slice, the identification of its group with the adjoint-inverse subfamily $SO(3,\mathbb{C})\subset SO(4,\mathbb{C})$. The source's reading of the phase as the origin of quantum properties, and its vocabulary of *duplicons* and "observable" space-time, are not adopted. The programme as a whole — its nonlinear primary equation, its incidence field, its multivalued principal field, its induced geometry with phase and its particle picture — is recorded, once, in *The Algebrodynamical Programme: Nonlinear Cauchy–Riemann and Self-Quantized Charge*, which owns it; this article's contribution is the group-theoretic identification of the automorphism group with the adjoint-inverse subfamily of the norm-automorphism group, together with the checks, numerical and algebraic.

## Open Questions

1. **Automorphisms of the full algebra.** The maps considered here preserve the biquaternion norm and, at the real level, the material slice. The $\mathbb{C}$-algebra automorphisms of $\mathbb{B}\cong M_2(\mathbb{C})$ are the inner automorphisms, the subfamily $AB^{*}=I$ of the form automorphisms. The group-theoretic half of the question has a sharp answer, given in the section above: the subgroup is the **adjoint-inverse subfamily** $SO(3,\mathbb{C})\cong PGL(2,\mathbb{C})$ inside $SO(4,\mathbb{C})$, and as a real group it is the restricted Lorentz group itself — which is why a construction can take the algebra automorphisms, rather than the slice automorphisms, as the physical Lorentz group. What remains open is whether the framework adopts that interpretation, in which Minkowski space is a bilinear image of $\mathbb{C}^3$ and the causal structure follows from the Lagrange identity, or keeps the slice interpretation of the summary. The corpus records the construction and its checks, and leaves the choice to the foundational articles.

2. **The discrete components.** $O(1,3)$ has four components; $SU(2)$ covers only $SO_{+}(1,3)$. Parity and time reversal are form automorphisms outside $SU(2)$. Whether the framework can represent them by an operation on biquaternion fields — rather than on four-vectors — without leaving the algebra is not settled here.

3. **Real forms and the two sectors.** Both $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ restrict the form to a Lorentzian inertia — $(3,1)$ on the material slice and $(1,3)$ on the informational one — and $\mathbb{B}_{H}$ to $(4,0)$. The Euclidean real form is thus available. Is the Euclidean form, and the compact group it defines, the home of the informational sector's own symmetries? The question connects this article to *Introduction to the Biquaternion Universe*.

4. **The biquaternion norm and curved spacetime.** The automorphism characterization is flat and pointwise: a statement about the tangent copy at a point. Whether it globalizes to a bundle of algebra automorphisms over a curved base, and what plays the role of the form there, is the same open question the foundational articles record for the whole framework.

5. **Uniqueness of the physical group.** The form determines $O(4,\mathbb{C})$ uniquely; the real structure then determines its real forms. Could a different real structure on $\mathbb{B}$ select a different physical group, and does the algebra rule out such a choice?

The conventions of the construction are those of the following companion articles:

- Companion article *Introduction to the Biquaternion Universe*, for the notation, the biquaternion norm and the sector structure.
- Companion article *Algebra and Element Conventions*, for the algebra and basis, the conjugations, the real subspaces and the metric (its three levels are ruled on in *Comparison of the Four Products, Their Forms and Their Halves*).
- Companion article *The Lorentz Group in Biquaternionic Form: Structure and Representations*, for the Lie algebra, the real forms and the representation theory.
- Companion article *The Spinor Module in Biquaternionic Form and Its Lorentz Action*, for the defining module and the action of the group on it.
- Companion article *The Light Cone as the Biquaternion Zero-Divisor Cone*, for the cone preserved by the automorphisms.
- Companion article *The Two-Sheeted Cover and the Topology of the Group*, for the covering group and the global structure.

## Summary

The biquaternion norm $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$ is a nondegenerate multiplicative quadratic form on $\mathbb{B}\cong\mathbb{C}^4$, with polarization matrix the identity and with

$$
\langle\tilde{Q}\tilde Q_1\rangle_{\natural} = \langle\tilde{Q}\rangle_{\natural}\langle\tilde Q_1\rangle_{\natural},
\qquad
\langle\tilde{Q}^{*}\rangle_{\natural} = \overline{\langle\tilde{Q}\rangle_{\natural}}.
$$

Its automorphism group at the complex level is $O(4,\mathbb{C})$, whose connected component is

$$
SO(4,\mathbb{C}) \cong \frac{SL(2,\mathbb{C})\times SL(2,\mathbb{C})}{\{\pm(e_t,e_t)\}},
$$

realized by $\tilde{Q}\mapsto A\tilde{Q}B^{*}$ with $A,B\in SL(2,\mathbb{C})$. The algebra's real structure selects the anti-Hermitian slice $\mathbb{B}_{\Phi}$, on which the form restricts to

$$
\langle i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z\rangle_{\natural} = -{r'_{t}}^2+r_x^2+r_y^2+r_z^2 ,
$$

so the automorphisms preserving the slice form $O(1,3)$, with identity component the restricted Lorentz group. That component is exactly the group of Hermitian pairs,

$$
SO_{+}(1,3)\cong SL(2,\mathbb{C})/\{\pm e_t\},
\qquad
\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*},
\qquad
\langle\tilde U_{\mathrm{lor}}\rangle_{\natural}=1,
$$

the map being two-to-one with kernel $\{\pm e_t\}$. Infinitesimally, the algebra is $\mathfrak{sl}(2,\mathbb{C}) = \{X : \mathrm{Sc}(X)=0\}$, spanned by the rotation generators $\mathcal{J}_{\imath} = \vec e_{\imath}$ and the boost generators $\mathcal{K}_{\imath} = i\vec e_{\imath}$, with

$$
[\mathcal{J}_{\imath},\mathcal{J}_{\jmath}] = 2\varepsilon_{\imath\jmath k}\mathcal{J}_{\imath},
\qquad
[\mathcal{J}_{\imath},\mathcal{K}_{\jmath}] = 2\varepsilon_{\imath\jmath k}\mathcal{K}_{\imath},
\qquad
[\mathcal{K}_{\imath},\mathcal{K}_{\jmath}] = -2\varepsilon_{\imath\jmath k}\mathcal{J}_{\imath},
$$

whose complexification splits into two commuting rotation algebras. The Lorentz group, in this interpretation, is what the biquaternion norm's automorphisms become when they are required to respect the algebra's real structure.

A second interpretation is available, and the two must not be conflated. The automorphisms that preserve the **product** and not only the form are the inner, or diagonal, ones,

$$
\mathrm{Aut}_{\mathbb{C}}(\mathbb{B}) \cong PGL(2,\mathbb{C}) \cong PSL(2,\mathbb{C}) \cong SO(3,\mathbb{C}),
\qquad
SO(3,\mathbb{C}) \subset SO(4,\mathbb{C}) \ \text{the diagonal},
$$

and as a real group this is again the restricted Lorentz group. Acting on the complex 3-vector $z_a=p_a+iq_a$ it induces, through the bilinear real coordinates

$$
T=|\vec p|^2+|\vec q|^2 , \qquad \vec X=2\,\vec p\times\vec q ,
\qquad
\sigma\sigma^* = \bigl(|\vec p|^2-|\vec q|^2\bigr)^2+\bigl(2\,\vec p\cdot\vec q\bigr)^2 = T^2-|\vec X|^2 ,
$$

where $\sigma=z_1^2+z_2^2+z_3^2$. On that route the Minkowski form is induced from the complex structure rather than read off a real slice, real rotations give the spatial rotations and imaginary rotations give boosts of twice the angle, and $T^2-|\vec X|^2\ge0$ is the Lagrange identity together with AM–GM, so the causal structure is a theorem rather than a postulate. The price is that only the closed forward cone is realized, that the primary space is complex 3-space with a Lorentz-invariant phase $\alpha=\arg\sigma$ rather than a real slice, and that the two routes therefore answer different questions and are recorded separately.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$; $i$ | Quaternion basis ($\vec e_{\imath}^2=-e_t$); central scalar imaginary |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$ | Biquaternion norm; level-1 identity on $\mathbb{C}$ |
| $\langle\tilde{Q},\tilde Q_1\rangle = \sum_{\imath} Q_{\imath} R_{\imath}$ | Polar (symmetric bilinear) form, matrix $G=I_4$ |
| $O(4,\mathbb{C}),\ SO(4,\mathbb{C})$ | Complex automorphism group of $\langle\cdot\rangle_{\natural}$; its identity component |
| $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$, $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, $N=\det\mathsf{M}_2$ | Matrix realization; biquaternion norm is the determinant |
| $L_{A}R_{B}:\tilde{Q}\mapsto A\tilde{Q}B^{*}$, $\det A\,\overline{\det B}=1$ | General norm-preserving complex map |
| $SO(4,\mathbb{C})\cong(SL(2,\mathbb{C})\times SL(2,\mathbb{C}))/\{\pm(e_t,e_t)\}$ | Complex group |
| $SO(3,\mathbb{C})\cong PGL(2,\mathbb{C})$ | Algebra automorphism group; the subfamily $AB^{*}=I$ of $SO(4,\mathbb{C})$; as a real group $SO_{+}(1,3)$ |
| $\sigma=z_1^2+z_2^2+z_3^2$ | Complex 3-metric on the vector part; invariant of the algebra automorphisms |
| $T=\lvert\vec p\rvert^2+\lvert\vec q\rvert^2$, $\vec X=2\,\vec p\times\vec q$, $z_a=p_a+iq_a$ | Bilinear real coordinates of the diagonal route |
| $\sigma\sigma^*=T^2-\lvert\vec X\rvert^2$ | Induced Minkowski interval; $\ge0$ by the Lagrange identity and AM–GM |
| $\alpha=\arg\sigma$ | Lorentz-invariant geometric phase of the diagonal route |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) slices |
| $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$, $\mathbb{B}_{C}$ | Real-quaternion, imaginary-quaternion, complex scalar subalgebras |
| $\langle\tilde Q\rangle_\natural$, $Q_t=i q'_t$ | Level-2 Minkowski interval, the restriction of $\langle\cdot\rangle_{\natural}$ to $\mathbb{B}_{\Phi}$, inertia $(3,1)$ |
| $O(1,3)$, $SO_{+}(1,3)$ | Lorentz group; restricted (proper orthochronous) Lorentz group |
| $\tilde U_{\mathrm{lor}}$, $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural}=1$ | Unit-norm biquaternion (Lorentz rotor) |
| $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ | Hermitian pair; the automorphism of the slice |
| $\pi:SL(2,\mathbb{C})\to SO_{+}(1,3)$, $\ker\pi=\{\pm e_t\}$ | Two-to-one covering homomorphism |
| $\mathfrak{sl}(2,\mathbb{C}) = \{X:\mathrm{Sc}(X)=0\}$ | Lie algebra; $\mathcal{J}_{\imath}=\vec e_{\imath}$ (rotations), $\mathcal{K}_{\imath}=i\vec e_{\imath}$ (boosts) |
| $[\mathcal{K}_{\imath},\mathcal{K}_{\jmath}]=-2\varepsilon_{\imath\jmath k}\mathcal{J}_{\imath}$ | Boosts do not close; infinitesimal Wigner rotation |
| $c = 1/\sqrt{\epsilon\mu}=1/n$ | Speed of light in the medium; one in vacuum |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- Hermann Weyl, *The Classical Groups: Their Invariants and Representations* (Princeton, 1946), for the orthogonal groups and the isomorphisms of low-dimensional classical groups.
- Sigurdur Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces* (Academic Press, 1978), for real forms of complex Lie algebras and the classification of the Lorentz group's real forms.
- Brian C. Hall, *Lie Groups, Lie Algebras, and Representations* (Springer, 2015), for the covering groups, the exponential map and the isomorphism $SO(4,\mathbb{C})\cong(SL_2\times SL_2)/\mathbb{Z}_2$.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the identification of $SL(2,\mathbb{C})$ with the spin group and the double cover of the Lorentz group.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the two-component realization of the restricted Lorentz group and its Lie algebra.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the rotor representation of the Lorentz group and the boost–rotation decomposition.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the even-subalgebra and bivector formulation of the Lorentz group.
- Steven Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the Lorentz group, its complexification and its finite-dimensional representations.
- V. V. Kassandrov, "Algebrodynamics in Complex Space-Time and the Complex-Quaternionic Origin of Minkowski Geometry", arXiv:gr-qc/0602088 (2006), for the identification of the algebra automorphism group $SO(3,\mathbb{C})=PGL(2,\mathbb{C})$ as the proper Lorentz group acting on the bilinear real coordinates $T=|\vec p|^2+|\vec q|^2$, $\vec X=2\,\vec p\times\vec q$; for the identity $T^2-|\vec X|^2=\sigma\sigma^*\ge0$ that makes the causal structure a theorem; for the boost of rapidity $\theta_{\mathrm{rap}}$ generated by an imaginary rotation; and for the Lorentz-invariant phase $\alpha=\arg\sigma$ and its relation to the speed. The same paper is cited, under its other title "On a quaternionic induced geometry with phase", in *The Algebrodynamical Programme: Nonlinear Cauchy–Riemann and Self-Quantized Charge*, which owns the programme and its particle picture. Two slips of the source are recorded in the section above: the power of $|z_0|$ in its (22), and the use of the letter $T$ for both the coordinate and the interval element of a displacement.
