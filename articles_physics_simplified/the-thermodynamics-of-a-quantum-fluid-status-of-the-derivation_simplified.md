# __The Thermodynamics of a Quantum Fluid: Status of the Derivation (simplified)__

----> <a href="../articles_physics/the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The category's question — whether a quantum field has a thermodynamics — is answered by a ledger: four of its twenty-two articles transcribe standard relativistic thermodynamics into the corpus's letters, and the remaining eighteen add something the letters make available and the standard formulation does not, while none of them claims the framework is right.

## The Load-Bearing Ideas

### 1. Status, and what the numbers mean

The category this article audits is dissolved (status, 2026-11-27): seventeen of its articles are now a section of *Biquaternion Universe Material Physics*, five that define thermality open that section, four are in *Horizons and Their Thermodynamics*, and one is with the state space. The audit keeps the former category's numbering, which counts twenty-two rows because it was written before the last five articles were added — the counts are the record's, not the section's, and no argument here depends on either the dissolution or the five. The section's own count is twenty, and the difference is not a discrepancy to be repaired but a date.

$$
\text{category}=\underbrace{\text{framework content}}_{17\ \text{articles}}\ \cup\ \underbrace{\text{transcription}}_{6,\ 13,\ 14,\ 21},
$$

and the number is not a score: a transcription article is not a weaker article — a transcription is what makes the framework's claims comparable with the literature, and a category of eighteen non-transcriptions would be unreadable to anyone who wanted to check it. The arithmetic is $4+17+1=22$, the one being this ledger, which declares and does not derive. What the ledger cannot state is that the framework is right, because no article in the category makes that claim either.

### 2. Three layers, each adding one object

The order is a dependency chain rather than a sequence of topics: the state layer (articles 1 to 7) puts a state on the field — a Wigner function, a partition function, a thermal formalism; the locality layer (8 to 14) puts the temperature at a point, or refuses to; the fluid layer (15 to 21) turns the triple into a fluid with an equation of state, an entropy current, two components, spin and dissipation; and the ledger (22) audits them. The field's own stress and flow, which used to open the category, now sit where their objects are, in neighbouring sections; the chain here begins where a state is put on the field, because a triple of functions is not a state: for that a temperature is needed, and the temperature is the category's first object.

| Layer | Articles | What it establishes |
|---|---|---|
| State | 1–7 | $\beta$ is a length; $Z$ is a scalar while the thermal element is a vector |
| Locality | 8–14 | a local temperature is available; what is local is the period, not the metric |
| Fluid | 15–21 | thermodynamics is fluid thermodynamics with one new variable and one non-thermal pressure |
| Ledger | 22 | the audit |

What each layer establishes, in the ledger's own sentences: the state layer — the corpus's temperature is a length, $\beta=m/(2\pi\nu_mT)$ ($\nu_m$ the mass frequency), computed once at $T=7.67\times10^{-33}$, $8.45\times10^{-31}$ and $2.82\times10^{-30}$: $6.92\times10^{22}$, $6.28\times10^{20}$ and $1.89\times10^{20}$ — and $Z$ is a scalar while the thermal element $\tilde\beta_\Phi$ is a vector, so a moving frame tilts the thermal circle and does not change the trace. The locality layer — a local temperature is available, and what is local is the period and not the metric; everything in the next layer depends on that sentence, and the next layer does not reopen it. The fluid layer — the field's thermodynamics is a fluid thermodynamics with one new thermodynamic variable (the spin potential) and one non-thermal pressure (the quantum potential); the second law is one divergence and its positivity one declaration; the pure state has zero entropy production, so entropy in this framework is friction between components and never a property of the condensate. What a local equation of state must meet is three things — determinacy, the pointwise Euler and Gibbs–Duhem pair, and one potential per volume — and the layer fails on the first twice: the expansion adds $-\zeta_{\mathrm{blk}}\theta$, and the quantum pressure is nonlocal in the density at second order in the gradient expansion.

### 3. The five identifications, one declaration, one sign, one length

The framework's contribution is not one theorem but a set of identifications, each the sentence a standard treatment would have to postulate.

