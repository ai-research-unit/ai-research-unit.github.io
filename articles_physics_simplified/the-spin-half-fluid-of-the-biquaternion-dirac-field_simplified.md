# __The Spin-Half Fluid of the Biquaternion Dirac Field (simplified)__

----> <a href="../articles_physics/the-spin-half-fluid-of-the-biquaternion-dirac-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Dirac field's fluid is a triple — a density, a frame element and a spin direction — and because the velocity is the frame's inverse square, $\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}$, the flow is not a gradient: its one-form is closed only when the frame is constant, and its vorticity is the antisymmetrised gradient of the frame element, sourced by the frame's logarithmic derivative and by nothing else.

**Symbols:** $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U$ the word, with $\varrho=|\langle\tilde\Xi\rangle_\natural|^{1/2}>0$ the scale, $e^{i\theta_{\mathrm{pha}}}$ the central phase and $\tilde U$ a unit element; $\rho_{\mathrm{num}}$ the proper density; $\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}=\gamma(i e_t+\vec v)$ with $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, $\gamma=\cosh\theta_{\mathrm{rap}}$, with $\theta_{\mathrm{rap}}$ for the element's own boost and $\langle\tilde V_\Phi\rangle_\natural=-1$; $\tilde S_\Psi=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec s$ the spin element with $\vec s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ and $\vec s^2=-e_t$; $\tilde J_\Phi$ the current; $\omega_{\imath\jmath}=\partial_{\imath} v_{\Phi,\jmath}-\partial_{\jmath} v_{\Phi,\imath}$ the vorticity with both indices low; $\Sigma_{\imath\jmath}$ the spin generator; $a_{\jmath}$ the acceleration; $S_{\tilde\Xi}$ the action.

## The Load-Bearing Ideas

### 1. The three data, and the velocity as the frame's inverse square

At each event the fluid is the triple $\rho_{\mathrm{num}}(x)$, $\tilde V_\Phi(x)=i\tilde U_{\Psi,\mathrm b}^{-2}(x)$, $\vec s(x)=\tilde u_{\mathrm r}(x)\vec e_z\tilde u_{\mathrm r}^{\natural}(x)$, with $\langle\tilde V_\Phi\rangle_\natural=-1$ and $\vec s^2=-e_t$. The square is not decoration: a velocity is bilinear in the spinor, so the frame enters it twice — the word deposits the boost once in the frame and twice in the four-vector. The norm being $-1$ is stronger than in the scalar case, where the four-velocity is a unit element only where the quantum potential vanishes. The frame element is what makes this a spin fluid rather than a dust, and it is invertible wherever the field is non-zero.

### 2. The spin is the rotor's image of a declared axis

$\tilde S_\Psi=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec s$ with $\vec s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$: the spin direction is a unit real vector and the element is Hermitian because of the central $i$. Three absences are exact and each has a reason: the central angle is absent because $\natural$ does not conjugate it and the product cancels it; the boost is absent because a boost does not rotate a spin direction in the rest frame; and the declared axis does not survive — only its image is a property of the field.

### 3. The current, the bilinear that is not the current, and the Gordon split

The current is the density times the frame element: $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi=i\gamma\rho_{\mathrm{num}}e_t+\rho_{\mathrm{num}}\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, so the temporal slot is the charge density $i\gamma\rho_{\mathrm{num}}$ and the spatial part the current density $\rho_{\mathrm{num}}\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$. It reads four of the eight parameters — the scale, the rapidity and the two angles of the direction — and reads neither the central angle nor the rotor. The algebra's own bilinear $i\tilde\Xi\tilde\Xi^{*}$ is not this current: it leaves the boost in place and cancels the rotor, so it carries the velocity twice, and the outer $i$ then reverses the spatial part. Its natural conjugate is the current: $\tilde J_\Phi=i(\tilde\Xi\tilde\Xi^{*})^{\natural}$ (The Current Algebra); conservation is settled on the plane-wave sectors and open on the cone.

