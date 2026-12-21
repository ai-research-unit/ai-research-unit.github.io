# __The Free Klein–Gordon Equation in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-free-klein-gordon-equation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

The Klein–Gordon equation for a relativistic field of rest mass $m$ is

$$
\left(\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}- 4\pi^{2}\nu_m^{2}\right)\tilde\Xi = 0,
\qquad
\tilde\Xi = \Xi_t e_t + \Xi_x \vec e_x + \Xi_y \vec e_y + \Xi_z \vec e_z,
\qquad
\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= \Box_\Phi = \Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2,
$$

one equation, written for a general element $\tilde\Xi$ in order to display the operator. **The spin-zero field's value is not a general element and not four numbers: it is one complex number.** It is the equation that a spin-$0$ field obeys, it is **second order in the time coordinate**, and the two paragraphs below say which subspace holds its value and why that subspace is the centre.

The operator $\Box_\Phi$ is central and scalar: it multiplies each coefficient and mixes no two of them. Read on the coefficients, the same one equation is

$$
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\Xi_{\imath} = 0,
\qquad \imath\in\{t,x,y,z\},
$$

that is, the operator acting on each coefficient separately. **This is the operator's reach, and the spin-zero field is smaller than it.** A value that ranges over all of $\mathbb{B}$ carries four independent scalars, and four independent scalars are four particles; the carrier holds one, and the equation it obeys is the single complex line $(\Box_\Phi-4\pi^{2}\nu_m^{2})\xi=0$. The next paragraph says where the value is taken from, and the article thereafter writes the equation for the central field and records the four-coefficient reading as what the restriction excludes.

**The value is one complex number and the equation is one complex equation.** A scalar carries an amplitude and a phase at each event, and the subspace that holds them is the centre; the four coefficients of a general element are the operator's freedom and not the field's.

**The carrier: this article works on *Introduction to the Spin-Zero Centre Subspace*.** The spin fixes which subspace of $\mathbb{B}$ holds the solution, and for spin zero that subspace is the centre $\mathbb{B}_C=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$, of complex dimension one. The carrier is not derived here. The subspace, its invariance under every invertible, the two numbers read on it, its multiplicity two, the phase, the sector question and the failure of the covariant square are [Introduction to the Spin-Zero Centre Subspace](the-spin-zero-centre-subspace.html), and one sentence is taken from it: the field is central, $\tilde\Xi=\xi\,e_t$ with $\xi$ a complex scalar function. The equation is written below for a general element in order to display the operator, while its spin-zero content is its central part. The restriction is exact and costs nothing in the equation, since $\Box_\Phi$ is central and real; what it costs is the interpretation, and the entry named above prices it. The same question — which subspace a solution may occupy — is asked for the other two spins in [The Spin-Half Spaces](the-spin-half-spaces.html) and [Introduction to the Spin-One Anti-Hermitian Subspace](the-spin-one-anti-hermitian-subspace.html).

The companion article *Relativistic Mechanics in Biquaternionic Form* keeps the mass shell $\tilde P_\Phi\tilde P_\Phi^{\natural}=-\nu_m^{2}$ as its kinematic statement and leaves the wave line to the free layer, so the equation is written here and not there. The present article examines what the line does and does not carry. Here $\nu_m=m$ is the mass wave number, the inverse of the mass length.

Two facts about the equation drive everything below. The first is structural: being second order in time, the Klein–Gordon equation is not a single first-order evolution. Equivalently, its general solution carries a positive-frequency and a negative-frequency branch, and both $\tilde\Xi$ and its complex conjugate $\tilde\Xi^{*}$ are needed to describe it. The second is physical, and is the standard objection to the equation as a one-particle wave equation: the two branches come with energies of both signs, the conserved density is not positive definite, and the equation does not conserve particle number. Both defects are real, and the biquaternion notation does not remove either; the honest question is whether it relocates them usefully.

The framework's central algebraic fact is the decomposition $\mathbb{B} = \mathbb{B}_{\Psi} \oplus \mathbb{B}_{\Phi}$. The parent article, *The Schrödinger Equation in Biquaternionic Form*, showed that the first-order-in-time Schrödinger equation is organized by the **scalar imaginary** $i$: the Hermitian observable $\tilde H_\Psi\in\mathbb{B}_{\Psi}$ generates a flow whose generator $-2\pi i\,H$ lies in the material sector $\mathbb{B}_{\Phi}$, and the same central $i$ supplies the complex structure of the state module. This article asks the corresponding question for the second-order equation: **does the second-order structure fit the $\mathbb{B}_{\Phi}/\mathbb{B}_{\Psi}$ split naturally, or does it require a doubling that the split does not supply?** The answer worked out below is that it requires a doubling, and that the doubling is *not* $\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$; the sector split gives two $i$-related copies of the same equation, not the particle–antiparticle pair. The closing sections treat the non-relativistic limit. The rest-mass phase $\exp(-i\theta_{\mathrm{rst}})$ is divided out exactly, and the limit itself is then the leading term of an expansion of the dispersion relation about the rest point, $\Omega = \sqrt{\nu_{\Phi}^{2}+\nu_m^{2}}-\nu_m = \nu_{\Phi}^{2}/2\nu_m+\ldots$.

The angle is $\theta_{\mathrm{rst}}=2\pi\nu_m r'_t$: the mass wave number and the real interval give a real angle.

The conventions are those of the read list. The biquaternion algebra is $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, the quaternion basis is $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_{\imath}^2 = -e_t$ and $\vec e_{\imath} \vec e_{\jmath} = \varepsilon_{\imath\jmath k}\vec e_{\imath}$, and $i$ is the scalar imaginary, central in $\mathbb{B}$. The fixed-point subspaces are $\mathbb{B}_{\Phi}$ (anti-Hermitian, imaginary scalar and real vector), $\mathbb{B}_{\Psi}$ (Hermitian, real scalar and imaginary vector), $\mathbb{B}_{H}$ (real quaternions, the fixed points of complex conjugation), and $\mathbb{B}_{C} = \operatorname{span}_{\mathbb{R}}\{e_t, ie_t\}$ (the complex scalar line, which is the centre). The gradient is $\tilde\nabla_\Phi = e_t\partial/\partial R_t + \sum_{\imath} \vec e_{\imath}\partial/\partial R_{\imath}$ with $(\tilde\nabla_\Phi)^{\natural} = e_t\partial/\partial R_t - \sum_{\imath} \vec e_{\imath}\partial/\partial R_{\imath}$, so that $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = \Box_\Phi = \Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2$, and $\partial^2/\partial R_t^2 = -\partial^2/\partial {r'_{t}}^2$. The conjugations are ${}^{\natural}$ (quaternion), $\bar{\cdot}$ (complex), ${}^{*} = ({}^{\natural})^{*}$ (Hermitian), and ${}^\flat = -{}^{*}$ (anti-Hermitian). Throughout the speed of light is one, $c=1$, as in the original Planck units of *Physics Units and Common Elements Conventions*: a time and a length carry the same dimension, and no $c$ appears in any formula of this article.

## The Equation and Its Operator

The equation of the introduction, kept in view and boxed here, is

$$
\boxed{\;
\left(\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}- 4\pi^{2}\nu_m^{2}\right)\tilde\Xi = 0,
\qquad \tilde\Xi = \Xi_t e_t + \Xi_x \vec e_x + \Xi_y \vec e_y + \Xi_z \vec e_z\;}.
$$

The operator $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= \Box_\Phi$ is a **central scalar** differential operator with real coefficients. Because $\Box_\Phi$ is central and scalar, it acts on a biquaternion-valued field component by component:

$$
\Box_\Phi\tilde\Xi = \sum_{\imath\in\{t,x,y,z\}}(\Box_\Phi\Xi_{\imath})\,e_{\imath} .
$$

There is no term that mixes the four coefficients, so the biquaternion equation is the four scalar equations, one per direction:

