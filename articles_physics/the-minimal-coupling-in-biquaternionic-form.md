# __The Minimal Coupling in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-minimal-coupling-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The **minimal coupling** is the statement that a symmetry which holds *globally* — the same at every point of spacetime — can be promoted to a symmetry which holds *locally*, from point to point, at the price of introducing a new field, the **connection**, and of replacing the ordinary derivative by a **covariant derivative**. The field strength of the new field is then the **curvature** of the connection. This article develops that principle inside the biquaternion algebra $\mathbb{B}$ of *Algebra and Element Conventions*, in the notation of the companion articles.

**The article writes its operators as actions.** Where the corpus names an operator, the page writes what the operator does to an element: the action $\tilde Q\mapsto a\tilde Q b$, a product of two elements of $\mathbb{B}$, and no operator symbol stands between the reader and that product. Two names are kept. The first is the covariant derivative $D$, whose action is displayed once and used thereafter. The second is the **Dirac adjoint** $\bar{\tilde{Ξ}}=\tilde{Ξ}^*i\vec e_x$, which is kept because it is a pairing of two states and not an action on one. The basis operators of the frame appear, with their frame names, only in §*The Legacy Pauli Gamma Formulation*; the reasons for writing the action rather than the basis operator are those of *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*.

**Two Dirac equations, not one.** The corpus carries the one-sided chiral pair, two elements $\tilde{Ξ}_{L}$ and $\tilde{Ξ}_{R}$ with one equation each, and the two-sided single equation on the algebra. The pair writes the value read by the test as a splitting of the field; the two-sided equation writes it as a multiplication on the right, and its mass term carries a coefficient conjugation. The subscript takes its two values from *Special Element Conventions*, §*The Chirality Convention*: $L$ for the value minus one of the chirality basis operator, $R$ for the value plus one. This article uses the pair for the making local and records the two-sided form in the section on the mass term, where the two are set side by side. They are related by the real-linear dictionary $A$ of *The Dirac Equation in Biquaternionic Form* and are not the same operator.

Two results in the corpus are the point of departure. *Maxwell's Equations in the Biquaternionic Formulation* already exhibits the local transformation $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ of the potential biquaternion and the scalar part $S = \mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$, and states that $S$ "is an artifact of the representative". *Canonical Quantization of the Biquaternion Maxwell Field* records the complementary negative fact: the framework "cannot fix the gauge". Neither article asks where the freedom comes from. This one does. The claim developed here is that the redundancy of the biquaternionic Maxwell field is the local form of a **global symmetry of the algebra's centre**, and that the connection it forces is the potential biquaternion $\tilde{A}_{\Phi}$ itself.

The division between what is established and what is interpretation is stated at the outset and kept explicit throughout.

- **Established, and recomputed below.** The centre of $\mathbb{B}$ is the complex scalar subspace $\mathbb{B}_{C}$ of *Algebra and Element Conventions*; its $*$-unitary part is $\mathrm{U}(1)$. The global phase is a symmetry of the one-sided chiral pair, massive or massless. Localizing it forces a connection $\tilde{A}_{\Phi}$ with the transformation law $\tilde A_{\Phi,2}=\tilde A_{\Phi}-\tilde\nabla_\Phi\Gamma$, and a covariant derivative whose action is $\tilde{Ξ}\mapsto\tilde\nabla_\Phi\tilde{Ξ}+i\kappa\tilde{A}_{\Phi}\tilde{Ξ}$, under which the field equation is covariant. The element $\tilde{F} = \mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$ is invariant; it satisfies the exact identity $\tilde{F} = \tfrac{1}{2}\sum_{\imath\jmath}F_{\imath\jmath}\,\bar{e}_{\imath} e_{\jmath}$ with $F_{\imath\jmath} = \partial/\partial R_{\imath} A_{\jmath} - \partial/\partial R_{\jmath} A_{\imath}$; and in the abelian case $\tilde{F}$ is the commutator of the components of $D$, $[D_{\imath}, D_{\jmath}] =i\kappa F_{\imath\jmath}$.
- **Interpretation.** Reading $\tilde{A}_{\Phi}$ as a *connection* and $\tilde{F}$ as its *curvature* is a geometric interpretation of an algebraic construction. The algebra is consistent with the interpretation, and the commutator identity makes it precise, but the algebra does not by itself force the bundle-theoretic picture. This is labelled as interpretation, not derivation.
- **Gap, left visible.** The extension to non-abelian connections, and the question of whether the framework supplies a principle that fixes the representative, are not settled here. They are stated as gaps in the sections where they arise and collected in the open questions.

The article is organized as follows. The next section identifies the global symmetry. The section after that localizes it and derives the connection. The following section names the connection and the covariant derivative and records their properties. The next section proves that the field strength is the curvature, and the one after it lists what the local transformation leaves fixed and what it moves. A section connects the result to the Maxwell and quantization articles. A section separates what the algebra supplies from what it only transcribes. Two short sections treat the non-abelian extension and the axial question raised by the mass term, and one records an external, frame-free construction that reaches the same local $\mathrm{U}(1)$. The article closes with the open questions, the Gamma Formulation, the summary, the notation table and the literature.

## The Global Phase Symmetry

The biquaternion algebra is $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$. Its **centre** — the set of elements that commute with every biquaternion — is the complex scalar subspace $\mathbb{B}_{C}$ of *Algebra and Element Conventions*: the complex line through the identity $e_t$, with $i$ the single scalar imaginary of the algebra, $i^2=-1$. The centre is the largest set of elements that can multiply a biquaternion-valued field from either side without any ambiguity of order. Its **$*$-unitary** elements are the phases

$$
\digamma_{\mathrm{cph}} = \exp(i\theta_{\mathrm{cen}}), \qquad \theta_{\mathrm{cen}} \in \mathbb{R},
$$

since $|\exp(i\theta_{\mathrm{cen}})| = 1$. They form the group $\mathrm{U}(1)$, the $*$-unitary part of the centre.

Here $\theta_{\mathrm{cen}}$ is the central phase: it is the argument of a unit complex number, so it is real.

Let $\tilde{Ξ}(\tilde{Q})$ be a biquaternion-valued field. The **global phase transformation** is

$$
\tilde{Ξ} \;\longmapsto\; \digamma_{\mathrm{cph}}\,\tilde{Ξ}, \qquad \digamma_{\mathrm{cph}}=\exp(i\theta_{\mathrm{cen}}),\quad \theta_{\mathrm{cen}} \ \text{constant}.
$$

Because $\digamma_{\mathrm{cph}}$ is central and constant it passes through the gradient, and the product rule for the gradient gives

$$
\tilde\nabla_\Phi(\digamma_{\mathrm{cph}}\tilde{Ξ})=(\tilde\nabla_\Phi\digamma_{\mathrm{cph}})\tilde{Ξ}+\digamma_{\mathrm{cph}}\,\tilde\nabla_\Phi\tilde{Ξ}
=\digamma_{\mathrm{cph}}\,\tilde\nabla_\Phi\tilde{Ξ},
\qquad \tilde\nabla_\Phi\digamma_{\mathrm{cph}} = 0 .
$$

Hence every equation built from $\tilde\nabla_\Phi$ and from central scalars is invariant under the global phase. In particular the **massless biquaternion field equation**

$$
\tilde\nabla_\Phi\tilde{Ξ} = 0
$$

is invariant: if $\tilde\nabla_\Phi\tilde{Ξ} = 0$ then $\tilde\nabla_\Phi(\digamma_{\mathrm{cph}}\tilde{Ξ}) = 0$. This is the abelian global symmetry whose localization is the subject of the rest of the article.

**Two realizations, which agree on the mass.** The symmetry is a property of the algebra, not of a particular field, but two fields of the corpus carry it, and they are worth displaying side by side because the mass term acts the same way in both.

- **The complex scalar biquaternion field.** Take $\tilde{Ξ} = \xi_{\mathrm{cph}}\,e_t$ with $\xi_{\mathrm{cph}}$ a complex scalar function, obeying the massive Klein–Gordon equation $(\Box_\Phi - 4\pi^{2}\nu_m^{2})\tilde{Ξ} = 0$. The mass term is *linear* in the field, so under $\tilde{Ξ} \mapsto \digamma_{\mathrm{cph}}\tilde{Ξ}$ both sides acquire the same factor $\digamma_{\mathrm{cph}}$ and the equation is invariant. Here the global $\mathrm{U}(1)$ survives the mass.
- **The biquaternion Dirac field.** Take the massless chiral pair of *The Dirac Equation in Biquaternionic Form*, whose two lines are the two Weyl equations, $\tilde\nabla_\Phi\tilde{Ξ}_{R}=0$ and $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=0$. Each line carries one value of a massless fermion; the full massless field is the pair, not either line alone. The massive form is the linear, off-diagonal pair $\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}$. Its mass term is *linear* in the field, so it too passes the central phase through unchanged and the global $\mathrm{U}(1)$ survives the mass. The mass term nonetheless plays a distinguished role: it relates the two parts of the subscript, and it is the **axial** symmetry, not the phase symmetry, that it breaks — a point taken up in §*The Mass Term and the Axial Symmetry* below. The two-sided form of the same physics is recorded there as well, because it is the form in which the mass is a multiplication on the right rather than a pairing.

