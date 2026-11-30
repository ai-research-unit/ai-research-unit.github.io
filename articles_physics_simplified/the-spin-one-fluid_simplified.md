# __The Spin-One Fluid (simplified)__

----> <a href="../articles_physics/the-spin-one-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On the timelike branch the Proca potential *is* the fluid current, $A_\imath=\varrho u_\imath$ with $\varrho=\sqrt{-A^2}>0$, so the Lorenz condition is the continuity equation exactly and not by analogy, the acceleration is $a_\imath=-\nabla_\imath\ln\varrho-E_\imath/\varrho$ with the field strength the only non-gradient force in any of the three field fluids, and the mass term is a stiff fluid with $\epsilon=p=\frac12m^2\varrho^2$.

**Symbols:** $\tilde A_\Phi=\varepsilon i\varrho\tilde U_{\Psi,\mathrm b}$ timelike and $\varrho\tilde U_{\Psi,\mathrm b}\vec u$ spacelike, with $\varrho>0$ the modulus of the quaternionic norm, $\varepsilon=\pm1$ the sign of the scalar potential, $\tilde U_{\Psi,\mathrm b}$ the boost; $u_\imath$ the unit four-velocity with $\sum_\imath\varepsilon_\imath u_\imath u_\imath=-1$; $A_\imath$ the four components; $F_{\imath\jmath}=\partial_\imath A_\jmath-\partial_\jmath A_\imath$; $E_\imath=\sum_\jmath\varepsilon_\jmath F_{\imath\jmath}u_\jmath$ the field strength along the flow; $\omega_{\imath\jmath}=\partial_\imath u_\jmath-\partial_\jmath u_\imath$ the vorticity; $a_\imath=\sum_\jmath\varepsilon_\jmath u_\jmath\partial_\jmath u_\imath$ the acceleration; $m^2$ the mass-squared; $\epsilon$ density, $p_{\mathrm{th}}$ pressure; $\gamma$ the Lorentz factor.

## The Load-Bearing Ideas

### 1. The word read as fluid data: the potential is the current

On the timelike branch the components of $\varepsilon i\varrho\tilde U_{\Psi,\mathrm b}$ satisfy $A_\imath=\varrho u_\imath$, $\varrho=\sqrt{-\sum_\imath\varepsilon_\imath A_\imath A_\imath}>0$, $\sum_\imath\varepsilon_\imath u_\imath u_\imath=-1$, so the density is read off the field's own norm and the velocity off its direction.

Only the timelike branch is a fluid, because a fluid needs a flow: a spacelike four-potential has no timelike direction to normalise into a velocity, so the second branch is a chart of the potential and not a fluid reading. The lightlike set $\langle\tilde A_\Phi\rangle_{\natural}=0$ is outside both branches.

Three fluid data at each event and the fourth parameter is the charge's sign: the scale $\varrho$ (proper density of the current), the direction $u_\imath=A_\imath/\varrho$ (four-velocity, three parameters), and the branch $\varepsilon$ (sign of the scalar potential, a label here). Say it against the other rungs: in the scalar case the density is $\varrho^2$ of a complex coefficient and the current a separate bilinear; in the Dirac case the current is $\rho_{\mathrm{num}}\tilde V_\Phi$, a product of two factors; here the field is the current.

### 2. The Lorenz condition is the continuity equation

With $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ one has $S=\sum_\imath\varepsilon_\imath\partial_\imath A_\imath=\sum_\imath\varepsilon_\imath\partial_\imath(\varrho u_\imath)$, so the Lorenz condition is the continuity equation of the fluid, exactly and not by analogy.

It is one equation on four parameters, it removes one, and the three that remain are the three helicities of a massive spin-1 field. The polar article's denial concerns the Madelung *pair* and not the single equation: there the phase equation is continuity and the modulus equation is the pressure balance, while here there is no phase. The current $J_\imath=A_\imath$ is conserved on the Lorenz surface and its time component is $\gamma\varepsilon\varrho$, which changes sign with the branch, while the proper density $\varrho$ stays positive by construction.

### 3. The Euler equation, with two forces of which one is new

Proposition: with $A_\imath=\varrho u_\imath$ normalised as above, $a_\imath=\sum_\jmath\varepsilon_\jmath u_\jmath\partial_\jmath u_\imath=-\nabla_\imath\ln\varrho-\frac{1}{\varrho}E_\imath$. The proof is one differentiation: contract $\partial_\imath(\varrho u_\jmath)$ with $u_\jmath$ carrying the weights, use $\partial_\imath(\sum_\jmath\varepsilon_\jmath u_\jmath u_\jmath)=0$ to remove the middle term, and divide by $\varrho$; the residual was checked symbolically and is zero in all four components, on a configuration with $\varrho=2+\sin r_x$, rapidity $r_x+r_t^{\prime}r_y$ and direction in the $r_xr_y$ plane, chosen so that density gradient, flow and vorticity are all non-zero.

