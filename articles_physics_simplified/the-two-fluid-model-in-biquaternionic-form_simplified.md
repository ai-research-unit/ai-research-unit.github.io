# __The Two-Fluid Model in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-two-fluid-model-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** A quantum fluid at finite temperature is two fluids in one — a condensate that carries no entropy and a normal component that carries all of it and dissipates — and the whole model is the statement that the two flows are two elements with a common normalisation, that only one of them carries the entropy current, and that they exchange momentum.

## The Load-Bearing Ideas

### 1. One field, one temperature, two flows

$$
\tilde V_{\Phi,\mathrm{sup}}=\frac{\tilde P_{\Phi,\mathrm{sup}}}{m},\qquad \tilde V_{\Phi,\mathrm{nrm}}=\frac{\tilde P_{\Phi,\mathrm{nrm}}}{m},\qquad \langle\tilde V_{\Phi,\mathrm{sup}}\rangle_{\natural}=\langle\tilde V_{\Phi,\mathrm{nrm}}\rangle_{\natural}=-1,
$$

two flows from two momentum elements over the mass $m$, both with the corpus's normalisation. The density splits

$$
\rho_{\mathrm{num}}=\rho_{\mathrm{num,sup}}+\rho_{\mathrm{num,nrm}},\qquad \rho_{\mathrm{num,sup}}\ge0,\qquad \rho_{\mathrm{num,nrm}}\ge0,
$$

with $\rho_{\mathrm{num}}=\lVert\tilde\Xi\rVert^{2}$ the proper density — and the split is a definition of the model, not a consequence of the algebra. It is not a split of the field: there is one field, and the two densities are two contributions to its amplitude squared. A reader who writes two fields has left the framework and entered a two-scalar model, which has different dynamics and, in particular, two mass shells rather than one; the description is called two-fluid by analogy with the helium literature, not by structure. The fractions are $x_{\mathrm{sup}}=\rho_{\mathrm{num,sup}}/\rho_{\mathrm{num}}$ and $x_{\mathrm{nrm}}=1-x_{\mathrm{sup}}$, and both limits — $x_{\mathrm{nrm}}=0$ the pure state, $x_{\mathrm{sup}}=0$ the ordinary fluid — must be reachable and are checked.

Why two flows and not two temperatures: the choice is forced. A thermal state has one period $\beta$ — the imaginary-time circle is a property of the state, not of a component — so there is one temperature; the components differ in flow, and a two-temperature model describes two systems in partial equilibrium, a different and more elaborate object. With one temperature the entropy current reads on the normal component alone, $\tilde J_{\Phi,\mathrm{ent}}=s_{\mathrm{ent}}\gamma_{\mathrm{nrm}}(e_t+\vec v_{\mathrm{nrm}})$, Hermitian by the same argument as before, and the condensate contributes nothing — that sentence is the model's thermodynamic core. Every $\gamma$ in the model carries a label, because the two components have different ones.

### 2. The relative flow, and the object all dissipation is proportional to

$$
\tilde W_\Phi=\tilde V_{\Phi,\mathrm{nrm}}-\tilde V_{\Phi,\mathrm{sup}},
$$

an element whose norm the two normalisations do not fix:

$$
\langle\tilde W_\Phi\rangle_{\natural}=2\bigl(\gamma_{\mathrm{nrm}}\gamma_{\mathrm{sup}}(1-\vec v_{\mathrm{nrm}}\cdot\vec v_{\mathrm{sup}})-1\bigr),
$$

the cross term being $\mathrm{Sc}(\tilde V_1\tilde V_2^{\natural})$, with $\cosh\delta\theta_{\mathrm{rap}}=\gamma_{\mathrm{nrm}}\gamma_{\mathrm{sup}}(1-\vec v_{\mathrm{nrm}}\cdot\vec v_{\mathrm{sup}})$ the relative rapidity of the two flows and not $\mathrm{Sc}(\tilde V_1\tilde V_2)$ — the quaternionic norm is a sum of squares, so it expands with a plus on the spatial contraction while the plain product's scalar part carries a minus. The relative element's size measures how far the two flows are from coinciding, vanishes exactly at coincidence, and is non-negative for two future-directed flows since $\gamma_1\gamma_2(1-\vec v_1\cdot\vec v_2)\ge1$ — checked on twenty thousand random pairs with no negative value found.