Here $\nu_m$ is the mass wave number, the inverse of the mass length up to $2\pi$.

**Why the group is $\mathrm{U}(1)$ and not larger.** A phase that is to commute with the whole algebra must lie in the centre, and the centre is one complex dimension; its $*$-unitary part is one real parameter. The abelian symmetry group is therefore *canonically attached* to the algebra: no choice is made in selecting it. A larger symmetry group requires an action that does not commute with the algebra, that is, a choice of representation — which is exactly what the non-abelian extension will need.

## Making the Symmetry Local

Now let the phase depend on the point. Write

$$
\digamma_{\mathrm{cph}}(\tilde{Q}) = \exp(i\theta_{\mathrm{cph}}\tilde{Q}),
$$

$$
\tilde\nabla_\Phi(\digamma_{\mathrm{cph}}\tilde{Ξ})=(\tilde\nabla_\Phi\digamma_{\mathrm{cph}})\tilde{Ξ}+\digamma_{\mathrm{cph}}\,\tilde\nabla_\Phi\tilde{Ξ},
$$

where $\Gamma = \Gamma(\tilde{Q})$ is a real scalar function and $\kappa$ is the coupling constant. Here $\theta_{\mathrm{cph}}:=\kappa\Gamma$ is the connection angle: the coupling and the phase function $\Gamma$ are real, so the exponent is $i$ times a real number and the link is a phase of modulus one. Where the point $\tilde{Q}$ stands beside the angle, it is a real coordinate and the phase keeps modulus one. Two elementary facts govern it. The product rule for the gradient, applied to a field,

and the chain rule

$$
\tilde\nabla_\Phi\digamma_{\mathrm{cph}} =i\kappa\,\digamma_{\mathrm{cph}}\,\tilde\nabla_\Phi\Gamma .
$$

The second uses the centrality of $\digamma_{\mathrm{cph}}$: the derivative acts only on the scalar function $\Gamma$, and $\digamma_{\mathrm{cph}}$ passes through $\tilde\nabla_\Phi\Gamma$. Combining the two,

$$
\tilde\nabla_\Phi(\digamma_{\mathrm{cph}}\tilde{Ξ})
=\digamma_{\mathrm{cph}}\,\tilde\nabla_\Phi\tilde{Ξ}+i\kappa\,\digamma_{\mathrm{cph}}\,(\tilde\nabla_\Phi\Gamma)\tilde{Ξ}.
$$

The equation $\tilde\nabla_\Phi\tilde{Ξ} = 0$ is **not** preserved by a local phase: the second term is exactly the cost of making the symmetry local. It is the term that forces a new field.

Introduce a biquaternion-valued field $\tilde{A}_{\Phi}$, and replace the gradient by the **covariant derivative**

$$
D\tilde{Ξ} := \tilde\nabla_\Phi\tilde{Ξ}+i\kappa\,\tilde{A}_{\Phi}\tilde{Ξ},
$$

the multiplication by $\tilde{A}_{\Phi}$ being on the left. Let the new field transform as

$$
\boxed{\;\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma\;}.
$$

Then the covariant derivative built from the transformed connection, applied to the transformed field, is the phase times the covariant derivative applied to the original field. Writing $D_2$ for the derivative built from $\tilde{A}_{\Phi,2}$,

$$
\begin{aligned}
D_2(\digamma_{\mathrm{cph}}\tilde{Ξ})
&=\tilde\nabla_\Phi(\digamma_{\mathrm{cph}}\tilde{Ξ})+i\kappa\tilde A_{\Phi,2}(\digamma_{\mathrm{cph}}\tilde{Ξ}) \\
&=\digamma_{\mathrm{cph}}\,\tilde\nabla_\Phi\tilde{Ξ}+i\kappa\digamma_{\mathrm{cph}}(\tilde\nabla_\Phi\Gamma)\tilde{Ξ}
 +i\kappa\tilde A_{\Phi}\digamma_{\mathrm{cph}}\tilde{Ξ}
 -i\kappa(\tilde\nabla_\Phi\Gamma)\digamma_{\mathrm{cph}}\tilde{Ξ} \\
&=\digamma_{\mathrm{cph}}\left(\tilde\nabla_\Phi\tilde{Ξ}+i\kappa\tilde A_{\Phi}\tilde{Ξ}\right)
 =\digamma_{\mathrm{cph}}\,D\tilde{Ξ} .
\end{aligned}
$$

The two $\tilde\nabla_\Phi\Gamma$ terms cancel, and the centrality of $\digamma_{\mathrm{cph}}$ moves it to the left. The equation $D\tilde{Ξ} = 0$ is therefore **covariant**: it holds in every representative when it holds in one. The symmetry has been localized, and the price is the field $\tilde{A}_{\Phi}$ and the derivative $D$.

**The transformation law is the one already in the corpus.** The law $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ is exactly the local transformation of *Maxwell's Equations in the Biquaternionic Formulation*. The Maxwell redundancy is thus not an extra assumption laid on the theory: it is the local form of the global central phase symmetry, and the potential biquaternion is the connection that the localization forces.

**The phase function must have constant imaginary part to preserve $\mathbb{B}_{\Phi}$.** If $\tilde{A}_{\Phi} \in \mathbb{B}_{\Phi}$ — the parent's assignment, with $A_0 = i\,a'_t$ purely imaginary and $\vec A$ real — then $\tilde{A}_{\Phi,2}$ is again in $\mathbb{B}_{\Phi}$ precisely when $\mathrm{Im}\,\Gamma$ is constant. Indeed

$$
\tilde\nabla_\Phi\Gamma = e_t\,\partial/\partial R_t\,\Gamma + \sum_{\imath\in\{x,y,z\}}\,\vec e_{\imath}\,\partial/\partial R_{\imath}\,\Gamma,
$$

and for real $\Gamma$ the scalar coefficient $\partial/\partial R_t\,\Gamma = -i\partial/\partial r'_t\Gamma$ is purely imaginary while the vector coefficients $\partial/\partial R_{\imath}\,\Gamma$ are real, which is exactly the membership condition of $\mathbb{B}_{\Phi}$. A $\Gamma$ whose imaginary part is not constant would move the potential out of the material sector. The phase function of a real connection is real.

**The coupling constant.** The number $\kappa$ is the coupling: it measures the charge of the field and is introduced by the principle as a parameter; the algebra does not supply its value. Setting $\kappa = 0$ restores the global theory. The conversion from a charge to $\kappa$ belongs to the stage where the action quantum is declared; here $\kappa$ is the parameter and every formula is written in it. The minimal-coupling form of the standard Dirac equation is recovered in this sense, as a biquaternionic statement whose representation conventions the Dirac article left open.

## The Connection and the Covariant Derivative

The field $\tilde{A}_{\Phi}$ is the **connection**, and $D$ is the **covariant derivative**. Writing $\tilde{A}_{\Phi} = \sum_{\imath} A_{\imath} e_{\imath}$ with complex scalar coefficients $A_{\imath}$, the action of $D$ on a field separates into components,

$$
D\tilde{Ξ} = \sum_{\imath\in\{t,x,y,z\}}  e_{\imath}\,D_{\imath}\tilde{Ξ}, \qquad D_{\imath} = \partial/\partial R_{\imath} +i\kappa A_{\imath},
$$

