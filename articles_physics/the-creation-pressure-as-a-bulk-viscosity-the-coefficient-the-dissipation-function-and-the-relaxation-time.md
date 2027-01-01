# __The Creation Pressure as a Bulk Viscosity: The Coefficient, the Dissipation Function, and the Relaxation Time__

----> <a href="../articles_physics_simplified/the-creation-pressure-as-a-bulk-viscosity-the-coefficient-the-dissipation-function-and-the-relaxation-time_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html) reads the expanding universe as a medium whose event count grows at a fractional rate $\Gamma$, and the balance that accommodates the growth carries an extra pressure $p_c$. An ordinary ocean is described by five equations, and the one that carries the friction is the momentum equation, where a bulk viscosity enters as the coefficient conjugate to the expansion. Is the corpus's creation pressure that term?

**The answer, first.** On a homogeneous isotropic background it is, with one coefficient. Writing $\zeta_{\mathrm{blk}}=(\rho+p)\Gamma/(9H^{2})$, the viscous pressure $-\zeta_{\mathrm{blk}}\theta$ reproduces the creation pressure identically, and the Rayleigh dissipation function of that coefficient equals the source of the balance, $\zeta_{\mathrm{blk}}\theta^{2}=(\rho+p)\Gamma$.

**What the claim is, and what it is not.** The medium has no velocity field of its own: in the medium's vocabulary the only momentum statement is the exchange $Q^\nu$, and the Euler equation exists for the excitation layer only ([the medium and the probability fluid](the-spacetime-medium-and-the-probability-fluid-constitutive-response-constituent-substance-and-the-excitation-content.html)). **No momentum equation for the medium is written, here or in the corpus, and this article does not write one.** What is written is the stress-energy balance; the claim is that on a homogeneous isotropic background one term of it sits exactly where a bulk-viscous pressure sits.

**What the article does.** It fixes the objects (§*Objects and Conventions*), states the proposition and its converse (§*The Proposition*), draws the three consequences — the source is the dissipation function, the dimensionless ratio, the inviscid dark branch (§*The Source Is the Dissipation Function*, §*The Dimensionless Ratio*, §*The Dark Branch*) — treats the shear channel (§*The Shear Channel*), collects the checks (§*Checks*), attributes what is standard (§*Relation to Existing Physics*), and states what it does not claim (§*What This Article Does Not Claim*).

## Objects and Conventions

The expansion scalar of a flow is $\theta=\vec\nabla_\Phi\cdot\vec v$, and on a homogeneous isotropic background $\theta=3H$. The strain rate is
$$
S_{\imath\jmath}=\tfrac12\bigl(\partial_\imath v_\jmath+\partial_\jmath v_\imath\bigr),
$$
and the viscous part of the stress is [Viscosity and the Rayleigh Dissipation Function](viscosity-and-the-rayleigh-dissipation-function.html)
$$
\sigma_{\mathrm{vsc},\imath\jmath}=2\digamma_{\mathrm{vis}}\,\sigma_{\mathrm{sh},\imath\jmath}+\zeta_{\mathrm{blk}}\,\delta_{\imath\jmath}\,\theta ,
\qquad
\sigma_{\mathrm{sh},\imath\jmath}\equiv S_{\imath\jmath}-\tfrac13\theta\,\delta_{\imath\jmath} ,
$$
with $\digamma_{\mathrm{vis}}$ the shear viscosity, $\zeta_{\mathrm{blk}}$ the bulk viscosity and $\sigma_{\mathrm{sh},\imath\jmath}$ the **traceless** strain rate, the convention of the corpus throughout — [The Local Entropy Current](the-local-entropy-current.html) and [Viscosity and the Rayleigh Dissipation Function](viscosity-and-the-rayleigh-dissipation-function.html) both write it so. Written with the full strain rate $S_{\imath\jmath}$ the same stress carries $\zeta_{\mathrm{blk}}-\tfrac23\digamma_{\mathrm{vis}}$ in place of $\zeta_{\mathrm{blk}}$ (the Remark after the proposition). The Rayleigh dissipation function of that stress is
$$
F_{\mathrm{rlh}}=\digamma_{\mathrm{vis}}\,\sigma_{\mathrm{sh},\imath\jmath}\sigma_{\mathrm{sh},\imath\jmath}+\tfrac12\zeta_{\mathrm{blk}}\,\theta^{2} .
$$