$$
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\Xi_t = 0,\qquad
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\Xi_x = 0,\qquad
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\Xi_y = 0,\qquad
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\Xi_z = 0 .
$$

The equivalence runs both ways: the four hold if and only if the biquaternion one holds, and any four complex scalar solutions assemble into a $\mathbb{B}$-valued one. So a solution allowed to range over the whole algebra is **four decoupled copies** of the complex scalar Klein–Gordon equation, one per coefficient, and that is the theory of four scalar fields, each with its own density and its own charge. **The spin-zero field is the central one.** Its value is $\xi\,e_t$, it has one coefficient, and it obeys one complex equation, which is the ordinary complex Klein–Gordon equation written in the algebra's letters. The restriction costs nothing and adds nothing: on the centre the biquaternion form and the complex form say the same thing.

The operator is nevertheless the natural object to name, because it is the composition of $\tilde\nabla_\Phi$ with its quaternion conjugate,

$$
\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = \Box_\Phi ,
$$

The mixed products cancel in pairs. For two spatial directions the two orderings contribute $-\vec e_{\imath}\vec e_{\jmath}$ and $-\vec e_{\jmath}\vec e_{\imath} = +\vec e_{\imath}\vec e_{\jmath}$, which sum to zero. For one temporal and one spatial direction they contribute $-\vec e_{\jmath}$ and $+\vec e_{\jmath}$, which also sum to zero. The four diagonal products return $+e_t$. That is a genuine algebraic statement: the d'Alembertian is the **biquaternion norm** of the gradient biquaternion, exactly as $\tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$ is the biquaternion norm of a biquaternion. The wave operator is the square of an element of the algebra, and the mass-shell condition below is the same biquaternion norm evaluated on the four-wavevector. That is the structural content the biquaternion writing makes visible.

## The Lanczos Family and the Spin-0 Member

The free Klein–Gordon equation is the spin-0 member of a first-order family the corpus already writes. Lanczos's coupled biquaternion system

$$
\tilde\nabla_\Phi\tilde Q_1 = 2\pi\nu_m\tilde Q_2, \qquad \tilde\nabla_\Phi\tilde Q_2 = 2\pi\nu_m\tilde Q_1
$$

is the parent of the Dirac equation (the idempotent superposition of the two fields), of the Proca equation and of the Maxwell equation, as set out in *The Dirac Equation in Biquaternionic Form*, *The Free Proca Equation in Biquaternionic Form* and *The compact subalgebra of the Biquaternions Is $\mathfrak{u}(2)$*; the second-order equation of the family, obtained by eliminating the auxiliary field, is the Klein–Gordon equation of this article. What the family adds here is the placement: the equation below is not an isolated second-order equation but a member of the one classical family, its spin-0 label being the restriction of the pair to scalar fields. The coefficient on the right is the reciprocal mass wave number, $\nu_m=m$, because $\tilde\nabla_\Phi$ carries an inverse length.

**The scalar restriction, in a remark.** With $\tilde Q_1=A_0e_t$ and $\tilde Q_2=be_t$ the first equation forces $A_0$ to have no vector gradient, so $A_0$, and with it $b$, depends on $i r'_t$ alone and the pair collapses to $\left(\partial^2/\partial R_t^2 - 4\pi^{2}\nu_m^{2}\right)A_0 = 0$. That is the degenerate form Gsponer and Hurni record for the spin-zero case, and the word is literal: a scalar field whose gradient must be scalar cannot vary in space, so this member of the family is one-dimensional. The corpus's field does vary in space, and its equation, $\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)A_0 = 0$, is the same elimination applied to a pair that carries one gradient of each kind.

## The First-Order Root of the Biquaternion Klein–Gordon Operator

The gradient is the first-order operator the algebra supplies. Acting by left multiplication on a plane wave $\tilde\Xi=\tilde\Xi_0\exp(-i\theta_{\mathrm{pwp}})$ it multiplies by $2\pi i\tilde\Upsilon_{\Phi}$,  **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

$$
\tilde\nabla_\Phi\tilde\Xi = 2\pi i\tilde\Upsilon_{\Phi}\tilde\Xi ,
\qquad
\Box_\Phi\tilde\Xi = -4\pi^{2}\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}\tilde\Xi ,
$$

so the massless operator is a *norm* of a first-order one, $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$, and on the mass shell the norm vanishes. That is the sense in which the massless biquaternion Klein–Gordon operator has a first-order root: $\tilde\nabla_\Phi$ is itself the root, applied on the left, and its square is $\Box_\Phi$ whatever the field is.

The mass is what the root does not carry. **No single square.** Attempt the factorisation of the massive operator by two first-order operators with constant biquaternion coefficients,

$$
\left((\tilde\nabla_\Phi)^{\natural}+ 2\pi\nu_m\right)\left(\tilde\nabla_\Phi - 2\pi\nu_m\right)
= \Box_\Phi + 4\pi\nu_m\,\vec\nabla_\Phi - 4\pi^{2}\nu_m^{2} ,
\qquad
\vec\nabla_\Phi = \sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\,\partial/\partial R_{\imath} ,
$$

and the cross term $4\pi\nu_m\vec\nabla_\Phi$ is a first-order differential operator: it does not cancel, and the product is not the operator. The symmetric choice of signs is not the defect. For general constant $A$ and $B$,

$$
\left((\tilde\nabla_\Phi)^{\natural}+ A\right)\left(\tilde\nabla_\Phi + B\right)
= \Box_\Phi + (A + B)\,\partial/\partial R_t + \sum_{\imath}\left(A\vec e_{\imath} - \vec e_{\imath}B\right)\partial/\partial R_{\imath} + AB ,
$$

so cancelling the first-order terms requires the temporal slot $B=-A$ and the three spatial slots $A\vec e_{\imath}+\vec e_{\imath}A=0$. An element that anticommutes with all three spatial units vanishes: the condition for $\imath=x$ forces the $e_t$ and $\vec e_x$ coefficients of $A$ to zero, and the other two remove the rest. With $A=0$ the constant term is $AB=-A^{2}=0$, which cannot equal $-\nu_m^{2}$ for $\nu_m\neq0$. **The massive scalar operator does not factor into first-order scalar operators in $\mathbb{B}$.**

**The same fact read on the symbol.** A first-order operator has a symbol linear in $\tilde\Upsilon_{\Phi}$; the symbol of the massive operator is the scalar $-4\pi^{2}\left(\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}+\nu_m^{2}\right)$, which is $\omega^{2}-4\pi^{2}(\nu_{\Phi}^{2}+\nu_m^{2})$: a quadratic form of signature $(1,3)$ minus a constant, and no product of two forms linear in $\tilde\Upsilon_{\Phi}$. Read on the four-dimensional carrier, left multiplication by $\tilde\Upsilon_{\Phi}$ is a four-by-four complex matrix and the norm is its determinant, $\det L_{\tilde\Upsilon_{\Phi}}=\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}^{2}$, so the massive symbol's determinant is the square of one scalar. A single squared factor is the algebraic statement that the operator carries one frequency variable and not a pair.

**What the root does carry, and where the mass has to go.** The root $\tilde\nabla_\Phi\tilde\Xi=\pm 2\pi\nu_m\tilde\Xi$ is *stronger* than the Klein–Gordon equation — it is the mass-shell condition as an equation on the field, and its solutions are only the one-way waves. The equation of this article admits both signs at once, and that is exactly the price of the mass: the mass cannot be a scalar shift inside a first-order operator, so it enters as the linear coupling of a pair, which is the spinor doubling of *The Dirac Equation in Biquaternionic Form*. The Dirac operator is the root that pays the price: its mass term pairs the chiral pair, the two values are the two signs, and the square of the Dirac operator is a scalar d'Alembertian. For the scalar field there is no such pair, and the obstruction stands.