where $\partial/\partial R_t = \partial/\partial(i r'_t)$ and $\partial/\partial R_{\imath} = \partial/\partial x_{\imath}$, and where $A_0:=A_t$ in the component displays below.

The following properties are immediate from the definitions and are worth recording, because they are the properties that make $D$ a covariant derivative rather than an arbitrary operator.

**1. It is a derivation on central scalars.** For a central scalar function $f$,

$$
D(f\tilde{Ξ})= f\,D\tilde{Ξ}+(\tilde\nabla_\Phi f)\tilde{Ξ},
$$

which is the Leibniz rule of the gradient corrected by the connection. This is the biquaternion form of $D_{\imath}(f\tilde{Ξ}) = f D_{\imath}\tilde{Ξ} + (\partial/\partial R_{\imath} f)\tilde{Ξ}$.

**2. It is not an element of the algebra.** $D$ is a first-order differential operator, not a biquaternion. Only its components $D_{\imath}$ are scalar operators, and $D$ acts on fields, not on the algebra.

**3. Its symmetry group is the $*$-unitary part of the centre, so the theory is abelian.** The phase $\digamma_{\mathrm{cph}} = \exp(i\theta_{\mathrm{cph}})$ is central, so multiplication by it on the left and on the right agree and there is no ordering ambiguity anywhere in the derivation above. This is what makes the construction abelian, and it is a consequence of selecting the symmetry group from the centre.

**4. Local transformations preserve the material sector.** As shown in the preceding section, a real $\Gamma$ keeps $\tilde{A}_{\Phi}$ in $\mathbb{B}_{\Phi}$; the connection is a material-sector object.

**A preview of the non-abelian case, and its gap.** If the phase is allowed to be a *non-central* invertible biquaternion $\digamma_{\mathrm{cph}}$, then the covariance of the field equation forces $\tilde{A}_{\Phi}$ to be algebra-valued, and order matters: the product $\tilde{A}_{\Phi}\tilde{Ξ}$ no longer equals $\tilde{Ξ}\tilde{A}_{\Phi}$, so the transformation law of $\tilde{A}_{\Phi}$ acquires the conjugated $\digamma_{\mathrm{cph}}\tilde{A}_{\Phi}\digamma_{\mathrm{cph}}^{-1}$ term rather than remaining additive. The full treatment belongs to the planned companion articles. What can already be said, and is verified below, is that the curvature then acquires a commutator term, and that the algebra already contains the non-commutativity needed for it. The gap is not the non-commutativity; it is the *reality condition* that would select a compact algebra, and that is taken up at the end.

## The Field Strength as the Curvature

The covariant derivative packages the connection. The curvature is built from the connection by differentiation. In the biquaternion algebra the natural first derivative of the connection is the product $(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$, and its scalar and vector parts separate cleanly. A direct computation gives

$$
(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi} = \underbrace{\left(\partial/\partial R_t\,A_0 + \mathrm{div}\,\vec A\right)}_{=\,S}e_t + \sum_{\imath\in\{x,y,z\}}\left(\partial/\partial R_t\,A_{\imath} - \partial/\partial R_{\imath} A_0\right)\vec e_{\imath} - \mathrm{rot}\,\vec A.
$$

The scalar part is the **scalar part** $S = \mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$ of the Maxwell article, which transforms as $S_2 = S - \Box_\Phi\Gamma$ and is therefore pure gradient. The vector part is invariant. Define the **field-strength biquaternion** as the vector part,

$$
\tilde{F} = \mathrm{Vect}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}\right) = (\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi} - S .
$$

With the parent's conventions this is the field strength $\tilde{F} = i\vec E - c\vec B$ up to the overall normalization that the parent's construction also carries; the parent flags exactly this normalization freedom, and it does not affect anything below.

### The curvature identity

Write $F_{\imath\jmath} = \partial/\partial R_{\imath} A_{\jmath} - \partial/\partial R_{\jmath} A_{\imath}$ for the components of the field strength, and let $\bar{e}_t = e_t$, $\bar{e}_{\imath} = -\vec e_{\imath}$ be the conjugate basis of *Algebra and Element Conventions*. Then

$$
\boxed{\ \tilde{F} = \mathrm{Vect}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}\right) = \frac{1}{2}\sum_{\imath,\jmath\in\{t,x,y,z\}} F_{\imath\jmath}\,\bar{e}_{\imath} e_{\jmath}\ }
$$

The identity is exact. The proof is the multiplication table. Since $(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi} = \sum_{\imath\jmath}(\partial/\partial R_{\imath} A_{\jmath})\,\bar{e}_{\imath} e_{\jmath}$, and since

$$
\mathrm{Sc}\!\left(\bar{e}_{\imath} e_{\jmath}\right) = \delta_{\imath\jmath}, \qquad \mathrm{Vect}\!\left(\bar{e}_{\imath} e_{\jmath}\right) = -\,\mathrm{Vect}\!\left(\bar{e}_{\jmath} e_{\imath}\right),
$$