The coincidence is the equilibrium condition and the model's most important special case: the two fluids move together, no exchange occurs, and the mutual-friction production vanishes; every laboratory two-fluid state is a small departure from it. In components, $w_{\imath}=v_{\Phi,\mathrm{nrm},\imath}-v_{\Phi,\mathrm{sup},\imath}$ is the only new vector in the article, all indices low, metric $\delta_{\imath\jmath}$, and the dissipation is written on it.

### 3. The condensate carries no entropy; the normal component is the ordinary fluid

$$
s_{\mathrm{ent,sup}}=0,\qquad s_{\mathrm{ent,nrm}}=s_{\mathrm{ent}},
$$

and the reason is that the condensate is a pure state: a pure state has no entropy — the corpus's functional vanishes on the pure states, which sit on the zero-divisor cone — so the statement is by the definition of the functional and not by a modelling choice. What the condensate carries instead is the quantum stress: its energy-momentum element's scalar part is $w_{\mathrm{fl,sup}}$ and its pressure is the quantum part $p_{\mathrm{qnt}}$, the gradient correction. So the two differ in what they carry — the condensate the quantum stress and no entropy, the normal component the entropy and the thermal pressure. The production therefore vanishes with the normal fraction, so the dissipation is proportional to $x_{\mathrm{nrm}}$ as well as to the relative flow: a product of two small quantities.

The condensate's flow is a gradient:

$$
m\,v_{\Phi,\mathrm{sup},\imath}=\partial_{\imath}S_{\tilde\Xi}+\frac{1}{2\pi}\chi_{\imath},
$$

with $S_{\tilde\Xi}$ the field's phase and $\chi_{\imath}$ the rotor's contribution — zero for the scalar field, non-zero for the spinor, which is why the spin-half article is a different one. For the scalar condensate the flow is a pure gradient, so its vorticity vanishes identically — the definition of superfluidity in this formalism, and the reason the model has a superfluid at all: a gradient flow cannot be brought to rest by a boundary, because a gradient with non-zero circulation is quantised and cannot decay continuously. In one line: the normal component's flow is not a gradient, so its vorticity is free and it dissipates; the condensate's is, so its vorticity is constrained and it does not — that single structural difference is what the two-fluid model is for.

The normal component's equations are the single-fluid equations read on its own flow — the thermal energy-momentum element, the entropy current above, the production as the sum of squares — and no new equation is needed for it. But its stress is not conserved alone:

$$
(\tilde\nabla_\Phi)^{\natural}\tilde\Sigma_{\Psi,\mathrm{nrm}}=\tilde F_{\Phi,\mathrm{fr}},\qquad (\tilde\nabla_\Phi)^{\natural}\tilde\Sigma_{\Psi,\mathrm{sup}}=-\tilde F_{\Phi,\mathrm{fr}},\qquad (\tilde\nabla_\Phi)^{\natural}\bigl(\tilde\Sigma_{\Psi,\mathrm{nrm}}+\tilde\Sigma_{\Psi,\mathrm{sup}}\bigr)=0,
$$

the friction element $\tilde F_{\Phi,\mathrm{fr}}$ transferring momentum: the total stress is conserved and each component's is not. A reader who writes conservation for both components separately has written the wrong equations, and that error is the commonest one in the two-fluid literature.

### 4. Mutual friction: the element, the minus, and the ratio that limits the literature's form

$$
\tilde F_{\Phi,\mathrm{fr}}=\frac{\rho_{\mathrm{num,sup}}\,\rho_{\mathrm{num,nrm}}}{\rho_{\mathrm{num}}}\,B_{\mathrm{frc}}\,\tilde W_\Phi,
$$

