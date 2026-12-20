# __The Proca Equation in Biquaternionic Polar Variables (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-proca-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Proca potential is a four-real-dimensional element of the material sector, so its polar word is piecewise — $\tilde A_\Phi=\varepsilon i\varrho\tilde U_{\Psi,\mathrm b}$ timelike and $\tilde A_\Phi=\varrho\tilde U_{\Psi,\mathrm b}\vec u$ spacelike, four parameters for four components on each branch — its logarithmic derivative has two brackets and not four, and the equation separates into a scale equation with a frame-connection source and a transport law with conservation form.

**Symbols:** $\tilde A_\Phi$ the anti-Hermitian potential; $\langle\tilde A_\Phi\rangle_{\natural}$ its biquaternion norm; $\varrho>0$ the modulus; $\varepsilon=\pm1$ the sign of the scalar potential; $\tilde U_{\Psi,\mathrm b}$ the boost; $\vec u$ a real unit vector; $\Gamma_{\imath}=\tilde U_{\Psi,\mathrm b}^{-1}\partial\tilde U_{\Psi,\mathrm b}/\partial R_{\imath}$ the frame bracket; $\theta_{\mathrm{rap}}$ the rapidity; $\theta_{\mathrm{pha}}$ the central angle; $\nu_m=m$; $a_t^{\prime},\vec A$ the scalar and vector potentials; $\mathrm{ch}=\cosh\frac{\theta_{\mathrm{rap}}}{2}$, $\mathrm{sh}=\sinh\frac{\theta_{\mathrm{rap}}}{2}$; $\theta_{\mathrm{pwp}}$ the plane-wave phase.

## The Load-Bearing Ideas

### 1. Why the four-factor word does not apply

The polar word of the scalar and spinor equations, $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, carries eight real parameters and is a bijection onto the Invertible set; the Proca potential is not a general element but a member of the four-real-dimensional anti-Hermitian sector, so substituting eight parameters into it would lose or add a condition.

The central angle is simply absent: a real four-vector has no phase to carry one. So the word is the polar decomposition of a real four-vector, and its two branches are the two signs of the Minkowski form.

### 2. The word and its two brackets

Timelike: $\tilde A_\Phi=\varepsilon i\varrho\tilde U_{\Psi,\mathrm b}$ where $\langle\tilde A_\Phi\rangle_{\natural}<0$; spacelike: $\tilde A_\Phi=\varrho\tilde U_{\Psi,\mathrm b}\vec u$ where $\langle\tilde A_\Phi\rangle_{\natural}>0$; with $\varrho>0$, $\varepsilon=\pm1$ the sign of the scalar potential, and $\vec u$ a real unit vector. Each branch carries four parameters for four components, so the chart is exact and no condition is lost or added.

The logarithmic derivative is $\tilde A_\Phi^{-1}\partial\tilde A_\Phi/\partial R_{\imath}=\partial\ln\varrho/\partial R_{\imath}+\Gamma_{\imath}$ on the timelike branch, and the same with the frame conjugated by $\vec u$ and one term added on the spacelike one. The central bracket of the Dirac word is absent identically in both branches, and the scalar bracket is exactly the gradient of $\ln\varrho$ — that absence being the polar form of the field's reality.

### 3. The equation separates into scale and transport

Multiplying the Proca equation (on the Lorenz surface, $\Box_\Phi\tilde A_\Phi=4\pi^2\nu_m^2\tilde A_\Phi$) by $\tilde A_\Phi^{-1}$ gives an exact identity whose frame part is a Maurer–Cartan identity, $\tilde U^{-1}\Box_\Phi\tilde U=\sum_{\imath}(\partial_{\imath}\Gamma_{\imath}+\Gamma_{\imath}^2)$. Taking the scalar part, with $\mathrm{Sc}\,\Gamma_{\imath}=0$ so the cross term drops:

$$
(\Box_\Phi-4\pi^2\nu_m^2)\varrho+\varrho\sum_{\imath}\mathrm{Sc}(\Gamma_{\imath}^2)=0,
$$

and taking the scalar-free part:

$$
\sum_{\imath}\Bigl(\frac{\partial\Gamma_{\imath}}{\partial R_{\imath}}+\Gamma_{\imath}^2-\mathrm{Sc}(\Gamma_{\imath}^2)\Bigr)+2\sum_{\imath}\frac{\partial\ln\varrho}{\partial R_{\imath}}\Gamma_{\imath}=0,
$$

which is a Hermitian-vector equation with three real components; one real equation plus three gives four, for four parameters, so the count is exact.

The subtraction of $\mathrm{Sc}(\Gamma_{\imath}^2)$ is what makes the second display traceless: without it the term $\sum_{\imath}\Gamma_{\imath}^2$ would repeat the source of the scalar equation. The first equation is a Klein–Gordon equation for the scale with source $\sum_{\imath}\mathrm{Sc}(\Gamma_{\imath}^2)$, the trace of the square of the frame's Maurer–Cartan form — vanishing when the frame is constant, and the closest analogue in this sector to the quantum potential, though not the same object, because there is no phase.

With the axis fixed, $\Gamma_{\imath}=\frac12\partial_{\imath}\theta_{\mathrm{rap}}\,i\vec u_{\mathrm{rap}}$ and the pair reduces to $(\Box_\Phi-4\pi^2\nu_m^2)\varrho+\frac14\varrho\sum_{\imath}(\partial_{\imath}\theta_{\mathrm{rap}})^2=0$ and $\sum_{\imath}\partial_{\imath}(\varrho^2\partial_{\imath}\theta_{\mathrm{rap}})=0$: the rapidity flows with density $\varrho^2$, and the conservation is exact. The spacelike branch repeats the three steps with the same shape, longer because $\vec u$ is differentiated as well as the frame.

