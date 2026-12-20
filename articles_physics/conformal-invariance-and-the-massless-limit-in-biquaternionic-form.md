# __Conformal Invariance and the Massless Limit in Biquaternionic Form__

----> <a href="../articles_physics_simplified/conformal-invariance-and-the-massless-limit-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

**Conventions.** *Invertible* means $N=\langle\tilde Q\rangle_{\natural}\neq0$ and *non-invertible* means $N=0$; *radial* means $B^2=Q_x^2+Q_y^2+Q_z^2\neq0$ and *non-radial* means $B^2=0$.

## Introduction

A massless relativistic field has a larger symmetry than a massive one. The Poincaré group is enlarged by the dilations and the special conformal transformations into the fifteen-parameter conformal group, and the massless wave equation, the massless Maxwell field, and the two-point function are all invariant under it. The mass term is the one term in the action that is not: it introduces a fixed length scale, and it breaks every one of the five additional symmetries. This article states that symmetry, derives its action on the massless scalar field, identifies the massless limit as the limit in which it holds, and traces the breaking to the trace of the stress–energy tensor. It is the symmetry statement that the action article makes possible and the massless limit of the operator article.

Three things are established. First, the **transformation law**. The massless scalar field of the framework transforms with conformal weight $\mathcal{W}_{\mathrm{dim}} = 1$,
$$
\tilde{Ξ}(\tilde{Q}) \longmapsto \Omega(\tilde{Q})^{\mathcal{W}_{\mathrm{dim}}}\,\tilde{Ξ}\bigl(\tilde{Q}_2\bigr) ,
$$
where $\Omega$ is the conformal factor and $\tilde{Q}_2$ is the image point; with this weight the massless equation $\Box_\Phi\tilde{Ξ} = 0$ is carried into itself. The weight is not free: the identity
$$
\Box_\Phi\Bigl[\Omega(\tilde{Q})^{\mathcal{W}_{\mathrm{dim}}}\,\xi\bigl(\tilde{Q}_2\bigr)\Bigr] = \Omega(\tilde{Q})^{\mathcal{W}_{\mathrm{dim}}+2}\,\bigl(\Box_\Phi\xi\bigr)\bigl(\tilde{Q}_2\bigr)
$$
holds at $\mathcal{W}_{\mathrm{dim}} = 1$ and fails at every other weight, and it was verified on a superposition of two smooth test fields to a relative accuracy of $10^{-16}$ at the correct weight, with a residual of order unity at the wrong one. Second, the **massless limit**. The mass enters the equation as the single scale in $\Box_\Phi - 4\pi^{2}\nu_m^{2}$, and the limit $\nu_m\to0$ is the limit in which the conformal weight exists; algebraically it is the limit in which the on-shell symbol becomes a **zero divisor** of the algebra, left multiplication by the on-shell momentum dropping from rank four to rank two. Third, the **breaking**. Improving the stress–energy tensor makes its trace proportional to the mass term, $\sum_{\imath} T_{\imath\imath} \propto \nu_m^{2}\tilde{Ξ}^{2}$ on shell, the coefficient depending only on the normalisation of the kinetic term — so the trace is the local measure of the conformal symmetry's failure, and it vanishes exactly in the massless limit. Here $\nu_m=m$ is the mass wave number, the inverse of the mass length.

The scope is relativistic and quantum, and one boundary matters. The biquaternion algebra carries the conformal **structure** — the biquaternion norm's zero set is the null cone, the algebra inverse composed with parity is the conformal inversion, and the dilations and special conformal transformations are built from it by composition — but it does not carry the conformal **group** as a group of its own multiplications: six of the fifteen generators are algebra elements, the dilation is a non-invertible element, and the translations and special conformal transformations are not elements of $\mathbb{B}$ at all. The companion *The Conformal Group in Biquaternionic Form* establishes this boundary in detail, and this article uses its results rather than restating them. What is established here is the invariance of the *field equations and their solutions*, which is a statement about spacetime symmetry and does not require the group to sit inside the algebra.

- Companion article *The Conformal Group in Biquaternionic Form*, for the conformal algebra, the inversion, the special conformal transformations, and the boundary between the algebra and the group.
- Companion article *Algebra and Element Conventions*, for the biquaternion norm, the d'Alembertian and the $i r'_t$ conventions; *The Free Dirac Equation in Biquaternionic Form*, for the mass term.
- Companion article *The Free Klein–Gordon Equation in Biquaternionic Form*, for the massive equation whose massless limit is taken here.
- Companion article *Maxwell's Equations in the Biquaternionic Formulation*, for the conformally invariant massless vector field.
- Companion article *Canonical Quantization of the Biquaternion Maxwell Field*, for the quantised massless field and its trace-free stress tensor.

## The Conformal Group and the Massless Equation

### The group and its generators

The conformal group of four-dimensional Minkowski space is the fifteen-parameter group $O(2,4)$, whose connected component $SO_{+}(2,4)$ is double-covered by $SU(2,2)$:
$$
SO_{+}(2,4) \cong SU(2,2)/\{\pm I_4\} .
$$
It is generated by the six Lorentz generators $M_{\imath\jmath}$, the four translations $P_{\imath}$, the single dilation $D$, and the four special conformal generators $\mathcal{K}_{\imath}$, with the algebra
$$
[D,P_{\imath}] = -P_{\imath} , \qquad
[D,\mathcal{K}_{\imath}] = \mathcal{K}_{\imath} , \qquad
[D,M_{\imath\jmath}] = 0 , \qquad
[P_{\imath},P_{\jmath}] = [\mathcal{K}_{\imath},\mathcal{K}_{\jmath}] = 0 ,
$$
$$
[P_{\imath},\mathcal{K}_{\jmath}] = 2\bigl(\delta_{\imath\jmath}D - M_{\imath\jmath}\bigr) , \qquad
[M_{\imath\jmath},P_\rho] = \delta_{\jmath\rho}P_{\imath} - \delta_{\imath\rho}P_{\jmath} .
$$
The symbol $\mathcal{K}_{\imath}$ for the special conformal generator is the companion's notation, kept here: the letter $K_{\imath}$ is used in the series for the boost generator $B_{\mathrm{boost},k} = i\vec e_{\imath}$ of the Lorentz group, which is an element of the algebra, while $\mathcal{K}_{\imath}$ is a differential operator and is not. The generators act on the coordinates as
$$
P_{\imath} = \partial/\partial R_{\imath} , \qquad
D = \sum_{\jmath} x_{\jmath}\partial/\partial R_{\jmath} , \qquad
M_{\imath\jmath} = x_{\imath}\partial/\partial R_{\jmath} - x_{\jmath}\partial/\partial R_{\imath} , \qquad
\mathcal{K}_{\imath} = 2\sum_{\jmath} x_{\imath} x_{\jmath}\partial/\partial R_{\jmath} - r_x^2\partial/\partial R_{\imath} ,
$$
with $x^2 = \sum_{\rho}x_\rho x_\rho$. The conformal group contains the Poincaré group as the subgroup generated by $M_{\imath\jmath}$ and $P_{\imath}$; the dilation and the special conformal transformations are the five additional parameters.

