# __The Thermodynamics of the Case With No Force: Two Decoupled Baths and a Trace the Coupling Never Entered (simplified)__

----> <a href="../articles_physics/the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At $g_4=0$ the entropy becomes additive, the trace identity does not move, and the fifteen currents become fifteen chemical potentials — fourteen independent — so the parent has fewer thermal parameters than its limiting case, which is the opposite of what a reader expects; the reason is that a gauge symmetry's charges are constraints and a global symmetry's charges are numbers.

$$
\sigma=\sigma_{\mathrm{sca}}+\sigma_{\mathrm{cxn}},\qquad \varepsilon-3p=4V-\sum_k\dot\Xi_k^2\ \text{unchanged},\qquad 15\ \text{currents, 14 independent potentials, where the parent has none}.
$$

## The Load-Bearing Ideas

### 1. Two baths, and why the entropy separates

$$
S[g_4=0]=S_{\mathrm{sca}}[\Xi,\xi]+S_{\mathrm{cxn}}[A],\qquad \frac{\delta S}{\delta A}=0\ \text{contains no }\Xi .
$$

The exchange term $-g_4f_{abc}A_bX_c$ is the only place the connection meets the scalar, so with $g_4=0$ the two sectors' equations separate and their partition functions multiply — and a product of partition functions is a sum of entropies, which is the whole content of "two baths".

What follows is a caution and not a result: two sectors that do not interact need not share a temperature, so equilibrium between them is an assumption about their common history and not a consequence of the action. A reader who writes one $T$ for the phase at $g_4=0$ has imposed a constraint the theory does not impose — and in the early universe the constraint is exactly what a coupling would have enforced.

### 2. The trace does not move, because the coupling was never in it

The parent's trace identity is $4V-\sum\dot\Xi^2$ for the scalars and zero for the connections and the fermions, and no term in it carries $g_4$, so a substitution that deletes the coupling deletes nothing from the trace. The consequence is sharp at the vacuum: with $g_4\ne0$ the six heavy vectors have mass $g_4^2(\rho_k-\rho_l)^2$ and a mass term fills the trace of their stress, while with $g_4=0$ that mass vanishes for every splitting, so the connections are massless at every background and their trace is zero everywhere. The case's trace is the scalar's at every point of the chart, while the parent's is the scalar's only where the labels are equal.

### 3. Fifteen chemical potentials, fourteen of them independent

At $g_4\ne0$ no combination of the fifteen currents is ordinarily conserved, because a closed combination would be a central element of a simple algebra and $\mathfrak{su}(4)$ has none — so the fifteen charges are not numbers but Gauss constraints: they fix the state and do not label it. At $g_4=0$ the algebra is abelian and fifteen ordinary continuities hold, each with a conserved charge, and a conserved charge is a thermodynamic variable, so the state space acquires fifteen chemical potentials:

$$
\mathrm{d}\varepsilon=T\,\mathrm{d}\sigma+\sum_k\mu_k\,\mathrm{d}\rho_k+\sum_{a=1}^{15}\varkappa_a\,\mathrm{d}q_a,
$$

with $\mu_k$ the four label potentials, $q_a$ the fifteen conserved charges and $\varkappa_a$ their conjugates.

One of the fifteen is not independent of the densities: the condensate's $\mathrm{U}(1)$ direction is the trace flow and its charge is a function of $\sum_k\rho_k$, so the count is fifteen currents and fourteen independent charges — the same trace direction the spectrum meets as the sixteen scalars' fifteen-plus-one split, met once as a mass and once as a constraint.

And nothing is charged under them: the case's fluid article proves the condensate's currents close exactly and the source's only as far as the Yukawa is flavour-blind, and a chemical potential whose charge nothing carries is a parameter with no conjugate density — so the honest statement is that the fifteen $\varkappa_a$ are unpopulated.

### 4. Three states, and the third is the signature

| state | what is fixed | result |
|---|---|---|
| the vacuum | $\rho_k=0$ | $p=\varepsilon=0$, no temperature — unchanged from the parent |
| a scalar-only bath | connections at their vacuum, scalar at $T_{\mathrm{s}}$ | $\varepsilon-3p=4V-\sum\dot\Xi^2$ is non-zero for a coherent mode and zero for a bath, and $g_*$ counts only the scalar's sixteen |
| a two-temperature state | $T_{\mathrm{cxn}}\ne T_{\mathrm{sca}}$ | the stress is the sum of two equilibrium stresses and is not an equilibrium stress; the total $\varepsilon-3p$ is the sum of two zeros, so the trace still vanishes |

The third row carries the warning: a reader who takes a vanishing trace as a sign of equilibrium has drawn a conclusion the case does not support. And it is the sharpest thermal difference between the case and its parent: at $g_4\ne0$ the exchange term drives the two temperatures together, and at $g_4=0$ nothing does.

### 5. The scope, and what the substitution leaves alone

Above $M_{\mathrm{VR}}$ with the substitution $D\to\partial$ and the source multiplied by zero, and nothing else: the potential, the Yukawa block and the label chart are untouched, which is why this is a case and not a truncation.

### 6. The blackbody numbers, and the missing single temperature

With $g_{*}=30$ transverse modes the connection bath is exact:

$$
\varepsilon=\pi^{2}T^{4},\qquad p=\frac{\pi^{2}}{3}T^{4},\qquad s=\frac{4\pi^{2}}{3}T^{3}.
$$

$30\cdot\tfrac{\pi^{2}}{30}=\pi^{2}$ with no residual fraction, so a different polarisation count would show immediately. The equilibration rate is of order $g_{4}^{2}$ and is zero, not small, so the two-temperature state is the generic one and the one-temperature state is the special case that would need a reason.

The sum of the two baths is *not* an equilibrium equation of state: $p$ is not a function of $\varepsilon$ alone, because the two temperatures are independent variables, and the effective $w$ is a weighted mean that moves with the ratio. The trace, though, is the matter's at every pair of temperatures, the connection bath contributing a zero.

## Five-Sentence Summary

1. Because the exchange term $-g_4f_{abc}A_bX_c$ is the only place the connection meets the scalar, $g_4=0$ separates the action and makes the entropy a sum of two sectors' entropies.
2. Two non-interacting sectors need not share a temperature, so one $T$ for the phase is an assumption about history rather than a consequence of the action.
3. The trace $4V-\sum\dot\Xi^2$ contains no $g_4$ and does not move, and the connection mass $g_4^2(\rho_k-\rho_l)^2$ vanishes for every splitting, so the trace is the scalar's everywhere.
4. Fifteen abelian continuities bring fifteen chemical potentials, fourteen independent because the trace direction's charge is a function of the densities, and none of them is populated.
5. A two-temperature state has a vanishing total trace without being in equilibrium, and nothing in the action drives the two temperatures together.

## One-Sentence Version

At $g_4=0$ the closure's equations are untouched but its state space grows: the entropy adds, the trace stays the scalar's everywhere, and fifteen unpopulated chemical potentials appear — fourteen independent — with no mechanism to equalise the two baths' temperatures.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the received-letters note.

Kept: the boxed three statements; the additivity argument with the exchange term; the temperature caution; the trace's invariance and the vacuum consequence; the Gauss-constraint reading of the parent's charges; the extended differential with $\varkappa_a$; the fourteen-count and its trace-direction reason; the unpopulated-potential honesty; all three states; the vanishing-trace warning; and the no-equalisation conclusion.
