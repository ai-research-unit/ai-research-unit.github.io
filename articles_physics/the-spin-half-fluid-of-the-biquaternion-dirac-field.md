# __The Spin-Half Fluid of the Biquaternion Dirac Field__

----> <a href="../articles_physics_simplified/the-spin-half-fluid-of-the-biquaternion-dirac-field_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The fluid of the Dirac field carries three data at each event — a density, a frame element, and a spin direction — and the frame element is what makes it a spin fluid rather than a dust. The density is $\rho_{\mathrm{num}}$. The frame element is the boost of the polar form, whose square is the four-velocity. The spin direction is the rotor's image of the declared axis. Two labels, one class and one member. The class is the *spin fluid*, a medium whose velocity is not a gradient because it carries an orientation; the member this block treats is the *spin-half* one, the fluid of the Dirac field, whose spin element is $\tilde S_{\Psi}=\varrho\tfrac{h}{4\pi}i\vec s$ and whose weight is therefore $\tfrac12$. The other sections' fluids carry no orientation, and the vector fluid's is a four-vector rather than a rotor; the phrase *spin fluid* is kept for the class wherever the general statement needs it. The current is the density times the frame element, the spin is the density times the rotor, and the angle of the word is read by neither.

The article assembles two results that already exist and derives neither. The polar form of the Dirac equation, with its four factors, its velocity and its spin, is [The Dirac Equation in Biquaternionic Polar Variables](the-dirac-equation-in-biquaternionic-polar-variables.html). The split of the current into a convection part and a spin part is [The Gordon Decomposition of the Dirac Current in Biquaternionic Form](the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.html). Both are cited at the point of use, and the displays below that repeat their formulas are quotations, marked as such.

What the three data are is the previous article's result, and this article takes it as given. *The Spin-Half Fluid and the Takabayasi
Correspondence* matches the density, the frame element and the spin direction against Takabayasi's tensor
variables and grades each match, and it states the non-closure of the four brackets. This article asks what the frame element does when it varies, which is the
kinematical question that non-closure leaves open.

This article is also where the vorticity is treated, and no separate article carries it. The vorticity 2-form, its source in the frame's gradient, its vanishing on the frozen-frame sector, and the scalar case's degeneracy are the four sections below; a reader looking for the spin-half fluid's vorticity will find it here rather than in an article of its own. The arrangement is deliberate: the vorticity is a property of the frame element, and the frame element is this article's first datum.

Three results are new here.

- The scalar field's velocity is the gradient of its action, exactly, so its velocity one-form is closed. The Dirac field's velocity is a unit element squared, so its one-form is closed only in the rigid case. The difference is the whole content of the word "spin fluid".
- Written on the component spelling of the element, the vorticity 2-form is the antisymmetrised gradient of the frame element, and it vanishes exactly where the frame is constant. A spatially varying rapidity is enough to make it non-zero, and the check below exhibits a shear flow with a circulation of $0.434\,556$ against a closed form that agrees to fifteen digits.
- The scalar field has no frame element to vary. Freezing the Dirac frame gives a rigid flow, and a rigid flow is locally a gradient flow. So the gradient sector is the frozen sector, and the Dirac field leaves it as soon as its rapidity or its direction varies.

Two cautions are stated once and used throughout. The first is that *closure* and *rigidity* are different conditions: closure is the vanishing of the antisymmetric part of the velocity's gradient, rigidity the vanishing of the symmetric part. This article is about closure. [Covariant Local Equilibrium and Tolman Temperature](covariant-local-equilibrium-and-tolman-temperature.html) is about rigidity, and a reader who conflates them will read the two articles as contradicting each other. The second is that *rotor* in this article's title names the frame element $\tilde U$ of the word, which the polar article splits into a boost and a spatial rotor. Where the split matters, the two factors are named separately and the frame element is not called a rotor.

The word of the field is

$$
\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U,
\qquad
\varrho=\lvert\langle\tilde\Xi\rangle_{\natural}\rvert^{1/2}>0,
\qquad
\tilde U=\frac{\tilde\Xi}{\varrho\,e^{i\theta_{\mathrm{pha}}}},
$$

with $\varrho$ the scale, $e^{i\theta_{\mathrm{pha}}}$ the central phase, $\tilde U$ a unit element, and the four parameters of the word the scale, the central angle, the rapidity and the spatial rotor's angle. The proper density of this category is $\rho_{\mathrm{num}}=\langle\tilde\Xi\rangle_{\natural}=\varrho^{2}$. The three letters are the corpus's and they are not interchanged. The scale is $\varrho$, a real number greater than zero; the complex modulus is $\varrho\,e^{i\theta_{\mathrm{pha}}}$ and is never a bare letter; the density is $\rho_{\mathrm{num}}=\varrho^{2}$. This article, the polar article and the fluid articles all use these three names in this wayeat.

## The Polar Data of the Fluid

### The frame element is the velocity's square root

The four-velocity is the inverse square of the frame element, and that is the fact the whole article turns on. The polar article proves

$$
\tilde V_{\Phi}=ic\,\tilde U_{\Psi,\mathrm b}^{-2}=\gamma\bigl(ic\,e_t+\vec v\bigr),
\qquad
\vec v=c\tanh\theta_{\mathrm{rpd}}\,\vec u_{\mathrm b},
\qquad
\gamma=\cosh\theta_{\mathrm{rpd}},
\qquad
\langle\tilde V_{\Phi}\rangle_{\natural}=-c^{2}.
$$

The square is not decoration and it is not an error of the display. A velocity is bilinear in the spinor, so the frame enters it twice; the word deposits the boost once in the frame and twice in the four-vector. The conventions record the factor of two as the commonest error in the corpus, and the polar article's §*The boost is the four-velocity* is where the factors are counted. This article takes the display as given.

The norm being $-c^{2}$ is stronger than the corresponding statement for the scalar field. There the four-velocity is a unit element only where the quantum potential vanishes, because the scalar velocity is a gradient and a gradient of a solution is not automatically on the mass shell; here the frame element is invertible by construction, so the velocity is invertible wherever the field is non-zero. The density is a separate factor and carries no part of the normalisation.

### The spin is the rotor's image of the axis

The spin element is the density times $\frac{1}{2\pi 2}$ times the rotor's image of the declared axis. The polar article proves

$$
\tilde S_{\Psi}=\varrho\,\frac{1}{4\pi}\,i\,\vec s,
\qquad
\vec s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural},
\qquad
\vec s^{2}=-e_t,
$$

with $\tilde u_{\mathrm r}$ the spatial rotor. In this category's letters the prefactor is $\rho_{\mathrm{num}}^{1/2}$, the scale; the spin direction $\vec s$ is a unit real vector, the element is Hermitian because of the central $i$, and the declared axis $\vec e_z$ does not survive: only its image does.

Three absences are exact and each has a reason. The central angle is absent, because $\natural$ does not conjugate it and the product cancels it. The boost is absent, because a boost does not rotate a spin direction in the rest frame, and the word respects that by putting the spin in the factor the boost leaves alone. And the declared axis is absent, because the rotor's image is what the field carries; a reader who wants a preferred axis of the algebra will not find one, and the absence is the algebra's way of saying that the axis is a convention of the frame and not a property of the field.

### The current, and the bilinear that is not the current

The current is the density times the frame element. The polar article proves

$$
\tilde J_{\Phi}=\rho_{\mathrm{num}}\,\tilde V_{\Phi}=ic\gamma\rho_{\mathrm{num}}\,e_t+\rho_{\mathrm{num}}\gamma\vec v,
$$

so the temporal slot is the charge density $ic\gamma\rho_{\mathrm{num}}$ and the spatial part is the current density $\rho_{\mathrm{num}}\gamma\vec v$. The current reads four parameters — the scale, the rapidity and the two angles of the direction — and it reads neither the central angle nor the spatial rotor.

The algebra's own bilinear is not this current, and the polar article proves why: $i\tilde\Xi\tilde\Xi^{*}$ leaves the boost in place and cancels the rotor, so it carries the velocity twice; the outer $i$ then reverses the spatial part, so the bilinear is the current of the mirror image of the motion. The conserved current needs the velocity once and a fixed timelike direction once, and the fixed direction is the odd element the even algebra does not contain. That is a negative result about the algebra and not about the physics: the standard theory has its conserved current, and the word exhibits it as the density times a frame factor.

### The Gordon split

The current separates into a transport part and a magnetisation part. The Gordon article proves, for a solution,

$$
\bar{\tilde\Xi}\,i\,e_{\imath}\,\tilde\Xi\,\vec e_{\mathrm{spt}(\imath)}
=\frac{i}{4\pi\nu_m}\Big(\bar{\tilde\Xi}\,\partial_{\imath}\tilde\Xi-\overline{\partial_{\imath}\tilde\Xi}\,\tilde\Xi\Big)
+\frac{1}{2\pi\nu_m}\sum_{\jmath}\varepsilon_{\jmath}\,\partial_{\jmath}\Big(\bar{\tilde\Xi}\,\Sigma_{\imath\jmath}\tilde\Xi\Big),
$$

with $\Sigma_{\imath\jmath}$ the spin generator. The first term is the convection current and carries the field's own first derivative; the second is the divergence of the antisymmetric spin density and is a bound current: it is conserved by antisymmetry alone, contributes nothing to the total charge, and cannot be removed from the magnetic moment. The article's own words are that the split separates a transport current from a magnetisation current, and not a conserved piece from a non-conserved piece.

For the fluid this is the statement that the density times the frame element is not the whole story. Part of what flows is the spin's own bound current, and the next sections say where that current meets the frame's vorticity and where the two parts company.

## The Flow Is Not a Gradient

### The scalar case is a gradient, exactly

The scalar field's velocity is the gradient of its action at every event, so its velocity one-form is closed identically. In the polar form of the Klein–Gordon equation the momentum is

$$
\tilde P_{\Phi}=\tilde\nabla_\Phi S_{\tilde\Xi},
\qquad
\tilde V_{\Phi}=\frac{\tilde P_{\Phi}}{m},
\qquad
v_{\Phi,\imath}=\frac{1}{m}\frac{\partial S_{\tilde\Xi}}{\partial R_{\imath}},
$$

and the last display is the component spelling of the element, on the pattern of $\nu_{\Phi,\imath}$. The index stays low and labels a direction. Since partial derivatives commute,

$$
\frac{\partial v_{\Phi,\imath}}{\partial R_{\jmath}}-\frac{\partial v_{\Phi,\jmath}}{\partial R_{\imath}}
=\frac{1}{m}\left(\frac{\partial^{2}S_{\tilde\Xi}}{\partial R_{\jmath}\partial R_{\imath}}-\frac{\partial^{2}S_{\tilde\Xi}}{\partial R_{\imath}\partial R_{\jmath}}\right)=0 .
$$

The scalar flow is therefore closed: it is the gradient of a single function, and every closed-loop integral of it is fixed by the winding of the action. That is the fact *The Nodal Set and Quantized Circulation* uses, and it is exact for every solution and not only for a plane wave. The qualification the scalar article carries is that the four-velocity is invertible only where the quantum potential vanishes; the closure does not depend on that qualification and holds everywhere the action is defined.

### The Dirac case is a frame

**The Dirac velocity is a unit element squared, and the square of a unit element is not the derivative of anything.** The display quoted above says $\tilde V_{\Phi}=ic\tilde U_{\Psi,\mathrm b}^{-2}$. There is no scalar function whose gradient this is, for a reason of counting: a unit timelike element has three independent parameters, the rapidity and the two angles of its axis, and a gradient $\partial_{\imath} S$ has one function of the four coordinates. Four equations cannot be solved by one function unless the four are tied by three conditions, and the conditions are exactly the vanishing of the vorticity.

The counting is worth writing out because it is the whole obstruction. A closed one-form on four coordinates has, at each event, four components subject to the six conditions $\partial_{\imath} v_{\jmath}=\partial_{\jmath} v_{\imath}$; the solution set is one function. The velocity of the word has four components subject to one condition, $\langle\tilde V_\Phi\rangle_{\natural}=-c^{2}$, so it has three functions of the four coordinates. The gap between three and one is two functions at each event, and those two functions are what the word "spin fluid" names. The scalar field has one function, its action, and no gap.

The two functions have a classical name and the medium has a classical type. Two functions beyond a gradient is the count of a Clebsch pair: a velocity that is not a gradient reads $\vec\nabla_\Phi\xi_{\mathrm{pot},\mathrm{clb}}/m+\alpha_{\mathrm{clb}}\vec\nabla_\Phi\beta_{\mathrm{clb}}/m$, and its vorticity is the wedge of the pair — in the case where that wedge is the whole vorticity, which is the rank-two case and the only rotational case three dimensions allows. The rank question is settled two paragraphs below, in §*What the Clebsch reading tells*: the vorticity proper is rank two for every solution, and only the raw derivative reaches higher, through the acceleration. What no pair supplies is the orientation, which the Dirac field carries as the rotor and which a classical fluid does not have at all. A medium with a velocity and an independent orientation is a Cosserat medium, a micropolar fluid, and in its relativistic form the Weyssenhoff–Raabe spin fluid; the classical fluid is its constrained case, in which the orientation is locked to the velocity gradient and the stress is symmetric. The kinematics of the spin-half fluid are those of the general member, and [The Clebsch Potentials and the Rank of the Vorticity](the-clebsch-potentials-and-the-rank-of-the-vorticity.html) carries the identification with the count.

### The closure test, written out

The Dirac velocity is closed only in the rigid case. Take the component spelling of the element, $v_{\Phi,t}=ic\gamma$ and $v_{\Phi,k}=\gamma v_{\imath}$, with $\gamma=\cosh\theta_{\mathrm{rpd}}$ and $\vec v=c\tanh\theta_{\mathrm{rpd}}\,\vec u_{\mathrm b}$. Closure requires $\partial_{\imath} v_{\Phi,t}=\partial_t v_{\Phi,k}$, that is,