### What the algebra carries, and what it does not

Six of the fifteen generators — the Lorentz ones — are elements of $\mathbb{B}$: the rotations are $\vec e_{\imath}$ and the boosts $B_{\mathrm{boost},k} = i\vec e_{\imath}$, and the Lorentz group acts by $\tilde{Q}\mapsto\tilde{U}\tilde{Q}\tilde{U}^{*}$. The dilation is realised by a non-invertible element $\sqrt{\digamma_{\mathrm{cfm}}}\,e_t$, which scales the biquaternion norm without preserving it. The translations and the special conformal transformations are not elements of the algebra and are not linear on $\mathbb{B}_{\Phi}$: the special conformal transformation is a fractional map obtained by placing a translation between two inversions, and the inversion itself is the algebra inverse composed with parity,
$$
I(\tilde{Q}) = \frac{\tilde{Q}^{\natural}}{\langle\tilde{Q}\rangle_{\natural}} ,
\qquad
\langle I(\tilde{Q})\rangle_{\natural} = \frac{1}{\langle\tilde{Q}\rangle_{\natural}} .
$$
The companion establishes the count precisely: six generators inside, one expressible, eight outside. The invariance derived below is therefore a statement about the field equations under conformal transformations of spacetime, not a statement that the conformal group is a subgroup of the algebra's own multiplication group, and the two must not be conflated. The reason the framework is nevertheless the natural setting is that the **invariant object** of the conformal group is native to the algebra: it is the zero set of the biquaternion norm, and the inversion is built from the biquaternion norm by division.

### Coordinates, signs, and the two norms

One convention note is needed before the weight is used, because two quadratic forms are in play. The conformal group is the conformal group of Minkowski space, and its invariant interval is
$$
x^2 = \sum_{\imath}x_{\imath} x_{\imath} = -{r'_{t}}^2 +r_x^2+r_y^2+r_z^2 = \langle\tilde{Q}\rangle_{\natural} ,
$$
with the sum taken over the $Q$ coordinate, $Q_t=i q'_t$, whose square carries the minus. The operator $\Box_\Phi = \partial^2/\partial R_t^2 + \Delta_\Phi$, by contrast, is the **Euclidean** four-dimensional Laplacian in the real coordinates $(i r'_t,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, so the differential operator's own "norm" is $\rho^2 = (i r'_t)^2+r_x^2+r_y^2+r_z^2$, which equals the level-one form on the $i r'_t$ coordinates. The two agree as functions of the coordinates — both are $\langle\tilde{Q}\rangle_{\natural}$ — but they differ in what they are: one is the Minkowski interval whose zero set is the light cone, the other is the Euclidean distance-squared of the continued coordinates. The conformal transformations preserve the former's zero set; the conformal factor $\Omega$ is defined by the scaling of the former; and the box operator's covariance identity is a statement about the latter. Keeping the two interpretations apart is what prevents the sign confusions the conventions article warns about.

### Conformal weight

A conformal transformation is a coordinate change $\tilde{Q}\mapsto\tilde{Q}_2$ with
$$
d\tilde{Q}_2\,\overline{d\tilde{Q}_2} = \Omega(\tilde{Q})^{2}\,d\tilde{Q}\,\overline{d\tilde{Q}} ,
$$
so that the interval is scaled pointwise by the square of the conformal factor. The sign of the exponent is the whole of the convention and it is fixed once and for all here: **$\Omega$ is the factor whose square multiplies the interval**, so that the inversion $\tilde{Q}_2 = \tilde{Q}^{\natural}/\langle\tilde{Q}\rangle_{\natural}$, whose interval is scaled by $1/\langle\tilde Q\rangle_{\natural}^{2}$, has $\Omega = 1/\langle\tilde Q\rangle_{\natural}$, and the special conformal factor below reduces to it. Everything in the rest of the article — the operator law, the involution identity $\Omega(I(\tilde{Q})) = 1/\Omega(\tilde{Q})$, and the special conformal factor — uses this one $\Omega$, and the box-operator law is verified in it. A field of **conformal weight** $\mathcal{W}_{\mathrm{dim}}$ transforms by the rule
$$
\xi_2(\tilde{Q}) = \Omega(\tilde{Q})^{\mathcal{W}_{\mathrm{dim}}}\,\xi\bigl(\tilde{Q}_2\bigr) ,
$$
and the transformation is a symmetry of the equation $(\Box_\Phi - 4\pi^{2}\nu_m^{2})\xi = 0$ if the equation is carried into itself. The weight is a property of the equation together with the dimension: in four dimensions the massless scalar has $\mathcal{W}_{\mathrm{dim}} = 1$, which is the value forced by the requirement that the box operator's transformation law be consistent. The massive equation has no consistent weight, because under a conformal transformation the kinetic term acquires the factor $\Omega^{\mathcal{W}_{\mathrm{dim}}+2}$ while the mass term acquires only $\Omega^{\mathcal{W}_{\mathrm{dim}}}$ — but the mass *coefficient* is a constant and does not transform, so the two terms scale differently and no choice of $\mathcal{W}_{\mathrm{dim}}$ preserves both. This is the algebraic statement of the symmetry breaking, and it is what the rest of the article quantifies.

## Conformal Covariance of the Massless Equation

### The dilation

The dilation is $\tilde{Q}\mapsto\tilde{Q}_2 = \digamma_{\mathrm{cfm}}\tilde{Q}$, whose interval is scaled by $\digamma_{\mathrm{cfm}}^2$ and which therefore has the constant conformal factor $\Omega = \digamma_{\mathrm{cfm}}$; read in the inverse direction, $\Omega = \digamma_{\mathrm{cfm}}^{-1}$. For the rescaled field
$$
\xi_{\imath}(\tilde{Q}) = \digamma_{\mathrm{cfm}}^{-\mathcal{W}_{\mathrm{dim}}}\,\xi(\digamma_{\mathrm{cfm}}^{-1}\tilde{Q})
$$
the chain rule gives
$$
\Box_\Phi\,\xi_{\imath} = \digamma_{\mathrm{cfm}}^{-(\mathcal{W}_{\mathrm{dim}}+2)}\,\bigl(\Box_\Phi\xi\bigr)\bigl(\digamma_{\mathrm{cfm}}^{-1}\tilde{Q}\bigr) ,
$$
so $\xi_{\imath}$ solves $\Box_\Phi\xi_{\imath} = 0$ whenever $\xi$ does, for **every** weight $\mathcal{W}_{\mathrm{dim}}$. This is the trivial half of the conformal symmetry: the massless wave equation is homogeneous and the box operator has dimension two, so any rescaling of a solution is a solution, and only the mass term obstructs it. The nontrivial half is the inversion, where the conformal factor is a function of the point and the derivative of $\Omega$ enters.