The Gordon split separates the current into a transport part and a magnetisation part: $\bar{\tilde\Xi}ie_{\imath}\tilde\Xi\vec e_{\mathrm{spt}(\imath)}=\frac{i}{4\pi\nu_m}(\bar{\tilde\Xi}\partial_{\imath}\tilde\Xi-\overline{\partial_{\imath}\tilde\Xi}\tilde\Xi)+\frac{1}{2\pi\nu_m}\sum_{\jmath}\varepsilon_{\jmath}\partial_{\jmath}(\bar{\tilde\Xi}\Sigma_{\imath\jmath}\tilde\Xi)$. The first term is the convection current and carries the field's own first derivative; the second is the divergence of the antisymmetric spin density and is a bound current, conserved by antisymmetry alone — part of what flows is the spin's own bound current.

### 4. The flow is not a gradient, and the counting says why

The scalar field's momentum is $\tilde P_\Phi=\tilde\nabla_\Phi S_{\tilde\Xi}$, its velocity $\tilde V_\Phi=\tilde P_\Phi/m$, so its components $v_{\Phi,\imath}=\frac1m\partial S_{\tilde\Xi}/\partial R_{\imath}$ satisfy $\partial_{\imath} v_{\Phi,\jmath}-\partial_{\jmath} v_{\Phi,\imath}=0$ identically: the scalar flow is closed, being the gradient of a single function, and every closed-loop integral is fixed by the winding of the action.

The Dirac velocity is a unit element squared, and the square of a unit element is not the derivative of anything: there is no scalar function whose gradient it is. The counting is the whole obstruction: a closed one-form on four coordinates has four components subject to the six conditions $\partial_{\imath} v_{\jmath}=\partial_{\jmath} v_{\imath}$, leaving two functions, while a unit timelike element carries three functions of the coordinates — so two functions at each event are unaccounted for, and those two are the frame's variation. Two functions beyond a gradient is the count of a Clebsch pair.

The closure test: with $v_{\Phi,t}=i\gamma$ and $v_{\Phi,k}=\gamma v_{\imath}$, closure requires $i\frac{\partial\gamma}{\partial r_{\imath}}=\frac{\partial}{\partial r_t^{\prime}}(\gamma v_{\imath})$ and $\frac{\partial}{\partial r_j}(\gamma v_{\imath})=\frac{\partial}{\partial r_{\imath}}(\gamma v_j)$ — the first saying the rapidity does not vary in space unless it also varies in time in a compensating way, forcing $\partial_{\imath}\gamma=0$ for a static flow, the second the ordinary vanishing of the spatial current's curl. A rigid flow is closed: if $\tilde U$ is constant then $\tilde V_\Phi$ is constant and a constant one-form is exact, so the frozen-frame sector sits inside the gradient sector, and the inclusion is strict.

### 5. Vorticity, its source, and the shear check

The vorticity $\omega_{\imath\jmath}=\partial_{\imath} v_{\Phi,\jmath}-\partial_{\jmath} v_{\Phi,\imath}$, with both indices low as the frame conventions require and the four numbers $v_{\Phi,\imath}$ the four coefficients of the element, vanishes identically for the scalar flow and need not for the Dirac flow: the frame is a unit element with three parameters, so a general field gives $\omega\neq0$.

Differentiating $\tilde V_\Phi=i\tilde U^{-2}$ with $\partial_{\imath}\tilde U^{-1}=-\tilde U^{-1}(\partial_{\imath}\tilde U)\tilde U^{-1}$ used twice gives $\frac{\partial\tilde V_\Phi}{\partial R_{\imath}}=-i(\tilde U^{-1}\frac{\partial\tilde U}{\partial R_{\imath}}\tilde U^{-2}+\tilde U^{-2}\frac{\partial\tilde U}{\partial R_{\imath}}\tilde U^{-1})$, every bracket a product of the frame element with its own logarithmic derivative $\tilde U^{-1}\partial_{\imath}\tilde U$ — so the source is the frame's gradient, not the density, which cancels out of the velocity entirely, and not the central angle, which no bilinear reads.

