# __The Lagrangian and the Proca Equation in Polar Variables (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-proca-equation-in-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Substituting the polar word of the material sector into the Proca action is a change of variables and not a new theory: the field term splits into a full quadratic minus its scalar square, the mass term becomes a pure power of the modulus $\varrho$ whose sign *is* the branch — $+\frac12 4\pi^2\nu_m^2\varrho^2$ timelike, $-\frac12 4\pi^2\nu_m^2\varrho^2$ spacelike — and the chart's gain is the identification of three jobs, not a simplification of the equations.

**Symbols:** $\tilde A_\Phi$ the anti-Hermitian potential; $\tilde F$ the field strength; $\nu_m=m$ the mass wave number; $\langle\tilde A_\Phi\rangle_{\natural}$ the biquaternion norm; $\varrho>0$ the modulus; $\varepsilon=\pm1$ the timelike branch sign; $\tilde U_{\Psi,\mathrm b}$ the boost with rapidity $\theta_{\mathrm{rap}}$ and axis $\vec u_{\mathrm b}$; $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ the scalar projection; $\Gamma_{\imath}=\tilde U_{\Psi,\mathrm b}^{-1}\partial\tilde U_{\Psi,\mathrm b}/\partial R_{\imath}$; $\mathrm{ch}=\cosh\frac{\theta_{\mathrm{rap}}}{2}$, $\mathrm{sh}=\sinh\frac{\theta_{\mathrm{rap}}}{2}$; $\epsilon$ the permittivity; $a_t^{\prime}$ the scalar potential.

## The Load-Bearing Ideas

### 1. The action in the chart, and the sign that is the branch

The word is piecewise: $\tilde A_\Phi=\varepsilon i\varrho\tilde U_{\Psi,\mathrm b}$ on $\langle\tilde A_\Phi\rangle_{\natural}<0$ and $\tilde A_\Phi=\varrho\tilde U_{\Psi,\mathrm b}\vec u$ on $\langle\tilde A_\Phi\rangle_{\natural}>0$, with $\varrho>0$, $\varepsilon=\pm1$ and $\tilde U_{\Psi,\mathrm b}$ the boost of rapidity $\theta_{\mathrm{rap}}$ and axis $\vec u_{\mathrm b}$.