$$
ic\,\frac{\partial\gamma}{\partial r_{\imath}}
=\frac{\partial}{\partial r'_t}\bigl(\gamma v_{\imath}\bigr),
\qquad
\text{and}\qquad
\frac{\partial}{\partial r_j}\bigl(\gamma v_{\imath}\bigr)=\frac{\partial}{\partial r_{\imath}}\bigl(\gamma v_j\bigr).
$$

The first pair is the statement that the rapidity does not vary in space unless it also varies in time in a compensating way; for a static flow it forces $\partial_{\imath}\gamma=0$. The second triple is the ordinary statement that the spatial current density $\gamma\vec v$ is curl free. Neither is implied by the Dirac equation. So the general solution has a velocity that is not closed, and the two conditions are the two functions of the counting above.

A rigid flow is closed. If $\tilde U$ is constant then $\tilde V_\Phi$ is constant, and a constant one-form is exact: it is the gradient of a linear function. So the frozen-frame sector sits inside the gradient sector, and the inclusion is strict in the other direction only for the scalar field, which has no frame at all.

## Vorticity and Its Source

### The vorticity 2-form

The vorticity is the antisymmetrised gradient of the velocity's component spelling. Define

$$
\omega_{\imath\jmath}=\frac{\partial v_{\Phi,\jmath}}{\partial R_{\imath}}-\frac{\partial v_{\Phi,\imath}}{\partial R_{\jmath}},
$$

with both indices low, as the frame conventions require, and with the four directions the four coordinates. The definition is the component spelling of the element and not a tensor's slot: the four numbers $v_{\Phi,\imath}$ are the four coefficients read in the frame, and $\omega$ is their curl. The three purely spatial components are the curl of the current density $\gamma\vec v$ up to the sign of the metric, and the three mixed components are the time derivative of the current density less the spatial gradient of the energy slot $ic\gamma$.

The vorticity vanishes for the scalar flow and need not vanish for the Dirac flow. For the scalar field the first display of the previous section gives $\omega_{\imath\jmath}=0$ identically. For the Dirac field the general field gives $\omega\ne0$, and the content of this section is to name its source.

### The frame's gradient is the source

**The vorticity is the frame element's logarithmic derivative, read through the velocity.** Write $\tilde V_{\Phi}=ic\tilde U^{-2}$ with $\tilde U$ the boost factor. Differentiating,

$$
\frac{\partial\tilde V_{\Phi}}{\partial R_{\imath}}
=-ic\left(\tilde U^{-1}\frac{\partial\tilde U}{\partial R_{\imath}}\tilde U^{-2}
+\tilde U^{-2}\frac{\partial\tilde U}{\partial R_{\imath}}\tilde U^{-1}\right),
$$

using $\partial_{\imath}\tilde U^{-1}=-\tilde U^{-1}(\partial_{\imath}\tilde U)\tilde U^{-1}$ twice. Each bracket is a product of the frame element with its own logarithmic derivative $\tilde U^{-1}\partial_{\imath}\tilde U$, which is the object a connection is made of. So the gradient of the velocity is built from the frame's connection and nothing else: where the frame is constant, the velocity is constant and the vorticity vanishes; where the frame varies, the vorticity is the antisymmetrised image of that variation.

That is the precise sense in which the vorticity is sourced by the frame's gradients. The source is not the density — the density cancels out of the velocity entirely — and it is not the central angle, which no bilinear reads. It is the variation of the frame element, and the frame element carries the rapidity and the direction between them.

### The shear flow, and the check

A spatially varying rapidity is enough. Take a frame whose axis is fixed along $\vec e_y$ and whose rapidity varies with $r_x$ only:

$$
\theta_{\mathrm{rpd}}(r_x)=0.4+0.2\sin(1.3\,r_x),
\qquad
\vec u_{\mathrm b}=\vec e_y,
\qquad
v_{\Phi,y}(r_x)=c\sinh\theta_{\mathrm{rpd}}(r_x),
$$

the last equality being $\gamma v_y=c\cosh\theta_{\mathrm{rpd}}\tanh\theta_{\mathrm{rpd}}=c\sinh\theta_{\mathrm{rpd}}$. Then

$$
\omega_{xy}=\frac{\partial v_{\Phi,y}}{\partial r_x}=c\cosh\theta_{\mathrm{rpd}}\,\frac{\partial\theta_{\mathrm{rpd}}}{\partial r_x}\ne0,
$$

and the flow has a circulation around any loop in the $xy$ plane that spans a difference of rapidity. The check was run with $c=2$ and the rapidity profile above. At $r_x=0.2$, $0.7$ and $1.1$ the difference quotient of $v_{\Phi,y}$ and the closed form $c\cosh\theta\,\partial\theta/\partial r_x$ agreed to $1.1\times10^{-10}$ or better, with two of the three agreeing to the last bit. The circulation of the flow, $\oint v_{\Phi,y}\,dr_x$ around the unit square $0\le r_x\le1$, $0\le r_y\le1$ and equal by Stokes to $\int\!\int\omega_{xy}\,dr_xdr_y$ over it, was $0.434\,555\,977\,568\,337$ against the closed form $c[\sinh\theta(1)-\sinh\theta(0)]=0.434\,555\,977\,568\,337$, agreeing to all fifteen digits printed. The same loop on the scalar flow of a quadratic action gave a curl of exactly zero.

So the vorticity is real, it is produced by the frame's gradient alone, and the scalar sector cannot produce it. That is the difference the title of this article names.

### What the vorticity is not

It is not the spin. The spin direction is the rotor's image of the axis, and the vorticity is the curl of the velocity. The two are independent parameters of the word, and the field equation is what ties them; this article does not solve that tie, and the articles on spin fluid physics and on the Frenkel condition take it up. What can be said without solving it is that a fluid whose vorticity and whose spin direction are unrelated at each event is a legitimate solution of the kinematics, and that a fluid closure has to add the relation.

It is not the magnetic field. The Gordon spin term is a magnetisation current and the vorticity is a flow property. The two meet in the antisymmetric part of the stress, which is where a spin fluid differs from a dust; the stress element of [The Quantum Stress Tensor of the Biquaternion Scalar Field](stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.html) is symmetric by construction, so the antisymmetric part is a genuinely new ingredient of the Dirac case, and [Spin Conservation and the Frenkel Condition](spin-conservation-and-the-frenkel-condition.html) is where it is identified.

### What the Clebsch reading tells

The rank question the fluid layer leaves open is answered, and the answer removes it rather than settling it in the field's favour. The vorticity displayed above is the raw exterior derivative of the velocity, and the raw derivative of a unit timelike field is not only a vorticity: it also carries the acceleration. In the flow's rest frame the derivative splits as

$$
\omega_{\imath\jmath}=\omega_{\mathrm{vrt},\imath\jmath}
+\bigl(v_{\Phi,\imath}a_{\jmath}-v_{\Phi,\jmath}a_{\imath}\bigr),
\qquad
a_{\jmath}=\sum_{\imath}\varepsilon_{\imath}v_{\Phi,\imath}\partial_{\imath}v_{\Phi,\jmath},
$$

with $a$ the acceleration and $\sum_{\imath}\varepsilon_{\imath} v_{\Phi,\imath}\omega_{\mathrm{vrt},\imath\jmath}=0$. The projected part annihilates the velocity, so it is a two-form on the three dimensions the rest space carries, and every two-form on three dimensions is simple: $\omega_{\mathrm{vrt}}\wedge\omega_{\mathrm{vrt}}=0$ identically. **The vorticity proper is therefore rank two for every solution, one Clebsch pair always represents it, and the rank-four row of [The Clebsch Potentials and the Rank of the Vorticity](the-clebsch-potentials-and-the-rank-of-the-vorticity.html) is not a property of the Dirac field.**

What can reach rank four is the raw derivative, and it reaches it through the acceleration and not through the spin. Because the projected part is simple, the four-form of the raw derivative is proportional to $v_{\Phi}\wedge a\wedge\omega_{\mathrm{vrt}}$, so it vanishes for an irrotational flow, for a geodesic one, and for any flow whose acceleration is orthogonal to its vorticity — and it does not vanish otherwise. The test was run on an invertible element field with rapidity $r_xr_z$ and direction angles $r_y+r'_t$ and $r_zr_x$: the rest-frame product $\vec E_{\mathrm{vrt}}\cdot\vec B_{\mathrm{vrt}}$ of the projected part came out at $10^{-19}$, and the same product for the raw derivative at $-0.106$.

The reading's real yield is not a rank but two structural statements, and both are about what the spin-half fluid does not carry. The first is that its vorticity has no independent dynamics. The object it is built from is the frame's logarithmic derivative, which is the Maurer–Cartan form of the Lorentz group and is flat by construction, $\mathrm{d}(\tilde U^{-1}\mathrm{d}\tilde U)+(\tilde U^{-1}\mathrm{d}\tilde U)\wedge(\tilde U^{-1}\mathrm{d}\tilde U)=0$. So the vorticity is a function of the frame and of nothing else, and it obeys no transport law of its own: there is no field whose evolution is a vorticity equation, and the Helmholtz and Kelvin statements of a classical fluid have no counterpart here. A classical rotational flow has a vorticity that is derived and then transported; the spin-half fluid has a vorticity that is read off the frame and never transported.

The second is that the invariant of a loop is a Lorentz transformation and not a number. For the scalar flow the circulation around a loop is the period of the potential and, where the potential is an angle, an integer multiple of $c/\nu_m$. For the Dirac flow the same loop integral is the holonomy of the frame's connection, an element of the Lorentz group, and the closed scalar's quantum sits inside it as the central factor rather than as the whole element. So the quantised circulation of *The Nodal Set and Quantized Circulation* is the abelian shadow of a non-abelian holonomy, and the Clebsch pair is not two extra fluid fields: it is a way of writing three functions the frame already had, so the count of eight is untouched by it.

## The Frozen-Frame Sector

### Freezing the frame

Set the frame element to a constant and the spin-half fluid degenerates to a rigid flow. With $\tilde U$ constant, $\tilde V_\Phi$ is constant, $\omega_{\imath\jmath}=0$, the spin direction is constant, and the Gordon spin term is a divergence whose bilinear is constant. What remains is a dust: a density and a constant velocity, with a spin direction that does not vary. Every statement of the previous sections is then either trivially satisfied or trivially false: the vorticity vanishes, the circulation vanishes, and the current is a constant times the density.

The degeneration is not a physical limit in which interesting physics is lost. It is the kinematic statement that a spin fluid whose frame does not vary has nothing left that a scalar fluid lacks. The spin element is still there — it is a constant direction — but a constant spin direction is a property of the state and not of the flow, and it enters no equation of motion. That is why the corpus's polar form gives the spin a whole section and the scalar article gives it none.

### The scalar field is the sector with no frame to freeze

The scalar polar form has a scale and a phase and nothing else, so its velocity is a gradient by construction. The word is $\tilde\Xi=\lVert\tilde\Xi\rVert e^{i\theta_{\mathrm{phs}}}e_t$, and the two parameters are the amplitude and the action. There is no third factor, so there is no frame element, so there is nothing whose gradient could make the flow non-closed. The scalar field is therefore the frozen-frame sector in the precise sense that it is the sector with no frame: a frame that does not exist cannot vary.

Throughout, $\theta_{\mathrm{phs}}:=2\pi S_{\tilde\Xi}$ is the spinor phase, a real angle: the polar form separates the amplitude $\lVert\tilde\Xi\rVert$ from the phase, so $S_{\tilde\Xi}$ is real and $\exp(i\theta_{\mathrm{phs}})$ has modulus one.

The identification is worth stating as an inclusion rather than as an analogy. Every scalar solution, read through the Dirac polar form, has a velocity that is a gradient and a spin direction that is a constant — and the constant is not arbitrary, since the axis is the declared one. Conversely, a Dirac solution whose frame is constant and whose central angle carries the phase gradient is a scalar solution up to the spin direction. So the scalar sector is the intersection of two conditions, and the Dirac sector is what the second condition removes.

### What the limit loses

Four things are lost when the frame is frozen, and each is individually checkable.

- **The vorticity.** A closed one-form has zero curl, so the circulation around every loop vanishes. The shear flow of the check above has a circulation of $0.434\,556$; the scalar flow on the same loop has exactly zero.
- **The spin part of the current.** The Gordon spin term is the divergence of an antisymmetric bilinear. With a constant frame and a constant spin direction the bilinear is constant, so its divergence vanishes and the whole current is the convection part.
- **The magnetic moment.** The spin density is still non-zero, but its divergence contributes nothing to the current, so a static spin density produces no magnetisation current. That is the right statement for a uniformly magnetised medium and the wrong one for a bounded sample, which is why the frozen sector is the sector of bulk statements.
- **The antisymmetric stress.** The stress element of the scalar field is symmetric in its two slots, because it is built from a single gradient. The Dirac field's stress has an antisymmetric part whenever the spin direction varies, and that part is the torque density. [The Quantum Stress Tensor of the Biquaternion Scalar Field](stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.html) has no place for it.

## The Spin-Half Fluid at a Point

### The triple

At each event the fluid is a triple: a density, a frame element, and a spin direction. In the letters of this category,

$$
\rho_{\mathrm{num}}(x),
\qquad
\tilde V_{\Phi}(x)=ic\,\tilde U_{\Psi,\mathrm b}^{-2}(x),
\qquad
\vec s(x)=\tilde u_{\mathrm r}(x)\,\vec e_z\,\tilde u_{\mathrm r}^{\natural}(x),
$$

with $\langle\tilde V_\Phi\rangle_{\natural}=-c^{2}$ and $\vec s^{2}=-e_t$. The frame element is an element of $\mathbb{B}_\Phi$ and is written with its indices low, as the frame conventions require; the spin direction is a real unit vector and the spin element is $\rho_{\mathrm{num}}^{1/2}(\frac{1}{2\pi 2})i\vec s$ in $\mathbb{B}_\Psi$.

The triple is not a set of independent fields. The Dirac equation ties the three, and the tie is what the polar article leaves open in its §*What the general field leaves open*: the equation relates the two parts' words, and the algebra supplies no canonical rule fixing one from the other. A fluid reading of the Dirac field has therefore to impose the tie as a closure, exactly as the non-relativistic spin-fluid literature does, and the articles on spin fluid physics do that.

### What the triple closes

Three of the four conservation laws of the fluid are already fixed by the triple, and the fourth is the spin's. The density and the frame element give the number current and its conservation; the frame element gives the stress element's symmetric part; the spin direction gives the antisymmetric part. The sentence is a summary of the corpus rather than a new derivation: the current is quoted above, the stress is the imported tensor of [The Quantum Stress Tensor of the Biquaternion Scalar Field](stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.html), and the antisymmetric part is the subject of [Spin Conservation and the Frenkel Condition](spin-conservation-and-the-frenkel-condition.html).

The accounting explains why the spin-half fluid needs one more equation than the scalar fluid. A scalar fluid at a point has a density, a pressure and a velocity: one thermodynamic function and a direction, with the velocity normalised. A spin fluid has in addition a direction that is not the velocity's, so it needs an equation for that direction's transport. The equation is not optional, because without it the antisymmetric part of the stress is undetermined and the fluid's angular momentum is not conserved.

### The two-fluid reading is not available here

**The Dirac field does not split into a condensate and a normal part.** The split of [The Two-Fluid Model in Biquaternionic Form](the-two-fluid-model-in-biquaternionic-form.html) is a split of the state's entropy content, and the Dirac field of a pure plane wave carries none. A reader who wants a two-fluid reading of the Dirac field has to add a thermal component, which is what the partition function of [Equilibrium Partition Function in a Moving Frame](equilibrium-partition-function-in-a-moving-frame.html) supplies. This article's fluid is the zero-entropy component of that construction, and its spin is the spin of the condensate.

## The Properties, Listed

Twelve statements, each one line, and each with its reason. This is what the spin-half fluid is.

1. It carries three data at each event: a density, a frame element and a spin direction. That is the definition of a spin fluid, and the frame element is what makes it one rather than a dust.
2. The velocity is the frame's inverse square, $\tilde V_\Phi=ic\tilde U_{\Psi,\mathrm b}^{-2}$, and it is invertible wherever the field is non-zero — stronger than the scalar case, where the velocity is invertible only where $Q_{\mathrm{qnt}}$ vanishes.
3. The current reads four of the eight parameters — the scale, the rapidity and the two angles of the direction — and reads neither the central angle nor the rotor.
4. The spin is the rotor's image of a declared axis, $\tilde S_{\Psi}=\varrho\frac{1}{4\pi}i\vec s$ with $\vec s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$. The declared axis does not survive; only its image is a property of the field.
5. The current splits by Gordon into convection and bound magnetisation. The second term is conserved by antisymmetry alone, carries no total charge, and cannot be removed from the magnetic moment.
6. The flow is not a gradient. The velocity has three functions of the four coordinates where a gradient supplies one, and the gap of two is exactly what the phrase *spin fluid* names.
7. The word carries the spin, and this is the only one of the three that does. The scalar and Proca words have no orientation slot; the rotor is the Dirac word's fourth factor.
8. The vorticity is the antisymmetrised gradient of the frame, sourced by the frame's logarithmic derivative and by nothing else — not by the density, which cancels out of the velocity, and not by the central angle, which no bilinear reads.
9. The vorticity proper is rank two for every solution. The projected part annihilates the velocity and is a two-form on three dimensions; only the raw derivative reaches higher, through the acceleration.
10. The vorticity has no dynamics of its own. The frame's logarithmic derivative is flat by construction, so there is no vorticity equation, no Helmholtz transport and no conserved helicity: the vorticity is read off the frame and never transported.
11. A loop integral of the flow is a Lorentz holonomy and not a number. The quantised circulation $c/\nu_m$ sits inside it as the central factor, so the scalar's circulation is the abelian shadow of a non-abelian holonomy.
12. The degenerate set is the nodal set, $\varrho=0$, of codimension two, and the frozen-frame sector is the dust the whole structure collapses to when the frame stops varying.

## The Three Fluids

The three relativistic fluid articles of the block can be put side by side, and the table is the shortest statement of what each field's fluid is. The table is the same in all three articles; what changes from one to the next is which column is the article's own. The block's fourth free fluid is the first-order rung, [The Schrödinger Fluid](schrodinger-fluid-equations-from-the-polar-action.html), and it is the scalar column with $\gamma\to1$: the same word, the same two parameters, the same two real equations, the same gradient velocity and the same zero vorticity, with the two densities collapsed into one and the mass shell replaced by a rate for the phase.

| | Klein–Gordon | Proca | Dirac |
| --- | --- | --- | --- |
| word | $\varrho\,e^{i\theta_{\mathrm{pha}}}\varepsilon$ | $\varepsilon\,i\,\varrho\,\tilde U_{\Psi,\mathrm b}$ | $\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r}$ |
| parameters | $2$ | $4$ | $8$ |
| real equations | $2$ | $4$ | $8$ |
| density | $\rho_{\mathrm{num}}=\varrho^{2}$, a bilinear | $\varrho=\sqrt{-A^{2}}$, the field's own norm | $\rho_{\mathrm{num}}$, a factor of the word |
| velocity | $\partial_{\imath} S/m$, a gradient | $A_{\imath}/\varrho$, the field's direction | $ic\tilde U^{-2}$, the frame |
| continuity | the imaginary part of the wave equation | the Lorenz condition | the conservation of $\tilde J$, a separate statement |
| force | $-\gamma^{-1}\vec\nabla_\Phi Q_{\mathrm{qnt}}$, a gradient | $-\vec\nabla_\Phi\ln \varrho-E_{\imath}/\varrho$ | the divergence of the stress, antisymmetric part included |
| vorticity | zero identically | $\varrho\,\omega=F-\mathrm{d}\varrho\wedge u$ | the antisymmetrised frame gradient |
| spin in the word | none | none | the rotor |
| equation of state | none; a Korteweg stress | $p=\epsilon=\tfrac12m^{2}\varrho^{2}$ | none; the spin's transport closes the system |
| reverse condition | barotropic, irrotational and inviscid | none; closure is $J_{\imath}=m^{2}A_{\imath}$ | the Frenkel condition, or a free constitutive law |
| classical medium | a Korteweg fluid | a London plasma | a Cosserat medium |
| degenerate set | $\varrho=0$, codimension two | the lightlike set, codimension one | $\varrho=0$, codimension two |