The gradient term $-\nabla_\imath\ln\varrho$ is the enthalpy gradient of a fluid with $\frac{dp_{\mathrm{th}}}{\epsilon+p_{\mathrm{th}}}=d\ln\varrho$; since the mass term gives $\epsilon+p_{\mathrm{th}}=m^2\varrho^2$, it integrates to $p_{\mathrm{th}}=\frac12m^2\varrho^2$ up to a choice of zero.

The second force is the field strength, the only term that is not a gradient: its magnitude is the electric field along the flow divided by the density, it is transverse by antisymmetry, and it vanishes exactly when the field strength annihilates the flow. Two consequences: the flow is geodesic exactly when $E_\imath=-\nabla_\imath\varrho$, and an irrotational flow $u_\imath=\partial_\imath\xi_{\mathrm{pot}}$ is geodesic.

### 4. The field strength is the vorticity plus a baroclinic term

Exactly, $F_{\imath\jmath}=\partial_\imath\varrho\,u_\jmath-\partial_\jmath\varrho\,u_\imath+\varrho\,\omega_{\imath\jmath}$ with $\omega_{\imath\jmath}=\partial_\imath u_\jmath-\partial_\jmath u_\imath$: the first two terms are the wedge of the density gradient with the flow, the last is the vorticity weighted by the density, and the identity was checked symbolically with the difference vanishing in all sixteen components.

So the vorticity is the part of the field strength that is not the density gradient, divided by the density; in the scalar case it is identically zero because the velocity is a gradient, in the Dirac case it is the antisymmetrised gradient of the frame and separate from the spin, and here the two are the two halves of one tensor.

A classical fluid generates vorticity from rest by the baroclinic torque $\vec\nabla_\Phi\rho_{\mathrm{mass}}\times\nabla p_{\mathrm{th}}/\rho_{\mathrm{mass}}^2$, non-zero exactly when the density and pressure gradients are not parallel. Here the torque vanishes, since $p$ is a function of $\varrho$ alone, and yet vorticity appears wherever $\vec\nabla_\Phi\wedge(E/\varrho)\ne0$: the fluid generates vorticity although it is barotropic. And its vorticity is always rank two — $\omega\wedge\omega=0$ for any unit timelike flow, the vorticity annihilating the flow and being a simple two-form on the rest space — while its field strength is not: $F\wedge F=2\varrho(\partial\varrho\wedge u)\wedge\omega$, and a generic configuration with $\varrho=2+\sin(r_xr_z)$, rapidity $r_xr_z$ and a direction depending on $r_t^{\prime}r_x$ gave $\det F=0.3176$.

### 5. The scale and the rapidity, and why this is not a Madelung fluid

With $\Gamma_\imath=\tilde U_{\Psi,\mathrm b}^{-1}\partial_\imath\tilde U_{\Psi,\mathrm b}$ the frame's connection, the polar article's two equations are $(\Box_\Phi-4\pi^2\nu_m^2)\varrho+\varrho\sum_\imath\mathrm{Sc}(\Gamma_\imath^2)=0$ and $\sum_\imath(\partial_\imath\Gamma_\imath+\Gamma_\imath^2-\mathrm{Sc}(\Gamma_\imath^2))+2\sum_\imath\partial_\imath\ln\varrho\,\Gamma_\imath=0$.

On a fixed boost axis $\Gamma_\imath=\frac12\partial_\imath\theta_{\mathrm{rpd}}\,i\vec u_{\mathrm b}$ and $\mathrm{Sc}(\Gamma_\imath^2)=\frac14(\partial_\imath\theta_{\mathrm{rpd}})^2$, so the scale equation is $(\Box_\Phi-4\pi^2\nu_m^2)\varrho+\frac14\varrho\sum_\imath(\partial_\imath\theta_{\mathrm{rpd}})^2=0$, and the traceless equation is $\sum_\imath\partial_\imath(\varrho^2\partial_\imath\theta_{\mathrm{rpd}})=0$, verified in the polar article to $10^{-9}$ on a smooth configuration.

The term that stands where a quantum potential stands is $\frac14\varrho(\partial\theta_{\mathrm{rpd}})^2$, quadratic in a rapidity's gradient, whereas the scalar case's is $-\frac{h^2}{4\pi^2}\Box_\Phi\varrho/(2m\varrho)$, which carries two derivatives of the density's curvature. And that rapidity current is not the number current: the number current has components $\varrho u_\imath$ whose divergence is the Lorenz condition, the rapidity current has components $\varrho^2\partial_\imath\theta_{\mathrm{rpd}}$ — different densities — which is the whole reason the case is not a Madelung fluid.

### 6. The stress: the mass term is perfect, the field term is not, and no spin is in the word

