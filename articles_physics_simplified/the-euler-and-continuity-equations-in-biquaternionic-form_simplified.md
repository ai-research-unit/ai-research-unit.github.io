# __The Euler and Continuity Equations in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-euler-and-continuity-equations-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the biquaternion algebra the continuity equation is the vanishing of one pairing, $\langle\tilde\nabla_\Phi,\tilde J_\Phi\rangle_{\natural}=0$, and the material derivative is another, $\langle\tilde V_\Phi,\tilde\nabla_\Phi f\rangle_{\natural}=\partial_{r_t'}f+\vec v\cdot\nabla f$, while Euler's equation is one pure-vector element equation — and the complex structure is used nowhere, which is the measurement: a fluid carries five real data at a point and the field element carries eight.

**Symbols:** $\mathbb B=\mathbb C\otimes_\mathbb R\mathbb H$, $\tilde\nabla_\Phi=-ie_t\partial_{r_t'}+\vec\nabla_\Phi$ the material gradient; $\rho_{\mathrm{num}}$ number density, $\rho_{\mathrm{mass}}=m\rho_{\mathrm{num}}$ mass density with $m$ the marker mass; $\vec v$ velocity, $p_{\mathrm{th}}$ thermodynamic pressure, $s_{\mathrm{spc}}$ specific entropy; $\vec f_{\mathrm{ext}}$ external force per unit mass; $t'=r_t'$ the time; $\tilde V_\Phi=i\,e_t+\vec v$ the flow element; $\gamma=1/\sqrt{1-\lvert\vec v\rvert^{2}}=\cosh\theta_{\mathrm{rap}}$ the Lorentz factor; $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$ the current element; $\langle\cdot,\cdot\rangle_{\natural}$ the quaternionic bilinear form, $\langle\cdot\rangle_{\natural}$ its norm; $\mathrm D_{\mathrm{mat}}=\partial_{r_t'}+\vec v\cdot\nabla=\partial_{t'}+\vec v\cdot\nabla$ the material derivative; $\tilde\Xi$ the field element, $S$ the velocity potential.

## The Load-Bearing Ideas

### 1. The data: five real numbers and a law of state

A fluid carries a number density $\rho_{\mathrm{num}}$, a velocity $\vec v$ with three components, and a specific entropy $s_{\mathrm{spc}}$; the pressure comes from a law of state $p_{\mathrm{th}}=p_{\mathrm{th}}(\rho_{\mathrm{mass}},s_{\mathrm{spc}})$ that is data of the fluid, not a consequence — a fluid without one is a family of fluids. The equations are, with $\partial_{t'}=\partial/\partial t'$: $\partial_{t'}\rho_{\mathrm{mass}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{mass}}\vec v)=0$ (continuity), $\partial_{t'}\vec v+(\vec v\cdot\nabla)\vec v=-\frac{1}{\rho_{\mathrm{mass}}}\vec\nabla_\Phi p_{\mathrm{th}}+\vec f_{\mathrm{ext}}$ (Euler), and $\partial_{t'}s_{\mathrm{spc}}+\vec v\cdot\nabla s_{\mathrm{spc}}=0$ (entropy carried by the flow). A barotropic fluid drops the temperature; dissipation is absent, and its absence is a hypothesis — with a dissipative term the equation would be Navier–Stokes instead.

### 2. The flow element and its norm

All four coefficients of an element share one unit, so the temporal slot carries a speed: $\tilde V_\Phi=i\,e_t+\vec v$ with $\vec v=v_x\vec e_x+v_y\vec e_y+v_z\vec e_z$. The $i$ is the corpus's mark on every material element, since the temporal coefficient of $\tilde R_\Phi$ is $ir_t'$ and the derivative with respect to it is $-i\partial_{r_t'}$. The norm is the inverse Lorentz factor: $\langle\tilde V_\Phi\rangle_{\natural}=-1+\lvert\vec v\rvert^{2}=-1/\gamma^{2}=-\operatorname{sech}^{2}\theta_{\mathrm{rap}}$ with $\lvert\vec v\rvert=\tanh\theta_{\mathrm{rap}}$, so the Galilean flow element is not normalised and its norm is not $-1$; the relativistic writing normalises it, $\tilde V_{\Phi,\mathrm{rel}}=\gamma\tilde V_\Phi=i\gamma e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, a difference of one central real number at each point. $\vec v$ is the vector part, not the spatial part of a four-vector.

### 3. Continuity is one pairing, and the material derivative is another

With the bilinear form $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\sum_{\imath} Q_{1\imath}Q_{2\imath}$, the identity $\langle\tilde V_\Phi,\tilde\nabla_\Phi f\rangle_{\natural}=\partial_{r_t'}f+\vec v\cdot\nabla f$ holds for every differentiable scalar $f$, and its right side is the derivative along the flow $\mathrm D_{\mathrm{mat}}f$: the temporal slot contributes $i\cdot(-i\partial_{r_t'}f)=+\partial_{r_t'}f$ because $(-i)(i)=+1$, and the three spatial slots give the convective term. With the current element $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi=i\rho_{\mathrm{num}}e_t+\rho_{\mathrm{num}}\vec v$, the identity $\langle\tilde\nabla_\Phi,\tilde J_\Phi\rangle_{\natural}=\partial_{r_t'}\rho_{\mathrm{num}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec v)$ holds and the continuity equation is its vanishing. The pairing is not the product: in the quaternion product the scalar part is $a_tb_t-\vec a\cdot\vec b$ because $\vec e_{\imath}^{2}=-e_t$, and that sign is one a fluid cannot afford. The rest of $\tilde\nabla_\Phi\tilde J_\Phi$ has a vector part whose vanishing would be another equation, and it must not be imposed.

### 4. Euler is one element equation, and what the algebra does not do

Since the temporal coefficient $i$ is constant, the material derivative of the flow element is a pure vector, and Euler is $\mathrm D_{\mathrm{mat}}\tilde V_\Phi=-\frac{1}{\rho_{\mathrm{mass}}}\vec\nabla_\Phi p_{\mathrm{th}}+\vec f_{\mathrm{ext}}$: the left side has vector part $\mathrm D_{\mathrm{mat}}\vec v$ and zero scalar part, the right side is pure vector. Continuity is one scalar pairing and Euler one element equation carrying three, so together four real equations. The complex structure is unused because of the constant on the temporal slot: a wave equation is one equation for one unknown occupying all four slots, whereas here $\vec v$ occupies only three and the fluid's data are five real numbers. The pair therefore cannot be fused into one complex equation; a fusion would need the two unknowns to be the real and imaginary parts of one complex unknown.

### 5. The count

| Object | Continuous data at a point | What they are |
| --- | --- | --- |
| The field element $\tilde\Xi$ | $8$ | scale, phase, boost (3), rotor (3) |
| The scalar field in its word | $2$ | scale, phase |
| A general fluid | $5$ | $\rho_{\mathrm{num}}$, $\vec v$, $s_{\mathrm{spc}}$ |
| A barotropic fluid | $4$ | $\rho_{\mathrm{num}}$, $\vec v$ |
| A barotropic irrotational fluid | $2$ | $\rho_{\mathrm{num}}$, the potential $S$ |

The field element's eight are $1+1+3+3=8$; the difference from the fluid's five is three, and each of the three is a datum the field does not have — the velocity's three components where the field's phase has one, the excess being the vorticity. A barotropic irrotational fluid carries $\rho_{\mathrm{num}}$ and the potential $S$, and a scalar wave function a modulus and an argument: the counts agree at two exactly, not approximately.

## What the Article Does Not Claim

It does not claim the complex structure is used: it is unused, because of the constant on the temporal slot. It does not claim the fluid's equations approximate the field's: they are the classical equations, exact in their own domain, and the field's are a different system. It does not claim the algebra improves the classical theory: every identity here is a rewriting, and a rewriting that adds no prediction is what it is. It does not claim the count decides whether a wave equivalent exists: the count is exact, but that it should decide is a programme step, which later articles find necessary and not sufficient. It does not claim the pairing is the only natural form: the algebra supplies it and the convective term singles it out, and that too is a reading. It does not impose the vanishing of the vector part of $\tilde\nabla_\Phi\tilde J_\Phi$.

## Five-Sentence Summary

1. A fluid carries five real data at a point, closed by continuity, Euler and the advection of entropy, with pressure from a law of state.
2. The flow element $i\,e_t+\vec v$ has norm $-1/\gamma^{2}$ in the Galilean writing and $-1$ when normalised.
3. Continuity is the vanishing of the pairing $\langle\tilde\nabla_\Phi,\tilde J_\Phi\rangle_{\natural}$ and the material derivative is the pairing $\langle\tilde V_\Phi,\tilde\nabla_\Phi\cdot\rangle_{\natural}$.
4. Euler is one pure-vector element equation, and the complex structure stays unused.
5. The field carries eight data and the fluid five, the difference of three being the velocity's excess components.

## One-Sentence Version

In biquaternionic form continuity is one vanishing pairing and Euler one pure-vector element equation, both exact rewritings that add no prediction, and the unused complex structure measures the distance between a five-data fluid and an eight-data field.

## What This Simplification Omits

- The detailed expansion checks; the discussion of the pairings' relation to the quaternion product in full; the notation table and further reading; the summary's restatement; the pointers to companion articles.

Kept: the claim; the symbol list; the five data and three equations; the flow element and its norm in both writings; the two pairings and the sign remark; Euler as an element equation and the non-fusion argument; the count table and the exact agreement at two; every non-claim including the "not an approximation" and "rewriting adds no prediction" statements.