This article's column is the third, and it is the only column whose word carries an orientation. Four rows of the table follow from that alone: the vorticity is the frame's gradient rather than a gradient's vanishing, the force is the divergence of a stress with an antisymmetric part, the equation of state is replaced by the spin's transport as the closing equation, and the classical medium is a Cosserat medium rather than a Korteweg fluid or a charged fluid. **The Dirac field is the only one of the three whose fluid has an internal degree of freedom, and the cost is that its fluid data do not determine its stress.**

The row that separates it from the Proca case is the fourth. The Proca word has no orientation and no phase, so its four parameters exhaust its four components; the Dirac word has an orientation as well as a phase, so its eight parameters exhaust its eight components and leave nothing over. In the Proca case the spin is outside the word and appears in the field strength; here it is inside the word and appears in the rotor, and the two placements give two different fluids.

## The Correspondence, Compared with the Other Two

The correspondence has three steps, and all three fields walk them in the same order. The word is exact; the reverse map is defined on a class; membership of that class is the extra structure that makes the fluid a classical medium rather than a relabelling of a wave.

$$
\text{field}\;\longrightarrow\;\text{fluid}\quad(\text{exact, total, no conditions}),
\qquad
\text{fluid}\;\longrightarrow\;\text{field}\quad(\text{total, but only solutions close}).
$$

The forward arrow is exact in all three cases, and exact for the same reason. Any non-vanishing spinor gives a density, a frame and a spin direction at once, and the complete polar decomposition is a bijection on the eight-parameter set of invertibles, so the fluid's data are the field's data.

The reverse arrow is where the cases part. Given a density, a frame and a spin direction, the spinor is written at once, but the three data are not yet a solution: what closes the system is the spin's transport, and the closure needs either the Frenkel condition or a free constitutive law. That is why the spinor case alone has a genuinely non-unique fluid — the three choices [The Non-Uniqueness of the Spin-Half Fluid](the-non-uniqueness-of-the-spin-half-fluid.html) records are choices the reverse map does not make for you — and why the orientation, and not the density or the velocity, is where the extra structure of the Dirac medium sits.

The third step names the medium, and there are exactly three kinds of extra structure.

| field | the fluid it is | the extra structure | the classical object |
| --- | --- | --- | --- |
| Klein–Gordon | a barotropic irrotational flow | a stress that depends on the density's gradient | a Korteweg fluid |
| Proca | a flow with a density | a source carried by the flow itself | a London plasma |
| Dirac | a flow with an orientation | an internal degree of freedom | a Cosserat medium |

The three structures are the three ways a classical medium can differ from a dust: by remembering the gradient of its state, by carrying an internal field of its own, or by carrying an internal orientation. Each field picks exactly one, and none picks two. That is why the correspondence is systematic and not a pile of coincidences.

The Madelung pair generalizes, and the count is what stays fixed. One real equation per parameter in every case: two and two for the scalar, four and four for the Proca, eight and eight for the Dirac, whose four brackets are $1+1+3+3$. The shape of the pair changes in one direction only — scalar and scalar, then scalar and vector, then two more — and the doubling at each step is the doubling of the algebra's real dimension. **No case is a truncation of another.**

What the correspondence supports and what it does not. It supports the claim that each field equation is the equation of motion of a recognizable classical medium, and it supports the properties of §*The Properties, Listed* item by item. It does not support the claim that the orientation is fixed by the velocity gradient, that the vorticity and the spin direction are the same object, or that the fluid closes without a subsidiary condition: the first is the Cosserat constraint that the Dirac field does not obey, the second is refuted in §*What the vorticity is not*, and the third is the non-closure that *The Spin-Half Fluid and the Takabayasi Correspondence*, below states and Takabayasi's tensor language closes by hand.

## The Spin-Half Fluid and the Takabayasi Correspondence

The claim of this article is that the biquaternion polar word and Takabayasi's tensor formulation of 1957 are the same fluid described in two languages, and that the correspondence is exact on the domain where both are defined. Takabayasi's *Relativistic Hydrodynamics of the Dirac Matter* replaces the spinor and the gamma matrices by a set of real tensor fields — a density, a velocity, a spin vector, a momentum and one internal angle. The polar word writes the same field as one element of $\mathbb{B}$ decomposed into four factors. Every variable of the tensor system is a factor of the complete polar decomposition or a component of one.

The article is a comparison and not a derivation. The word, its four brackets, its current and its spin are [The Dirac Equation in Biquaternionic Polar Variables](the-dirac-equation-in-biquaternionic-polar-variables.html). Takabayasi's system is his. What is new here is the mapping between them, the reason each row of the mapping holds, and the ledger of what the comparison buys.

The comparison also yields two fluid properties that the block has named and not used, and they are computed here rather than asserted. §*The Mass Density and the Heat Flow* shows that his density is the current's modulus and that the mass term couples to a different number, and it puts a value on the heat flow that his choice of velocity leaves in the fluid's own rest frame. The two are not decoration: the first gives the fluid its one thermodynamic function, and the second says what the frame choice costs. Each claim carries its check in place.



- No new prediction. Nothing in the biquaternion reading predicts what the tensor formulation does not predict.
- No new solution. The general solution is the Fourier superposition of plane waves in both.
- A cleaner origin. The spin-half fluid, its non-closure, its current–spin separation and its domain all follow from the factorisation of one element, and in the tensor language they are imposed by hand.

The correspondence is graded, and the grades matter. Three of the five rows are read off the algebra as identities. One is a reading of the momentum as a gradient, which holds only where his curl vanishes, so it is a reading and not an identity. The last is forced by the count once the first four are granted, and is supported by two further arguments that are not computations. The table in §*The Variable Mapping* marks each row with its grade, and a reader who wants only the secure part can take the first three rows and leave the rest.

### The Tensor Formulation

Takabayasi's starting point is the set of bilinear covariants of the Dirac field. There are sixteen of them, and kinematical identities relate them, so that seven real quantities independent at each event remain. He writes them as a density, a unit timelike four-velocity and a unit spacelike four-vector orthogonal to it:

$$
\rho>0,
\qquad
\sum_{\imath}\varepsilon_{\imath} v_{\imath} v_{\imath}=-1,
\qquad
\sum_{\imath}\varepsilon_{\imath} w_{\imath} w_{\imath}=1,
\qquad
\sum_{\imath}\varepsilon_{\imath} v_{\imath} w_{\imath}=0 .
$$

The count is $1+3+2=6$, and the remaining quantity of the seven is an internal angle $\theta$, defined as the angle in the plane of the two pseudoscalar densities of the field, $\theta=\arctan(\Omega_{\mathrm{ps}}/\Omega)$ with $\Omega$ and $\Omega_{\mathrm{ps}}$ the scalar and pseudoscalar bilinears.

The particle momentum-energy four-vector $\nu_{\imath}$ is not among the bilinears, and it enters his equations as a separate variable. With it the system's variables are

$$
\{\,\rho,\ \theta,\ v_{\imath},\ w_{\imath},\ \nu_{\imath}\,\} .
$$

The count of functions is the count of the field's real components, and this is the first thing the two formulations agree on. The field has four complex coefficients, that is eight real functions at each event. The tensor system has six from the first three items ($\rho$, $v_{\imath}$, $w_{\imath}$: $1+3+2$), one for $\theta$, and one for $\nu_{\imath}$ once its curl is fixed, which his second subsidiary condition fixes. So the system carries eight.

**His equations of motion close the count but do not close the system.** The Dirac equation is equivalent to a set of real equations for the tensor variables: a continuity equation for $\rho v_{\imath}$, a balance equation for the spin density $\rho w_{\imath}$ with a source proportional to $\sin\theta$, and two transport laws in which $\theta$ and $\nu_{\imath}$ appear together with the gradients of $v$ and $w$. That is eight real equations for eight real unknowns, and they are equivalent to the Dirac equation.

