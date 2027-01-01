# __The Local Thermal State of a Fluid (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-local-thermal-state-of-a-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

<!-- migration: dimensions — mirror of the full article; it carries the same varying local speed $c(x)$
and the same Tolman relation, so the norm is $-c^{2}$ rather than $-1$. -->

**Claim.** The local thermal state of the fluid is the triple $\bigl(\rho_{\mathrm{num}}(x),p_{\mathrm{th}}(x),\tilde V_\Phi(x)\bigr)$ — a density, a thermal pressure and a flow element — read at the pointwise period $\beta(x)$ ($\rho_{\mathrm{num}}$ the number density, $p_{\mathrm{th}}$ the thermal pressure, $\tilde V_\Phi$ the flow element, $x$ the event, $\beta$ the inverse-temperature period), and a *local* equation of state is not "pressure as a function of density" but three checkable requirements — determinacy, thermodynamic consistency, integrability — the first of which holds only for a rigid flow.

## The Load-Bearing Ideas

### 1. The data: three fields, plus the period, and nothing else independent

$$
\rho_{\mathrm{num}}(x)=\lVert\tilde\Xi(x)\rVert^{2},\qquad p_{\mathrm{eff}}=p_{\mathrm{th}}+p_{\mathrm{qnt}},\qquad \beta(x)=\frac{1}{2\pi T(x)},\qquad T(x)c(x)=\text{const},
$$

with $\tilde\Xi$ the field element, $\lVert\cdot\rVert$ the norm at the event in the local frame, $m$ the mass, $c$ the light speed, $\nu_m$ the mass frequency, $T$ the temperature, $p_{\mathrm{qnt}}$ the zero-temperature gradient part, and the last display Tolman's law as quoted — the period and the local light speed trade off along an equilibrium, which is how the corpus writes that a temperature field in a gravitational field is not constant.

The density is the amplitude squared and is the only density the framework offers without a further hypothesis — not written as a bare letter, because the corpus's rule is that the proper density is $\rho_{\mathrm{num}}$; a different density is a different object with its own label ($\rho_{\mathrm{chg}}=q\gamma\rho_{\mathrm{num}}$). The polar form's temporal-slot coefficient and the Wigner article's zeroth momentum moment agree with it, and the agreement is what makes the identification physical rather than notational; a density is a density at every temperature — the temperature fixes *which* density a thermal state has, through the state's normalisation, so the density is a field of the state, not of the temperature.

The pressure split is not decoration: $p_{\mathrm{th}}$ is the piece that satisfies the thermal identities and $p_{\mathrm{qnt}}$ the piece that does not, because it is a functional of the density's derivatives rather than of the density — and treating it as though it did is the standard error that produces a spurious entropy production in a fluid at rest.

The count. The triple plus the temperature that selects it is complete: four data per event, three independent because the state lies on the fluid's thermodynamic surface. The entropy density is not independent — the thermodynamic identity gives it — and neither is the chemical potential. A reader who counts five independent fields has counted the entropy twice and over-determines the system by one equation; this is the most common bookkeeping error in the subject.

### 2. The flow is an element with a low index and an imaginary temporal slot

With $\tilde P_\Phi$ the flow momentum element,

$$
\tilde V_\Phi=\frac{\tilde P_\Phi}{m},\qquad \langle\tilde V_\Phi\rangle_{\natural}=-1,\qquad \theta=\partial_{\imath}v_{\Phi,\imath},\quad \omega_{\imath\jmath}=\partial_{\imath}v_{\Phi,\jmath}-\partial_{\jmath}v_{\Phi,\imath},\quad a_{\Phi,\jmath}=v_{\Phi,\imath}\partial_{\imath}v_{\Phi,\jmath},
$$