proportional to the relative flow and to the density ratio, with $B_{\mathrm{frc}}$ the friction coefficient — dimensionless in these letters because the ratio carries the density dimensions. The element vanishes with either density, so a pure condensate feels no friction and an ordinary fluid has no condensate to feel it from; both limits are correct and needed.

The friction's work makes the entropy production, and the sign is fixed by the second law:

$$
\sigma_{\mathrm{ent}}=-\frac{1}{T}\mathrm{Sc}\bigl(\tilde F_{\Phi,\mathrm{fr}}\tilde W_\Phi\bigr)=\frac{1}{T}\frac{\rho_{\mathrm{num,sup}}\rho_{\mathrm{num,nrm}}}{\rho_{\mathrm{num}}}B_{\mathrm{frc}}\bigl(\lvert\vec w\rvert^{2}-w_t^{2}\bigr)\ \ge0,
$$

the minus being forced and not chosen: $\mathrm{Sc}(\tilde W_\Phi^{2})=w_t^{2}-\lvert\vec w\rvert^{2}$ is negative for this element, because the temporal coefficient is imaginary and the spatial part real, so a production written without the minus would be negative for a positive coefficient. The dissipated quantity is $\lvert\vec w\rvert^{2}-w_t^{2}=(\gamma_{\mathrm{nrm}}-\gamma_{\mathrm{sup}})^{2}+\lvert\vec w\rvert^{2}$ — a sum of two squares, positive, vanishing at coincidence, the first the relativistic correction and the second the square of the difference of the two current densities. Damping of the relative motion heats the normal component, and the heat is exactly the kinetic energy of the relative drift — the standard mutual-friction mechanism of the helium literature in the corpus's letters.

The sign convention, stated once: the norm of the relative element is quadratic in the relative motion but it is not the relative speed — for two collinear flows it is $2(\cosh\delta\theta-1)$, which is $(\delta\theta)^{2}$ to leading order. The helium literature states its friction law on $w^{2}=\lvert\vec v_{\mathrm{nrm}}-\vec v_{\mathrm{sup}}\rvert^{2}$, a different quantity: the element's spatial part is $\vec W_\Phi=\gamma_{\mathrm{nrm}}\vec v_{\mathrm{nrm}}-\gamma_{\mathrm{sup}}\vec v_{\mathrm{sup}}$, a difference of current densities and not of velocities. The two coincide only non-relativistically, and the ratio

$$
\frac{\lvert\vec w\rvert^{2}-w_t^{2}}{\lvert\vec v_{\mathrm{nrm}}-\vec v_{\mathrm{sup}}\rvert^{2}}=1.041\ \text{at }(0.1,\,0.101),\qquad =3.366\ \text{at }(0.5,\,0.55)
$$

shows how quickly they part: the first close to one, the second already three times one. So the literature's form $\sigma_{\mathrm{ent}}=\frac{1}{T}\frac{\rho_{\mathrm{num,sup}}\rho_{\mathrm{num,nrm}}}{\rho_{\mathrm{num}}}B_{\mathrm{frc}}w^{2}$ is used in the arithmetic and the exact one in the structural statements; a reader who takes the literature's for the exact statement has a production wrong by that ratio at relativistic relative speeds.

Evaluated once, at $\rho_{\mathrm{num,sup}}=0.7$, $\rho_{\mathrm{num,nrm}}=0.3$, $\rho_{\mathrm{num}}=1$, $B_{\mathrm{frc}}=0.1$, $w=0.2$ and $T=2$: the friction force is $0.7\times0.3\times0.1\times0.2=0.004\,200\,000\,000$ and the production is $0.004\,200\,000\,000\times0.2/2=0.000\,420\,000\,000$ — both positive, the production scaling as $w^{2}$, the mark of a force linear in the relative speed and a production quadratic in it. The four degenerations: $w=0$ both vanish; $x_{\mathrm{nrm}}=0$ both vanish; $T\to\infty$ the production vanishes while the force does not; and no thermal coupling.