The momentum is not determined by them. The equations contain $\nu_{\imath}$ and do not determine it. Takabayasi therefore adds a further condition, his second subsidiary, which fixes the curl of $\nu_{\imath}$ in terms of the velocity, the spin and the electromagnetic field strength. The condition is quasi-irrotational: the curl of the momentum is not zero, and it is not free either. He calls it the condition that makes the system self-contained, and it is the one place where his formulation adds an equation that the Dirac equation does not supply by itself.

### The Variable Mapping

The mapping is a table, and every row is a comparison of what a bilinear reads.

| Takabayasi | polar word | grade |
| --- | --- | --- |
| $\rho$, the rest density | $\varrho^{2}$, the scale squared | identity |
| $v_{\imath}$, the unit four-velocity | $\tilde U_{\Psi,\mathrm b}$, the Hermitian boost | identity |
| $w_{\imath}$, the unit spin vector | $\tilde u_{\mathrm r}$, the real rotor | identity |
| $\nu_{\imath}$, the momentum | $\tilde\Upsilon_{\imath}/\nu_m$, the phase gradient in units of the mass wave number | reading, with a qualifier |
| $\theta$, the internal angle | $\theta_{\mathrm{axr}}$, the rotor angle | forced by the count, given the first four rows |

Two of the rows carry a unit as well as a comparison, and the momentum row is one of them. Takabayasi defines $2\pi\nu_{\imath}=p_{\imath}/(mc)$, a momentum divided by a mass, so his $\nu_{\imath}$ is dimensionless. The word's momentum is the phase gradient, an inverse length. The ratio between them is the mass wave number $\nu_m=mc$, so the row reads $\nu_{\imath}=\tilde\Upsilon_{\imath}/\nu_m$ and a table that equates the two loses the $\frac{1}{2\pi}$. His units also divide out the speed of light, which is why his $v_{\imath}$ is $\tilde V_{\Phi}/c$ and his $\rho$ is the corpus's $\rho_{\mathrm{num}}$; with $c$ carried, the velocity's norm is $c^{2}$ in the word and $1$ in his display.

The first three rows are identities and they are the corpus's own statements. The density of the word is $\rho_{\mathrm{num}}=\varrho^{2}$, read from the scale. The four-velocity is $\tilde V_{\Phi}=ic\tilde U_{\Psi,\mathrm b}^{-2}=\gamma(ic\,e_t+\vec v)$, read from the boost, with $\langle\tilde V_{\Phi}\rangle_{\natural}=-c^{2}$ for every field. The spin is $\tilde S_{\Psi}=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec s$ with $\vec s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$, read from the rotor. These are not correspondences of formulas; they are the same three objects named twice.

#### Why the count forces the fifth row

The count argument is short and it is the strongest part of the comparison. The count closes twice over. The word has $1+1+3+3=8$ parameters: the scale one, the phase one, the boost three, the rotor three. Takabayasi's list has $1+1+3+2+1=8$ effective functions: density one, momentum one, velocity three, spin two, angle one, the momentum counting once because his second subsidiary condition fixes its curl. Four buckets are matched by the first four rows — the scale against the density, the phase against the momentum, the boost's three against the velocity's three, and two of the rotor's three against the spin's two. **The only unmatched pair is the rotor's third parameter and Takabayasi's angle, and there is nothing else on either side.** The identification of $\theta$ with $\theta_{\mathrm{axr}}$ is therefore forced by the count and not chosen, once the first four rows are granted.

Two further arguments support the identification, and neither is a computation.

Takabayasi writes the two densities as $\Omega=\rho\cos\theta$ and $\Omega_{\mathrm{ps}}=\rho\sin\theta$. A shift of $\theta$ by $2\pi$ leaves both and multiplies the field by $-1$, and a shift by $\pi$ flips both, which is no invariance and is the field multiplied by $-i\gamma_5$ rather than by a sign. The rotor's angle has exactly this structure: the spin direction $\vec s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ has period $2\pi$ and is reversed at $\pi$, while the rotor itself is $-e_t$ at $2\pi$ and multiplies the element by $-1$. So the two angles are the same kind of angle, and the similarity is exact rather than analogical.

Neither is the phase. The density is the modulus of the norm, so it has period $\pi$ in $\theta_{\mathrm{pha}}$ and the phase's own range is a half turn, the other half being the sign. The two angles of this section are the opposite case: their bilinears need the full turn. That is the difference between the angle the scalar fluid carries and the angle the spinor fluid carries, and it is why the two cases have different counts.

A chiral rotation of the field is a right multiplication by the rotor $e^{\alpha\vec e_z}$ about the declared axis, and the word's rotor is the rightmost factor, so the rotation moves $\tilde u_{\mathrm r}$ alone: the scale and the phase are central and commute, and the boost stands to the left and is untouched. Takabayasi's $\theta$ is the angle that the same rotation shifts, because $\Omega$ and $\Omega_{\mathrm{ps}}$ rotate into one another under it. So the fifth row pairs the two objects that one operation acts on, and that is the whole of the argument. When the rotor's axis is not the declared one the rotation changes the axis as well as the angle, and the pairing of angles is then a statement about the factor and not about a single number.

The mass term is not part of it. $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}^{-2}$ depends on the boost and on nothing else, so the mass does not couple the rotor angle; what the mass does is make the chiral rotation a broken symmetry rather than an exact one, which is a statement about the equation and not about which factor carries the angle.

What the identification is not. It is not a theorem. Nothing in the corpus computes $\theta$ from $\theta_{\mathrm{axr}}$ in a given solution, and the two are defined in different ways: his as the argument of a bilinear ratio, the corpus's as a parameter of the complete polar decomposition. What the count and the two further arguments establish is that the identification is the only consistent assignment. A reader may hold that and still want the explicit computation, and it is not in this corpus.

#### The qualifier on the fourth row

The momentum row needs one sentence of care, and it is the row where the two formulations are not literally the same. The word's momentum is the phase gradient, $\tilde\Upsilon_{\Phi}=\tilde\nabla_\Phi\theta_{\mathrm{pha}}$, so it is a gradient by construction and its curl vanishes. Takabayasi's $\nu_{\imath}$ has a curl fixed by his second subsidiary condition and that curl is not zero in general. The two therefore agree on the fields where the curl vanishes, and differ elsewhere.

The reading that reconciles them is that his curl is the freedom of the phase. His condition fixes the curl of $\nu_{\imath}$ and leaves the gradient part free; the free part is one function, which the word names the phase and whose gradient it calls the momentum. On this reading his $\nu_{\imath}$ is a particular momentum and the word's $\tilde\Upsilon_{\Phi}$ is the canonical one, and the difference is the term his condition supplies. The reading is stated here as a reading, because the alternative — that the two momenta are simply different objects — cannot be excluded from the comparison alone.

### The Four Brackets and the Non-Closure

Differentiating the word separates the derivative into four terms of four different types. For $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$,

$$
\frac{\partial\tilde\Xi}{\partial R_{\imath}}
=\tilde\Xi\left[\frac{1}{2}\frac{\partial\ln\rho_{\mathrm{num}}}{\partial R_{\imath}}
+i\frac{\partial\theta_{\mathrm{pha}}}{\partial R_{\imath}}
+\tilde u_{\mathrm r}^{-1}\Bigl(\tilde U_{\Psi,\mathrm b}^{-1}\frac{\partial\tilde U_{\Psi,\mathrm b}}{\partial R_{\imath}}\Bigr)\tilde u_{\mathrm r}
+\tilde u_{\mathrm r}^{-1}\frac{\partial\tilde u_{\mathrm r}}{\partial R_{\imath}}\right].
$$

The four brackets are four different objects, and the equation cannot mix them.

| bracket | type | fluid reading |
| --- | --- | --- |
| $\tfrac12\partial_{\imath}\ln\rho_{\mathrm{num}}$ | real central scalar | continuity of the density |
| $i\partial_{\imath}\theta_{\mathrm{pha}}$ | central imaginary | guidance: $\vec p=\frac{1}{2\pi}\nabla\theta_{\mathrm{pha}}$ |
| $\tilde u_{\mathrm r}^{-1}(\tilde U_{\Psi,\mathrm b}^{-1}\partial_{\imath}\tilde U_{\Psi,\mathrm b})\tilde u_{\mathrm r}$ | Hermitian | transport of the velocity |
| $\tilde u_{\mathrm r}^{-1}\partial_{\imath}\tilde u_{\mathrm r}$ | real vector part | transport of the spin direction |

**The equation constrains the four and does not determine them.** The Dirac equation is one equation for the element, so it is eight real equations for the eight parameters. It is not eight equations for the four brackets taken separately, because the brackets are not independent functions: the boost connection is determined by three parameters and the rotor connection by three, and the two are coupled through the order of the factors.

This is exactly the situation Takabayasi's subsidiary condition answers. His equations close the count and leave $\nu_{\imath}$ undetermined; he adds a condition on its curl. The algebraic statement is that the four brackets are of four types and no rule of the algebra fixes one from another, because a real scalar cannot be a Hermitian element and a central imaginary cannot be a real vector. **His condition is the tensor form of that non-closure, and the non-closure is a property of the factorisation and not a defect of either formulation.**

The non-closure is also where the non-uniqueness enters. A closing condition is a choice, and the literature contains many. Takabayasi's is one; the spin-transport laws of the classical-spin literature are others; Fabbri's enumeration of minimal spin-fluid systems records nineteen. The corpus does not choose among them and says so: the Dirac equation does not single out a spin-transport law, and any formulation that supplies one has added a choice.

### The Current and the Spin

Both formulations separate the current from the spin, and both separate them the same way.

| object | Takabayasi | polar word |
| --- | --- | --- |
| current | $\rho v_{\imath}$ | $\rho_{\mathrm{num}}\tilde V_{\Phi}$, reading $\rho_{\mathrm{num}}$, $\theta_{\mathrm{rpd}}$, $\vec u_{\mathrm b}$ |
| spin density | $\rho w_{\imath}$ | $\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec s$, reading $\rho_{\mathrm{num}}$, $\theta_{\mathrm{axr}}$, $\vec u_{\mathrm r}$ |
| what neither reads | $\theta$ | $\theta_{\mathrm{pha}}$ |

The separation is the same and the reason is not. In the tensor formulation the current and the spin are different bilinears, and the separation is a fact about which bilinear is which. In the word the current reads the Hermitian factor and the spin reads the real-unitary factor, and the separation is a consequence of the four factors being of different types. **The word explains the separation and does not merely record it.**

The thing that is not the current is worth one paragraph here, because Takabayasi's formulation does not have the problem. The algebra's own bilinear $i\tilde\Xi\tilde\Xi^{*}$ is the current's mirror image: its temporal slot agrees with $\tilde J_{\Phi}$ up to the factor $c$ and its spatial part is reversed, because the star conjugation fixes the boost and cancels the rotor and the outer $i$ then reverses the spatial vector. Takabayasi defines his current as $\rho v_{\imath}$ directly and never meets this. The corpus meets it because it tries to read the current from a bilinear of the algebra, and [The Spin-Half Fluid of the Biquaternion Dirac Field](the-spin-half-fluid-of-the-biquaternion-dirac-field.html) carries the analysis of the failure.

### The Domain

Takabayasi assumes $\rho>0$ and derives. The word states its domain and the domain is smaller.

His assumption and the word's condition are different conditions. The factorisation $\rho v_{\imath}$ with $v_{\imath}$ a unit vector needs $\rho\neq0$. The word needs $N(\tilde\Xi)\neq0$, which is the condition that the element be an invertible element of the algebra. For the scalar field the two agree. For the spinor field they do not.

**Two families of Dirac fields have $\rho\neq0$ everywhere and no word anywhere.**

- Parts of definite value. An element with $\tilde X\vec e_z=\pm i\tilde X$ is a zero divisor at every amplitude, because $\tilde X(\vec e_z\mp ie_t)=0$ and the bracket is not zero. Every field of definite chirality is of this kind.
- One-sided plane waves. A plane wave with $\tilde\Upsilon_{\Phi}\tilde\Xi_{0}=0$ and $\tilde\Upsilon_{\Phi}$ null has $N(\tilde\Xi_{0})=0$ everywhere. It is nowhere zero and its density never vanishes, and its word does not exist.

The second family is the one that matters physically, because a one-sided wave is what a massless helicity eigenstate is. His variables $\rho$, $v_{\imath}$ and $w_{\imath}$ are defined on it, since $\rho>0$. Whether his formulation proceeds on it is a separate question. Several of his quantities carry the factor $1/(2\pi\nu_m)=\frac{1}{2\pi m\,c}$, so they diverge at $m=0$ and the massless field is a limit rather than a case, and whether that limit exists for a one-sided wave is not settled here. What the comparison establishes is a difference of domain conditions: the word needs the element to be an invertible element, which is strictly stronger than $\rho\neq0$, and the one-sided wave is the field that exhibits the difference.

What survives on the cone is the two-factor decomposition. Every element is $\tilde\Xi=\tilde\Xi_{H}\tilde\Xi_{0}$ with $\tilde\Xi_{H}$ Hermitian positive semidefinite and $\tilde\Xi_{0}$ a partial isometry, and that factorisation is defined on the whole algebra. It separates a scale from a direction but not a velocity from a spin, so it is not enough for a fluid. The four-factor word is the finer decomposition and it is the one that fails.

This is a finding and not a criticism of Takabayasi. His variables are defined for the fields he treats, and the cone is outside his scope. What the comparison adds is the identification of the boundary, and the boundary is the price of the word.

### The Mass Term and the Stress

The mass term is a number in his formulation and a frame factor in the word. In the standard reading the mass is a scalar coupling the two chiral parts, invariant in every frame. In the word the kinetic relation between the parts is $\tilde\Xi_{0}^{L}=-\mathcal B_{\Psi}\tilde\Xi_{0}^{R}$ with $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}^{-2}$, so the mass's sign is carried along by the boost and the momentum carries the same boost. At rest the factor is the identity and the relation is the plain sign. The two statements agree; what the word adds is where the scalar goes in a moving frame.