the expansion, vorticity and acceleration, with $\partial_{\imath}=\partial/\partial R_{\imath}$ and every index low — the metric is $\delta_{\imath\jmath}$ and the index labels a direction, not a tensor slot, because the element is not a tensor and the algebra's product is not a tensor product; a raised index would be a category error, not a notational preference. The normalisation is $-c^{2}$ and not $-1$: the corpus does not set $c=1$. The element's temporal coefficient is imaginary, $v_{\Phi,t}=i\gamma c$ ($\gamma$ the boost factor), so the temporal component is $i$ times a speed and the contraction $v_{\Phi,\imath}v_{\Phi,\imath}$ is real because two $i$'s multiply; a reader who writes a real temporal component has silently set the imaginary unit to one and gets the wrong sign. The same cancellation is why the energy-momentum element $\tilde\Sigma_\Psi=w_{\mathrm{fl}}e_t+\tfrac{i}{c}\vec S_{\mathrm{P}}$ ($w_{\mathrm{fl}}$ the energy density) contracts with $\tilde V_\Phi$ to the flow-frame energy density: the $i$ in its spatial slot cancels the $i$ in the flow's temporal slot — a convention that looks arbitrary until the contraction is done.

The rigidity condition $\partial_{\imath}v_{\Phi,\jmath}+\partial_{\jmath}v_{\Phi,\imath}=0$ says the symmetric part of the gradient vanishes, so $\theta=0$ and the shear vanishes, while the antisymmetric part is untouched — but it does not by itself admit a rotation: the unit norm forces $\gamma$ to vary with radius, breaking the diagonal entries, and a rotating equilibrium is carried instead by the thermal form $\partial_{\imath}(v_{\Phi,\jmath}/T)+\partial_{\jmath}(v_{\Phi,\imath}/T)=0$, in which the temperature gradient absorbs the rotation's acceleration — quoted, not reopened. A rigid flow keeps neighbouring worldlines' proper distances, so the only thing that changes the state is the temperature — which is what allows a pointwise equation of state to exist at all.

### 3. Requirement 1, determinacy, and why it needs rigidity

Determinacy: the pressure at an event is a function of the state's data at that event and of nothing else,

$$
p_{\mathrm{th}}(x)=\mathfrak{F}\bigl(\rho_{\mathrm{num}}(x),\beta(x)\bigr),
$$

with no derivative of any field on the right-hand side — a dependence on a gradient is a dependence on the neighbourhood, and a neighbourhood is not an event. For a rigid flow the element's proper volume is constant along its worldline, so the state has one degree of freedom beyond its identity and one function suffices; for an expanding flow the pressure depends on how fast the volume changes, since the thermodynamic identity acquires

$$
p_{\mathrm{eff}}=p_{\mathrm{th}}+p_{\mathrm{qnt}}-\zeta_{\mathrm{blk}}\,\theta+\cdots
$$

($\zeta_{\mathrm{blk}}$ the bulk viscosity, the ellipsis the rest of the first-order and relaxation structure). So: a fluid whose flow is rigid has a local equation of state; a fluid whose flow expands has one only at zeroth order in the expansion rate, and under rigidity the extra term vanishes.

### 4. Requirement 2, thermodynamic consistency: the two identities and the sign of the chain rule

With $s_{\mathrm{ent}}$ the entropy density, $n_{\mathrm{num}}$ the number density, $\mu_{\mathrm{chm}}$ the chemical potential,

$$
w_{\mathrm{fl}}+p_{\mathrm{th}}=Ts_{\mathrm{ent}}+\mu_{\mathrm{chm}}n_{\mathrm{num}},\qquad dp_{\mathrm{th}}=s_{\mathrm{ent}}dT+n_{\mathrm{num}}d\mu_{\mathrm{chm}},
$$

Euler and Gibbs–Duhem, both local, every symbol carrying a suppressed $x$. Since $\beta=A/T$ with $A=\frac{1}{2\pi}$ constant and $dT=-(T/\beta)d\beta$,

$$
\frac{\partial p_{\mathrm{th}}}{\partial\beta}=-\frac{\beta}{T}s_{\mathrm{ent}}\quad(\text{fixed }\mu_{\mathrm{chm}}),\qquad\text{i.e.}\quad s_{\mathrm{ent}}=-\frac{\beta}{T}\frac{\partial p_{\mathrm{th}}}{\partial\beta}.
$$

