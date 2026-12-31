# __Spin-One Fluid Equations from the Proca Polar Action: A Divergence, a Projection and a Stiff Equation of State (simplified)__

----> <a href="../articles_physics/spin-one-fluid-equations-from-the-proca-polar-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Varying the Proca polar action gives four Euler–Lagrange equations, none of which is a fluid coordinate's equation: continuity is the divergence across all four — the identity that the divergence of an antisymmetric field strength vanishes, which is the Lorenz condition, and since the field is the current $A_{\imath}=\varrho u_{\imath}$ it is the continuity equation — while the Euler equation is the projection transverse to the flow, and the mass term alone yields the stiff equation of state $\epsilon=p=\frac12m^2\varrho^2$.

**Symbols:** $\tilde A_\Phi=\varepsilon i\varrho\tilde U_{\Psi,\mathrm b}$ the timelike branch with $\varrho>0$ the scale, $\varepsilon=\pm1$ the branch label, $\tilde U_{\Psi,\mathrm b}$ the boost of rapidity $\theta_{\mathrm{rap}}$ about unit axis $\vec u_{\mathrm b}$; $u_{\imath}$ the unit four-velocity; $A_{\imath}=\varrho u_{\imath}$; $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ the divergence; $F_{\mathrm{gco}}=r\Omega+dr\wedge u$ the field strength in the chart; $\nu_m=m$; $m^2$ the mass-squared; $\epsilon$ energy density and $p$ pressure; $\gamma$ the Lorentz factor.

## The Load-Bearing Ideas

### 1. The action, and the field term as a full quadratic minus a square

The action is $S[\tilde A_\Phi]=\int d^4r[\frac12\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)-\frac12 4\pi^2\nu_m^2\langle\tilde A_\Phi\rangle_{\natural}]$, and because the conjugate gradient splits additively into a scalar and a pure vector, the field term is $\frac12\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)=\frac12\mathrm{Re}\,\mathrm{Sc}[((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)^2]-\frac12S^2$.

The field strength splits algebraically as $F_{\mathrm{gco}}=r\Omega+dr\wedge u$, with $r$ the density, $\Omega_{\imath\jmath}=D_{\imath} u_{\jmath}-D_{\jmath} u_{\imath}$ built from the projected gradient $D$ — the identity $F(D)(ru)=r(Du)+dr\wedge u$ read in the chart.

### 2. Continuity is the divergence of all four equations

The field strength is antisymmetric, so the divergence of its divergence vanishes: $\partial_{\imath}(\text{the field equation})_{\imath}=0$ gives $m^2\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} A_{\imath}=0$ and hence $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(\varrho u_{\imath})=0$, which is the Lorenz condition. Since the field is the current, the Lorenz condition is the continuity equation — so continuity is not one of the four equations but what the four say when the identity is applied.

The identification needs no step, unlike the three rungs above, where the conserved current is a bilinear or a product of two factors: here the field is the current and the velocity, so no computation stands between them. The objection — that four equations means the count of two is wrong — is answered by the count: four equations, two fluid equations, and the difference is the two components that the identity and the branch condition absorb.

The scale's equation is not a density equation in the fluid's sense: it is the component of the field equation along the flow, and its content is that the four-vector is on the branch; what it supplies is the density's rate. On the Lorenz surface the four equations reduce to three, the count of helicities of a massive spin-one field — continuity removes one parameter and the three that remain are the polarisations.

### 3. The transverse part is the Euler equation

The part of the field equation orthogonal to the flow is the acceleration law: the flow's own derivative along itself equals a coefficient times the gradient of the logarithm of the density, up to the corpus's signs — the Euler equation, stated in structure rather than redisplays of the polar companion's algebra.