## Second Order in Time and the Conjugate Pair

An equation second order in $r'_t$ does not determine the field from its value alone: two data, $\tilde\Xi$ and $\partial/\partial r'_t\tilde\Xi$, are required. Equivalently, the operator $\Box_\Phi-4\pi^{2}\nu_m^{2}$ has no first-order scalar square root inside the algebra, by §*The First-Order Root of the Biquaternion Klein–Gordon Operator* above: any factorisation leaves a cross term $4\pi\nu_m\vec\nabla_\Phi$, and no constant biquaternion coefficients remove it, because removing it would need an element that anticommutes with all three spatial units and therefore vanishes. What this article keeps is the consequence: the second-order equation is not one first-order evolution, and the doubling it needs is not a scalar one.

The physical counterpart of this algebraic obstruction is the conjugate pair. The equation has real coefficients, so whenever $\tilde\Xi$ is a solution, so is its complex conjugate $\tilde\Xi^{*}$:

$$
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde\Xi = 0
\qquad\Longrightarrow\qquad
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde\Xi^{*} = 0 ,
$$

because $\Box_\Phi$ is real and therefore commutes with $\bar{\cdot}$. For the complex scalar field this is the familiar statement that $\Xi$ and $\Xi^*$ are independent data; the general solution is a superposition of the two frequency branches, and a complete description needs both. This conjugacy, not the sector decomposition, is what "second order" buys.

It is worth separating three operations that are easy to conflate at this point, because the rest of the article turns on keeping them apart:

- **Multiplication by the scalar imaginary $i$** is central and is a real-linear isomorphism exchanging the sectors, $i\mathbb{B}_{\Psi} = \mathbb{B}_{\Phi}$ and $i\mathbb{B}_{\Phi} = \mathbb{B}_{\Psi}$.
- **Complex conjugation $\bar{\cdot}$** acts on the coefficients and is an algebra automorphism. Because $\bar{\cdot}$ commutes with ${}^{*}$ (the two generate the Klein four-group of conjugations together with ${}^{\natural}$), it **preserves each sector**: if $\tilde H_\Psi^{*} = \tilde H_\Psi$ then $(\tilde{H}_\Psi^*)^{*} = (\tilde H_\Psi^{*})^* = \tilde{H}_\Psi^*$, and likewise for $\mathbb{B}_{\Phi}$.
- **Hermitian conjugation ${}^{*}$** is the conjugation whose $\pm1$ eigenspaces *define* $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$; it is neither $i$-multiplication nor $\bar{\cdot}$.

The distinction is concrete. Take $\tilde\Xi = e_t + i \vec e_x \in \mathbb{B}_{\Psi}$. Then

$$
\tilde\Xi^{*} = e_t - i \vec e_x \in \mathbb{B}_{\Psi},
\qquad
i\tilde\Xi = i e_t - \vec e_x \in \mathbb{B}_{\Phi} ,
$$

and the two results are different elements of the algebra. Complex conjugation stays inside the sector that contains $\tilde\Xi$; multiplication by $i$ leaves it. So the conjugate pair $(\tilde\Xi, \tilde\Xi^{*})$ does **not** realize the pair $(\mathbb{B}_{\Psi}, \mathbb{B}_{\Phi})$, and the sector-exchanging operation $i$ is not the conjugation that produces the second solution.

The trap here is the sharper version of the trap in the parent article. There, the error was to conflate the central $i$ with a non-central root of $-1$ and ask a quaternion unit to play the role of the complex structure. Here the error is to conflate the central $i$ with complex conjugation: the two both involve "the imaginary," both connect the pieces of the second-order structure in a loose verbal sense, and both are written with an $i$-like symbol, but one preserves the sectors and reverses frequency while the other exchanges the sectors and preserves frequency. Reading the Klein–Gordon conjugate pair as a sector pair is precisely the conflation.

## A Vector Coefficient: When the Operator Does Factor

The obstruction above is for a **scalar** coefficient. A vector coefficient fares differently, and the exception is instructive. In the fourth paper of her series on the differential algebra of biquaternions, L. A. Alexeyeva studies the first-order system

$$
\left(\vec\nabla_{+} + \vec F\right) B = G,
\qquad
\vec\nabla_{+} = \partial/\partial \tau + i\,\vec\nabla_\Phi ,
\qquad
\vec\nabla_{-} = \partial/\partial \tau - i\,\vec\nabla_\Phi ,
$$

with $B$ and $G$ biquaternion-valued and $\vec F$ a **constant complex vector** — a structural coefficient carrying no scalar part [Alexeyeva 2014]. The two mutual operators compose into one second-order operator,

$$
\boxed{\;
\left(\vec\nabla_{-} - \vec F\right)\circ\left(\vec\nabla_{+} + \vec F\right)
= \Box_A + (\vec F,\vec F) + 2i(\vec F,\vec\nabla_\Phi),
\qquad
\Box_A = \partial^2_\tau - \Delta_\Phi\;},
$$

which is the Klein–Gordon–Fock operator $\Box_A + m^2$ with $m^2 = (\vec F,\vec F)$ — the coefficient's own norm supplies the mass — **plus** the first-order directional term $2i(\vec F,\vec\nabla_\Phi)$. That term is of exactly the kind that made the scalar factorisation impossible above; here it is not an obstruction but the product structure itself, and the operator is a genuine composition of two first-order operators.

**Fundamental solution.** The kernel of the operator is elementary. Alexeyeva's Theorem 4.1.2, in her variables $\tau$ and $\Box_A$, gives