Why mutual friction and not viscosity: viscosity acts within a component, mutual friction between them — two channels of the same second law, appearing as separate squares in the production. A two-fluid system has one more coefficient than a one-fluid system, $B_{\mathrm{frc}}$ beside $\zeta_{\mathrm{blk}}$, $\digamma_{\mathrm{vis}}$ and $\kappa_{\mathrm{th}}$, and no more; a model with more is describing something else.

### 5. The Josephson-type phase coupling

$$
e_{\mathrm{cpl}}=-E_{J}\cos\Bigl(2\pi\,\delta S\Bigr),
$$

with $S_{\tilde\Xi,\mathrm{sup}}$, $S_{\tilde\Xi,\mathrm{nrm}}$ the two contributions' phases, $\delta S$ their difference, $E_J$ the coupling energy density — the standard Josephson form, quoted; what the corpus adds is the argument: the phase is what the polar form assigns to the rotor, so a coupling between the components is a coupling between two phases. Differentiating gives the exchange current $J_{\Phi,\mathrm{ex},k}=J_{\mathrm{c}}\sin(2\pi\delta S)$, with $J_{\mathrm{c}}$ convention-dependent — it absorbs the normalisation of phase, charge and density — and the corpus quotes the structural form rather than fixing a constant the literature already fixes differently in different unit systems.

When the flows coincide $\delta S$ is constant and the exchange current is a constant flow with no relative acceleration — the DC case; when they differ, $\delta S$ advances at $d(\delta S)/dR_t=\mu_{\mathrm{chm,nrm}}-\mu_{\mathrm{chm,sup}}$ and the current oscillates at

$$
\omega_{\mathrm{Jsn}}=2\pi\bigl(\mu_{\mathrm{chm,nrm}}-\mu_{\mathrm{chm,sup}}\bigr),
$$

fixed by the chemical potential difference and nothing else — the cleanest experimental mark that the two components are two states of one field rather than two fluids. For scale: a difference of $3.267\times10^{-32}$ gives $\omega_{\mathrm{Jsn}}=2.0535\times10^{-31}$, the relation being $\omega=2\pi\,\Delta\mu$; $3.267\times10^{-35}$ gives $2.0535\times10^{-34}$; $3.267\times10^{-38}$ gives $2.0535\times10^{-37}$ — microwave to radio, which is why the effect is measured electrically.

The coupling is conservative and produces no entropy by itself — a cosine potential's work along a closed cycle vanishes — so the exchange current does no net work and the production comes from the friction; the article states the separation because a reader who merges the two mechanisms will double count the dissipation. The two do meet in the equations: the chemical potential difference is itself changed by the friction, which heats the normal component, so the frequency is damped — the damped Josephson oscillation, named and not solved.

### 6. The zero-temperature limit, and the other end

At $T\to0$ the normal density vanishes, the entropy density vanishes with it, the friction vanishes with its density factor, and the two stress equations collapse to the condensate's alone — the polar-form equations, exact and not asymptotic because every term that disappears carries a positive power of $\rho_{\mathrm{num,nrm}}$ or of the fraction. The normal flow becomes *undefined* — its defining density is zero, so the element is the zero element divided by zero — and that is the correct limit and not a defect: a component with no density has no velocity, and the article says so rather than letting the reader divide. The limit is exact in the densities and singular in the flow, and the singularity is physical: a reader who insists on a value is asking for the velocity of an absence. The instance the split was taken from is liquid-helium counterflow, two flows with the entropy in one of them; the same two components are a neutron star's superfluid neutrons and its normal matter, and this limit says what happens to a glitch's relaxation when the normal fraction that carried the dissipation is gone. The other end, $x_{\mathrm{sup}}\to0$, is the ordinary fluid: the condensate's density vanishes, the friction and the phase coupling vanish with it, and the equations are the single-fluid dissipative equations. Both ends are limits of the same equations, which is the check that the model interpolates and does not merely add.

An illustrative law $s_{\mathrm{ent}}=s_{0}x_{\mathrm{nrm}}^{2/3}$ (the behaviour of a non-relativistic excitation gas, not derived here) gives:

