# __Causal Dissipative Fluid Physics in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/causal-dissipative-fluid-physics-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The first-order theory of the entropy-current article is not a theory of anything that propagates — its three flux relations make the equations parabolic, so a signal travels unboundedly fast and the equilibrium is unstable against short wavelengths — and the repair is Israel–Stewart's three relaxation equations, which replace three algebraic relations and change nothing else: the conservation laws, the equation of state and the entropy current are untouched.

## The Load-Bearing Ideas

### 1. The failure: parabolic, hence acausal, and unstable

A first-order theory relates each flux to the gradient at the same instant, and the resulting equation is parabolic. For heat conduction $q_{\imath}=-\kappa_{\mathrm{th}}\partial_{\imath}T$ ($q_{\imath}$ the heat flux, $\kappa_{\mathrm{th}}$ the thermal conductivity, $T$ the temperature) with energy conservation gives

$$
\partial_tT=\frac{\kappa_{\mathrm{th}}}{c_V}\partial_{\imath}\partial_{\imath}T,
$$

the diffusion equation ($c_V$ the heat capacity per unit volume), whose solutions spread a disturbance over all space in any non-zero time — not wrong for slow variations, wrong as a description of a propagation, because a diffusion equation has no front. A localized disturbance has, at any $t>0$, a non-zero value at every point, so the theory permits a signal at unbounded speed, contradicting the light cone of the metric $\delta_{\imath\jmath}$ — and this is visible in the equation, not a matter of interpretation. The shear channel is parabolic for the same reason ($\pi_{k\jmath}=-2\digamma_{\mathrm{vis}}\sigma_{\mathrm{sh},k\jmath}$ with momentum conservation; $\pi_{k\jmath}$ the shear stress, $\digamma_{\mathrm{vis}}$ the shear viscosity, $\sigma_{\mathrm{sh},k\jmath}$ the shear), and the bulk channel too — three channels, one defect.

The instability is not merely the acausality in another guise: a linearized analysis of the full first-order system gives modes with unbounded growth rate — the shortest wavelengths grow fastest, so the equilibrium is not a stable solution of the theory at all. The mechanism in one line: the equations' symbol has no bound, so a mode of wave number $k$ has a growth rate proportional to $k$, and no care with the equilibrium removes it. What survives: the earlier articles' equation of state, entropy current and production remain true of the equilibrium and of slow departures; what fails is the claim to describe arbitrary departures — and the relaxation equations are what restore that claim.

### 2. The three relaxation equations, and the singular limit

$$
\tau_{\mathcal{B}}\frac{d\mathcal{B}}{d\tau}+\mathcal{B}=-\zeta_{\mathrm{blk}}\theta,\qquad \tau_{\pi}\frac{d\pi_{k\jmath}}{d\tau}+\pi_{k\jmath}=-2\digamma_{\mathrm{vis}}\sigma_{\mathrm{sh},k\jmath},\qquad \tau_{q}\frac{dq_{\imath}}{d\tau}+q_{\imath}=-\kappa_{\mathrm{th}}\partial_{\imath}T,
$$

