# __What the Ocean Conserves: Two Continuities, the Winding, and the Absent Wave Action__

----> <a href="../articles_physics_simplified/what-the-ocean-conserves-two-continuities-the-winding-and-the-absent-wave-action_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** An ordinary ocean conserves its water and its wave action. [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html) states that the event count is not conserved — the growth of $N$ at rate $\Gamma$ is the hypothesis — and that the medium's rest-frame energy density is zero. What, then, does the ocean conserve, what does it not, and what plays the part of wave action for each of its waves?

**The answer, first.** The **total** stress-energy is conserved, with the two sectors exchanging $\pm Q^\nu$; the **excitation layer's** current is conserved, for one element; the **excitation count** is not — that non-conservation is the hypothesis; the **winding about a nodal line** is the one quantised excitation-like number the medium's own vocabulary supplies; and of the ocean's three wave types, two carry standard quadratic fluxes and the third carries none, because there is no water wave.

**What the article does.** It fixes the objects (§*Objects and Conventions*), lays out the conservation ledger (§*The Conservation Ledger*), separates the two continuities that must not be conflated (§*The Two Continuities*), states the per-event ledger and the swept volume (§*The Per-Event Ledger*), states the entropy production and its vanishing (§*The Entropy*), treats the winding (§*The Winding*), collects the wave actions (§*Wave Action for the Two Real Waves, and None for the Water*), and shows the covariant dark-branch statement (§*The Dark Branch Is Exactly the Vacuum*).

## Objects and Conventions

The matter sector has $(\rho,p)$ and enthalpy density $\rho+p$; the creation sector has $T^{\mathrm{create}}_{\mu\nu}$ with $(\rho_T,p_T)$; the total is their sum, conserved, $\nabla_\mu T^{\mu\nu}_{\mathrm{tot}}=0$, with $\nabla_\mu T^{\mu\nu}_m=Q^\nu$ and $\nabla_\mu T^{\mu\nu}_{\mathrm{create}}=-Q^\nu$, $Q^\nu=\Gamma(\rho+p)u^\nu$ on the background ([The Creation Tension and Its Conservation](the-creation-tension-and-its-conservation.html)).

The excitation layer is one element $\tilde\Xi\in\mathbb{B}$ per event; its polar word is $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, its densities are $\rho_{\mathrm{num}}=\varrho^{2}$ (marker) and $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$ (conserved charge), and its current is the Klein–Gordon current
$$
\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi=i\bigl(\tilde\Xi\tilde\Xi^{*}\bigr)^{\natural} ,
$$
whose charge density is $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$ ([The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html)). The velocity of the flow is $\vec v=\vec j/\rho_P$ with $\rho_P=\lvert\rho_{\mathrm{chg}}\rvert$.

The winding about a nodal line is $\oint\tilde V_{\Phi}\cdot\mathrm{d}\vec l=n/\nu_m=n/m$, $n\in\mathbb{Z}$, the circulation of the flow variable $\tilde V_{\Phi}$ (the three-velocity integral is $\oint\vec v\cdot\mathrm{d}\vec l=n/(m\gamma)$, quantised only where $\gamma$ is constant on the loop) ([The Nodal Set and Quantized Circulation](the-nodal-set-and-quantized-circulation.html)), and the entropy current $s_{\mathrm{ent}}\gamma(e_t+\vec v)$ obeys $\nabla_\mu s^\mu=\sigma_{\mathrm{ent}}\ge0$ with the production a sum of squares of the shear, bulk and heat channels ([The Local Entropy Current](the-local-entropy-current.html)).

## The Conservation Ledger

| quantity | equation | what happens to it | status |
|---|---|---|---|
| total stress-energy | $\nabla_\mu T^{\mu\nu}_{\mathrm{tot}}=0$ | conserved; the sectors exchange $\pm Q^\nu$ | the corpus's |
| the exchange | $Q^\nu=\Gamma(\rho+p)u^\nu$ | a transfer, not a creation of net energy | the corpus's on the background; open off it |
| per-event work | $E_P+W_T=0$ | the expansion's work on the tension is the excitation's energy | the corpus's |
| the excitation count | $\dot N/N=\Gamma$ | **not** conserved: this is the hypothesis | the corpus's definition of $\Gamma$ |
| the grain's cell count | — | not defined: no particle–cell number and no cell lattice | the corpus's |
| the winding | $\oint\tilde V_{\Phi}\cdot\mathrm{d}\vec l=n/\nu_m=n/m$ | conserved and quantised while the node exists | the corpus's, exact in the scalar sector |
| the entropy | $\nabla_\mu s^\mu=\sigma_{\mathrm{ent}}\ge0$ | production zero in the dark branch ($\zeta_{\mathrm{blk}}=0$) | the corpus's |
| the element's current | $\nabla_\mu(\rho_{\mathrm{num}}V^\mu)=0$ | conserved for one element | the corpus's |