His energy-momentum tensor separates into a particle part and a stress part. Takabayasi writes $L_{\imath\jmath}$ as a momentum transport term $\rho \nu_{\imath} v_{\jmath}$ plus a remainder, and reads the remainder as the mechanical stress and heat flow inside the fluid. The remainder is not a pure spin term: it carries the gradient of the internal angle multiplied by the spin direction, and the spin density contracted with the curl of the velocity. The conservation law is the equation of motion for the particle momentum, and the remainder represents the quantum effects.

**The remainder is a mix, and the correspondence is not a computed equality.** The word splits the derivative into a boost connection and a rotor connection, and a split of the derivative is not a split of the stress. Takabayasi's remainder draws on both: the angle's gradient is a rotor quantity, the spin direction is a rotor quantity, and the curl of the velocity is a boost quantity. So the honest statement is that the remainder is not the rotor's contribution alone, and that no term-by-term identification of it with the word's boost and rotor pieces is computed in this corpus. The relativistic quantum stress is exhibited in [The Quantum Stress Tensor of the Biquaternion Scalar Field](stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.html) for the scalar case, and the spinor case's antisymmetric part is the subject of the articles that follow this one.

### The Mass Density and the Heat Flow

Two fluid properties follow from the mapping and have not been used in this block. The fluid carries two densities and not one, and its velocity is the particle frame's and not the energy frame's. The first is what the internal angle says when it is not read as a spin; the second is what the stress remainder calls heat flow. Both are computed here.

#### The two densities

His density is the modulus of the current, and his scalar bilinear is a different number. His $\Omega$ and $\Omega_{\mathrm{ps}}$ are the scalar and the pseudoscalar bilinears, $\Omega=\barΞ_{\mathrm{wfn}}Ξ_{\mathrm{wfn}}$ and $\Omega_{\mathrm{ps}}=i\barΞ_{\mathrm{wfn}}\gamma_5Ξ_{\mathrm{wfn}}$, and his density is their quadrature:

$$
\rho^{2}=\Omega^{2}+\Omega_{\mathrm{ps}}^{2}=\sum_{\imath}\varepsilon_{\imath} j_{\imath} j_{\imath},
$$

with $j$ the current. The identity is Fierz's; on twenty random spinors its largest deviation is $9\times10^{-14}$.

The velocity $v_{\imath}=S_{\imath}/\rho$ is a unit vector because $\rho$ is the current's modulus, so the normalisation of the velocity is not a condition at all: nothing is imposed. His $\rho>0$ is a definition and not a restriction, the modulus being positive exactly where the current does not vanish. The third is this section's subject: his mass term carries the scalar bilinear and not the density, so the fluid's mass density is

$$
m\Omega=m\rho\cos\theta
$$

while its particle density is $\rho$, and the two differ by the factor $\cos\theta$.

A plane wave is the case where they agree in magnitude. $\Omega_{\mathrm{ps}}$ vanishes for a free plane wave, and the reason is exact rather than numerical: the two chiral halves of a plane-wave spinor differ by the Hermitian factor $\vec\sigma\cdot\vec p$, so the two terms of the pseudoscalar cancel. Checked on eight plane waves, four momenta and both spins, to $10^{-16}$. So $\theta$ is $0$ for a particle and a half turn for an antiparticle, and $\lvert\cos\theta\rvert=1$ either way. A free plane wave is a fluid element whose mass density and particle density are one number, up to the sign that carries its charge content.

Away from it they differ, and the difference is a mass defect. A two-mode superposition gives $\cos\theta=0.9986$, $0.9739$ and $0.8777$ at three events of one field, and a particle–antiparticle superposition gives $0.045$ and $0.037$ at two events of another. Each particle then contributes $mc^{2}\cos\theta$ to the mass term instead of $mc^{2}$, so the fluid carries a defect $mc^{2}(1-\cos\theta)$ per particle: between $0.0014$ and $0.12$ in the first field and about $0.95$ in the second. **Whether the defect is to be called an internal energy is a reading**; what is computed is $\cos\theta$. The reading is that the fluid has one thermodynamic function per particle, $mc^{2}(\cos\theta-1)$, which is the function the block's table records as "none". The table's *none* is right about the shape of the stress: [The Spin-Half Fluid of the Biquaternion Dirac Field](the-spin-half-fluid-of-the-biquaternion-dirac-field.html) says in the same place that the fluid's data do not determine its stress. It is silent about the mass, and it is silent about the trace, which the last subsection of this section computes.

The sign of the mass density is the particle content, and charge conjugation flips it while leaving the density alone. An antiparticle-dominated field has $\Omega<0$ with $\rho>0$; two antiparticle modes give $\cos\theta=-0.9987$. Charge conjugation sends $\Omega\to-\Omega$ and leaves $\Omega_{\mathrm{ps}}$, so $\cos\theta\to-\cos\theta$ and $\sin\theta\to+\sin\theta$. That is $\theta\to\pi-\theta$ and not $\theta\to\theta+\pi$. Checked on both superpositions: the cosines are equal and opposite to the last digit, the sines agree to $10^{-17}$, and the alternative $\theta+\pi$ misses by $2.0$ and $0.09$. The energy reading of the paragraph above is therefore confined to the particle sector; on the antiparticle side the sign of $\Omega$ is a charge label and not an energy.

#### The velocity and the heat flow

His velocity is the current's direction, and the standard name for that choice is the Eckart frame. Relativistic fluid physics fixes the fluid's velocity in one of two ways. The Eckart frame takes the particle flux, and that is his, by definition: $S_{\imath}=\rho v_{\imath}$. The Landau frame takes the energy flux, the timelike eigenvector of the stress. The two coincide exactly when the energy flux vanishes in the Eckart frame, and that flux is the heat flow,

$$
q_{\imath}=\sum_{\imath}\varepsilon_{\imath} T_{\imath k}u_{\imath}-\epsilon\,u_{\imath},
\qquad
\epsilon=\sum_{k,\rho}\varepsilon_{\imath}\varepsilon_\rho T_{k\rho}u_{\imath} u_\rho,
$$

with $u$ the Eckart velocity, a unit timelike vector, and $\epsilon$ the energy density it sees.

A plane wave has none, and a superposition has some. Computed on the Belinfante stress — the symmetrised canonical tensor, whose divergence vanishes to $2\times10^{-16}$ on every case checked — a single plane wave has $\lVert q\rVert/\lvert\epsilon\rvert\le6\times10^{-16}$. The two-mode superposition has it at $0.31$ and $0.34$ of the energy density at two events, and the particle–antiparticle superposition at $18$ and $15$. The angle and the flux move together: $\lvert\cos\theta\rvert=1$ with $q=0$, and $\lvert\cos\theta\rvert<1$ with $q\neq0$.

The check that separates the angle from the superposition is the pair with one momentum. Two plane waves of the same momentum and opposite spins have $\cos\theta=1$ and $\lVert q\rVert/\lvert\epsilon\rvert\le5\times10^{-17}$. So it is not the interference of two waves that produces the heat flow; it is the disparity between the momentum and the velocity, which the interference happens to produce and the common momentum does not.

This is where his reading of $\theta$ becomes a fluid statement. He says that the angle measures the disparity between the velocity and the momentum, and his own stress says the same in the other vocabulary: the particle part of $L_{\imath\jmath}$ is $mc^{2}\rho \nu_{\imath} v_{\jmath}$, whose momentum density lies along $k$ and whose particle flux lies along $v$, so the two are parallel exactly when $k$ is. When they are parallel the transport term is a transport along the flow and there is nothing left to carry; when they are not, the momentum density and the particle flux point along different directions, and the difference has to appear as a flux in the fluid's own rest frame. The identification of the disparity with $\theta$ is his and is quoted; what is computed here is that the two families separate the same way.

#### The trace and the pressure

The stress has a fixed trace, and that trace is his mass term. Computed on the symmetrised canonical tensor, the trace is the scalar bilinear,

$$
\sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}=mc^{2}\Omega=mc^{2}\rho\cos\theta ,
$$

the improvement that symmetrises the tensor being a divergence whose own trace vanishes. The identity is asserted of the corpus's own tensor: his $L_{\imath\jmath}$ is a different arrangement of the same bilinears, and this article does not recompute it. The arithmetic is in *The Spin-Half Energy-Momentum Tensor*, below: twenty-one events, largest deviation $2.7\times10^{-15}$. The identity joins the two objects that his formulation keeps apart — the mass term of the Lagrangian and the trace part of the stress — and says they are one number.

So the equation of state has one line, and it is not the pressure. In the flow's frame the trace is $\epsilon-3p$, hence

$$
p=\tfrac13\bigl(\epsilon-mc^{2}\rho\cos\theta\bigr).
$$

The isotropic part is a function of the state, since $\epsilon$ and $\cos\theta$ are. The deviatoric part is not, and the next computation shows by how much it is not.

**At fixed density and fixed angle the rest of the stress is not fixed.** Two positive-energy modes, the first at momentum $(0.7,0.3,0)$ and the second at $(-\digamma_{\mathrm{cmp}},0.4,0.2)$, both of amplitude one, at one event, with the momentum in units of $mc$ and $\pi_{j,\imath}$ the traceless part of the spatial block:

| $\digamma_{\mathrm{cmp}}$ | $\rho$ | $\cos\theta$ | $\epsilon/\rho$ | $p/\rho$ | $\lVert\pi\rVert/\rho$ |
| --- | --- | --- | --- | --- | --- |
| 0.2 | 4.1355 | 0.99823 | 1.20121 | 0.06766 | 0.16573 |
| 0.6 | 4.1292 | 0.99880 | 1.42017 | 0.14046 | 0.34405 |
| 1.0 | 4.1204 | 0.99948 | 1.70057 | 0.23370 | 0.57244 |
| 1.6 | 4.1087 | 0.99999 | 2.18642 | 0.39548 | 0.96872 |
| 2.4 | 4.0998 | 0.99948 | 2.89036 | 0.63029 | 1.54390 |

The columns separate cleanly. The density moves by under one percent and the cosine by two tenths of a percent, so the state is the same state in every row. The energy density per particle more than doubles, the pressure grows by a factor nine, and the shear by a factor nine. The trace is not a separate column: $\epsilon/\rho-3p/\rho$ equals $\cos\theta$ in every row, to the five digits shown.

The missing datum is a derivative, not a value. What separates the rows is the spread of the momentum about its mean, and the spread is the dispersion of the phase gradient, not the gradient. The word holds eight numbers at an event and the phase gradient contributes one four-vector among them; the dispersion contributes nothing. So no function of the fluid's variables can supply the pressure, and a transport equation is needed for the spread. That is the information-count form of the non-closure this article records in *The Four Brackets and the Non-Closure*: the algebra gives the mean of the connection and not its dispersion, which is why Takabayasi must impose (II) and why the choice of a closure is not unique.

This is the answer to the block's *none*. The block's table records the equation of state as *none*, and the reading is right about the tensor and wrong about its trace. The trace is one line; the deviation from isotropy is undetermined. A fluid with a known trace and an unknown shear is a fluid with a bulk equation of state and no shear prediction.

Established: that $\rho$ is the current's modulus and that $\Omega=\rho\cos\theta$; that $\lvert\cos\theta\rvert=1$ for a free plane wave and falls below it for superpositions, with the values quoted; that charge conjugation sends $\theta\to\pi-\theta$; that the Eckart energy flux vanishes for a plane wave and for two waves of one momentum, and does not for the superpositions; that the trace of the stress is $mc^{2}\rho\cos\theta$, so that $p=\tfrac13(\epsilon-mc^{2}\rho\cos\theta)$; that at fixed density and fixed angle the energy density runs over a factor $2.4$ and the shear over a factor $9$. Read: that the defect is an internal energy; that the disparity of momentum and velocity is the angle itself; that the missing datum for the pressure is the dispersion of the phase gradient.

### What the Correspondence Adds and What It Does Not

#### What it adds

The origin of the spin-half fluid. Takabayasi constructs the fluid from the bilinears of the field. The word reads it from the factorisation of one element: the four factors are the fluid's variables and the four brackets are its equations. The construction becomes a reading.

The explanation of the subsidiary condition. Takabayasi imposes his condition to close the system. The word shows that the system's non-closure is the algebraic independence of four brackets of four types, and his condition is one way to close it.

The reason for the current–spin separation. In the tensor language the separation is a fact about bilinears; in the word it follows from the Hermitian factor carrying the boost and the real-unitary factor carrying the rotor.

The reason the vorticity is not a dynamical variable. A classical fluid's vorticity is derived and then transported, with Helmholtz's theorems and a conserved helicity. The word's vorticity is a function of the boost's gradient and of nothing else, so the transport law has nothing to act on and the invariant of a loop is the frame's holonomy rather than a circulation. [The Clebsch Potentials and the Rank of the Vorticity](the-clebsch-potentials-and-the-rank-of-the-vorticity.html) carries the classical side of that distinction.

The precise domain. His variables need $\rho\neq0$; the word needs the element to be an invertible element, and for the spinor field the second condition is strictly stronger. The one-sided waves are the fields that show the difference.

The mass term's frame dependence. The scalar coupling is a frame factor, and the factor is the same one the velocity carries.

The equation of state, and its one line. A general fluid needs a function of two variables; here the trace of the stress is the mass term, $\sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}=mc^{2}\rho\cos\theta$, so the pressure is $\tfrac13(\epsilon-mc^{2}\rho\cos\theta)$ and the isotropic part follows from the state. What is not fixed is the shear, and the fixed-density table shows it running over a factor nine while the state stands still. The corpus's own statement of the identity is in *The Spin-Half Energy-Momentum Tensor*, below, and it is proved there for the corpus's tensor and not for his.

The fluid's two densities, and the frame its velocity belongs to. His density is the current's modulus, so his subsidiary conditions are met by construction, and the mass term couples to the scalar rather than to that density: the fluid carries a particle density and a mass density, and their ratio is the angle. His velocity is the current's direction, which is the Eckart frame, and the energy flux that this choice leaves in the fluid's rest frame is what his reading of the stress remainder calls heat flow.

#### What it does not add

The two formulations make the same predictions, and there is no experiment that separates them.

A plane wave is a plane wave in both. The word reads each mode and does not solve the equation.

The closing condition is still a choice. Takabayasi makes one, the spin-fluid-physics literature makes others, and the corpus records the choice without making it.

