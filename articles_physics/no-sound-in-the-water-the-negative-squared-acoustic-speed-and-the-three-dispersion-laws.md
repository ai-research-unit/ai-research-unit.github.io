# __No Sound in the Water: The Negative Squared Acoustic Speed and the Three Dispersion Laws__

----> <a href="../articles_physics_simplified/no-sound-in-the-water-the-negative-squared-acoustic-speed-and-the-three-dispersion-laws_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** An ocean carries three kinds of wave: a wave of its own surface, a wave of the fluid's density (the sound), and any wave that passes through it from elsewhere. [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html) reads the expanding universe as a medium whose effective equation of state is $p=-\rho$. What wave of its own density does that medium support, and what is the acoustic speed of a fluid with $w=-1$?

**The answer, first.** None. For $p=w\rho$ with constant $w$ the adiabatic derivative is $v_{\mathrm{snd}}^{2}=\mathrm{d}p/\mathrm{d}\rho=w$, so $v_{\mathrm{snd}}^{2}=-1$: the squared acoustic speed is negative, the sound speed is imaginary, and a linearised density mode does not oscillate — it grows at a rate proportional to its wave number, at every scale. The ocean has a wave equation and no sound.

**What the article does.** It fixes the objects (§*Objects and Conventions*), proves the acoustic speed (§*The Acoustic Speed of a $p=-\rho$ Fluid*), solves the mode equation and states what the negative sign does to it (§*The Mode Equation and the Growth*), states the resulting non-hyperbolicity and its cutoff (§*The Elliptic Operator and the Cutoff*), collects the three wave types of the ocean in one table with the fourth that is absent (§*The Three Dispersion Laws*), shows that the wave energy has no term in the medium (§*The Wave Energy Has No Medium Term*), and states what a positive squared speed would mean (§*What a Positive Squared Speed Would Mean*).

## Objects and Conventions

A barotropic fluid has $p=p(\rho)$, and for constant $w$ it has $p=w\rho$. The **adiabatic acoustic speed squared** is the derivative of the pressure along a constant-entropy sequence,
$$
v_{\mathrm{snd}}^{2}=\left.\frac{\mathrm{d}p}{\mathrm{d}\rho}\right|_{s},
$$
which the corpus states and uses at the fluids of its own series, with $v_{\mathrm{snd}}$ the sound speed and $\tfrac12\rho gA^{2}$ the wave energy of an ordinary surface wave.

The effective fluid of the medium is the one whose equation of state is fixed by the fixed point of the balance: with $n\propto a^{g-3}$ and $w_{\mathrm{eff}}=-g/3$ ([Creation Pressure and the Two Branches](creation-pressure-and-the-two-branches.html)), the dark branch $g=3$ has $w_{\mathrm{eff}}=-1$. The wave number is $\nu_\Phi$ in cycles per unit length and $k=2\pi\nu_\Phi$ in radians, and the dispersion of a mode is written $\nu_{t'}^{2}(\nu_\Phi)$, with $\nu_{t'}$ the temporal wave number.

The three wave types of the ocean are: the metric's, whose wave equation is the medium-side equation ([Gravitational Waves in Biquaternionic Form](gravitational-waves-in-biquaternionic-form.html)); the excitations', whose wave equation is the Klein–Gordon equation of one element ([The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html)); and the medium's own, which is the subject of this article.

## The Acoustic Speed of a $p=-\rho$ Fluid

**Proposition (the squared acoustic speed is the parameter $w$).** For a barotropic fluid with constant $w$, the adiabatic acoustic speed squared equals the equation-of-state parameter,
$$
v_{\mathrm{snd}}^{2}=\left.\frac{\mathrm{d}p}{\mathrm{d}\rho}\right|_{s}=\frac{\mathrm{d}(w\rho)}{\mathrm{d}\rho}=w .
$$
For the effective fluid of the dark branch, $w_{\mathrm{eff}}=-1$, so
$$
\boxed{\;v_{\mathrm{snd}}^{2}=-1\;},\qquad v_{\mathrm{snd}}=\pm i .
$$

*Proof.* The derivative is direct: $p=w\rho$ with $w$ constant gives $\mathrm{d}p/\mathrm{d}\rho=w$. The value $w=-1$ is the fixed-point condition $g=3$ read as an equation of state.

**Two qualifications, stated before the proposition is used.** *First*, in the dark branch the density is constant, so $\delta\rho_d=0$: there are no perturbations of the effective fluid to propagate, and the proposition is about a barotropic family with $w=-1$ rather than about a fluctuation of a constant. The constant branch and the negative squared speed are the same sentence from two sides: a fluid that does not cluster and a fluid whose sound does not propagate. *Second*, the baryon branch is phantom, $w_{\mathrm{eff}}=-g/3\simeq-2.2$, so the squared speed is negative there too: **no branch of the corpus's own model has a positive squared acoustic speed.** That is a consequence of identifying the dark density with the creation pressure, and not a defect of the derivation.