1. The velocity is a boost, not an independent field: $\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}=\gamma(i\,e_t+\vec v)$ with $\langle\tilde V_\Phi\rangle_{\natural}=-1$ — the unit norm is not imposed, it is what a boost supplies, so the constraint and the kinematics are one display.
2. The spin is a rotor, not an independent field: $\tilde S_{\Psi}=\rho\tfrac{1}{4\pi}i\vec s$ with $\vec s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$, and the Frenkel condition is then automatic because a rotation cannot produce a temporal component: $\mathrm{Sc}(\tilde S_{\Psi})=0\Leftrightarrow\mathcal{F}$.
3. The spin's conservation is the rotor's equation: $\partial_{\imath}\tilde u_{\mathrm r}=\tfrac12\vec\Omega_{\imath}\tilde u_{\mathrm r}$ with $\vec\Omega_{\imath}$ real, the spin current's divergence being the antisymmetric part of $\vec\Omega_{\imath}$ contracted with the spin — no separate spin equation is added.
4. The quantum potential is the mass shell's correction and not a pressure: $\digamma_{\mathrm{qnt}}=-(\frac{1}{4\pi^{2}}/2m)\Box_\Phi\lVert\tilde\Xi\rVert/\lVert\tilde\Xi\rVert$, entering as $E^{2}-\lvert\vec p\rvert^{2}=m^{2}+2m\digamma_{\mathrm{qnt}}$ — the article that writes it with the other sign is wrong, and the sign is fixed by the non-relativistic reduction.
5. The entropy inequality is one divergence and one declaration: $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi,\mathrm{ent}})\ge0$ with $\tilde J_{\Phi,\mathrm{ent}}$ Hermitian — a statement about a real number because the current's four coefficients are real, declared once.

What the action cannot supply is the distribution: amplitudes are not occupations, so the action fixes the cold equation of state and the thermal one is a distribution laid over it — the gas limit's $p=\varepsilon/3$ comes from the vanishing trace at mean field and not from the action's pressure.

Plus: the pure state has no entropy (the condensate's current vanishes, the second law is saturated, the $T\to0$ limit is the single fluid; in every case the dissipative term is a square); the temperature is a length and not a frequency ($\beta=m/(2\pi\nu_mT)$; the identity with a reciprocal frequency is the special case $\nu_m=m$ — the statement that the field is on its shell, not a definition of $\beta$); and the flow is an element with a low index ($\tilde V_\Phi=\tilde P_\Phi/m$, metric $\delta_{\imath\jmath}$, the index labelling a direction and not a tensor slot, which is why no display in the category raises one). One declaration, twenty-two articles: [The Local Entropy Current](the-local-entropy-current_simplified.html) declares the entropy current Hermitian once and every later inequality inherits it and writes no fresh $\mathrm{Re}$ — the category's single most load-bearing convention, because a reader who misses it will read every inequality as unproven.

### 4. The four transcriptions, and what each adds

A transcription article is one whose equations are the standard theory's and whose sentences say so; each is a point at which the framework touches a standard result and can be checked against it — a category with no such points would be unfalsifiable, and the ledger's first recommendation to a reader is to read the four first.

- Article 6, the partition function in a moving frame — transcribed: $Z$ is a trace and the thermal state is specified by a four-vector, with $\tilde\beta_\Phi=\beta\tilde V_\Phi=\beta\gamma(ie_t+\vec v)=\beta(i\cosh\theta_{\mathrm{rap}}e_t+\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}})$, norm $-\beta^{2}$, and the exponent the contraction $-\beta_{\Phi,\jmath}2\pi p_{\Phi,\jmath}$, which is $\beta\nu_m$ and independent of $\gamma$ and $\vec v$. Added: the frame dependence is in the element and not in the trace — $Z(\beta,\vec v)=Z(\beta,\vec 0)$, so a moving frame has no partition function of its own; the observed period is $\beta_{\mathrm{obs}}=\sinh\theta_{\mathrm{rap}}$, the observed temperature $T_{\mathrm{obs}}=T/\gamma$, and $\beta_{\mathrm{obs}}T_{\mathrm{obs}}$ is constant to twelve decimal places at three velocities; and the Matsubara condition tilts — periodicity along $\tilde\beta_\Phi$, with $2\pi\nu_{\Phi,\jmath}\beta_{\Phi,\jmath}=2\pi n$ as the invariant statement and not the spacing.
- Article 13, curved-spacetime KMS and modular flow — transcribed: the KMS condition on a Killing horizon has a flow width and an observer width, $\beta_H=2\pi/\kappa$ ($\kappa$ the surface gravity) and $\beta(x)=\beta_H\ell(x)$ ($\ell$ the lapse), so $T(x)=T_H/\ell(x)$; and the modular flow's parameter is $s=r'_t/\beta_H$, so one turn of the modular flow is one turn of the thermal circle. Added: the bookkeeping — $\beta=\beta(x)$ on the horizon, the lapse in place of the metric, the period in place of the frequency; Bisognano–Wichmann, Unruh and Hawking are cited as the flat and near-horizon cases and nothing is re-derived. Not added: a curved-spacetime extension of the algebra — the algebra does not carry curvature, and what is covariant here is the bookkeeping of a number that varies.
- Article 14, covariant local equilibrium and Tolman temperature — transcribed: the rigidity condition $\partial_{\imath}v_{\Phi,\jmath}+\partial_{\jmath}v_{\Phi,\imath}=0$ with its three consequences. Added: the check that the corpus's pointwise temperature satisfies it, and Tolman's law quoted rather than re-derived; added: the answer that a local temperature is available here as a pointwise period on the field of states, adopted and not reopened. This article is the category's gate: 15 to 21 stand on it, and it was written before them for that reason. Not added: a framework interpretation.
- Article 21, causal dissipative fluid physics — transcribed: Israel–Stewart theory, three relaxation equations, six coefficients, the dispersion relation, the front speed, the causality condition $D_{\mathrm{th}}\le\tau_q$, the quadratic form. Added: nothing but the notation and the inheritance — the positivity section inherits the Hermiticity declaration rather than writing a fresh $\mathrm{Re}$, which is the one respect in which it is more than a transcription. Its front speeds: $0.4472$ at $(0.1,0.5)$ and $(0.2,1.0)$, $1.0000$ at $(0.5,0.5)$, $1.4142$ at $(1.0,0.5)$ — the last acausal, and the article says so;
the root $0.741\,620-0.500\,000\,i$
at $k=8.10\times10^{-20}$ with $D_{\mathrm{th}}=4.94\times10^{18}$ and $\tau_q=2.47\times10^{19}$, the over-damped roots at $1.23\times10^{18}$, and the threshold $1.54\times10^{18}$.

