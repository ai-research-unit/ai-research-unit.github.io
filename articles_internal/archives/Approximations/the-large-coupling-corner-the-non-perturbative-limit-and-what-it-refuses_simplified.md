# __The Large-Coupling Corner: The Non-Perturbative Limit and What It Refuses (simplified)__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="the-large-coupling-corner-the-non-perturbative-limit-and-what-it-refuses.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every other corner is reached by sending a coordinate to zero; this one is reached by refusing to — the coupling is not small, so the expansion in $\alpha_s$ (the strong coupling) does not exist, and the objects that survive are the ones that cannot be expanded: solitons, instantons, condensates and confinement.

$$
\text{no expansion in }\alpha_s;\qquad \text{the instanton weight }e^{-8\pi^2/g^2}=e^{-2\pi/\alpha_s}\approx e^{-53}\ \text{at }m_Z.
$$

What kind of corner this is: the other seven are limits, where a parameter is sent to zero and a term discarded; here nothing is discarded and nothing sent to zero, and the *method* is removed. The corner is therefore the complement of coordinate 4 rather than a point of the lattice, and calling it a corner is a deliberate abuse — it marks the region where the lattice's own expansion fails. It is the only corner whose error bar this section cannot supply.

## The Load-Bearing Ideas

### 1. The Lagrangian is the general one, and longer

$$
\mathcal{L}_{\mathrm{n.p.}}=-\tfrac14\sum_a\sum_\mu\varepsilon_\mu\sum_\nu\varepsilon_\nu G_{a,\mu\nu}G_{a,\mu\nu}+\frac{\theta\,g_s^2}{32\pi^2}\sum_a\sum_\mu\varepsilon_\mu\sum_\nu\varepsilon_\nu G_{a,\mu\nu}\tilde{G}_{a,\mu\nu}+\sum_f\bar{q}_f\bigl(i\sum_\mu\varepsilon_\mu\gamma_\mu D_\mu-m_f\bigr)q_f,
$$

with $g_s$ the strong coupling, $\theta$ the vacuum angle, $\tilde{G}$ the dual field strength and $q_f$ the quark fields. The $\theta$ line is the addition, and its status is the corner's sharpest statement: in the broken phase's unitary gauge it multiplies no piece, which is why the census records it as a parameter and not a row; here it multiplies $G\tilde G$, a total derivative whose integral is a winding number.

The deleted set is empty, and every difficulty of the corner follows from that: with no term discarded there is no first neglected term, no order at which a series could be stopped, and no radius in the lattice's sense — this is not an approximation of the display but the display read at a coupling where its own expansion has no small parameter.

### 2. What survives without the expansion

The instanton: a finite-action solution of the Euclidean Yang–Mills equation with topological charge one, whose action is $S=8\pi^2/g^2=2\pi/\alpha_s$, so its weight in the path integral is $e^{-2\pi/\alpha_s}$ — which at $\alpha_s(m_Z)=0.118$ is $e^{-53}\approx10^{-23}$, invisible in every order of perturbation theory, which is exactly why the corner exists.

The $\theta$ term: $(\theta g^2/32\pi^2)G\tilde G$ is a total derivative that the perturbative corners can integrate away, but here it cannot be integrated away, because an instanton is a configuration on which the integral of the total derivative is the winding number — so $\theta$ becomes a physical angle and the vacuum becomes a superposition of winding sectors, this corner's structural surprise.

Confinement, and with it the hadron spectrum: the potential between a static quark and antiquark grows linearly at long distance with a string tension of about $1.3\times10^{-39}$, so the asymptotic states are colour singlets — no order of perturbation theory produces this, and the mechanism is still not derived analytically, only computed on the lattice, which reproduces the hadron spectrum to a few per cent.

The chiral condensate and the $\eta'$ mass: the axial anomaly, exact at one loop, together with instantons, gives the $\eta'$ its large mass through the Witten–Veneziano relation — a non-perturbative effect computed from a perturbative anomaly plus a topological susceptibility.

### 3. The three controlled exceptions

A corner with no expansion parameter is not automatically a corner with no error bar; there are three ways to get one.

| Method | What supplies the error | What it costs |
|---|---|---|
| exact by symmetry or topology | none needed: the result is exact | the class of such results is small — anomalies, BPS bounds, index theorems |
| the lattice | the spacing $a$, extrapolated to zero, and the volume | a numerical error that shrinks as $a^2$, and no analytic formula |
| large $N$ | $1/N$, which is $1/3$ for colour | the mean-field corner in disguise, with its $30\%$ |

