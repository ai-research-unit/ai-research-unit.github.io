# __Classical Relativity: The Corner with No Quanta (simplified)__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="classical-relativity-the-corner-with-no-quanta.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Move one coordinate, $h\to0$ ($h$ the constant of action), and nothing else, and the complete Lagrangian becomes a set of classical field equations, one per sector — Yang–Mills and Maxwell for the gauge fields, Proca for the massive vectors, a nonlinear Klein–Gordon equation for the scalar, and the Dirac equation read as a classical spinning particle for the fermions — while relativity survives in full, spin survives and antiparticles survive.

$$
h\to0,\ \text{tree level},\qquad \text{error}\ \frac{\alpha}{\pi}\approx2.3\times10^{-3}\ (\text{electroweak}),\qquad \frac{\alpha_s}{\pi}\approx4\%\ (\text{QCD}).
$$

This is the corner usually called "classical", but not the corner of Newtonian mechanics: $v/c$ has not moved, so the equations are still Lorentz invariant, the dispersion laws still carry $\sqrt{p^2+m^2}$, and a particle may still be created in pairs if the source supplies the energy — hence classical *relativity*.

## The Load-Bearing Ideas

### 1. The corner's Lagrangian is the general display with nothing removed

$$
\mathcal{L}=\underbrace{\mathcal{L}^{(4)}}_{\text{the census}}+\sum_{n\ge1}\left(\frac{1}{2\pi}\right)^{n}\mathcal{L}_n\;\xrightarrow{\ h\to0\ }\;\mathcal{L}_{\mathrm{class}}=\mathcal{L}^{(4)}.
$$

What is struck is the sum, and it is not a set of terms in $\mathcal{L}$: $\mathcal{L}_1$ corrects a coefficient ($g-2$, the beta functions, the $h\to\gamma\gamma$ amplitude) and a Green's function, none of which is a row of the census — so the display is the full forty-nine rows with every coefficient at its tree value.

The equations it gives are the classical ones and the interaction survives in every sector, which is the article's point and the reason the corner is not the free layer:

$$
\sum_\mu\varepsilon_\mu D_\mu G_{a,\mu\nu}=j_{a,\nu},\qquad \sum_\mu\varepsilon_\mu\partial_\mu W_{\mu\nu}+M_W^2W_\nu=j_\nu,\qquad \bigl(i\sum_\mu\varepsilon_\mu\gamma_\mu D_\mu-m_f-\tfrac{m_f}{v}h\bigr)\tilde{\Xi}_f=0,
$$

$$
\bigl(\Box+m_h^2\bigr)h=-\frac{3m_h^2}{2v}h^2-\frac{m_h^2}{2v^2}h^3+\frac{2M_W^2}{v}W_{+,\mu}W^{-\mu}+\frac{2M_W^2}{v^2}h\,W_+W_-+\frac{M_Z^2}{v}Z^2+\frac{M_Z^2}{v^2}h\,Z^2-\sum_f\frac{m_f}{v}\bar{\tilde{\Xi}}_f\tilde{\Xi}_f,
$$

with $\varepsilon=(1,-1,-1,-1)$ the metric weight and $D_\mu$ the covariant derivative — the last line being a nonlinear Klein–Gordon equation whose nonlinearity is the difference between this corner and the free one, every term on its right being a surviving row that the $\frac{1}{2\pi}$ limit does not touch.

### 2. The arrow, sector by sector

The gauge sector is already classical: the curvature rows are functions of $c$-number fields and varying them gives Yang–Mills with a source, with no reference to $\frac{1}{2\pi}$ — what the limit removes is not the equation but its corrections, the vacuum polarisation, the running of $g$ and the like. The massive vectors keep their Proca form, giving $\sum_\mu\varepsilon_\mu\partial_\mu W_{\mu\nu}+M_W^2W_\nu=j_\nu$ and hence $\sum_\nu\varepsilon_\nu\partial_\nu W_\nu=0$: four degrees of freedom, three of them physical.

In this corner the $W$ and $Z$ are ordinary massive vector fields with three polarisations each, the Goldstone modes already inside the longitudinal polarisation, and nothing in the corner remembers that they came from a doublet.

The scalar sector: for a complex scalar, writing $\Xi=\sqrt\rho\,e^{iS2\pi}$ and separating real and imaginary parts of the Klein–Gordon equation gives the continuity equation $\partial_\mu(\rho\,\partial_\mu S)=0$ and the Hamilton–Jacobi equation $(\partial S)^2=m^2$ with a quantum potential $-\frac{1}{4\pi^2}\Box\sqrt\rho/\sqrt\rho$, which vanishes as $h\to0$. In this category the scalar is real: the single $h$ has no phase, so the branch does not run through the $h$ row, and the real scalar's classical equation is $\Box h+V'(h)=0$, a nonlinear Klein–Gordon equation with its cubic and quartic self-couplings — the Hamilton–Jacobi reading is a statement about the complex scalar and is cited, not claimed.