$$
\tilde\Xi(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \frac{\exp(i\theta_{\mathrm{spa}})}{4\pi|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|}\left((1-a)\,\delta(\tau-|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|) + a\,\delta(\tau+|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|)\right) + \tilde\Xi_{\mathrm{hom}}(\tau,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z),
\qquad a \in \mathbb{C},
$$

with $\tilde\Xi$ an arbitrary solution of the homogeneous equation: a $\delta$-layer on the forward light cone and a $\delta$-layer on the backward light cone, weighted by the exponential $\exp(i\theta_{\mathrm{spa}})$, with the spatial angle $\theta_{\mathrm{spa}}=(\vec F,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ real because both vectors are real, with the constant $a$ choosing the mixture — $a = 0$ retarded, $a = 1$ advanced. The first-order system is then solved by $B = (\vec\nabla_{-} - \vec F)(\tilde\Xi * G)$, and the homogeneous fields are obtained from the same kernel by convolution with arbitrary biquaternionic data.

**Why the kernel is simpler than the standard one, and what that does not mean.** The ordinary massive operator $\Box_A + 4\pi^{2}\nu_m^{2}$ has Fourier symbol $\omega^2 - |\vec\zeta|^2 - 4\pi^{2}\nu_m^{2}$, whose zero set is the two-sheeted mass hyperboloid; its fundamental solution is not a light-cone layer, and the standard references build it out of Bessel-type functions. Here the symbol is $(\vec\zeta + \vec F, \vec\zeta + \vec F) - \omega^2$, the symbol of a *product* of two first-order operators, and the kernel is correspondingly a light-cone layer with the weight $\exp(i(\vec F,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z))$. Alexeyeva states the contrast with Vladimirov's Klein–Gordon–Fock fundamental solution explicitly. The caveat belongs with it: the operator that factors is not $\Box_A + 4\pi^{2}\nu_m^{2}$ but $\Box_A + 4\pi^{2}\nu_m^{2}$ *together with* the directional term, and the two cannot be separated — setting $\vec F = 0$ removes the mass with the direction, and turning off only $2i(\vec F,\vec\nabla_\Phi)$ while keeping $(\vec F,\vec F)$ is not a case of the construction. The simplification is a property of the compensated operator, and the scalar-equation obstruction of the previous section stands.

**Reading the two parts of the coefficient.** With $\vec F = -E - iH$ for real vectors $E$ and $H$, the real part is a constant shift of the wave vector, hence a drift of the pattern and not a change of the dispersion relation, while the imaginary part is a growth or decay with distance. The mass is the norm $m^2 = (\vec F,\vec F) = \lvert E\rvert^{2} - \lvert H\rvert^{2} + 2i(E,H)$: positive for a real coefficient, negative for a purely imaginary one, complex in general. The standing waves that grow or decay when the coefficient is imaginary are catalogued in the article that holds the programme's solution classes.

**Convention.** Alexeyeva's operator is written $\Box_A$, in her letter and without the corpus sector mark, because it is hers and not a glyph of this calculus; $\Box_A = \partial^2_\tau - \Delta_\Phi$, with $\tau$ measured in units of length, is **minus** this article's $\Box_\Phi = \partial^2_{i r'_t} + \Delta_\Phi$, which was fixed at the top of the article; the factorisation identity and the kernel are quoted in her variables so that no sign is transplanted. The product structure, the mass $(\vec F,\vec F)$ and the light-cone support of the kernel are independent of that overall sign.

## Plane Waves and the Dispersion Relation

The plane-wave solutions are written with the four-wavevector of the read list,

$$
\tilde\Upsilon_{\Phi} = i\,\nu_t^{\prime}e_t + \vec\nu_\Phi\in\mathbb{B}_{\Phi},
\qquad
\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z\in\mathbb{B}_{\Phi} ,
\qquad \nu_t^{\prime}=\frac{\omega}{2\pi} ,
$$

and the phase is the scalar part of the product of the wave biquaternion with the conjugate four-position, $2\pi\,\mathrm{Sc}(\tilde\Upsilon_{\Phi}\tilde R_{\Phi}^{\natural})$, the same object that $\mathrm{Sc}2\pi \tilde{P}_{\Phi}\,\tilde{R}_{\Phi}^{\natural}$ names, since $\tilde\Upsilon_{\Phi}=1\tilde P_{\Phi}=\tilde P_{\Phi}$. Using $\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \sum_j \nu_{\Phi,j}x_j$ and $i^2 = -1$,

$$
\mathrm{Sc}\!\left(\tilde\Upsilon_{\Phi}\tilde{R}_\Phi^{\natural}\right)
= \left(i \nu_t^{\prime}\right)(i r'_t) + \vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)
= -\nu_t^{\prime} r'_t + \vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z),
$$

which is real. A plane wave of positive frequency is $\tilde\Xi = \tilde\Xi_0\,\exp(-i\theta_{\mathrm{pwp}})$ with $\omega>0$; the exponent is a purely imaginary central element, so the exponential is central and commutes with everything. With the exponential central, differentiation is elementary: $\partial/\partial r'_t\tilde\Xi = -2\pi i\nu_t^{\prime}\,\tilde\Xi$ and $\partial/\partial r_j\,\tilde\Xi = 2\pi i\nu_{\Phi,j}\,\tilde\Xi$, so

$$
\Box_\Phi\tilde\Xi = 4\pi^{2}\left(\nu_t^{\prime\,2} - \nu_{\Phi}^{2}\right)\tilde\Xi.
$$

Here $\nu_{\Phi} = |\vec\nu_\Phi|$ is the magnitude, written without the arrow so that its square carries no sign question: in the dispersion relations of this corpus $\vec\nu_\Phi^2$ denotes the Euclidean square $\nu_{\Phi x}^2+\nu_{\Phi y}^2+\nu_{\Phi z}^2$, while as a quaternion square the same symbol is $\vec\nu_\Phi^2=-\nu_{\Phi}^2$. The scalar $\nu_{\Phi}$ is the number, and the Laplacian returns $-\nu_{\Phi}^2$. The Klein–Gordon equation therefore requires $\nu_t^{\prime\,2} - \nu_{\Phi}^{2} = \nu_m^{2}$. Since the biquaternion norm of the four-wavevector is $\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}  =\frac{\tilde{P}_{\Phi}\,\tilde{P}_{\Phi}^{\natural}}{h^{2}}= -\nu_t^{\prime\,2} + \nu_{\Phi}^{2}$, this is exactly the mass-shell condition

$$
\langle\tilde\Upsilon_{\Phi}\rangle_{\natural} = -\nu_m^{2}
\qquad\Longleftrightarrow\qquad
-\nu_t^{\prime\,2} + \nu_{\Phi}^{2} = -\nu_m^{2},
$$

that is,

$$
\boxed{\;
\omega^2 = 4\pi^{2}\left(\nu_{\Phi}^{2} + \nu_m^{2}\right)\;},
\qquad \nu_t^{\prime}=\frac{\omega}{2\pi} ,
$$

the dispersion relation of *The Three Wavenumbers of a Particle*, which is where it is derived and where the three lengths it defines are read. In biquaternion language it is exactly the mass-shell condition $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}= -\nu_m^{2}$ — the biquaternion norm of the four-wavevector fixed to a negative constant. The two roots

$$
\omega = \pm 2\pi\sqrt{\nu_{\Phi}^2 + \nu_m^{2}}
$$

are the two frequency branches. They are the same dispersion relation with opposite signs, not two different equations, and no choice of $\vec\nu_\Phi$ or $m$ makes the negative root disappear. That two branches and not one *solve* the single equation is checked numerically in §*Verification*, and it is the fact the rest of the article turns on.

## The Conserved Current and the Two Defects

The Klein–Gordon equation carries a conserved four-current. For a complex scalar field $\tilde\Xi=\Xi e_t\in\mathbb{B}_{C}$, define

$$
\tilde{J}_{\Phi} = i\rho\,e_t + \vec j\in\mathbb{B}_{\Phi},
\qquad
\rho =\frac{i}{4\pi\nu_m}\left(\tilde\Xi^{*}\partial/\partial r'_t\tilde\Xi - \tilde\Xi\,\partial/\partial r'_t\tilde\Xi^{*}\right),
\qquad
\vec j = -\frac{i}{4\pi\nu_m}\left(\tilde\Xi^{*}\vec\nabla_\Phi\tilde\Xi - \tilde\Xi\,\vec\nabla_\Phi\tilde\Xi^{*}\right).
$$

The one constant $1/(4\pi\nu_m)$ is stated once, here, and both components carry it; it is the normalisation that makes the positive-frequency plane wave carry $\rho=\gamma\lvert N\rvert^{2}$, the number density with its boost factor. The current lies in the material sector, its imaginary scalar component being $i\rho$ and its vector component $\vec j$, exactly as the time component of the four-current of relativistic mechanics is the density times one power of the speed. Conservation takes the framework form

$$
\mathrm{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi}\right) = 0,
\qquad\text{equivalently}\qquad
\partial/\partial r'_t\rho + \vec\nabla_\Phi\cdot\vec j = 0 .
$$

Verifying the equivalence is a one-line computation: $(\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi}$ has scalar part $\partial/\partial R_t(i\rho) - \mathrm{Sc}(\vec\nabla_\Phi\vec j) = \partial/\partial r'_t\rho + \vec\nabla_\Phi\cdot\vec j$, and the vector part is not set to zero. So the continuity equation is the scalar projection of the biquaternion conservation law, and it holds identically on solutions, with no approximation in the step.

The current is conserved, but its time component $\rho$ is **not positive definite**. For the positive-frequency plane wave $\tilde\Xi=N \exp(i\theta_{\mathrm{pwp}})$ with $\omega>0$ and the real angle $\theta_{\mathrm{pwp}}=2\pi\vec\nu_\Phi\cdot\vec r-\omega r'_t$, direct substitution gives

$$
\rho =\frac{\nu_t^{\prime}}{\nu_m}\,|N|^2 > 0 ,
$$

while for the negative-frequency branch, that is the same expression with $\omega<0$, the same computation gives $\rho<0$ with the same magnitude. The two branches therefore carry charges of opposite sign, and $\rho$ cannot be read as a probability density. This is the negative-probability problem, and it is a property of the conserved current itself, not of the notation: every step above was made from the equation and the definitions.

The second defect is that the equation is not a single-particle equation. The reason is the same one, stated more broadly: a one-particle interpretation requires a positive conserved probability and a stable notion of "the particle at a place." The Klein–Gordon field provides neither. The resolution in standard physics is to stop reading $\Xi$ as a wave function and read it as a **field operator**, with $\Xi$ and $\Xi^*$ becoming the operators that annihilate and create the particle and the antiparticle; the conserved charge becomes the difference of particle number and antiparticle number, which may have either sign, and the negative-frequency branch is reinterpreted as the antiparticle. The biquaternion form of the equation does not change this. In particular, the current sits in $\mathbb{B}_{\Phi}$ and is conserved, but the sign of its scalar component is not fixed by membership in $\mathbb{B}_{\Phi}$.

## Does the Second-Order Structure Fit $\mathbb{B}_{\Phi}/\mathbb{B}_{\Psi}$?

Now the central question. The framework offers the decomposition $\mathbb{B} = \mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$, and the parent article used it to organize the first-order Schrödinger equation. Do the second-order structure and its conjugate pair fit the same decomposition?

Write a solution as $\tilde\Xi = \tilde\Xi_+ + \tilde\Xi_-$ with $\tilde\Xi_\pm\in\mathbb{B}_{\Psi}\cup\mathbb{B}_{\Phi}$. Since $\Box_\Phi$ is central, real, and scalar, it preserves each sector:

$$
\Box_\Phi\tilde\Xi_\pm = (\Box_\Phi\tilde\Xi)_\pm ,
$$

so $\tilde\Xi$ solves the Klein–Gordon equation if and only if $\tilde\Xi_+$ and $\tilde\Xi_-$ each solve it separately. There is no equation coupling the two sectors, and the decomposition is not a decomposition into interacting parts. Worse for the hoped-for interpretation, the two sectors are not independent: because $i$ is central and commutes with $\Box_\Phi$, multiplication by $i$ maps Klein–Gordon solutions in $\mathbb{B}_{\Psi}$ to Klein–Gordon solutions in $\mathbb{B}_{\Phi}$,

$$
\boxed{\;
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde\Xi_+ = 0
\qquad\Longrightarrow\qquad
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)(i\tilde\Xi_+) = i\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde\Xi_+ = 0,
\qquad i\tilde\Xi_+\in\mathbb{B}_{\Phi}\;}.
$$

