# __The Lagrangian and the Spin-One Fluid (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-spin-one-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Proca field is $A_\imath=ru_\imath$ — a magnitude and a direction, hence a density and a velocity — so the spin-one fluid is the field's own parameterisation, and in it one term does two things: the mass term $\frac{\nu_m^2}{2}r^2$ removes the redundancy and supplies the Lorenz condition, which in these variables is the continuity equation $\sum_\imath\varepsilon_\imath\partial_\imath(ru_\imath)=0$.

**Symbols:** $A_\imath$ the Proca potential; $r>0$ the magnitude (density); $u_\imath$ the direction (velocity) with $\sum_\imath\varepsilon_\imath u_\imath u_\imath=-1$; $\varepsilon_\imath$ the metric signs; $F_{\imath\jmath}=\partial_\imath A_\jmath-\partial_\jmath A_\imath$ the field strength; $\omega_{\imath\jmath}=\partial_\imath u_\jmath-\partial_\jmath u_\imath$ the vorticity; $\nu_m=mc/h$ the mass wave number; $\Gamma$ a scalar shift; $a_\imath$ the acceleration.

## The Load-Bearing Ideas

### 1. One substitution splits the field strength

Since $A=ru$, the field strength is $F_{\imath\jmath}=r\omega_{\imath\jmath}+(\partial_\imath r)u_\jmath-(\partial_\jmath r)u_\imath$: the direction's vorticity times the density, plus the density's gradient wedged with the velocity. The field strength therefore carries two independent objects — the flow's vorticity and the density's gradient — and only in a region of constant density are the two the same.

The Lagrangian, expanded with $u^2=-1$, has four terms: $\frac12[\sum_\imath(\partial_\imath r)^2-(\sum_\imath\varepsilon_\imath u_\imath\partial_\imath r)^2]-\frac{r^2}{4}\sum_{\imath,\jmath}\omega_{\imath\jmath}\omega_{\imath\jmath}$ plus a cross term and the mass — density gradient energy, vorticity energy, cross term, mass.

The cross term is what makes the free acceleration law as short as the block's: $a_\imath=-\nabla_\imath\ln r-r^{-1}E_\imath$ has no quantum force, because the two pieces of $F$ are first derivatives and no second derivative of $r$ survives the variation. There is no $\frac{h}{2\pi}$ anywhere in the derivative terms; the only place the quantum of action appears is inside $\nu_m$ — so this fluid is not a Madelung fluid but a classical field read as a medium.

### 2. The two variations, and the one genuinely needed multiplier

Splitting $\delta A_\imath=u_\imath\delta r+r\delta u_\imath$ into a longitudinal and a transverse part, the $r$ variation gives $\sum_\imath\varepsilon_\imath u_\imath(\sum_\jmath\partial_\jmath F_{\jmath\imath}-4\pi^2\nu_m^2A_\imath)=0$ — the field equation contracted with the flow — and the $\delta u$ variation, restricted to $u\cdot\delta u=0$, gives its transverse part. The Lorenz condition is neither: it is their consequence.

The unit condition is postponed rather than removed: with $A=ru$ the direction is described by parameters while $u\cdot u=1$ remains a relation among them that the action must impose, so a multiplier is genuinely needed — the one place in this layer where it is. The constraint is first class and it is the only one: the multiplier's equation enforces the condition, the condition is preserved by the flow because the density is invariant under reparameterisation of the direction, and no second condition follows. The mass term adds no constraint, being a function of magnitude and frame with no derivative of an independent variable.

### 3. One term, two jobs, and continuity

The Euler–Lagrange equation is the field equation, and its divergence is an identity on one side: $\sum_\jmath\partial_\jmath F_{\jmath\imath}=4\pi^2\nu_m^2A_\imath$ implies $0=\sum_{\imath,\jmath}\partial_\imath\partial_\jmath F_{\jmath\imath}=4\pi^2\nu_m^2\sum_\imath\partial_\imath A_\imath$, because $F$ is antisymmetric.

So the Lorenz condition is a consequence of the equation and exists exactly when $\nu_m\neq0$; and the same term removes the redundancy — with $\nu_m=0$ the action is invariant under $A_\imath\mapsto A_\imath+\partial_\imath\Gamma$, with $\nu_m\neq0$ it is not, because the mass term is not. One term supplies the condition and destroys the freedom the condition replaces.