Where the spin-half fluid stands among the three. The block now has a fluid per spin, and they are compared side by side in [The Spin-Half Fluid of the Biquaternion Dirac Field](the-spin-half-fluid-of-the-biquaternion-dirac-field.html)'s §*The Three Fluids* and in [The Spin-One Fluid](the-classical-spin-one-fluid-the-proca-current-the-stiff-equation-of-state-and-the-constraint.html)'s: the scalar field is a gradient flow with a Korteweg stress and no orientation, the Proca field is a charged flow with a London response and no orientation, and this one is a flow with an orientation — a Cosserat medium but not the constrained one. Takabayasi's own subsidiary condition is the constraint that would make it the constrained case, and that is the sharpest way to say what his tensor fluid is and what the word's is.

**The one-sentence ledger is: the equation, no; the coordinates, yes.** Takabayasi's tensor calculus is the equation in tensor form. The polar word is the coordinates in which the equation's structure is algebraic.

### What Is Established and What Is Interpretation

Established. That the first three rows of the mapping are identities of the corpus's own definitions. That the count of eight functions matches on both sides and that the fifth row is the only consistent assignment of the two leftovers. That the derivative of the word separates into four brackets of four distinct types, and that the Dirac equation constrains them without closing them. That the current reads the boost and the spin reads the rotor. That the word's domain is the set of invertibles and that the one-sided plane waves lie on the cone with a density that never vanishes. That the mass term is the frame factor and depends on the boost alone. That his density is the current's modulus, so that the normalisation of his velocity and his $\rho>0$ are definitions and not restrictions. That the mass density is $\Omega=\rho\cos\theta$ and is therefore not the particle density; that $\lvert\cos\theta\rvert=1$ on a free plane wave and falls below it on superpositions, with the values quoted; that $\theta\to\pi-\theta$ under charge conjugation; and that the Eckart-frame energy flux vanishes for a plane wave and for two waves of one momentum and not for the superpositions.

Interpretation. That Takabayasi's subsidiary condition is the tensor form of the algebraic non-closure. The structural correspondence is exact — both are statements that the momentum is fixed only up to one function — but the identification of the two conditions is an identification and not a derivation. That his internal angle is the rotor angle. The count forces the pairing once the first four rows are granted, and the sign of the double cover and the chiral operation support it; it is not computed. That his stress remainder is what the word's boost and rotor pieces together would give. That the momentum row's qualifier is resolved by reading his curl as the phase's freedom. That the mass defect is an internal energy per particle; what is computed is the ratio $\cos\theta$, and the energy is a reading of it. That the disparity between his momentum and his velocity is the angle itself, which is his statement quoted and not a derivation; the computed content is the correlation of the two families, $\theta=0$ with $q=0$ and $\theta\neq0$ with $q\neq0$.

It is not claimed that the two formulations are the same in the sense of a dictionary with no residue. Three rows are exact, one is forced, one is read. A reader who wants a single theorem will not find one; what is offered is a mapping with its grades named. It is not claimed that the heat flow and the angle are proportional: no number is computed that ties $\lVert q\rVert$ to $\theta$, and the two are checked only to vanish and to be non-zero together.

## The Spin-Half Energy-Momentum Tensor

The stress of a spinorial field has two parts, a symmetric part that carries the energy and momentum and an antisymmetric part that carries the spin, and only the first of them is a conserved density. That division is the article's subject. The symmetric part has ten independent components, the antisymmetric part six, the general tensor sixteen. An element of $\mathbb{B}$ has eight real components and can hold four of them.

The count looks like a defeat and it is not one. The antisymmetric part of the canonical stress is, by the Belinfante relation, the divergence of the spin tensor. A total divergence carries no charge, so the antisymmetric part contributes nothing to the total energy–momentum of a localised field. The object that a fluid needs is the conserved four-vector, and one element holds exactly that: the energy density in its scalar slot and the momentum density in its vector slot. The limitation and the choice coincide.

What the element holds of the spin is the density and not the current. The spin tensor $S_{k\imath\jmath}$ has twenty-four components, the Frenkel condition cuts it to twelve, and its time slice at a point is an antisymmetric pair with six, which the condition cuts to three. Those three are the vector slots of one Hermitian element whose scalar slot vanishes. So one element per event holds the spin density exactly, and the spin current needs three more.

The pair of laws is the rotor's equation read twice. The energy–momentum law is the conservation of the symmetric part. The spin law is the divergence of the spin current equalling a torque, and the torque is the rotor connection contracted with the spin. When the connection turns about the spin's own axis the torque vanishes, and that is the free rotor's conservation law in components.

It does not reconstruct the sixteen-component tensor as elements, it does not derive the Belinfante relation, and it does not compute the value of the spin. The relation is a theorem of the standard theory and is imported with its convention stated; what the article adds is where each object lands among the algebra's slots and what the slots cannot hold.

### The Count

#### Sixteen Against Eight

**A general rank-two tensor in four dimensions has sixteen components, a symmetric one ten and an antisymmetric one six.** An element of $\mathbb{B}$ has eight real components, so no element can be a general stress and no element can be a symmetric stress with its full spatial block.

| object | components | slot in one element |
| --- | --- | --- |
| general $T_{\imath\jmath}$ | 16 | not available |
| symmetric part | 10 | not available |
| antisymmetric part | 6 | not available |
| energy and momentum density | 4 | the four slots |

The four available are the conserved ones. Energy and the three momentum densities are the components whose conservation laws a fluid uses, and they are exactly the four slots the element has. The three momentum densities are, for a symmetric tensor, the same objects as the three energy fluxes, so a fluid that carries an energy density and an energy flux carries the four-vector and not the flux separately.

The spatial block is recovered and not stored. The pressure is the trace of the spatial block and it enters through the equation of state; the shear enters through the transport coefficients of a dissipative theory. Neither is a slot. That is the arrangement [The Quantum Stress Tensor of the Biquaternion Scalar Field](stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.html) states for the scalar case and [Spin Conservation and the Frenkel Condition](spin-conservation-and-the-frenkel-condition.html) states as a limitation of the category.

The trace part of that block is not free, and it is the mass term. The section *The Trace and the Pressure* computes it: $\sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}=m\Omega$, with $\Omega$ the scalar bilinear. So the equation of state has exactly one line, $p=\tfrac13(\epsilon-m\Omega)$, and it fixes the pressure once the energy density is known; the deviatoric part stays free.

#### Why the Count Is Not a Defeat

An antisymmetric part that is a total divergence carries no charge. That is the content of the Belinfante relation: the antisymmetric part of the canonical stress equals minus one half the divergence of the spin tensor,

$$
T_{\mathrm{can},[\imath\jmath]}=-\tfrac12\sum_{\imath}\partial_{\imath} S_{k\imath\jmath},
$$

with $S_{k\imath\jmath}$ antisymmetric in its last two indices and every index low. Integrating over a localised field, the divergence integrates to a boundary term and vanishes, so the antisymmetric part contributes nothing to the total energy or momentum.

The relation is imported, and its convention is stated. The factor $\tfrac12$ and the sign are those of the standard treatment, quoted in [The Gordon Decomposition of the Dirac Current in Biquaternionic Form](the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.html) §*The Belinfante improvement*. The article does not re-derive it and does not claim it as framework content.

What the relation means for the algebra is that the missing six are missing from the charge and not from the description. A fluid's energy and momentum are the symmetric part's conserved four-vector; the antisymmetric part describes a redistribution inside the field and no transport of charge. So an element that holds four and not sixteen holds everything a fluid conserves, and the rest is either a divergence or a transport coefficient.

The polar word separates the orbital part of the angular momentum into the boost and the intrinsic part into the rotor, so the two are separated by construction and there is no improvement to make. That is the Frenkel article's observation, and this article's count is its arithmetic form.

### The Two Parts

#### The Symmetric Part

The symmetric part is the energy–momentum tensor and its conservation law is the fluid's equation of motion. In the element $\tilde\Sigma_\Psi=w_{\mathrm{fl}}e_t+i \vec S_{\mathrm P}$ the scalar slot is the energy density and the vector slot the energy flux; the momentum density is the same object in the other slot of the symmetric tensor.

The element is Hermitian and that is forced. The scalar slot is real and the three vector slots are purely imaginary, so the element lies in the informational sector. Without the central $i$ it would not be Hermitian and its scalar divergence would not be a single real law.

The fluid reads it as an energy current and not as a force. The quantum stress article's result is that the divergence of the stress is the quantum force and that the part of the energy density carrying the quantum potential integrates to $\int\rho\lvert\nabla\ln\rho\rvert^{2}$, which is positive. That is the scalar case's whole content, and it is symmetric throughout: no antisymmetric part arises there because the rotor is trivial.

#### The Antisymmetric Part

**The antisymmetric part exists exactly when the spin varies.** For a field of constant spin the spin tensor is constant, its divergence vanishes, and the canonical stress is symmetric. For a field whose spin direction or spin magnitude varies from event to event, the divergence is non-zero and the canonical stress has an antisymmetric part.

The tensor's antisymmetry is the spin's, and the algebra states it without a new field. The spin density is an antisymmetric pair of labels because it is an angular momentum density; the element that carries it is Hermitian with a vanishing scalar slot, and its three vector slots are exactly the three independent components of an antisymmetric pair constrained by the flow.

The spin's antisymmetry is why the torque is a commutator. The connection's symmetric part cannot couple to an antisymmetric object, so the source of the spin law is built from the antisymmetric part of the connection alone. That is an algebraic statement about the index structure and it is the reason the source has the form it has.

### The Trace and the Pressure

#### The Trace Is the Mass Density

**The trace of the symmetric part is fixed by the field, and it equals the mass term.** The canonical trace is the scalar bilinear. With the Dirac equation written in the weight form, $\bigl(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\partial_{\imath}-2\pi\nu_m\bigr)\tilde\Xi=0$, the two terms inside the bracket of $-\tfrac i2\bigl[\sum_{\imath}\varepsilon_{\imath}\bar{\tilde\Xi}\gamma_{\imath}\partial_{\imath}\tilde\Xi-\sum_{\imath}\varepsilon_{\imath}(\partial_{\imath}\bar{\tilde\Xi})\gamma_{\imath}\tilde\Xi\bigr]$ are $+ik_m\Omega$ and $-ik_m\Omega$, so the bracket times $\tfrac i2$ is $\nu_m\Omega$. The Belinfante improvement leaves that alone, because the improvement is a divergence antisymmetric in its last two indices and its own trace vanishes. With $\Omega=\bar{\tilde\Xi}\tilde\Xi=\rho\cos\theta$ and $\frac{1}{2\pi}\,\nu_m=m$,

$$
\sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}=m\Omega .
$$

The pressure follows from the energy density and the mass density together. In the frame the flow defines, and in the interval inertia $(+,-,-,-)$ of the corpus, $T_{00}=\epsilon$ and $\sum_jT_{jj}=3p$, so the trace is $\epsilon-3p$ and

$$
p=\tfrac13\bigl(\epsilon-m\Omega\bigr).
$$

This is the whole equation of state the framework supplies, and it is partial. It fixes the isotropic part of the spatial block. It says nothing about the shear, so a dissipative theory still needs its transport coefficients, and it says nothing about the pressure unless the energy density is known separately. What it adds is a constraint that a general fluid does not have: the pressure is not independent of the energy density once the mass density is given.

Three consequences follow at once. At $m=0$ the scalar bilinear vanishes identically and the trace is zero, so $\epsilon=3p$: the field is conformal at zero mass, and at $m\neq0$ the trace vanishes only where the interference cancels the scalar bilinear. The sign of the trace is the particle content, because $\Omega$ changes sign under charge conjugation while $\rho$ does not. And the magnitude is bounded by $m\rho$, since $\lvert\Omega\rvert=\rho\lvert\cos\theta\rvert\le\rho$.

*Check.* On the symmetrised canonical tensor, seven fields at three events each — three plane waves, one per spin and one at rest, two waves of one momentum with opposite spins, two positive-energy modes, a particle–antiparticle pair, and two negative-energy modes, twenty-one events in all — with the momentum in units of $m$ and each spinor normalised to $\bar u\,u=2m$, the largest $\lvert\sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}-\Omega\rvert$ is $2.7\times10^{-15}$ and the largest $\lvert\epsilon-3p-\sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}\rvert$ is $4.7\times10^{-15}$. The two negative-energy modes have $\Omega<0$ and a trace of the same sign and the same value, so the sign statement is checked and not only asserted.

#### One Mode Is a Dust

The symmetric part of a single plane wave is a pressureless dust. For one mode the tensor is $\tfrac12(j_{\imath} P_{\jmath}+j_{\jmath} P_{\imath})$ with $j$ the current and $P$ the momentum. For $m\neq0$ the current lies along the momentum, $j_{\imath}=(\Omega/m)P_{\imath}$, so

$$
T_{\imath\jmath}=m\Omega\,u_{\imath} u_{\jmath},\qquad u_{\imath}=\frac{P_{\imath}}{m},
$$

with $u$ the unit flow. Its rest frame is the mode's own frame, and there $\epsilon=m\Omega$, $p=0$, and every $T_{j\imath}$ vanishes.

*Check.* Boosted to the rest frame of its own current, the spatial block has largest entry $8\times10^{-16}$, for either spin, for the rest frame and for two waves of one momentum, at three events of each field. Two waves of one momentum and opposite spins give $\epsilon=4$ at the momentum $m$ with $\bar u\,u=2m$ per wave, $p=0$ and shear $0$: the energies add and no stress appears. So the spin does not enter the symmetric part at fixed momentum, and the dust character belongs to the momentum alone.

A massless mode is a null dust. At $m=0$ the trace identity forces $\Omega=0$ and the single-mode tensor is $\epsilon \nu_{\imath} \nu_{\jmath}$ with $k$ null. In the frame of the mode the spatial block is $\epsilon n_jn_{\imath}$: one eigenvalue $\epsilon$ along the direction of motion and two zero across it. The isotropised pressure is $\epsilon/3$, so the radiation equation of state is what tracelessness gives; the stress is nevertheless uniaxial, and the equation of state does not make it isotropic.