So every $\mathbb{B}_{\Phi}$-valued solution is the $i$-image of an $\mathbb{B}_{\Psi}$-valued one, and the two sectors host two copies of the same real solution space, exchanged by multiplication by $i$. The sector split of a Klein–Gordon field is therefore the real/imaginary-part decomposition of a complex field — the statement that a complex scalar splits into a part in the real scalar direction and a part in the imaginary scalar direction, with $i$ the map between them — and not the particle–antiparticle pairing of the previous section. The particle–antiparticle pairing is complex conjugation, which we have seen preserves both sectors, so it acts *within* a sector rather than across them.

What, then, is the doubling that the second-order structure actually needs? Two candidates are worth separating.

The first is the **Hamiltonian doubling** of the second-order equation: to write it as a first-order system one introduces the conjugate momentum, so the state becomes a pair (field, rate of change of field). This is a genuine enlargement of the state space by a factor of two, and it cannot be avoided. Its relation to the sector split is only the intertwiner of the parent article: the rate $\partial/\partial R_t\,\tilde\Xi\in\mathbb{B}_{\Psi}\cup\mathbb{B}_{\Phi}$ stays in the sector of $\tilde\Xi$, while $i\partial/\partial R_t\,\tilde\Xi$ moves to the other sector. That is the observable/generator structure of the Schrödinger article reappearing — the central $i$ converts a Hermitian object into a generator in the material sector — and it does not produce a particle–antiparticle pair. It is the same $i$-intertwiner, not a new algebraic ingredient.

The second candidate is the one the Dirac article already identifies: the **spinor-module doubling**. The scalar Klein–Gordon operator has no scalar square root (the cross term above), but it does have a first-order *spinor* square root, the biquaternion Dirac operator $\tilde\nabla_\Phi$, whose mass term is the linear coupling of the two values, $\tilde\nabla_\Phi\tilde\Xi_{R} = 2\pi\nu_m\tilde\Xi_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L} = 2\pi\nu_m\tilde\Xi_{R}$.

The square root acts on the carrier $\mathbb{B}\tilde Q_{\mathrm{id}}\cong\mathbb{C}^2$ and on its complex conjugate, whose direct sum is the four-component Dirac spinor — two spin states for the particle and two for the antiparticle. *This* is the doubling that the second-order structure needs, and it is a representation-theoretic doubling of a complex module, not the real vector-space decomposition $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$.

So the verdict on the framework's own question is the following. The second-order Klein–Gordon structure does **not** fit the $\mathbb{B}_{\Phi}/\mathbb{B}_{\Psi}$ split naturally: the split decomposes the field into two $i$-related copies of the same equation, while the conjugacy that the equation actually requires — and the spinor structure that its first-order square root requires — live elsewhere. A doubling is needed, and it is not the sector doubling. Whether one says the algebra "supplies" that doubling is partly a matter of bookkeeping: $\mathbb{B}$ does contain the carrier and its conjugate, so the spinor doubling is available in its representation theory, but it is not visible in the real fixed-point decomposition that the framework calls material and informational. For the scalar equation itself, the biquaternion form is a relabelling.

## The Rest-Mass Phase

The field has a lowest frequency, and it is the rest frequency:

$$
f = \exp\left(-i\theta_{\mathrm{rst}}\right) = \exp\left(-i\theta_{\mathrm{pwt}}\right),
\qquad
\omega_m = 2\pi\nu_m .
$$

At $\vec\nu_\Phi = 0$ the dispersion relation $\nu_t^{\prime\,2} = \nu_{\Phi}^{2}+\nu_m^{2}$ gives $\nu_t^{\prime} = \pm \nu_m$, and $\lvert \nu_t^{\prime}\rvert\ge \nu_m$ on every branch. So $f$ is the zero-momentum solution and the bottom of the frequency spectrum: no solution oscillates more slowly, and every positive-frequency solution carries this factor.

The two angles are one angle read in two variables: $\theta_{\mathrm{rst}}=2\pi\nu_m r'_t$ in the material length and $\theta_{\mathrm{pwt}}=\omega_m t'$ in the material time, equal because $r'_t$ and $t'$ are the same length and $\omega_m=2\pi\nu_m$. Both are real, being a real wave number or frequency times a real interval, so $f$ is a central phase of unit modulus with no vector part.