Everything else is uncontrolled: a variational ansatz for a soliton gives an energy with no error bar unless the correction can be bounded; a strong-coupling expansion gives a series with a finite radius that must be specified; a model of the QCD vacuum gives numbers whose relation to QCD is a hypothesis. The corner's discipline is therefore stricter than the others, not looser: a number computed here must be labelled with which of the three exceptions produced it or with the admission that none did.

### 4. Dimensional transmutation and the parameter count

The classical theory has a dimensionless coupling and no scale — QCD at the classical level is scale invariant, $g_s$ a number and there no mass; the quantum theory is not, since the coupling runs and the running can be integrated to define a scale

$$
\Lambda=\mu\,\exp\!\Bigl(-\frac{2\pi}{b_0\,\alpha_s(\mu)}\Bigr),\qquad b_0=11-\tfrac23 n_f,
$$

which is independent of $\mu$ at one loop (with $n_f$ the number of flavours) — a mass appearing from a dimensionless number, which is dimensional transmutation.

Does that add a nineteenth parameter? No, and the distinction matters: $\Lambda$ is not free, being $\alpha_s$ read at a scale, and $\alpha_s$ is already one of the eighteen constants, so the count is unchanged — what the corner adds is a *scale*, and a scale is not a parameter but the unit in which the parameters are expressed, changeable by changing the renormalisation point.

The arithmetic shows how little control there is: at one loop with $n_f=5$ and $\alpha_s(m_Z)=0.118$ the formula gives $\Lambda\approx2.9408\times10^{-21}$ against the measured $\Lambda_{\overline{\mathrm{MS}}}^{(5)}\approx6.862\times10^{-21}$ — the factor of $2.4$ being the higher-order ambiguity of a series that is not converging, and the honest measure of the corner's precision when no lattice is available.

### 5. Four refusals

No Feynman expansion: there is no diagrammatic series, so the vertex count of fifty-three is meaningless here — a reader who carries the tally into this corner has carried an object that does not exist in it.

No controlled error in general: the three exceptions are exceptions, a generic strong-coupling question has no error bar, and the honest answer is "unknown" rather than a number with a guess attached.

No direct observation of the objects: no soliton and no instanton has been observed as a particle, and their evidence is indirect — the $\eta'$ mass, the $\theta$ bound, the $\mathrm{U}(1)$ anomaly, the lattice spectrum.

And no derivation of confinement: the lattice computes it and nobody derives it from the eight lines — the largest open problem attached to a corner of this section, and a problem about the theory and not about the approximation.

## Five-Sentence Summary

1. This corner removes the method rather than a term: with $\alpha_s$ not small, no series exists, so nothing is deleted and the Lagrangian is the general one plus the $\theta$ line.
2. What survives are the objects that cannot be expanded — the instanton of action $2\pi/\alpha_s$ and weight $e^{-53}\approx10^{-23}$, the physical $\theta$ angle, confinement with string tension about $1.3\times10^{-39}$, and the $\eta'$ mass.
3. An error bar is available only from exact symmetry, from the lattice with error shrinking as $a^2$, or from large $N$ with its $1/3$ and $30\%$; everything else is uncontrolled.
4. Dimensional transmutation defines $\Lambda=\mu e^{-2\pi/(b_0\alpha_s)}$, which is a scale and not a nineteenth parameter, and its one-loop value $\approx2.9408\times10^{-21}$ misses the measured $6.862\times10^{-21}$ by a factor of $2.4$.
5. The corner has no Feynman expansion, no general error bar, no directly observed objects, and no derivation of confinement.

## One-Sentence Version

Refusing to expand in $\alpha_s$ leaves the full Lagrangian plus the $\theta$ term, whose non-perturbative content — instantons at $e^{-53}$, confinement, the $\eta'$ mass — comes with an error bar only where symmetry, the lattice or large $N$ supplies one.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, the section on where the corner is measured indirectly, the full census comparison, and the cross-references to the census, mean-field, $\theta$-term and lattice articles.

Kept: the claim with the boxed weight; the complement-of-coordinate-4 statement and the deliberate-abuse caveat; the three-line non-perturbative Lagrangian with every symbol glossed; the $\theta$-as-parameter statement; the empty-deleted-set consequences; all four survivors with $2\pi/\alpha_s$, $0.118$, $e^{-53}$, $10^{-23}$, $1.3\times10^{-39}$ and Witten–Veneziano; the three-exceptions table; the uncontrolled-residue list and the labelling discipline; the transmutation formula with $b_0=11-\tfrac23n_f$; the not-a-nineteenth-parameter argument; the $90$ versus $6.862\times10^{-21}$ and factor $2.4$; and all four refusals with the fifty-three vertices.
