# __The Tree-Level Thermodynamics Above $M_{\mathrm{VR}}$: A Gas That Is Exact and Four Corrections That Are Not Rows (simplified)__

----> <a href="../articles_physics/the-tree-level-thermodynamics-above-m-c-a-gas-that-is-exact-and-four-corrections-that-are-not-rows.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At tree level the closure is not approximate but exact for the wrong theory: the state is a gas of free gases, one per tree mass, and every interaction effect — the running, the one-loop potential, the anomaly and the zero-point sum — is a non-row the corner declines, so the thermodynamics is where that refusal is most visible, because the zero-point sum is precisely the $T=0$ part of the free energy.

$$
F(T)=T\sum_i\int\!\frac{\mathrm{d}^3p}{(2\pi)^3}\ln\!\bigl(1\mp e^{-\beta\omega_i}\bigr),\qquad \frac{F}{V}=-p,\qquad p=\sum_ip_i(T,m_i),\qquad m_{15}=\mu_{\Xi},\quad m_{\mathrm{tr}}=\sqrt{\mu_{\Xi}+4\mu_s}.
$$

## The Load-Bearing Ideas

### 1. The free energy of the corner

$$
\ln Z=-\sum_i\frac{V}{2}\int\!\frac{\mathrm{d}^3p}{(2\pi)^3}\,\beta\omega_i-V\sum_i\int\!\frac{\mathrm{d}^3p}{(2\pi)^3}\ln\!\bigl(1\mp e^{-\beta\omega_i}\bigr).
$$

The first term is the zero-point sum and the corner refuses it — "no vacuum energy" stated in the partition function; the second term is the gas, and it is the corner's whole state, since no vertex corrects an occupation at this order.

The sign is the corpus's convention and worth naming: the boxed $F$ is a density and it is negative, $F/V=-p$, which is not a slip in the logarithm but the Legendre transform's sign — at vanishing chemical potential the Helmholtz free energy is the grand potential, $\Omega_\beta=-p_{\mathrm{th}}V_0=\Gamma_\beta[\varrho_*]$, so $p=-\partial F/\partial V$ holds with $F=-pV$ and $s=\partial p/\partial T$ is $-\partial^2F/\partial T\partial V$ written on the positive object. And the corner's free energy has no $T=0$ piece at all: the phase's vacuum energy is not computed anywhere, so a thermal calculation beginning at $T^4$ is the honest one, and a reader who supplies the zero-point sum by hand has added the term the ledger declines.

The rest of the thermodynamics is standard, with $\omega_i=\sqrt{p^2+m_i^2}$ and $f_i=\bigl(e^{\beta\omega_i}\mp1\bigr)^{-1}$: $s=\partial p/\partial T$, $\varepsilon=T\partial p/\partial T-p$, and

$$
\varepsilon-3p=\sum_i\frac{m_i^2}{2\pi^2}\int\!\mathrm{d}p\,\frac{p^2}{\omega_i}f_i,
$$

so the trace is filled by masses alone, and the tree spectrum gives fifteen equal masses and one different.

### 2. The two-mass gas

The spectrum's $15+1$ split is the equation of state's only structure. At $T\gg M_X$ every mode is relativistic and $p=\varepsilon/3$ with

$$
\varepsilon=\frac{\pi^2}{30}g_*T^4,\qquad g_*=30+16+\tfrac78\cdot64=60,
$$

the $30$ from the fifteen connections' polarisations, the $16$ from the scalars and the $\tfrac78\cdot64$ from the sixteen fermionic components. At $T\sim M_X$ the split matters: fifteen modes at $\mu_{\Xi}$ and one at $\sqrt{\mu_{\Xi}+4\mu_s}$ decouple at different temperatures, so the equation of state has a two-step crossover and not one — the thermodynamic shadow of the mass matrix's block structure, and the only place the corner's spectrum is visible in a thermal quantity. At $T\lesssim M_{\mathrm{VR}}$ the band stops, since below $M_{\mathrm{VR}}$ the group breaks and the spectrum is not this one, so the corner's equation of state lives on a bounded interval of $T$ whose ends are the relativistic line and the crossover.

### 3. Four corrections that are not rows

| correction | what it changes | size |
|---|---|---|
| the running of $\alpha_4$ | the vertex, hence the $\alpha_4/\pi$ error itself | $b_0=\tfrac{34}{3}$ |
| the one-loop potential | $V$, hence every pressure | $O(\alpha_4)$ |
| the trace anomaly | the trace, which is otherwise the masses' | $O(\alpha_4)$ |
| the zero-point sum | the $T=0$ free energy | refused, not small |

The first three shift terms the closure already has: a running coupling shifts a coefficient, a one-loop potential shifts $V$ and therefore the pressure, and an anomaly adds to a trace the masses already fill. The fourth adds a term the closure does not have, which is why the refusal of vacuum energy is the one that changes the shape of $F$ and not only its value.

The error's entry point is therefore precise: a thermodynamic quantity computed here is exact for the tree gas and corrected at order $\alpha_4/\pi$ by the first three rows, with $\alpha_4/\pi=0.058/\pi=1.85\%$ at $M_X$ and $0.53\%$ at $M_P$ — while the fourth is not a correction but an absent term, and no power of $\alpha_4$ recovers it.

### 4. The scope

Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, sixteen tree masses, eight massless Weyl fields, one hundred and ten components.

## Five-Sentence Summary

1. At the corner's order no vertex corrects an occupation, so $\ln Z$ is a product of free gases and the free energy is a sum of one-dimensional integrals, one per tree mass.
2. The zero-point sum is the $T=0$ part of $\ln Z$ and is refused, so $F$ begins at $T^4$, with $F/V=-p$ by the Legendre transform's sign.
3. The equation of state is the two-mass gas's, with $g_*=30+16+\tfrac78\cdot64=60$ relativistically and a two-step crossover when the fifteen modes at $\mu_{\Xi}$ and the one at $\sqrt{\mu_{\Xi}+4\mu_s}$ decouple.
4. The corner's thermodynamics lives only between the relativistic line and $M_{\mathrm{VR}}$, because below it the spectrum is not this one.
5. Three corrections enter at order $\alpha_4/\pi$ — $1.85\%$ at $M_X$, $0.53\%$ at $M_P$ — while the fourth, the zero-point sum, is an absent term and not a correction.

## One-Sentence Version

Above $M_{\mathrm{VR}}$ the tree-level state is an exact free gas of the sixteen-mass spectrum with $g_*=102$, corrected at order $\alpha_4/\pi$ by three non-rows and missing the zero-point sum by refusal.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph.

Kept: the boxed free energy with both masses; the $\ln Z$ display with the refused zero-point term; the $F/V=-p$ sign discussion; the no-$T=0$-piece statement; $s$, $\varepsilon$ and the trace formula; $g_*=102$ with its $30+16+\tfrac78\cdot64$ decomposition; the two-step crossover; the bounded $T$ interval; the four-correction table with $b_0=26/3$ and the two orders; the shape-versus-value distinction; and both error percentages.