**What is not on the ledger.** A "water count": the medium has no particle number. The grain's cell count is not defined, and no conservation law for a cell lattice exists. Nothing in the table is a conserved charge of the medium itself except the total stress-energy.

## The Two Continuities

**Proposition (the two continuities are about different objects and must not be conflated).** The excitation layer's continuity, the divergence of the current $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$ whose temporal slot is the charge density $\rho_{\mathrm{chg}}$,
$$
\nabla_\mu\bigl(\rho_{\mathrm{num}}V^\mu\bigr)=0 ,
$$
is the Klein–Gordon current of **one element**, conserved because the layer is first-quantised. The event count's continuity,
$$
\nabla_\mu\bigl(nu^\mu\bigr)=\Gamma n ,
$$
is about a **population of events** and has a source. The first is a conservation law; the second is the theory's hypothesis.

*Proof.* The first is the divergence of $\tilde J_\Phi$ for a solution of $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$, whose charge is conserved by the equation: its temporal slot is $\rho_{\mathrm{num}}V^0=\gamma\rho_{\mathrm{num}}=\rho_{\mathrm{chg}}$ and its spatial slot is $\vec j=\rho_{\mathrm{num}}\vec V=\rho_P\vec v$, so it is the corpus's $\partial_{t'}\rho_P+\vec\nabla_\Phi\cdot(\rho_P\vec v)=0$; the second is the definition of $\Gamma$ rearranged ([The Covariant Continuity of the Events and the Ambiguity of the Exchange](the-covariant-continuity-of-the-events-and-the-ambiguity-of-the-exchange.html)).

**What plays the part of "the water is conserved" here.** Neither: the element's current is the nearest thing, and it belongs to the drop and not to the water. The corpus's sentence that the ocean hypothesises creation is exactly the statement that the second continuity has a source; the first has none and never did.

## The Per-Event Ledger

**The identity.** $E_P+W_T=0$: the expansion does work $-p_T\,\mathrm{d}V=E_P$ on the tension, and the tension hands it to the excitation, whose energy is then $E_P$. The tension's signed contribution is $W_T=-E_P$.

**Proposition (the swept volume of one dark event).** For a pure dark event with $E_P=1$ (Planck units) and $\rho_d\simeq1.1\times10^{-122}$,
$$
\mathrm{d}V=\frac{E_P}{\rho_d}=\frac{1}{\rho_d}=9.1\times10^{121}\,l_P^{3} ,
$$
a cube of side $4.5\times10^{40}\,l_P$: the number is the dimensionless side in the Original Planck Units, and no conversion to another unit is made.

*Proof.* The work of the tension is $-\int p_T\,\mathrm{d}V=\rho_d\,\mathrm{d}V$ for $p_T=-\rho_d$; setting it equal to $E_P=1$ gives $\mathrm{d}V=1/\rho_d$; the cube root is $(1/\rho_d)^{1/3}=4.5\times10^{40}$ in units of $l_P$.

**What the number is and is not.** It is the linear size of the volume one dark event sweeps, $4.5\times10^{40}\,l_P$ — a statement of the model's scale, not a prediction: the identification that fixes $E_P$ in Planck units is the corpus's ($E_P=1$ in the Original Planck Units where $h=1$), and the density's value carries a convention flag (the note on the value is in [the ledger](the-equations-of-the-particle-ocean-the-status-ledger.html)). The statement is the corpus's $n\propto a^{0}$, $N\propto a^{3}$ read per event.

**The count's growth.** $\dot N/N=\Gamma$ with $\Gamma=3H$ gives $N\propto a^{3}$: the count per proper volume is constant and the count per comoving volume grows — the two are the same statement, since $n=N/a^{3}$ is constant.

## The Entropy

