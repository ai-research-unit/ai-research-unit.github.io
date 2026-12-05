# __Relativistic Non Quantum Approximation as a Particular Case of the SMEFT Lagrangian: The Loop Cut Alone, the Amplitude That Varies Slowly, and the Ledger That Does Not Move (simplified)__

----> <a href="../articles_physics/relativistic-non-quantum-approximation-as-a-particular-case-of-the-smeft-lagrangian-the-loop-cut-alone-the-amplitude-that-varies-slowly-and-the-ledger-that-does-not-move.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** This category is Case $2$ of *The Particular Cases and Approximations* — the loop coordinate cut and the velocity coordinate kept — so the display becomes its own tree value and the ledger does not move: $49$ rows stay $49$ and $19$ parameters stay $19$, because no loop correction is a row or a multiplier.

**Symbols:** $\mathcal L$ the display, $\mathcal L^{(4)}$ its tree value (the census), $\mathcal L_n$ the loop corrections with $(h/2\pi)^{n}$; $\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_\Phi L)$ the amplitude's dimensionless slowness, with $L$ the length over which the amplitude varies and $\nu_\Phi$ the frequency; $\nu_m=mc/h$ the mass frequency; $a_e$ the electron's anomalous moment; $\alpha$ and $\alpha_s$ the electromagnetic and strong couplings; $\gamma\beta$ the boost factor; $v/c$ the velocity coordinate; $h/2\pi$ Planck's constant over $2\pi$.

## The Load-Bearing Ideas

### 1. The quadrant, fixed by two checks

The four corners sharing the pair of coordinates are the four quadrants of one plane: $\varepsilon_{\mathrm{cls}}$ kept with $v/c$ kept is *Relativistic Quantum Theory* (Case $1$), $\varepsilon_{\mathrm{cls}}\to0$ with $v/c$ kept is this category (Case $2$), $\varepsilon_{\mathrm{cls}}\to0$ with $v/c\to0$ is *the composite corner* (Case $3$), and $\varepsilon_{\mathrm{cls}}$ kept with $v/c\to0$ is *the non-relativistic limit* (Case $4$). The row is fixed by the relativistic equations: no article here sets $v/c$ to zero as a definition — the Dirac equation is kept with $\gamma_0$ and $\gamma_i$ on the same footing, the Proca equation keeps its four-vector, the fluid articles keep relativistic transport. The column is fixed by every result being at tree order: the anomalous moment is zero here against $1.1597\times10^{-3}$ measured, the couplings are constants rather than functions of scale, and the $h\to\gamma\gamma$ amplitude is exactly zero. The corner is not the category: the corner article writes Case $2$ of the whole display, and this category carries an abelian truncation, so a reader should not look here for the $W$ and the $Z$.

### 2. The cut is on a sum, not on a list of rows

Writing $\mathcal L=\mathcal L^{(4)}+\sum_{n\ge1}(h/2\pi)^{n}\mathcal L_n$ and striking the second term gives $\mathcal L_{\mathrm{class}}=\mathcal L^{(4)}$. No term of $\mathcal L_n$ is a row of the census: a loop correction changes a coefficient — $g-2$, a beta function, an amplitude that vanishes at tree level — and a coefficient is not a piece of the Lagrangian. So the cut removes no row, and the display does not change shape. Four things a reader expects to lose and does not: Lorentz invariance, because $v/c$ has not moved; spin and its precession, because the BMT equation is tree-level and Thomas precession is a tree-level kinematic effect; antiparticles, because $v/c$ has not moved, so the Dirac sea and pair creation remain; and the interaction, because every vertex of the display is a tree-level vertex. The fourth separates this corner from the free layer, which is reached only by de-gauging. And a common expectation is wrong: a classical limit is not "no decays" — a tree-level decay is a classical process here, and its width is computable in the corner.

### 3. Why the cut is not on $h/2\pi$