for the bulk stress $\mathcal{B}$, the shear $\pi_{k\jmath}$ and the heat flux $q_{\imath}$, with $\tau$ the proper time along the flow, every index low, and $\tau_{\mathcal{B}},\tau_{\pi},\tau_{q}$ the three relaxation times as new transport coefficients. The derivative is the comoving one, $d/d\tau=v_{\Phi,\imath}\partial_{\imath}$ in components — no conversion factor, because a velocity times a gradient is already a rate: $v_{\Phi,t}\partial_t=i\gamma(-i\partial/\partial r'_t)=\gamma\,\partial/\partial r'_t$ with the spatial part gives $\gamma(\partial/\partial r'_t+\vec v\cdot\vec\nabla_\Phi)=\gamma\,d/dt$, which is $d/d\tau$. A reader who inserts a conversion here finds the relaxation times off by that factor against the front speeds, which are built from $\sqrt{D_{\mathrm{th}}/\tau_q}$.

The relaxation time is a transport coefficient of the same standing as the viscosity, and the second law constrains it: the production's new terms are quadratic in the fluxes and divided by the relaxation times, so positive production requires positive relaxation times as well as positive coefficients. As $\tau_{\mathcal{B}},\tau_{\pi},\tau_{q}\to0$ the inertial terms vanish and the first-order relations return, acausality and instability included: the first-order theory is the *singular* limit of the causal one, and the singularity is the loss of the highest derivative.

### 3. What changes, and what does not

Changes — the number of coefficients: six where the first-order theory has three (the three coefficients and their three relaxation times); a model with fewer is first-order in disguise. Changes — the order of the equations: second order in time for the fluxes, so initial data for the fluxes is needed and not only for the conserved densities — the price of causality, and not optional: a hyperbolic system needs more data than a parabolic one. Does not change — the conservation laws (the energy-momentum element's conservation is the same display): the relaxation equations modify the constitutive relations, not the conservation laws. Does not change — the equation of state ($p_{\mathrm{eff}}=p_{\mathrm{th}}+p_{\mathrm{qnt}}$ stands; relaxation affects how fast the pressure reaches its value, not what the value is). Does not change — the entropy current's form, $\tilde J_{\Phi,\mathrm{ent}}=s_{\mathrm{ent}}\gamma(e_t+\vec v)$ ($s_{\mathrm{ent}}$ the entropy density, $\tanh\theta_{\mathrm{rap}}=\vec v$), with the production gaining the relaxation terms; the current is Hermitian before and after, which is why the positivity section writes no new declaration.

### 4. The relaxation time against the fluid scale, and what it is not

A relaxation time is a microscopic time, and the theory is fluid-physical only while it is short against the macroscopic time:

$$
\mathrm{Kn}_{\tau}=\frac{\tau_q}{L},
$$

the ratio of the relaxation time to the light-crossing time of the system's size $L$ — the Knudsen number of the causal theory; the expansion is in this ratio, so the relaxation equation is a controlled correction while $\mathrm{Kn}_\tau\ll1$ and an uncontrolled model when it is not. Numbers, so the statement has a scale: for $\tau_q=2.468\times10^{19}$ and $L=2.468\times10^{20}$ the ratio is $0.1$ — a tenth of the crossing time, reasonable; for $L=4.937\times10^{19}$ it is $0.5$ and the expansion is marginal; for a system smaller than a few relaxation lengths the causal theory is the only one available and the expansion is not, which is the situation in which the corrections were invented. What the ratio does not measure: neither the accuracy of the transport coefficients nor the front speed — causality is a separate condition, and the two are independent: a theory can have small $\mathrm{Kn}_\tau$ and be acausal if the diffusivity is too large, and a causal one can have a large $\mathrm{Kn}_\tau$.

Three things the relaxation time is not. Not necessarily a mean free time — in a kinetic derivation it is of that order, but the relation is model-dependent and not an identity, the step a reader is most likely to assume and least likely to check. Not a cutoff — the equation is differential, not a modification of the spectrum above some wave number; the theory has modes at every wave number and the front speed limits their propagation, which is why the causal statement is about the dispersion relation's asymptotics. Not a free parameter — the second law fixes its sign and the causality condition bounds it below by $D_{\mathrm{th}}$, so a fit yielding a relaxation time below that bound yields a theory that is not causal — the article's one predictive statement about the coefficient.

### 5. Causal propagation: the dispersion relation and the front speed

$$
\omega^{2}+\frac{i}{\tau_{q}}\omega-\frac{D_{\mathrm{th}}}{\tau_{q}}k^{2}=0,\qquad D_{\mathrm{th}}=\frac{\kappa_{\mathrm{th}}}{c_V},
$$

the whole causal structure in one line ($\omega$ the frequency, $k$ the wave number, $D_{\mathrm{th}}$ the thermal diffusivity): the $i\omega/\tau_q$ term is the damping and the $k^{2}$ term the propagation whose speed the damping limits. The roots are $\omega=-\frac{i}{2\tau_q}\pm\frac{1}{2}\sqrt{-\frac{1}{\tau_q^{2}}+4\frac{D_{\mathrm{th}}}{\tau_q}k^{2}}$, so the discriminant's sign decides: when $D_{\mathrm{th}}k^{2}\tau_q<\tfrac14$ both roots are imaginary and the disturbance decays without oscillating; above it the roots have real parts and the disturbance propagates. For large $k$ the real part tends to $\sqrt{D_{\mathrm{th}}/\tau_q}\,k$, so the front speed is

$$
v_{\mathrm{frt}}=\sqrt{\frac{D_{\mathrm{th}}}{\tau_{q}}},
$$

the speed of the shortest wavelengths and hence the fastest signal the theory permits. Causality is $v_{\mathrm{frt}}\le 1$, i.e. $D_{\mathrm{th}}\le\tau_q$ — a condition on the relaxation time and not on the diffusivity alone, and a constraint the second law does not supply: the entropy inequality fixes signs, causality fixes magnitudes.

Evaluated at four pairs, one of them acausal (front speed $v_{\mathrm{frt}}=\sqrt{D_{\mathrm{th}}/\tau_q}$, diffusivity against relaxation time):

| $D_{\mathrm{th}}$ | $\tau_q$ | $v_{\mathrm{frt}}$ | verdict |
|---|---|---|---|
| $2.468\times10^{18}$ | $1.234\times10^{19}$ | $0.4472$ | causal |
| $4.937\times10^{18}$ | $2.468\times10^{19}$ | $0.4472$ | causal |
| $1.234\times10^{19}$ | $1.234\times10^{19}$ | $1.0000$ | marginal |
| $2.468\times10^{19}$ | $1.234\times10^{19}$ | $1.4142$ | acausal |

The third row is the boundary and the fourth is past it, so the condition $D_{\mathrm{th}}\le\tau_q$ is not a formality: a physical diffusivity with too short a relaxation time gives a fastest signal outrunning light — exactly the defect the first-order theory has at $\tau_q\to0$.

The dispersion, at $k=8.103\times10^{-20}$: with $D_{\mathrm{th}}=4.937\times10^{18}$ and $\tau_q=2.468\times10^{19}$ the roots are $\omega=0.741\,620-0.500\,000\,i$ and its conjugate's negative, a phase speed of $\mathrm{Re}\,\omega/k=0.370\,810$ and a damping rate of $0.500\,000$ per $2.468\times10^{19}$; with $D_{\mathrm{th}}=1.234\times10^{18}$ and the same $\tau_q$ the roots are $-0.276\,393\,i$ and $-0.723\,607\,i$, both purely imaginary, the mode over-damped and not propagating at that wave number; the threshold between the regimes is $D_{\mathrm{th}}=1.543\times10^{18}$, which is $1/(4k^{2}\tau_q)$ and the discriminant's zero. These establish the two regimes and the front speed; they do not establish that a given fluid's coefficients satisfy causality — that is a statement about the fluid, not the equation.

### 6. The other two channels, and the mass in the denominator

$$
v_{\mathrm{frt,sh}}=\sqrt{\frac{\digamma_{\mathrm{vis}}}{m\,\rho_{\mathrm{num}}\,\tau_{\pi}}},\qquad v_{\mathrm{frt,bk}}=\sqrt{\frac{\zeta_{\mathrm{blk}}}{m\,\rho_{\mathrm{num}}\,\tau_{\mathcal{B}}}},
$$

with $m$ the mass and $\rho_{\mathrm{num}}$ the number density — and the mass is not decoration: a viscosity over a density is a kinematic viscosity only when the density is a *mass* density, while $\rho_{\mathrm{num}}=\lVert\tilde\Xi\rVert^{2}$ is a number density, so the mass density is $m\rho_{\mathrm{num}}$ and the kinematic viscosity $\digamma_{\mathrm{vis}}/(m\rho_{\mathrm{num}})$; for a spinor superposition the mass density is $m\rho_{\mathrm{num}}\cos\theta$, which replaces $m\rho_{\mathrm{num}}$. A reader who drops the $m$ gets a front speed with the wrong dimensions and will not notice it in a table of pure numbers. The heat channel needs no such factor, $D_{\mathrm{th}}=\kappa_{\mathrm{th}}/c_V$ already being a diffusivity. Each channel has its own causality condition and the theory is causal only if all three hold — the article writes the three because a single satisfied channel is the commonest way a causal claim is made falsely. With $v_{\mathrm{snd}}$ the sound speed, the system is causal when the three front speeds and the sound speed are at most $1$; the sound speed's bound is the equation of state's and not the relaxation's.

### 7. Positivity and stability, and the inherited declaration

$$
\delta^{2}w_{\mathrm{fl}}=\frac{\mathcal{B}^{2}}{2\zeta_{\mathrm{blk}}\tau_{\mathcal{B}}}+\frac{\pi_{k\jmath}\pi_{k\jmath}}{4\digamma_{\mathrm{vis}}\tau_{\pi}}+\frac{q_{\imath}q_{\imath}}{2\kappa_{\mathrm{th}}\tau_{q}},
$$

the energy's second variation, quoted with every index low: each term a square over a positive coefficient and a positive relaxation time, so the form is positive definite exactly when the six coefficients are positive. The fluxes are the system's extra degrees of freedom and the form is their energy cost: a positive cost means a departure raises the energy, so the equilibrium is a minimum and the linearized dynamics oscillatory-damped rather than growing; a negative coefficient would let a departure lower the energy and the theory would have no equilibrium to return to. Divided by the temperature the same form is the entropy's second variation, so positivity of energy and concavity of entropy are one statement.

The form is real because the currents are Hermitian — the declaration is the entropy-current article's, not repeated here: the production's relaxation terms are built from the same elements, so their scalar parts are real for the same reason; a fresh $\mathrm{Re}$ would be a second convention for the same fact, and the corpus's rule is one declaration per category, not one per display. The one $\mathrm{Re}$ printed stands in front of a dispersion root, $\mathrm{Re}\,\omega$ — the real part of a number, a different usage in kind.

Evaluated once: at $\mathcal{B}=0.05$, $\pi=0.1$, $q=0.02$ with $\zeta_{\mathrm{blk}}=0.1$, $\digamma_{\mathrm{vis}}=0.2$, $\kappa_{\mathrm{th}}=0.05$ and relaxation times $1$, $1$ and $0.5$, the three terms are $0.012\,500$, $0.012\,500$ and $0.008\,000$, for a total of $0.033\,000$. The final form: the theory is stable, causal and thermodynamically consistent when the six coefficients are positive and the three causality conditions hold; the first-order theory is the limit in which the relaxation times vanish, in which the causality conditions cannot hold and the stability statement loses its form because the denominators vanish — which is why the corrections are not a refinement but a repair.

## What the Article Does Not Claim

- That the transport coefficients have been computed from the field theory.
- That the relaxation times are related to $\beta$ — where a framework reading might be expected (the relaxation time against the thermal circle), the article declines, because the relation is not established and a speculative one would be worse than none.
- That the two-fluid model's relaxation structure has been written, or that the spin channel's relaxation has been coupled to this one beyond the statement that it exists.
- That the numbers prove causality for any fluid — they establish the two regimes and the front speed only.
- Nothing beyond a transcription: standard Israel–Stewart-type causal fluid physics in the corpus's letters, with no framework interpretation; the algebra's contribution is the notation.

## Five-Sentence Summary

1. The first-order theory's three algebraic flux relations make the heat, shear and bulk channels parabolic, so a disturbance spreads everywhere at once and the equilibrium is unstable with growth rate proportional to wave number.
2. Israel–Stewart replaces them by three relaxation equations with three new coefficients, second order in time, of which the first-order theory is the singular limit as the relaxation times vanish.
3. The conservation laws, the equation of state and the entropy current are untouched, and the current stays Hermitian so no new declaration is needed.
4. The dispersion relation gives over-damped modes below $D_{\mathrm{th}}k^{2}\tau_q=\tfrac14$ and propagating ones above, with front speed $\sqrt{D_{\mathrm{th}}/\tau_q}$ — $0.4472$, $0.4472$, $1.0000$ and $1.4142$ at the four tabulated pairs — so causality is $D_{\mathrm{th}}\le\tau_q$, a magnitude condition the second law cannot supply.
5. Stability is the positive definiteness of the energy's second variation in the fluxes, holding exactly when the six coefficients are positive, with the form real by the inherited Hermiticity declaration.

## One-Sentence Version

The first-order dissipative theory is parabolic, acausal and unstable, and Israel–Stewart's three relaxation equations repair it by making each flux relax with inertia — at the price of six coefficients, second-order data and a causality condition $D_{\mathrm{th}}\le\tau_q$ — while leaving the conservation laws, the equation of state and the Hermitian entropy current exactly as they were.

## What This Simplification Omits

- The introduction's framing of the article as a transcription and its list of what is inherited, the detailed linearized instability analysis, the derivation of the dispersion roots in full, and the summary, notation table and further reading.

Kept: the parabolic failure in all three channels with the stability argument; the three equations with the comoving-derivative rule and the singular limit; the changes and non-changes; the Knudsen ratio with its three numbers and its three exclusions; the dispersion relation with both regimes, the front speed, the causality inequality, the table and the threshold number; the shear and bulk speeds with the mass-density caveat; and the quadratic form with its numerical evaluation and the inherited declaration.