The creation balance and the creation pressure it carries are [Creation Pressure and the Two Branches](creation-pressure-and-the-two-branches.html)
$$
\dot\rho+3H(\rho+p)=\Gamma(\rho+p)
\quad\Longleftrightarrow\quad
\dot\rho+3H\bigl(\rho+p+p_c\bigr)=0 ,
\qquad
p_c=-\frac{(\rho+p)\,\Gamma}{3H} .
$$

Two branches of the balance are used below; both are the corpus's. The dark branch is the fixed point $g\equiv\Gamma/H=3$, where $\rho_d$ is constant and $w_{\mathrm{eff}}=-g/3=-1$. The baryon branch is $g\simeq6.6$, phantom, and rejected on the effective equation of state.

## The Proposition

**Proposition (the creation pressure is the bulk-viscous pressure of one coefficient).** On a homogeneous isotropic background the traceless part of the strain rate vanishes, $\sigma_{\mathrm{sh},\imath\jmath}=0$, so the viscous stress is isotropic, and the identification $p_c=-\zeta_{\mathrm{blk}}\theta$ holds if and only if
$$
\boxed{\;\zeta_{\mathrm{blk}}=\frac{(\rho+p)\,\Gamma}{9H^{2}}=\frac{(\rho+p)\,g}{9H}\;},\qquad g\equiv\frac{\Gamma}{H}.
$$

*Proof.* On the background $S_{\imath\jmath}=H\delta_{\imath\jmath}$, whose traceless part vanishes, $\sigma_{\mathrm{sh},\imath\jmath}=0$, and $\theta=3H$; so the viscous stress reduces to the bulk term, $\sigma_{\mathrm{vsc},\imath\jmath}=\zeta_{\mathrm{blk}}\delta_{\imath\jmath}\,3H$, and the viscous pressure is $-\zeta_{\mathrm{blk}}\theta=-3\zeta_{\mathrm{blk}}H$. Matching it with $p_c$,
$$
-3\zeta_{\mathrm{blk}}H=-\frac{(\rho+p)\Gamma}{3H}
\quad\Longleftrightarrow\quad
\zeta_{\mathrm{blk}}=\frac{(\rho+p)\Gamma}{9H^{2}} .
$$
The converse is a substitution: with that $\zeta_{\mathrm{blk}}$, $-3\zeta_{\mathrm{blk}}H=-(\rho+p)\Gamma/(3H)=p_c$.

**Remark (the same coefficient written with the full strain rate).** The corpus writes the shear with the traceless part, in the viscosity article as in the entropy current. With the full $S_{\imath\jmath}$ the same stress is $2\digamma_{\mathrm{vis}}S_{\imath\jmath}+\bigl(\zeta_{\mathrm{blk}}-\tfrac23\digamma_{\mathrm{vis}}\bigr)\delta_{\imath\jmath}\theta$ and the same dissipation function is $F_{\mathrm{rlh}}=\digamma_{\mathrm{vis}}S_{\imath\jmath}S_{\imath\jmath}+\tfrac12\bigl(\zeta_{\mathrm{blk}}-\tfrac23\digamma_{\mathrm{vis}}\bigr)\theta^{2}$. On the background $S_{\imath\jmath}S_{\imath\jmath}=H^{2}\delta_{\imath\imath}=3H^{2}$, so the isotropic viscous pressure there is $-2\digamma_{\mathrm{vis}}H-3H\bigl(\zeta_{\mathrm{blk}}-\tfrac23\digamma_{\mathrm{vis}}\bigr)=-\zeta_{\mathrm{blk}}\theta$, and $2F_{\mathrm{rlh}}=6\digamma_{\mathrm{vis}}H^{2}+9H^{2}\bigl(\zeta_{\mathrm{blk}}-\tfrac23\digamma_{\mathrm{vis}}\bigr)=\zeta_{\mathrm{blk}}\theta^{2}$: the shear's trace cancels against the shift exactly, and the boxed formula is the same statement in the two writings. There is one coefficient in the corpus and its name is $\zeta_{\mathrm{blk}}$.