The algebra contains no $h/2\pi$, and the argument is three rows long: the mass term uses $\nu_m=mc/h$ and $-\langle\tilde\Upsilon_\Phi\rangle_\natural=4\pi^{2}\nu_m^{2}$, so a limit on the constant sends $\nu_m\to\infty$ and the mass term diverges; the phase $S_{\tilde\Xi}/h=\mathrm{Sc}(\tilde\Upsilon_\Phi\tilde R_\Phi^{\natural})$ is a pure number with nothing left to move; and the bracket $[x,p]=i(h/2\pi)$ vanishes, giving the Poisson bracket. The three rows do not agree — the third is the classical result one wants, the first is its opposite, since $\Box_\Phi-4\pi^{2}\nu_m^{2}$ stiffens until propagation is suppressed — and one knob cannot deliver both. So the smallness is stated as a gradient, in two inequalities that do different work: $\lvert\vec\nabla_\Phi\ln A\rvert/(2\pi\nu_\Phi)\sim\varepsilon_{\mathrm{ad}}$ drops the quantum term from the momentum, and $\lvert\Delta_\Phi A/A\rvert/(4\pi^{2}\nu_\Phi^{2})\sim\varepsilon_{\mathrm{ad}}^{2}$ drops the quantum potential from the Hamilton–Jacobi equation. The limit is not the approximation: the limit says which equations survive as $\varepsilon_{\mathrm{ad}}\to0$, the approximation says how much of the discarded term is put back and what that costs; a limit has a discarded term that is not bounded, an approximation needs a domain. The classicality length is $\varepsilon_{\mathrm{ad}}$'s and not the mass length's: $\delta=\varepsilon_{\mathrm{ad}}\lvert\vec p\rvert/(mc)<\varepsilon_{\mathrm{ad}}$, and the two lengths differ by $1/(\gamma\beta)=99.995$. So the category's corner is $\\varepsilon_{\\mathrm{cls}}\\equiv\\frac{h/(2\\pi)}{S}\\to0$ and the cut computed here is the amplitude's gradient, $\\varepsilon_{\\mathrm{ad}}\\equiv\\lambda/(2\\pi L)$; the two numbers are equal on the free solutions of the category, because the action over a length $L$ is $pL$, and the two ratios keep two subscripts.

### 4. The ledger that does not move

| Category | Kind of move | Rows | Parameters |
| --- | --- | --- | --- |
| De-Gauging | specialisation | $49\to29$ | $19\to10$ |
| The Electromagnetic Projection | specialisation | $49\to20$ | $19\to10$ |
| Relativistic Quantum Theory | restriction | $49\to5$ | $19\to4$ |
| This category | expansion | $49\to49$ | $19\to19$ |

The three other moves change the count and this one does not, because a parameter is a number a row is multiplied by and a row is a piece of the Lagrangian; cutting a loop changes neither. Two consequences: a ledger cannot tell *Relativistic Quantum Theory* from this category apart, since both have the same five rows — two curvatures-or-kinetics, one scalar kinetic, one fermion kinetic, one vertex — and four parameters, one mass per carrier and $e$; and the discriminator is therefore the error bar, not the content, which inverts the quantum article's diagnostic, where the discriminator was a row. One ledger difference does survive: the spin-$0$ block keeps the mass term alone as its potential, on the rule that a limit cannot admit a potential the loop would have generated.

### 5. Derived, added, absent, inherited — and the five refusals

The constants are not all of one kind: $c$ is derived from the multiplicativity of the norm; $m$ is added, an input the cone marks but does not choose; $h/2\pi$ is absent, since the algebra carries no element for it; and $e$ is inherited from the projection, primitive as in *Relativistic Quantum Theory*. The five refusals are named zeros, each with a measured counterpart: the anomalous moment $0$ against $1.1597\times10^{-3}$; no running of a coupling, where $\alpha_s$ moves by about $9\%$ per decade; $h\to\gamma\gamma$ at $0$ against $\mathrm{Br}\approx2.3\times10^{-3}$; the Lamb shift at $0$, with $2s_{1/2}$ and $2p_{1/2}$ degenerate, against $1057.845$ MHz; and no vacuum polarisation or screening, since $\alpha$ is a number. The third and the fifth are structural, not numerical: no order of the category's expansion produces a vertex that exists only as a loop, nor a screening charge that is the vacuum's polarisation. Two further refusals belong to the algebra rather than the loop: no interference between two rays, because the divide is placed in a count of partitions and a single ray is one partition, so one partition is classical and two are quantum, the limit removing the second and not the wave; and no sector in which the limit exists uniformly.