The fermion sector: the Dirac equation survives since it is already a one-particle equation, the limit removing only the fermion loop, and what it leaves is a classical description in which the bilinears are the variables — the current as velocity and the spin density as spin, obeying a precession equation with the BMT structure.

### 3. What the corner keeps

| Kept | Because |
|---|---|
| Lorentz invariance | $v/c$ has not moved |
| spin and its precession | the BMT equation is a tree-level equation |
| antiparticles | $v/c$ has not moved, so the Dirac sea and pair creation remain |
| tree-level widths | the $W$, $Z$, $h$ and $t$ decay at tree level; those widths are in the corner |

The fourth deserves emphasis: it is common to describe the classical limit as "no decays", and that is wrong — a tree-level decay is a classical process in this sense and its width is computable here. What the corner cannot produce is a width that exists only because of a loop: the photon's, the gluon's, the neutrino's in the massless limit, and the entire $h\to\gamma\gamma$ channel.

### 4. The five failures, in descending order of size

No anomalous magnetic moment: $a_e=0$ against $1.1597\times10^{-3}$ measured, a relative error of $1.2\times10^{-3}$, which is $\alpha/2\pi$ and is the corner's headline number.

No running: the couplings are constants here, so a process at $3.2676\times10^{-18}$ and the same process at $3.2676\times10^{-20}$ are computed with the same $\alpha_s$ — the error is $\alpha_s\log(Q_1/Q_2)/\pi$, which at a decade is about $9\%$ in $\alpha_s$, an order of magnitude worse than the nominal $\alpha_s/\pi$.

No $h\to\gamma\gamma$: the decay is a loop process and the corner gives exactly zero for it against a measured branching fraction of about $2.3\times10^{-3}$ — the cleanest example of a corner not merely imprecise but structurally silent, since no order of its own expansion produces the vertex. No Lamb shift: the degeneracy of $2s_{1/2}$ and $2p_{1/2}$ is exact here, and the measured splitting is $1.4295\times10^{-34}$. No vacuum polarisation, hence no charge screening: the fine-structure constant is a number and not a function of scale, and the muon's magnetic moment has no hadronic or electroweak contribution.

### 5. The error bar, stated

Two numbers, and they differ by a factor of twenty: for an electroweak observable the leading correction is $\mathcal{O}(\alpha/\pi)=2.3\times10^{-3}$; for a QCD observable it is $\mathcal{O}(\alpha_s/\pi)\approx3.8\%$ — a process involving both is a $4\%$ calculation, and quoting $10^{-3}$ for it would be false.

The corner's radius: it is usable while the observable's loop correction is smaller than the effect being discussed — for a parity-violating asymmetry at tree level the correction is a few per cent and the corner is adequate, while for a magnetic moment it is the entire signal and the corner is useless.

## Five-Sentence Summary

1. Setting $h\to0$ and nothing else leaves the whole forty-nine-row display at its tree value, because what is removed is the loop sum, which is not a set of terms.
2. Each sector's equation is then classical — Yang–Mills with a source, Proca with a mass, nonlinear Klein–Gordon for the real scalar, Dirac read as a spinning particle — and the interactions all survive.
3. Lorentz invariance, spin, antiparticles and tree-level widths are kept, because $v/c$ has not moved and tree-level decay is a classical process.
4. Five things fail: $a_e=0$ against $1.1597\times10^{-3}$, no running, exactly zero $h\to\gamma\gamma$, no Lamb shift at $1.4295\times10^{-34}$, and no vacuum polarisation.
5. The corner is a $1\%$-level theory of the electroweak sector and a $4\%$-level theory of the strong sector, the two errors differing by a factor of twenty.

## One-Sentence Version

The classical corner is the complete Lagrangian at tree level — quanta removed, interactions, relativity, spin and antiparticles kept — good to $\alpha/\pi\approx2.3\times10^{-3}$ in the electroweak sector and $\alpha_s/\pi\approx4\%$ in the strong.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, the printed full classical Lagrangian, the explicit spin-precession equation, and the cross-references to the census, unitary-gauge, Madelung-map and lattice articles.

Kept: the claim with the boxed error bar; the classical-relativity-not-Newtonian argument; the tree-plus-loops decomposition and the not-a-term remark with $g-2$, beta functions and $h\to\gamma\gamma$; all four equations with the metric weight gloss; the nonlinear-Klein–Gordon contrast with the free layer; all three sector arrows including the Proca degrees of freedom, the Goldstone-inside-longitudinal remark, the amplitude-phase split with the quantum potential, the real-scalar branch and the cited-not-claimed caution, and the bilinears; the four-row kept table with the tree-width emphasis and the loop-width exclusions; all five failures with every number; and the two-number error bar with the radius rule.