*Check.* At $m=10^{-8}$ with the momentum $(0.9,-0.4,0.3)$: $\sum_{\imath}\varepsilon_{\imath} P_{\imath} P_{\imath}=2\times10^{-16}$, $T_{jj}/\epsilon=1.000000$, the three eigenvalues of $T_{j\imath}$ are $(0,0,1)\epsilon$, and the trace is $3\times10^{-16}\epsilon$, for either spin.

What the two results say together is that the pressure of a massive field is interference. A massive single mode carries none, and a massless one carries a third of its energy density by tracelessness. So on the massive side every pressure is a property of the superposition and not of the particles, and none of it comes from the spin. That is the precise sense of the count's remark that the pressure enters through the equation of state: the equation is the trace identity, the identity is the mass term, and the mass term is the scalar bilinear.

### The Spin Tensor as One Element

#### Twenty-Four, Twelve and Three

**The spin current has twenty-four components and the polar word can hold three of them at a point.** The counting is the article's sharpest statement and it is short.

| stage | object | components |
| --- | --- | --- |
| the tensor | $S_{k\imath\jmath}$, antisymmetric in $\mu\jmath$ | 24 |
| the Frenkel condition | $\sum_{\jmath} S_{k\imath\jmath}v_{\Phi,\jmath}=0$ | 12 |
| the time slice at an event | $S^{0ij}$ | 3 |
| the polar element | $\rho\tfrac{h}{4\pi}i\vec u_s$ | 3 |

The first cut is the condition and the second is a slice. The Frenkel condition removes, for each $\upsilon$, the one component along the flow, leaving twelve. Of the twelve, the slice at an event with the flow's own time direction is the spin density and has three independent components; the other nine are the spatial current of the spin, and they are not slots of the element that carries the density.

So one element per event holds the spin density exactly, and the spin current needs three more. The corpus has no article that assembles the four, and this one does not either. What it states is the arithmetic: the element's four slots hold the density after the condition, because the condition is the vanishing of the scalar slot.

#### What One Element Cannot Hold

The spatial current of the spin is not a slot of the density's element, and there is no second slot to borrow. The element is the density at a point; a current needs a direction as well, and the direction would have to be an index, not a slot. The corpus's arithmetic for the stress and for the spin is the same arithmetic: an element is a value at a point, and a tensor with free indices needs one element per index value.

The temptation is to write the spin current as one element with a vector index, and it fails on the count. With $\upsilon$ free there are four elements, each with three slots after the condition, which is twelve: the count of the table's second row. So the spin current is four elements and not one, and each of the four is the density's element with a different direction contracted into it.

The algebra holds the density, the velocity, the spin direction and the phase at a point, and it holds the spin current as a family of four elements. It does not hold the stress, and no single element is the stress. That is a fact about the size of the algebra and not about the physics.

### The Pair of Conservation Laws

#### The Energy–Momentum Law

The conservation of the symmetric part is the vanishing of the scalar divergence of the element. With $\tilde\Sigma_\Psi=w_{\mathrm{fl}}e_t+i \vec S_{\mathrm P}$ the law is

$$
\mathrm{Sc}\bigl(\tilde\nabla_\Phi^{\natural}\tilde\Sigma_\Psi\bigr)=0,
$$

which is $\partial_t w_{\mathrm{fl}}+\vec\nabla_\Phi\cdot\vec S_{\mathrm P}=0$ in the flat case: an energy density whose rate of change is the divergence of its flux. The quantum stress article proves that on solutions the flux carries the quantum potential and that the divergence of the quantum part is the quantum force.

The law is one real equation and the element has four slots, so three of the four are not constrained by it. That is not a defect: a conservation law constrains the four-vector's divergence and leaves its curl free, and the curl is the dynamics that the field equation supplies. The same division appears in the scalar fluid, where the continuity equation constrains the density and the mass shell supplies the momentum.

#### The Spin Law

**The divergence of the spin current is a torque, and the torque is the rotor connection contracted with the spin.** With the rotor's logarithmic derivative $\tilde u_{\mathrm r}^{-1}\partial_{\imath}\tilde u_{\mathrm r}=\tfrac12\vec\Omega_{\imath}$, a real vector part,

$$
\sum_{\imath\in\{x,y,z\}}\partial_{\imath} S_{\Psi,k,k\jmath}=\tau_{k\jmath},
\qquad
\tau_{k\jmath}=\tfrac12\Bigl(\sum_\rho\varepsilon_\rho\,\Omega_{k\rho}S_{\rho\jmath}-\sum_\rho\varepsilon_\rho\,\Omega_{\jmath\rho}S_{\rho k}\Bigr).
$$

The display is the rotor's own equation in components. The rotor's equation is $\partial_{\imath}\tilde u_{\mathrm r}=\tfrac12\vec\Omega_{\imath}\tilde u_{\mathrm r}$, and differentiating the spin direction $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ gives the commutator of the connection with the spin. The conservation law is that statement with the indices put back. [Spin Conservation and the Frenkel Condition](spin-conservation-and-the-frenkel-condition.html) derives it and this article quotes it.

The torque vanishes when the connection turns about the spin's own axis. That is the free rotor's conservation, and it is a statement about the geometry of the rotation and not about the field equation.

*Check.* At rest, with the flow $v_{\Phi}=e_t$ and the spin along $\vec e_z$, the spin tensor is $S_{12}=+1$ and the rest of its components vanish. Take the connection's spatial part $\vec\Omega_{0}$ and compute all six components of $\tau$. For $\vec\Omega_{0}=(0,0,2)$ the maximum modulus of $\tau$ is $0.000000$; for $\vec\Omega_{0}=(1,0,0)$ it is $0.500000$; for the mixed $\vec\Omega_{0}=(1,0,1)$ it is $0.500000$. So the torque vanishes exactly when the connection is along the spin and not otherwise.

It establishes that the source of the spin law is a commutator and that its kernel is the connection along the spin. It does not establish that the connection is derivable from the field equation: $\vec\Omega_{\imath}$ is what the polar form's fourth bracket supplies, and the equation for it is the corpus's open question.

### The Gordon Spin Term and the Vorticity

The Gordon decomposition splits the current into a convection part and a spin part, and the spin part is a bound current. The identity is

$$
J_{\Phi,\imath}=\frac{\rho}{m}P_{\Phi,\imath}+\frac{1}{2\pi\nu_m}\partial_{\jmath}\bigl(\bar{\tilde\Xi}\Sigma_{\imath\jmath}\tilde\Xi\bigr),
$$

with the second term a total divergence by construction and $\Sigma_{\imath\jmath}$ the spin generator of the algebra. [The Gordon Decomposition of the Dirac Current in Biquaternionic Form](the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.html) proves the identity on shell, in position space and in momentum space, and states that the spin term's own divergence vanishes identically because a symmetric derivative meets an antisymmetric object.

**A bound current is one whose divergence is zero, so it circulates.** The spin term is a curl of the spin density: it is non-zero exactly where the spin density varies from event to event, and its lines close on themselves. That is what makes it a magnetisation rather than a transport: it carries no charge from one place to another, and it is the current that a varying spin magnetisation produces.

The vorticity is a different object and the two are not the same. The vorticity 2-form $\omega_{\imath\jmath}=\partial_{\imath} v_{\Phi,\jmath}-\partial_{\jmath} v_{\Phi,\imath}$ is the antisymmetrised gradient of the *frame*, and it is non-zero where the velocity varies; the spin term is the divergence of the *spin density*, non-zero where the spin varies. The two have different sources in the word: the vorticity is the gradient of the boost, which is what the velocity is built from, and the spin term is the gradient of the rotor, which is what the spin direction is built from. [The Spin-Half Fluid of the Biquaternion Dirac Field](the-spin-half-fluid-of-the-biquaternion-dirac-field.html) carries the split: the frame element that squares to the velocity is the boost and the rotor does not enter it at all, so a varying rotor produces a varying spin and no vorticity.

Where they meet is the antisymmetric part of the stress. The stress's antisymmetric part is the divergence of the spin tensor, and the spin tensor is built from the velocity and the spin direction together. So the antisymmetric part is where the varying frame and the varying spin are contracted, and its vanishing is the statement that the spin is transported without torque.

The strongest objection is that this is bookkeeping. The objection says that the antisymmetric part carries no charge, so its structure is a convention of how one writes the stress and not a physical object. The answer is that the spin density itself is physical and the antisymmetric part is where the canonical tensor shows it; the Belinfante improvement moves the spin's contribution into the symmetric part's orbital slot, and the total angular momentum is the same before and after. The bookkeeping is a choice; the spin is not.

### The Frenkel Condition as the Scalar Part's Vanishing

**The Frenkel condition says the spin has no component along the flow, and in the element it says the scalar slot is zero.** With the spin element $\tilde S_{\Psi}=\rho\tfrac{h}{4\pi}i\vec u_s$ and $\vec u_s$ a real vector, the scalar part is $\rho\tfrac{h}{4\pi}i\,\vec u_{s,t}$, which vanishes exactly when $\vec u_s$ has no temporal component.

*Proposition.* $\mathrm{Sc}\,\tilde S_{\Psi}=0$ if and only if $\sum_{\jmath} S_{\imath\jmath}v_{\Phi,\jmath}=0$ in the flow's rest frame.

*Proof.* In the rest frame $v_{\Phi}=e_t$, and the spin tensor of a spin vector $\vec u_s$ is $S_{\imath\jmath}=\sum_{\rho\sigma}\varepsilon_{\imath\jmath\rho\sigma}v_{\Phi,\rho}\vec u_{\sigma}$, which has $S_{0i}=0$ exactly when $\vec u_s$ is spatial. The element's scalar part is the temporal component of $\vec u_s$, so the two conditions are the same condition.

The condition is automatic in the polar word and that is the point. The rotor is a real unit, so its image of the declared axis is a real vector with no temporal part; the scalar slot of the spin element therefore vanishes identically and the Frenkel condition is not a constraint to be imposed. That is the framework's simplification: a condition that other formulations impose is here a property of the decomposition.

What the automatic condition costs. It costs the ability to describe a spin with a temporal component. A field whose spin is not transverse to its flow has no word in this form; the corpus does not exhibit such a field, and it does not prove that none exists. The condition's automatic character is therefore a statement about the chart and not a theorem about matter.

### What Is Established and What Is Interpretation

Established. That a general stress has sixteen components, the symmetric part ten and the antisymmetric six, against the element's eight and its four usable slots. That the antisymmetric part of the canonical stress is the divergence of the spin tensor and therefore carries no total charge. That the spin tensor's twenty-four components are cut to twelve by the Frenkel condition and to three at an event. That the spin law is the rotor's equation in components, with a torque that vanishes when the connection is along the spin, checked in three configurations. That the spin element's scalar slot vanishes exactly when the Frenkel condition holds. That the Gordon spin term is a bound current, non-zero where the spin density varies. That the trace of the symmetric part is $m\Omega$, so that the pressure is $\tfrac13(\epsilon-m\Omega)$, checked on twenty-one events to $5\times10^{-15}$. That a single massive mode's symmetric part is a dust whose rest-frame spatial block vanishes, and that a massless mode's is a null dust with eigenvalues $(0,0,1)\epsilon$.

Interpretation. That the symmetric part is the fluid's energy–momentum and the antisymmetric part its spin. That the spin term of the Gordon split is a magnetisation rather than a transport. That the vorticity and the spin's variation are two faces of the same connection. That the pressure of the fluid is interference rather than a property of the particles, since a massive single mode carries none. Each is argued where it is used and none is proved here.

Not claimed. It is not claimed that the sixteen-component tensor can be written as a small collection of elements; the corpus records the question as open and this article does not close it. It is not claimed that the Belinfante relation is framework content; it is imported with its convention. It is not claimed that the spin's magnitude is dynamical; it is a normalisation. It is not claimed that the trace identity is framework content: it is the standard Dirac identity, its warrant is the field equation, and what is added here is the reading of it as an equation of state and the arithmetic that supports the reading. It is not claimed that the trace identity fixes the whole stress: the deviatoric part is a function of the spread of the momentum and not of the fluid's variables, as *The Spin-Half Fluid and the Takabayasi Correspondence*, below tabulates.

## What Is Established and What Is Interpretation

Established. The polar data of the Dirac field — the frame element, its square as the velocity, the rotor's image as the spin, the current as the density times the frame — imported from the polar article. The Gordon split into convection and magnetisation parts, imported from the Gordon article. The closure of the scalar velocity one-form, which is exact and follows from $\tilde P_\Phi=\tilde\nabla_\Phi S_{\tilde\Xi}$. The non-closure of the Dirac velocity, with the counting and the closure conditions displayed. The vorticity as the antisymmetrised frame gradient, with the shear-flow check. The frozen-frame sector and the four losses.

The comparison is established as a table and not as a claim. Every entry of §*The Three Fluids* is a statement already proved here or in the companion fluid articles, and the entry that matters is the seventh: the Dirac word is the only one of the three that carries an orientation. The correspondence of §*The Correspondence, Compared with the Other Two* rests on that entry and on the non-closure of the four brackets.

Interpretation. That the spin-half fluid belongs to the class the non-relativistic spin fluid physics literature calls a spin fluid. The correspondence is by structure — a density, a velocity and an independent spin direction, with the spin entering the current as a bound current — and not by derivation: nothing here shows that the corpus's spin direction obeys the literature's transport equation. What the corpus supplies is the exact kinematic triple and its algebra; the transport equation is a closure that the later articles add.

Not claimed. It is not claimed that the vorticity and the spin direction are tied at each event. They are independent parameters of the word, and the tie is the field equation's, not the kinematics'. It is not claimed that the frozen-frame sector is the non-relativistic limit: the non-relativistic limit of the polar article is a different reduction, in which the frame loses its boost and the rotor precesses, and a reader who wants that limit should read it there.

## Summary

Compared with the block's other two fluids, this one is the only one whose word carries the spin, and the only one whose fluid data leave the stress undetermined. The scalar fluid is a gradient flow with a Korteweg stress and no orientation; the spin-one fluid is a charged flow with a London response and no orientation; this one carries an orientation, and the orientation is exactly the extra structure that a Cosserat medium has and a dust does not. The counts run two, four and eight for parameters and equations alike, and no case is a truncation of another.