Dividing it out is exact. Since $\frac{\partial f}{\partial r'_t} = -2\pi i \nu_m f$,

$$
\frac{\partial^{2}}{\partial {r'_{t}}^{2}}\left(f\chi\right) = f\left(\frac{\partial^{2}\chi}{\partial {r'_{t}}^{2}} - 4\pi i \nu_m\,\frac{\partial\chi}{\partial r'_t} - 4\pi^{2}\nu_m^{2}\chi\right),
$$

and the last term is exactly the mass term of $\Box_\Phi-4\pi^{2}\nu_m^{2}$. The two cancel, and

$$
\boxed{\;
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\left(f\chi\right)
= f\left(-\frac{\partial^{2}}{\partial {r'_{t}}^{2}} + 4\pi i \nu_m\,\frac{\partial}{\partial r'_t} + \Delta_\Phi\right)\chi\;}.
$$

The cancellation is identical, not asymptotic, and no solution is lost: $f$ has unit modulus, so the substitution $\tilde\Xi\mapsto\chi = f^{-1}\tilde\Xi$ is invertible. What it costs is order, not accuracy — the second derivative in $r'_t$ is still there, and $\nu_m$ has moved from a constant term to a coefficient on the first derivative.

Two properties of $f$ matter later. It is a central scalar, so it commutes with the quaternion units, acts on the four coefficients alike, and preserves each sector: $f\chi_{\Psi}\in\mathbb{B}_{\Psi}$ and $f\chi_{\Phi}\in\mathbb{B}_{\Phi}$. And $f^{*} = f^{-1}$, so the Hermitian norm $2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ is unchanged. It is therefore not multiplication by $i$, which exchanges the sectors, and not complex conjugation, which reverses the frequency.

The one quantity that does change is the conserved density, because the density is quadratic and carries a derivative. With $\tilde\Xi = f\chi$, $\frac{\partial}{\partial r'_t}(f\chi) = f\left(\frac{\partial\chi}{\partial r'_t} - 2\pi i\nu_m\chi\right)$. Substituting in the definition of $\rho$, the terms carrying $\partial\chi$ reproduce $\rho[\chi]$, and the terms carrying $\nu_m$ combine to $-4\pi i\nu_m\lvert\chi\rvert^{2}$, which the prefactor $i/(4\pi\nu_m)$ turns into $+\lvert\chi\rvert^{2}$; hence

$$
\rho\left[f\chi\right] = \rho\left[\chi\right] + \lvert\chi\rvert^{2}.
$$

The added term is the density the rest mode carries by itself. The sign rule is untouched: $\rho$ follows the sign of $\nu_t^{\prime}$, not of the excess $\Omega$ defined below.

## The Non-Relativistic Limit

**The method, and where it is stated.** The limit is stated once, in *The Three Wavenumbers of a Particle* §*The Non-Relativistic Limit*, and it is one rule: keep the excess of $\gamma$ to order $\beta^{2}$ in the temporal slot and drop it in the vector slot, which is the same act as dropping $\Omega^{2}$ from the exact relation $\nu_{\Phi}^{2}=2\nu_m\Omega+\Omega^{2}$. Nothing in the rule is specific to a field. What the field adds is one step, from a number on each mode to an operator on the field, and that step is the whole of this section.

**The general result, applied.** The solutions are superpositions of the plane waves of §*Plane Waves and the Dispersion Relation*,

$$
\tilde\Xi \propto \exp\left(2\pi i\left(\vec\nu_\Phi\cdot\vec r - \nu_t^{\prime}r'_t\right)\right),
\qquad
\nu_t^{\prime} = \sqrt{\nu_{\Phi}^{2}+\nu_m^{2}} .
$$

The envelope $\chi$ of the previous section carries the excess wave number instead of the full one, since $e^{-2\pi i\nu_t^{\prime}r'_t}=f\,\chi$ with $f$ the rest-mass phase and $\chi=\exp(-2\pi i\Omega r'_t)$. The expansion of the wavenumbers article then gives

$$
\Omega = \frac{\nu_{\Phi}^{2}}{2\nu_m}-\frac{\nu_{\Phi}^{4}}{8\nu_m^{3}}+\cdots ,
$$

with the parameter $\Omega/(2\nu_m)$ and the relative error $-\Omega/(2\nu_m+\Omega)$ tabulated there. Keeping the leading term, $\Omega=\nu_{\Phi}^{2}/2\nu_m$, which is the non-relativistic kinetic energy. That is the entire use of the general result. Nothing is re-derived here, and no further expansion is made.

**From a number to an operator.** The truncated $\Omega$ is a number on each mode, and a number becomes an operator when $\nu_{\Phi}^{2}\to-\Delta_\Phi/(4\pi^{2})$. On a plane wave the two agree by construction,

$$
-\frac{1}{4\pi\nu_m}\,\Delta_\Phi\chi
= -\frac{1}{4\pi\nu_m}\left(-4\pi^{2}\nu_{\Phi}^{2}\right)\chi
= \frac{\pi\nu_{\Phi}^{2}}{\nu_m}\,\chi
= 2\pi\Omega\chi ,
$$

and the plane waves are complete, so the first-order relation $\frac{\partial\chi}{\partial r'_t}=-2\pi i\Omega\chi$ of the wavenumbers article holds between operators:

$$
i\,\frac{\partial\chi}{\partial r'_t} = -\frac{1}{4\pi\nu_m}\,\Delta_\Phi\chi ,
\qquad\text{that is}\qquad
i\,\frac{1}{2\pi}\frac{\partial\chi}{\partial t'} = -\frac{1}{8\pi^{2}\nu_m}\,\Delta_\Phi\chi .
$$

The second form is the free Schrödinger equation with the mass that entered the Klein–Gordon equation, and it is the free-layer article's scalar line. Its generator is $\tilde H_{\Psi,\mathrm{ham}}=-\frac{1}{8\pi^{2}\nu_m}\Delta_\Phi\in\mathbb{B}_{\Psi}$: the generator is informational and the central $i$ that carries it into the material sector sits in the coefficient, exactly as in the parent article. The limit's criterion — which small parameter controls it, and how it differs from the one-particle condition — is *The Klein–Gordon Equation in the Non-Quantum Limit*, and the polar reading of the same limit is *The Klein–Gordon Equation in Biquaternionic Polar Variables* §*The Non-Relativistic Limit*; neither is repeated here.

**Why the order is one.** The relation is first order in $r'_t$ because its symbol is the truncated $\Omega$ and $\Omega$ is linear in the excess. The Klein–Gordon equation is second order because its symbol is $\nu_t^{\prime\,2}$, which the split writes as $(\nu_m+\Omega)^{2}$ and which contains $\Omega^{2}$. Dropping the $\Omega^{2}$ term of the dispersion relation and lowering the order of the equation are one operation: the order of the equation is the degree of its symbol in the excess.

**What is left out.** The negative branch has $\Omega\approx-2\nu_m$, so no ratio in it is small and the expansion does not apply; that branch is reached by factoring $\exp(+i\theta_{\mathrm{rst}})$ instead, and antiparticles are not treated here. And the field is a scalar, so the limit lands on the scalar Schrödinger equation, the spin-$0$ case of the parent article's spinor equation, whose module and flows are untouched. The scalar sector is consistent with the parent, not identical to it.

## What the Form Adds and What It Relabels

Stated plainly, the biquaternion form of the scalar Klein–Gordon equation is a **relabelling** for the equation itself. The operator $\Box_\Phi$ is central and scalar, the field is one complex scalar, the equation is one complex equation, the dispersion relation is the textbook one, and no prediction is added. The field, the current, and the two defects are the standard ones.

Three things are genuinely rearranged rather than renamed.

1. **The wave operator is a biquaternion norm.** $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ is the biquaternion norm of the gradient biquaternion, and the mass-shell condition is the same biquaternion norm on the four-wavevector, $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}= -\nu_m^{2}$. The equation and its on-shell condition are both statements about $\langle \cdot\rangle_{\natural}$.

2. **The current's home is explicit.** The conserved four-current lies in $\mathbb{B}_{\Phi}$, and conservation is $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi})=0$, the same scalar pairing that appears in the framework's $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$ pairing formula. The continuity equation is a scalar projection of a stronger biquaternion equation.

3. **The two "imaginary" operations are separated.** Making the Klein–Gordon structure explicit forces the distinction between the central $i$ (sector-exchanging, frequency-preserving, the complex structure) and complex conjugation $\bar{\cdot}$ (sector-preserving, frequency-reversing, the particle–antiparticle map). The framework's trap is to read the second-order conjugate pair through the sector split; writing the equations down shows the split cannot carry it.

The honest bottom line is a negative result about the framework's central structural claim in this case. The second-order relativistic equation does not organize itself by $\mathbb{B}_{\Phi}/\mathbb{B}_{\Psi}$; it needs the spinor doubling that the Dirac article develops, and that doubling is representation-theoretic rather than a property of the two real fixed-point subspaces. Where the sector split does appear — the $i$-intertwiner between a Hermitian object and its generator — it acts as the parent article's complex structure, and it converts the two sectors into one another rather than separating particle from antiparticle.

## Open Questions

1. **Two interpretations of "conjugate pair."** This article reads the conjugate pair as $(\tilde\Xi,\tilde\Xi^{*})$ — the particle/antiparticle pair, complex conjugation. A second reading is the Hamiltonian pair $(\tilde\Xi,\partial/\partial R_t\,\tilde\Xi)$ — field and conjugate momentum. The two are inequivalent, and the choice changes which part of the algebra is invoked (complex conjugation versus the $i$-intertwiner). This article takes the first reading because it is the one connected to the two physical defects, but the second is defensible and is flagged rather than decided.

2. **Could a sector pairing be intended after all?** If the framework claim were that $\mathbb{B}_{\Psi}$ hosts $\tilde\Xi$ and $\mathbb{B}_{\Phi}$ hosts $\tilde\Xi^{*}$, then the algebras above say this requires a convention in which complex conjugation, not Hermitian conjugation, is the sector-defining involution, and in which multiplication by $i$ does not exchange the sectors. That is a different set of fixed-point subspaces than the one the framework fixes, and adopting it would change the conclusions, so it is recorded here and not decided.

3. **Which first-order structure is canonical?** The scalar Klein–Gordon operator has no scalar square root in $\mathbb{B}$, but it has the spinor square root $\tilde\nabla_\Phi$ with the linear value-mixing mass term. Whether that is the *only* admissible first-order-isation, or whether a different one exists that stays closer to the sector split, is not settled here.

4. **The local complex structure.** The parent article leaves open whether the $i$ of the Schrödinger equation remains global when the complex structure is made local, that is when the coefficients of the algebra are allowed to vary from event to event. The same question attaches to the Klein–Gordon imaginary unit, since the phase $i\,\mathrm{Sc}2\pi \tilde{P}_{\Phi}\,\tilde{R}_{\Phi}^{\natural}$ is central while a varying coefficient is not. This is inherited from the parent, not resolved here.

5. **Second quantization in the biquaternion framework.** The resolution of both defects is to quantize the field, with $\tilde\Xi$ and $\tilde\Xi^{*}$ becoming operators. Whether the biquaternion structure adds anything to that procedure, or is again a relabelling of the complex scalar field's second quantization, is open.

6. **A factorable massive operator.** The vector-coefficient operator $\Box_A + (\vec F,\vec F) + 2i(\vec F,\vec\nabla_\Phi)$ factors into first-order operators and has a light-cone kernel, but its mass and its directional term cannot be separated. Is there a class of *massive* scalar operators with elementary kernels that is not obtained by this compensated construction — or, equivalently, is the price of factorisability always a compensating first-order term? The construction also raises whether the compensated operator has a **physical interpretation** of its own, rather than being a device for solving the first-order system.

## Verification

**The two branches solve one equation.** A case away from $\vec\nu_\Phi=0$, where a sign error would hide, was evaluated on a grid: $\nu_m=0.4$, $\vec\nu_\Phi=(0.3,-0.15,0.1)$, so that $\nu_t^{\prime}=0.531507$, $\omega=3.339559$. A cosine of each sign of $\omega$ was substituted into $\Box_\Phi\tilde\Xi-4\pi^{2}\nu_m^{2}\tilde\Xi$ with second differences, over the interior of the grid so that no boundary is met. The largest residual relative to $\lvert 4\pi^{2}\nu_m^{2}\rvert$ was $1.46\times10^{-2}$ at $n=10$ and $3.65\times10^{-3}$ at $n=20$, a ratio of $3.99$: the residual is the discretisation error and falls as $h^{2}$, so both branches solve the one equation exactly.

**The current.** With the normalisation stated in §*The Conserved Current and the Two Defects*, the divergence identity is

$$
\partial/\partial r'_t\,\rho+\sum_{\imath\in\{x,y,z\}}\partial/\partial r_{\imath}\,j_{\imath}
= \frac{1}{2\pi\nu_m}\,\mathrm{Im}\,\mathrm{Sc}\!\left[\tilde\Xi^{*}\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde\Xi\right],
$$

and the right-hand side vanishes on shell, which is the continuity equation. The identity was checked off shell on a grid of $20^{4}$ points carrying two modes, one of them off shell, with the two sides agreeing to $2.1\times10^{-15}$ at every interior point. The coefficient is what the stated normalisation gives: a current rescaled by a constant has its divergence rescaled by the same constant, so the prefactor is not free once $\rho$ is fixed.

**The non-relativistic limit.** The truncated $\Omega$ and the operator $-\Delta_\Phi/(4\pi\nu_m)$ were compared on a plane wave and agreed to machine precision, at the one-term accuracy of the expansion, which is $1.5\times10^{-3}$ for $\nu_{\Phi}/\nu_m=1/10$.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the two values the real field carries, and the projection read is the sign of the frequency.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The Klein–Gordon equation in biquaternionic form is

$$
\left(\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}- 4\pi^{2}\nu_m^{2}\right)\tilde\Xi = 0,
\qquad
\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = \Box_\Phi = \Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2,
$$

with the value in the centre, $\tilde\Xi=\xi\,e_t$. Because $\Box_\Phi$ is central and scalar, the equation on the centre is the one complex equation $(\Box_\Phi-4\pi^{2}\nu_m^{2})\xi=0$, and the biquaternion writing is for the scalar field a relabelling. A value that leaves the centre decomposes the same operator into four decoupled scalar equations, and that is four fields rather than one.

Being second order in time, the equation has two frequency branches and requires both $\tilde\Xi$ and $\tilde\Xi^{*}$. Its dispersion relation is $\omega^2 = 4\pi^{2}\left(\nu_{\Phi}^{2} + \nu_m^{2}\right)$, that is $\nu_t^{\prime\,2}=\nu_{\Phi}^{2}+\nu_m^{2}$, which is the mass-shell condition $\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}= -\nu_m^{2}$ read on the wave number, and the phase of a plane wave is the scalar part $\mathrm{Sc}(\tilde\Upsilon_{\Phi}\tilde{R}_\Phi^{\natural}) = \vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)-\nu_t^{\prime} r'_t$. Both branches solve the one equation, and neither can be removed by choosing $\vec\nu_\Phi$ or $m$. The conserved current $\tilde{J}_{\Phi} = i\rho\,e_t + \vec j$ lies in $\mathbb{B}_{\Phi}$ and satisfies $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi})=0$, but its scalar component $\rho$ has the sign of the frequency and is not positive definite; together with the absence of a one-particle interpretation, this is the two-fold defect the equation has always had, and the biquaternion notation neither removes nor disguises it.

The central structural question has a negative answer. The second-order structure does **not** fit the $\mathbb{B}_{\Phi}/\mathbb{B}_{\Psi}$ split naturally. Since $\Box_\Phi$ is central, the split decouples the equation into two sectors hosting two copies of the same real solution space, exchanged by multiplication by $i$; the $\mathbb{B}_{\Phi}$ part of a solution is the $i$-image of an $\mathbb{B}_{\Psi}$ solution, so the pairing is the real/imaginary-part split of a complex field, not a conjugate pair. The conjugate pair is complex conjugation, which preserves both sectors, and the doubling the equation actually needs is the spinor-module doubling of the first-order square root $\tilde\nabla_\Phi$, whose mass term is the linear coupling of the two values. That doubling is representation-theoretic, not the real fixed-point decomposition. The non-relativistic limit is the general one of *The Three Wavenumbers of a Particle*, applied to this field, and it needs one preliminary step: the rest-mass phase $f = \exp(-i\theta_{\mathrm{rst}})$, which is itself the zero-momentum solution, is divided out, and the mass term then cancels exactly. The limit is then the leading term of an expansion of $\nu_t' = \sqrt{\nu_{\Phi}^{2}+\nu_m^{2}} = \nu_m+\Omega$, with $\Omega = \nu_{\Phi}^{2}/2\nu_m$, so that $p^{2}/2m=2\pi\Omega$ with $p=2\pi\nu_{\Phi}$ and $m=2\pi\nu_m$; the term dropped is $\Omega^{2}/2\nu_m$, and the ratio of dropped to kept is $\nu_{\Phi}^{2}/(4\nu_m^{2})=v^{2}/4$. What remains is the free Schrödinger equation, $i \frac{1}{2\pi}\,\frac{\partial\chi}{\partial t'} = -\frac{1}{8\pi^{2}\nu_m}\Delta_\Phi\chi$, with the same central scalar imaginary $i$; the two articles use one complex structure and no competing unit, and no second-order remnant is left behind.

One exception to the obstruction is imported from the literature and kept separate from the framework's own operator. For a *vector* structural coefficient $\vec F$ the second-order operator $\Box_A + (\vec F,\vec F) + 2i(\vec F,\vec\nabla_\Phi)$ does factor into two first-order operators, and its fundamental solution is a weighted $\delta$-layer on the light cone rather than a Bessel-type kernel. The factorisation is paid for by the directional term: the mass $(\vec F,\vec F)$ and $2i(\vec F,\vec\nabla_\Phi)$ arrive together and cannot be separated, so the result is not a square root of the framework's massive scalar operator. It is a structural fact about the compensated operator, recorded here because it is the sharpest known contrast with the scalar obstruction.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$, $\vec e_{\imath} \vec e_{\jmath} = \varepsilon_{\imath\jmath k}\vec e_{\imath}$ |
| $i$ | Scalar imaginary, central, $i^2 = -e_t$ |
| $\mathbb{B}_{C}$ | Complex scalar line $\operatorname{span}_{\mathbb{R}}\{e_t, ie_t\}$; the centre |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian subspace (material); home of the four-current $\tilde{J}_{\Phi}$ |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (informational); home of the Hamiltonian |
| $\mathbb{B}_{H}$ | Real quaternion subspace; fixed points of $\bar{\cdot}$ |
| ${}^{\natural},\;\bar{\cdot},\;{}^{*},\;{}^\flat$ | Quaternion, complex, Hermitian, anti-Hermitian conjugation |
| $\tilde\nabla_\Phi = e_t\partial/\partial R_t + \sum_{\imath} \vec e_{\imath}\partial/\partial R_{\imath}$ | Biquaternionic gradient |
| $(\tilde\nabla_\Phi)^{\natural} = e_t\partial/\partial R_t - \sum_{\imath} \vec e_{\imath}\partial/\partial R_{\imath}$ | Quaternion-conjugate gradient |
| $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= \Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2$ | d'Alembertian |
| $\tilde\Xi = \Xi_t e_t + \Xi_x \vec e_x + \Xi_y \vec e_y + \Xi_z \vec e_z$ | Biquaternion-valued Klein–Gordon field; each coefficient $\Xi_{\imath}$ complex |
| $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Four-position biquaternion |
| $\tilde\Upsilon_{\Phi} = i\,\nu_t^{\prime}e_t + \vec\nu_\Phi =\tilde P_{\Phi}$, $\nu_t^{\prime}=\omega/(2\pi)$, $\nu_{\Phi}=\lvert\vec\nu_\Phi\rvert$ | Four-wavevector biquaternion and its two coordinates |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm |
| $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}= -\nu_m^{2}$ | Mass-shell condition |
| $\tilde{J}_{\Phi} = i\rho\,e_t + \vec j$ | Conserved four-current |
| $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi}) = 0$ | Conservation law |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Trace reading of the scalar pairing |
| $1/(2\pi\nu_m)$ | The mass length, $\frac{1}{2\pi\nu_m}$; the coefficient $\nu_m=m$ is its reciprocal |
| $f = \exp(-i\theta_{\mathrm{rst}})$ | Rest-mass phase; the zero-momentum solution, $\Box_\Phi f = 4\pi^{2}\nu_m^{2}f$, $\lvert f\rvert=1$, $f^{*}=f^{-1}$ |
| $\omega_m = 2\pi\nu_m$ | Rest-energy frequency of the field |
| $\chi = e^{i\theta_{\mathrm{rst}}}\tilde\Xi$ | Field with the rest-mass phase divided out; the envelope |
| $\Omega = \nu_t^{\prime}-\nu_m$ | Excess time wave number; $\Omega = \sqrt{\nu_{\Phi}^{2}+\nu_m^{2}}-\nu_m = \nu_{\Phi}^{2}/2\nu_m+\cdots$ |
| $c=1$ | Speed of light, in the original Planck units; no formula of this article carries it |
| $\vec F$, $\vec\nabla_{+} = \partial/\partial \tau + i\vec\nabla_\Phi$, $\vec\nabla_{-} = \partial/\partial \tau - i\vec\nabla_\Phi$, $\Box_A = \partial^2/\partial \tau^2 - \Delta_\Phi$ | Constant complex-vector structural coefficient of the biwave system (Alexeyeva) and its operators; $\Box_A$ is minus this article's $\Box_\Phi$ |
| $\Box_A + (\vec F,\vec F) + 2i(\vec F,\vec\nabla_\Phi) = (\vec\nabla_{-} - \vec F)(\vec\nabla_{+} + \vec F)$ | The factorable operator of the vector-coefficient case |