In the fluid's variables the condition is continuity: $\sum_\imath\varepsilon_\imath\partial_\imath A_\imath=0\iff\sum_\imath\varepsilon_\imath\partial_\imath(ru_\imath)=0$. So the spin-one fluid has a continuity equation that is not an equation of motion: it is the integrability of the field equation, and it disappears with the mass.

And the flow's own expansion is not zero: differentiating $ru_\imath$ gives $\sum_\imath\varepsilon_\imath\partial_\imath u_\imath=-\sum_\imath\varepsilon_\imath u_\imath\partial_\imath\ln r$, so the velocity's divergence is the density's logarithmic derivative — the fluid is compressible even though the current is conserved.

### 4. Stress, spin, and no charge

No charge: the Proca potential is real on the material sector, so the phase rotation is not a symmetry and the parameter that would carry a charge is absent from the branch. What the chart does carry is the field's own spin, and the translation current is the chart's energy–momentum, with the mass term contributing $\frac12\nu_m^2|\vec A|^2$ to the energy density and the frame's sigma-model term the rest.

The mass term's two jobs are kept apart because they concern different objects: it fixes the longitudinal coefficient, a statement about the stress, and it makes the spin's longitudinal polarisation physical, a statement about the spin current. With no charge there is no sign to fix, and the spin's sign is the frame's — the sharpest difference between this rung and the two below it, and why this is a fluid of a field rather than of a medium.

### 5. What the chart adds and what it only relabels

Adds: the mass term's double role stated once — it removes the redundancy and supplies the condition that replaces it, which in the fluid's variables is continuity; the pair of variations as the field equation's longitudinal and transverse parts with the Lorenz condition as their consequence; the identification of the equation of state with the mass term, the one term carrying the density and no gradient, fixing the pressure in one line; and the branch as a pressure sign.

Does not add: no new equation (the four components are the field's), no new current (the Proca current is $\nu_m^2A_\imath$ up to normalisation, and it is the field), no local invariance to discuss because the mass removed it, and no thermodynamics.

The one thing the action says that the equations cannot: the Lorenz condition, the loss of redundancy, the continuity equation and the stiffness of the flow are four statements about four different objects, and in the action they are one term.

A difference from the spin-half fluid: there the torque was the new object, here the pressure is — a spin-one fluid has no torque because its spin is a frame and not a density of angular momentum.

## Five-Sentence Summary

1. Writing $A_\imath=ru_\imath$ is not an imposed polar decomposition but the field's own parameterisation, and it splits the field strength into vorticity times density plus the density gradient wedged with velocity.
2. The density's and direction's variations are the longitudinal and transverse parts of the field equation, while the unit condition on the direction is the one place in the layer where a Lagrange multiplier is genuinely needed.
3. The mass term does two things at once: it makes the Lorenz condition follow from the equation — which in fluid variables is the continuity equation — and it removes the local shift symmetry the condition replaces.
4. The energy–momentum is the whole content, with the mass contributing $\frac12\nu_m^2|\vec A|^2$ to the energy density, and there is no charge because the potential is real and no central phase exists.
5. The action's gain is that four statements about four objects are one term, and its cost is nothing new: no new equation, no new current, no thermodynamics.

## One-Sentence Version

The spin-one fluid is the Proca field read in its own variables, where the mass term simultaneously supplies the Lorenz condition — continuity — and destroys the redundancy that condition replaces, leaving stress and spin as the only currents and no charge at all.

## What This Simplification Omits

- The conventions section in full, the detailed variation algebra for both variations, the rank-two vorticity argument and the rest-space projection, the fluid-chart-against-block comparison, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the field strength split with its two objects and the constant-density remark; the four-term Lagrangian and the cross term's role in the acceleration law; the absence of $\frac{h}{2\pi}$ and the Madelung contrast; the two variations and their results; the unit condition and the first-class multiplier; the divergence identity and the Lorenz condition's existence condition; the redundancy removal; continuity as integrability; the nonzero expansion; the charge argument; the stress and spin, including the mass term's two jobs and the sign remark; the adds and does-not-add list; the one-term-four-statements claim; and the pressure-versus-torque comparison.