## The Mode Equation and the Growth

A linearised density mode of the effective fluid with wave number $k$ obeys the pressure-restoring equation
$$
\delta\ddot\rho=-v_{\mathrm{snd}}^{2}k^{2}\,\delta\rho ,
$$
obtained from the linearisation of the balance with $\vec\nabla_\Phi^{2}\to-k^{2}$ and the gravitational term set aside. With $v_{\mathrm{snd}}^{2}=-1$ it becomes
$$
\delta\ddot\rho=+k^{2}\,\delta\rho ,
\qquad
\nu_{t'}^{2}(\nu_\Phi)=-\nu_\Phi^{2},
$$
with $k=2\pi\nu_\Phi$ the wave number in radians, so that the growth rate is $\lvert k\rvert=2\pi\lvert\nu_\Phi\rvert$.

**Proposition (the two roots are real).** At $v_{\mathrm{snd}}^{2}=-1$ the mode equation has the roots $\pm k$ for the growth rate, so a mode of wave number $k$ (in radians) grows as $e^{\lvert k\rvert t'}$ and does not oscillate. The frequency squared is negative for every $k$, and the growth rate is proportional to $\lvert k\rvert$ at every scale.

*Proof.* $\delta\ddot\rho=k^{2}\delta\rho$ is solved by $e^{\pm kt'}$, and $k>0$ makes the two exponents real and opposite in sign. The negative branch is a decaying mode and the positive branch a growing one; neither is an oscillation.

**The Hubble friction does not change the sign.** With the expansion's damping term present the equation reads $\delta\ddot\rho+2H\delta\dot\rho=k^{2}\delta\rho$. The friction shifts the growth rate at $k\lesssim H$ and leaves it $\lvert k\rvert$ at $k\gg H$; it never turns the growth into an oscillation, because it does not change the sign of the $k^{2}$ term. **The ocean's "sound" is therefore a growth at a rate unbounded in $\lvert k\rvert$: the shortest scale grows fastest.**

## The Elliptic Operator and the Cutoff

**Proposition (the linearised operator is elliptic).** The equation of the mode, $\partial_{t'}^{2}\delta\rho+\vec\nabla_\Phi^{2}\delta\rho=0$, has a symbol that is definite rather than of signature $(-,+,+,+)$,
$$
\partial_{t'}^{2}\,\delta\rho+\vec\nabla_\Phi^{2}\,\delta\rho=0
\quad\Longrightarrow\quad
\text{symbol}=-\bigl(\omega^{2}+k^{2}\bigr),
$$
so there is no characteristic cone, no Cauchy problem in the fluid's own variables, and no finite propagation speed.

*Proof.* The symbol of $\partial_{t'}^{2}+\vec\nabla_\Phi^{2}$ on $e^{i(\omega t'-kx)}$ is $-(\omega^{2}+k^{2})$, a definite quadratic form; a hyperbolic operator requires an indefinite one, with one sign distinct from the rest.

**What the ellipticity does and does not say.** It is not a Lorentz violation: $v_{\mathrm{snd}}^{2}=-1$ is a rest-frame scalar and the equation is written in the corpus's own letters. What fails is the **closure** of the effective description: a definite symbol means the initial-value problem is not posed by the fluid alone, and the growth rate $\lvert k\rvert$ means the description needs a cutoff — the only cutoff on offer is the grain at $l_P$. In the dark branch the equation is vacuous, since $\delta\rho_d=0$; the statement bites only in the baryon branch, which is rejected. So the corpus's effective fluid is not a complete relativistic system, and its closure is the grain.

## The Three Dispersion Laws

Collected, the ocean's waves:

| mode | wave equation | dispersion | speed | status |
|---|---|---|---|---|
| the metric's | $\Box_\Phi\bar h_{\imath\jmath}=0$ | $\lvert\nu_{t'}\rvert=\lvert\nu_\Phi\rvert$ | $1$, no dispersion | the corpus's |
| the excitations' | $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$ | $\nu_{t'}^{2}=\nu_\Phi^{2}+\nu_m^{2}$ | group speed $\nu_\Phi/\sqrt{\nu_\Phi^{2}+\nu_m^{2}}<1$, dispersive at $\nu_\Phi\simeq m$ | the corpus's |
| the medium's own | $\partial_{t'}^{2}\delta\rho+\vec\nabla_\Phi^{2}\delta\rho=0$ | $\nu_{t'}^{2}=-\nu_\Phi^{2}$ | growth rate $\lvert k\rvert=2\pi\lvert\nu_\Phi\rvert$, no wave | this article |
| surface waves | — | — | — | absent: the medium has no boundary |

**No free surface.** A surface wave needs a boundary between two media. The corpus's grain is defined on every cell, the medium side has no singular set, and there is no second medium: the nearest object to a mean depth is the scale factor $a(t)$ and the nearest thing to a tide is $H=\dot a/a$. There is no surface wave because there is no surface.

**The three laws are ordered by their speeds.** The metric's mode travels at $1$ with no dispersion; the excitations' is dispersive and slower, its group speed $v_g=\nu_\Phi/\sqrt{\nu_\Phi^{2}+\nu_m^{2}}$ falling below $1$ at $\nu_\Phi\lesssim m$; the medium's own mode does not travel at all. In the corpus's hierarchy the metric's wave is the fastest, the excitation's is a massive wave of an element, and the "sound" of the medium is neither.

## The Wave Energy Has No Medium Term

In the Atlantic the energy of a wave on the surface is quadratic in the amplitude and proportional to the water's density, $\tfrac12\rho_{\mathrm{mass}}gA^{2}$. Here the medium's own rest-frame energy density is zero — the pure tension has $\rho_T=0$ and $p_T=-\rho_d$ ([The Creation Tension and Its Conservation](the-creation-tension-and-its-conservation.html)) — and its boosted density is negative, $T'_{00}=-\gamma^{2}v^{2}\rho_d<0$.

**Corollary (no quadratic medium term).** A quadratic wave-energy density proportional to the medium's density is absent, because that density is zero in the rest frame and negative in every other. The only quadratic energies the ocean has are the excitations' (a stress of the field) and the metric wave's own (quadratic in $\bar h_{\imath\jmath}$). **The ocean cannot store wave energy in its medium; it stores it in its drops.**

## What a Positive Squared Speed Would Mean

$v_{\mathrm{snd}}^{2}=-1$ is exact under the identification $\Lambda\leftrightarrow-p_c$ and the fixed point $g=3$. A model with a different dark sector — a potential, a scalar field, a modified expansion history — would have a different acoustic speed, and any positive $v_{\mathrm{snd}}^{2}$ would be a refutation of the identification at this level: a positive squared speed is a pressure that resists compression, and $p=-\rho$ with the creation pressure does not resist it. The statement therefore discriminates between the corpus's identification and any other dark sector, and the corpus's background statement stays the honest one: the dark branch is not distinguished from $\Lambda$CDM.

## Checks

1. **The derivative.** For $p=-\rho$ the derivative is $v_{\mathrm{snd}}^{2}=-1$ exactly; for $p=w\rho$ it is $w$.
2. **The roots.** $\delta\ddot\rho=k^{2}\delta\rho$ has the roots $\pm k$: for $k=0.1,1,7$ (radians) the frequency squared is $\omega^{2}=-0.01,-1,-49$, the roots are real, $\pm0.1,\pm1,\pm7$, and $\nu_{t'}^{2}=\omega^{2}/(2\pi)^{2}=-\nu_\Phi^{2}$ with $\nu_\Phi=k/(2\pi)$.
3. **The symbol.** The symbol of $\partial_{t'}^{2}+\vec\nabla_\Phi^{2}$ is $-(\omega^{2}+k^{2})$: definite, hence elliptic; a hyperbolic operator's symbol would be indefinite.
4. **The two other waves, for contrast.** The Klein–Gordon dispersion $\nu_{t'}^{2}=\nu_\Phi^{2}+\nu_m^{2}$ was verified at $(\nu_\Phi,\nu_m)=(0.3,1),(5,0.2),(10,3)$ with residual of $\nu_\Phi^{2}+\nu_m^{2}-\nu_{t'}^{2}$ below $1.5\times10^{-14}$ (relative $1.5\times10^{-16}$) and group speeds $\nu_\Phi/\sqrt{\nu_\Phi^{2}+\nu_m^{2}}=0.287,0.999,0.958$; the metric's dispersion is $\lvert\nu_{t'}\rvert=\lvert\nu_\Phi\rvert$, speed $1$.

Of the three wave types the excitation's is the probability fluid's field equation, (O6); the medium's effective fluid has no wave, and the water's own wave equation is the one the ocean lacks.

**The probability fluid and the excitation content.** The probability fluid of the fluid corpus is the polar reading of one element of $\mathbb B$ at each event, a function of its eight real data alone, and it carries no equation of its own. This block labels that element the **excitation content**: its equation is the excitation layer, (O6), $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$, with the polar word, the pair and $\digamma_{\mathrm{qnt}}$, recorded as the corpus's and imported ([The Equations of the Particle Ocean](the-equations-of-the-particle-ocean-an-ocean-with-a-tide-and-no-water.html), [The Drops and the Water](the-drops-and-the-water-the-excitation-layer-the-two-wave-speeds-and-the-selection-gap-in-equation-language.html)). So **the probability fluid describes the excitation content on the medium, and is not the medium**: the medium's only wave equation is the metric's, (O5), the water's own wave equation is the one the ocean lacks, and identity is refused on five counts — carrier, variables, frame, domain, order ([The Spacetime Medium and the Probability Fluid](the-spacetime-medium-and-the-probability-fluid-constitutive-response-constituent-substance-and-the-excitation-content.html)). The relation is a labelling and not a derivation: no source $T_{\imath\jmath}$ from the excitations' stress in (O5), no coefficient from the grain in (O6), the sectors coupling only through the Lorentz rotor conjugation — the two absences being the selection gap written as equations. It gives no Born weight, no frequency and no stochastic law ([Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), §*The Excitation Content and the Probability Fluid*).

## Summary

- The adiabatic acoustic speed squared of a barotropic fluid is its $w$; for the dark branch's effective fluid $w=-1$, so $v_{\mathrm{snd}}^{2}=-1$ and the sound speed is imaginary.
- The linearised mode equation $\delta\ddot\rho=-v_{\mathrm{snd}}^{2}k^{2}\delta\rho$ becomes the growth equation $\delta\ddot\rho=k^{2}\delta\rho$: the roots are real, $\pm k$, and the mode grows at a rate $\lvert k\rvert$ at every scale; no mode oscillates.
- The linearised operator is elliptic — definite symbol, no characteristic cone, no Cauchy problem — so the effective fluid is not a closed relativistic system; the cutoff it needs is the grain at $l_P$, and in the dark branch the equation is vacuous because $\delta\rho_d=0$.
- The ocean has three wave types — the metric's (speed $1$, no dispersion), the excitations' (dispersive, group speed $<1$), and the medium's own (a growth, not a wave) — and no surface wave, because there is no surface.
- The wave energy has no term in the medium, whose rest-frame density is zero: the ocean stores wave energy in its drops.
- **The failure case.** The "sound" is a growth unbounded in wave number; no branch has a positive squared acoustic speed; and the absence of one is a consequence of the identification, not a gap that a better derivation could fill. A positive squared speed would refute the identification.

## Summary of Notation

| symbol | reading |
|---|---|
| $w$, $w_{\mathrm{eff}}$ | equation-of-state parameter; $w_{\mathrm{eff}}=-g/3$, $-1$ in the dark branch |
| $v_{\mathrm{snd}}$ | acoustic speed; $v_{\mathrm{snd}}^{2}=w=-1$ |
| $\nu_\Phi$, $k$ | spatial wave number in cycles and in radians, $k=2\pi\nu_\Phi$ |
| $\nu_{t'}$, $\nu_m$, $\omega$ | temporal wave number; mass wave number $\nu_m=m$; $\omega=2\pi\nu_{t'}$ in radians |
| $\delta\rho$ | linearised density perturbation of the effective fluid |
| $g$ | $g=\Gamma/H$; fixed point $g=3$, baryon branch $g\simeq6.6$ |
| $\rho_T$, $p_T$ | tension rest-frame density, zero; tension pressure $-\rho_d$ |
| $l_P$ | the grain's minimum edge; the only cutoff on offer |
| $a$, $H$ | scale factor and expansion rate, the nearest thing to a depth and a tide |

## Further Reading

- [The Creation Pressure as a Bulk Viscosity: The Coefficient, the Dissipation Function, and the Relaxation Time](the-creation-pressure-as-a-bulk-viscosity-the-coefficient-the-dissipation-function-and-the-relaxation-time.html), for the dissipation of the same effective fluid.
- [Creation Pressure and the Two Branches](creation-pressure-and-the-two-branches.html), for the fixed point, $w_{\mathrm{eff}}=-g/3$, the dark branch and the rejected baryon branch.
- [The Creation Tension and Its Conservation](the-creation-tension-and-its-conservation.html), for $\rho_T=0$, the boost that makes the tension's density negative, and the combined sector.
- [Gravitational Waves in Biquaternionic Form](gravitational-waves-in-biquaternionic-form.html), for the metric's wave, its speed read from the null cone and the quadrupole flux.
- [The Spin-Zero Fluid](the-spin-zero-fluid.html), for the mass shell with the quantum potential of the excitation layer.
- [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html), for the excitation's dispersion and the pair.
- [Causal Dissipative Fluid Physics in Biquaternionic Form](causal-dissipative-fluid-physics-in-biquaternionic-form.html), for the front speeds of a causal fluid and the bound they impose.
- [The Equations of the Particle Ocean: An Ocean With a Tide and No Water](the-equations-of-the-particle-ocean-an-ocean-with-a-tide-and-no-water.html), for the map of the block this article belongs to.