the scalar part of $(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$ is the divergence $\sum_{\imath} \partial/\partial R_{\imath} A_{\imath}$ and sees only the symmetric part of $\partial/\partial R_{\imath} A_{\jmath}$, while the vector part is antisymmetric in ${\imath},\jmath$ and sees only $F_{\imath\jmath}$. Replacing $\partial/\partial R_{\imath} A_{\jmath}$ by $\tfrac{1}{2}(\partial/\partial R_{\imath} A_{\jmath} - \partial/\partial R_{\jmath} A_{\imath})$ in the vector part gives the boxed identity. The interpretation is direct: **the right-hand side is the curvature 2-form $F = \tfrac{1}{2}\sum_{\imath,\jmath}F_{\imath\jmath}\,dx_{\imath}\wedge dx_{\jmath}$, with the basis 1-forms replaced by the algebra elements $\bar{e}_{\imath}$ and $e_{\jmath}$.** The field strength is the curvature.

This also explains, structurally, why the field strength is not a four-vector. The vector part of $\mathbb{B}$ has six real dimensions, the number of independent components of a 2-form, and the field strength has a vanishing scalar part, so its six real components sit in the vector part. It is a bivector of the algebra, not a four-vector, and so it is not an element of $\mathbb{B}_{\Phi}$.

### The field strength as a commutator

In the abelian case the connection coefficients are complex scalars, so they commute and the commutator of the covariant derivatives reduces to the field strength, the curl of the potential:

$$
\boxed{\;[D_{\imath}, D_{\jmath}] =i\kappa\left(\partial/\partial R_{\imath} A_{\jmath} - \partial/\partial R_{\jmath} A_{\imath}\right) =i\kappa F_{\imath\jmath}\;}.
$$

Combining this with the boxed identity,

$$
\tilde{F} =\frac{1}{2i\kappa}\sum_{\imath,\jmath\in\{t,x,y,z\}}[D_{\imath}, D_{\jmath}]\,\bar{e}_{\imath} e_{\jmath} .
$$

The field strength is the **commutator of two covariant derivatives**, contracted with the biquaternion basis. This is the precise sense in which "the field strength is the curvature": the curvature measures the failure of covariant derivatives to commute, and in the algebra that failure is packaged into the vector part of $(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$. The overall constant in the two boxed formulas depends on the convention for $\kappa$ and on the normalization of $\tilde{A}_{\Phi}$; the structural content is the identity of the objects, not the numerical factor.

### The homogeneous equations are an identity, not an equation of motion

Because $\tilde{F}$ is *constructed* from $\tilde{A}_{\Phi}$ — its electric components are $F_{0k} = \partial/\partial R_t\,A_{\imath} - \partial/\partial R_{\imath} A_0$ and its magnetic components are $-(\mathrm{rot}\,\vec A)_{\imath}$ — the two homogeneous Maxwell equations hold identically. The magnetic field is $\vec B = \mathrm{rot}\,\vec A$, so $\mathrm{div}\,\vec B = 0$; and $\vec E = -\partial/\partial r'_t\vec A - \vec\nabla_\Phi\xi_{\mathrm{scp}}$, so Faraday's law holds. In the language of forms this is $dF = d^2A = 0$: the homogeneous pair is the **Bianchi identity** of the connection, and it is automatic. The detailed biquaternionic form of the Bianchi identity, and the sense in which a single biquaternion equation carries it, are the subject of the planned companion *Connection Curvature and the Bianchi Identity*; this article does not claim a one-line form for it. What is established here is the weaker and safer statement: given the potential representation $\tilde{F} = \mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$, the homogeneous equations are not independent.

## What the Local Transformation Leaves: One Coordinate and Five Invariants

**The transformation moves exactly one thing, and naming the rest is what turns the construction into a statement about what is physical.** Written in the polar word $\tilde\Xi=\varrho\exp(i\theta_{\mathrm{cph}})\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, the local transformation of the two preceding sections is a change of **coordinate** on the same field:

$$
\theta_{\mathrm{cph}}\longmapsto\theta_{\mathrm{cph}}+\kappa\Gamma,
\qquad
\tilde A_\Phi\longmapsto\tilde A_\Phi-\tilde\nabla_\Phi\Gamma,
\qquad
\varrho,\ \tilde U_{\Psi,\mathrm b},\ \tilde u_{\mathrm r}\ \text{fixed}.
$$

**Why the three are fixed, without a display.** A central scalar phase cannot change a modulus, cannot change a rapidity, and cannot turn a rotor. Each of those is a one-line verification and each says the same thing: the phase is central, so it passes through the decomposition and multiplies the word as a whole.

**The kinetic momentum is the invariant object, and neither of its two pieces is.** The covariant wavevector

$$
\tilde\Upsilon_{\Phi,\mathrm{gco}}:=\tilde\nabla_\Phi\theta_{\mathrm{cph}}+\kappa\,\tilde A_\Phi
$$

is unchanged, because the two shifts cancel:

$$
\tilde\Upsilon_{\Phi,\mathrm{gco}}\longmapsto\tilde\nabla_\Phi\bigl(\theta_{\mathrm{cph}}+\kappa\Gamma\bigr)+\kappa\bigl(\tilde A_\Phi-\tilde\nabla_\Phi\Gamma\bigr)=\tilde\Upsilon_{\Phi,\mathrm{gco}} .
$$

The gradient of the phase alone is representative-dependent and the potential alone is representative-dependent; **only their sum is a field of the chart.** That is the polar form's sharpest statement about gauge invariance, and it is one the element form cannot make, because the element form has no coordinates to split.

**The curvature is the invariant of the invariant.** Composing the covariant derivative with its conjugate gives

$$
D^{\natural}D=\sum_{\imath}D_{\imath}^{2}+i\kappa\,\tilde F,
\qquad
\tilde F:=\bigl(\tilde\nabla_\Phi^{\natural}\tilde\nabla_{\Phi,\mathrm{gco}}\bigr)\Big|_{\mathrm{Vect}} ,
$$

and $\tilde F$ is unchanged by the transformation, since a gradient can be absorbed and a field strength cannot. In the abelian case it is the Maxwell biquaternion.

**The list.** The invariants of the chart are the radius $\varrho$; the rapidity $\theta_{\mathrm{rpd}}$ and the boost axis $\vec u_{\mathrm b}$; the rotor angle and its axis; the covariant wavevector $\tilde\Upsilon_{\Phi,\mathrm{gco}}$; and the curvature $\tilde F$. The phase $\theta_{\mathrm{cph}}$ is not on the list — it is the coordinate, and its *representative class* is the physical statement about it. **The three frame factors — the boost, the rotor, and their product — are exactly the invariant part of the decomposition, and the phase is exactly the representative-dependent part.** That is a sharper sentence than any the element form can produce, and it is the reason the polar chart earns its place rather than being a rewriting.

**A consequence for the spin, which is a negative result and should be stated as one.** The connection is central per component, so it acts on the word as a whole; it cannot reach inside the product $\exp(i\theta_{\mathrm{cph}})\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ to change one factor and not the others. The spin's own transport — the rotor's bracket — is therefore the **free** one, and **the magnetic moment is not a rotor rotation in this chart**: a reader who looks for Larmor precession written as a rotor equation will not find it. What the background does to the spin is indirect, by curving the boost the spin is transported along, and the observed precession is the composition of the rotor's own rate with the frame's transport. That composition is Thomas precession. The two statements — charge couples to the momentum and not to the spin, and this chart cannot manufacture a spin coupling — are one fact seen twice, and the division of labour is what *The Charged Spin-Half Fluid* tabulates at the action rung.

**One qualification on the invariants.** The word is a bijection onto its range and the transformation preserves that range, so the transformed field is again in it and again has a word: no chart breaks. What can break is smoothness — a $\Gamma$ with a singularity gives a word that leaves the chart's range at a point, and the range restrictions are [The Domain of the Polar Decomposition](the-domain-of-the-polar-decomposition-invertible-elements-and-the-zero-divisor-cone.html)'s.

## The Minimal Coupling and the Maxwell Field

The construction now meets the two parent articles.

**The Maxwell field is the connection of the central phase.** The connection $\tilde{A}_{\Phi}$, its transformation law $\tilde{A}_{\Phi,2}=\tilde{A}_{\Phi}-\tilde\nabla_\Phi\Gamma$, the scalar part $S$, and the field strength $\tilde{F}$ are exactly the objects of *Maxwell's Equations in the Biquaternionic Formulation*. The single Maxwell equation $\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi}$ is then the **sourced curvature equation** of the abelian connection. The source is expressed in terms of the potential, and the integrability condition $\mathrm{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}(Z\,\tilde{J}_{\Phi})\right) = 0$ — the biquaternionic form of charge conservation — is the consistency condition of the sourced equation. With the obstruction of the dynamical question removed by deriving the redundancy from a symmetry, the Maxwell structure is seen to be one instantiation of the minimal coupling rather than a separate fact about electromagnetism.

**The redundancy is not removed by the principle.** The Lorenz fixing condition $S = 0$ is a *choice*: it sets the scalar part of $(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$ to zero, and the parent states plainly that $S$ is not physical. The minimal coupling produces the connection but does not select a representative. Here the second parent enters. *Canonical Quantization of the Biquaternion Maxwell Field* finds that the framework **cannot fix the representative**: the Legendre transform is singular, the conjugate momenta give the primary constraint $\mathrm{Sc}(\tilde\pi_{\mathrm{id}}) \approx 0$ and the secondary Gauss-law constraint $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde\pi_{\mathrm{id}}) \approx 0$, both first class, and the first-class constraints *generate* the local transformations. The freedom derived here from a global symmetry is the same freedom that the quantization article finds the algebra unable to remove. The two results are consistent and complementary: the minimal coupling explains the *origin* of the connection and of its redundancy; the quantization article shows that the redundancy is not an artifact that the algebra can eliminate. Neither supplies a principle that fixes the representative, and that remains a gap.

**The sector question is not resolved here.** The quantization article records a "sector straddle": the potential sits in $\mathbb{B}_{\Phi}$ while the canonical momentum biquaternion $\tilde\pi_{\mathrm{id}}$ sits in $\mathbb{B}_{\Psi}$, and it leaves undecided whether this has algebraic content. The present derivation locates the *connection* in $\mathbb{B}_{\Phi}$ (for a real phase function) and the *phase* in the centre, which is shared by both sectors and therefore does not resolve the straddle. The asymmetry — a material connection and an informational momentum — is inherited as an open question, not explained.

## What the Algebra Supplies and What It Only Transcribes

It is worth separating the two, because they are easily conflated.

**What the algebra supplies.**

- *A canonical abelian symmetry group.* The symmetry group is the $*$-unitary part of the centre, and the centre is the only place a *central* phase can live. The $\mathrm{U}(1)$ of the abelian minimal coupling is therefore attached to the algebra without a choice of representation. This is a genuine structural feature, not a relabelling: it is the reason the abelian case is the natural first case in this framework.
- *A home for the curvature.* The field strength is a 2-form, with six independent components in four dimensions, and the vector part of $\mathbb{B}$ has exactly six real dimensions. The identification "field strength $=$ curvature" is thus structural rather than accidental.
- *The split between the invariant and the representative.* The polar word writes a field as one coordinate and five invariants — radius, rapidity and its axis, rotor and its axis, covariant wavevector, curvature — and the local transformation moves only the coordinate. **The three frame factors are exactly the invariant part of the decomposition and the phase is exactly the representative-dependent part**, which is a sharper statement than the element form can make, because the element form has no coordinates to split.
- *Preservation of the material sector.* Real phase functions keep the connection in $\mathbb{B}_{\Phi}$, so the structure respects the sector decomposition that the framework is built on.
- *The same scalar imaginary.* The phase $\exp(i\theta_{\mathrm{cph}})$ and the complex time coordinate $i r'_t$ both use the single element $i$ of $\mathbb{B}$. In the standard formulation the $\mathrm{U}(1)$ of electromagnetism and the $i$ of the $i r'_t$ device are unrelated; here they are the same element. This is stated as an *observation*. Because the phase is central it commutes with everything, and it is not yet established that the shared generator carries content rather than being an artifact of writing both structures in one algebra. It is flagged as a gap, not claimed as a result.

**What it only transcribes.**

- *The abelian minimal coupling itself.* The derivation above is the standard global-to-local argument, carried into the biquaternion algebra. The algebra provides a home for the construction and makes the curvature identity transparent; it does not provide a reason for a connection to exist.
- *The value of the coupling.* The coupling $\kappa$ is a parameter. The algebra does not fix it.
- *The principle that fixes the representative.* As the quantization article establishes, the algebra does not select a representative.

**What is interpretation.** Reading $\tilde{A}_{\Phi}$ as a connection on a bundle and $\tilde{F}$ as its curvature is a geometric interpretation. The algebraic content is the transformation law, the covariance, and the curvature identities; the bundle picture is a consistent interpretation of that content, and the commutator identity above is what makes the interpretation precise. The article does not claim that the algebra forces the geometric picture.

## The Non-Abelian Extension, and Where the Gap Is

The non-abelian case is the subject of the planned companion articles, but one structural fact belongs here because it sharpens the gap.

If the connection is allowed to be algebra-valued — $A_{\imath}$ an element of $\mathbb{B}$ rather than a complex scalar — then the multiplications by the components no longer commute, and the curvature acquires a commutator term:

$$
D_{\imath} D_{\jmath}\tilde{Ξ}-D_{\jmath} D_{\imath}\tilde{Ξ} =i\kappa F_{\imath\jmath}\tilde{Ξ}, \qquad
F_{\imath\jmath} = \partial/\partial R_{\imath} A_{\jmath} - \partial/\partial R_{\jmath} A_{\imath} +i\kappa[A_{\imath}, A_{\jmath}],
$$

the bracket $[D_{\imath},D_{\jmath}]$ being read as the difference of the two compositions applied to a field. The biquaternion algebra already contains the non-commutativity this needs: no enlargement of the algebra is required to write a non-abelian curvature. But the commutator algebra of $\mathbb{B}$ is the general linear algebra $\mathfrak{gl}(2,\mathbb{C})$, not a compact simple algebra; to land on an algebra such as $\mathrm{SU}(2)$ one must impose a reality condition (anti-Hermiticity, and tracelessness) on the connection. **The algebra supplies the non-commutativity but not the compactness.** Whether the reality conditions required are natural in the biquaternion framework, and which algebras they admit, is the open question that the planned companions on the covariant derivative, non-abelian fields, and Yang–Mills must settle. This article does not.

## The Mass Term and the Axial Symmetry

The minimal coupling above was derived for the massless equation. Two Dirac equations carry the name in this corpus, and the distinction matters here.

**The one-sided chiral pair.** The biquaternion Dirac field is the pair of elements $\tilde{Ξ}_{L}$ and $\tilde{Ξ}_{R}$, one per value read by the test, and its equation is the off-diagonal pair

$$
\boxed{\;\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L},\qquad (\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R}\;}
$$

with $\tilde\nabla_\Phi$ the gradient and $(\tilde\nabla_\Phi)^{\natural}$ its quaternion conjugate. The two lines are one equation per value read by the test. Both gradients multiply the field on the left, so the pair is one-sided; at $m=0$ the two lines decouple into the two Weyl equations, and at $m\ne0$ the mass couples them off the diagonal. The mass term of the pair is **linear** in the field.

**The two-sided single equation.** Read on the algebra rather than on the pair, the same physics has a one-equation form whose two sides are the two multiplications,

$$
\boxed{\;(\tilde\nabla_\Phi)^{\natural}F=-im\,\bar F\,\vec e_z\;}
$$

where $F$ is the biquaternion-valued field of this form — not the field strength $\tilde{F}$ of §*The Field Strength as the Curvature* — and $\bar F$ is its coefficient conjugate. The mass term is the mass times the **chirality basis operator** applied to $\bar F$. The chirality basis operator is the multiplication on the right by $-i\vec e_z$; applied twice it returns the element unchanged, so an element splits into two eigenspaces, one per value read by the test. The derivative acts on the left, the mass on the right, and the conjugation supplies the second element of the pair. This is the two-sided form: the value read by the test is a multiplication on the right, not a splitting of the field, and the mass term is **antilinear**. The two forms are related by the real-linear dictionary $A$ of *The Dirac Equation in Biquaternionic Form* and are not the same operator: the pair is linear in the field throughout, while the two-sided equation is linear in its derivative term and antilinear in its mass term. The pair is the representation used for the making local below; the two-sided form is recorded because it is the one that exhibits the mass as a multiplication on the right, and because the axial current inserts the same basis operator.

**The central phase acts on the pair.** For $\digamma_{\mathrm{cph}}$ central and constant, $\digamma_{\mathrm{cph}}\tilde{Ξ}_{L}$ and $\digamma_{\mathrm{cph}}\tilde{Ξ}_{R}$ satisfy the pair whenever $\tilde{Ξ}_{L}$ and $\tilde{Ξ}_{R}$ do, term by term, because $\digamma_{\mathrm{cph}}$ commutes with $m$ and passes through the two gradients. The continuous global phase symmetry therefore survives the mass, and the abelian minimal coupling derived above applies to the massive Dirac field as well as to the massless one — exactly as it does for the complex scalar realization in the previous section. The two realizations agree rather than contrast. The two-sided form is related to the pair by the same real-linear dictionary $A$, not by a complex-linear change of field; the pair is the representation in which the central phase acts linearly, and that is why the making local is written on it.

**Why the prescription cannot be transferred to the two-sided form.** The reason is sharper than "the phase acts awkwardly there", and it is worth stating as a computation rather than an impression: **the two-sided form has no continuous central phase symmetry at all**, so there is no phase to gauge. Let $\digamma_{\mathrm{cph}}$ be central and constant and send $F\mapsto\digamma_{\mathrm{cph}}F$. The derivative term scales by $\digamma_{\mathrm{cph}}$, because a central element passes through the gradient,

$$
-(\tilde\nabla_\Phi)^{\natural}\bigl(\digamma_{\mathrm{cph}}F\bigr)
=\digamma_{\mathrm{cph}}\bigl(-(\tilde\nabla_\Phi)^{\natural}F\bigr),
$$

and the mass term scales by its **conjugate**, because the mass term is antilinear and the conjugation of the coefficients is what it acts with,

$$
-im\,\overline{\digamma_{\mathrm{cph}}F}\,\vec e_z
=\bar\digamma_{\mathrm{cph}}\bigl(-im\,\bar F\,\vec e_z\bigr).
$$

The two factors agree only when $\bar\digamma_{\mathrm{cph}}=\digamma_{\mathrm{cph}}$, that is when the phase is real. The invariance group of the two-sided equation is therefore the **real rescalings** $F\mapsto rF$, $r\in\mathbb{R}^{\times}$ — one real parameter, no phase in it — and no larger.

**No phase, no connection.** A local $\mathrm{U}(1)$ is made by replacing the gradient with a covariant derivative whose parallel transport is a complex phase; the object that must be localizable is a circle of phases, not a ray of real numbers. On the two-sided form the circle is absent, so the replacement has nothing to act on: the prescription does not merely *fit the pair better*, it **cannot be applied** to the two-sided equation by $\tilde\nabla_\Phi\mapsto\tilde\nabla_\Phi+\text{(connection)}$, and coupling that form is a different construction, not a rewriting of this one.

**The mass term is what does it, and that is the diagnostic.** The antilinear mass term is exactly the term that conjugates, and conjugation is exactly what turns $\digamma_{\mathrm{cph}}$ into $\bar\digamma_{\mathrm{cph}}$. The obstruction is therefore carried by the one term the pair does not have. This is why **the biquaternion form of the coupling is not fixed by the free equation alone**: the two forms have the same operator content and different symmetry groups, and the coupling follows the symmetry, not the operator.

What the mass breaks is the **axial** symmetry, not the phase. The axial rotation multiplies the two parts named by the subscript by opposite phases, $\tilde{Ξ}_{R}\mapsto\exp(i\theta_{\mathrm{cph}})\tilde{Ξ}_{R}$, $\tilde{Ξ}_{L}\mapsto\exp(-i\theta_{\mathrm{cph}})\tilde{Ξ}_{L}$. Each gradient term is multiplied by one of these phases and can be divided out; the mass term cannot, because it pairs the two values and so carries the *relative* factor $\exp(i\theta_{\mathrm{cph}})/\exp(-i\theta_{\mathrm{cph}})=\exp(2i\theta_{\mathrm{cph}})$. The pair is invariant only when $\exp(2i\theta_{\mathrm{cph}})=1$, that is $\theta_{\mathrm{cph}}\equiv0\pmod{\pi}$, where the rotation has degenerated into the global phase $\pm1$. The continuous axial rotation is broken by the mass, exactly as the divergence below records.

Write $\bar{\tilde{Ξ}}:=\tilde{Ξ}^*i\vec e_x$ for the **Dirac adjoint** of *Chiral Fermions in the Biquaternion Framework* — the Hermitian form, a pairing of two states and not an action on one, to be distinguished from the coefficient conjugation $\bar F$ of the two-sided equation above, and from the quaternionic norm $\tilde{Ξ}^{\natural}\tilde{Ξ}$, which vanishes on the zero-divisor cone and cannot serve as a density. The chirality basis operator acts on the field by $\tilde{Ξ}\mapsto-i\tilde{Ξ}\vec e_z$, so the axial current inserts it,

$$
j_{5\imath}=\bar{\tilde{Ξ}}\,\bigl(e_{\imath}\,\tilde{Ξ}\,\vec e_z\,\vec e_{\tau(\imath)}\bigr),
\qquad \tau(t)=x,\quad \tau(k)=y,
$$

where the frame basis operator of the coordinate $\mu$ and the chirality basis operator have been applied in that order, and their two factors of $i$ have been reduced by $i(-i)=+1$. The surviving right multiplier is the product $\vec e_z\vec e_{\tau(\imath)}$, in that order: right multipliers compose in the order in which they act. Its divergence is the plain sum over $\mu$, with no metric signs, because the metric is already spent inside the frame basis operators: the basis operator $Q\mapsto ie_{\imath} Q\vec e_{\tau(\imath)}$ applied twice returns $g_{\imath\imath}Q$, so weighting the sum by $g_{\imath\imath}$ a second time would apply the metric twice.

$$
\sum_{\imath}\partial/\partial R_{\imath}\,j_{5\imath}
=2im\,\bar{\tilde{Ξ}}\,\bigl(\tilde{Ξ}(-i\vec e_z)\bigr)
=2m\,\bar{\tilde{Ξ}}\,\tilde{Ξ}\,\vec e_z,
$$

which vanishes identically only when $m=0$. The factors are reduced in the second form, $i(-i)=+1$. In the biquaternion interpretation this is the statement that the mass is the **off-diagonal coupling between the two parts named by the subscript** — the two halves that the axial rotation turns in opposite directions — so the symmetry it breaks is exactly the one that rotates those two halves, while the *central* $\mathrm{U}(1)$ that the algebra canonically carries is untouched.

Two things should be said about this, one established and one open.

- **Established.** The computation is elementary and exact. It was checked by direct computation on superpositions of on-shell plane waves, in the display of §*The Legacy Pauli Gamma Formulation*: the unweighted sum reproduces $2im\,\bar{\tilde{Ξ}}(\tilde{Ξ}(-i\vec e_z))$ exactly, up to the overall sign carried by the convention for the mass term, whereas the metric-weighted sum is not proportional to it at all — its ratio to the right-hand side varies with the superposition, which is how the redundant metric announces itself. At $m = 0$ both currents are conserved. It is the biquaternion form of the familiar fact that a mass term linear in the field preserves fermion number and breaks the axial symmetry, whereas a mass term that pairs a field with its conjugate — a Majorana-type mass — would break the continuous $\mathrm{U}(1)$ itself. The latter is a statement about the algebra's real structure $\flat = -{\tilde{Ξ}}^{*}$, which is not the Dirac mass. The two-sided equation of the preceding paragraph is not that pairing: it is the representation in which the Dirac mass is a multiplication on the right, and its conjugation belongs to the real-linear dictionary, not to the real structure $\flat$.
- **Open, and left open.** Whether the symmetry that rotates the two parts named by the subscript can be *made local*, and whether the framework's central-element structure supplies anything analogous to the would-be Goldstone statement for the axial breaking, is not decided here. A local axial symmetry, if it exists, is a question for the non-abelian extension, where the phase no longer commutes with the algebra.

## An External Construction That Gets a Local U(1) Without Frames

An independent construction reaches the abelian principle of this article from the opposite direction, and it is worth recording because it confirms the corpus's intuition that the algebra carries a natural $\mathrm{U}(1)$.

J. Fredsted (*Spinor fields without Lorentz frames in curved spacetime using complexified quaternions*, arXiv:0811.1357v4 [math-ph], 2009) builds a coordinate-covariant and locally Lorentz-invariant formalism for tensor fields and for the field of the pair in curved spacetime that uses no local Lorentz frame and no vierbein, carrying instead a basis $s_{\imath} \in \mathbb{B}_{\Phi}$ and a single connection $\omega_{\imath} \in \mathbb{B}$ subject to the reality condition $\mathrm{Sc}(\omega_{\imath} + \bar\omega_{\imath}^\ast) = 0$. The connection's imaginary-scalar part is a local $\mathrm{U}(1)$ freedom, and in the source's words a local $\mathrm{U}(1)$ local symmetry "emerges naturally", which the source speculates "might be related to electromagnetism". The transformation is the corpus's own. In the corpus's notation it reads:

$$
\omega_{2,\imath} = \omega_{\imath} - i\partial/\partial R_{\imath}\,\xi_{\mathrm{cph}}, \qquad
\tilde{Ξ}_{L,2} = \exp(+i\theta_{\mathrm{pha}})\tilde{Ξ}_{L}, \qquad
\tilde{Ξ}_{R,2} = \exp(-i\theta_{\mathrm{pha}})\tilde{Ξ}_{R}, \qquad \xi_{\mathrm{cph}} = \xi_{\mathrm{cph}}(x_{\imath}) \in \mathbb{R},
$$

and it leaves the covariant derivatives covariant, $(D_{2,\imath}\tilde{Ξ}_{L,2}) = \exp(+i\theta_{\mathrm{pha}})D_{\imath}\tilde{Ξ}_{L}$ and $(D_{2,\imath}\tilde{Ξ}_{R,2}) = \exp(-i\theta_{\mathrm{pha}})D_{\imath}\tilde{Ξ}_{R}$, exactly as the local phase $\digamma_{\mathrm{cph}} = \exp(i\theta_{\mathrm{cph}})$ of this article leaves $D_{\imath}\tilde{Ξ}$ covariant. With the central phase identified as $\xi_{\mathrm{cph}} =\kappa\Gamma$ and the dictionary $\omega_{\imath} = i(\kappa)A_{\imath}$ — so that $-i\omega_{\imath} = (\kappa)A_{\imath}$ is the potential, and the shift $-i\partial/\partial R_{\imath}\,\xi_{\mathrm{cph}}$ is the gradient term — the source's transformation is this article's $\tilde A_{\Phi,2} = \tilde A_{\Phi} - \tilde\nabla_\Phi\Gamma$, component by component. The source's $\mathrm{U}(1)$ is thus the central direction of $\mathbb{B}$, its generator the same scalar imaginary $i$, and the phase on $\tilde{Ξ}_{L}$ carries the same sign as the multiplication on the left that this article's parent uses for the charged massive field. The opposite phase on $\tilde{Ξ}_{R}$ is consistent with $\tilde{Ξ}_{R}$ being the conjugate half of the pair: a central phase read through the algebra's real structure is $\digamma_{\mathrm{cph}}^{\flat}=-\bar\digamma_{\mathrm{cph}}$, the antilinear half recorded in §*The Mass Term and the Axial Symmetry*. In that reading the source's pair of phases is one central phase, not two symmetries.

The construction bears on Open Question 3. In the source, the shared generator $i$ is **content-bearing rather than vacuous**: the imaginary-scalar direction of $\omega_{\imath}$ *is* the $\mathrm{U}(1)$ direction, and the same $i$ is what lets the two-sided vector derivative $\partial/\partial R_{\imath} V + \omega_{\imath} V + V\bar\omega_{\imath}^\ast$ reduce to a one-sided one on the central piece. The source makes the point explicitly in a note added to the paper: the local Lorentz transformations, which obey $\bar\Lambda = \Lambda^{-1}$, and the local $\mathrm{U}(1)$ transformations, $\Lambda = \exp(i\xi_{\mathrm{cph}})$, are two cases of the single law $\omega_{2,\imath} = \Lambda\omega_{\imath}\Lambda^{-1} - (\partial/\partial R_{\imath}\,\Lambda)\Lambda^{-1}$. So there the internal phase and the local frame are not merely neighbours in one algebra; they are two subgroups of one local symmetry, and the connection is one object.

The construction also has a catch, and the source states it. Under a local $\mathrm{U}(1)$ transformation a real quaternionic **vector** field is unchanged, $\Lambda V\bar\Lambda=V$ for $\Lambda=\exp(i\xi_{\mathrm{cph}})$, because a central phase commutes with it and $\bar\Lambda=\Lambda^{-1}$; so at the level of $\mathbb{B}$-valued fields **only the field of the pair can carry the charge**, the vector fields of the algebra being untouched. The source notes that this "flat out contradicts Nature", which contains the charged vector bosons $W_{\pm}$, and speculates that generalizing from complexified quaternions to complexified octonions might make room for them. The speculation is recorded and not upgraded: the corpus takes no position on it, and the corpus's own empirical contact remains the open question it is everywhere.

What the external construction gives this article is therefore not a new result but an independent route to the same one: a local $\mathrm{U}(1)$ out of the biquaternion structure, obtained without frames and on a curved background, whose phase is the corpus's central phase and whose generator is the same scalar imaginary. It does not supply a principle of fixing the representative, and it does not produce a prediction distinguishing it from ordinary abelian connection theory — the two standing gaps of this article are untouched by it.

## Open Questions

1. **The non-abelian realization.** The curvature acquires $[A_{\imath}, A_{\jmath}]$, and the algebra supplies the non-commutativity, but the reality and scalar-freeness conditions that would select a compact algebra are not derived. Which simple algebras, if any, are natural in $\mathbb{B}$?

2. **The principle that fixes the representative.** The quantization article establishes that the framework cannot fix the representative. Does the minimal coupling, or any other algebraic structure, supply a principle of selection, or is the choice irreducibly extrinsic?

3. **The meaning of the shared generator.** The internal phase and the $i r'_t$ complex structure share the scalar imaginary $i$. Is this identification content-bearing, or vacuous because the phase is central and commutes with everything? An external frame-free construction, recorded in *An External Construction That Gets a Local U(1) Without Frames*, is one in which the identification is content-bearing; that does not settle the question for this framework.

4. **The matter representation.** The covariant derivative derived here multiplies the field on the left and the abelian phase is central. For a non-abelian phase the two sides differ, and the choice of representation on the matter field must be specified. What fixes it?

5. **The mass term, the axial symmetry, and the real structure.** The mass term is the linear chiral pair, so the continuously charged massive field is not obstructed: the abelian minimal coupling derived here applies to the massive Dirac field as well, and the $\mathrm{U}(1)$ is realized on the pair. The live question is the axial one — the mass breaks the symmetry that rotates the two parts named by the subscript, and whether that symmetry can be removed by a choice of representative, and with what consequences, is not settled here. Separately, the pairing built on the algebra's real structure $\flat = -{}^{*}$, which is $\mathbb{C}$-antilinear and order-reversing, is not the Dirac mass; whether it is a physical Majorana-type coupling or the real-form expression of an ordinary Dirac mass remains open. That question is carried by *The Dirac Equation in Biquaternionic Form*, whose open question 1 asks what the real structure means for the electroweak interaction and for the distinction between the neutrino and the charged fermions, and by *The Neutrino and Majorana Fermions in Biquaternionic Form*, where the Majorana-versus-Dirac reading belongs and where its consequences for fermion-number violation are examined.

6. **The local complex structure and the connection.** The framework already makes the complex structure local — the speed of light $c = 1/\sqrt{\epsilon\mu}$ varies with the medium, and so does the $i r'_t$ structure. Is that local *frame* related to the local *phase* of the minimal coupling? Both are "local structures" in the same algebra, but no relation between them is established here, and the suggestion is recorded only as a question.

7. **Empirical content.** As everywhere in the framework, the unresolved question is whether any of this yields a prediction distinguishing it from standard connection theory. The minimal coupling as presented is a reformulation; the framework-level question of empirical contact remains open.
## The Legacy Pauli Gamma Formulation

The Pauli and gamma formulation is legacy: the reasons are explained in the article *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. The generators carry no frame label: $\gamma_{\imath}$ is one set of matrices, and the frame is named on the coordinate.

The gammas are a frame of $\mathrm{Cl}_{1,3}(\mathbb{C})=M_4(\mathbb{C})$, not a different algebra. They are the only place in the article where a $\gamma$ symbol is used.

$$
\gamma_0=iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x},\quad \gamma_1=iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y},\quad \gamma_2=iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y},\quad \gamma_3=iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y},\quad \gamma_5=-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z} .
$$