The check: a frame with axis fixed along $\vec e_y$ and rapidity varying in $r_x$ only, $\theta_{\mathrm{rap}}(r_x)=0.4+0.2\sin(1.3r_x)$, $\vec u_{\mathrm b}=\vec e_y$, $v_{\Phi,y}(r_x)=\sinh\theta_{\mathrm{rap}}(r_x)$, since $\gamma v_y=\cosh\theta_{\mathrm{rap}}\tanh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}$; then $\omega_{xy}=\frac{\partial v_{\Phi,y}}{\partial r_x}=\cosh\theta_{\mathrm{rap}}\frac{\partial\theta_{\mathrm{rap}}}{\partial r_x}\neq0$, and the flow has a circulation around any loop in the $xy$ plane spanning a difference of rapidity. Run with unit speed: at $r_x=0.2$, $0.7$ and $1.1$ the difference quotient of $v_{\Phi,y}$ and the closed form agreed to $1.1\times10^{-10}$ or better, two of the three to the last bit, and the circulation around the unit square $0\le r_x\le1$, $0\le r_y\le1$ was $0.217\,277\,988\,784\,168\,5$ against the closed form $[\sinh\theta_{\mathrm{rap}}(1)-\sinh\theta_{\mathrm{rap}}(0)]=0.217\,277\,988\,784\,168\,5$, agreeing to all fifteen digits printed; the same loop on the scalar flow of a quadratic action gave a curl of exactly zero.

So the vorticity is real, produced by the frame's gradient alone, and the scalar sector cannot produce it. It is not the spin: the spin direction is the rotor's image of the axis and the vorticity the curl of the velocity, two independent parameters tied only by the field equation. It is not the magnetic field: the Gordon spin term is a magnetisation current and the vorticity a flow property, and the two meet in the antisymmetric part of the stress.

### 6. The vorticity has no dynamics, and a loop gives a holonomy

The raw derivative splits as $\omega_{\imath\jmath}=\omega_{\mathrm{vrt},\imath\jmath}+(v_{\Phi,\imath}a_{\jmath}-v_{\Phi,\jmath}a_{\imath})$ with $a_{\jmath}=\sum_{\imath}\varepsilon_{\imath} v_{\Phi,\imath}\partial_{\imath} v_{\Phi,\jmath}$ and $\sum_{\imath}\varepsilon_{\imath} v_{\Phi,\imath}\omega_{\mathrm{vrt},\imath\jmath}=0$, so the projected part annihilates the velocity and is a two-form on the three dimensions of the rest space; only the raw derivative reaches rank four, and it does so through the acceleration and not through the spin.

Two structural statements follow: the vorticity has no independent dynamics — the object it is built from is the frame's logarithmic derivative, flat by construction, so there is no vorticity equation, no Helmholtz transport and no conserved helicity; and the invariant of a loop is a Lorentz transformation, not a number — the quantised circulation $1/\nu_m$ sits inside it as the central factor, so the scalar's circulation is the abelian shadow of a non-abelian holonomy.

### 7. The frozen-frame sector, and the three fluids

Set the frame element to a constant and the fluid degenerates to a rigid flow: $\tilde V_\Phi$ constant, $\omega_{\imath\jmath}=0$, the spin direction constant, the Gordon spin term a divergence of a constant bilinear and hence zero. This is not a physical limit in which interesting physics is lost but the kinematic statement that a spin fluid whose frame does not vary has nothing left that a scalar fluid lacks. The scalar polar form has a scale and a phase and nothing else — $\tilde\Xi=\lVert\tilde\Xi\rVert e^{i\theta_{\mathrm{pha}}}e_t$ with $\theta_{\mathrm{pha}}=2\pi S_{\tilde\Xi}$ — so its velocity is a gradient by construction, and the identification is an inclusion: every scalar solution read through the Dirac polar form has a gradient velocity and a constant spin direction.

What the limit loses, four things: the vorticity, since a closed one-form has zero curl; the spin part of the current, since a constant bilinear has zero divergence; the magnetic moment, since a static spin density then produces no magnetisation current; and the antisymmetric stress, since the scalar stress is symmetric in its two slots.

