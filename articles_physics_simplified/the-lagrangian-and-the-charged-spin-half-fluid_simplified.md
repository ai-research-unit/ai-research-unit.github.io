# __The Lagrangian and the Charged Spin-Half Fluid (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-charged-spin-half-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Because the connection is a central element, in the bracket decomposition of the logarithmic derivative it reaches the phase's bracket and the boost's bracket and none of the others, so the charged spin-half fluid gets a force without a torque, its canonical table is unchanged by the coupling, and every norm survives because a connection transports and does not measure.

**Symbols:** $\tilde A_\Phi=ia_t^{\prime}e_t+\sum_\imath A_\imath\vec e_\imath\in\mathbb B_\Phi$ the Hermitian connection, $a_t^{\prime}$ its temporal component and $A_\imath$ the spatial ones; $ϙ$ the charge, $h$ the action quantum, $c$ the speed of light; $\rho_{\mathrm{chg}}$ the charge density, $\theta_{\mathrm{pha}}$ the phase, $\beta$ the boost parameter, $\vec n_{\mathrm{rot}}$ the rotation axis, $\vec\omega_{\mathrm r}$ the rotor's angular velocity; $\mathcal R_{\mathrm{pha}}$ and $\mathcal R_{\mathrm{rpd}}$ the two covariant rates; $\tilde\Xi$ the field, $\digamma_{\mathrm{cph}}$ the central phase with angle $\Gamma$; $\tilde V_\Phi$ the four-velocity, $\tilde U_{\Psi,\mathrm b}$ the boost, $\tilde P_{\mathrm{mech}}$ the mechanical momentum, $m$ the mass; $\vec\pi$ the mechanical momentum density, $\vec v=\vec\pi/m$; $F_{\imath\jmath}$ the field strength, $\tilde J_\Phi$ the current; $\vec p_{\mathrm{spin}}$ the spin momentum; $\varrho$ the scale.

## The Load-Bearing Ideas

### 1. The coupling reaches two of the four brackets

| bracket | type | what the free bracket reads | what the connection adds |
| --- | --- | --- | --- |
| scale | real scalar | $\partial_\imath\ln\varrho$ | $0$ |
| phase | central imaginary | $\partial_\imath\theta_{\mathrm{pha}}$ | $-\frac{2\piϙa_t^{\prime}}{h}$ in the time slot |
| boost | Hermitian | the rapidity's connection | $\frac{2\piϙ\vec A}{h}$ in the spatial slots |
| rotor | real vector | $\vec\omega_{\mathrm r}$'s connection | $0$ |

Since $\tilde A_\Phi$ is Hermitian, $\frac{2\pi iϙ}{h}\tilde A_\Phi=\frac{2\pi iϙ}{h}a_t^{\prime}e_t+\frac{2\pi iϙ}{h}\vec A$, whose first term is central imaginary and whose second is Hermitian with a real vector coefficient; so the connection joins the phase's and boost's brackets and cannot join the scale's or the rotor's. The two zeros are structural: the scale is real and the connection has no real scalar part, the rotor is a real vector and the connection has no real vector part. A torque would have to enter the rotor's bracket, so the absence of a torque is the absence of a term, not a computation.

### 2. The kinetic term and the two covariant rates

The free kinetic term is $\mathcal L_{\mathrm{kin}}=\frac{h}{2\pi}c\rho_{\mathrm{chg}}(\dot\theta_{\mathrm{pha}}-\beta\vec n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r})$ and the coupled one is $\frac{h}{2\pi}c\rho_{\mathrm{chg}}(\mathcal R_{\mathrm{pha}}-\beta\mathcal R_{\mathrm{rpd}})$, the two covariant rates being the time slots of the phase's bracket and of the boost's. The first is the invariant phase rate $\dot\theta_{\mathrm{pha}}-\frac{2\piϙa_t^{\prime}}{h}$; if the coupling had a rotor-bracket component, the second rate would acquire a term independent of $\beta$ and the spin would be canonically visible at rest, and it has none, so the weight stays $\beta$. The coupling enters the time slot with the same sign in the fluid chart as in the element chart, because the substitution is the same; the difference is that here it also enters the boost's bracket.

### 3. The canonical table is unchanged, and that is "no torque"