The Dirac field's fluid is a triple at each event: the proper density $\rho_{\mathrm{num}}$, the frame element $\tilde V_\Phi=ic\tilde U_{\Psi,\mathrm b}^{-2}=\gamma(ic e_t+\vec v)$ with $\langle\tilde V_\Phi\rangle_{\natural}=-c^{2}$, and the spin direction $\vec s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$. The current is the density times the frame element, the spin is the density's square root times $(\frac{1}{2\pi 2})i\vec s$, and the central angle is read by neither. The Gordon decomposition splits the current into a convection part and a bound spin part, which is a magnetisation current and contributes nothing to the total charge.

The flow is not a gradient. The scalar field's velocity is $\tilde\nabla_\Phi S_{\tilde\Xi}/m$, so its one-form is closed identically; the Dirac field's velocity is a unit element squared, so its one-form is closed only when the frame is constant. The counting makes the obstruction visible: a unit timelike element carries three functions of the coordinates and a gradient carries one, so two functions at each event are unaccounted for, and those two are the frame's variation. The vorticity $\omega_{\imath\jmath}=\partial_{\imath} v_{\Phi,\jmath}-\partial_{\jmath} v_{\Phi,\imath}$ is the antisymmetrised gradient of the frame element, read through the velocity; it vanishes for the scalar flow, it is non-zero for a shear flow with a varying rapidity, and the check gave a circulation of $0.434\,555\,977\,568\,337$ against the same closed form to fifteen digits.

The Clebsch reading adds little to the rank and something to the structure. The vorticity proper is rank two for every solution, because a projected vorticity is a two-form on three dimensions and every such two-form is simple; the rank-four row belongs to the raw derivative and to the acceleration, and it is reached only when the flow accelerates about an axis it also rotates about. What the reading adds is that the vorticity is a function of the boost's gradient and obeys no transport law, so the classical invariants of a rotational flow have no counterpart, and that the invariant of a loop is the frame's holonomy, an element of the Lorentz group, of which the scalar's $c/\nu_m$ is the central factor.

The scalar case is the frozen-frame sector: with no frame element there is nothing whose gradient could open the one-form, and with a constant frame the flow is rigid and a rigid one-form is exact. Freezing the frame loses the vorticity, the spin part of the current, the magnetisation current and the antisymmetric stress. What remains is a dust with a constant spin direction, which is the scalar fluid of the polar-form article up to the phase.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t,\ \vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, with $\vec e_{\imath}^{2}=-e_t$ |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\delta_{\imath\jmath}$ | The one metric, all coefficients $+1$; indices stay low |
| $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U$ | The Dirac field as complex modulus times frame element |
| $\varrho=\lvert\langle\tilde\Xi\rangle_{\natural}\rvert^{1/2}$ | The scale |
| $\tilde U$ | The frame element, a unit element of $\mathbb{B}$ |
| $\rho_{\mathrm{num}}=\langle\tilde\Xi\rangle_{\natural}=\varrho^{2}$ | Proper density |
| $\theta_{\mathrm{rpd}}$ | Rapidity of the boost |
| $\gamma=\cosh\theta_{\mathrm{rpd}}$ | Lorentz factor |
| $\vec u_{\mathrm b}$ | Unit vector of the boost axis |
| $\vec v=c\tanh\theta_{\mathrm{rpd}}\vec u_{\mathrm b}$ | Three-velocity |
| $\tilde V_{\Phi}=ic\tilde U_{\Psi,\mathrm b}^{-2}$ | Four-velocity of the fluid |
| $\tilde U_{\Psi,\mathrm b}$ | The boost factor of the frame |
| $\tilde u_{\mathrm r}$ | The spatial rotor |
| $\vec s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ | Spin direction, with $\vec s^{2}=-e_t$ |
| $\tilde S_{\Psi}=\rho_{\mathrm{num}}^{1/2}\frac{1}{4\pi}i\vec s$ | Spin element, Hermitian |
| $\tilde J_{\Phi}=\rho_{\mathrm{num}}\tilde V_{\Phi}$ | Number current |
| $v_{\Phi,\imath}$ | Components of $\tilde V_\Phi$, index low |
| $\omega_{\imath\jmath}=\partial_{\imath} v_{\Phi,\jmath}-\partial_{\jmath} v_{\Phi,\imath}$ | Vorticity 2-form |
| $\tilde P_{\Phi}=\tilde\nabla_\Phi S_{\tilde\Xi}$ | Four-momentum of the scalar field |
| $S_{\tilde\Xi}$ | Action of the scalar field |
| $\theta_{\mathrm{phs}}$ | $2\pi S_{\tilde\Xi}$, the spinor phase that the exponential carries |
| $\nu_m=mc$ | Mass wave number |
| $\Sigma_{\imath\jmath}$ | Spin generator of the Gordon decomposition |
| $\varepsilon_{\imath}$ | Sign weight, $+1$ temporal and $-1$ spatial |
| $\langle\tilde Q\rangle_{\natural}$ | Quaternionic norm |
| $\mathrm{Sc}(\tilde Q)$ | Scalar part |
| $c$ | Speed of light in the medium |
| $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | The field, in its word |
| $\varrho$, $\rho_{\mathrm{num}}=\varrho^{2}$ | Scale; proper density |
| $\theta_{\mathrm{pha}}$ | Angle of the word; $S=\frac{1}{2\pi}\theta_{\mathrm{pha}}$ |
| $\theta_{\mathrm{rpd}}$, $\vec u_{\mathrm b}$ | Rapidity and unit axis of the boost |
| $\theta_{\mathrm{axr}}$, $\vec u_{\mathrm r}$ | Angle and unit axis of the rotor |
| $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}^{-2}$ | The frame factor; the four-vector factor |
| $\tilde V_{\Phi}=ic\mathcal B_{\Psi}=\gamma(ic\,e_t+\vec v)$ | Four-velocity |
| $\tilde\Upsilon_{\Phi}=\tilde\nabla_\Phi\theta_{\mathrm{pha}}$ | The phase gradient; the momentum in wave-number units |
| $\tilde S_{\Psi}=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec s$ | The spin element |
| $\rho$, $v_{\imath}$, $w_{\imath}$, $\nu_{\imath}$, $\theta$ | Takabayasi's density, velocity, spin, momentum and internal angle |
| $\Omega=\barΞ_{\mathrm{wfn}}Ξ_{\mathrm{wfn}}$, $\Omega_{\mathrm{ps}}=i\barΞ_{\mathrm{wfn}}\gamma_5Ξ_{\mathrm{wfn}}$ | His scalar and pseudoscalar bilinears; $\Omega=\rho\cos\theta$ and $\Omega_{\mathrm{ps}}=\rho\sin\theta$ |
| $j_{\imath}$ | The current, with $\rho^{2}=\sum_{\imath}\varepsilon_{\imath} j_{\imath} j_{\imath}=\Omega^{2}+\Omega_{\mathrm{ps}}^{2}$ |
| $u_{\imath}$, $q_{\imath}$, $\epsilon$ | Eckart four-velocity, heat flow, and the energy density it sees |
| $\sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}=mc^{2}\rho\cos\theta$ | Trace of the stress; the mass term |
| $p$, $\pi_{j,\imath}$ | Pressure and the traceless part of the spatial block |
| $N(\tilde\Xi)=\langle\tilde\Xi\rangle_{\natural}$ | Quaternionic norm |
| $\tilde\Sigma_\Psi=w_{\mathrm{fl}}e_t+i \vec S_{\mathrm P}$ | Energy–momentum element: energy density and flux |
| $T_{\imath\jmath}$, $T_{[\imath\jmath]}$ | Stress and its antisymmetric part |
| $S_{k\imath\jmath}$ | Spin current, antisymmetric in the last two indices |
| $S_{\Psi,k,k\jmath}$ | Its components in the corpus's letters |
| $\tilde S_{\Psi}=\rho\tfrac{h}{4\pi}i\vec u_s$ | Spin density element |
| $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ | Spin direction |
| $\tilde u_{\mathrm r}^{-1}\partial_{\imath}\tilde u_{\mathrm r}=\tfrac12\vec\Omega_{\imath}$ | Rotor connection |
| $\tau_{k\jmath}$ | Torque, the spin law's source |
| $\nu_m=m$ | Mass wave number |
| $\rho=r^{2}$ | Density |
| $\Omega=\bar{\tilde\Xi}\tilde\Xi=\rho\cos\theta$ | Scalar bilinear, the mass density's number |
| $\theta$ | Internal angle between mass density and particle density |
| $\epsilon$, $p$ | Energy density ($w_{\mathrm{fl}}$ in the flow's frame) and pressure |
| $P_{\imath}$, $u_{\imath}=P_{\imath}/(m)$ | Momentum of a single mode and its unit flow |
## Further Reading

- T. Takabayasi, "Relativistic hydrodynamics of the Dirac matter," *Progress of Theoretical Physics Supplement* **4** (1957) 2–80, for the spin-half fluid, its vorticity and the spin's contribution to the current.
- David Hestenes, "Space–time structure of the Dirac theory," in *Clifford Algebras and their Applications in Mathematical Physics* (Reidel, 1986), for the rotor reading of the Dirac spinor and the velocity as a bilinear of the frame.
- F. Halbwachs, P. Hillion and J.-P. Vigier, "Lagrangian formulation of the rotational hydrodynamical model of spinning particles," *Il Nuovo Cimento* **33** (1964) 221, for the spin-half fluid's kinematics.
- Walter Gordon, "Der Comptoneffekt nach der Schrödingerschen Theorie," *Zeitschrift für Physik* **40** (1926) 117–133, for the decomposition of the current.
- W. Israel, "Relativistic thermodynamics, thermofield statistics and superfluids," *Journal of Non-Equilibrium Thermodynamics* **11** (1986) 295, for the thermodynamic reading of a fluid with an internal degree of freedom.
- The companion articles: [The Dirac Equation in Biquaternionic Polar Variables](the-dirac-equation-in-biquaternionic-polar-variables.html), [The Gordon Decomposition of the Dirac Current in Biquaternionic Form](the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.html), [The Quantum Stress Tensor of the Biquaternion Scalar Field](stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.html), [The Current Algebra](the-current-algebra.html), *The Spin-Half Energy-Momentum Tensor*, below, [The Non-Uniqueness of the Spin-Half Fluid](the-non-uniqueness-of-the-spin-half-fluid.html), [Spin-Velocity Locking on the Degenerate Sector](spin-velocity-locking-on-the-degenerate-sector.html), [The Domain of the Polar Decomposition: Invertible Elements and the Zero-Divisor Cone](the-domain-of-the-polar-decomposition-invertible-elements-and-the-zero-divisor-cone.html), and [The Sign ε and the Rigidity Constraint on Σ₁₀](the-sign-epsilon-and-the-rigidity-constraint-on-sigma-10.html), and the charged companion [The Charged Spin-Half Fluid](the-classical-spin-half-fluid-continuity-the-lorentz-force-and-the-bmt-spin-transport.html), which adds the connection and finds that it reaches the momentum and the frame and not the spin.
- Takehiko Takabayasi, "Relativistic hydrodynamics of the Dirac matter, Part I. General theory," *Progress of Theoretical Physics Supplement* 4 (1957) 1–80, the formulation compared here.
- Takehiko Takabayasi, "On the formulation of quantum mechanics associated with classical pictures," *Progress of Theoretical Physics* 8 (1952) 143–182, for the non-relativistic fluid formulation.
- David Hestenes, *Space–Time Algebra* (Gordon and Breach, 1966; second edition Birkhäuser, 2015), for the geometric reading of the Dirac field as a density, an angle and a rotor.
- Peter R. Holland, *The Quantum Theory of Motion* (Cambridge University Press, 1993), §9, for the relativistic spin fluid and the spin-transport equation it must carry.
- Luca Fabbri, *Dirac Theory in Hydrodynamic Form* (2023), for the enumeration of minimal spin-fluid systems and the non-uniqueness of the closing condition.
- C. Eckart, "The thermodynamics of irreversible processes III: Relativistic theory of the simple fluid," *Physical Review* 58 (1940) 919–924, for the frame that follows the current and the first-order entropy production.
- L. D. Landau and E. M. Lifshitz, *Fluid Mechanics*, 2nd edition (Pergamon, 1987), §127, for the frame that follows the energy flux and for the heat flow that separates the two.
- The companion articles: [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html), *The Spin-Zero Fluid*, [The Dirac Equation in Biquaternionic Polar Variables](the-dirac-equation-in-biquaternionic-polar-variables.html), [The Spin-Half Fluid of the Biquaternion Dirac Field](the-spin-half-fluid-of-the-biquaternion-dirac-field.html).
- F. J. Belinfante, "On the spin angular momentum of mesons," *Physica* 6 (1939) 887–898, for the improvement that symmetrises the stress by a divergence of the spin tensor.
- L. Rosenfeld, "Sur le tenseur d'impulsion-énergie," *Mémoires de l'Académie Royale de Belgique* 18 (1940) 1–30, for the same construction in the electromagnetic case.
- J. Frenkel, "Die Elektrodynamik des rotierenden Elektrons," *Zeitschrift für Physik* 37 (1926) 243–262, for the condition that the spin has no component along the flow.
- Takehiko Takabayasi, "Relativistic hydrodynamics of the Dirac matter, Part I. General theory," *Progress of Theoretical Physics Supplement* 4 (1957) 1–80, for the spin-half fluid whose stress carries the antisymmetric part.
- The companion articles: [The Quantum Stress Tensor of the Biquaternion Scalar Field](stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.html), [Spin Conservation and the Frenkel Condition](spin-conservation-and-the-frenkel-condition.html), [The Gordon Decomposition of the Dirac Current in Biquaternionic Form](the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.html), [The Spin-Half Fluid of the Biquaternion Dirac Field](the-spin-half-fluid-of-the-biquaternion-dirac-field.html), [The Current Algebra](the-current-algebra.html).