**Remark (the coefficient is not a new parameter).** $\zeta_{\mathrm{blk}}$ is built from $(\rho+p)$, $\Gamma$ and $H$ and contains nothing else. The identification therefore adds no free function to the balance: it re-reads one the balance already had.

## The Source Is the Dissipation Function

**Corollary (the source of the balance is the dissipation of the viscosity).** With the coefficient of the proposition,
$$
2F_{\mathrm{rlh}}=\zeta_{\mathrm{blk}}\,\theta^{2}=\zeta_{\mathrm{blk}}\,(3H)^{2}=(\rho+p)\,\Gamma=-3H\,p_c .
$$

*Proof.* In the traceless-shear convention the shear term of $F_{\mathrm{rlh}}$ vanishes with $\sigma_{\mathrm{sh},\imath\jmath}$, leaving $2F_{\mathrm{rlh}}=\zeta_{\mathrm{blk}}\theta^{2}$; the substitution $\theta=3H$ and $\zeta_{\mathrm{blk}}=(\rho+p)\Gamma/(9H^{2})$ gives the middle equality, and the definition of $p_c$ the last. Written with the full strain rate the same two lines give $2F_{\mathrm{rlh}}=6\digamma_{\mathrm{vis}}H^{2}+9H^{2}\bigl(\zeta_{\mathrm{blk}}-\tfrac23\digamma_{\mathrm{vis}}\bigr)=\zeta_{\mathrm{blk}}\theta^{2}=(\rho+p)\Gamma$ by the remark after the proposition.

**What the identity says.** The energy the balance gains at the source is the energy the bulk channel dissipates at the dissipation function, in one coefficient. An ocean whose creation is friction and whose friction is creation is not two mechanisms: it is the balance with one extra term, read twice. The signs are consistent — $p_c<0$ for $\Gamma>0$, so the viscous stress is a tension, which is the creation stress's own sign.

## The Dimensionless Ratio

The bulk channel has one dimensionless number, its relaxation time against the expansion time. The coefficient's natural relaxation time is the coefficient divided by the enthalpy,
$$
\tau_{\mathcal{B}}\equiv\frac{\zeta_{\mathrm{blk}}}{\rho+p}=\frac{g}{9H},
$$
which is the Israel–Stewart form's $\tau_{\mathcal{B}}$ read as a dimensional estimate. Its product with the expansion scalar is
$$
\frac{\zeta_{\mathrm{blk}}\,\theta}{\rho+p}=\tau_{\mathcal{B}}\,\theta=\frac{g}{3} .
$$

**The value at the dark branch is a limit of $0/0$.** At $g=3$ the ratio is one, and there the enthalpy $\rho+p$ vanishes, so the coefficient itself vanishes ($\zeta_{\mathrm{blk}}=0$, §*The Dark Branch*). $\tau_{\mathcal{B}}\theta=1$ at $g=3$ is the ratio of two quantities that vanish together; it is a formal limit and not a statement about a viscosity.

**Where the coefficient is nonzero the ratio is large.** In the baryon branch $g\simeq6.6$ and
$$
\tau_{\mathcal{B}}\,\theta=\frac{g}{3}\simeq2.2>1 .
$$
A first-order (Navier–Stokes) description is controlled when the relaxation time is short against the expansion time; at $2.2$ it is not, and the baryon branch lies outside the first-order regime. A causal completion there would need the Israel–Stewart equation for the bulk stress, $\tau_{\mathcal{B}}\,\mathrm{d}\mathcal{B}/\mathrm{d}\tau+\mathcal{B}=-\zeta_{\mathrm{blk}}\theta$ ([Causal Dissipative Fluid Physics in Biquaternionic Form](causal-dissipative-fluid-physics-in-biquaternionic-form.html)), with a $\tau_{\mathcal{B}}$ the corpus does not give. The corpus carries the Israel–Stewart form and no value.