The sign is worth reading twice: the pressure *decreases* as the period *increases*, because a longer period is a lower temperature, and the entropy density is positive. A reader who substitutes $\beta$ without the chain rule gets the sign of the entropy density wrong, and the error is invisible in an equation with a modulus. The check: for radiation $p_{\mathrm{th}}=aT^{4}/3$, $s_{\mathrm{ent}}=4aT^{3}/3$ ($a$ the radiation constant); Euler with $\mu_{\mathrm{chm}}n_{\mathrm{num}}=0$ gives $w_{\mathrm{fl}}+p_{\mathrm{th}}=4aT^{4}/3=Ts_{\mathrm{ent}}$ (verified), Gibbs–Duhem gives $\partial p_{\mathrm{th}}/\partial T=4aT^{3}/3=s_{\mathrm{ent}}$ (verified), and in the corpus's variable $p_{\mathrm{th}}=aA^{4}/(3\beta^{4})$, $\partial p_{\mathrm{th}}/\partial\beta=-4p_{\mathrm{th}}/\beta$, so $-(\beta/T)\partial p_{\mathrm{th}}/\partial\beta=4p_{\mathrm{th}}/T=4aT^{3}/3=s_{\mathrm{ent}}$ (verified) — the two routes agreeing is the check that the chain rule's sign is right.

### 5. Requirement 3, integrability: one potential, hence the Maxwell relation

With $f=F/V_0$ the free energy per unit proper volume,

$$
p_{\mathrm{th}}=-f+\mu_{\mathrm{chm}}n_{\mathrm{num}},\qquad s_{\mathrm{ent}}=-\frac{\partial f}{\partial T},\qquad f=w_{\mathrm{fl}}-Ts_{\mathrm{ent}},\qquad p_{\mathrm{th}}=n_{\mathrm{num}}\Bigl(\frac{\partial w_{\mathrm{fl}}}{\partial n_{\mathrm{num}}}\Bigr)_{s_{\mathrm{ent}}}-w_{\mathrm{fl}},
$$

one object read four ways — the mixed derivatives of $f$ commute, so the response functions satisfy a Maxwell relation. A pressure written down directly, without a potential behind it, violates a Maxwell relation somewhere, and there is where the "equation of state" is really a fit rather than a state function. Why this is the requirement most often skipped: it is invisible in any single relation — Euler and Gibbs–Duhem are both satisfied by a pressure with no potential, imposed as two equations — but they are not independent: they are one statement about one function, and imposing both without a potential over-determines the system. A reader who checks only the two identities will not detect the over-determination; one who checks the Maxwell relation will.

### 6. What the quantum part does to all three, and the numbers

$$
p_{\mathrm{qnt}}=\rho_{\mathrm{num}}\digamma_{\mathrm{qnt}}=-\frac{1}{16\pi^{2}\nu_m}\Box_\Phi\rho_{\mathrm{num}}+\frac{1}{32\pi^{2}\nu_m}\frac{\partial_{\imath}\rho_{\mathrm{num}}\,\partial_{\imath}\rho_{\mathrm{num}}}{\rho_{\mathrm{num}}}
$$

($\digamma_{\mathrm{qnt}}$ the quantum potential with its minus sign, $\Box_\Phi$ the spatial Laplacian). The pressure at an event depends on the second derivative of the density there; a second derivative is a property of the neighbourhood, so $p_{\mathrm{qnt}}$ is not a function of the local data in the sense of requirement 1 — it is a functional of the density field's germ at the event. So determinacy is replaced by determinacy *to a stated gradient order*; consistency is kept for the thermal part and abandoned for the quantum part — precisely why the corpus keeps the two labels apart; integrability is kept for the thermal part, and the quantum part is derived from the field rather than from a potential, so it does not need one. The honest statement: the effective pressure is local to order $\frac{1}{4\pi^{2}}$ and not exactly, and a reader who wants an exactly local equation of state must drop the quantum part and with it every effect the framework adds. The failure is the framework's content and not its defect: a strictly local equation of state is a classical statement, and a quantum fluid is not classical — the contribution is to say exactly which requirement fails, at which order, and why.

The checks, on radiation and dust:

| quantity | radiation, $p_{\mathrm{th}}=aT^{4}/3$ | dust, $p_{\mathrm{th}}=0$ |
|---|---|---|
| Euler residual $\lvert w_{\mathrm{fl}}+p_{\mathrm{th}}-Ts_{\mathrm{ent}}\rvert$ | $0$ exactly | $w_{\mathrm{fl}}=n_{\mathrm{num}}\mu_{\mathrm{chm}}$ |
| Gibbs–Duhem residual $\lvert\partial p_{\mathrm{th}}/\partial T-s_{\mathrm{ent}}\rvert$ | $0$ exactly | $0$, since $s_{\mathrm{ent}}=0$ at fixed $n_{\mathrm{num}}$ |
| $\partial p_{\mathrm{th}}/\partial\beta$ | $-4p_{\mathrm{th}}/\beta$ | $0$ |
| $-(\beta/T)\partial p_{\mathrm{th}}/\partial\beta$ | $4p_{\mathrm{th}}/T=4aT^{3}/3$ | $0$ |
| Maxwell relation | $0=0$ | $0=0$ |

Numerically, at $a=1$, $T=2$: $p_{\mathrm{th}}=16/3=5.333\,333\,333$, $s_{\mathrm{ent}}=32/3=10.666\,666\,667$, $w_{\mathrm{fl}}=16$, and the Euler residual is $16+5.333\,333\,333-2\times10.666\,666\,667=0$ to the last digit of the double. The radiation row is the check that the chain rule to $\beta$ has the right sign; the dust row the check that the identities degenerate correctly when the pressure vanishes.

## What the Article Does Not Claim

- The triple is the complete local state — true of a one-component fluid in local equilibrium and not a theorem about every fluid; a fluid with several conserved charges needs one density per charge.
- Rigidity is not satisfied by every flow of interest; an expanding flow needs the dissipative structure ($\zeta_{\mathrm{blk}}\theta$ and beyond).
- $p_{\mathrm{qnt}}$ is not local in the strict sense; the failure is quantified as a second-gradient dependence.
- No pointwise metric exists: the thermal structure is a pointwise period, as the gate article settled — the article does not argue that a local temperature exists; it takes the gate verdict as given.
- The equation of state is not given here: the article states what it must satisfy; the equation-of-state article gives it. The entropy current and two-component fluids are other articles' subjects.
- The numbers do not check rigidity for any particular flow, nor the quantum pressure's gradient expansion: they check that the local identities are the standard ones written in the corpus's letters, which is all the article claims.

## Five-Sentence Summary

1. The local thermal state is the triple of density $\lVert\tilde\Xi\rVert^{2}$, thermal pressure and flow element $\tilde P_\Phi/m$ of norm $-c^{2}$, read at the pointwise period $\beta(x)=\frac{1}{2\pi T}$, with the entropy density and chemical potential functions of these rather than independent fields.
2. The flow's gradient decomposes into expansion, vorticity and acceleration with all indices low, and the rigidity condition kills the expansion and shear while the rotating case moves to the thermal form with $T$ in the denominator.
3. A local equation of state must be determinate, thermodynamically consistent and integrable, and determinacy holds only for a rigid flow, since an expanding one adds $-\zeta_{\mathrm{blk}}\theta$ and with it a dependence on the neighbourhood.
4. Consistency is Euler's relation and Gibbs–Duhem, giving $\partial p_{\mathrm{th}}/\partial\beta=-(\beta/T)s_{\mathrm{ent}}$, and integrability is the existence of one potential $f$ whose mixed derivatives commute — the requirement most often skipped because the two identities can be imposed without one.
5. The quantum pressure depends on the density's second derivative, so determinacy fails at second-gradient order while consistency and integrability are kept for the thermal part — the effective pressure being local only to order $\frac{1}{4\pi^{2}}$.

## One-Sentence Version

The local thermal state is a density, a thermal pressure and a flow element at a pointwise period, an equation of state is local only if it is determinate, consistent and integrable — determinacy requiring a rigid flow and failing for the quantum pressure at second-gradient order — and the thermal identities checked on radiation and dust confirm the corpus's letters and the sign of the chain rule to $\beta$.

## What This Simplification Omits

- The introduction's placement among neighbouring articles, the derivation of the polar-form and Wigner agreements on the density, the dissipative first-order structure behind the ellipsis, the band/rung discussion for other columns, and the summary, notation table and further reading.

Kept: the data with both quoted displays and the counting argument; the flow element with its norm, projections and $i$-cancellations; the rigidity condition including the rotating-equilibrium caveat; all three requirements with their failure modes; the $\beta$-chain-rule sign; the potential identities; the quantum pressure with each requirement's verdict; and the full numerical table with the $a=1$, $T=2$ values.