## Further Reading

- [Introduction to the Spin-Zero Centre Subspace](the-spin-zero-centre-subspace.html), for the centre as the carrier of the spin-zero field, the sector split of the centre, and the two coupled writings that the carrier separates.
- Walter Greiner, *Relativistic Quantum Mechanics: Wave Equations* (Springer, 1990), for the standard treatment of the Klein–Gordon equation, its current, and its defects.
- J. D. Bjorken and S. D. Drell, *Relativistic Quantum Mechanics* (McGraw-Hill, 1964), for the negative-energy problem and the field-theoretic resolution.
- Steven Weinberg, *The Quantum Theory of Fields, Vol. I* (Cambridge, 1995), for the reinterpretation of $\Xi$ and $\Xi^*$ as particle and antiparticle field operators.
- P. A. M. Dirac, "The quantum theory of the electron," *Proceedings of the Royal Society A* **117** (1928) 610–624, for the first-order square root of the wave operator.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the biquaternion algebra, its conjugations, and its fixed-point subspaces.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the geometric-algebra treatment of the wave equations and their spinor factorisation.
- L. A. Alexeyeva, "Differential algebra of biquaternions. Dirac equation and its generalized solutions," *Progress in Analysis, Proceedings of the 8th Congress of the ISAAC* (Moscow, 2013), pp. 153–161, for the biquaternion formulation of relativistic wave equations.
- [The Klein–Gordon Equation in Biquaternionic Polar Variables](the-klein-gordon-equation-in-biquaternionic-polar-variables.html), for the same equation in the polar word, where it separates into the density and the phase.
- [The Spin-Zero Fluid](the-spin-zero-fluid.html), for the fluid the polar pair describes, and [The Quantum Stress Tensor of the Biquaternion Scalar Field](the-quantum-stress-tensor-of-the-biquaternion-scalar-field.html), for the stress that fluid carries.
- [The Klein–Gordon Equation in the Non-Quantum Limit](the-klein-gordon-equation-in-the-non-quantum-limit.html), for the criterion that controls the limit this article takes in one step.
- The transform of the equation: *The Fourier Transform and the Klein–Gordon Equation in Biquaternionic Form*, for the symbol's zero set and the factorization obstruction read as a rank count, and *The Fourier Transform and the Klein–Gordon Equation in Biquaternionic Polar Variables*, for the transform's phase as the action and the amplitude as what removes the symbol.