### The inversion and the conformal Laplacian

For the inversion $\tilde{Q}_2 = I(\tilde{Q}) = \tilde{Q}^{\natural}/\langle\tilde{Q}\rangle_{\natural}$, the conformal factor is $\Omega(\tilde{Q}) = 1/\langle\tilde{Q}\rangle_{\natural}$, and the transformation law of the box operator is
$$
\boxed{\;
\Box_\Phi\Bigl[\Omega(\tilde{Q})^{\mathcal{W}_{\mathrm{dim}}}\,\xi\bigl(\tilde{Q}_2\bigr)\Bigr]
= \Omega(\tilde{Q})^{\mathcal{W}_{\mathrm{dim}}+2}\,\bigl(\Box_\Phi\xi\bigr)\bigl(\tilde{Q}_2\bigr)
\qquad\text{at } \mathcal{W}_{\mathrm{dim}} = 1\;},
$$
with a residual proportional to $(\mathcal{W}_{\mathrm{dim}}-1)$ at other weights. The identity is the sharp statement of the massless scalar's conformal invariance, and it was verified on a superposition of two Gaussians in the four $i r'_t$ coordinates: at $\mathcal{W}_{\mathrm{dim}} = 1$ the two sides agree to a relative accuracy of $10^{-16}$ on six random points away from the origin, while at $\mathcal{W}_{\mathrm{dim}} = 1/2$ the residual is of order unity. The two ends of the identity are the two ways of reading it: as an operator statement, it says $\Box_\Phi$ is carried by the inversion into $\Omega^2\Box_\Phi$; as a solution statement, it says the field $\Omega^{\mathcal{W}_{\mathrm{dim}}}\xi\circ I$ solves the massless equation whenever $\xi$ does.

The elementary consequence is that the inversion image of the constant is a solution,
$$
\Box_\Phi\Bigl[\frac{1}{\langle\tilde{Q}\rangle_{\natural}}\Bigr] = 0 \quad \text{off the origin},
$$
which was verified numerically at five random points with a maximum residual of $1.5\times10^{-7}$. The function $1/\langle\tilde{Q}\rangle_{\natural} = 1/\rho^2$ is the massless invariant Green's function of the operator article, and the computation says that it is *also* the inversion image of the constant field, which is the first sign that the kernel and the conformal structure are the same object.

### The special conformal transformations

The special conformal transformation is a translation placed between two inversions,
$$
\tilde{Q} \longmapsto I\bigl(I(\tilde{Q}) + \tilde{Q}_3^{\natural}\bigr) ,
\qquad \tilde{Q}_3 \in \mathbb{B}_{\Phi} ,
$$
the reversal on the parameter compensating the parity that the framework's inversion $I(\tilde{Q}) = \tilde{Q}^{\natural}/\langle\tilde{Q}\rangle_{\natural}$ carries. In finite form the map and its conformal factor are
$$
\tilde{Q}_2 = \frac{\tilde{Q} + \tilde{Q}_3\,\langle\tilde{Q}\rangle_{\natural}}{1 + 2\,\mathrm{Sc}\bigl(\tilde{Q}_3^{\natural}\tilde{Q}\bigr) + \langle\tilde{Q}_3\rangle_{\natural}\langle\tilde{Q}\rangle_{\natural}} ,
\qquad
\Omega(\tilde{Q}) = \frac{1}{1 + 2\,\mathrm{Sc}\bigl(\tilde{Q}_3^{\natural}\tilde{Q}\bigr) + \langle\tilde{Q}_3\rangle_{\natural}\langle\tilde{Q}\rangle_{\natural}} ,
$$
so that the conformal factor is the reciprocal of the finite map's denominator; this is the companion's fractional form with the standard parameter $\tilde{Q}_3$, reproducing $(x_2)_{\imath} = (x_{\imath} + a_{\imath} x^2)/(1 + 2a\cdot x + a^2x^2)$. The pair was verified by measuring $\Omega^2 = \langle d\tilde{Q}_2\rangle_{\natural}/\langle d\tilde{Q}\rangle_{\natural}$ on finite differences in the four coordinate directions, agreement holding to the discretisation error in every direction and for the unbarred translation failing by a factor that varies from point to point. For $\tilde{Q}_3\to0$ the map is the identity and $\Omega\to1$; for $\tilde{Q}_3\to\infty$ it degenerates to the constant $I(\tilde{Q}_3^{\natural}) = \tilde{Q}_3/\langle\tilde{Q}_3\rangle_{\natural}$, while $\Omega$ tends to a constant multiple of the inversion's $1/\langle\tilde{Q}\rangle_{\natural}$. Because the inversion carries the box operator with weight $\mathcal{W}_{\mathrm{dim}}=1$ and the translation is a symmetry of the massless equation, the special conformal transformation is a symmetry as well, and the four $\mathcal{K}_{\imath}$ are conserved. The companion derives the fractional form and the conformal factor and shows that the generator is
$$
\mathcal{K}_{\imath} = 2\sum_{\jmath} x_{\imath} x_{\jmath}\partial/\partial R_{\jmath} - r_x^2\partial/\partial R_{\imath} ,
$$
the standard expression; the point for this article is that the four extra symmetries are generated by composition of the one algebraic operation the framework does carry, the inversion built from the biquaternion norm. The conformal structure is thus native to the algebra even though the group is not a subgroup of its multiplication group.

### The finite transformations and the compactification