The same in the axis-free display:

$$
\gamma_0=iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x},\quad \gamma_1=iL_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y},\quad \gamma_2=iL_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y},\quad \gamma_3=iL_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y},\quad \gamma_5=-iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z} .
$$

The factors of $i$ are reduced before the squares are read, $i^2=-1$:

$$
\gamma_0^2=i^2L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x^2}=(-1)(+1)(-1)I_4=I_4,\qquad
\gamma_{\imath}^2=i^2L_{\mathrm{pau},\vec e_k^2}R_{\mathrm{pau},\vec e_y^2}=(-1)(-1)(-1)I_4=-I_4,
$$

In the axis-free display:

$$
\gamma_0^2=i^2L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x^2}=(-1)(+1)(-1)I_4=I_4,\qquad
\gamma_{\imath}^2=i^2L_{\mathrm{axf},\vec e_k^2}R_{\mathrm{axf},\vec e_y^2}=(-1)(-1)(-1)I_4=-I_4,
$$

so the frame carries the Lorentzian sign pattern. With ${\imath},\jmath\in\{0,1,2,3\}$ in this section only, the five basis operators satisfy

$$
\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4,\qquad \varepsilon_{\mathrm{sgn}}=(1,-1,-1,-1),\qquad
\{\gamma_{\imath},\gamma_5\}=0,\qquad
\gamma_5^2=I_4,\qquad
\gamma_5=i\gamma_0\gamma_1\gamma_2\gamma_3 .
$$