**"Marginal" is not a property of any branch.** $\tau_{\mathcal{B}}\theta$ equals one only where the coefficient vanishes; the branch where it can be evaluated is already beyond the first order. The statement the corpus can make is therefore two-sided: the dark branch has no bulk channel at all, and the baryon branch is outside the first-order closure — neither is a marginal viscosity.

## The Dark Branch

At the dark branch the combined sector has $\rho+p=0$ — the creation tension supplies $-\rho_d$ and the dust $+\rho_d$ ([The Creation Tension and Its Conservation](the-creation-tension-and-its-conservation.html)). The coefficient is a product,
$$
\zeta_{\mathrm{blk}}=\frac{(\rho+p)\Gamma}{9H^{2}}=0 ,
$$
so **the bulk coefficient the background sees vanishes exactly where the model lives** ($\zeta_{\mathrm{blk}}$, the coefficient of $\theta$ in the corpus's traceless-shear stress), and the creation stress there is a pure tension and not a dissipative term. The friction appears only in the rejected branch: the baryon branch has $\rho+p=\rho_m\ne0$ and $\zeta_{\mathrm{blk}}=\rho_m g/(9H)>0$.

**Remark (the degeneracy is the identification's own).** Both readings agree at the dark branch without an argument: the creation pressure vanishes there, $p_c=-(\rho+p)\Gamma/(3H)=0$, and so does the viscous pressure.

## The Shear Channel

**Proposition (the anisotropic shear vanishes on the background).** For a homogeneous isotropic flow $S_{\imath\jmath}=H\delta_{\imath\jmath}$, whose traceless part is
$$
\sigma_{\mathrm{sh},\imath\jmath}=H\delta_{\imath\jmath}-\tfrac13(3H)\delta_{\imath\jmath}=0 .
$$
So the anisotropic part of the viscous stress, $2\digamma_{\mathrm{vis}}\sigma_{\mathrm{sh},\imath\jmath}$, vanishes on the background and no shear stress is left.

*Proof.* The traceless part of $H\delta_{\imath\jmath}$ is $H\delta_{\imath\jmath}-\tfrac13\theta\delta_{\imath\jmath}=H\delta_{\imath\jmath}-H\delta_{\imath\jmath}=0$.

**What the shear viscosity still does on the background.** In the corpus's traceless-shear writing the term $2\digamma_{\mathrm{vis}}\sigma_{\mathrm{sh},\imath\jmath}$ vanishes there with $\sigma_{\mathrm{sh},\imath\jmath}$, so the shear coefficient drops out of the background altogether. Written with the full strain rate $S_{\imath\jmath}$ the shear term does not vanish — it is pure trace, $2\digamma_{\mathrm{vis}}H\delta_{\imath\jmath}$ — but the coefficient of $\theta$ in that writing is $\zeta_{\mathrm{blk}}-\tfrac23\digamma_{\mathrm{vis}}$, the two traces cancel, and the background's coefficient is $\zeta_{\mathrm{blk}}$ in both writings.

**What the shear channel would need.** Off the background the creation stress would acquire an anisotropic part, and the identification would need a **constitutive relation for that part** — a transport law for each channel, which the corpus does not supply. The identification of this article is therefore a background-level equivalence of one term of one equation.

## Checks

1. **The coefficient identity.** With $\zeta_{\mathrm{blk}}=(\rho+p)\Gamma/(9H^{2})$ and $p_c=-(\rho+p)\Gamma/(3H)$, the identity $3\zeta_{\mathrm{blk}}H+p_c=0$ was evaluated on $2000$ random tuples with $\rho\in[0.1,10]$, $p\in[-5,5]$, $H\in[0.01,2]$, $\Gamma\in[-3,3]$: the worst deviation was $5.7\times10^{-14}$.
2. **The dissipation identity.** The same run gives $\lvert\zeta_{\mathrm{blk}}(3H)^{2}-(\rho+p)\Gamma\rvert$ with worst value $1.4\times10^{-14}$.
3. **The shear is pure trace.** For $H=1.7$ the traceless part of $H\delta_{\imath\jmath}$ is zero to machine precision, and $\theta/3=H$ exactly. Written with the full strain rate the same check is $2\digamma_{\mathrm{vis}}S_{\imath\jmath}S_{\imath\jmath}+(\zeta_{\mathrm{blk}}-\tfrac23\digamma_{\mathrm{vis}})\theta^{2}=\theta^{2}\zeta_{\mathrm{blk}}$, evaluated on the same $2000$ tuples with $\digamma_{\mathrm{vis}}\in[0,2]$: worst deviation $1.8\times10^{-14}$.
4. **The two numbers.** $\tau_{\mathcal{B}}\theta=g/3$ is $2.2$ at $g=6.6$ and $1$ at $g=3$, where $\zeta_{\mathrm{blk}}=(\rho+p)\Gamma/(9H^{2})=0$ because $\rho+p=0$.

## Relation to Existing Physics

A creation pressure proportional to $(\rho+p)\Gamma/H$ and a bulk-viscous pressure proportional to $\zeta_{\mathrm{blk}}\theta$ are the same term in two names. The equivalence is standard in creation-pressure and bulk-viscosity cosmologies: Prigogine's irreversible thermodynamics of creation, the creation-pressure cosmologies of Lima–Calvão–Waga, and the bulk-viscous dark-energy literature. What this article adds is the corpus's own registration of the fact — that the microphysical reading of the same term (a local tension, [The Creation Tension and Its Conservation](the-creation-tension-and-its-conservation.html)) and its transport reading are one term, and that the corpus already carries both vocabularies in its own letters.

## What This Article Does Not Claim

- It does not write a momentum equation for the medium: the medium has no velocity field, and the Euler equation exists for the excitation layer only.
- It does not give a transport law: no microphysical expression for $\zeta_{\mathrm{blk}}$ in terms of a mean free path, a mean free time or a cross-section is derived, and none exists in the corpus.
- It does not derive $\Gamma$: the rate is an input in every article of the block.
- It does not close the baryon branch: at $\tau_{\mathcal{B}}\theta\simeq2.2$ the first-order description is not controlled there, and the second-order closure needs a $\tau_{\mathcal{B}}$ the corpus does not fix.
- It does not claim the identification is observable: $\zeta_{\mathrm{blk}}=0$ in the dark branch, so the whole identification is invisible in the branch the model lives in.

The layer the Euler equation exists for is the excitation layer, (O6); its polar reading is the probability fluid, and the medium has neither an element nor a velocity of its own.

**The probability fluid and the excitation content.** The probability fluid of the fluid corpus is the polar reading of one element of $\mathbb B$ at each event, a function of its eight real data alone, and it carries no equation of its own. This block labels that element the **excitation content**: its equation is the excitation layer, (O6), $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$, with the polar word, the pair and $\digamma_{\mathrm{qnt}}$, recorded as the corpus's and imported ([The Equations of the Particle Ocean](the-equations-of-the-particle-ocean-an-ocean-with-a-tide-and-no-water.html), [The Drops and the Water](the-drops-and-the-water-the-excitation-layer-the-two-wave-speeds-and-the-selection-gap-in-equation-language.html)). So **the probability fluid describes the excitation content on the medium, and is not the medium**: the medium's only wave equation is the metric's, (O5), the water's own wave equation is the one the ocean lacks, and identity is refused on five counts — carrier, variables, frame, domain, order ([The Spacetime Medium and the Probability Fluid](the-spacetime-medium-and-the-probability-fluid-constitutive-response-constituent-substance-and-the-excitation-content.html)). The relation is a labelling and not a derivation: no source $T_{\imath\jmath}$ from the excitations' stress in (O5), no coefficient from the grain in (O6), the sectors coupling only through the Lorentz rotor conjugation — the two absences being the selection gap written as equations. It gives no Born weight, no frequency and no stochastic law ([Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), §*The Excitation Content and the Probability Fluid*).

## Summary

- On a homogeneous isotropic background the corpus's creation pressure is the bulk-viscous pressure of one coefficient, $\zeta_{\mathrm{blk}}=(\rho+p)\Gamma/(9H^{2})$, and the identification is exact in both directions.
- The Rayleigh dissipation function of that coefficient equals the source of the balance, $2F_{\mathrm{rlh}}=\zeta_{\mathrm{blk}}\theta^{2}=(\rho+p)\Gamma=-3Hp_c$: the creation and the friction are one term read twice.
- The bulk channel's dimensionless ratio is $\tau_{\mathcal{B}}\theta=g/3$. It equals one at the dark branch only as a $0/0$ limit, because the enthalpy and the coefficient vanish there together; where the coefficient is nonzero, in the baryon branch, it is $2.2$, outside the first-order regime.
- The anisotropic shear vanishes identically on the background ($\sigma_{\mathrm{sh},\imath\jmath}=0$), so the shear viscosity plays no part there: the background's coefficient is $\zeta_{\mathrm{blk}}$. Written with the full strain rate the shear's trace cancels the shift $\zeta_{\mathrm{blk}}-\tfrac23\digamma_{\mathrm{vis}}$ exactly. Off the background a constitutive relation for the anisotropic part would be needed and is not supplied.
- The dark branch is inviscid: $\zeta_{\mathrm{blk}}=0$ there, and the friction appears only in the rejected baryon branch.
- **The failure case.** The identification is of one term of one equation against one background; it is not a momentum equation for the medium, not a transport law, and not observable in the dark branch, where the coefficient it defines is zero.

## Summary of Notation

| symbol | reading |
|---|---|
| $H$, $\theta$ | expansion rate; expansion scalar $\theta=\vec\nabla_\Phi\cdot\vec v=3H$ on FLRW |
| $S_{\imath\jmath}$, $\sigma_{\mathrm{sh},\imath\jmath}$ | strain rate and its traceless part |
| $\digamma_{\mathrm{vis}}$, $\zeta_{\mathrm{blk}}$ | shear viscosity; bulk viscosity $\zeta_{\mathrm{blk}}=(\rho+p)\Gamma/(9H^{2})$ in the traceless-shear convention |
| the full-strain form | the same stress written with $S_{\imath\jmath}$ has $\zeta_{\mathrm{blk}}-\tfrac23\digamma_{\mathrm{vis}}$ as the coefficient of $\theta$; not used |
| $F_{\mathrm{rlh}}$ | Rayleigh dissipation function |
| $\Gamma$, $g$ | creation rate; $g=\Gamma/H$, fixed point $g=3$, baryon branch $g\simeq6.6$ |
| $p_c$, $w_{\mathrm{eff}}$ | creation pressure $-(\rho+p)\Gamma/(3H)$; $w_{\mathrm{eff}}=-g/3$ |
| $\tau_{\mathcal{B}}$ | bulk relaxation time; the estimate $\zeta_{\mathrm{blk}}/(\rho+p)=g/(9H)$ |
| $\rho+p$ | enthalpy density of the matter sector; zero in the dark branch |
| $Q^\nu$ | the exchange $\Gamma(\rho+p)u^\nu$, the only momentum statement on the medium side |

## Further Reading

- [Creation Pressure and the Two Branches](creation-pressure-and-the-two-branches.html), for the balance, $p_c$, the fixed point and the rejected baryon branch.
- [The Creation Tension and Its Conservation](the-creation-tension-and-its-conservation.html), for the pure tension, the work ledger and the combined sector with $\rho+p=0$.
- [Viscosity and the Rayleigh Dissipation Function](viscosity-and-the-rayleigh-dissipation-function.html), for $\sigma_{\mathrm{vsc},\imath\jmath}$ and $F_{\mathrm{rlh}}$.
- [Causal Dissipative Fluid Physics in Biquaternionic Form](causal-dissipative-fluid-physics-in-biquaternionic-form.html), for the Israel–Stewart relaxation equations and the causality bound.
- [The Local Entropy Current](the-local-entropy-current.html), for the entropy production from the bulk channel.
- [No Sound in the Water: The Negative Squared Acoustic Speed and the Three Dispersion Laws](no-sound-in-the-water-the-negative-squared-acoustic-speed-and-the-three-dispersion-laws.html), for the equation of state the coefficient is conjugate to.
- [The Covariant Continuity of the Events and the Ambiguity of the Exchange](the-covariant-continuity-of-the-events-and-the-ambiguity-of-the-exchange.html), for what the balance looks like off the background.
- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for the block this article belongs to.