**Proposition (the entropy production is a sum of squares and vanishes in the dark branch).** The entropy production is
$$
\sigma_{\mathrm{ent}}=\frac{1}{T}\Bigl(\zeta_{\mathrm{blk}}\,\theta^{2}+2\digamma_{\mathrm{vis}}\,\sigma_{\mathrm{sh},\imath\jmath}\sigma_{\mathrm{sh},\imath\jmath}+\kappa_{\mathrm{th}}\,\partial_\imath T\,\partial_\imath T\Bigr)\ge0 ,
$$
non-negative for positive coefficients; on the homogeneous background the shear and heat channels vanish and the bulk channel is $\zeta_{\mathrm{blk}}\theta^{2}/T$. In the dark branch $\zeta_{\mathrm{blk}}=0$, so the bulk production vanishes and the entropy current is divergence-free on the background.

*Proof.* The production is the corpus's sum of squares ([The Local Entropy Current](the-local-entropy-current.html)); the shear term vanishes with the traceless part of $S_{\imath\jmath}$, and the heat term with the vanishing gradient of $T$ ([The Creation Pressure as a Bulk Viscosity](the-creation-pressure-as-a-bulk-viscosity-the-coefficient-the-dissipation-function-and-the-relaxation-time.html)), and $\zeta_{\mathrm{blk}}=(\rho+p)\Gamma/(9H^{2})=0$ when $\rho+p=0$.

**What the vanishing means.** The dark branch is the fixed point where the creation exactly replaces the dilution; there the balance's source is zero ($p_c=0$) and so is the dissipation, and no entropy is produced by the bulk channel. **The medium's creation is not an irreversible process in the branch the model lives in** — a statement the corpus can make because the coefficient is proportional to the enthalpy.

## The Winding

**Proposition (the winding is conserved and quantised while the node exists).** For the phase of the scalar fluid about a nodal line,
$$
\oint\tilde V_{\Phi}\cdot\mathrm{d}\vec l=\frac{1}{2\pi\nu_m}\oint\vec\nabla_\Phi\theta_{\mathrm{pha}}\cdot\mathrm{d}\vec l=\frac{n}{\nu_m}=\frac{n}{m},\qquad n\in\mathbb{Z},
$$
and the integer $n$ cannot change while the node exists.

*Proof.* The circulation of the flow variable is $\oint\tilde V_{\Phi}\cdot\mathrm{d}\vec l=\oint\vec\nabla_\Phi S_{\tilde\Xi}\cdot\mathrm{d}\vec l/m$, and $\vec\nabla_\Phi S_{\tilde\Xi}=\vec\nabla_\Phi\theta_{\mathrm{pha}}/(2\pi)$; single-valuedness of $e^{i\theta_{\mathrm{pha}}}$ makes the phase integral $2\pi n$, and $\nu_m=m$ in the Original Planck Units. Continuity of the flow in time cannot change an integer except by the node's disappearing. The corpus proves the statement exactly in the scalar sector. The three-velocity integral is a different object, $\oint\vec v\cdot\mathrm{d}\vec l=n/(m\gamma)$, quantised only where $\gamma$ is constant on the loop.

**Why it is the ocean's one number.** It is the only conserved, quantised, excitation-like quantity the medium's own vocabulary supplies without a rate: it is topological, so it survives the absence of a Lagrangian on the grain. It is not a water count and not a cell count; the corpus's own word for it is the topological charge.

## Wave Action for the Two Real Waves, and None for the Water

| the wave | its conserved quantity | status |
|---|---|---|
| the metric's | the standard quadratic flux: the radiated power quadratic in the third derivative of the traceless quadrupole moment, $P=\tfrac15\bigl\langle\bigl(\mathrm{d}^{3}\mathcal{Q}_{\imath\jmath}/\mathrm{d}r'^{3}_{t}\bigr)^{2}\bigr\rangle$ | the corpus's ([Gravitational Waves in Biquaternionic Form](gravitational-waves-in-biquaternionic-form.html)) |
| the excitations' | the Klein–Gordon current of the element, $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi=i(\tilde\Xi\tilde\Xi^{*})^{\natural}$, with charge density $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$ | the corpus's ([The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html)) |
| the water's | none, because there is no water wave; the nearest exact number is the winding $\oint\tilde V_{\Phi}\cdot\mathrm{d}\vec l=n/m$ | the corpus's, exact in the scalar sector |

**Why the water has no wave action.** A wave of the medium would need a wave equation for the medium's own variables; the medium's own mode is the growth of [No Sound in the Water](no-sound-in-the-water-the-negative-squared-acoustic-speed-and-the-three-dispersion-laws.html), which carries no conserved flux because it is not a wave. The metric's wave passes through the medium and is a wave of the metric; the excitation's wave is a wave of one element. So **the ocean's two real waves are standard, and the only excitation-like conserved number its medium's vocabulary supplies without a rate is the winding.**