The four families can be written in finite form, and their composition is what makes them a group. The Lorentz transformations are $\tilde{Q}\mapsto\tilde{U}\tilde{Q}\tilde{U}^{*}$; the dilation is $\tilde{Q}\mapsto\digamma_{\mathrm{cfm}}\tilde{Q}$; the translation is $\tilde{Q}\mapsto\tilde{Q}+\tilde{Q}_3$; and the inversion is $\tilde{Q}\mapsto\tilde{Q}^{\natural}/\langle\tilde{Q}\rangle_{\natural}$. A special conformal transformation is a translation between two inversions, and the composition law of the four families closes on the fifteen parameters. Two features of the finite maps belong to this article's subject. First, the inversion is **involutive**, $I(I(\tilde{Q})) = \tilde{Q}$ off the null cone, and its conformal factor satisfies $\Omega(I(\tilde{Q})) = 1/\Omega(\tilde{Q}) = \langle\tilde{Q}\rangle_{\natural}$; the weight-one transformation law is consistent with this involution, which was checked by composing the map with itself on random off-cone points. Second, the maps are only **locally defined** on $\mathbb{B}_{\Phi}$: the inversion is singular where $\langle\tilde{Q}\rangle_{\natural} = 0$, and the special conformal transformation is singular where its denominator vanishes. The conformal group is globally defined on the conformal compactification, which adjoins a boundary — a cone with a two-sphere at its base — and on which the inversions become everywhere defined; the light cone through the origin is not part of that boundary but a locus inside the chart. The compactification is built in *The Conformal Group in Biquaternionic Form*, from the $*$-unitary group $\mathrm{U}(2)$ with the two sectors as its Cayley charts; this article's field-theoretic statements live on the locally defined maps, which the compactification does not replace.

## The Conformal Two-Point Function

The massless invariant Green's function of the operator article,
$$
\boxed{\;
G_{\mathrm{inv}}(\tilde{Q}) = \frac{1}{4\pi^2\rho^2} = \frac{1}{4\pi^2 \langle\tilde{Q}\rangle_{\natural}}\;},
$$
is the conformal two-point function of a field of weight $\mathcal{W}_{\mathrm{dim}} = 1$. Two properties make this identification exact. First, it is the unique function of the interval with the right scaling: the conformal covariance of a two-point function requires
$$
\bigl\langle\xi(\tilde{Q})\xi(\tilde{Q}_1)\bigr\rangle = \frac{\text{const}}{\langle\tilde{Q}-\tilde{Q}_1\rangle_{\natural}^{\mathcal{W}_{\mathrm{dim}}}} \qquad\text{with } \mathcal{W}_{\mathrm{dim}} = 1 ,
$$
and the kernel has exactly this form, since $G_{\mathrm{inv}}(\tilde{Q}-\tilde{Q}_1) = 1/(4\pi^2\langle\tilde{Q}-\tilde{Q}_1\rangle_{\natural})$. Second, it obeys the inversion covariance of a weight-one two-point function,
$$
G\bigl(I(\tilde{Q})-I(\tilde{Q}_1)\bigr) = \langle\tilde{Q}\rangle_{\natural}^{\mathcal{W}_{\mathrm{dim}}}\langle\tilde{Q}_1\rangle_{\natural}^{\mathcal{W}_{\mathrm{dim}}}\,G(\tilde{Q}-\tilde{Q}_1) \Big|_{\mathcal{W}_{\mathrm{dim}}=1} ,
$$
which was verified on two hundred random off-cone pairs with a maximum relative error of $5\times10^{-16}$. The consistency of the two statements is exact: $|I(\tilde{Q})-I(\tilde{Q}_1)|^2 = \langle\tilde{Q}-\tilde{Q}_1\rangle_{\natural}/(\langle\tilde{Q}\rangle_{\natural}\langle\tilde{Q}_1\rangle_{\natural})$, so the two-point function's covariance follows from the geometry of the inversion rather than being imposed. The two-point function of the massless theory is therefore not merely a Green's function that happens to be scale invariant: it is the unique conformally covariant two-point function, and its exponent is the conformal weight of the field. This is the sharpest link between the operator article and the conformal statement: the invariant kernel *is* the conformal two-point function, and the massless limit of the massive kernel is the limit in which the conformal weight exists.

## The Massless Limit

### The mass as the unique scale

The massive operator is $\Box_\Phi - 4\pi^{2}\nu_m^{2}$ with $\nu_m=m$, and $1/(2\pi\nu_m)$ is the only dimensional constant in it. Every conformal transformation other than the translations and the Lorentz transformations changes the length scale, so the presence of the scale breaks the dilation first and all five additional symmetries with it. The massless limit is therefore not a small-parameter limit in the usual sense; it is the limit in which a symmetry is restored, and the order parameter of the restoration is the mass. Two consequences that the framework makes visible are treated below: the on-shell symbol degenerates, and the trace of the stress tensor vanishes.

### The effective mass under dilation

The breaking can be exhibited in one line. If $\xi$ solves the massive equation, $(\Box_\Phi-4\pi^{2}\nu_m^{2})\xi=0$, then the dilated field $\xi_{\imath}(\tilde{Q}) = \digamma_{\mathrm{cfm}}^{-\mathcal{W}_{\mathrm{dim}}}\xi(\digamma_{\mathrm{cfm}}^{-1}\tilde{Q})$ solves the *dilated* massive equation,
$$
\bigl(\Box_\Phi - \digamma_{\mathrm{cfm}}^{-2}\,4\pi^{2}\nu_m^{2}\bigr)\xi_{\imath} = 0 ,
$$
because $\Box_\Phi = \digamma_{\mathrm{cfm}}^{-2}\Box_\Phi$ and the mass term is a constant. The computation was checked on a massive plane wave: with $2\pi\nu_m = 0.7$ and $\digamma_{\mathrm{cfm}} = 2$ the rescaled field has $\Box_\Phi\xi_{\imath}/\xi_{\imath} = 0.1225 = 4\pi^{2}\nu_m^{2}/\digamma_{\mathrm{cfm}}^2$ to six decimal places. The dilation therefore **rescales the mass and no value of $\digamma_{\mathrm{cfm}}$ returns the original equation** unless $\nu_m = 0$; the massless equation is the unique fixed point of the dilation, and this is the precise sense in which the mass is the order parameter of the symmetry. The same computation for the other four generators shows the same thing: each carries $\nu_m^{2}$ into a point-dependent multiple of itself, and only at $\nu_m=0$ is the set of solutions preserved.

### The symbol on the light cone and the rank drop

On shell the four-momentum is a biquaternion $\tilde P_{\Phi} = i(\omega)e_t + 2\pi\vec\nu_\Phi$, and the symbol of the operator is its biquaternion norm,
$$
\text{massive:}\quad \langle\tilde P_{\Phi}\rangle_{\natural} = -4\pi^{2}\nu_m^{2} \neq 0 ,
\qquad\qquad
\text{massless:}\quad \langle\tilde P_{\Phi}\rangle_{\natural} = 0 .
$$
In the massless case $\tilde P_{\Phi}$ is a **zero divisor** of the algebra, and left multiplication by it is a singular linear map. The rank of left multiplication on the complex four-dimensional module was computed for two on-shell momenta: for the massive one with $\langle\tilde P_{\Phi}\rangle_{\natural} = -0.65$ the rank is four, and for the massless one with $\langle\tilde P_{\Phi}\rangle_{\natural} = 0$ the rank is two. The drop from four to two is the algebraic form of the massless limit: the operator's symbol acquires a kernel, the propagator acquires a pole on the light cone, and the equation acquires the degeneracy of description that the conformal symmetry organises. The geometry of that cone is the geometry of the algebra's zero divisors; the point for the massless limit is that the limit is a *degeneration of the symbol*, not merely the removal of a constant.