Because the scalar part of the conjugate gradient splits additively from the vector part, the field term is the full quadratic minus its scalar square: $\frac12\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)=\frac12\mathrm{Re}\,\mathrm{Sc}[((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)^2]-\frac12S^2$. And the mass term is a pure power of the modulus, $-\frac12 4\pi^2\nu_m^2\langle\tilde A_\Phi\rangle_{\natural}=+\frac12 4\pi^2\nu_m^2\varrho^2$ timelike and $-\frac12 4\pi^2\nu_m^2\varrho^2$ spacelike.

The sign of the mass term in the chart is the branch: it is the causal character of the four-vector, read as the sign of the term — the article's cleanest new statement.

### 2. The variation is a change of variables, and the singularity is the chart's

The word is a bijection from the parameter set onto the branch, smooth with smooth inverse away from the coordinate singularity at the pure scalar-potential line; so $\frac{\delta S}{\delta q_i}=(\frac{\delta S}{\delta\tilde A_\Phi})|_{\tilde A_\Phi=\digamma_{\mathrm{pot}}(q)}\cdot\frac{\partial\digamma_{\mathrm{pot}}}{\partial q_i}$ with invertible Jacobian, and the chart's equations vanish if and only if the element-form equation holds. Four parameters, four equations; the variational route and the substitution route are the same route.

The singularity bounds the argument and belongs to the chart: on the timelike branch $\varrho=\sqrt{-\langle\tilde A_\Phi\rangle_{\natural}}$ and $\varepsilon=\mathrm{sign}\,a_t^{\prime}$ are single-valued, but $\vec u_{\mathrm b}$ is not, being $\vec A$ divided by its length.

The explicit equations: the scalar part is $(\Box_\Phi-4\pi^2\nu_m^2)\varrho+\varrho\sum_{\imath}\mathrm{Sc}(\Gamma_{\imath}^2)=0$, and the scalar-free part is $\sum_{\imath}(\frac{\partial\Gamma_{\imath}}{\partial R_{\imath}}+\Gamma_{\imath}^2-\mathrm{Sc}(\Gamma_{\imath}^2))+2\sum_{\imath}\frac{\partial\ln\varrho}{\partial R_{\imath}}\Gamma_{\imath}=0$, the subtraction of $\mathrm{Sc}(\Gamma_{\imath}^2)$ being what makes it traceless. For a fixed boost axis the pair reduces to $(\Box_\Phi-4\pi^2\nu_m^2)\varrho+\frac14\varrho\sum_{\imath}(\frac{\partial\theta_{\mathrm{rap}}}{\partial R_{\imath}})^2=0$ and $\sum_{\imath}\frac{\partial}{\partial R_{\imath}}(\varrho^2\frac{\partial\theta_{\mathrm{rap}}}{\partial R_{\imath}})=0$ — a massive scale equation with a rapidity-gradient source and a conservation law with density $\varrho^2$ — which is the form the polar article verifies numerically, with the mass term entering as $+\nu_m^2\varrho$ on the timelike branch.

### 3. What each piece does: three jobs in one Lagrangian

The term $-\frac12S^2$ is the only piece that pairs the scalar projection with itself; its variation produces the scalar equation that is the Lorenz condition, and the remaining pieces produce the two dynamical equations. So the element-form Lagrangian separates into curl, scalar square and mass, and the middle piece is identified as what the projection removes and as the term whose variation carries the Lorenz condition.

The chart's form of the condition is $S=\varepsilon[\mathrm{ch}\,\partial_{r_t^{\prime}}\varrho-\mathrm{sh}\,\vec u_{\mathrm{rap}}\cdot\nabla\varrho+\frac12r\,\mathrm{sh}\,\partial_{r_t^{\prime}}\theta_{\mathrm{rap}}-\frac12r\,\mathrm{ch}\,\vec u_{\mathrm{rap}}\cdot\nabla\theta_{\mathrm{rap}}-r\,\mathrm{sh}\,\vec\nabla_\Phi\cdot\vec u_{\mathrm{rap}}]=0$: the divergence of the four-vector in the chart's variables, the secondary constraint, removing one of the four parameters on shell and leaving three.

It is implied, and the variational reading says why: in element form it follows from the divergence of the equation, in the chart from the variation of the $-\frac12S^2$ term together with the rest. What it is not: not a fluid continuity equation and not a guidance equation, because the material sector has no phase and therefore no phase current to conserve.

### 4. The count of constraints, and why the chart saves one and not three

The Hessian has rank three: the kinetic part is $\frac12\epsilon\vec E^2$ with $\vec E=-\vec\nabla_\Phi a_t^{\prime}-\partial_{t^{\prime}}\vec A$, so only $\vec A$ carries velocities and $\frac{\partial^2\mathcal{L}}{\partial\dot q_i\partial\dot q_j}=\epsilon\frac{\partial\vec A}{\partial q_i}\cdot\frac{\partial\vec A}{\partial q_j}$ is an outer product of four vectors in three dimensions — rank at most three, exactly three where they span $\mathbb{R}^3$. The null direction is the scalar potential, and preserving the primary constraint in time produces the Lorenz condition, so the pair is second class and the physical count is three.

| what is counted | element form | chart | Takabayasi's tensor form |
|---|---|---|---|
| unit condition of the frame | automatic | automatic, by the word | one multiplier |
| unit spin direction | absent | absent | three multipliers $A_1,A_2,A_3$ |
| primary constraint | $\pi_=0$ | rank-three Hessian | rank-three Hessian |
| secondary constraint | Lorenz | Lorenz | Lorenz |

The chart's gain is the first row: the boost is parametrized, not constrained, so its unit condition costs nothing and the count saved is one, not three. The second row is not a comparison at all — the material sector has no spin direction — and the Schrödinger case differs because there the Lagrangian is linear in $\dot\theta_{\mathrm{pha}}$, making the conjugate momentum vanish identically and requiring Dirac analysis, whereas here the Lagrangian is quadratic in the velocities.

### 5. The branch is an input, and the reconstruction has limits

The reconstruction is exact on a branch: the two norms give $\varrho$ and $\theta_{\mathrm{rap}}$, the direction gives the axis, and the word can be inverted there. But the branch is an input and not an output — the two branches differ by the sign of the algebraic mass term, and which one a field occupies is a datum of that field.

Limits: $\varrho>0$ excludes the zero element, and the mass shell's two branches meet only through the origin, which is excluded; the rotor's angle must be closed at $2\pi$ or the word misses every element whose rotor factor is $-e_t$; the phase ranges over a half-open interval of length $\pi$, because an element and its negative are distinct. And the reconstruction does not give the flow: the bijection makes the variation the same variation, not the constrained system's flow the element equation's flow.

### 6. One current, and what the principle adds

The free Proca field has no phase symmetry: the potential is real on the material sector, so a central phase rotation is a complexification rather than a symmetry. Translation invariance gives the canonical energy–momentum tensor, whose components in the chart are the energy density $\frac12(\epsilon\vec E^2+\vec B^2/\mu+\nu_m^2|\vec A|^2)$ and the Poynting flux.

What the absence means: the parameter that would carry a charge is $\theta_{\mathrm{pha}}$, and the chart's Lagrangian does not contain it; the hand check is the Hessian's three non-zero momenta and one zero, and the zero one is not a charge but the primary constraint — a charge would be a non-zero momentum whose conservation follows from a symmetry.

Adds: the action in the chart with the mass term a definite power of the modulus and its sign as the branch; the explicit separation into curl, scalar square and mass with the middle piece's job; the exactness of the variational principle by change of variables; the correct count of constraints; and the fixed-axis reduction. Does not add: no new prediction or solution, no removal of the constraints, no second current, and no simplification of the equations, which are nonlinear in the parameters and longer than the field equation they encode. What the chart simplifies is the identification of the three jobs.

## Five-Sentence Summary

1. Substituting the polar word into the Proca action is a bijective change of variables, so the chart's Euler–Lagrange equations are the element-form equation and nothing else.
2. The field term splits into the full quadratic minus its scalar square, the mass term becomes a definite power of $\varrho$, and the sign of that power is the branch.
3. The $-\frac12S^2$ piece carries the Lorenz condition, the other pieces the two dynamical equations, and the fixed-axis reduction gives a massive scale equation plus a conservation law with density $\varrho^2$.
4. The Hessian's rank-three structure gives one primary and one secondary constraint and three physical parameters, the chart saving one multiplier because the boost is parametrized rather than constrained.
5. The branch is an input, the equations are not simplified, and only energy–momentum survives as a current because the chart's Lagrangian contains no phase.

## One-Sentence Version

The polar chart re-reads the Proca variational problem without changing it, and its value is diagnostic: the mass term's sign displays the branch, the middle piece displays the Lorenz condition, and the rank-three Hessian displays the constraint count of three physical modes.

## What This Simplification Omits

- The conventions section, the full derivation of the four logarithmic-derivative brackets and why the Proca action keeps more of them than the scalar action, the parameter-basis-versus-bracket-basis discussion, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; both branches of the word; the split of the field term and the mass term's branch sign; the change-of-variables argument with its Jacobian and the chart's singularity; the two explicit equations and the fixed-axis reduction with the numerical-verification remark; the three jobs of the three pieces; the Lorenz condition in the chart with $\mathrm{ch}$ and $\mathrm{sh}$; what the condition is not; the rank-three Hessian and the null direction; the constraint table; the one-multiplier gain and the Takabayasi comparison; the branch-as-input qualification; the three reconstruction limits; the single current with its energy density; and the adds/does-not-add list.