## The Dark Branch Is Exactly the Vacuum

**Proposition.** In the dark branch $Q^\nu=\Gamma(\rho+p)u^\nu=0$ with $\rho+p=0$; then $\nabla_\mu T^{\mu\nu}_{\mathrm{tot}}=0$ with $T^{\mu\nu}_{\mathrm{tot}}=-\rho_d g^{\mu\nu}$ gives
$$
\partial^\nu\rho_d=0 ,
$$
so $\rho_d$ is uniform and the stress is $\Lambda g^{\mu\nu}$ covariantly: **the dark branch conserves its total stress-energy exactly and equals the relativistic vacuum**, with no frame picked out.

*Proof.* The divergence of $-\rho_d g^{\mu\nu}$ is $-\partial^\nu\rho_d$; the total stress-energy is conserved, so the gradient vanishes.

**What it does not give.** The proposition does not derive $\Lambda$: the identification $\rho_d=\Lambda/(8\pi)$ is an ansatz, and the statement is that the identified stress is exactly $\Lambda$'s, not that $\Lambda$ is derived.

## Checks

1. **The two continuities.** The element's current is conserved ($\nabla_\mu(\rho_{\mathrm{num}}V^\mu)=0$) while the count grows ($\nabla_\mu(nu^\mu)=\Gamma n$); no datum equates $\rho_{\mathrm{chg}}$ with $n$.
2. **The swept volume.** With $\rho_d=1.1\times10^{-122}$: $\mathrm{d}V=1/\rho_d=9.1\times10^{121}\,l_P^{3}$; the cube root is the dimensionless side $4.5\times10^{40}$, i.e. $4.5\times10^{40}\,l_P$.
3. **The count.** With $\Gamma=3H$ and $n$ constant: $\dot N/N=3H$, $N\propto a^{3}$.
4. **The bulk production.** $\zeta_{\mathrm{blk}}\theta^{2}=(\rho+p)\Gamma$ on the background ([The Creation Pressure as a Bulk Viscosity](the-creation-pressure-as-a-bulk-viscosity-the-coefficient-the-dissipation-function-and-the-relaxation-time.html)); $\rho+p=0$ makes it zero.
5. **The vacuum.** $\nabla_\mu(-\rho_d g^{\mu\nu})=-\partial^\nu\rho_d=0$: the stress is $\Lambda g^{\mu\nu}$ with $\rho_d$ uniform.

## What This Article Does Not Claim

- It does not supply a water count, a cell count or a water wave action: none exists in the corpus.
- It does not claim the winding is a quantum number of the medium: it is a topological charge of the scalar fluid, exact in the scalar sector.
- It does not derive $\Lambda$: the identification is an ansatz, and the proposition is that the identified stress is exactly $\Lambda$'s.
- It does not treat the entropy production beyond the bulk channel: the shear, heat and quantum channels are the corpus's own and are not re-derived here.

The continuity that is conserved for one element is the excitation layer's — the same equation the fluid series writes as the probability fluid's continuity of $\rho_{\mathrm{chg}}$; the medium's continuity carries the source.

**The probability fluid and the excitation content.** The probability fluid of the fluid corpus is the polar reading of one element of $\mathbb B$ at each event, a function of its eight real data alone, and it carries no equation of its own. This block labels that element the **excitation content**: its equation is the excitation layer, (O6), $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$, with the polar word, the pair and $\digamma_{\mathrm{qnt}}$, recorded as the corpus's and imported ([The Equations of the Particle Ocean](the-equations-of-the-particle-ocean-an-ocean-with-a-tide-and-no-water.html), [The Drops and the Water](the-drops-and-the-water-the-excitation-layer-the-two-wave-speeds-and-the-selection-gap-in-equation-language.html)). So **the probability fluid describes the excitation content on the medium, and is not the medium**: the medium's only wave equation is the metric's, (O5), the water's own wave equation is the one the ocean lacks, and identity is refused on five counts — carrier, variables, frame, domain, order ([The Spacetime Medium and the Probability Fluid](the-spacetime-medium-and-the-probability-fluid-constitutive-response-constituent-substance-and-the-excitation-content.html)). The relation is a labelling and not a derivation: no source $T_{\imath\jmath}$ from the excitations' stress in (O5), no coefficient from the grain in (O6), the sectors coupling only through the Lorentz rotor conjugation — the two absences being the selection gap written as equations. It gives no Born weight, no frequency and no stochastic law ([Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), §*The Excitation Content and the Probability Fluid*).