The last identity fixes the sign: $\gamma_0\gamma_1\gamma_2\gamma_3=-i\gamma_5$, so the product of the four generator basis operators is the chirality basis operator up to the central factor.

$\gamma_5$ is the chirality basis operator $\xi=-iR_{\mathrm{pau},\vec e_z}$ used in the body, since $L_{\mathrm{pau},e_t}=I$. The central grading $\xi_{\mathrm{ad}}=i\tilde{Ζ}_{\mathrm{ad}}$, with $\tilde{Ζ}_{\mathrm{ad}}$ the adjoined central root of $-e_t$ so that $\tilde{Ζ}_{\mathrm{ad}}^2=-e_t$ and $\xi_{\mathrm{ad}}^2=e_t$, is a different object: being central it is the difference of the two central idempotents of the complexified algebra, and $\gamma_5$ is its representative on the Dirac module.

The correspondence with the matrix algebra is complex-linear. Over $\mathbb{R}$ the products of the four generator basis operators, with real coefficients, span $\mathrm{Cl}_{1,3}(\mathbb{R})\cong M_2(\mathbb{H})$, and the basis operators $L_aR_b$ with $a,b$ in the real quaternion algebra span $\mathrm{Cl}_{3,1}(\mathbb{R})\cong M_4(\mathbb{R})$; with biquaternion parameters the basis operators span all of $\mathrm{Cl}_{1,3}(\mathbb{C})\cong M_4(\mathbb{C})$.