### 6. Two error bars, two coordinates

The loop cut's error is the size of the first loop dropped: $\mathcal O(\alpha/\pi)=2.3\times10^{-3}$ for an electroweak observable, $\mathcal O(\alpha_s/\pi)\approx3.8\%$ for a QCD observable, and a process involving both is a $4\%$ calculation. The gradient cut's error is $\varepsilon_{\mathrm{ad}}$, an inverse length set by the problem through $L$ and not a constant of nature. Independent coordinates add in quadrature and one coordinate's errors do not, so $\varepsilon_{\mathrm{ad}}$ and $\alpha/\pi$ add in quadrature, one being a property of the state and the other of the theory; the radius of usability is a comparison rather than a threshold — the corner is usable while the observable's loop correction is smaller than the effect being discussed. Inside the category sit two of the section's other cases as neighbouring objects: the Pauli equation (Cases $3$ and $4$, the velocity cut) beside the Dirac equation, Thomas precession and the BMT equation (Case $5$, the adiabatic corner), and the central scalar's classical dynamics (Case $2$ itself, applied to a potential) — each an independently known result reproduced by a move the article states.

### 7. Four quadrants, and a category that is a union

Two **independent** cuts — the quantum loop and the relativistic correction — give **four quadrants**, and the category is the **union of two parents**. A claim must therefore be checked on **both routes**, and a term one cut removes and the other keeps is not removed by the category at all.

## What the Category Cannot Do

It cannot produce the anomalous moment, running, $h\to\gamma\gamma$, the Lamb shift, or screening: those are named zeros, not imprecisions, and the first and second of them are structural. It cannot produce interference between two rays. And it is not uniform across the algebra's sectors: the corpus states where the passage fails. The fluid subsections exist as headings and hold no articles, so the fluid reading of Case $2$ is stated in the corner article rather than here.

## Five-Sentence Summary

1. This category is the quadrant with the loop cut and the velocity kept, fixed by its relativistic equations and its tree-order zeros.
2. The cut strikes a sum of loop corrections, and since no loop correction is a row or a multiplier, the ledger stays at $49$ rows and $19$ parameters.
3. The cut cannot be made on $h/2\pi$ because the mass term, the phase and the bracket disagree, so the corpus cuts on the amplitude's gradient with $\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_\Phi L)$.
4. The discriminator against *Relativistic Quantum Theory* is not a row but a zero — $a_e=0$, constant couplings, no $h\to\gamma\gamma$.
5. The errors are independent — $\alpha/\pi=2.3\times10^{-3}$, $\alpha_s/\pi\approx3.8\%$, and $\varepsilon_{\mathrm{ad}}$ — and add in quadrature.

## One-Sentence Version

Cutting the loop sum and keeping the velocity leaves the census untouched at $49$ rows and $19$ parameters, with the cut made on the amplitude's gradient rather than on a constant the algebra does not contain.

## What This Simplification Omits

- The fifteen numbered checks; the fuller discussion of the corner-versus-category distinction; the fluid-block remainder; the notation table and further reading.

Kept: the claim; the symbol list; the quadrant and both fixing checks; the cut, what survives it, and the decay correction; the three-row argument against an $h/2\pi$ limit, both gradient inequalities, the limit/approximation distinction and the $99.995$ length ratio; the ledger table and its two consequences; the constants ledger; all five refusals plus the two algebraic ones; both error bars and their quadrature combination; the neighbouring objects.