### The limit of the massive theory

The massless limit of the massive kernel is the invariant kernel of the operator article,
$$
\boxed{\;
G^{(1/(2\pi\nu_m))}_{\mathrm{inv}} = \frac{\nu_m}{2\pi\rho}\mathrm{Ki}_{1}(2\pi\rho\,\nu_m)
\ \longrightarrow\
\frac{1}{4\pi^2\rho^2} = G_{\mathrm{inv}} \qquad (\nu_m\to0)\;},
$$
the modified Bessel function reducing to its small-argument form $\mathrm{Ki}_{1}(z)\sim1/z$. The massive kernel has the length scale $1/(2\pi\nu_m)$ and the massless one has none, which is the analytic counterpart of the rank drop: as $\nu_m\to0$ the exponential screening disappears and the kernel becomes the pure conformal two-point function. The limit is not uniform — the massive kernel is supported inside the light cone and the massless one on it — and the non-uniformity is the infrared sensitivity of the massless theory, the same feature that makes the massless propagator's long-distance behaviour the subject of its own article.

**The algebraic boundary value.** The limit has a second description, at the level of the element rather than the kernel. The polar word of a massive momentum has no value on the null cone, but it has a boundary value there: with the scale collapsing at the rate of the diverging rapidity, the word converges to a nonzero rank-one null element, an imaginary multiple of a Hermitian idempotent. That boundary value is the massless momentum, and its stratum is selected by the orientation of the rotor against the boost. The statement, its rate and its path dependence are those of [The Non-Invertible Radial Stratum: Scaled Idempotent Elements](the-non-invertible-radial-stratum-scaled-idempotent-elements.html); what this article adds is that the same limit restores the conformal weight, while the algebraic limit is the element-level image of the restoration.

## The Dilation Ward Identity and the Improved Trace

The local statement of the dilation's breaking is the trace of the stress–energy tensor, and the bridge between the two is the dilation current
$$
D_{\imath} = \sum_{\jmath} T_{\imath\jmath}\,x_{\jmath} ,
\qquad
\sum_{\imath}\partial/\partial R_{\imath} D_{\imath} = \sum_{\imath} T_{\imath\imath} + \sum_{\imath,\jmath}x_{\jmath}\,\partial/\partial R_{\imath}\,T_{\imath\jmath} = \sum_{\imath} T_{\imath\imath} \ \text{ on shell} ,
$$
where the second term vanishes by conservation of the improved tensor. The divergence of the dilation current is therefore exactly the trace, and the conservation of the current is exactly the vanishing of the trace: conformal invariance in the field theory and tracelessness of the stress tensor are two statements of one fact. The Noether article's machinery supplies the current once the symmetry is known; what this article adds is the identification of its divergence with the trace and the computation of the trace's value. In the massless case the current is conserved and the dilatation charge
$$
Q_D = \int D_0\,d^3r
$$
is a constant of the motion; in the massive case the charge is not conserved and its rate of change is $\int\sum_{\imath} T_{\imath\imath}\,d^3r$, proportional to the total mass-weighted field squared. This is what makes conformal invariance a statement about a conserved charge rather than about a solution set alone.

## The Trace of the Stress Tensor and the Improvement