| $x_{\mathrm{nrm}}$ | $s_{\mathrm{ent}}/s_{0}$ |
|---|---|
| $0.5$ | $0.629\,961$ |
| $0.3$ | $0.448\,140$ |
| $0.1$ | $0.215\,443$ |
| $0.01$ | $0.046\,416$ |

The table is the arithmetic of the limit and not a derivation of the law, which belongs to a statistical-mechanical article; it shows only that the entropy density goes to zero with the normal fraction at a rate steeper than linear.

## What the Algebra Supplies and Does Not

- Supplies: the two flows as elements with a common normalisation and a relative element that has a norm — after which "the two components move together" is $\tilde W_\Phi=0$, "the friction is proportional to the relative flow" is a statement about an element, and the $T\to0$ limit is a limit of a coefficient in front of an element. In components the same three statements are three separate conventions about index placement, and keeping them consistent is the part of the calculation that goes wrong.
- Does not supply the split — that $\rho_{\mathrm{num}}$ decomposes into a condensate part and a normal part is a statement about the state's excitation spectrum, imported from the helium literature, and no amount of algebra produces the decomposition or the fractions.
- Does not supply the friction coefficient — $B_{\mathrm{frc}}$ is a transport coefficient, the second law constrains its sign and nothing else, and a derivation from the rotor's equation of motion is not in the category.
- Not claimed: that the split is derived from the field equation; that $B_{\mathrm{frc}}$ is computed; that the two-fluid equations are shown causal — the relaxation structure of the two-fluid model is not written here; that the model applies to a specific laboratory system.
- Scope: the model is the scalar column — one complex amplitude, one flow, no internal index. At a rung whose field carries an index the split acquires a second axis (spin at the Dirac rung, polarization at the Proca rung, four partial densities at the matrix rung), and this article does not write that axis.

## Five-Sentence Summary

1. A finite-temperature quantum fluid is described as one field whose density splits into a condensate part and a normal part, with one temperature and two flows, and the split is a model definition rather than a consequence of the algebra.
2. The relative flow's quaternionic norm measures the departure from coincidence, vanishing there and otherwise non-negative for future-directed flows, and all dissipation is proportional to it.
3. The condensate carries no entropy and its flow is a phase gradient, hence irrotational; the normal component carries the entropy and dissipates, and only the total stress is conserved because friction transfers momentum between the two.
4. Mutual friction is proportional to the relative flow and to the density ratio, its production is the dissipated quantity $\lvert\vec w\rvert^{2}-w_t^{2}$ over the temperature with the sign forced by the second law, and the phase coupling adds a conservative Josephson exchange current with AC frequency $2\pi$ times the chemical potential difference over $h$.
5. At $T\to0$ the normal density, entropy, friction and entropy current all vanish and the equations reduce exactly to the one-fluid polar form, the normal velocity becoming undefined because nothing moves — a singular but physical limit.

## One-Sentence Version

A finite-temperature quantum fluid is one field whose density splits into a superfluid condensate that carries the quantum stress and no entropy and an irrotational gradient flow, plus a normal component that carries the entropy and dissipates — the two coupled by a momentum-exchanging mutual friction proportional to their relative flow and by a conservative Josephson phase coupling, with the whole reducing exactly to the one-fluid model as the normal fraction goes to zero.

## What This Simplification Omits

- The introduction's placement against the polar-form and neighbouring articles and its scope statement on the scalar column in full, the derivation of the relative-element identity term by term, the four-display collapse at $T\to0$, the detailed component bookkeeping, and the summary, notation table and further reading.

Kept: the two flows with their normalisation and the density split with the one-field warning and both limits; the one-temperature argument and the entropy current on the normal component; the relative element with its norm, the cross-term remark, the twenty-thousand-pair check and the coincidence condition; the zero-condensate-entropy reasoning, the gradient flow and superfluidity, and the three stress equations with the conservation warning; the friction element, the forced minus with the sum of two squares, both ratio numbers, the evaluation with all four values and degenerations, and the coefficient count; the Josephson energy, current, both cases, all three frequencies and the conservative/damped remarks; the $T\to0$ limit with its physical singularity, the other end, and the table; and every "supplies/does not supply" and "not claimed" item.