The momenta are $p_{\theta_{\mathrm{pha}}}=\frac{h}{2\pi}c\rho_{\mathrm{chg}}$, $\vec p_{\mathrm{spin}}=-\frac{h}{2\pi}c\rho_{\mathrm{chg}}\beta\vec n_{\mathrm{rot}}$, and $p_{\theta_{\mathrm{rpd}}}=p_{u_{\mathrm b}}=p_{\varrho}=0$, and the coupling changes none of them. The invariance of the table is "no torque" stated canonically: a torque is a change in the spin's momentum, the spin's momentum is a closed form in the rotor and the boost, and the connection is in neither. The same table gives $\langle\tilde V_\Phi\rangle_\natural=-c^{2}$ for every field, because the velocity is built from the boost element and the boost's bracket is untouched; in the scalar fluid, where the velocity is $\tilde P_{\mathrm{mech}}/m$ with the mass shell carrying $-2Q_{\mathrm{qnt}}/m$ on its right-hand side, the coupling does change the norm. The action is first order in the canonical coordinates and the covariant substitution does not raise the order, and the variation itself shows why the table cannot change: a central element commutes with the frame and with the rotor.

### 4. Gauge: a central multiplication is absorbed by the phase's factor

Under $\tilde\Xi\mapsto\tilde\Xi\digamma_{\mathrm{cph}}$ with $\digamma_{\mathrm{cph}}\in\mathbb C$ central, the logarithmic derivative shifts by $\digamma_{\mathrm{cph}}^{-1}\partial_\imath\digamma_{\mathrm{cph}}=\frac{2\pi iϙ\partial_\imath\Gamma}{h}$, which is central and cancels against the transformed connection, while the frame's brackets do not see it at all. A local transformation is a multiplication of the word by a central factor, the word's factors are the phase's and the frame's, and a central multiplication can be absorbed into the phase's factor.

### 5. What the currents carry

The charge current is $q\rho_{\mathrm{chg}}$ and $q\rho_{\mathrm{chg}}\vec v$ with $\vec v=\vec\pi/m$; the spin current is the canonical table's $\vec p_{\mathrm{spin}}$; and the stress is the free one with the mechanical momentum, its divergence being $-ϙ\sum_\jmath F_{\imath\jmath}J_\jmath$ plus the free spin term. The charge's sign is $q$'s and the spin's is the frame's, negative, and the product of the two signs is the spin's contribution to the energy — the product the canonical table records. Because the connection is central it multiplies the rotor and the frame without a side, so the covariant derivative changes the phase's rate and the spatial gradient and leaves the frame's algebra alone; the mass appears in the energy and not in the charge. The vorticity stays the frame's: at the scalar rung the velocity is a gradient, $\tilde V_\Phi=\tilde P_{\mathrm{mech},\Phi}/m$ with $\tilde P_\Phi=\tilde\nabla_\Phi S_{\tilde\Xi}$, while at the spinor rung it is a square, $\tilde V_\Phi=ic\tilde U_{\Psi,\mathrm b}^{-2}$, so the field cannot supply the rotation because the fluid cannot. The principle adds the reach table with its two structural zeros, "no torque" as the invariance of the weight $\beta$, and the canonical table; it adds no new equation, no closure and no new current.

## Five-Sentence Summary

1. The connection is central and Hermitian, so its time slot is central imaginary and its spatial slots real-vector-coefficiented, which puts it in the phase's and boost's brackets and in neither the scale's nor the rotor's.
2. The kinetic term keeps its form with the two rates made covariant, and the weight of the spin rate stays $\beta$ because no rotor-bracket component exists.
3. The canonical table — $p_{\theta_{\mathrm{pha}}}=\frac{h}{2\pi}c\rho_{\mathrm{chg}}$, $\vec p_{\mathrm{spin}}=-\frac{h}{2\pi}c\rho_{\mathrm{chg}}\beta\vec n_{\mathrm{rot}}$, the rest zero — is unchanged by the coupling, which is "no torque" read canonically.
4. The velocity is the square of a unit boost element, so $\langle\tilde V_\Phi\rangle_\natural=-c^{2}$ for every field, while the scalar fluid's gradient velocity does change under the coupling.
5. The charge current carries $q\rho_{\mathrm{chg}}$, the spin current is the frame's, the stress's divergence is the Lorentz force density plus the free spin term, and the vorticity remains the frame's.

## One-Sentence Version

A central connection can only reach the phase and boost brackets of the spin-half fluid, giving a force without a torque, an unchanged canonical table and surviving norms, because a connection transports rather than measures.

## What This Simplification Omits

- The conventions section, the two-settings discussion, the open questions, the fluid-alone section and the notation table.

Kept: the claim; the symbol list; the four-bracket table with both structural zeros and the torque remark; the kinetic term with both covariant rates and the $\beta$-weight argument; the canonical table and the norm result with the scalar contrast; the gauge absorption; and the currents, the sign product and the vorticity statement.