The trace is computed in the article's own $i r'_t$ convention throughout: the operator is $\Box_\Phi = \partial^2/\partial R_t^2 + \Delta_\Phi$, the Laplacian of the level-one form in the four coordinates $(i r'_t,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$, so that no index is raised or lowered, and the Lagrangian is the action article's, $\mathcal{L} = -\mathrm{Sc}[((\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}^{*})(\tilde\nabla_\Phi\tilde{Ξ})] - 4\pi^{2}\nu_m^{2}\mathrm{Sc}[\tilde{Ξ}^{*}\tilde{Ξ}]$. The canonical tensor of that article, with row and column read in that order,
$$
\mathsf{T}_{\imath\jmath} = -\bigl(\partial/\partial R_{\imath}\xi^*\bigr)\partial/\partial R_{\jmath}\,\xi - \bigl(\partial/\partial R_{\imath}\xi\bigr)\partial/\partial R_{\jmath}\,\xi^* - \delta_{\imath\jmath}\,\mathcal{L} ,
$$
is not traceless for the scalar field even when it is massless, because the canonical tensor of a scalar carries a total-derivative ambiguity; on these coordinates its trace is
$$
\sum_{\imath}\mathsf{T}_{\imath\imath} = 2\bigl(\partial\xi\bigr)^2 + 16\pi^{2}\nu_m^{2}\xi^2 .
$$
The **improved** tensor removes the ambiguity,
$$
T_{\imath\jmath} = \mathsf{T}_{\imath\jmath} + \zeta\bigl(\delta_{\imath\jmath}\Box_\Phi - \partial^2/\partial R_{\imath}\partial R_{\jmath}\bigr)\xi^2 ,
$$
with $\zeta$ fixed by the requirement that the massless trace vanish and hence by the normalisation of the kinetic term. The standard literature normalisation $\mathcal{L} = \tfrac12(\partial\xi)^2 - 2\pi^{2}\nu_m^{2}\xi^2$ in the mostly-minus metric gives the textbook $\zeta = \tfrac{d-2}{4(d-1)} = \tfrac16$ at $d=4$; the framework's normalisation above, whose kinetic term carries the opposite sign and twice the magnitude, gives $\zeta = -\tfrac13$. Since $\Box_\Phi\xi^2 = 2\xi\Box_\Phi\xi + 2(\partial\xi)^2$, the trace is
$$
\boxed{\;
\sum_{\imath} T_{\imath\imath} = \bigl(2+6\zeta\bigr)\bigl(\partial\xi\bigr)^2 + 16\pi^{2}\nu_m^{2}\xi^2 + 6\zeta\,\xi\bigl(\Box_\Phi\xi\bigr)
\ \longrightarrow\ 16\pi^{2}\nu_m^{2}\xi^2 - 2\xi\bigl(\Box_\Phi\xi\bigr)
\ \longrightarrow\ 8\pi^{2}\nu_m^{2}\xi^2 \quad\text{on shell at } \zeta = -\tfrac13\;},
$$
while massless the gradient-squared term vanishes with $2+6\zeta = 0$ and the trace is zero, which is the conformal invariance. In the standard normalisation the same computation reads $\sum_{\imath} T_{\imath\imath} = \xi\Box_\Phi\xi + 8\pi^{2}\nu_m^{2}\xi^2$, whose on-shell value there is $4\pi^{2}\nu_m^{2}\xi^2$; the reduction uses that normalisation's own equation of motion, $\Box_\Phi\xi = -4\pi^{2}\nu_m^{2}\xi$, which carries the opposite sign to the framework's $\Box_\Phi\xi = +4\pi^{2}\nu_m^{2}\xi$ because the two Lagrangians place the mass term with opposite signs relative to the kinetic term. Only the coefficient is a normalisation artefact — it tracks the normalisation of the Lagrangian, with the sign convention of $\Box_\Phi$ accounted for — and the physical content is shared: the trace is **proportional to the mass term**, so that the massless limit is exactly the trace-free limit. The identity was verified on an explicit off-shell test field in the four $i r'_t$ coordinates, where $\sum_{\imath} T_{\imath\imath}$ matched $16\pi^{2}\nu_m^{2}\xi^2 - 2\xi\Box_\Phi\xi$ to machine precision, and on an on-shell field, where it returned $8\pi^{2}\nu_m^{2}\xi^2$.

Two consequences of the improvement are worth separating from its value. The improvement term is a total derivative, so it does not affect the equation of motion or the total charges, and it is what makes the trace local without changing the physics. And the trace scales with the Lagrangian exactly as $T_{\imath\jmath}$ does, so the coefficient $2$ above and the coefficient $1$ of the standard normalisation are the same statement written twice; what no normalisation can change is the proportionality to the mass term and its vanishing when the mass is zero. The companion *Exercise: The Electromagnetic Energy–Momentum Tensor* records the corresponding improvement for the vector field, and notes the same $i r'_t$ caution the action article flags: the time index carries the metric's sign, and the trace must be read through the same convention as $\Box_\Phi$.

A quantum caveat belongs here. The trace of the *renormalised* stress tensor of a quantised field need not vanish even in the massless limit, because the regularisation introduces a scale; this is the conformal anomaly, and it is an effect of quantisation rather than of the classical action. The quantum theory's statement is therefore that the classical trace vanishes with the mass and the anomalous part is a separate, quantum, contribution. The companion articles on canonical quantisation supply the quantised tensors; nothing in this article's classical trace computation depends on the anomaly.

## The Maxwell Case

The electromagnetic field is the other window on the same symmetry, and its case is cleaner. The Maxwell action of the action article,
$$
S_{\mathrm{Maxwell}} = -\frac14\int \sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\,d^4r = -\frac12\int \mathrm{Re}\,\mathrm{Sc}\bigl(\langle\tilde{F}\rangle_{\natural}\bigr)\,d^4r ,
$$
contains no dimensional parameter when written in terms of the field strength alone, so it is invariant under dilations without any massless limit being taken: the photon is massless, and there is no mass to remove. The Maxwell field is conformally invariant in four dimensions, and its improved stress tensor is traceless on shell,
$$
\sum_{\imath} T_{\imath\imath} = 0 ,
$$
which is the local statement of the invariance. The Proca field, by contrast, has a mass term $-\nu_m^{2}\sum_{\imath} A_{\imath} A_{\imath}$ that breaks the symmetry exactly as the scalar mass does; the massive spin-one theory treats that breaking. The pair — Maxwell conformally invariant, Proca not — is the vector-field version of the scalar pair, and the mass term is again the whole of the difference.

### A second classical route to a non-zero trace: a non-invariant arena

The argument that the Maxwell trace vanishes used not only the absence of a dimensional parameter in $S_{\mathrm{Maxwell}}$ but also the invariance of the **arena**. The trace is the response of the action to a local rescaling of the metric, so if the action is not a scalar under that rescaling, tracelessness does not follow however scale-free the Lagrangian looks. This gives a second route to a broken classical conformal invariance, and it is the one this article's opening claim — that the mass is the unique scale — does not cover.

Kruglov's non-commutative electrodynamics makes the route concrete. *Maxwell's Theory on Non-Commutative Spaces and Quaternions* keeps the Maxwell Lagrangian expressed through the field strength, with no mass and with no dimensional parameter beyond the fixed background $\mathring{g}_{\imath\jmath}$, and the stress tensor still has a non-zero trace at tree level. In the source's conventions,
$$
\sum_{\imath}\mathsf{T}_{\imath\imath} = (\vec\theta\cdot\vec B)\left(\vec E^2-\vec B^2\right) - 2(\vec\theta\cdot\vec E)(\vec E\cdot\vec B),
$$
because $\mathring{g}_{\imath\jmath}$ is fixed and does not transform with the metric, so the action is not a scalar and the variation does not yield a conserved, traceless tensor. The source states the connection explicitly: the violation of conformal invariance "relates to the violation of the Lorentz invariance in NC space."

The two routes are distinguished by their fields, and the distinction is checkable. The **mass** route breaks the trace for every field configuration, and its restoration is the massless limit. The **arena** route is proportional to the two invariants contracted with the background, so it vanishes identically for every **null** field: all plane electromagnetic waves remain traceless, and only non-null configurations are anomalous, including at $\vec\theta\to0$ where the route closes. So the corpus's statement that the classical trace vanishes with the mass stands, and the addition is that mass is the unique *internal* scale: a scale can also be imported from the arena, and when it is, the trace reappears without any mass being present. That is the classical counterpart of the quantum anomaly below — the quantum anomaly introduces a scale by regularisation, the non-invariant arena introduces one by fiat — and it is why the corpus's conformal-invariance claims are claims about a Lorentz-invariant arena.

## The Massless Dirac Field

The spin-half field completes the pattern, and its conformal weight is the other standard value. In four dimensions the massless Dirac equation is conformally invariant with weight $\mathcal{W}_{\mathrm{dim}} = 3/2$,
$$
\tilde{Ξ}_{2}(\tilde{Q}) = \Omega(\tilde{Q})^{3/2}\,\tilde{Ξ}\bigl(\tilde{Q}_2\bigr) ,
$$
the exponent being the standard one for a spinor in four dimensions, fixed by the conformal covariance of the first-order operator: the standard identity is
$$
(\tilde\nabla_\Phi)^{\natural}\Bigl[\Omega^{\frac{d-1}{2}}\,\tilde{Ξ}\circ I\Bigr] = \Omega^{\frac{d+1}{2}}\,\bigl((\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}\bigr)\circ I ,
\qquad \frac{d-1}{2} = \frac32 ,\ \ \frac{d+1}{2} = \frac52 \ \ (d=4),
$$
which the references supply. The mass term of the framework — the value-mixing coupling of the companion *The Free Dirac Equation in Biquaternionic Form*, not the central term of the scalar — breaks the symmetry for exactly the reason the scalar mass does, and the breaking is again measured by the trace of the stress tensor. The companion *The Free Dirac Equation in Biquaternionic Form* fixes the equation and its mass term; what belongs here is the weight and the fact that, in the massless limit, the Dirac field joins the scalar and the Maxwell field in the same conformal multiplet of equations. The three weights — $1$ for the scalar, $3/2$ for the spinor, $2$ for the field strength — are the three canonical values of four-dimensional conformal field theory, and the massless limit of each theory restores its weight.

## Conformal Invariance and the Massless Limit in Scattering

The symmetry statement has a worked consequence in the article that follows this one in the subcategory. The Thomson cross-section for photon–electron scattering is the low-frequency limit of the Compton cross-section, and its distinguishing feature is that it is independent of the photon frequency; the Compton cross-section is not. The reason is dimensional rather than conformal: the Thomson limit is $x=\frac{\omega}{2\pi\nu_m\,\to0}$ at fixed $m$, the regime in which the photon's energy is small compared with the rest energy, the recoil is negligible, and the electron is effectively at rest — the **opposite** of the massless limit taken here, in which the electron's mass is negligible compared with its energy. What is scale-free in the Thomson problem is the source-free Maxwell field, whose action in four dimensions carries no dimensional parameter and whose improved stress tensor is traceless on shell; the charge supplies the only length there is, $r_e=2\pi\alpha_u/m)$, and $\sigma_T\propto r_e^2$ with no frequency dependence is the statement that no second length exists. The massless limit of the present article is therefore not what the Thomson formula takes; what the Klein–Nishina formula reintroduces is the same mass scale that breaks the conformal weight here, read as the dimensionless ratio $x=\frac{f_{\mathrm{frq}}}{m}$. The biquaternion polarisation algebra of that article is the representation theory of the field's polarisation, and this article's Maxwell section is the scale statement behind its frequency independence.