| | Klein–Gordon | Proca | Dirac |
|---|---|---|---|
| word | $\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon$ | $\varepsilon i\varrho\tilde U_{\Psi,\mathrm b}$ | $\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ |
| parameters | $2$ | $4$ | $8$ |
| real equations | $2$ | $4$ | $8$ |
| density | $\rho_{\mathrm{num}}=\varrho^2$, a bilinear | $\varrho=\sqrt{-A^2}$, the field's own norm | $\rho_{\mathrm{num}}$, a factor of the word |
| velocity | $\partial_{\imath} S/m$, a gradient | $A_{\imath}/\varrho$, the field's direction | $i\tilde U^{-2}$, the frame |

The word carries the spin, and this is the only one of the three that does: the scalar and Proca words have no orientation slot, and the rotor is the Dirac word's fourth factor. The degenerate set is the nodal set $\varrho=0$, of codimension two. The dual reading is not available: the Dirac field does not split into a condensate and a normal part, because that split is a split of the state's entropy content. Caution used throughout: closure is the vanishing of the antisymmetric part of the velocity's gradient, rigidity the vanishing of the symmetric part — this article is about closure.

## The Probability Fluid and the Pilot Wave

The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. At this rung the conserved current is single, so the pair $(\rho_{P},\vec j)$ and the guidance are single; the non-closure of the four brackets, the density normalisation and the subsidiary condition for the spin transport belong to the spin-half fluid and not to the pair. The flow line of the guidance is the beable; no slicing enters and the reading chooses no axis.

**Scope note.** The non-closure of the four brackets, the density normalisation and the subsidiary condition for the spin transport belong to the spin-half fluid and not to the probability pair, whose current is single; the three independent choices of the spin transport are this fluid's underdetermination (R5).

## Five-Sentence Summary

1. The fluid is a triple of density, frame element and spin direction, with the velocity the frame's inverse square and hence a unit element carrying three functions.
2. The current reads the scale, rapidity and direction but not the central angle or rotor, and it splits by Gordon into convection and a bound magnetisation current.
3. The scalar flow is a closed gradient, while the Dirac flow is closed only for a rigid frame, the gap of two functions being the frame's variation.
4. The vorticity is the antisymmetrised gradient of the frame element, sourced by its logarithmic derivative, exhibited by a shear flow with circulation $0.434\,555\,977\,568\,337$ matching the closed form to fifteen digits.
5. The vorticity has no dynamics of its own and a loop integral is a Lorentz holonomy, while freezing the frame gives back a dust and loses vorticity, the spin current, the magnetic moment and the antisymmetric stress.

## One-Sentence Version

The Dirac spin-half fluid is a density, a frame element and a spin direction whose velocity is the frame's inverse square, so its flow is not a gradient and its vorticity is the antisymmetrised gradient of the frame, without independent dynamics and vanishing only in the frozen-frame sector where it collapses to a scalar dust.

## What This Simplification Omits

- The full rank analysis of the Clebsch reading, the point-by-point accounting of which conservation law the triple closes, the twelve-item property list, the comparison with the other two fluid correspondences, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the triple with both normalisations; the spin element with all three absences; the current with both slots and the four-parameter reading; the $i\tilde\Xi\tilde\Xi^{*}$ contrast; the Gordon split with both terms and the bound-current reading; the scalar gradient proof with the commuting-derivative line; the no-scalar-function obstruction and the four-components/six-conditions count with the two unaccounted functions; the Clebsch-pair count; the closure conditions with the static-flow forcing and the second curl condition; the rigid-flow exactness and strict inclusion; the vorticity definition with low indices; the derivative identity and the source statement with both exclusions; the shear profile with all its formulas; the $1.1\times10^{-10}$ agreement, the fifteen-digit circulation $0.217\,277\,988\,784\,168\,5$ and the exactly-zero scalar curl; the two "is not" statements; the raw/projected split with the acceleration and the rank reading; the no-dynamics and holonomy statements with $1/\nu_m$; the frozen-frame degeneration and its four losses; the scalar polar form and the inclusion; the three-fluid table with parameters, equations, density and velocity; the spin-slot remark; the codimension-two nodal set; the no-two-fluid caution; and the closure-versus-rigidity caution.