The force comes from the field term: the curl is $r\Omega+dr\wedge u$, varying the direction at fixed density leaves $r\Omega$ whose variation is the acceleration, and the density's gradient enters through the $dr\wedge u$ part. There is no baroclinic torque — the article's second result: a force that is a gradient of a function of the density alone cannot generate vorticity from rest, because the torque is $\vec\nabla\varrho\times\vec\nabla p/\varrho^2$ and a barotropic $p(\varrho)$ makes it vanish.

The Euler equation is not an independent variation: there is no coordinate whose equation it is, and a reader who looks for one finds the frame's three and must project — the price of a chart in which the field, not the flow, is the variable.

### 4. The equation of state comes from the mass term in three steps

First, the stress's mass part: on the timelike branch the mass term is $+\frac12 4\pi^2\nu_m^2\varrho^2$, and its contribution to the stress is proportional to the metric because the term is a pure potential with no derivative. Second, the identification: a stress of that form is a perfect fluid with $\epsilon$ and $p$ both equal to that coefficient, and null, so $\epsilon=p=\frac12m^2\varrho^2$. Third, the consequence: a stiff fluid's pressure is a function of the density, so the flow is barotropic, so the vorticity has no source — the equation of state, the sound speed and the irrotationality of a flow started from rest are three statements of one fact.

The article does not redisplay the stress's computation — the Lagrangian companion owns it — and what it claims is the reason: the mass term's being a pure potential of the density alone. The contrast with the scalar rung: there the mass term is $-\varrho^2\cosh\theta_{\mathrm{rap}}\,4\pi^2\nu_m^2$, algebraic but carrying the frame's rapidity, so it is not a function of the density alone and the scalar fluid's equation of state is not stiff.

### 5. The branches, the charge and the count

The two branches differ by the sign of the mass term and by the sign of the charge density, which is $\gamma\varepsilon\varrho$ on the timelike branch; the fluid's proper density is $\varrho$, positive by construction. The current is the field: $J_{\imath}=A_{\imath}$ is conserved on the Lorenz surface and its conservation is continuity — the sharpest difference from the three rungs above, where the current is a bilinear or a product of factors.

The count of conserved densities is one, the charge, and no spin: the spin of the massive vector is not in the chart, because the material sector's word carries the direction of the flow and not an orientation.

## The Probability Fluid and the Pilot Wave

The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The fluid pair and its flow line as beable are that reading; the continuity equation carries the density along the flow and the frequency statement is the empirical bridge the pair does not use.

## Five-Sentence Summary

1. The polar action's field term is a full quadratic minus the divergence's square, with the field strength written as $r\Omega+dr\wedge u$ in the chart.
2. Continuity is the divergence across all four Euler–Lagrange equations, an identity of the antisymmetric field strength, and it is the Lorenz condition because the field is the current.
3. The Euler equation is the transverse projection, with no baroclinic torque because the force is a gradient of a function of the density alone.
4. The mass term is a pure potential of $\varrho^2$, so its stress is null and $\epsilon=p=\frac12m^2\varrho^2$ — a stiff, barotropic fluid with no vorticity source.
5. On the Lorenz surface the four equations reduce to three, the helicity count, and the chart carries one conserved density and no spin.

## One-Sentence Version

From the Proca polar action, continuity follows as the divergence across all four equations, the Euler equation as their transverse projection with no baroclinic torque, and the stiff equation of state $\epsilon=p=\frac12m^2\varrho^2$ from the mass term alone.

## What This Simplification Omits

- The conventions section's full notation, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the action and its quadratic-minus-square split; the chart form of the field strength; the divergence identity with its two intermediate displays; the identification and the four-versus-two objection; the scale equation's role and the helicity count; the acceleration law and the curl's variation; the baroclinic torque formula; the no-independent-variation point; the three steps to the equation of state with $\epsilon=p=\frac12m^2\varrho^2$; the scalar-rung contrast with its $\cosh\theta_{\mathrm{rap}}$ mass term; the branch signs with the charge density $\gamma\varepsilon\varrho$; the current-is-field statement; and the one-density, no-spin count.