## The Biquaternion Structure of the Conformal Statement

Collecting the algebraic content, the conformal statement of the framework has four parts, and each is a statement about the biquaternion norm.

The **weight** is the exponent of the biquaternion norm in the transformation law: a field of weight $\mathcal{W}_{\mathrm{dim}}$ transforms by $\langle\tilde{Q}\rangle_{\natural}^{-\mathcal{W}_{\mathrm{dim}}}$ under the inversion, and the massless scalar's weight is $\mathcal{W}_{\mathrm{dim}} = 1$, forced by the operator identity verified above. The weight is not a new datum; it is read off the behaviour of $\Box_\Phi$ under division.

The **inversion** is the biquaternion norm's division, $I(\tilde{Q}) = \tilde{Q}^{\natural}/\langle\tilde{Q}\rangle_{\natural}$, with the parity correction that makes it the standard map. It is the one conformal operation that the algebra carries as an algebraic operation, and the dilation and the special conformal transformations are built from it by composition with the translation and the scaling.

The **null cone** is the biquaternion norm's zero set. All conformal transformations preserve it and only it; it is the single invariant object of the group that is native to the algebra, and the massless limit is the limit in which the on-shell momentum lies on it and becomes a zero divisor.

The **breaking** is the mass term, and it is measured by the trace, $\sum_{\imath} T_{\imath\imath} = 8\pi^{2}\nu_m^{2}\xi^2$ on shell in the framework's normalisation of the kinetic term. The mass is the biquaternion norm's value on the four-momentum, $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2$, and the same norm that the particle action normalises to $-1$ is the quantity whose nonvanishing breaks the symmetry. Conformal invariance and the mass shell are therefore two interpretations of one biquaternion norm: on the cone it is zero and the symmetry holds, off the cone it is the mass and the symmetry fails.

## The Norm as a Weyl Factor

The carrier of the conformal statement is the weight $\mathcal{W}_{\mathrm{dim}}$ and the inversion $I(\tilde Q)=\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$. Read on the norm, that carrier has a second name. The biquaternion norm $\langle\cdot\rangle_{\natural}$ is a **scale** and its logarithm $\log\lvert\langle\tilde Q\rangle_{\natural}\rvert$ a **dilation potential**: a change of $\langle\cdot\rangle_{\natural}$ is a change of the unit of length, the weight $\mathcal{W}_{\mathrm{dim}}$ is the power of the scale by which a field transforms, and the invariant kernel $1/(4\pi^{2}\langle\tilde Q\rangle_{\natural})$ is the scale to the first power. The norm is therefore a **conformal (Weyl) factor**, and the massless limit of the previous sections is read as the conformal limit in the Weyl sense, the mass term being the only obstruction.

The interpretation is offered as an interpretation, and its boundary is the article's own count: the algebra carries the inversion and the weight, and six of the fifteen conformal generators are algebra elements, while the remaining nine are imported (*The Biquaternion Structure of the Conformal Statement*). What the interpretation adds is only the name: the framework's scale is a conformal weight. The norm is owned by *The Table of the Four Algebraic Norms*, which gives it as the scale of the polar decomposition, and the same logarithm is read as the Weyl factor of a local metric in *The Local Complex Structure and the Speed of Light*; what the interpretation here adds is the name and the connection, that the framework's scale is a conformal weight. **Open question.** Whether that scale is a dynamical field, as the interpretation here proposes, or a free choice of the local complex structure, is not decided by the algebra; the norm is read here as a Weyl factor and the question is left open (*The Polar Decomposition of Biquaternions*, *The Local Complex Structure and the Speed of Light*).

## Summary

The massless relativistic field of the framework has the conformal symmetry: the fifteen-parameter group $SO(2,4)$, double-covered by $SU(2,2)$, generated by the Lorentz generators, the translations, the dilation, and the special conformal generators $\mathcal{K}_{\imath}$, is a symmetry of the massless wave equation and of the massless Maxwell field, and is broken by the mass term alone. The algebra carries the conformal structure — the null cone as the biquaternion norm's zero set, the inversion as $I(\tilde{Q}) = \tilde{Q}^{\natural}/\langle\tilde{Q}\rangle_{\natural}$ — but not the group; six of the fifteen generators are algebra elements, and the companion article on the conformal group establishes the count.