### 4. The Lorenz condition is one divergence, and not half of a pair

On the timelike branch $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)=\partial a_t^{\prime}/\partial r_t^{\prime}+\vec\nabla_\Phi\cdot\vec A$, and substituting the word gives $S=\varepsilon[\mathrm{ch}\,\partial_{r_t^{\prime}}\varrho-\mathrm{sh}\,\vec u_{\mathrm{rap}}\cdot\nabla\varrho+\frac12rs\,\partial_{r_t^{\prime}}\theta_{\mathrm{rap}}-\frac12rc\,\vec u_{\mathrm{rap}}\cdot\nabla\theta_{\mathrm{rap}}-rs\vec\nabla_\Phi\cdot\vec u_{\mathrm{rap}}]=0$ — the divergence of the four-vector written in the word's variables, and nothing more.

It is a continuity equation outright, because on the timelike branch the four-potential *is* the current: with $\varrho=\sqrt{-\langle\tilde A_\Phi\rangle_{\natural}}$ and $u_{\imath}=A_{\imath}/\varrho$, the divergence is that of $ru_{\imath}$. It is not the first member of a pair: in the scalar Madelung case the phase equation is continuity for $\rho_{\mathrm{num}}=\varrho^2$ and the modulus equation is Hamilton–Jacobi with the quantum potential, and here there is no phase equation to pair with. The condition is implied and not imposed: the element form proves the divergence of the Proca equation forces $S=0$ without using polar variables, so the polar display is a reading of an equation already true.

### 5. Plane waves, and the branch as a region

For $\tilde A_\Phi=\tilde A_0\cos\theta_{\mathrm{pwp}}$ with constant timelike $\tilde A_0$ and $\theta_{\mathrm{pwp}}=2\pi\nu_t^{\prime}r_t^{\prime}-2\pi\vec\nu_\Phi\cdot\vec r$, the word is $\varrho=|\cos\theta_{\mathrm{pwp}}|\sqrt{-\langle\tilde A_0\rangle_{\natural}}$ with constant boost and $\varepsilon=\mathrm{sign}\cos\theta_{\mathrm{pwp}}$: the boost is fixed by the amplitude and all spacetime dependence sits in the scale. The frame bracket vanishes, the scale equation reduces to $(\Box_\Phi-4\pi^2\nu_m^2)\varrho=0$, which the cosine satisfies on each side of a node with the correct sign.

The branch is a property of the point: the sign of $\langle\tilde A_\Phi\rangle_{\natural}$ varies in spacetime because the field's local value varies, and a timelike plane wave crosses the light cone on its nodal surfaces. This is not the scalar case's nodal set and is larger: there the chart fails only where $\varrho=0$, a codimension-two set, while here it fails on the whole light cone of field values.

### 6. What the polar form adds and does not

Adds: a word for the material sector with the exact count, so no condition, no multiplier and no constraint analysis; the two surviving brackets with the proof that the central one is absent identically; the separation into scale and transport with the fixed-axis conservation law; and the polar reading of the Lorenz condition as one divergence with the reason no Madelung pair accompanies it.

It does not supply a guidance equation, a quantum potential, or a phase current, because there is no phase — the polar form of the material sector is a magnitude–direction decomposition of a real four-vector.

## Five-Sentence Summary

1. The Proca potential lives in the four-real-dimensional material sector, so its polar word is piecewise with four parameters per branch and no central angle.
2. The logarithmic derivative keeps only the scale bracket and the frame bracket, the central bracket vanishing identically because the field is real.
3. The equation separates into $(\Box_\Phi-4\pi^2\nu_m^2)\varrho+\varrho\sum_{\imath}\mathrm{Sc}(\Gamma_{\imath}^2)=0$ and a traceless transport equation, four real equations for four parameters.
4. With a fixed axis these reduce to a massive scale equation sourced by the rapidity gradient and to $\partial_{\imath}(\varrho^2\partial_{\imath}\theta_{\mathrm{rap}})=0$, a conservation law with density $\varrho^2$.
5. The Lorenz condition is one divergence — the continuity equation of the current on the timelike branch — with no phase equation to pair with it, and the branch is a spacetime region bounded by the light cone.

## One-Sentence Version

The material sector's polar word is a two-branch magnitude–direction decomposition with no phase, and in it the Proca equation becomes a scale equation with a frame-connection source plus a transport law whose fixed-axis form conserves $\varrho^2\partial_{\imath}\theta_{\mathrm{rap}}$.

## What This Simplification Omits

- The conventions section, the detailed derivation of the spacelike branch, the full Maurer–Cartan discussion, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the argument against the eight-parameter word; both branches with the exact count; the logarithmic derivative with its two brackets; the identity and the Maurer–Cartan statement; both boxed equations with the trace-subtraction explanation and the four-equation count; the source's meaning and the quantum-potential comparison with its caveat; the fixed-axis reduction with the conservation form; the spacelike remark; the Lorenz condition with $\mathrm{ch}$ and $\mathrm{sh}$; the continuity reading; the no-pair argument; the implication remark; the plane-wave word; and the branch-as-region statement with the codimension comparison.