**The display.** Every array printed in this section is given twice: in the Peirce display first, labelled $\mathrm{pau}$, whose arrays are the ones the literature prints, and in the axis-free display after it, labelled $\mathrm{axf}$, which is the display of the body and of the corpus. The two are carried into one another by $L_{\mathrm{axf},e_{\imath}}=C_{\Pi}L_{\mathrm{pau},e_{\imath}}C_{\Pi}^{-1}$, and a conjugation by $C_{\Pi}$ changes no product, no anticommutator, no trace and no determinant, so every identity of the section holds in both. An array is a statement about one display; a basis operator named in the running text keeps the Peirce label, and its axis-free array is the conjugate. The label names the array and not the operator.

## Summary

The minimal coupling in biquaternionic form begins with the **centre** of the biquaternion algebra. The centre is the complex scalar subspace $\mathbb{B}_{C}$, whose $*$-unitary part is $\mathrm{U}(1)$. A constant central phase $\tilde{Ξ} \mapsto \digamma_{\mathrm{cph}}\tilde{Ξ}$ is a symmetry of the one-sided chiral pair, massive or massless, because a central constant passes through the gradient and through the linear mass term.

Making the phase local, $\digamma_{\mathrm{cph}} = \exp(i\theta_{\mathrm{cph}}\tilde{Q})$, adds the term $i\kappa\digamma_{\mathrm{cph}}(\tilde\nabla_\Phi\Gamma)\tilde{Ξ}$, and cancelling it forces a connection $\tilde{A}_{\Phi}$ with the transformation law

$$
\boxed{\;\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma\;},
$$

which is exactly the local transformation of the biquaternionic Maxwell article, together with a covariant derivative

$$
\boxed{\;D\tilde{Ξ} = \tilde\nabla_\Phi\tilde{Ξ} +i\kappa\tilde{A}_{\Phi}\tilde{Ξ}, \qquad D_{\imath} = \partial/\partial R_{\imath} +i\kappa A_{\imath}\;},
$$

under which $D\tilde{Ξ}$ transforms by the phase factor. The connection is a material-sector object: a real phase function keeps $\tilde{A}_{\Phi} \in \mathbb{B}_{\Phi}$.

The field strength is the vector part of $(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$, with the scalar part $S = \mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$ as its pure gradient scalar part, and it satisfies the exact **curvature identity**

$$
\tilde{F} = \mathrm{Vect}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}\right) = \frac{1}{2}\sum_{\imath,\jmath}F_{\imath\jmath}\,\bar{e}_{\imath} e_{\jmath},
$$

the six real components of the curvature 2-form sitting in the vector part of the algebra, and the **commutator identity**

$$
[D_{\imath}, D_{\jmath}] =i\kappa F_{\imath\jmath}, \qquad \tilde{F} =\frac{1}{2i\kappa}\sum_{\imath,\jmath}[D_{\imath}, D_{\jmath}]\,\bar{e}_{\imath} e_{\jmath} .
$$