## Summary

- The ocean conserves its total stress-energy, with the sectors exchanging $\pm Q^\nu$; it does not conserve the excitation count — the source in the continuity is the hypothesis.
- Two continuities must not be conflated: $\nabla_\mu(\rho_{\mathrm{num}}V^\mu)=0$ for one element (conserved, first-quantised) and $\nabla_\mu(nu^\mu)=\Gamma n$ for the population (sourced).
- Per event, $E_P+W_T=0$: the expansion's work on the tension is the excitation's energy; for a dark event with $E_P=1$ the swept volume is $1/\rho_d=9.1\times10^{121}\,l_P^{3}$, a cube of side $4.5\times10^{40}\,l_P$.
- The entropy production is a sum of squares; the bulk term $\zeta_{\mathrm{blk}}\theta^{2}=(\rho+p)\Gamma$ vanishes in the dark branch, so the creation there is not an irreversible process.
- The winding $\oint\tilde V_{\Phi}\cdot\mathrm{d}\vec l=n/\nu_m=n/m$ is the one conserved, quantised, excitation-like number the medium's vocabulary supplies without a rate.
- The ocean's two real waves carry standard conserved fluxes — the metric's quadrupole flux and the excitation's Klein–Gordon current — and the water carries none: there is no water wave.
- **The failure case.** There is no water count, no cell count and no water wave action; the only conserved number of the medium's own is topological; and the dark branch's conservation is exactly $\Lambda$'s, an identification and not a derivation.

## Summary of Notation

| symbol | reading |
|---|---|
| $n$, $N$, $\Gamma$ | excitation density, count in a comoving volume, rate $\dot N/N$ |
| $Q^\nu$ | the exchange $\Gamma(\rho+p)u^\nu$, zero in the dark branch |
| $E_P$, $W_T$, $\mathrm{d}V$ | excitation energy; work of the tension; swept volume per event |
| $\rho_{\mathrm{num}}$, $\rho_{\mathrm{chg}}$, $\rho_P$ | marker density $\varrho^{2}$; conserved charge density $\gamma\rho_{\mathrm{num}}$; $\lvert\rho_{\mathrm{chg}}\rvert$ |
| $\tilde J_\Phi$ | the Klein–Gordon current $i(\tilde\Xi\tilde\Xi^{*})^{\natural}$ |
| $\vec v$ | the flow velocity $\vec j/\rho_P$ |
| $n$ (winding) | the integer degree of the phase map, $\oint\tilde V_{\Phi}\cdot\mathrm{d}\vec l=n/m$ |
| $s_{\mathrm{ent}}$, $\sigma_{\mathrm{ent}}$ | proper entropy density; the production, $\ge0$ |
| $\zeta_{\mathrm{blk}}$, $\theta$ | bulk viscosity; expansion scalar $3H$ |
| $\mathcal{Q}_{\imath\jmath}$, $P$ | traceless quadrupole moment; radiated power of the metric wave |
| $\rho_d$, $\Lambda$ | dark density, $\rho_d=\Lambda/(8\pi)$; the vacuum stress $\Lambda g^{\mu\nu}$ |

## Further Reading

- [The Creation Tension and Its Conservation](the-creation-tension-and-its-conservation.html), for the total conservation, the exchange, the work ledger and the combined sector.
- [The Covariant Continuity of the Events and the Ambiguity of the Exchange](the-covariant-continuity-of-the-events-and-the-ambiguity-of-the-exchange.html), for the continuity written covariantly.
- [The Local Entropy Current](the-local-entropy-current.html), for the production and its sign conditions.
- [The Nodal Set and Quantized Circulation](the-nodal-set-and-quantized-circulation.html), for the winding and the topological charge.
- [Gravitational Waves in Biquaternionic Form](gravitational-waves-in-biquaternionic-form.html), for the quadrupole flux of the metric's wave.
- [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html), for the current $\tilde J_\Phi$ and the density $\rho_{\mathrm{chg}}$.
- [No Sound in the Water: The Negative Squared Acoustic Speed and the Three Dispersion Laws](no-sound-in-the-water-the-negative-squared-acoustic-speed-and-the-three-dispersion-laws.html), for the absent water wave.
- [The Equations of the Particle Ocean: The Status Ledger](the-equations-of-the-particle-ocean-the-status-ledger.html), for the status of each statement in the ledger.