With the Proca stress $T_{\imath\jmath}=-\sum_\alpha\varepsilon_\alpha F_{\imath\alpha}F_{\jmath\alpha}+\frac14g_{\imath\jmath}\sum_{\alpha,\beta}F_{\alpha\beta}F_{\alpha\beta}+m^2(A_\imath A_\jmath-\frac12g_{\imath\jmath}A^2)$, projecting on the flow and on the transverse projector gives $\epsilon_{\mathrm{mass}}=\frac12m^2\varrho^2$ and $p_{\mathrm{mass}}=\frac12m^2\varrho^2$: the mass term is a stiff fluid and the sound speed is $c$, agreeing with the density-gradient reading.

The field-strength part is traceless, transverse-anisotropic and invisible to the word: quadratic in $F$, its trace vanishes identically, and its transverse traceless projection is non-zero wherever the field strength's own transverse part is — so the stress is perfect only where the mass dominates. At one event with a transverse potential, $T_{00}=0.0777$, $T_{11}=0.1014$ and $T_{33}=-0.1153$, so $T_{11}/T_{00}=1.30$ against the mass term's $1$.

The Proca word carries four parameters and none is an orientation, so there is no spin variable: the spin is in the complex structure of $\mathbb{B}_\Phi$ and shows up in $F$, not in the word — the sharpest contrast with the Dirac word, which carries eight parameters with the rotor among them. The Dirac word over-describes its fluid, the Proca word under-describes its field, and the spin-½ spin is in both while the spin-1 spin is in neither.

A plane wave shows the shape of the reading: $\varrho=|\cos\theta_{\mathrm{pwp}}|\sqrt{-\langle\tilde A_0\rangle_{\natural}}$ with $\varepsilon=\mathrm{sign}\cos\theta_{\mathrm{pwp}}$, a constant frame, so its velocity is constant, its vorticity zero, and its whole structure a standing density pattern whose sign flips at the nodes — a reading of the density and not of a motion.

Compared with the other two fluids, the skeleton is the same and the joint differs: in Klein–Gordon the density is a bilinear, the velocity a gradient and the vorticity identically zero; in Dirac the density is a factor, the velocity the frame and the spin in the rotor; here the field is the current, the force has a transverse part and the medium is a London plasma.

What is not claimed: that this is a Bohmian fluid (its quantum content is a shear energy, not a guidance term), that the correspondence makes the fluid self-contained (the force is its own field), or that $p=\epsilon$ holds in general (it is the mass term's equation of state). The degenerate set differs too: $\varrho=0$ is codimension two in the scalar case, while here the chart fails on the lightlike set, codimension one.

## Five-Sentence Summary

1. On the timelike branch the potential is the current, $A_\imath=\varrho u_\imath$ with $\varrho=\sqrt{-A^2}$, so the field supplies its own density and direction.
2. The Lorenz condition is therefore the continuity equation outright, removing one of four parameters and leaving the three helicities.
3. The acceleration is $a_\imath=-\nabla_\imath\ln\varrho-E_\imath/\varrho$: a stiff fluid's pressure force plus a transverse field-strength force that no other field fluid has.
4. The field strength is the density-gradient wedge plus the density-weighted vorticity, so the vorticity is a readout of $F$ and the spin is the rest of it — the vorticity rank two, the field strength not.
5. The mass term gives $\epsilon=p=\frac12m^2\varrho^2$ with sound speed $c$, the field-strength part is anisotropic and unrepresentable in four parameters, and there is no spin variable at all.

## One-Sentence Version

The spin-one fluid is the Proca field read as current, density and flow, in which the Lorenz condition is the continuity equation, the only non-gradient force is the field strength along the flow, the vorticity is generated although the fluid is barotropic, and the mass term is a stiff perfect fluid with $\epsilon=p=\frac12m^2\varrho^2$.

## What This Simplification Omits

- The full three-fluid comparison table, the correspondence section compared with the other two rungs, the properties list in its twelve numbered items, the degenerate-set analysis in full, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the current identification with its norm; the branch restriction; the three fluid data; the cross-rung contrast; the continuity identification with the Madelung qualification and the charge density $\gamma\varepsilon\varrho$; the Euler proposition with its proof sketch, symbolic check and configuration; the enthalpy integration; the geodesic conditions; the field-strength decomposition with its sixteen-component check; the baroclinic torque and its vanishing; the rank-two vorticity and $F\wedge F$ with $\det F=0.3176$; the two polar equations with the $10^{-9}$ check; the quantum-potential comparison; the number-versus-rapidity current; the stress projection with $\frac12m^2\varrho^2$; the $T_{00}$, $T_{11}$, $T_{33}$ values and the ratio $1.30$; the no-spin statement; the plane-wave reading; the three-fluid skeleton; the three non-claims; and the codimension comparison.