### 5. The modular sector, and its honest limit

That the thermal circle is the modular flow's period when the state is the vacuum of a wedge; that the modular Hamiltonian is $-\log\tilde{\varsigma}_{\Psi}$, an element of $\mathbb{B}_\Psi$; and that the reduction formula $2\,\mathrm{Sc}(\tilde Q\tilde H_{\Psi,\mathrm{ham}})$ makes the trace a scalar part — which is what makes the partition function a scalar and the thermal element a vector, the two thermal articles consistent because the doubled scalar part is scalar and the state is not. But the framework's modular operator is finite-dimensional, of type I$_2$, and a type I algebra cannot host the outer modular flow of a type III wedge: the wedge identification $\tilde H_{\Psi,\mathrm{modular},W}=2\pi G_1$ is an identification of the generator on a finite model with the boost, not a derivation of the Hawking temperature — geometry, surface gravity, state and identification of flows are all imported. The modular sector is a route to the temperature's meaning, not a computation of its value.

### 6. What is established, what is interpretation, and what is not claimed

Established and checkable from the category's own displays: the Wigner element's first two moments are the density and the current; $Z$ is a scalar, $\beta$ a length and the thermal element a vector; a local temperature exists as a pointwise period; the rigidity condition is the vanishing of the symmetric part of the velocity's gradient and the corpus's pointwise temperature satisfies it; the entropy current is Hermitian and the second law one divergence; the pure state produces no entropy; the two-fluid model's $T\to0$ limit is the single fluid; the Frenkel condition is automatic; Israel–Stewart restores causality and stability. The category's kept numbers, as the ledger lists them: $\beta=6.92\times10^{22}$ at $7.67\times10^{-33}$, $6.28\times10^{20}$ at $8.45\times10^{-31}$ and $1.89\times10^{20}$ at $2.82\times10^{-30}$ (where $\beta$ is the same circumference in the material sector's units and not an independent number: the two coincide, so agreement tests the constants and not the physics); circulation $n/m$, checked at three radii for three windings; the Josephson frequency $1.12\times10^{-30}$ per $3.27\times10^{-32}$ of chemical-potential difference; the second variation $0.033$, split $0.0125+0.0125+0.008$ across bulk, shear and heat; the front speed $\sqrt{D_{\mathrm{th}}/\tau_q}$; the Thomas factor $0.503\,782$ at $\tanh\theta_{\mathrm{rap}}=0.1$.

Interpretation, marked as such in the articles that offer it: that the corpus has no Belinfante ambiguity; that the thermal structure's belonging to the state and not to the manifold is a *reading* of the thermal scale's role rather than a theorem; that the algebra, and not the phase, carries the charge because the nodal set is the zero-divisor cone. Each is a reading the framework supports and none is proved. Not claimed, anywhere in the category: that the framework is a physical theory of a real fluid; that the transport coefficients follow from it; that it derives the Hawking temperature; that its entropy functional is the only one consistent with the second law; that any of its numbers has been compared with an experiment.

### 7. Ten open questions, which the ledger names so the next article need not re-argue

1. The full stress — whether a sixteen-component stress can be one or two elements of $\mathbb{B}$; an element has eight real components and the stress sixteen, so one cannot hold it, and the pair is marked as the natural next attempt and not constructed.
2. The spin connection's equation — the rotor's equation holds once $\vec\Omega_{\imath}$ is given, and the equation for $\vec\Omega_{\imath}$ is a specific field's dynamics; the general one is not written.
3. The averaged Frenkel condition — whether a fluid's averaged polarization satisfies $\mathcal{F}$ in every frame, not only the frame of averaging; the single-element statement is automatic, the many-element one is not.
4. The relaxation times and $\beta$ — whether $\tau_q$, $\tau_\pi$ and $\tau_\mathcal{B}$ are functions of the imaginary-time circumference, and in what combination, is not established, and the causal article declines to speculate.
5. The transport coefficients from the field — $\zeta_{\mathrm{blk}}$, $\digamma_{\mathrm{vis}}$ and $\kappa_{\mathrm{th}}$ are not computed; the mechanisms are named, not the values.
6. The nodal solutions' dynamics — existence, stability and interaction are open; the kinematic statements are proved, the dynamical ones left.
7. The type of the field algebra — the finite model is type I$_2$, the field's type is not settled, and without it the modular flow's outer character and with it the Hawking route are not available.
8. The condensate's thermodynamics — whether the $T\to0$ limit is the only pure-state limit, and whether a pure state can carry a pressure without a temperature, is stated as a limit and not a theorem.
9. The quantum potential's thermodynamic reading — five negatives (no temperature, no free energy, either sign, null-free, second derivatives), and whether any can be lifted is open.
10. The shelf — the second modular-Hamiltonian article's placement, recorded and not changed; the first law of entanglement is the thermal statement closest to the fluid layer's Gibbs–Duhem relation, and a reader following the chain will not find it — a shelf arrangement and not a mathematical gap, recorded as the category's one structural debt.

## Five-Sentence Summary

1. The category is twenty-two articles in three layers and a ledger — state, locality, fluid — of which four are transcriptions of standard relativistic thermodynamics and eighteen are not, the eighteenth being this ledger itself.
2. The state layer shows that the temperature is a length and that the partition function is a scalar while the thermal element is a vector; the locality layer shows that a local temperature exists as a pointwise period and not as a metric; the fluid layer shows that the field's thermodynamics is fluid thermodynamics with a spin potential and a non-thermal quantum pressure.
3. What the framework adds is five identifications — velocity as boost, spin as rotor, spin conservation as the rotor's equation, Frenkel automatic, quantum potential as the mass shell's correction — plus one Hermiticity declaration inherited by every inequality, one fixed sign, and one length.
4. The four transcriptions are the category's spine and its checkpoints, and the modular sector reaches the temperature's meaning while its finite type-I model cannot derive the Hawking temperature.
5. Ten questions remain open, the ledger names them, and nothing in the category claims the framework is a physical theory of a real fluid or that any of its numbers has met an experiment.

## One-Sentence Version

The category's thermodynamics is audited as twenty-two rows in three layers and a ledger — four transcriptions of standard relativistic thermodynamics and eighteen articles that add five identifications, one declaration, one sign and one length — with its numbers kept but never compared with experiment, its modular sector a route to the temperature's meaning rather than a derivation of its value, and ten open questions named.

## What This Simplification Omits

- The full twenty-two-row ledger table (here compressed to a layer table plus the four transcriptions), the article-by-article summaries of each layer's contents, the notation table, and the further reading.

Kept: the dissolution status with both counts and the date; the framework/transcription division with its arithmetic and the "not a score" remark; the three layers with what each establishes and the table; all five identifications with their displays; the pure-state, temperature-as-length and low-index-flow statements; the one-declaration rule; each of the four transcriptions with what it adds and does not add, including every front speed and root; the modular sector with the type I$_2$ limit; the established/interpretation/not-claimed division with every quoted number; and all ten open questions.