Because $\tilde{F}$ is constructed from $\tilde{A}_{\Phi}$, the homogeneous Maxwell equations are an identity — the Bianchi identity of the connection — not equations of motion.

The result connects directly to the two parents. The Maxwell field is the connection of the central phase, and its single equation $\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi}$ is the sourced curvature equation; the redundancy derived here is the one that *Canonical Quantization of the Biquaternion Maxwell Field* finds the algebra unable to remove. The algebra supplies a canonical abelian symmetry group, a six-dimensional home for the curvature, and preservation of the material sector; it does not supply the coupling constant, a principle that fixes the representative, or a derivation of the geometric interpretation, which is interpretation.

What the transformation leaves is the polar form's statement about what is physical: writing $\tilde\Xi=\varrho\exp(i\theta_{\mathrm{cph}})\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, the local transformation moves the phase and the potential and fixes everything else, the covariant wavevector $\tilde\nabla_\Phi\theta_{\mathrm{cph}}+\kappa\tilde A_\Phi$ is invariant because the two shifts cancel, and the curvature is the invariant of the invariant. **The three frame factors are exactly the invariant part of the decomposition and the phase is exactly the representative-dependent part** — and because the connection is central it cannot reach the rotor's bracket, so the spin's transport stays free and Larmor precession is not a rotor equation in this chart.

Two gaps are left visible. The non-abelian extension needs the algebra's non-commutativity, which is present, but also a reality condition selecting a compact algebra, which is not derived. And the mass term, being linear in the one-sided pair, preserves the continuous phase symmetry, so the minimal coupling as derived applies to the massive sector as well; what the mass breaks is the axial symmetry between the two parts named by the subscript, and whether that can be removed by a choice of representative is left open. The breaking is visible in the current: $j_{5\imath}=\bar{\tilde{Ξ}}\,(e_{\imath}\tilde{Ξ}\vec e_z\vec e_{\tau(\imath)})$ has divergence $2m\,\bar{\tilde{Ξ}}\,\tilde{Ξ}\,\vec e_z$, which is the mass times a non-zero bilinear. The two-sided form of the same mass is recorded only for the chirality link: its mass term is a multiplication on the right with a conjugation, and the pair is the representation on which the phase acts linearly.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra of *Algebra and Element Conventions*, the carrier of every element of this article |
| $e_t, \vec e_x, \vec e_y, \vec e_z$ | the units of the algebra; $e_t$ is the unit, $\vec e_{\imath}^2 = -\vec e_t$ |
| $i$ | the scalar imaginary, $i^2 = -1$ |
| $\tilde Q$ | a generic element of $\mathbb{B}$ |
| $\tilde{Ξ}, \tilde{Ξ}$ | biquaternion-valued fields: the Dirac pair and the complex scalar |
| $\tilde{Ξ}_{L}, \tilde{Ξ}_{R}$ | the two elements of the Dirac pair; $L$ and $R$ are the two parts named by the subscript |
| $\tilde{Ξ} \mapsto -i\tilde{Ξ}\vec e_z$ | the chirality basis operator written as an action; applied twice it returns the element unchanged |
| $\bar{\tilde{Ξ}} = \tilde{Ξ}^*i\vec e_x$ | the Dirac adjoint, a pairing of two states and not an action on one |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | the material and informational sectors |
| $\mathbb{B}_{C}$ | the complex scalar subspace, the centre of the algebra |
| $\tilde\nabla_\Phi$, $(\tilde\nabla_\Phi)^{\natural}$, $\Box_\Phi$ | the biquaternionic gradient, its quaternion conjugate, the d'Alembertian |
| $\bar e_{\imath}$ | the conjugate basis, $\bar e_t = e_t$ and $\bar e_{\imath} = -\vec e_{\imath}$ |
| $\digamma_{\mathrm{cph}} = \exp(i\theta_{\mathrm{cph}})$ | the local central phase; $\Gamma$ a real scalar |
| $\kappa$ | the coupling constant (charge), not fixed by the algebra |
| $\tilde{A}_{\Phi} = \sum_{\imath} A_{\imath} e_{\imath}$ | the connection, the potential biquaternion of $\mathbb{B}_{\Phi}$ |
| $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ | the local transformation of the connection |
| $D\tilde{Ξ} = \tilde\nabla_\Phi\tilde{Ξ} +i\kappa\tilde{A}_{\Phi}\tilde{Ξ}$ | the covariant derivative, written as an action |
| $D_{\imath} = \partial/\partial R_{\imath} +i\kappa A_{\imath}$ | its components |
| $S = \mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$, $S_2 = S - \Box_\Phi\Gamma$ | the scalar part; Lorenz fixing condition $S = 0$ |
| $\tilde{F} = \mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$ | the field strength, the curvature |
| $F_{\imath\jmath} = \partial/\partial R_{\imath} A_{\jmath} - \partial/\partial R_{\jmath} A_{\imath}$ | the abelian curvature components |
| $\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}$ | the one-sided chiral pair; the mass is linear in the field |
| $(\tilde\nabla_\Phi)^{\natural}F = -im\bar F\vec e_z$ | the two-sided Dirac equation; $\bar F$ the coefficient conjugate, the mass term antilinear |
| $F$ | the field of the two-sided equation, not the field strength $\tilde F$ |
| $j_{5\imath} = \bar{\tilde{Ξ}}(e_{\imath}\tilde{Ξ}\vec e_z\vec e_{\tau(\imath)})$ | the axial current; $\tau(t) = x$, $\tau(k) = y$; its divergence is the plain sum |
| $\tilde J_{\Phi} = ic\rho\,e_t + \vec J$ | the four-current; the source of the Maxwell equation is $Z\,\tilde J_{\Phi}$ |
| $\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi}$ | the biquaternionic Maxwell equation |
| $c = 1/\sqrt{\epsilon\mu}$ | the speed of light in the medium |

## Further Reading

- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- Hermann Weyl, "Elektron und Gravitation," *Zeitschrift für Physik* **56** (1929) 330–352, for the origin of the minimal coupling and the local phase.
- Chen-Ning Yang and Robert L. Mills, "Conservation of Isotopic Spin and Isotopic Gauge Invariance," *Physical Review* **96** (1954) 191–195, for the non-abelian extension.
- P. A. M. Dirac, *Lectures on Quantum Mechanics* (Yeshiva University, 1964), for first-class constraints and the Hamiltonian form of connection theories.
- L. D. Faddeev and A. A. Slavnov, *Gauge Fields: Introduction to Quantum Theory* (Benjamin/Cummings, 1980), for the covariant quantization of connections.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), and S. Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the standard treatment of abelian and Yang–Mills theory.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the identification of the biquaternion algebra with the even part of the real Clifford algebra $\mathrm{Cl}_{1,3}(\mathbb{R})$ and the bivector structure of 2-forms.
- V. V. Kravchenko, *Applied Quaternionic Analysis*, Research and Exposition in Mathematics 28 (Heldermann, 2003), for the two-sided quaternionic Dirac equation set beside the one-sided chiral pair in §*The Mass Term and the Axial Symmetry*.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the gauge-theoretic interpretation of the connection and curvature in geometric algebra.
- F. Strocchi, *An Introduction to the Non-Perturbative Foundations of Quantum Field Theory* (Oxford, 2013), for the constraint and structure analysis behind the first-class count.
- L. A. Alexeyeva, "Maxwell Equations, Their Hamiltonian and Biquaternionic Forms and Properties of Their Solutions" (2016), for the biquaternionic Maxwell equation and the operator factorization used here.
- J. Fredsted, "Spinor fields without Lorentz frames in curved spacetime using complexified quaternions," arXiv:0811.1357v4 [math-ph] (2009), for the external construction recorded in *An External Construction That Gets a Local U(1) Without Frames*: a coordinate-covariant, vierbein-free formalism in which the imaginary-scalar part of a single algebra-valued connection is a local $\mathrm{U}(1)$, and the local Lorentz and local $\mathrm{U}(1)$ symmetries are two cases of one transformation law. Cited as an external claim; the corpus does not adopt it.
- Companion articles: [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html); [Canonical Quantization of the Biquaternion Maxwell Field](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html); [The Dirac Equation in Biquaternionic Form](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-dirac-equation-in-biquaternionic-form.html); [The Dirac–Hestenes Equation and Spacetime Algebra in Biquaternionic Form](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-dirac-equation-in-biquaternionic-form.html); [Parra's Four Options of the Dirac Equation and the Discrete Symmetries](the-free-components-maxwell-proca-dirac-and-klein-gordon.html); [Four-Vectors and the Interval](four-vectors-and-the-interval.html); [States, Observables and the Born Weight](states-observables-and-the-born-weight.html).