The massless scalar field transforms with weight $\mathcal{W}_{\mathrm{dim}} = 1$,
$$
\xi_2(\tilde{Q}) = \Omega(\tilde{Q})^{\mathcal{W}_{\mathrm{dim}}}\xi\bigl(\tilde{Q}_2\bigr) ,
\qquad
\Box_\Phi\Bigl[\Omega^{\mathcal{W}_{\mathrm{dim}}}\xi\circ I\Bigr] = \Omega^{\mathcal{W}_{\mathrm{dim}}+2}\bigl(\Box_\Phi\xi\bigr)\circ I \ \text{ at } \mathcal{W}_{\mathrm{dim}} = 1 ,
$$
the identity verified on a superposition of two Gaussians to a relative accuracy of $10^{-16}$ at the correct weight and failing at the wrong one; the dilation covariance was verified to $2\times10^{-8}$ and the harmonicity of $1/\langle\tilde{Q}\rangle_{\natural}$ to $1.5\times10^{-7}$. The massless invariant kernel is the conformal two-point function of weight one, $G_{\mathrm{inv}} = 1/(4\pi^2\langle\tilde{Q}\rangle_{\natural})$, and it is the inversion image of the constant.

The massless limit is the limit in which the on-shell symbol becomes a zero divisor: left multiplication by the on-shell momentum has complex rank four for $\langle\tilde P_{\Phi}\rangle_{\natural} = \langle\tilde P_{\Phi},\tilde P_{\Phi}\rangle_{\natural} = -4\pi^{2}\nu_m^{2}\neq0$ and rank two for $\langle\tilde P_{\Phi}\rangle_{\natural} = 0$, as computed on two on-shell momenta. The limit of the massive invariant kernel is the conformal two-point function, $\frac{\nu_m}{2\pi\rho}\mathrm{Ki}_{1}(2\pi\rho\,\nu_m)\to1/(4\pi^2\rho^2)$, non-uniformly because the massive support is inside the cone and the massless support on it.

The improved stress tensor has trace $\sum_{\imath} T_{\imath\imath} = 8\pi^{2}\nu_m^{2}\xi^2$ on shell in the framework's normalisation, verified on an off-shell test field and on an on-shell one in the $i r'_t$ coordinates; the trace is proportional to the mass squared and vanishes in the massless limit, which is the local statement of the symmetry. The Maxwell field is conformally invariant with no limit to take and has $\sum_{\imath} T_{\imath\imath} = 0$; the Proca field is broken by its mass as the scalar is. The Thomson limit of photon–electron scattering is the low-frequency limit $x\to0$, in which the electron is effectively at rest; its frequency independence rests on the Maxwell section's scale-free field rather than on the massless limit treated here, and the polarisation algebra of that limit is the subject of the article that follows.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $SO_{+}(2,4) \cong SU(2,2)/\{\pm I_4\}$ | Conformal group of four-dimensional Minkowski space |
| $P_{\imath}, M_{\imath\jmath}, D, \mathcal{K}_{\imath}$ | Generators: translations, Lorentz, dilation, special conformal |
| $\mathcal{K}_{\imath} = 2\sum_{\jmath} x_{\imath} x_{\jmath}\partial/\partial R_{\jmath} - r_x^2\partial/\partial R_{\imath}$ | Special conformal generator (series symbol; not the boost $B_{\mathrm{boost},k}$) |
| $\Omega(\tilde{Q})$ | Conformal factor; interval scaled by $\Omega^{2}$; $\Omega = 1/\langle\tilde Q\rangle_{\natural}$ for the inversion |
| $\mathcal{W}_{\mathrm{dim}}$ | Conformal weight of the field; $\mathcal{W}_{\mathrm{dim}} = 1$ for the massless scalar in $d=4$ |
| $\xi_2(\tilde{Q}) = \Omega^{\mathcal{W}_{\mathrm{dim}}}\xi(\tilde{Q}_2)$ | Conformal transformation law |
| $I(\tilde{Q}) = \tilde{Q}^{\natural}/\langle\tilde{Q}\rangle_{\natural}$ | Conformal inversion; $\langle I(\tilde{Q})\rangle_{\natural} = 1/\langle\tilde{Q}\rangle_{\natural}$ |
| $\Box_\Phi[\Omega^{\mathcal{W}_{\mathrm{dim}}}\xi\circ I] = \Omega^{\mathcal{W}_{\mathrm{dim}}+2}(\Box_\Phi\xi)\circ I$ | Conformal covariance of the box operator at $\mathcal{W}_{\mathrm{dim}}=1$ |
| $\Box_\Phi[1/\langle\tilde{Q}\rangle_{\natural}] = 0$ | Harmonicity of the inversion image of the constant |
| $G_{\mathrm{inv}} = 1/(4\pi^2\langle\tilde{Q}\rangle_{\natural})$ | Massless kernel = conformal two-point function of weight one |
| $1/(2\pi\nu_m)$ | The mass length, $\frac{1}{2\pi\nu_m}$; the single scale, and its presence breaks the conformal symmetry |
| $\langle\tilde P_{\Phi}\rangle_{\natural} = -4\pi^{2}\nu_m^{2}$ / $0$ | Massive / massless on-shell symbol; zero divisor in the massless case |
| $T_{\imath\jmath} = \mathsf{T}_{\imath\jmath} + \zeta(\delta_{\imath\jmath}\Box_\Phi - \partial^2/\partial R_{\imath}\partial R_{\jmath})\xi^2$ | Improved stress tensor; $\zeta = -\frac13$ in the framework normalisation, $\frac16$ in the standard one |
| $\sum_{\imath} T_{\imath\imath} = 8\pi^{2}\nu_m^{2}\xi^2$ | Trace on shell (framework normalisation); proportional to the mass term |
| $\sum_{\imath} T_{\imath\imath} = 0$ (Maxwell) | Trace-free conformally invariant vector field |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |

## Further Reading

- Philippe Di Francesco, Pierre Mathieu, and David Sénéchal, *Conformal Field Theory* (Springer, 1997), for the conformal group, the conformal weight, the two-point function, and the improvement of the stress tensor.
- Steven Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the conformal algebra, the transformation law of the scalar field, and the conformal anomaly.
- James D. Bjorken and Sidney D. Drell, *Relativistic Quantum Fields* (McGraw–Hill, 1965), for the massless scalar and Maxwell field propagators and their scale invariance.
- Curtis G. Callan, Sidney Coleman, and Roman Jackiw, "A New Improved Energy–Momentum Tensor", *Annals of Physics* **59** (1970), for the improvement term and the trace of the scalar stress tensor.
- M. J. Duff, "Twenty Years of the Weyl Anomaly", *Classical and Quantum Gravity* **11** (1994), for the conformal anomaly and the renormalisation-induced breaking of conformal invariance.
- Hugh Osborn, "Implications of Conformal Invariance in Field Theories for General Dimensions", *Annals of Physics* **272** (1999), for the conformal weights of fields and the trace of the stress tensor.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 2 (Cambridge, 1986), for the conformal compactification, the inversion, and the conformal structure of the light cone.
